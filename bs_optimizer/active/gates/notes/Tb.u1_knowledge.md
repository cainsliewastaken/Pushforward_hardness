# Tb.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-022915_Tb.u1_audit_4268, HEAD 1143e8b)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.md, contract_md5 7a66ed13181818599b51f2cba8f4d6b9 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: one-step readings at two states per loss, order-1 quantities labelled; the rate readout is reported only and reads nothing about training.

## First item, R-H0b: the cause is not measured; two planned products partly overlap and are named (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds; rows added since (DF55-DF65 and their assets) read at HEAD. Opened: DF28, DF65, MF3, records/facts/tb_smoke_mse.json (both commits), the Tb rev 2.2 and D1 rev 2.7 contracts, the smoke replay and s150 folders; grep for cross-curvature / two-scale in knowledge/, active/inbox, closed/INDEX.md (no match); done.txt for tb_ce, tb_mse, d1_scale (none has run).
- Measured: s_line and dec_F for d, d_mu, d_a at state 150, smoke sizes, 1 seed (DF65 L10, DF28 L12). No slope, curvature, cross-curvature or two-scale reading anywhere. DF63 / DF64 are per-tensor gains on SOAP, not a step scale split by group.
- Planned: Tb rev 2.2 (tb_ce, tb_mse; signed RUN lines, not run) gets s_line and F decreases for d, d_mu, d_a at k = 150 and 500 on the same D / A / F seeds and sizes; D1 rev 2.7 gets Muon's whole-step s_A and eta* on CE at k = 150 and 500. Neither splits slope or curvature by group or tries u2. The contract names both and states what they lack; its 1 % agreement check makes the repeated s_line a comparator.
- Reused: the two smoke replays (results.json md5 9e87595f / 8e64ebbc recomputed, match; usable true; theta_150/151/500/501 present for both losses).

## Row
- R-H0p PASS: A / B / C are about a per-group scale of a design; nothing about the best step, R or training.
- R-H0b+ PASS: P2 and P3 agree in sign with DF28 / DF65 (s_line, interaction -0.0207 / -0.5331). The parabola figure 0.16 against 0.35 recomputes from DF65. No measured fact bears on gain2.
- R-H2 PASS: s*_GN, s*_H, s_line and the estimate rho32 are each named for what they are; cap-set is not read.
- R-H11 PASS: "Labels: 1 seed, 2 states per loss, preliminary".
- R-H12 PASS: fact ids, replay folders, md5s named. See W3.
- R-H14 PASS: new item from a fact difference.
- R-H15 PASS: the task takes up the open question of DF65 (why Muon's s = 1 passes the line optimum of d and d_a).
- R-S1 PASS. R-S2 PASS: the rate readout is kept off end loss and R8 / R11 over training.

## Not blocking
- W1: "records/facts/tb_smoke_mse.json, difference 1" is in that file at commit 1f3e9ed only; the file at HEAD has "differences": []. Cite the commit or DF65 / DF28.
- W2: the Needed? block has no "R-H0b products" line. Add: smoke replays reused; s_line of d, d_mu, d_a planned by Tb rev 2.2 and (whole step, CE) D1 rev 2.7, remade because neither has run and the slopes, curvatures and paired W need them on the same sets.
- W3: name the output folder and what each run leaves (per-sequence F losses for the four directions, u2, the table), in the Lookups or the RUN-line note.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.md | No fact has the slope, the curvature, the cross-curvature between the groups, or a two-scale step.
QUOTE: bs_optimizer/knowledge/facts/DF65.md | Line on A, scored on F (s_line, dec_F): d 0.5822, 0.6115; d_μ 1.601, 0.4812; d_a 0.5469, 0.5049; none bound or cap-set.

## Outcome record for run tbu1_mse (knowledge fork, job 20261214-055533_Tb.u1_fact_7368)
Archived as fact DF85 (knowledge/facts/DF85.md); no signature line.
DECISION: whether a design's per-step scale for the non-matrix tensors is set separately from the matrices' or one scale along the whole step is kept
QUOTE: bs_optimizer/knowledge/facts/DF85.md | one scale; no per-group candidate opened by this reading
