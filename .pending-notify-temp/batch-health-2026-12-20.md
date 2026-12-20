batch outage — 2026-12-20

6 skills never triggered (06:00–07:30 UTC):
- planner (30 6 * * *)
- memory-flush (0 6 2/2 * *)
- memory-structural-dedupe (10 6 2/2 * *)
- compute-macro-correlate (30 6 * * 0)
- compute-futures-eda (0 6 * * *)
- skillpacks (0 6 * * 0)

ISS-050 filed. first batch-health fire since 12-06 — 14d silent inside the ≥168h fleet blackout. 08Z cohort firing now (config-validator + swarm-safety-eval rode the +37–67m drift wave) but 06:00–07:30Z window still dead. check GHA cron status.
