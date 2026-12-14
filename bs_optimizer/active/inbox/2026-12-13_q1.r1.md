# q1.r1 — why published SOAP's failing MSE runs gain less per step than its fine runs, and why it depends on the seed (contract v2)

Contract of record for q1.r1 (draft job 20261214-003854_q1.r1_draft_9af7, HEAD 52d0725; revised by job 20261214-004854_q1.r1_revise_55b1, HEAD 307424a, on findings closed.1-2, theory.1-2, knowledge.1-2). Supersedes `active/inbox/2026-12-13_q1.r1.md` (held draft). Unaudited.

## Question
Why is the decrease of published SOAP's step, on a fixed scoring set, smaller in the failing MSE run than in the fine run during the early plateau (F14 pairs, steps 20–100): is it the step's scale, its gradient estimate, or its operator (v handling included), and why does this depend on the seed? Per step only. Nothing here predicts a later step or the final loss (BEST_STEP §8).

## Decision (R-H00)
- **Next decision it changes:** which part of SOAP's step a design of ours on this basis replaces first on squared error (scale rule, gradient memory, v handling, rest of the operator), or none of them; and whether A4's v switches bear on the stall.
- **Precision needed:** each part's share of the failing-minus-fine difference to within half that difference, with a sign that holds at 4 of the 5 read steps.
- **Effort: medium**, because the replay loop (`bs_optimizer/bench/a2_steps.py`) and the rebuild of SOAP's m and operator plus the corner solves (`bs_optimizer/bench/a1s3_split.py`) exist; new are one harness joining them for MSE, one wrapper, a code audit and under 1.5 h of login-GPU time.
- **Stop:** reproduction or step-rebuild check fails (a bug: fix, do not read); smoke projection above 1 h for one seed (cut read steps to 22, 52, 97 and say so).

## Needed? (R-H0)
- **R-H0a theory: partly.** The shortfall identity (Proposition 5.5) says where a step's shortfall can sit: information, operator and scale, region, order. It gives no sizes for this network, states or seeds.
- **R-H0b knowledge: partly.** F3: along SOAP's own step, scale only, one seed, rate 0.01. F20: information against operator, CE, two states, one seed. F14/F15: the stall and that both runs leave the root-test estimate; neither splits the step. The F15 run's saved files already hold the decrease of SOAP's actual step at every step of the same eight runs (Predictions, item 1). F8: MSE one-step comparison at states 50, 150, 500 of SOAP's step against its preconditioner on the batch and on a 1024-sequence gradient and against CG Gauss–Newton; ratios to SOAP's decrease only, one draw per state, one seed, linearised cap, not the F14 pair states, no scale part, no v-handling part, no exact identity. Products: no saved MSE states or optimizer states of published SOAP.
- **R-H0c closed: tried.** A2 closed with branch C (the region estimate does not separate the pairs) and no explanation; it was reopened as this task. What is different: the step's decrease is split into parts, not compared with the edge of R. Protocol items 3–4 are also the held P5 (information/operator split of SOAP's one-step decrease on MSE; `closed/INDEX.md` L26, `active/ON_HOLD_2026-11-28.md` #p5, owner hold 2026-11-30: it measured without asking why). P5's revive condition is "a why question the MSE split answers, tied to a named design decision": the why question is the one under Question (why the failing run gains less per step, and why that depends on the seed), and the decision is the one under Decision (which part of SOAP's step a design of ours replaces first on squared error). This contract is that revival; nothing of P5 ran.

So the task is: measure the split of one step's decrease at matched read steps of the F14 pairs, and compare failing with fine.

## Protocol
1. **Replay** published SOAP (unmodified class, a2_steps loop, K = 600, batch 32) to step 102: seed 5 rates 0.02, 0.025, 0.04, 0.05; seed 6 rates 0.025, 0.03; seed 7 rates 0.02, 0.025. Gate: held-out every 10 steps equals the F1c json, relative 1e-4.
2. **Read calls** k = 22, 37, 52, 77, 97 (40 states). Sets per seed, fixed, disjoint from the training pool: D (1024, generator seed 43000+seed) for g_D and G_D; A (1024, 44000+seed) for line search; S (1024, 45000+seed) for scoring only.
3. **Parts.** Rebuild m, v, Q and SOAP's step d from the optimizer state (`soap_parts` of a1s3_split, copied into the harness: that module does not import without A1's environment; check: rebuilt step equals the actual step to relative 1e-3, float32 rounding; report the value). P = SOAP's operator at that call, P* = G_D^+ by CG (250 iterations, residual reported at 64 and 250). Four directions: P m, P g_D, P* m, P* g_D; a = P m is SOAP's own step, m unprojected. Only the right-hand side of the P* m solve is projected onto range(G_D) (THEORY §2.8: the installed projector with its head and hb mean removals dropped on squared error); G_D^+ m = G_D^+ P_range m, so this changes the solver, not the object. The share ‖m − P_range m‖/‖m‖ is printed per state. Each at its line optimum s_A on A (real loss, 25 log points; an end-of-grid optimum is flagged and the grid extended once). Decreases on S: a, b, c, d; a1 = SOAP's actual step (s = 1).
4. **Identity** (exact, per state): a1 = d − I − O − C, with information I = ½[(b−a)+(d−c)], operator O = ½[(c−a)+(d−b)], scale C = a − a1. Shares i, o, c of d; f = 1 − a1/d = i + o + c.
5. **v handling**, a sub-part of O: v_ex = the same β2 average of squared gradients recomputed from the stored past gradients in the current basis Q (no re-sorting of v). a_v = decrease of Q m/√v_ex (same bias correction and eps) at its s_A; O_v = a_v − a. The rest, O − O_v, is basis and diagonal form together and is not split further.
6. **Same-state scale contrast:** at every state also score d times the partner's rate over its own (same optimizer state, so this is exactly the partner's step at this state).
7. **Labels on every number:** d and c are order-1 Gauss–Newton stand-ins [truncation: order 1, CG 250], not the best step; line optima are over the real loss and may leave the estimated R. Each scored point carries the root-test estimate (order 24, set A) as inside / outside / undetermined; inside-R line optima are also reported, as reach only (THEORY §2.8a). CG residual |G_D u + rhs|/|rhs| at 250 above 0.2 [a stated acceptance setting, a self-consistency check, not an error bound]: that corner is "not a G⁺ solve". If c is unsolved, I, O, i and o are not established at that state (a1, a, d, C, f, c, O_v stand). If d is unsolved, d, f, I, O and all shares (i, o, c, O_v/d) are not established. Per-sequence S losses and the scaled corner tensors are saved. Three seeds, preliminary.

## Reading rule (fixed before the run)
- For pair (fine, failing) and step k: δx = x_failing − x_fine, SE by paired bootstrap over S (1000 resamples). First report a1, d and f for both runs.
- A part (information, operator, scale) **accounts** for the pair's difference if δf > 0 and δ(part) ≥ ½ δf beyond 2 SE at ≥ 4 of 5 steps. O_v accounts for the v-handling share under the same test.
- **Established steps:** a step counts for a part only if the quantities that part and δf use are established in both runs of the pair (Protocol 7). A verdict on a part (accounts or not) needs at least 4 of 5 established steps, and "accounts" needs the test passed at ≥ 4 steps; with fewer than 4 established the part is indeterminate. The seed rule below counts steps the same way.
- a1 lower in the failing run but δf ≤ 2 SE: the difference is in d (what the reference itself can gain at the two states), not in a part of SOAP's step. Then no per-step part accounts; it is recorded as open. A path reading needs its own contract (R-H0p).
- No part passes: report the shares; open.
- **Seed:** compare parts between pairs, and at the single rate 0.025 across seeds (seed 6 fine; seeds 5 and 7 failing). "Depends on the seed because part X differs" is stated only if that part's share at 0.025 differs beyond 2 SE at ≥ 4 steps with the same order as the outcomes. Three seeds: a description, not a cause of the difference in X.

## Predictions (guesses from facts, not theory)
1. **Already read from saved data, not a prediction.** `$SCRATCH/hn_logs/bso_A2_steps/results_s{5,6,7}.json` (the F15 run, 4bec5b8) holds dL_P of SOAP's actual step at every step 1–150 for the same eight (seed, rate) runs, on a 256-sequence set P (no SE). The failing run's decrease −dL_P is below the fine run's at read steps 22, 37, 52, 77, 97 in: seed 6, 5 of 5; seed 7, 5 of 5; seed 5 0.04/0.05, 5 of 5; seed 5 0.02/0.025 (mild), 2 of 5 (steps 37, 77). Example, seed 6 (fine / failing): 0.639/0.184, 1.271/0.739, 1.143/0.205, 0.838/−0.073, 0.478/0.342. The new run adds the split of that decrease, on a fixed scoring set S of 1024 sequences with a bootstrap SE; its a1 is expected to repeat these signs.
2. i is at least half of f in both runs (F20, CE) but δi < ½ δf.
3. Scale accounts in ≥ 2 pairs: s_A < 1 in failing runs (F3), and at the fine state the failing rate's step lowers S less than the fine rate's.
4. |O_v|/d < 0.1 at most states.

## Cost and runs
Login GPU, one node, unbilled; CPU smoke first. Per state: two CG solves of 250 products on 1024 sequences, five line searches (a, b, c, d, a_v); estimated 30–60 s, so seed 5 (20 states) ≤ 35 min, seeds 6 and 7 (10 states each) ≤ 20 min each. GPU memory ≤ 12000 MiB (stated; the smoke measures it). The replays save θ and the optimizer state at the read calls. A4's per-step run carries shadow states over its own replay (its current draft: calls 1, 2, 3, 5, 11, 21, …, 151), so these saves do not stand in for it. Shifter nersc/pytorch:26.01.01; git hash, md5s and wall time logged; output under $SCRATCH/hn_logs/bso_q1r1/.

New code: bench/q1r1_parts.py and bench/run_q1r1.sh. The CPU smoke (seed 6, one state, CG 10, small sets) must end in Q1R1 SMOKE OK; each GPU run in Q1R1 OK.

RUN: q1r1_smoke_cpu | YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=mse YSEED=6 bash run_q1r1.sh smoke
RUN: q1r1_s6_gpu | YDEV=cuda YLOSS=mse YSEED=6 bash run_q1r1.sh run
RUN: q1r1_s7_gpu | YDEV=cuda YLOSS=mse YSEED=7 bash run_q1r1.sh run
RUN: q1r1_s5_gpu | YDEV=cuda YLOSS=mse YSEED=5 bash run_q1r1.sh run

## Lookups
- **Theory relied on:** THEORY Theorem 2.4 (line scale at order 1), §2.8, §2.8a, Proposition 5.5; THEORY §8 (formerly E12; 2 SE).
- **Facts used:** F1c, F3, F8, F14, F15, F20.
- **Assets reused:** a2_steps.py, a1s3_split.py, F1c json files, `$SCRATCH/hn_logs/bso_A2_steps/results_s{5,6,7}.json` (md5 6c0e624e, 72cff280, 7977863b). **Made:** the harness, the wrapper, MSE states of published SOAP.
- **Tried before and what is different:** A2 (region estimate along SOAP's step: no separation); A1 stage 3 (split on CE, one seed): here MSE, pairs of runs, three seeds, a scale part and a v-handling part. P5 (held; the same split on MSE at states 150 and 500, never run): here at the F14 pair steps, to answer a why question; of its fixed items the range projection and the saved per-sequence losses and corner tensors carry over; its CG acceptance by the decrease change from 250 to 1000 iterations is replaced by the 250-iteration residual rule of Protocol 7 (the reading needs a sign and half a share, not P5's ±0.1 share; 1000 iterations is four times the CG cost); its guard wording does not arise (no corner is capped here). F8: see Needed?.
- **Movement history:** A2 closed, reopened by closed review (`bs_optimizer/records/closed/A2-q1.json`). P5 on hold (owner) → taken up here under its revive condition; new since the hold: the reopened A2 why question and its design decision. The closed admin records the P5 entry's change. A4 (v handling and switches against published SOAP at rate 0.02) is separate; this task reads per-step parts at the failing rates.

## Two knowledge requests filed after the 0015 proposal
- `2026-12-14_0016_knowledge_R-S2-request-batch-radius.md`: not needed now. No pending decision reads a batch-only radius, R is not the focus (owner 2026-12-13), and the request names this answer as acceptable. Revive when a contract's decision uses a batch-only radius estimate on MSE along a preconditioned direction.
- `2026-12-14_0027_knowledge_R-S2-request-R24.md`: not run. OH1-r3 is superseded by v4 and OH1 is closed; no current design takes gne 4 / jsub 8. Revive when a design takes that cut to save flops, under that design's own gain.

FOLLOW-UP: batch-radius -> declined: no pending decision reads it; revive when a contract's decision uses a batch-only radius on MSE along a preconditioned direction
FOLLOW-UP: R24 -> declined: OH1-r3 superseded and OH1 closed; no design takes gne 4 / jsub 8; revive when one does
