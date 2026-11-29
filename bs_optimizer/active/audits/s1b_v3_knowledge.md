# Knowledge-admin delta audit: A1 stage 1b, contract v3 and predictions v3

Auditor role: knowledge admin (charter §7). I did not write either file. This is a delta audit against `active/audits/s1b_v2_knowledge.md`. Read-only; no programs run.

Audited (md5 checked, both match):
- `active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md` 75be2b1b7e27eea15f9ce8dc6ab55a7a;
- `active/inbox/2026-11-28_2430_worker_A1-stage1b-predictions-v3.md` c24a892894da9eecec3a8afa121d8db0, committed at 3b224df (HEAD; `git show HEAD:` gives the same md5; clean).

Method: diffed against v2 (a938de92…) and predictions v2 (c3228b8a…). Checked against `knowledge/soap/FACTS.md` (06f4741c…) and the 1a `run.log` / `results.json` (b4d03042…).

VERDICT: PASS

## v2 items

| Item | v3 | Status |
|---|---|---|
| Fix 1 (R-H2): contract §6 "left the root-test R (an estimate)" | "in 1a it left the root-test estimate within its first block (F12)" | **fixed** |
| Fix 2 (R-H2): P11 basis "put outside R" | "pcg2 2.879, outside the root-test estimate, and `lbmin` 2.831, undetermined by it (F12)" | **fixed** |
| K1: P2 central value against its basis | P2 re-derived from both orders, with the stated E0 factors (below); v2's P2/P4/P6 are frozen and scored as written (theory B4) | **fixed** (the arithmetic now follows the basis; whether the factors are right is for the theory admin) |
| R-S2 (soft) | the same two lines | **fixed** |

## R-H2: no root-test value called R: PASS

A grep for "root-test R", "R (an estimate)", "inside/outside/left R" finds only two lines, and both use the exact object. Contract l.37 is the reference "inside R". Predictions P5 reads "$\hat m>1$ … outside R if G′ holds". Contract l.116 ("No root-test radius … is used as the edge of R") and predictions l.15 state the rule.

## Pins: PASS

- `YPREDMD5`=c24a892894da9eecec3a8afa121d8db0 in the smoke command, which equals the committed v3 file. The wrapper aborts unless the file is committed at HEAD and unchanged.
- **`YH1MD5`**: the wrapper aborts unless the merged H1 v3 is in `theory/` at HEAD with the pinned md5. The inbox copy is pinned now: 644f929fc744f3643f58da00624099a7, checked, matches. H1 v3 is **not yet merged** (`theory/` holds only DESIGN, README and TOOLS). So `YH1MD5=<merged copy>` cannot be filled yet, and the contract cannot run until the theory admin merges H1 v3. That is the stated order (status line), not a defect. At the merge, the main agent must set `YH1MD5` to the merged file's md5, which differs from 644f929f… if the merge edits the text.
- Unchanged and still correct: `YRESMD5` b4d03042…, the tensor and `coeffs/` manifest checks, the `YINA`/`YAMD5` chain, BEST_STEP 38405903…, `l2bar.py` 1f8e0722…, `l2fast.py` ac4a4f0d….

## Cited numbers (changed lines only)

| Place | Cited | Check |
|---|---|---|
| P2 | D 2.560/2.447, F 2.618/2.451 ÷ 1.050/1.032 = 2.438/2.371, 2.493/2.375 | inputs match F10 and run.log (2.56017/2.44649, 2.61818/2.45145); arithmetic correct |
| P4 | 0.8389/0.8394 ÷ 1.029/1.022 = 0.815/0.821 | match (F12; run.log 0.838944/0.839419) |
| P5 | 1.0125/0.9184 ÷ 1.029/1.022 = 0.984/0.899 | match |
| P6 | 0.207–0.210 / 0.201–0.204 ÷ the growing factors | run.log 0.207206, 0.207626, 0.209591 / 0.200987, 0.204173, 0.201817: match. ÷ gives 0.201–0.204 / 0.197–0.200 |
| P3a | tanh1 0.396, tanh0 0.258, smx1 0.247 (estimates) | F10 l.277: match |
| P11, P12 | 2.879, 2.831, 0.34; 73–95%, 2.965, 0.08 | unchanged from v2: match |
| Lookups | F10–F13 FACTS 252–321; STATUS.json l.10, 11 | still valid (FACTS unchanged since the reword, 321 lines) |

## Other knowledge items

- **R-H11: PASS.** Both files carry the label "1 seed (5), 1 state, preliminary".
- **R-H12: PASS.** The pins are above. The facts to be produced get a new id and do not supersede F10. Smoke outputs go to no inbox.
- **R-H14: PASS.** A1 stays in `active/` with new content (v3, H1 v3, predictions v3). Lemma E0 from the closed A1-T-asym is used only for the estimator's bias, within C9's scope (cross-check, no estimator study).
- **R-S1: PASS.**

## Notes (not blocking)

1. P6's range is 0.19–0.20, but the order-24 corrected values are 0.201–0.204, just above it. P2 treats order 32 as the bound, and P6's central value 0.197 follows order 32, so this is consistent. The theory admin may want the range to state that it follows order 32.
2. Stale wording that the contract leaves for the active admin: A1 l.135, 137; OH6 l.104, 171, 173. Also the titles of `active/A1-T-rootlin.md` and its `STATUS.json` entry ("Root-test R against the linearised R").
