import json, re, os, hashlib
from datetime import datetime, timezone

now = datetime.now(timezone.utc)

with open("memory/cron-state.json") as f:
    cron = json.load(f)

enabled = []
with open("aeon.yml") as f:
    lines = f.readlines()

in_skills = False
i = 0
while i < len(lines):
    line = lines[i]
    stripped = line.rstrip("\n")
    if re.match(r'^skills:\s*$', stripped):
        in_skills = True
        i += 1
        continue
    if in_skills:
        m = re.match(r'^  ([a-zA-Z0-9_-]+):\s*(.*)$', stripped)
        if m and not stripped.startswith("    "):
            name = m.group(1)
            rest = m.group(2)
            if rest.startswith("{"):
                block = rest
                j = i + 1
                while j < len(lines) and lines[j].startswith("    "):
                    block += " " + lines[j].strip()
                    j += 1
            else:
                block = rest
                j = i + 1
                while j < len(lines) and (lines[j].startswith("    ") or lines[j].strip() == ""):
                    block += "\n" + lines[j].rstrip("\n")
                    j += 1
            en_m = re.search(r'enabled:\s*(true|false)', block)
            sch_m = re.search(r'schedule:\s*["\']([^"\']+)["\']', block)
            if en_m and en_m.group(1) == "true":
                enabled.append((name, sch_m.group(1) if sch_m else None))
            i = j
            continue
    i += 1

print("ENABLED SKILLS: " + str(len(enabled)))

quality = {}
for fn in os.listdir("memory/skill-health"):
    if fn.endswith(".json") and fn != "last-report.json":
        try:
            with open("memory/skill-health/" + fn) as f:
                quality[fn[:-5]] = json.load(f)
        except Exception:
            pass

cls_map = {"CRITICAL": [], "DEGRADED": [], "FLAPPING": [], "WARNING": [], "HEALTHY": [], "NO_DATA": []}
details = {}
for name, _ in enabled:
    c = cron.get(name)
    if not c:
        cls_map["NO_DATA"].append(name)
        continue
    ls = c.get("last_success")
    cf = c.get("consecutive_failures", 0)
    sr = c.get("success_rate", 0)
    if ls:
        ldays = (now - datetime.fromisoformat(ls.replace("Z", "+00:00"))).total_seconds() / 86400
    else:
        ldays = 999
    status = c.get("last_status", "?")
    if cf >= 3 or (status == "failed" and ldays >= 3):
        cls = "CRITICAL"
    elif sr < 0.6:
        cls = "DEGRADED"
    elif sr < 0.8 or cf >= 1:
        cls = "WARNING"
    else:
        cls = "HEALTHY"
    cls_map[cls].append(name)
    details[name] = {"sr": sr, "cf": cf, "status": status, "ldays": ldays, "last_error": (c.get("last_error") or "")[:120]}

print("")
print("CRITICAL (" + str(len(cls_map['CRITICAL'])) + "): " + str(cls_map['CRITICAL']))
print("DEGRADED (" + str(len(cls_map['DEGRADED'])) + "): " + str(sorted(cls_map['DEGRADED'])))
print("FLAPPING (" + str(len(cls_map['FLAPPING'])) + "): " + str(cls_map['FLAPPING']))
print("WARNING (" + str(len(cls_map['WARNING'])) + "): " + str(cls_map['WARNING']))
print("HEALTHY count: " + str(len(cls_map['HEALTHY'])) + " -> " + str(sorted(cls_map['HEALTHY'])))
print("NO_DATA (" + str(len(cls_map['NO_DATA'])) + "): " + str(cls_map['NO_DATA']))

sig_set = sorted(cls_map["CRITICAL"] + cls_map["FLAPPING"] + cls_map["DEGRADED"])
sig_str = json.dumps(sig_set, sort_keys=True)
cur_hash = hashlib.sha256(sig_str.encode()).hexdigest()[:16]
print("")
print("CURRENT HASH: " + cur_hash)
print("PREV HASH:    e27c0ac60367e7e5")
print("MATCH: " + str(cur_hash == "e27c0ac60367e7e5"))

sorted_d = sorted(
    [(n, details[n]["ldays"]) for n in cls_map["DEGRADED"]],
    key=lambda x: -x[1]
)
print("")
print("Top-5 stalest DEGRADED:")
for n, d in sorted_d[:5]:
    print("  " + n + ": " + ("%.1f" % d) + "d (sr=" + ("%.2f" % details[n]['sr']) + ")")

# Report all skill names + their last-success days to ensure none are >3d with status failed
print("")
print("Any CRITICAL candidates by days_since_last_success >=3 with status=failed? (should be none):")
for n, d in details.items():
    if d["status"] == "failed" and d["ldays"] >= 3:
        print("  " + n + " ldays=" + str(d["ldays"]))

# Print the full details for verification
print("")
print("Full per-skill (first 10 DEGRADED):")
for n in sorted(cls_map["DEGRADED"])[:10]:
    d = details[n]
    print("  " + n + " sr=" + ("%.2f" % d["sr"]) + " cf=" + str(d["cf"]) + " status=" + d["status"] + " ldays=" + ("%.1f" % d["ldays"]))
