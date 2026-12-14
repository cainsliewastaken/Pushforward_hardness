# MCOS.m1: knowledge audit (knowledge role, dispatcher fork, job 20261214-055413_MCOS.m1_audit_6fcb)
CONTRACT: bs_optimizer/theory/inbox/MCOS.m1.md md5 80c684f5426d187738bde13ae21fa5dd
HEAD: b9e257f6
DECISION: is the age-by-age transport measurement run now, before a memory design takes a rule from the late rise of the noise share of SOAP's first moment?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the trend along the trajectory is read from saved states and left [open]; the decayed-rate explanation is marked "reading, not proved".

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md and SUMMARY.md (the MCOS, F4, F22 and transport lines); DF81, F22, DF21, DF64; bso_MCOS/ce/results.json (md5 cf4f5dce).
- The run this note reads is archived as DF81 (knowledge/facts/DF81.md). DF81 holds S, c, sigma^2, E/sigma^2, rho_E, rho_M, rho_Q per state, the derived c/S (the note's a) and |m|/sqrt(S), the reading that a low rho says m lacks the current gradient, the open item "why the noise share rises" with theory's transport reading, and the disagreement with F4's along-g reading.
- Held by no fact: the factoring of the fall of the lag into S/sigma^2 (16.5 times) and (1-a)^2 (3.6 times), a_past, and |l|/phi. That is new arithmetic on saved output; no run is remade.
- knowledge/SUMMARY.md L123 carries the same question (REQUESTED R20).

## Numbers checked against results.json
The table (q, S/sigma^2, a, (1-a)^2, lag/sigma^2, E/sigma^2, rho_E), the factors 60 / 16.5 / 3.6, |l| and |l|/phi (0.797 at k = 585, note 0.79: rounding) and the step-metric S/sigma^2 and (1-a)^2 reproduce. a agrees with DF81's c/S row.

## M1 (must). DF81 and SUMMARY L123 are not cited, and R-H0b's answer is wrong
L18 says "No record splits the rise into its parts" and lists RUNS.md, the score file, F22 and DF21; Lookups (L69) lists F22 and DF21. DF81 is the record of this run and splits E against V and m along g; its Open (1) is this note's question.
Fix: cite DF81 and SUMMARY.md L123 in R-H0b and Lookups, and say what the note adds (the factoring S/sigma^2 against (1-a)^2). Citing DF81 also gives the numbers their code (bench/mcos.py, HEAD c46dfa9c; the note names only the drafting HEAD).

## Non-blocking
W1 (R-S2). L30's SE of a uses S and c only. From S's jackknife SE the realisation noise of m along g is about 0.033, 0.030, 0.031, 0.058, 0.070, 0.089 at the six states, against 0.002 to 0.059 printed. So a_past = 0.03 at k = 500 is not resolved; the positive share holds at 545 (about 2 SE) and 585 (about 4 SE). L45 and point 1 of L42 to L43 otherwise stand.
W2 (R-S2). L44 and the merge text: over k = 105 to 305 |l|/phi is 0.19, 0.19, 0.21, so there the data do not separate "lag follows the rate" from "lag follows |g|"; over 500 to 585 the lag falls more slowly than the rate. State the two ranges.
W3. The merge text calls (1-a)^2 S "the transport term": it is an estimate that holds m's batch noise along g, and it is the quantity on which DF81 and F4 disagree (open). Whether Theorem 3.2 names it is theory's row.
W4. After signing, knowledge updates DF81's Open (1) and the SUMMARY L123 bullet with the factoring.

## Row
R-H0b: FAIL (M1: the record of the run is not found or cited).
R-H0b+: N/A (no design estimate).
R-H2: PASS. E, S, c and Q are named as estimators with their weight sets; the V truncation is stated (W3).
R-H11: PASS. 1 seed, CE, one trajectory, labelled preliminary.
R-H12: PASS apart from M1: the output's md5 is given and every number reproduces from it.
R-H14: PASS. First task on this miss.
R-H15: PASS. No new optimizer difference; the L123 bullet stays REQUESTED.
R-S1: PASS. "Mode" is not used.
R-S2: W1, W2 (soft).

QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | No record splits the rise into its parts.
QUOTE: bs_optimizer/knowledge/facts/DF81.md | V ≈ |m|² says that m's energy is about what independent batch noise alone would give
QUOTE: bs_optimizer/knowledge/facts/DF81.md | (1) Why the noise share rises along the trajectory.
R-H0b: PARTLY_MEASURED
ROW: FAIL
VERDICT: BLOCK (M1)
