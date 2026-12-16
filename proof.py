#!/usr/bin/env python3
"""Loopback judge proof run: recompute every headline number from raw rows.

No API key, no network. Reads the same JSON the website shows, recomputes
scores from per-case rows, checks the gates, hashes inputs, and writes
PROOF-REPORT.md. Exit 1 if any check fails. Seeded data, labelled as such.
"""
import hashlib, json, math, pathlib, sys
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
def load(name):
    raw = (HERE / name).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()[:16]

def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    m = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return (max(0, c-m), min(1, c+m))

checks = []
def check(name, ok, detail):
    checks.append((name, bool(ok), detail))

proof, h1 = load("meko-proof.json")
ev, h2 = load("eval-recall-v2.json")
gen, h3 = load("eval-generalization-v26.json")

# 1. Meko datapack state recorded from real calls
check("datapack owner grant", proof.get("grant") == "owner", proof.get("datapack_id",""))
check("2 shared / 1 private memories",
      proof.get("collective_memories") == 2 and proof.get("private_memories") == 1,
      f"shared={proof.get('collective_memories')} private={proof.get('private_memories')}")
rc = proof.get("recall_challenge", [])
check("recall challenge 3/3 incl. absent-decline",
      len(rc) == 3 and all(r.get("pass") for r in rc),
      "; ".join(f"{r['expected']} rerank={r['rerank_score']}" for r in rc))
corr = proof.get("correction_replay", {})
check("correction replay: newer fact wins",
      corr.get("pass") is True and "1 hour" in corr.get("retrieved_top", "")
      and corr.get("updated_at", "") > corr.get("created_at", ""),
      f"top={corr.get('retrieved_top')} score={corr.get('score')}")

# 2. Recompute eval scores from raw rows, never trust the headline
sets = [("frozen24 tuned", ev["frozen24"]), ("holdout12 fresh", ev["holdout12"]),
        ("holdout2 raw", ev["holdout2"]["raw"]), ("holdout2 expanded", ev["holdout2"]["expanded"])]
lines = []
for label, s in sets:
    cases = s.get("cases", [])
    k = sum(1 for c in cases if c.get("correct"))
    lo, hi = wilson(k, len(cases))
    check(f"{label} recomputed {k}/{len(cases)}",
          k == s.get("correct") and len(cases) == s.get("n"),
          f"headline {s.get('correct')}/{s.get('n')} Wilson95 {lo:.0%}-{hi:.0%}")
    lines.append(f"| {label} | {k}/{len(cases)} | {lo:.0%}–{hi:.0%} |")
misses = [(label, c) for label, s in sets for c in s.get("cases", []) if not c.get("correct")]
check("misses published, not hidden", len(misses) > 0, f"{len(misses)} miss rows in raw JSON")
fresh = ev["holdout12"]["correct"] + ev["holdout2"]["raw"]["correct"]
check("tuned never blended with fresh", ev["frozen24"]["correct"] == 23 and fresh == 15,
      f"tuned 23/24 vs fresh raw {fresh}/24 reported separately")

# 3. Grounded abstention (JarvisAI round): a miss must decline, never serve
# the wrong playbook. Wrong-playbook = retrieved a different playbook than
# expected (NONE = abstained). Rerank alone cannot gate: correct hits exist
# at rerank 0.000 and the one wrong hit scored 0.993, so citation +
# applicability conditions, not a score threshold, carry the safety claim.
raw_sets = sets[:3]
def wrong(cases): return [c for c in cases if c["got"] not in (c["expected"], "NONE")]
raw_wrong = [c for _, st in raw_sets for c in wrong(st["cases"])]
exp_wrong = wrong(ev["holdout2"]["expanded"]["cases"])
abstain = [c for _, st in sets for c in st["cases"]
           if c["got"] == "NONE" and c["expected"] != "NONE"]
low_correct = [c for _, st in sets for c in st["cases"]
               if c["correct"] and c.get("rerank") is not None and c["rerank"] < 0.5]
check("grounded abstention: 0 wrong playbooks in 48 raw rows",
      len(raw_wrong) == 0,
      f"raw wrong={len(raw_wrong)}/48; expansion wrong={len(exp_wrong)} "
      f"(rerank {exp_wrong[0]['rerank']:.3f}) — expansion stays behind ambiguity guard"
      if exp_wrong else "no wrong retrievals")
check("abstention is the failure mode, not hallucination",
      len(abstain) == 11 and len(low_correct) >= 5,
      f"{len(abstain)} misses declined (NONE) across 60 rows; "
      f"{len(low_correct)} correct hits under rerank 0.5, so no rerank threshold is claimed")

# 4. Failure-focused regression gate (JarvisAI v28): the plain-language
# symptom-card fix must never silently regress. Floors are the measured
# after-fix scores; any future datapack edit that drops a set below its
# floor, or serves a wrong playbook, fails this run (exit 1).
floors = {"holdout3_fresh": 6, "holdout12": 8, "holdout2_raw": 9}
after = gen["after_symptom_cards"]; base = gen["baseline"]
gate_rows = []
for name, floor in floors.items():
    cases = after[name]["cases"]
    k = sum(1 for c in cases if c.get("correct"))
    gate_rows.append(f"{name} {base[name]['correct']}->{k}/{len(cases)} (floor {floor})")
    check(f"regression floor {name} >= {floor}/12",
          k >= floor and k == after[name]["correct"] and k >= base[name]["correct"],
          gate_rows[-1])
gen_wrong = [c for name in floors for c in after[name]["cases"]
             if c["got"] not in (c["expected"], "NONE")]
check("regression gate: 0 wrong playbooks after symptom cards",
      len(gen_wrong) == 0,
      f"{len(gen_wrong)} wrong of 36 rows; misses still decline, never guess")

failed = [c for c in checks if not c[1]]
report = ["# Loopback proof report", "",
          f"Generated {datetime.now(timezone.utc).isoformat(timespec='seconds')} by `python3 proof.py` (stdlib only, no key, no network).",
          f"Input hashes: meko-proof.json `{h1}` · eval-recall-v2.json `{h2}` · eval-generalization-v26.json `{h3}`", "",
          "Seeded demo data in a real Meko datapack. No pilot users claimed.", "",
          "| Set | Recomputed | Wilson 95% |", "|---|---|---|", *lines, "",
          "## Checks", ""]
report += [f"- {'PASS' if ok else 'FAIL'} {name} — {detail}" for name, ok, detail in checks]
report += ["", f"Verdict: {len(checks)-len(failed)}/{len(checks)} checks pass. "
           "Weak point stays visible: fresh-wording recall (6/12) is what a pilot must replace. "
           "Failure mode is abstention (declining), not wrong-playbook answers: 0/48 raw rows. "
           "Regression gate floors: " + "; ".join(gate_rows) + "."]
(HERE / "PROOF-REPORT.md").write_text("\n".join(report) + "\n")
print("\n".join(report))
sys.exit(1 if failed else 0)
