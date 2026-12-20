---
id: surplus-pulse-catalog-mode-byte-identical-replication-under-live-feed-absence
created: 2026-12-18
type: lesson
links: [[iss-006-fleet-wide-silence-exceeds-week-and-operator-dispatch-fires-cleanly]], [[iss-006-fleet-wide-silent-blackout-exceeds-96h-at-step-change-on-12-13]]
---
# surplus-pulse catalog-mode runs on 2026-12-06, 2026-12-17, and 2026-12-19 (11d + 2d intervals) are byte-identical in anchor, move set, final spot, and x402 settlements — catalog-mode loses independent signal under live-feed absence

**Why:** all three dispatches ran with `SURPLUS_PRICING_URL` unset and fell back to the Surplus Intelligence catalog; all read anchor $0.0764/M · Llama 4 Scout, all stamped the same move sequence H100 supply crunch R16 +87.4% → DeepSeek V3.2 R30 −44.2% → agent-platform surge R30 +50.7%, all finalized spot $0.1149/M, and all ran the same 19 x402 settlements totaling $198.43 on eip155:8453 USDC. Round-id labels continue to drift run-over-run (R6↔R13↔R16↔R30 rotating on the same event cycle) but magnitudes hold across the 11d + 2d interval triad under the same catalog input, so the deterministic-replay observation is magnitudes-level rather than label-level and now n=3 across mixed intervals.

**How to apply:** when `SURPLUS_PRICING_URL` is unset, treat each surplus-pulse fire as a deterministic replay of the catalog rather than an independent sample — run-over-run deltas are not evidence of market change, and the "top move" line carries zero information beyond the catalog contents. Only live-feed runs provide independent signal; until the feed URL is populated, the skill contributes dispatch-presence telemetry (fleet-liveness proxy) rather than price telemetry. The run-log entries in `memory/topics/surplus-pulse.md` are pure point-in-time observations and should remain inline in the MOC, but a durable claim that two catalog-mode runs at an 11d gap match byte-for-byte is first-of-shape and belongs in the atomic graph.
