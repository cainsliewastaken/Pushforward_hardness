# Tb.m1.m1 audit, knowledge role (dispatcher fork of the knowledge expert, job 20261214-110655_Tb.m1.m1_audit_ed27, HEAD 4410ae01)

CONTRACT: bs_optimizer/theory/inbox/Tb.m1.m1.md, contract_md5 466050e6e8844ac5caae567ca18f823f (md5sum checked). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; nothing run.

DECISION: the contract's own, "Decision (R-H00)": "whether a per-group design contract may cite a matrix-group row of Tb.m1 at state 500, and which row."

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: one state, one step; the contract says nothing about training or the end loss (L42). Muon is a reference point (L3). K00, K10r, K01 are ratios against an order-1 ray stand-in, labelled preliminary.

## First item, R-H0b (PARTLY_MEASURED, PASS)
INDEX.md and ASSETS.md read (through DF98 and the planned rows).
- The corners are measured: tbm1_gpu2 (log L71-L74: K00 0.0939, K10 0.1846, K01 0.2822, K10r 0.5252 at state 500). The contract reuses them and runs no new line search.
- Where x_mu's, u_mu's and w_mu's content sits against M's singular directions is in no fact, asset row or planned row: DF71 and DF85 read line optima and ray fractions; DF86 and DF90 read block CG spectra on g_D at state 150; h_range in s500/results.json is the range of h only.
- Products reused, checked on disk: MF3 states 150 and 500 (c176aa2a, 476acf40), Tb g_D.pt at both (f2218ef9, 7c920aa6), s500/results.json (b9f77220), and g_B, u_mu, w_mu at both states against each state's results.json manifest: all match. bso_Tbm1/m1_r1 does not exist.

## Row
- R-H0p PASS: the question is about what a stand-in corner reads; no theory object is an option; the post-hoc change of the row is disclosed (L40).
- R-H0b+ N/A: the CPU run estimates no quantity a fact measures; its gate rebuilds u_mu from the saved inputs.
- R-H2 PASS. R-H11 PASS (1 seed, one state decides, preliminary, L41). R-H12: W1, W2 below.
- R-H14 PASS (new task from the missed P4). R-H15 PASS: knowledge/SUMMARY.md L106 (the parts' 0.1 fractions) is COVERED: Tb.m1. The K10 against K10r difference is the object of this contract.
- R-S1: W3. R-S2 PASS: "information" is stated with its labels and limits (L41-L43).

## Wording, none blocks
- W1: R-H0b (L15) cites Tb.m1_theory.md:69 for "the four corners". L68 holds K10 and K01, L69 holds K10r, neither holds K00. Cite tbm1_gpu2.log L71-L74.
- W2: the numbers come from run tbm1_gpu2; the contract names no commit. $SCRATCH/hn_logs/bso_Tbm1/mse_r1/provenance.txt records git 11869a0e.
- W3: L50 "no grouping of modes" is about singular directions of M, which are weight-basis directions, not kernel modes.

Owed by knowledge, not by this contract: no knowledge fact names tbm1_gpu2 yet, and ASSETS has no rows for bso_Tbm1/mse_r1.

QUOTE: bs_optimizer/theory/inbox/Tb.m1.m1.md | Where x_μ's content sits against M's singular directions is saved in no output.
QUOTE: bs_optimizer/theory/inbox/Tb.m1.m1.md | **Disclosed:** this rule is changed after the numbers were seen.

VERDICT: PASS (knowledge row).
