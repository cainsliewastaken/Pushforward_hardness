# Tb.u2.m1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-063854_Tb.u2.m1_audit_312d, HEAD 197422d4)
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.m1.md, contract_md5 f175ac498402c8cbb4a6bf40f291e6e0 (md5sum checked, 54 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 statements are labelled a stand-in; nothing about the best step, R or training.

DECISION: Tb.u2's C3 outcome (i) is not carried into Tb; audit row PASS

## First item, R-H0b: no run and no product; the question is not answered by a fact (PASS)
- INDEX.md and ASSETS.md read whole by the expert this fork holds; rows added since read at HEAD. Opened: DF70, DF71, DF86, DF78, DF28.
- No fact reads a block-restricted ray's line-optimum decrease on F at two CG counts: DF28, DF65, DF70, DF71 read it at 250 only, DF86 reads no real-loss value and saved no vectors.
- Nearest match, not named by the contract: DF78 reads the real-loss F decrease of CG-4 / 16 / 64 iterates (0.000744486 / 0.0017896 / 0.00221673), for the unrestricted operator on published SOAP's states with one calibrated scale per class. Another object; it does not answer the question and agrees with it (the decrease still moves with k).
- Nothing is planned or remade: the task reads saved output.

## Numbers checked
- results.json md5 03f44fd9 (s150) and afd2ca76 (s500), tb_u2_ce64.log md5 3dbc3164: recomputed, match.
- s_line_r 0.0769, 0.1671, 0.1100, 0.2347, all four r_cap_set true; iterate norms from 64 to 250 grow 3.0 to 4.1 times; theta_min (arm H) falls 4.0 (mu) and 3.5 (a) times from k = 500 to 1000; B = 116.038 and changes 0.114 / 0.071 as DF86.
- DF70: share_a at state 150 [0.4533, 0.6043], dec(d) resolved negative; closed/SUMMARY.md L28 and Tb rev 2.2 L12, L32 say what is cited.

## Row
- R-H0p PASS (whole contract): the only theory objects are a labelled order-1 stand-in and the capped line optimum under the root-test estimate; no statement about R, the best step or training.
- R-H0b+ N/A: nothing is estimated.
- R-H2 PASS: D(k) is named a quantity of the 25-point grid and finite-order root test, its stability [open].
- R-H11 PASS: "Facts: DF70, DF28 (1 seed, preliminary)". R-H12 PASS (W2). R-H14 PASS: new identity, no repeat.
- R-H15 PASS: no new optimizer difference.
- R-S1 PASS. R-S2 PASS (W3).

## Not blocking
- W1, Lookups: add DF86 (the fact of tb_u2_ce64, whose N = 64 values and log the contract uses) to "Facts", and DF78 as the nearest reading of real-loss decrease against CG count.
- W2, item 4: give the code commits beside the md5s (tb_ce 8456779, tb_u2_ce64 2e92ddc) and "1 seed, preliminary" for DF86's values.
- W3, "No statement of knowledge changes": two readings need a line once this note is signed, both knowledge's own follow-up and neither changing a decision. DF86 and designs/SUMMARY.md record C3's outcome (i) "more CG iterations"; add that Tb.u2.m1 does not apply it to Tb. DF71's MSE fractions 0.0939 / 0.1103 are under the contract's third reading-rule bullet fractions against the 250th iterate (relative residual 0.0145 / 0.00198 at state 500), which is how they are to be cited.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.m1.md | No fact reads a ray's line-optimum decrease at two counts.
QUOTE: bs_optimizer/knowledge/facts/DF70.md | not readable for the contract's outcome (a)

## Verdict
VERDICT: PASS
