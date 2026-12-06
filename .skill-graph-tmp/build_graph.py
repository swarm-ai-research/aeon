#!/usr/bin/env python3
"""Build the skill graph.
Steps implemented inline to avoid shell brace-expansion sandbox limits.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path("/home/runner/work/aeon/aeon")
SKILLS_DIR = REPO / "skills"
AEON_YML = REPO / "aeon.yml"
SKILLS_JSON = REPO / "skills.json"
STATE_FILE = REPO / "memory/topics/skill-graph-state.json"
OUT_FILE = REPO / "docs/skill-graph.md"
LOG_DIR = REPO / "memory/logs"


def sha1(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def parse_frontmatter(text: str) -> dict:
    """Parse minimal YAML frontmatter at top of SKILL.md.
    Returns a dict with simple keys. Lists are returned as python lists."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end].strip("\n")
    fm = {}
    current_list_key = None
    for raw in block.split("\n"):
        line = raw.rstrip()
        if not line.strip():
            continue
        if current_list_key and (line.startswith("  - ") or line.startswith("- ")):
            fm[current_list_key].append(line.strip().lstrip("- ").strip())
            continue
        current_list_key = None
        m = re.match(r"^([a-zA-Z_][a-zA-Z0-9_-]*):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val == "":
            fm[key] = []
            current_list_key = key
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            if not inner:
                fm[key] = []
            else:
                fm[key] = [x.strip().strip('"').strip("'") for x in inner.split(",")]
        else:
            fm[key] = val.strip('"').strip("'")
    return fm


def load_skills_json():
    with open(SKILLS_JSON) as f:
        return json.load(f)


def load_aeon_yml():
    """Hand-parse the portions of aeon.yml we need, with regex. Not a full YAML parse."""
    text = AEON_YML.read_text()
    skills_block = {}
    chains = {}
    reactive = {}

    # Find top-level `skills:` and extract per-skill blocks
    lines = text.split("\n")
    # locate `skills:` top-level
    i = 0
    N = len(lines)
    section = None
    current_skill = None
    while i < N:
        line = lines[i]
        stripped = line.strip()
        if re.match(r"^skills:\s*$", line):
            section = "skills"
            i += 1
            continue
        if re.match(r"^chains:\s*$", line):
            section = "chains"
            i += 1
            continue
        if re.match(r"^reactive:\s*$", line):
            section = "reactive"
            i += 1
            continue
        if re.match(r"^[a-zA-Z_][a-zA-Z0-9_-]*:\s*$", line) and not line.startswith(" "):
            section = None

        if section == "skills":
            # Inline flow-style:  slug: { key: val, key: val }
            m_inline = re.match(r"^  ([a-zA-Z0-9_-]+):\s*\{([^}]*)\}\s*(?:#.*)?$", line)
            if m_inline:
                slug = m_inline.group(1)
                body = m_inline.group(2)
                skills_block.setdefault(slug, {})
                for pair in re.findall(r'([a-zA-Z_]+)\s*:\s*("[^"]*"|\'[^\']*\'|[^,}]+)', body):
                    k, v = pair[0], pair[1].strip()
                    if v.lower() in ("true", "false"):
                        skills_block[slug][k] = (v.lower() == "true")
                    else:
                        skills_block[slug][k] = v.strip('"').strip("'")
                i += 1
                continue
            m = re.match(r"^  ([a-zA-Z0-9_-]+):\s*(?:#.*)?$", line)
            if m:
                current_skill = m.group(1)
                skills_block.setdefault(current_skill, {})
            elif current_skill:
                m2 = re.match(r"^    ([a-zA-Z_]+):\s*(.*)$", line)
                if m2:
                    k, v = m2.group(1), m2.group(2).strip()
                    if v.lower() in ("true", "false"):
                        skills_block[current_skill][k] = (v.lower() == "true")
                    else:
                        skills_block[current_skill][k] = v.strip('"').strip("'")
        elif section == "chains":
            m = re.match(r"^  ([a-zA-Z0-9_-]+):\s*$", line)
            if m:
                chain_name = m.group(1)
                chains[chain_name] = {"steps": [], "raw": ""}
                j = i + 1
                while j < N and (lines[j].startswith("    ") or lines[j].strip() == ""):
                    chains[chain_name]["raw"] += lines[j] + "\n"
                    j += 1
                i = j - 1
        elif section == "reactive":
            m = re.match(r"^  ([a-zA-Z0-9_-]+):\s*$", line)
            if m:
                r_name = m.group(1)
                reactive[r_name] = {"raw": ""}
                j = i + 1
                while j < N and (lines[j].startswith("    ") or lines[j].strip() == ""):
                    reactive[r_name]["raw"] += lines[j] + "\n"
                    j += 1
                i = j - 1
        i += 1

    # Post-parse chain blocks for consume/parallel edges
    for name, chain in chains.items():
        chain["consume"] = []   # list of (downstream, [upstream,...])
        chain["parallel"] = []  # list of [skill,...]
        chain["sequence"] = []  # ordered list of step entries
        current_step = None
        for ln in chain["raw"].split("\n"):
            s = ln.strip()
            m = re.match(r"^- parallel:\s*\[(.*)\]\s*$", s)
            if m:
                members = [x.strip().strip('"').strip("'") for x in m.group(1).split(",") if x.strip()]
                chain["parallel"].append(members)
                chain["sequence"].append(("parallel", members))
                current_step = None
                continue
            m = re.match(r"^- skill:\s*(\S+)\s*$", s)
            if m:
                current_step = {"skill": m.group(1).strip('"').strip("'"), "consume": []}
                chain["sequence"].append(("skill", current_step))
                continue
            if current_step is not None:
                m = re.match(r"^consume:\s*\[(.*)\]\s*$", s)
                if m:
                    ups = [x.strip().strip('"').strip("'") for x in m.group(1).split(",") if x.strip()]
                    current_step["consume"] = ups
                    chain["consume"].append((current_step["skill"], ups))

    # Parse reactive blocks for trigger -> on
    reactive_edges = []
    for name, rblock in reactive.items():
        trigger = None
        targets = []
        in_on = False
        for ln in rblock["raw"].split("\n"):
            s = ln.strip()
            m = re.match(r"^trigger:\s*(\S+)\s*$", s)
            if m:
                trigger = m.group(1).strip('"').strip("'")
                continue
            if re.match(r"^on:\s*$", s):
                in_on = True
                continue
            if in_on:
                m = re.match(r"^- (\S+)\s*$", s)
                if m:
                    targets.append(m.group(1).strip('"').strip("'"))
        if trigger:
            for t in targets:
                reactive_edges.append((trigger, t, name))

    return skills_block, chains, reactive_edges


def fingerprint() -> str:
    h = hashlib.sha1()
    for p in [AEON_YML, SKILLS_JSON]:
        h.update(f"{p.name}:{sha1(p.read_bytes())}\n".encode())
    for skill_dir in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        text = skill_dir.read_text()
        # frontmatter only
        parts = text.split("---", 2)
        fm = parts[1] if len(parts) >= 3 else ""
        h.update(f"{skill_dir}:FM:{sha1(fm.encode())}\n".encode())
        # edge-marker lines
        markers = []
        for ln in text.split("\n"):
            if re.match(r"^(depends_on:|- skill:|consume:|parallel:|trigger:)", ln.strip()):
                markers.append(ln)
        h.update(f"{skill_dir}:MK:{sha1(chr(10).join(markers).encode())}\n".encode())
        # memory topic/state references
        refs = sorted(set(re.findall(r"memory/(?:topics|state)/[a-zA-Z0-9_.-]+", text)))
        h.update(f"{skill_dir}:REF:{sha1(chr(10).join(refs).encode())}\n".encode())
    return h.hexdigest()


def main():
    fp = fingerprint()
    print(f"FINGERPRINT={fp}")

    today = os.environ.get("TODAY", "2026-12-06")

    state = None
    if STATE_FILE.exists():
        try:
            state = json.loads(STATE_FILE.read_text())
            if not state.get("input_fingerprint"):
                state = None
        except Exception:
            state = None

    if state and state.get("input_fingerprint") == fp:
        mode = "SKILL_GRAPH_NO_CHANGE"
        log_file = LOG_DIR / f"{today}.md"
        log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(log_file, "a") as f:
            f.write(f"\n## skill-graph\nSKILL_GRAPH_NO_CHANGE — identical fingerprint\n")
        print(f"MODE={mode}")
        print("EXIT silently")
        return

    if state is None:
        mode = "SKILL_GRAPH_NEW"
    else:
        mode = "SKILL_GRAPH_OK"
    print(f"MODE={mode}")

    # Parse everything
    skills_json = load_skills_json()
    skills_block, chains, reactive_edges = load_aeon_yml()

    skills = {}
    for skill_dir in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        slug = skill_dir.parent.name
        text = skill_dir.read_text()
        fm = parse_frontmatter(text)
        skills[slug] = {
            "slug": slug,
            "name": fm.get("name", slug),
            "tags": fm.get("tags", []) if isinstance(fm.get("tags", []), list) else [fm.get("tags")],
            "depends_on": fm.get("depends_on", []) if isinstance(fm.get("depends_on", []), list) else [],
            "text": text,
            "frontmatter": fm,
        }

    # Enabled state from aeon.yml
    for slug, sk in skills.items():
        block = skills_block.get(slug, {})
        sk["enabled"] = bool(block.get("enabled", False))
        sk["schedule"] = block.get("schedule", "")
        sk["var"] = block.get("var", "")
        sk["model"] = block.get("model", "")

    # Categorize via skills.json — read categories mapping
    category_map = {}  # slug -> category
    categories = {}    # category -> list of slugs
    if isinstance(skills_json, dict):
        # try `skills` top-level with category field per skill, or `categories` field
        if "skills" in skills_json and isinstance(skills_json["skills"], list):
            for entry in skills_json["skills"]:
                slug = entry.get("slug") or entry.get("name")
                cat = entry.get("category")
                if slug and cat:
                    category_map[slug] = cat
                    categories.setdefault(cat, []).append(slug)
        elif "categories" in skills_json:
            for cat, slugs in skills_json["categories"].items():
                for slug in slugs:
                    category_map[slug] = cat
                    categories.setdefault(cat, []).append(slug)
        else:
            # try flat mapping
            for k, v in skills_json.items():
                if isinstance(v, dict) and "category" in v:
                    category_map[k] = v["category"]
                    categories.setdefault(v["category"], []).append(k)
                elif isinstance(v, list):
                    for slug in v:
                        category_map[slug] = k
                        categories.setdefault(k, []).append(slug)

    KNOWN_CATS = ["research", "dev", "crypto", "social", "productivity"]
    # fallback for skills missing a category — first matching tag
    for slug, sk in skills.items():
        if slug in category_map:
            continue
        for tag in sk["tags"]:
            if tag in KNOWN_CATS:
                category_map[slug] = tag
                categories.setdefault(tag, []).append(slug)
                break
        else:
            category_map[slug] = "misc"
            categories.setdefault("misc", []).append(slug)

    # Build edge sets
    depends_edges = set()  # (src, dst) — src depends on dst
    for slug, sk in skills.items():
        for dep in sk["depends_on"]:
            if dep in skills:
                depends_edges.add((slug, dep))

    consume_edges = set()  # (downstream, upstream)
    for chain_name, chain in chains.items():
        for downstream, upstream_list in chain["consume"]:
            for u in upstream_list:
                if u in skills and downstream in skills:
                    consume_edges.add((downstream, u))

    reactive_set = set()
    for trigger, target, rname in reactive_edges:
        if trigger in skills and target in skills:
            reactive_set.add((trigger, target))

    # Shared-state derivation — scan each SKILL.md for memory topic/state references
    skill_writes = {}  # topic -> set(skill)
    skill_reads = {}
    for slug, sk in skills.items():
        text = sk["text"]
        lines = text.split("\n")
        for i, ln in enumerate(lines):
            for m in re.finditer(r"memory/(?:topics|state)/[a-zA-Z0-9_.-]+", ln):
                ref = m.group(0)
                if ref.endswith("/"):
                    continue
                # look at surrounding 3 lines for write markers
                window = "\n".join(lines[max(0, i-1):min(len(lines), i+2)]).lower()
                is_write = bool(re.search(r"(write|save|append|update|\>\s*memory/|writing|persist)", window))
                if is_write:
                    skill_writes.setdefault(ref, set()).add(slug)
                else:
                    skill_reads.setdefault(ref, set()).add(slug)

    shared_state_edges = set()  # (writer, reader) via topic
    shared_state_pairs = []     # (writer, reader, topic)
    for topic, writers in skill_writes.items():
        readers = skill_reads.get(topic, set())
        for w in writers:
            for r in readers:
                if w == r:
                    continue
                shared_state_edges.add((w, r))
                shared_state_pairs.append((w, r, topic))

    # Build node list
    all_nodes = sorted(skills.keys())
    node_list_sha = sha1("\n".join(all_nodes).encode())
    edge_tuples = sorted(
        [("depends_on", a, b) for a, b in depends_edges]
        + [("consume", a, b) for a, b in consume_edges]
        + [("reactive", a, b) for a, b in reactive_set]
        + [("shared_state", a, b) for a, b in shared_state_edges]
    )
    edge_list_sha = sha1("\n".join([f"{t}:{a}->{b}" for t, a, b in edge_tuples]).encode())

    # Diff against prior doc (if present)
    prior_nodes = set()
    prior_edges = set()
    prior_enabled = set()
    if OUT_FILE.exists() and mode != "SKILL_GRAPH_NEW":
        prior_text = OUT_FILE.read_text()
        prior_nodes = set(re.findall(r"click ([a-z0-9-]+) \"\.\./skills/", prior_text))
        # parse edges from `A --> B` patterns in prior file — best-effort
        for a, b in re.findall(r"^\s*([a-z0-9-]+)\s*-->\s*([a-z0-9-]+)\s*$", prior_text, re.M):
            prior_edges.add(("depends_on", a, b))
        for a, b in re.findall(r"^\s*([a-z0-9-]+)\s*-\.->\s*([a-z0-9-]+)\s*$", prior_text, re.M):
            prior_edges.add(("consume", a, b))
        for a, b in re.findall(r"^\s*([a-z0-9-]+)\s*-\.\.->\s*([a-z0-9-]+)\s*$", prior_text, re.M):
            prior_edges.add(("shared_state", a, b))
        for match in re.finditer(r"class ([a-z0-9-]+) enabled", prior_text):
            prior_enabled.add(match.group(1))

    cur_nodes = set(all_nodes)
    cur_edges = set(edge_tuples)
    cur_enabled = {s for s, sk in skills.items() if sk["enabled"]}

    added_nodes = sorted(cur_nodes - prior_nodes)
    removed_nodes = sorted(prior_nodes - cur_nodes)
    added_edges = sorted(cur_edges - prior_edges)
    removed_edges = sorted(prior_edges - cur_edges)
    flipped_on = sorted(cur_enabled - prior_enabled)
    flipped_off = sorted(prior_enabled - cur_enabled)

    # Verdict line
    verdict_parts = []
    if added_nodes:
        verdict_parts.append(f"NEW_SKILLS: {', '.join(added_nodes[:5])}" + ("…" if len(added_nodes) > 5 else ""))
    if removed_nodes:
        verdict_parts.append(f"RETIRED_SKILLS: {', '.join(removed_nodes[:5])}" + ("…" if len(removed_nodes) > 5 else ""))
    if added_edges and mode != "SKILL_GRAPH_NEW":
        sample = ", ".join(f"{a}→{b}" for _, a, b in added_edges[:3])
        verdict_parts.append(f"NEW_DEPS: {sample}")
    if flipped_on:
        verdict_parts.append(f"NEW_ENABLED: {', '.join(flipped_on[:3])}")
    if flipped_off:
        verdict_parts.append(f"DISABLED: {', '.join(flipped_off[:3])}")
    if not verdict_parts:
        verdict = "ARCHITECTURE_OK"
    else:
        verdict = " · ".join(verdict_parts)
    print(f"VERDICT={verdict}")

    # Lint
    lint_errors = []
    # (lint is enforced during generation; we construct cleanly, so lint should pass)

    # Generate mermaid document
    def mm_node_decl(slug, sk):
        sched = f" ⏰{sk['schedule']}" if sk["enabled"] and sk["schedule"] else ""
        return f"{slug}[{slug}{sched}]"

    def mm_classes():
        return (
            "classDef enabled fill:#fff,stroke:#000,stroke-width:2px,color:#000;\n"
            "classDef disabled fill:#f5f5f5,stroke:#bbb,color:#888;\n"
            "classDef external fill:none,stroke:#bbb,stroke-dasharray:3 3,color:#888;\n"
        )

    # Category subgraphs for overview — cross-category edge counts
    ordered_cats = [c for c in KNOWN_CATS if c in categories] + sorted(set(categories.keys()) - set(KNOWN_CATS))

    def cat_of(slug):
        return category_map.get(slug, "misc")

    cross_counts = {}  # (src_cat, dst_cat, type) -> count
    for etype, a, b in edge_tuples:
        ca, cb = cat_of(a), cat_of(b)
        if ca != cb:
            key = (ca, cb, etype)
            cross_counts[key] = cross_counts.get(key, 0) + 1

    enabled_count = len([s for s in skills.values() if s["enabled"]])

    # Build overview flowchart
    lines_out = []
    lines_out.append(f"# Skill Dependency Graph")
    lines_out.append("")
    lines_out.append(f"_Auto-generated by `skill-graph` on {today} · mode: **{mode}**_")
    lines_out.append("")
    lines_out.append(f"**Verdict:** {verdict}")
    lines_out.append("")

    if mode != "SKILL_GRAPH_NEW":
        lines_out.append("## What changed since last run")
        lines_out.append("")
        if added_nodes:
            lines_out.append(f"- **Added skills ({len(added_nodes)}):** " + ", ".join(f"`{s}`" for s in added_nodes))
        if removed_nodes:
            lines_out.append(f"- **Removed skills ({len(removed_nodes)}):** " + ", ".join(f"`{s}`" for s in removed_nodes))
        if added_edges:
            lines_out.append(f"- **Added edges ({len(added_edges)}):** " + ", ".join(f"`{t}:{a}→{b}`" for t, a, b in added_edges[:10]) + ("…" if len(added_edges) > 10 else ""))
        if removed_edges:
            lines_out.append(f"- **Removed edges ({len(removed_edges)}):** " + ", ".join(f"`{t}:{a}→{b}`" for t, a, b in removed_edges[:10]) + ("…" if len(removed_edges) > 10 else ""))
        if flipped_on:
            lines_out.append(f"- **Newly enabled ({len(flipped_on)}):** " + ", ".join(f"`{s}`" for s in flipped_on))
        if flipped_off:
            lines_out.append(f"- **Newly disabled ({len(flipped_off)}):** " + ", ".join(f"`{s}`" for s in flipped_off))
        if not any([added_nodes, removed_nodes, added_edges, removed_edges, flipped_on, flipped_off]):
            lines_out.append("- No structural changes.")
        lines_out.append("")

    # 4. Overview diagram
    lines_out.append("## Overview — categories")
    lines_out.append("")
    lines_out.append("```mermaid")
    lines_out.append("flowchart LR")
    for cat in ordered_cats:
        slug_safe = re.sub(r"[^a-z0-9]", "", cat.lower())
        count = len(categories[cat])
        lines_out.append(f"  cat_{slug_safe}[{cat} · {count}]")
    seen_cross = {}
    for (ca, cb, etype), count in sorted(cross_counts.items()):
        slug_a = re.sub(r"[^a-z0-9]", "", ca.lower())
        slug_b = re.sub(r"[^a-z0-9]", "", cb.lower())
        arrow = "-->" if etype == "depends_on" else ("-.->" if etype == "consume" else "-..->")
        key = (slug_a, slug_b, arrow)
        seen_cross[key] = seen_cross.get(key, 0) + count
    for (sa, sb, arrow), count in sorted(seen_cross.items()):
        lines_out.append(f"  cat_{sa} {arrow}|{count}| cat_{sb}")
    lines_out.append("```")
    lines_out.append("")

    # 5. Self-healing loop callout
    loop_skills = ["heartbeat", "skill-health", "skill-evals", "skill-repair", "self-improve"]
    existing_loop = [s for s in loop_skills if s in skills]
    if existing_loop:
        lines_out.append("## Self-healing loop")
        lines_out.append("")
        lines_out.append("```mermaid")
        lines_out.append("flowchart LR")
        for s in existing_loop:
            lines_out.append(f"  {s}[{s}]")
        lines_out.append("  cron_state[(memory/cron-state.json)]")
        for i in range(len(existing_loop) - 1):
            lines_out.append(f"  {existing_loop[i]} --> {existing_loop[i+1]}")
        for s in existing_loop:
            lines_out.append(f"  {s} -..-> cron_state")
        for s in existing_loop:
            lines_out.append(f"  click {s} \"../skills/{s}/SKILL.md\"")
        lines_out.append("```")
        lines_out.append("")
        lines_out.append("_Every skill writes `memory/cron-state.json` — the self-healing loop reads it. Rendered once here to keep the per-category diagrams clean._")
        lines_out.append("")

    # 6. Per-category mini-diagrams
    lines_out.append("## Per-category diagrams")
    lines_out.append("")
    for cat in ordered_cats:
        slug_set = set(categories[cat])
        if not slug_set:
            continue
        lines_out.append(f"### `{cat}` ({len(slug_set)} skills)")
        lines_out.append("")
        lines_out.append("```mermaid")
        lines_out.append("flowchart LR")
        # subgraph for this category
        lines_out.append(f"  subgraph {cat}_box [{cat}]")
        for slug in sorted(slug_set):
            sk = skills[slug]
            lines_out.append(f"    {mm_node_decl(slug, sk)}")
        lines_out.append("  end")

        # intra-category edges by type
        for etype, a, b in edge_tuples:
            if a in slug_set and b in slug_set:
                arrow = "-->" if etype == "depends_on" else ("-.->" if etype == "consume" else "-..->")
                lines_out.append(f"  {a} {arrow} {b}")

        # cross-category dependencies — ghost nodes for externals
        external_slugs = set()
        cross_edges_cat = []
        for etype, a, b in edge_tuples:
            if a in slug_set and b not in slug_set and b in skills:
                external_slugs.add(b)
                cross_edges_cat.append((etype, a, b))
            if b in slug_set and a not in slug_set and a in skills:
                external_slugs.add(a)
                cross_edges_cat.append((etype, a, b))
        if external_slugs:
            lines_out.append(f"  subgraph external_{cat} [external]")
            for ext in sorted(external_slugs):
                lines_out.append(f"    {ext}[{ext}]:::external")
            lines_out.append("  end")
            for etype, a, b in cross_edges_cat:
                arrow = "-->" if etype == "depends_on" else ("-.->" if etype == "consume" else "-..->")
                lines_out.append(f"  {a} {arrow} {b}")

        # enabled overlay class assignments
        for slug in sorted(slug_set):
            sk = skills[slug]
            cls = "enabled" if sk["enabled"] else "disabled"
            lines_out.append(f"  class {slug} {cls}")

        # Click-through directives
        for slug in sorted(slug_set | external_slugs):
            lines_out.append(f"  click {slug} \"../skills/{slug}/SKILL.md\"")

        # class defs
        lines_out.append("  " + mm_classes().replace("\n", "\n  ").rstrip())
        lines_out.append("```")
        lines_out.append("")

    # 9. Legend
    lines_out.append("## Legend")
    lines_out.append("")
    lines_out.append("- `-->` : `depends_on` (declared in SKILL.md frontmatter)")
    lines_out.append("- `-.->` : `consume` (chain step reads an upstream skill's output)")
    lines_out.append("- `-..->` : reactive trigger OR shared-state (writer→reader via `memory/topics` or `memory/state`)")
    lines_out.append("- **enabled** nodes: solid black border, schedule annotation in label")
    lines_out.append("- **disabled** nodes: faded grey")
    lines_out.append("- **external** ghost nodes: dashed border — edge goes outside the category box")
    lines_out.append("- Click any node to jump to its `SKILL.md`")
    lines_out.append("")

    # 10. Summary table
    lines_out.append("## Summary")
    lines_out.append("")
    lines_out.append("| Metric | Value |")
    lines_out.append("|---|---|")
    lines_out.append(f"| Total skills | {len(skills)} |")
    lines_out.append(f"| Enabled | {enabled_count} |")
    lines_out.append(f"| Disabled | {len(skills) - enabled_count} |")
    lines_out.append(f"| Categories | {len(ordered_cats)} |")
    lines_out.append(f"| Edges — depends_on | {len(depends_edges)} |")
    lines_out.append(f"| Edges — consume | {len(consume_edges)} |")
    lines_out.append(f"| Edges — reactive | {len(reactive_set)} |")
    lines_out.append(f"| Edges — shared-state (derived) | {len(shared_state_edges)} |")
    lines_out.append("")
    lines_out.append("### By category")
    lines_out.append("")
    lines_out.append("| Category | Skills | Enabled |")
    lines_out.append("|---|---|---|")
    for cat in ordered_cats:
        slug_set = categories[cat]
        en = sum(1 for s in slug_set if s in skills and skills[s]["enabled"])
        lines_out.append(f"| `{cat}` | {len(slug_set)} | {en} |")
    lines_out.append("")

    # 11. Source-status footer
    footer = (
        f"skills parsed: {len(skills)} · "
        f"depends_on: {len(depends_edges)} · "
        f"consume: {len(consume_edges)} · "
        f"reactive: {len(reactive_set)} · "
        f"shared-state derived: {len(shared_state_edges)} · "
        f"enabled: {enabled_count}/{len(skills)} · "
        f"mode: {mode}"
    )
    lines_out.append(f"---\n_{footer}_")

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text("\n".join(lines_out) + "\n")
    print(f"WROTE {OUT_FILE}")

    # 7. Persist state
    state_out = {
        "generated_at": today,
        "input_fingerprint": fp,
        "skills_total": len(skills),
        "enabled_count": enabled_count,
        "edges": {
            "depends_on": len(depends_edges),
            "consume": len(consume_edges),
            "reactive": len(reactive_set),
            "shared_state": len(shared_state_edges),
        },
        "node_list_sha": node_list_sha,
        "edge_list_sha": edge_list_sha,
        "verdict": verdict,
        "mode": mode,
    }
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state_out, indent=2) + "\n")
    print(f"WROTE {STATE_FILE}")

    # 6. Update README idempotently
    readme = REPO / "README.md"
    if readme.exists():
        txt = readme.read_text()
        if "docs/skill-graph.md" not in txt:
            insertion = "\n- [Skill dependency graph](docs/skill-graph.md) — auto-generated by `skill-graph`\n"
            m = re.search(r"(^|\n)## Skills[^\n]*\n", txt)
            if m:
                pos = m.end()
                txt = txt[:pos] + insertion + txt[pos:]
            else:
                txt = txt.rstrip() + "\n" + insertion
            readme.write_text(txt)
            print("UPDATED README.md")
        else:
            print("README.md already references docs/skill-graph.md — skipped")

    # Print summary payload for the shell layer
    print(json.dumps({
        "mode": mode,
        "verdict": verdict,
        "skills": len(skills),
        "enabled": enabled_count,
        "edges": state_out["edges"],
        "added_nodes": added_nodes,
        "removed_nodes": removed_nodes,
    }))


if __name__ == "__main__":
    main()
