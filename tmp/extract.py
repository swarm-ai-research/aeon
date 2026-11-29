#!/usr/bin/env python3
import os, re, json, hashlib, subprocess, sys, glob
import yaml

ROOT = "/home/runner/work/aeon/aeon"
os.chdir(ROOT)

# ---- 1) Fingerprint ----
h = hashlib.sha1()
def feed(b):
    if isinstance(b, str): b = b.encode("utf-8", "surrogateescape")
    h.update(b)

# sha1sum aeon.yml skills.json
for path in ["aeon.yml", "skills.json"]:
    with open(path, "rb") as f:
        fh = hashlib.sha1(f.read()).hexdigest()
    feed(f"{fh}  {path}\n")

skill_files = sorted(glob.glob("skills/*/SKILL.md"))
for f in skill_files:
    try:
        content = open(f, "r", encoding="utf-8", errors="replace").read()
    except Exception as e:
        continue
    # Frontmatter capture: between first two ---
    parts = content.split("\n")
    n = 0
    for line in parts:
        if line.strip() == "---":
            n += 1
            continue
        if n == 1:
            feed(f"{f}: {line}\n")
    # Grep patterns
    for line in parts:
        if re.match(r'^depends_on:|^- skill:', line) or 'consume:' in line or 'parallel:' in line or 'trigger:' in line:
            feed(line + "\n")
    # Memory references sorted unique
    refs = set(re.findall(r'memory/(?:topics|state)/[a-zA-Z0-9_.-]+', content))
    for r in sorted(refs):
        feed(r + "\n")

input_fingerprint = h.hexdigest()

# ---- 2) Parse frontmatter of each skill ----
def parse_frontmatter(text):
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except Exception:
        fm = {}
    body = text[m.end():]
    return fm, body

skills_meta = {}
for f in skill_files:
    slug = os.path.basename(os.path.dirname(f))
    content = open(f, "r", encoding="utf-8", errors="replace").read()
    fm, body = parse_frontmatter(content)
    name = fm.get("name", slug) if isinstance(fm, dict) else slug
    tags = fm.get("tags", []) if isinstance(fm, dict) else []
    if isinstance(tags, str):
        tags = [tags]
    depends_on = fm.get("depends_on", []) if isinstance(fm, dict) else []
    if isinstance(depends_on, str):
        depends_on = [depends_on]

    # Memory references in body with classification
    topics_written = set()
    topics_read = set()
    lines = body.splitlines()
    for i, line in enumerate(lines):
        for m in re.finditer(r'memory/(?:topics|state)/[a-zA-Z0-9_.-]+', line):
            ref = m.group(0)
            # Skip cron-state
            if 'cron-state' in ref:
                continue
            # Look at surrounding 3 lines for write context
            context = "\n".join(lines[max(0,i-1):min(len(lines), i+2)])
            if re.search(r'\b(write|save|append|update)\b.*(topics|state)/', context, re.IGNORECASE) or re.search(r'>\s*(?:`|\'|")?memory/(?:topics|state)/', context) or re.search(r'memory/(?:topics|state)/\S+\s*(?:<<|<-|=)', context):
                topics_written.add(ref)
            else:
                topics_read.add(ref)

    has_articles = bool(re.search(r'\barticles/', body))

    skills_meta[slug] = {
        "slug": slug,
        "name": name if isinstance(name, str) else slug,
        "tags": tags,
        "depends_on": depends_on,
        "topics_written": sorted(topics_written),
        "topics_read": sorted(topics_read),
        "has_articles": has_articles,
    }

# ---- 3) Parse aeon.yml ----
with open("aeon.yml") as f:
    aeon = yaml.safe_load(f)

aeon_skills = aeon.get("skills", {}) or {}
reactive = aeon.get("reactive", {}) or {}
chains_cfg = aeon.get("chains", {}) or {}

for slug, meta in skills_meta.items():
    cfg = aeon_skills.get(slug, {}) or {}
    if not isinstance(cfg, dict):
        cfg = {}
    meta["enabled"] = bool(cfg.get("enabled", False))
    meta["schedule"] = cfg.get("schedule", "") or ""

# Skills in aeon.yml but not on disk — still track enabled count only for on-disk skills

# ---- 4) skills.json category map ----
with open("skills.json") as f:
    sj = json.load(f)
cat_map = {}
for s in sj.get("skills", []):
    cat_map[s["slug"]] = s.get("category", "productivity")

VALID = {"research", "dev", "crypto", "social", "productivity"}

TAG_TO_CAT = {
    "research": "research",
    "dev": "dev",
    "crypto": "crypto",
    "social": "social",
    "productivity": "productivity",
    "meta": "productivity",
    "content": "research",
    "trading": "crypto",
    "market": "crypto",
    "defi": "crypto",
}

for slug, meta in skills_meta.items():
    cat = cat_map.get(slug)
    if cat not in VALID:
        # fallback via tag
        picked = None
        for t in meta["tags"]:
            if t in TAG_TO_CAT:
                picked = TAG_TO_CAT[t]
                break
        cat = picked or "productivity"
    meta["category"] = cat

# ---- 5) Derived edges ----
edges = {
    "depends_on": [],
    "consume": [],
    "reactive": [],
    "shared_state": [],
    "content_pipeline": [],
}

# depends_on from frontmatter
for slug, meta in skills_meta.items():
    for dep in meta.get("depends_on", []):
        if isinstance(dep, str):
            edges["depends_on"].append([slug, dep])

# chains: consume edges
for chain_name, chain_def in chains_cfg.items():
    if not isinstance(chain_def, dict):
        continue
    for step in chain_def.get("steps", []) or []:
        if isinstance(step, dict):
            if "skill" in step and "consume" in step:
                tgt = step["skill"]
                srcs = step["consume"]
                if isinstance(srcs, str):
                    srcs = [srcs]
                for s in srcs or []:
                    edges["consume"].append([s, tgt])

# reactive edges
for skill, cfg in reactive.items():
    if not isinstance(cfg, dict):
        continue
    for trig in cfg.get("trigger", []) or []:
        if isinstance(trig, dict):
            on = trig.get("on", "*")
            when = trig.get("when", "")
            # edge: trigger source -> reactive skill
            edges["reactive"].append([str(on), skill, str(when)])

# shared-state edges
topic_writers = {}  # topic -> set(slugs)
topic_readers = {}
for slug, meta in skills_meta.items():
    for t in meta["topics_written"]:
        topic_writers.setdefault(t, set()).add(slug)
    for t in meta["topics_read"]:
        topic_readers.setdefault(t, set()).add(slug)

shared_state_seen = set()
for topic, writers in topic_writers.items():
    readers = topic_readers.get(topic, set())
    for w in writers:
        for r in readers:
            if w == r: continue
            key = (w, r, topic)
            if key in shared_state_seen: continue
            shared_state_seen.add(key)
            edges["shared_state"].append([w, r, topic])

# content-pipeline edges
pipeline_targets = [t for t in ["syndicate-article", "rss-feed", "update-gallery"] if t in skills_meta]
seen_cp = set()
for slug, meta in skills_meta.items():
    is_research = "research" in meta["tags"]
    if is_research or meta["has_articles"]:
        for tgt in pipeline_targets:
            if slug == tgt: continue
            key = (slug, tgt)
            if key in seen_cp: continue
            seen_cp.add(key)
            edges["content_pipeline"].append([slug, tgt])

# ---- 6) Chains structure and stats ----
chains_out = []
for name, cfg in chains_cfg.items():
    if isinstance(cfg, dict):
        chains_out.append({"name": name, "steps": cfg.get("steps", []) or []})

reactive_out = []
for skill, cfg in reactive.items():
    if isinstance(cfg, dict):
        for trig in cfg.get("trigger", []) or []:
            reactive_out.append({
                "skill": skill,
                "trigger": trig.get("on", "*"),
                "when": trig.get("when", ""),
            })

# ---- 7) Stats ----
by_cat = {}
for slug, meta in skills_meta.items():
    by_cat.setdefault(meta["category"], 0)
    by_cat[meta["category"]] += 1

stats = {
    "skills_total": len(skills_meta),
    "enabled_count": sum(1 for m in skills_meta.values() if m["enabled"]),
    "by_category": by_cat,
    "edges_depends_on": len(edges["depends_on"]),
    "edges_consume": len(edges["consume"]),
    "edges_reactive": len(edges["reactive"]),
    "edges_shared_state": len(edges["shared_state"]),
    "edges_content_pipeline": len(edges["content_pipeline"]),
}

# ---- Write ----
out = {
    "input_fingerprint": input_fingerprint,
    "skills": sorted(skills_meta.values(), key=lambda m: m["slug"]),
    "chains": chains_out,
    "reactive": reactive_out,
    "edges": edges,
    "stats": stats,
}

out_path = "/home/runner/work/aeon/aeon/tmp/skill-graph-data.json"
with open(out_path, "w") as f:
    json.dump(out, f, indent=2, sort_keys=False)
print(f"WROTE {out_path}")
print(f"fingerprint={input_fingerprint}")
print(f"skills_total={stats['skills_total']}")
print(f"enabled_count={stats['enabled_count']}")
print(f"by_category={stats['by_category']}")
print(f"edges_depends_on={stats['edges_depends_on']}")
print(f"edges_consume={stats['edges_consume']}")
print(f"edges_reactive={stats['edges_reactive']}")
print(f"edges_shared_state={stats['edges_shared_state']}")
print(f"edges_content_pipeline={stats['edges_content_pipeline']}")
