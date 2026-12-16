# Loopback proof report

Generated 2026-12-16T18:17:33+00:00 by `python3 proof.py` (stdlib only, no key, no network).
Input hashes: meko-proof.json `31c226bbb4343300` · eval-recall-v2.json `9551611e4943bda7` · eval-generalization-v26.json `01f7cf33f61e0707`

Seeded demo data in a real Meko datapack. No pilot users claimed.

| Set | Recomputed | Wilson 95% |
|---|---|---|
| frozen24 tuned | 23/24 | 80%–99% |
| holdout12 fresh | 6/12 | 25%–75% |
| holdout2 raw | 9/12 | 47%–91% |
| holdout2 expanded | 10/12 | 55%–95% |

## Checks

- PASS datapack owner grant — 6475d21c-e86e-4dd4-8817-36b0ac4cb123
- PASS 2 shared / 1 private memories — shared=2 private=1
- PASS recall challenge 3/3 incl. absent-decline — PB-SSO rerank=0.9997; PB-EXPORT rerank=0.9999; ABSENT — decline to guess rerank=None
- PASS correction replay: newer fact wins — top=1 hour under support policy v2 (updated memory) score=0.742
- PASS frozen24 tuned recomputed 23/24 — headline 23/24 Wilson95 80%-99%
- PASS holdout12 fresh recomputed 6/12 — headline 6/12 Wilson95 25%-75%
- PASS holdout2 raw recomputed 9/12 — headline 9/12 Wilson95 47%-91%
- PASS holdout2 expanded recomputed 10/12 — headline 10/12 Wilson95 55%-95%
- PASS misses published, not hidden — 12 miss rows in raw JSON
- PASS tuned never blended with fresh — tuned 23/24 vs fresh raw 15/24 reported separately
- PASS grounded abstention: 0 wrong playbooks in 48 raw rows — raw wrong=0/48; expansion wrong=1 (rerank 0.993) — expansion stays behind ambiguity guard
- PASS abstention is the failure mode, not hallucination — 11 misses declined (NONE) across 60 rows; 8 correct hits under rerank 0.5, so no rerank threshold is claimed
- PASS regression floor holdout3_fresh >= 6/12 — holdout3_fresh 3->6/12 (floor 6)
- PASS regression floor holdout12 >= 8/12 — holdout12 6->8/12 (floor 8)
- PASS regression floor holdout2_raw >= 9/12 — holdout2_raw 9->9/12 (floor 9)
- PASS regression gate: 0 wrong playbooks after symptom cards — 0 wrong of 36 rows; misses still decline, never guess

Verdict: 16/16 checks pass. Weak point stays visible: fresh-wording recall (6/12) is what a pilot must replace. Failure mode is abstention (declining), not wrong-playbook answers: 0/48 raw rows. Regression gate floors: holdout3_fresh 3->6/12 (floor 6); holdout12 6->8/12 (floor 8); holdout2_raw 9->9/12 (floor 9).
