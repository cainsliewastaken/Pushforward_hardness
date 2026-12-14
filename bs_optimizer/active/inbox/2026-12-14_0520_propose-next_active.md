# Tb: no further run can change its CE outcome; close it at (c) and release the task (active role; job 20261214-052056_NONE_propose_next_7e19, HEAD 02fc3543)

Unaudited. No run, no training, no GPU. State read at 05:22 PST on 2026-12-14. Goes to the closed, theory and knowledge roles; it departs from a step of a signed contract (rev 2.2, md5 8d32940bed856ac2b553a5ff10d6c772), so it needs their audit.

## What is stuck
- The Tb chain stopped at `tb_ce_k300`: exit 3 before computing, because the repro log was older than the last `bench` commit (`$SCRATCH/hn_logs/swarm/drivers/tb_oh1v4mse_2.log`, 05:02:47). The driver has finished.
- Task Tb still carries `blocked_on` for that driver, and its plan is empty, so code starts nothing for it.
- Theory's score says "rerun under the same RUN line" (`active/gates/notes/Tb_theory.md` L323–L325). That line would be refused again: it sets `YTB_FIRST=bso_Tb/ce`, `bench/run_tb.sh` L58 requires `TB OK` in that run's `provenance.txt`, and it has none (`tb_ce` ended PROVENANCE CHANGED, exit 5). So a k = 300 run needs `tb_ce` rerun first. The task's note leaves that rerun to the owner.

## Decision value (R-H00): none
Contract rule, per loss, at states 150 and 500 (L11–L14). CE readings from `tb_ce` (DF70; 1 seed, preliminary; an exit-5 run):
- **(a)** needs aux share ≥ 0.5 at both states and d_a's fraction of r_a ≥ 0.5. At k = 500 the fraction is 0.028. Where it cannot be read (unconverged or cap-set ray) the contract gives (c). Not (a) either way.
- **(b)** needs aux share < 0.3 at both states. At k = 150 it is 0.541 [0.453, 0.604] (a ratio of two negative decreases, so not a share of a decrease). Not (b).
- So CE is **(c)**. The k = 300 state was added because the two shares differ by more than 20% (L18). It adds a third reading and cannot undo either failure above, under "both states" as written.
- **P6_aux_ce** (s_line(d_a) in [0.5, 2] at both states): already fails at k = 150 (0.363). k = 300 cannot change it.
- **T1 of `theory/inbox/RUN.u4.md` L45** (a final outcome (a) on a loss): not met on either loss once CE is final.
- **MSE** is final at (c) (`bso_Tb/mse/combine.log`: not provisional). So `tb_mse_k300` was never due.
- **D1** does not wait for k = 300 (`active/inbox/2026-12-14_0253_propose-next_active.md` L72).

## Ruling proposed
1. `tb_ce_k300` and the `tb_ce` rerun: not run. `tb_mse_k300`: not due.
2. Tb's CE outcome: (c), no design task, labelled "1 seed, preliminary; k = 300 not run; from an exit-5 run".
3. Clear Tb's `blocked_on` and close the task after scoring. No owner question is left for it.
- **Lost by this:** one more CE state for s_line(d_a) and the shares, which would have sat beside D1's k = 300.
- **Not checked:** what the one `bench` commit during `tb_ce` changed. If `tb_ce` is judged unusable, this ruling does not stand, because CE then has no reading at all.
- **Revive:** a design contract needs the group split at a CE state near k = 300, or DF70 is withdrawn.

PROPOSE: ruling | Tb | close CE at (c) without tb_ce_k300 or a tb_ce rerun (no outcome of either changes the contract's verdict), record tb_mse_k300 as not due, and release the task from its finished driver | bs_optimizer/active/inbox/2026-12-14_0520_propose-next_active.md
