# MCOS.m1: closed audit (closed role, dispatcher fork, job 20261214-055413_MCOS.m1_audit_14c5)
CONTRACT: bs_optimizer/theory/inbox/MCOS.m1.md md5 80c684f5426d187738bde13ae21fa5dd
HEAD: b9e257f6
DECISION: is a second measurement (the transport term age by age over the memory window) run now, before a memory design takes a rule from the rise of the noise share?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
"Anything about more than one step or about the final loss." (§8, not proved). Obeyed where the note marks the cause [open] (L56); see M1 for the one place a reading about the trajectory is rejected.

## First item, R-H0c: NOT_DONE_BEFORE
Searched closed/INDEX.md and closed/SUMMARY.md, knowledge/INDEX.md, DF81, the MCOS contract and notes, MCOS.u1 and MCOS.u3, CHARTER standing holds. No entry factors the rise into the gradient's size against the noise and the lag's size relative to the gradient, and none measures the transport term age by age. The inputs of the factoring (c/S, S, sigma^2, rho_Q) are recorded in DF81, which the note does not cite (W1). OH2, OH3 and OH5 hold the two neighbouring designs (transport, measured gain); none asks why the share rises. MCOS.u1 is closed into this note as its duplicate.

## Row
R-H9: FAIL (M1). No direction is moved to closed/, and the age-by-age measurement is left as a hold with revive triggers, not a closure. But one explanation is written down as rejected on data that do not reject it.
M1 (must). L44 ("does not account for it through the rate", "not proportional to the rate", "falls only because the gradient does"), L47 and the merge text L63 ("the lag is not proportional to the rate") reject the rate / step-length reading of DF81 Open (1). The note's own |l|/phi is 0.19, 0.19, 0.21 at k = 105, 150, 305, while phi falls from 0.83 to 0.49: there the lag follows the rate and the gradient alike (|g|/phi = 0.20, 0.19, 0.22, from S/sigma^2 and sigma^2), and S/sigma^2 carries the whole fall there. Only at k >= 500 does |l|/phi rise (0.36, 0.51, 0.79), and there the lag along g is weakly resolved (MCOS.u1's limit). One seed, one schedule. MCOS.u1 itself keeps the cause [open]. Merged into THEORY.md, the sentence would stand as a reason not to take up the step-length reading.
Fix: say that the rate reading is neither supported nor rejected (lag and gradient both track the rate at k = 105 to 305; the lag falls more slowly than the rate from k = 500; 1 seed, one schedule), and drop "the lag is not proportional to the rate" from the merge text or state it with that range.
R-H14: PASS. First task on the miss; no move back.
R-H5: PASS for repeat (nothing is rerun; no run). Lookups incomplete (W1, W3; citations).
R-H1: PASS. a = c/S and the identity check as algebra (L25); g is the full-data mean gradient.
R-H3: PASS. The sigma^2 at theta_k truncation is named (L50).
R-H4: N/A. Published SOAP is read, not compared.
R-H11: PASS. 1 seed, preliminary, stated (L8, L53).
R-H0p on this row: PASS. No cap, bar or step is at issue.

## Non-blocking
W1. Cite DF81 (the record of this run; its Open (1) is this question) and the REQUESTED bullet at knowledge/SUMMARY.md:123 in Needed? and Lookups.
W2. MCOS.u1 closed as a duplicate on the understanding that this note can take its limit: the SE of a omits the realisation noise of m along g, so item 4 (a late positive past share, seen weakly at k = 500) and the factor 60 at k = 585 are less firm than written. Take the limit into the note, or the duplicate's closure drops it.
W3. Name the neighbouring holds and records: OH2, OH3, OH5 (all stay on hold; nothing here meets a settle condition) and CR56 (the carried prior's alignment, held until BGPRIOR is DONE), which bears on the open why of the past gradients cancelling.
W4. When the note is signed, the age-by-age measurement is a hold (triggers T1, T2); the closed role records its closed/INDEX.md line. D6 is approved_to_run and not run, so T2 is still reachable.

QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | $|\ell|/\varphi$ is 0.19, 0.19, 0.21, 0.36, 0.51, 0.79: not proportional to the rate.
QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | the lag is not proportional to the rate
QUOTE: bs_optimizer/knowledge/facts/DF81.md | is proportional to the past steps, which the rate decay shrinks; not measured
QUOTE: bs_optimizer/theory/inbox/MCOS.u1.md | The cause stays **[open]**.
R-H0c: NOT_DONE_BEFORE
ROW: BLOCK
VERDICT: BLOCK (M1)

Rounding correction to M1: |g|/phi at k = 305 is 0.21 (0.215), not 0.22; the finding is unchanged.

# MCOS.m1: closed audit of the revised version (closed role, dispatcher fork, job 20261214-061505_MCOS.m1_audit_55b6)
CONTRACT: bs_optimizer/theory/inbox/MCOS.m1.md md5 1e224e94cb3e5856a0b5642919d7970e
HEAD: 1f2d4d5c
DECISION: is a second measurement (the change of the gradient age by age over the memory window) run now, before any memory design takes a rule from the rise of the noise share?

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
"Anything about more than one step or about the final loss." (§8, not proved). Obeyed: why the gradient falls and why the past gradients cancel stay [open]; the step-size account of the late past share is marked [reading, not proved].

## First item, R-H0c: NOT_DONE_BEFORE
No closed or held item factors the rise into the gradient against the noise and the lag against the gradient, or measures the gradient's change age by age. New since the last round are the sibling notes, all unsigned: MCOS.u1 closes into this note as its duplicate; MCOS.u2 asks a different question (why the share of the current gradient is small at k = 105 to 305); MCOS.u3 asks about F4's figure. The run's record is DF81, which this version now cites.

## My M1 of the last round
Met. Point 3 (L44), point 6 (L47) and the merge text (L63) now say the rate reading is neither supported nor rejected, by range: lag, gradient and rate are not separated at k = 105 to 305, and the lag along the gradient falls more slowly than the rate from k = 500, where it is weakly resolved. "Not proportional to the rate" and "falls only because the gradient does" are gone. W1 (DF81 and R20 cited, L18) is met.

## Row
R-H9: PASS. Nothing moves to closed/. The age-by-age measurement is left as a hold with revive triggers (L60), the open whys are marked [open] (L56), and the question keeps its REQUESTED R20 line (knowledge/SUMMARY.md:123).
R-H14: PASS. First task on this miss; no move back.
R-H5: PASS. Nothing is rerun; DF81 is cited and what is new is stated.
R-H1: PASS. a = c/S and E = Q + (1-a)^2 S as algebra; the lag is stated on the true mean loss, with Theorem 3.2's term only as the prior's counterpart.
R-H3: PASS. The sigma^2 at theta_k truncation is named (L50).
R-H4: N/A. Published SOAP is read, not compared.
R-H11: PASS. 1 seed, preliminary.
R-H0p on this row: PASS. No cap, bar or step is at issue.

## Non-blocking (with the next edit, or for the closed role after signing)
W2 (still open). MCOS.u1's limit is not in the note. With the noise of m along the gradient, the past share 0.03 at k = 500 (L45, "From k=500") is not resolved in sign, and the factor 60 is rough. L44 also says S has no recorded SE; results.json records one. The merge text prints none of these numbers. MCOS.u1 records the limit, so its closing as a duplicate does not lose it.
W3 (still open). Lookups do not name the neighbouring holds (OH2, OH3, OH5, CR56). None meets a settle condition from this note.
W5. MCOS.u2's revive triggers lead to the same age-by-age replay; if either fires, one run serves both.
W4. After signing, the closed role gives the held measurement its closed/INDEX.md line. T2 has a machine form on D6's state (D6 is approved_to_run, not run); T1 is judged by the standing triggers.

QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | **Whether the lag goes with the rate is not decided.**
QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | is neither supported nor rejected by these numbers
QUOTE: bs_optimizer/theory/inbox/MCOS.m1.md | it holds $S$, $c$, $\sigma^2$, $E/\sigma^2$, $\rho_Q$
R-H0c: NOT_DONE_BEFORE
ROW: PASS
VERDICT: PASS
