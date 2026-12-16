# Loopback — ContextCon submission pack (ready, not submitted)

Status: prepared 17 Dec 2026. **Submit only after owner ACC.**
Deadline: 18 Jan 2027 14:59 WIB (HackerEarth page lists submission close
17 Jan 2027 23:59 IST). Registered as Developer, VexorHQ,
GitHub https://github.com/VexorHQ.

## Paste-ready fields

**Project name:** Loopback

**Tagline:** Support agents that never solve it twice.

**Live demo:** https://vexorhq.github.io/loopback/?v=53

**Repository:** https://github.com/VexorHQ/loopback

**Video (43s draft, under the 5-minute limit):**
https://vexorhq.github.io/loopback/loopback-demo.mp4

**What it does:** Loopback turns resolved support cases into verified,
outcome-gated playbooks stored in a real Meko datapack. Before a remembered
fix is reused, applicability conditions (product, version, scope, freshness)
are checked; near-miss and stale playbooks are refused, absent knowledge
declines instead of guessing, and every answer carries provenance (playbook,
source case, scope, sync date). Verified playbooks are promoted to shared
collective memory; stale ones stay private/retired.

**Meko usage (real, not mocked):** Loopback datapack
`6475d21c-e86e-4dd4-8817-36b0ac4cb123` (owner grant). playbooks.md indexed
in the knowledge base; 3 playbook memories via MCP `memory_add`; 2 verified
promoted to shared collective memory via REST, stale PB-WEBHOOK kept
private. `context_search` recall: PB-SSO rerank 0.9997, PB-EXPORT 0.9999;
absent question returns empty KB with a do-not-guess hint. A correction
replay (teach, update, paraphrased ask) shows the newer memory winning.
Browser reads a synced proof snapshot; the API key never ships to the
browser.

**Evidence judges can recompute:** `python3 proof.py` (stdlib only, no key,
no network) recomputes every headline from raw rows and writes
PROOF-REPORT.md — currently 16/16 checks pass, input hashes included.
Fresh-wording recall is the weak point and is shown, not hidden: tuned
frozen24 23/24 kept separate from fresh holdouts 6/12 and 9/12 raw
(10/12 expanded). Grounded abstention: 0 wrong playbooks in 48 raw rows;
the failure mode is declining, not hallucinating. 12 miss rows published.

**Honest limits:** seeded demo data in a real datapack; no pilot users yet
(pilot protocol in PILOT.md: 3 agents, 20 real tickets, baseline vs
Loopback); video is a TTS-narrated draft (43s, 1080p, current UI). Pilot readiness panel + downloadable pilot pack are live in Playbooks; pilot has not started.

## Checklist before pressing submit

- [ ] Owner ACC to submit
- [ ] Final video cut approved (or draft accepted as-is)
- [ ] Live URL loads v53, repo public, proof.py passes from a fresh clone
- [ ] Fields above pasted, team/registration confirmed on HackerEarth
