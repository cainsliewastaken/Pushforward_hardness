# Tb.u1.u1.u2.u1: closed audit (dispatcher fork of the closed expert, job 20261214-114838_Tb.u1.u1.u2.u1_audit_9d29, HEAD 4d0ece5e)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md
contract_md5 5e78c616736e23fb6d1fcb9293020414 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (L21): obeyed; the identities and table are labelled order 1, and no partial sum is called a result.
- "Anything about more than one step or about the final loss." (L191, §8, not proved): obeyed; the link to the end-loss-tuned rates stays with R8.

DECISION: whether the CE multipliers need a run, or change a design's scale rule, or neither

## First item, R-H0c: NOT_DONE_BEFORE (pass): the CE half of a declared analogue, nothing rerun
- closed/INDEX.md read for Tb, Muon, R8, R11, RUN and rate rows: no closed or held item reads the CE conditional or joint multipliers or how sharply one step fixes a two-rate split. The Tb row is a task done at (c); its revive condition (a design needs the group split near CE k = 300, or DF70 withdrawn) is not met and this contract does not touch it.
- Tb.u1.u1.u2 decided the same question from the MSE output only. DF102 records the CE table as arithmetic no task had read (records/facts/tbu1_ce.json names this task as its cover). The table is reused and cited; new are the flat-range identity, the q and z reading of state 500, and the joint multiplier's range.

## Row
- R-H0p PASS (whole contract): one-step multipliers are kept apart from the tuned rates and the end loss; no claim on R or the best step; "Muon part useless" is explicitly not read; Muon is a reference, no ranking.
- R-H9 PASS: nothing moves to closed/ as a research closure; R8's end-loss part and R11 stay requested.
- R-H14 PASS: no directory move, no repeat of an attempt without something new.
- R-H5 PASS with N2: repeat of the MSE analogue declared, Lookups present.
- R-H1 PASS: CE and MSE columns recomputed from DF102's and DF85's a, c, c_mua and line factors (alone, conditional, z, q, joint, times factor, gain, 5 % range), the 0.945 / 0.858 thresholds and the four dec_F differences: all reproduce. tbu1_ce log and results md5 match (6a09b5db, 3c309935).
- R-H3 PASS: order 1, R dropped, kernel at theta, stated at the symbols and the table.
- R-H4 N/A: no comparison between optimizers, no baseline.
- R-H11 PASS: scope line says seed 5, states 150 and 500, one step, preliminary.
- Triggers at HEAD: T1, T5 cannot fire; T2 not met (tbu1_ce read outcome C); T3, T4 not met (BENCH2 has untuned pins and timing only, F24-F26).

## Findings (all WORDING; none blocks)
N1. Line citations of theory/THEORY.md (L20, L52): the file has moved since 7f3c57b1. At HEAD L722 is blank and Proposition 5.12c starts at L723; the MSE reading (Tb.u1.u1.u2 bullet) is L732, not L731, which is the Tb.u6.u1 bullet. "read on MSE only" and "Triggers as in" should point by bullet name.
N2. Tried before (L63): also name Tb.u4, which asked for the conditional multiplier from Tb.u1's two runs, both losses.
N3. Reading 3: the range is of the order-1 s_mu* (0.393 at CE 500), while the 0.42 and 1.11 / 0.87 it is set against include the line factor; say which.
N4. Done means (L55): knowledge/SUMMARY.md's bullet on why tuned Muon's s = 1 step at state 150 is "shorter than that of its Muon part, on both losses" needs the reading that this holds with the aux part held at 0 only, on CE as on MSE.

OWED: qualify the "shorter than that of its Muon part" clause in knowledge/SUMMARY.md with the CE conditional Muon multipliers -0.086 and -0.220 | knowledge | none

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md | Closed as decided from saved output. No design takes a rate or a per-group multiplier from Muon
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md | R-H0c closed: not_tried. The Tb row of `closed/INDEX.md` is a task done at (c), not a research closure.
QUOTE: bs_optimizer/knowledge/facts/DF102.md | so the one-step loss hardly separates this from one common multiplier

R-H0c: NOT_DONE_BEFORE
VERDICT: PASS

## Delta audit of the revision (dispatcher fork of the closed expert, job 20261214-120833_Tb.u1.u1.u2.u1_audit_6b30, HEAD b131b43b)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md
contract_md5 54ae6c6362b52f857c735ebc97768a24 (md5sum checked). Not the author. Diff 5e78c616 -> 54ae6c63 read (ebd8b8bb..0bc1eb27): the two theory line citations, reading 3, one sentence in Done means.

RULINGS: the two quoted above (L21, L191) are unchanged and obeyed; reading 3 is labelled order 1 without the real-line factor.

First item, R-H0c: NOT_DONE_BEFORE, unchanged. closed/INDEX.md at HEAD: the Tb row is done at (c), its revive condition (group split near CE k = 300, or DF70 withdrawn) not met; no row reads how sharply one step fixes a two-rate split. The RUN.u3 row and the theory bullets for Tb.u6.u1 and RUN.u4 concern the link to end-loss rates, which this contract leaves with R8.

Row (whole contract):
- R-H0p PASS: order-1 one-step statements only; no claim on R, the best step or the end loss; Muon a reference, no ranking.
- R-H9 PASS: not a research closure; R8's end-loss part and R11 stay requested.
- R-H14 PASS: no directory move. R-H5 PASS: MSE analogue declared, saved output reused, no run.
- R-H1 PASS: recomputed (CPU) from DF102's a, c, c_mua: joint 0.989/0.316 and 0.393/0.605, conditional -0.086/-0.220, ranges 0.54 to 1.43 and -0.15 to 0.93, CE 500 cost 5.8 / 6.1 / 6.3 % at 0.976 / 0.989 / 1.
- R-H3 PASS, R-H4 N/A, R-H11 PASS (seed 5, two states, one step, preliminary).

Findings (WORDING, none blocks):
D1. Reading 3 "common multiplier" means one Muon-part value at both states with the aux part re-optimised at each; DF102 uses "common multiplier" for one scale on both parts (0.565 on both at CE 150 is 18.4 % below D*). Done means says "common Muon multiplier ... aux part re-optimised"; the THEORY.md and knowledge records should use that and not DF102's term.
N2 (also name Tb.u4 under Tried before) and N4 (knowledge/SUMMARY.md L106 "shorter than that of its Muon part, on both losses" holds with the aux part held at 0 only) still stand; N4 is already carried by the OWED line above. N1 is fixed; N3 is met by reading 3's last sentence.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.u1.md | a common Muon multiplier in 0.54–0.93 is within 5 % of D* at both CE states
QUOTE: bs_optimizer/knowledge/facts/DF102.md | so the one-step loss hardly separates this from one common multiplier

R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
