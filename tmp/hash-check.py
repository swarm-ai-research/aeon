import json, hashlib

degraded = sorted([
  "batch-health","changelog","code-health","compute-futures-eda","compute-macro-correlate",
  "compute-pulse","cost-report","fleet-control","github-monitor","gitlawb-fleet-metrics",
  "goal-tracker","heartbeat","issue-triage","janitor","memory-flush",
  "memory-structural-dedupe","milestone-tracker","notegraph","planner","pr-review",
  "pr-tracker","pr-triage","reflect","repo-revive","self-review",
  "skill-analytics","skill-evals","skill-freshness","skill-graph","skill-health",
  "skill-repair","skill-update-check","skillpacks","stale-content-pr-sweeper","suggest-edges",
  "surplus-pulse","vuln-scanner","workflow-security-audit"
])
d = {"critical": [], "degraded": degraded, "flapping": []}
h = hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()[:16]
print("scheme1 (dict critical,degraded,flapping):", h)

# Same set as sorted list only
sig_list = sorted([] + [] + degraded)
h2 = hashlib.sha256(json.dumps(sig_list, sort_keys=True).encode()).hexdigest()[:16]
print("scheme2 (sorted list):", h2)
