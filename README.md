# Loopback — ContextCon

Support agents that never solve it twice. Resolved cases become verified,
outcome-gated playbooks; applicability conditions are checked before reuse.

Live: https://vexorhq.github.io/loopback/?v=25

## Judge proof run

```bash
python3 proof.py   # stdlib only, no key, no network
```

Recomputes every headline score from the raw rows in `meko-proof.json` and
`eval-recall-v2.json`, checks promotion/correction/recall gates, hashes its
inputs and writes `PROOF-REPORT.md`. Exit 1 on any failed check. Misses are
published (12 rows); tuned 23/24 is never blended with fresh holdouts.

## Meko integration (real datapack)

Seeded demo playbooks live in the real **Loopback Meko datapack**
(`6475d21c-e86e-4dd4-8817-36b0ac4cb123`, owner):

- `playbooks.md` uploaded to the knowledge base, indexed (4 chunks).
- 3 playbook memories added via MCP `memory_add`; the 2 verified playbooks
  (PB-SSO, PB-EXPORT) promoted to shared collective memory via
  `POST /promote-memories`; the stale PB-WEBHOOK stays private.
- Proof: MCP `context_search` for "SSO login loops back to sign-in SAML
  Acme Cloud" returns PB-SSO as top knowledge hit (hybrid, rerank 0.9997).
  Counts and IDs in `meko-proof.json`, also stored as a Meko artifact.
- The browser reads the synced `meko-proof.json` snapshot. Live Meko calls
  run server-side with the API key; the key never ships to the browser.

Seeded data, labelled honestly — not real customers. Benchmark: 20 seeded
held-out cases, stateless vs plain RAG vs Loopback.

ContextCon deadline 18 Jan 2027 14:59 WIB. Submit only after owner ACC.

## v9

Meko provenance panel, impact calculator (seeded rates, your inputs),
ablation toggles (condition check / verified gate / retirement),
rubric-labelled guided demo, reproducible benchmark export.

## v10-v13

Dark command center, agent reply draft, command palette, audit pack,
loop lab (replay/fork/rollback/scenarios), memory lifecycle
(private -> verified -> shared -> retired), persistent evidence ledger,
judge view, teal identity.

## v14 proof lab

JarvisAI-suggested proof upgrades, implemented with real Meko calls: recall challenge (SSO rerank 0.9997, export 0.9999, absent question returns empty KB + “do not guess”), source receipts with sync timestamp in `meko-proof.json`, contradiction handling (v3 supersedes v2, history retained), and forget-and-verify on local seeded state. Still seeded data, no real users yet.

## v15-v17

Judge live evaluation, adversarial governance, fixture provenance with computed ablation, and held-out paraphrase eval on real Meko (16 Dec 2026): 3/3 paraphrase top-1 correct (rerank 0.9888 / 0.2599 low / 0.3564 stale-labelled), 1/1 unrelated rejected with no guess. Small seeded eval n=4, misses shown, no real users yet. Raw rows in `meko-proof.json`.

## v18 recall + video draft

JarvisAI critique applied: changes after seeing eval results = tuning, so
fresh holdouts decide. Generic symptom-alias index added to playbooks.md,
re-uploaded to Meko (4 chunks COMPLETED): frozen paraphrase suite
17/24 -> 23/24 (tuned set, labelled). Fresh holdout12 raw 6/12;
holdout2 raw 9/12, intake query-expansion 10/12 with one regression
(multi-category trigger). Novel phrasing remains the weak point; all rows
in eval-recall-v2.json. Demo video draft loopback-demo.mp4
(screenshots + local TTS narration, <5 min) — draft only, final video
after pilot / owner ACC.

## v19 evidence room + intake guard

Evidence room loads eval-recall-v2.json in the browser: tuned frozen set
(23/24) kept separate from fresh holdouts (6/12; 9/12 raw, 10/12 expanded),
Wilson 95% intervals shown, misses-first filterable table with every row.
Judge live evaluation now routes through a scored intake classifier with
word-boundary matching (fixes the "espresso contains sso" substring bug)
and an ambiguity guard: near-equal category scores ask a clarifying
question instead of expanding into the wrong playbook — the exact failure
behind the one expansion regression. Classifier vocabulary was tuned on
the seen eval queries, so its replay score is not a fresh-holdout claim.
71-second demo film draft embedded in the page. Mobile sticky action bar
rethemed dark (was a leftover white blob). Still seeded, no real users,
pilot not run, submit waits for owner ACC.

## v20 visible icon controls

Fixed the invisible sidebar close icon: the dark redesign changed `--ink`
to near-white while the close button kept a white background, producing a
white × on white. Sidebar and command-palette close controls now share a
48px dark icon button with an explicit white, thick-stroke SVG. The command
palette gained a visible close button for touch users, focus moves into the
dialog, Tab is trapped while it is open, Escape/close restores focus, and
number shortcuts no longer fire behind the modal. Applicability check/cross
marks are now SVG icons on dark high-contrast badges instead of text glyphs.
Still seeded, no real users, pilot not run, submit waits for owner ACC.

## v24 grounded abstention (JarvisAI round)

Answers only with a cited memory or "I don't know", measured on the 60 real
Meko eval rows: 0 wrong playbooks in 48 raw rows, 11/12 misses declined
instead of guessing, 8 correct hits under rerank 0.5 — so no rerank
threshold is claimed (the one wrong retrieval scored 0.993 and came from
query expansion, which stays behind the ambiguity guard). proof.py now
16/16 checks including both abstention checks.

## v28 submission pack

JarvisAI round: submission is the blocker, not building. `SUBMISSION.md`
holds paste-ready HackerEarth fields (tagline, demo, repo, 71s video,
real-Meko usage, proof.py evidence, honest limits) plus a pre-submit
checklist. Not submitted; owner ACC required.

## v34 professional redesign
JarvisAI + UI/UX skills: near-black canvas, off-white type, one teal accent,
hairline borders, minimal shadows, strict grid, sticky compact toolbar,
measured-proof panel (metric + source + date), meta labels removed from the
page. Guided tour is a visual spotlight over the real UI; demo video stays a
plain player with no explanation copy.

## v35 professional polish
JarvisAI UI/UX critique applied: tighter typography/density (hero 54px max), 8px spacing grid, teal restricted to primary action + one proof value, pills replaced by standard 10px controls (status badges keep pill shape), plain-text topbar status, activity strip wraps on mobile.

## v36 evidence-first workspace
JarvisAI UI/UX round: unified tokens (#101318/#191e26/#2a313c/#63d6bd), one hierarchy across screens, anchor scroll offset under sticky bars, reduced-transparency and print styles. Seeded data, no pilot claimed.

## v37 visual audit fixes
JarvisAI UI/UX consulted; fixed mobile main column (240px -> full width), hero only on Case view, ledger/provenance overlap, tourbar clipping, tap targets. Playwright 320/390/1440 overflow 0.

## v38 modern redesign + bug audit
Fresh light identity (cool canvas, white cards, teal-indigo accent, dark proof panel + sidebar), replacing the dark command-center look. Full bug audit: render no longer wipes evidence/abstention/miss-replay/judge/fixture state, stale playbooks cannot be promoted, intake match reflects symptom check, fixtures stay frozen after intake/fork, fork persists with unique ids, calculator clamps negatives, palette 1-4 works, corrupt localStorage reseeds instead of crashing, judge input submits on Enter. Verified: Playwright 320/390/768/1440 overflow 0, tap targets >=44px, 76 buttons clicked with no page errors, proof.py 16/16.

## v39 animation + effects detail
Scroll reveal with stagger (MutationObserver re-applies after re-render), proof count-up, animated gradient headline, flowing hero arrows, scroll progress bar, proof-panel glow sweep, activity shimmer, icon/pill pop, toast slide, card spotlight hover, primary shine. Transform/opacity only, strong ease-out, hover gated to fine pointers, all movement off under prefers-reduced-motion. Verified 21/21 (320/390/1440 overflow 0, errors 0, tap targets, drawer, tour, palette, views, reduced motion) + proof.py 16/16.

## v40 3D AI agent model
Procedural canvas 3D agent core in the hero (fibonacci-sphere nodes/edges, orbit rings, glowing core with eyes, pointer parallax, no library). Static frame under prefers-reduced-motion. Verified 21/21, overflow 0 after clip fix.

## v41 smooth + stylish motion
Spring pointer physics on the 3D agent (velocity carried through re-targets, delta-time independent), breathing core, blinking eyes that follow the pointer, orbit satellites with trails, gentle float; pauses offscreen/hidden, static frame under reduced motion. Proof panel tilts gently toward the pointer (pointer-fine only). Nav marker, button lift/press, and view transitions use strong ease-out / spring-feel curves, transform/opacity only.

- v42: sidebar upgrade (grouped Workspace/Proof, live badges, Meko status, collapsible icon rail persisted) + decision trace bilateral symmetry animation (centre spine draw, mirrored staggered cards, node pop; single rail on mobile, reduced-motion safe).

- v43: security audit (CSP + referrer meta, HTML escaping for intake/stored/fetched data, stricter localStorage validation, text-only feed), functional audit 15/15 desktop, demo film rebuilt from current UI (43s, 1080p, captioned, Kokoro narration).

- v44-v48: decision trace geometry locked (solid connectors to node centres, one calm spine highlight, measured symmetry mobile/desktop).
- v49-v51: 3D agent character rebuilt (chunky limbs, volume shading, tap reaction), desktop/mobile bug audit (overflow 0, stacking fixes).
- v52: pilot readiness evidence loop + per-playbook provenance + downloadable pilot pack; pilot not started, no users claimed.
