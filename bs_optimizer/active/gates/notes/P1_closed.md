# Closed admin gate: P1, MSE scale rule × cap (active admin as proposer)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` (md5 c1c3805c760c4d62ce7821025cbc7d93). Auditor: closed admin, calibrated this session; not the author.

R-H0c: NOT_DONE_BEFORE
- No arm without the cap has been run on MSE. The capped OH1 v2 MSE arms are cited, not rerun. The difference (cap removed) is stated, and the diagnostics show why it can change the answer (the jvp arm was held at the cap on most of the steps where the gap opens). Nothing in closed/ covers this. Not flawed by design: the multi-step effect of the scale rule is not decided by the theory (BEST_STEP §8).

ROW: FAIL (one item, a one-line fix)
- R-H0c: NOT_DONE_BEFORE.
- R-H9: PASS. "OH1 is on hold; this does not settle it." No closure.
- R-H14: PASS. No move is proposed.
- R-H5: **FAIL.** This is the same gap I found and saw fixed in OH1-r3. Decision arms 3–4 are gain=pi1 with gnd transport, which is OH3's object (transport + measured gain, on hold). Arms 3 against 1 and 4 against 2 are OH5's comparison (measured gain against SOAP's β₁, on hold). P1 cites OH1 and OH2 only (grep: no "OH3", no "OH5"). The SUMMARY quote and the [OH2] control labelling are correct.
- R-H1: PASS. The objects are named (OH1 v2's scale rules; decision arms = the OH1-r3 object). Condition for the code audit: arms 1–2 isolate the cap against v2's arms only if lean=1 and jsub=32 leave v2's step unchanged. oh1.py says "unchanged up to rounding"; confirm this on a short paired run, or the pairing is not a cap-only difference.
- R-H3: PASS. The order-2 line scale and order-1 jvp are stated, with k a parameter.
- R-H4: PASS. Published SOAP at MSE 0.015 (F1c), in-run per seed, one flop count.
- R-H11: PASS. 3 seeds on MSE, where seed variance is large (F1c); paired by seed; labels preliminary.

QUOTE FILE: bs_optimizer/closed/SUMMARY.md
QUOTE: No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: ## OH3. Transport + measured gain
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: | 3 | **decision** | gain=pi1, eta=jvp, edge=none | 8.91 |

Fix: in R-H0c and in Lookups, add "OH3 and OH5 (on hold): the decision arms contain OH3's object, and arms 3–4 against arms 1–2 are OH5's comparison. This task settles neither (the components are not tested alone on published SOAP; one bench size)."

---
# Delta: P1 rev 3 (md5 6793128d980bbac55b63726f9a0b3edd)
R-H0c: NOT_DONE_BEFORE.
ROW: PASS. R-H5 is now PASS: OH3 and OH5 are cited in R-H0c (lines 40–41) and in Lookups (line 78), with why P1 settles neither. The arms 1 vs 3 number is labelled side-by-side, not an OH5 result. R-H1 is PASS: the lean/jsub reproduction check (20 MSE steps, ≤1e-6 relative, stop if it fails) is now a precondition. The other items are unchanged and PASS.
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md
QUOTE: This settles neither.

---
# Closed admin instance c3 (closed_admin:c3), 2026-11-29: re-audit. **This supersedes every earlier closed-instance verdict in this note** (that instance is retired after the CAL12 key dispute was upheld). Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P1.md` (HISTORY AUDITOR, parallel). The cited lines were re-read by me.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` (md5 6e02f8a44913b68cef90f09b427f08a2).
Decision (from the contract): how the MSE contract for OH1-r3 sets its scale.
Audited: P1 rev 7.1 (proposals copy, md5 6e02f8a4…). The inbox copy (80e0284b…, rev 6.x) was used only for the diff. Arm 2 (gain=pi1) is dropped, and arm 1 and the reproduction arm run lean=0. Both are confirmed.
- R-H0c: NOT_DONE_BEFORE, with findings. No cap-free OH1 v2 MSE arm has been run. But OH1 is now held by the owner until P3 (ON_HOLD:36: "derive the memory gain estimator before any further OH1 run"; STATUS.json OH1 next). P1's decision is "how the MSE contract for OH1-r3 sets its scale" (F:9), i.e. it feeds an OH1 run, and P1 does not mention the hold (grep: no "P3", no ON_HOLD:36). Fix: quote the hold, and either say why a gain=const cap test is outside "any further OH1 run" or get the owner's yes. Repoint the decision to OH1 v4's MSE contract after P3, with one line on why the result carries over under a derived gain. Also F:42 understates the cap. It is a batch root-test value carried between refreshes by the order-1 rescale R_last|z_1(u_last)|/|z_1(u)| (bench/oh1.py), so say so. F:23 should say "until ARMSET=p1 is committed and code-audited".
- R-H9: PASS (no closure; "does not settle OH1"). R-H14: FAIL (stale history). F:88 says "OH1 (on hold → revived; new content each time)" and omits the owner's hold for P3. Fix: give the current OH1 history.
- R-H5: FAIL. F:86 still says that OH3/OH5 "objects and comparison appear here", which contradicts F:44 now that arm 2 is dropped. Add ON_HOLD:36 to "Tried before".
- R-H1: FAIL. The arm-1 estimators SOAP's Kronecker basis as G's eigenbasis and 1/λ̂ as G⁺ are not named as stand-ins. The carried root-test cap is given with no error. If the v2 line arm often stepped past the fresh estimate, the comparator is "φ₂ under a carried batch estimate of ρ", not O5's object.
- R-H3: FAIL. ktr=1 (gnd transport), direction order 1 (DESIGN §1), G diagonal in SOAP's basis and kR=24 are not stated as parameters (only line order k is).
- R-H4: PASS (published SOAP at MSE 0.015, F1c, preliminary; one flop count). R-H11: PASS (3 seeds, paired, labelled preliminary).
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | derive the memory gain estimator before any further OH1 run
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=6e02f8a44913b68cef90f09b427f08a2 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Closed admin c3 (closed_admin:c3): delta re-check of P1 rev 8 (md5 53702b7c4e442e6a400e3b1ed9368ab8), 2026-11-29. Supersedes my rev-7.1 verdict above. Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P1_r8.md`. I re-read lines 6, 71 and 78.
- **On the owner's OH1 hold:** P1 is not stopped by it. The owner decided "Allow P1" (CHARTER.md:385; commit 35fe3e6; STATUS.json): "P1 uses the fixed gain (gain=const) and tests only the MSE scale, so the hold on OH1 (for the gain estimator, P3) does not stop it". My own reading agrees. Taken literally, P1 is an OH1 run, since it runs OH1 v2 code and feeds OH1 v4's MSE contract. But the hold's stated reason is the gain estimator, and P1 uses none. It still needs the four admins, the code audit and the owner's yes for the node.
- **R-H0c: PASS.** The hold is quoted (P1:9, :60). The decision is repointed to OH1 v4, with the carry-over labelled an assumption (P1:10–12). The cap is described as a carried batch root-test value with the rescale (P1:6, :61). The `ARMSET=p1` audit condition is fixed (P1:34). Non-blocking: rev 8 predates the owner's decision, so P1:2, :34, :60 and :107 still ask for the owner's yes under the hold. Cite CHARTER.md:385 at P1:60 and align the rest.
- **R-H14: PASS.** The OH1 history (P1:115) is current. The owner's "Allow P1" is a new owner decision under the loop guard, so P1 is not an unchanged return. Optional: add that decision to P1:115.
- **R-H5: PASS.** The old OH3/OH5 contradiction is gone, and ON_HOLD:36 is in "Tried before" (P1:113).
- **R-H1: FAIL (two lines of text).**
  - P1:78 names the operator stand-ins ("SOAP's Kronecker basis taken as G's eigenbasis, and 1/λ̂ as G⁺ on it [stand-ins: G diagonal in SOAP's basis]") but states no error, not even "not measured". R-H1 requires a named stand-in "whose error is stated against the decision's precision".
  - P1:71 still labels the comparator "(O5 inside the root-test estimate of ρ)", which contradicts P1:6 ("φ₂ minimised under a carried batch estimate of ρ(u)").
  - Fix: add "[error not measured; u, and so how often the cap binds, depends on them]" at P1:78, and relabel P1:71 to match P1:6.
- **R-H3: PASS** (P1:79 states ktr=1, direction order 1, G diagonal, kR=24; line order k=2 at P1:14, :71). **R-H9, R-H4, R-H11: PASS** (unchanged).
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | derive the memory gain estimator before any further OH1 run
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=53702b7c4e442e6a400e3b1ed9368ab8 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=53702b7c4e442e6a400e3b1ed9368ab8 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
