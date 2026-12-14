# Tb.u2.u3.u1: active audit (dispatcher fork of the active expert, job 20261214-130130_Tb.u2.u3.u1_audit_2e85, HEAD 085fde55)
Contract: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md, contract_md5 2ce3e971cced17a051fc3e4a185fd4a9 (md5sum checked). Not the author. The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state per loss; nothing about the best step, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md
DECISION: whether the label noise of the two losses gets a test as the cause of the CE and MSE difference; answer "no test"

## Checked
- 8.14x, 6.36x, 1.87x, 1.59x, the MSE iterates and Delta_1000, loss_D 10.9762, the CE values and the 0.0012/0.00015/0.114/0.071 changes agree with DF86, DF90, DF104, DF114. The four results.json md5s agree.
- 2.88 and 3.71; P_block 55296 and 26848 (they sum to the bench's P = 82144, block lists from the groups key); 0.135, 0.066, 0.0084, 0.0041; 13.5, 6.6, 0.84, 0.41 (n = 64*32, 1024*32; NOISE 0.1, T 32): recomputed, agree.
- Item 1: G_D depends on the inputs only, the noise enters g_D linearly, the cross term has mean zero and the noise term is sigma^2 rank/(2n). Holds.
- Item 2: with the causal mask the label terms are martingale differences; E xi' W xi = tr(W Gbar_q)/n for W fixed without D. Holds. q = p and W = Gbar^+ are correctly marked as a model, and the step to D's own G_D^+ is correctly not claimed.
- Cites THEORY.md L452 (Lemma 4.11) and L216 (2.8b), DF114.md L18, DF104.md L20, closed/INDEX.md row Tb: say what is cited. No earlier work on the label-noise part found (grep of knowledge/INDEX, facts, ASSETS, closed/INDEX).

## Row
- R-H00 PASS: decision, precision, effort small, result stated; identities and arithmetic on saved output, no run.
- R-H0a-c PASS (partly, partly, not_tried). R-H0p PASS (iterates and converged values kept apart in the premise; item 3 is a reading).
- R-H5 PASS. R-H6 PASS (no threshold). R-H8 PASS (no run, no prediction owed). R-H10, R-H13 N/A. R-H11 PASS (1 seed, one state per loss, one draw per size, post hoc). R-H14 PASS (cause recorded open). R-S3 PASS (revive trigger is Tb.u2.u3's).
ROW: PASS

## Not blocking (for the merge into THEORY and knowledge)
- N1: item 1's "under 2 %" is wrong against the fall it is set beside. 0.135/(7.105 - 3.810) = 4.1 % and 0.066/(4.718 - 2.960) = 3.7 %. It is under 2 % of Delta*(64) (0.135/7.157 = 1.9 %, 0.066/4.730 = 1.4 %). The merge should say "about 4 % of the iterate's fall, under 2 % of the N = 64 value". The conclusion does not change.
- N2: "MSE's fall with N is in the signal term" is not part of the [exact] identity. Delta*(1024) is known only from below (the iterate) and above (loss_D), so it is a reading on the iterates at 250. The THEORY bullet should take the identity and the bound as exact and this sentence as a reading.
- N3: item 3's "size up to P_block/(2n)" is the size under item 2's model (q = p, W = Gbar^+), not a bound on the in-sample CE value. Knowledge should record it as a candidate under that model, with q = p not shown at this state.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md | Result: **no test.** No decision reads the factor

DECISION: Tb.u2.u3.u1 closes from saved output with no run; audit row PASS
