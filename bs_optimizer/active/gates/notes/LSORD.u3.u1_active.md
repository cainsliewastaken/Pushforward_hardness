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
