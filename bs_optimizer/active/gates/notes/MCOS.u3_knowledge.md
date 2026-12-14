# MCOS.u3: knowledge audit (knowledge role, dispatcher fork, job 20261214-060241_MCOS.u3_audit_582b)
CONTRACT: bs_optimizer/theory/inbox/MCOS.u3.md md5 a6d34fad5f00b0af5b8a87c4d20d8292
HEAD: 50df9766 (job made at 55806237)
DECISION: does F4's along-ḡ figure stay on record as a fraction of |ḡ|, or is it corrected?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
No §0–§1 ruling and no §8 non-result is touched: the note reads one line of a measurement script and says nothing about a step, the cap, R, more than one step or the final loss.

## First item, R-H0b: NOT_MEASURED (the answer is on no record)
Searched: knowledge/INDEX.md, ASSETS.md and SUMMARY.md (F4, F22, DF81, xmodel lines); F4, F22, DF81; knowledge/history (the figure's earlier text); records/facts/mcos_ce.json difference 3; $SCRATCH/hn_logs/held and node for saved xmodel output (only copies of the script found).
- F4.md, F22.md, DF81.md and SUMMARY.md record the two readings as disagreeing and unexplained. No record reads bench/xmodel.py's formula. No run is asked and none is remade.

## Checks
- bench/xmodel.py md5 e26d0094: L121 divides ((m − gL)·gL) by |gL| once; L156 prints it with %+.2g; |gL| is not printed. The printed number is in gradient units. F4's "of |ḡ|" is not supported by the script.
- Published soap.py md5 d90c23e2 keeps exp_avg in the projected basis (L157–L167, re-rotated at a refresh L274, L307), so xmodel.py L111 compares m and ḡ in one basis. F4's error ratio 0.20 is not touched by the correction.
- k = 105: |g_D| 0.175184 and c/S 0.020 agree with DF81; the −0.978 is the uncorrected a of results.json (md5 cf4f5dce); DF81's −0.98 is c/S − 1.
- knowledge/history/F22_2026-12-14_before_DF81.md L12 derived |m| ≈ 20 |ḡ| from the percentage reading. DF81 had already measured that it is not so; the unit reading gives the cause. No current page carries the derivation.

## Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. The relative component is stated as unknown (L25, L32).
R-H11: PASS. F4 one seed, one state; DF81 one seed, labelled preliminary.
R-H12: PASS. Script md5, results.json md5; F4's run commit and pre-rename file stay "not recorded" / "not kept".
R-H14: PASS. First task on this difference.
R-H15: PASS. Only the third clause of knowledge/SUMMARY.md L123 is answered; its two other clauses stay REQUESTED (R20).
R-S1: PASS. "Mode" is not used.
R-S2: PASS. L32 keeps that the two runs are not shown to agree.

## Wording (non-blocking; knowledge applies at the merge)
W1. F4's new text is a reading of the code, not a saved value: write it as "printed as −0.01 to −0.08 per tensor in gradient units (read from bench/xmodel.py L121 of the kept file; output not saved, pre-rename file not kept; |ḡ_t| not saved, so no fraction)". Keep "negative in the tensors' range: m holds less along ḡ than ḡ does" only as far as the sign goes; F4's relative size is unknown.
W2. The list of places also needs knowledge/INDEX.md L130 (DF81 line: "disagrees with F4's along-ḡ reading") and DF81.md "Open. (3) F4 against c/S".

QUOTE: bs_optimizer/theory/inbox/MCOS.u3.md | It has the units of the gradient.
QUOTE: bs_optimizer/theory/inbox/MCOS.u3.md | So this does not give F4's relative component, and does not say the two runs agree on it.
QUOTE: bs_optimizer/knowledge/facts/F4.md | the difference is not explained and this run cannot be re-read.
R-H0b: NOT_MEASURED
ROW: PASS
VERDICT: PASS

## Correction (appended)
In the rows R-H2 and R-S2 above, the sentence cited as L32 is on L33 of the contract. Verdict unchanged: PASS.
