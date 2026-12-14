# Proposal (active), job 20261214-025318_NONE_propose_next_c670

## Item: revise D1 (rev 2.8) so that d1_ehat launches with a direct range(G) projection

**Why now.**
- E9R ended in end state (b) (knowledge/facts/DF66.md; 1 seed, CE, preliminary): the installed 6-round projection leaves e_6 = 1.09e-2 (SOAP_m_150), above the contract's chosen criterion 0.01, and e_12/e_6 = 0.754 > 0.5, so more rounds is not the remedy. The pre-registered code action is: revise D1 before d1_ehat, with a direct projection.
- active/gates/notes/E9R_theory.md L120 records it as OWED on D1.
- D1's signed contract is still rev 2.7 and the installed bench/d1_scale.py still has `project(a, rounds=6)` (L252). D1 is RUNNING, d1_ehat_r27 is in its plan, and `run_requires` names TF32POOL and the run order only, with no E9R condition.
- I found no pending, running or held job that writes this revision.

So d1_ehat_r27 would launch, once d1_repro and d1_scale have their facts, with the projection E9R rejected.

**Content of the revision.**
- Decision (R-H00): unchanged, D1's rule (2) on V_2 and V_1/2 from c²_op. The change is to the right-hand side P_mu m^X of the CG references that the rule reads.
- d_ehat: P_mu is the limit projection onto range(G_mu) (block mask, `scale_term=False`), computed directly as in bench/e9r_rounds.py (`Proj`), not by alternating rounds. The same applies to any other projected right-hand side that d_ehat prints.
- Gate and record: print the removed share per right-hand side and the leftover null component after projection; the leftover must be at round-off level, with the bound stated in the contract.
- Unaffected, not to be held: d1_repro and d1_scale (d1_scale calls no projector). E9R found g_D and corner d unmoved (at most 1.1e-13).
- Compute: the same d1_ehat run on a login GPU, no Slurm. The added cost of the direct solve is not measured by this proposal; the draft states it against the 35 min and 4000 MiB spec.

**Timing.** A contract event is refused while one of the task's runs is running (node/swarm/tasks.py, `_apply`), and d1_repro and d1_scale are short. The revision alone may therefore arrive too late; the outbound request in this job's reply asks the coordinator to hold d1_ehat_r27 now.

FOLLOW-UP: D1 -> contract bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md

## The knowledge request on the projection shares (active/inbox/2026-12-14_0255)

No active task. The question is why the projection removes a larger share of SOAP's m than of Muon's memory. No current decision depends on the reason: once d1_ehat projects directly, D1 no longer carries the 6-round leftover for either optimizer, and D1 already prints the removed share. The split into factors is theory's E9R.u1. P5 (F20 rerun) is held; if it is revived, its contract takes the direct projection.

FOLLOW-UP: R-H15-DF66 -> answered: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md
