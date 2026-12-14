# LSORD.u3.u1: active audit (dispatcher fork of the active expert, job 20261214-105922_LSORD.u3.u1_audit_13b2, 2026-12-14)

HEAD: 3095a914
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.u1.md contract_md5=501a79f665dc26025ced7197deaa9937 (verified)
VERDICT: BLOCK (one item, a missing section; no reading, decision or number changes)
Read: the contract; knowledge/facts/DF49, DF50, DF95 (DF48, DF54 parts); closed/INDEX.md L16, L37; the draft record; summary.txt of the three run folders; ce_s{5,6,7}_a1.json and a3.json (CPU read, recomputed); bench/oh1.py at 8b899a1 (line_min and the scale block). No run, no GPU.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | ## Decision (R-H00)
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | So arm 3 minus arm 1 is not an order-2 minus order-1 line effect
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | These runs belong to OH1, closed by the owner

## Checked
- Equal steps: differences -0.0012 / +0.0064 / +0.0265, mean +0.0106, SE 0.0083: reproduced from the jsons.
- Equal flops: +0.0467 / +0.0379 / +0.0392, mean +0.0413, SE 0.0027: reproduced from the summary rows.
- Along the run: 31 / 1 / 0 of 60 below 1: reproduced; seed 5 ratios at the listed k within 0.45 %.
- Negative jvp scales 5 / 8 / 5, zero line scales 5 / 6 / 5 of 60: reproduced. Differences (a), (b) hold in the code.

## Findings

**M1 (must). No Lookups section.** R-H5: "present and accurate, else FAIL" (WORKER_GUIDE §4; the sibling LSORD.u1 and LSORD.u2 contracts have one; LSORD.u3 v1 was blocked for the same).
Fix: add `## Lookups`: theory relied on (THEORY "Scope of 5.13 over several steps", Proposition 5.13, §8(e); BEST_STEP §8); facts with labels (DF49, DF50, DF95, DF69, preliminary); assets reused (the three run folders, oh1.py at 8b899a1), none produced; tried before (OH1 closed, LSORD.u1 and RUN.u5 on hold, LSORD.u2, LSORD.u3) and movement history (from DF95 difference 1; no loop).

## Notes (not blocking)
- N1. A third difference between the arms: at 8b899a1 the jvp cap is one-sided (`if eta > top`), so its negative steps are not capped against the root-test estimate; the line arm searches (0, top) only. Negative jvp steps are "left R or unclassified" where |eta| exceeds the estimate (THEORY §6.1). Say so beside (b).
- N2. Equal flops: neither arm has lr decay (`dec` = 1 for arms 1 and 3), and at SOAP's flop total arm 3 has taken about 131 steps and arm 1 about 155 (600 / 4.58, 600 / 3.88; from the flop ratios, not read per checkpoint). With held-out ratios near 1 at equal steps at seed 5, the equal-flops sign can come from the cost difference alone. One sentence would stop it being read as an order effect.
- N3. R-H0b: DF54's grid (variant, seed 5, pi1) holds a several-step CE order comparison among line k = 2 / 4 / 8 (1.3997 / 1.3961 / 1.4864). It has no order-1 line arm and does not answer this question; name it in Lookups.

## Rubric, active row
- R-H00 PASS: decision (no chain queued), precision, effort, stop named; no order rule is revised from an end loss.
- R-H0a-c PASS: theory not answered (BEST_STEP §8), knowledge partly (the seed-spread test is the new reading), closed tried (OH1) with nothing rerun.
- R-H5 FAIL (M1); the reading itself is not a repeat. R-H6 N/A: no constant enters a decision. R-H8 N/A: no run. R-H10 PASS. R-H13 N/A. R-H14 PASS: opened from DF95 difference 1. R-S3 PASS.

VERDICT: BLOCK

# LSORD.u3.u1: active audit, revision (dispatcher fork of the active expert, job 20261214-112528_LSORD.u3.u1_audit_9773, 2026-12-14)

HEAD: b75f25be
CONTRACT: bs_optimizer/theory/inbox/LSORD.u3.u1.md contract_md5=6947d8649b2248171ff4ab00a0942cf3 (verified)
VERDICT: PASS
Read: the whole contract and its diff against 501a79f6 (96b981d1); the three 501a79f6 audit records; DF50, DF95, DF54 (head and rows); closed/INDEX.md L16, L37; ASSETS L29, L135; summary.txt of the three run folders; ce_s{5,6,7}_a1.json and a3.json (CPU read, recomputed); bench/oh1.py at 8b899a1 (scale and cap lines, by grep); THEORY.md in full (this expert) and its cited lines at 3ed6ae0a. No run, no GPU.

QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | ## Lookups
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | So arm 3 minus arm 1 is not an order-2 minus order-1 line effect
QUOTE: bs_optimizer/theory/inbox/LSORD.u3.u1.md | **Not resolved**: seed variation alone is not excluded, and a zero effect is not shown.

## Checked
- M1 of the first audit is met: the Lookups section is present, with theory, facts, assets, tried-before and movement history. The diff adds that section and changes one line number; no reading or decision changed.
- Recomputed from the jsons: along-run counts 31 / 1 / 0 of 60 below 1; seed 5 within 0.43 % at the listed k; negative jvp scales 5 / 8 / 5; zero line scales 5 / 6 / 5. The table matches the three summary.txt files.
- R-H0p (whole contract): order 2 is called a truncation of the scale rule; the several-step readings are called measurements (BEST_STEP section 8); no end loss revises the order rule; no reference is a bar.

## Notes (not blocking)
- N1. Lookups line pointers are off. At 3ed6ae0a: Proposition 5.13 is L729 (cited L731), the "Scope of 5.13" heading L738 (cited L740), RUN.u5 L741 (cited L743), section 8(e) L903 (cited L905). At b75f25be: 733, 742, 745, 907. The statements are named correctly, so the lookup is unambiguous.
- N2. Equal flops (N2 of the first audit, still open): arm 3 spends 4.58 and arm 1 3.88 times SOAP's flops, so at one flop total arm 3 has taken fewer steps. The 3-of-3 sign can come from cost alone; it is not an order effect, and the contract's "Neither isolates the order" already limits the reading.
- N3 of the first audit (the jvp cap is one-sided) has no effect on the logged steps: none of the negative jvp steps exceeds 0.999 of the logged R estimate. Dropped.

## Rubric, active row
- R-H00 PASS: decision (no chain queued), precision, effort and stop named; small and no run.
- R-H0a-c PASS: theory does not decide it (BEST_STEP section 8); knowledge partly (the seed-spread reading is new); closed tried (OH1), nothing rerun.
- R-H5 PASS (Lookups present; pointer slips in N1). R-H6 N/A. R-H8 N/A: no run. R-H10 PASS. R-H13 N/A. R-H14 PASS: opened from DF95 difference 1; no return. R-S3 PASS.

VERDICT: PASS
