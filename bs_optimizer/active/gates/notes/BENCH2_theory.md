# Gate note: BENCH2 rev 1 (the bench on more than one problem) — theory admin tm3, 2026-11-30, first full round
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1606_active-admin_BENCH2-multi-problem.md`, md5 0bc361dd2ce50c93132e963e1d4d1933 (49 lines). Author: active admin am2 (proposer fork). Not the author. Fork of the calibrated theory master tm3.

RULES_AT: 18340db HEAD: ba97c83 FRAME_DIFF: read (CHARTER appendix: R is not the focus; structural vs wording vs code; approval before the node; smokes on the login node; GPU time only for work that fills it; do not optimize for one problem (L408); 5W weighting allowed as labelled design choice; SWARM_SETUP mirrors. The STRUCTURAL/WORDING rule is in the frame and is applied: only STRUCTURAL findings block.)

RULINGS: (verbatim, $SCRATCH/hn_logs/held/masters/theory3/RULINGS.md)
>   9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
>  19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
>  21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
>  23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
> 189: - The per-mode form of the expected residual for cross-entropy.
> 191: - Anything about more than one step or about the final loss.
- L9 (only cap is the edge of R): obeyed. P-cls is entire (exact GELU, conv/linear, average pooling), R = ℝ^P by Theorem 1.3, so no cap (contract L20). P-lm and P-dyn use a root-test estimate, labelled (L21–22).
- L19/L21 (no radius, fraction or damping input; no partial sum as a result): obeyed. Deliverables 1–2 measure end metrics of published references, with no theory object as an input.
- L23 (no distributional form): obeyed. No model law is used.
- L189 (per-mode CE not proved): no per-mode CE claim is made. It binds deliverable 3 on P-cls and P-lm, which are both CE.
- L191 (nothing about more than one step or the final loss): obeyed. R-H0a at L30 says the theory decides no end loss; the proposer's predictions are labelled fact-based (L35).

OWNER QUESTION: none. The owner ordered the multi-problem bench (CHARTER L408). No design choice here uses something the §0–§1 rulings exclude.
QUOTE: best_step/BEST_STEP.md | *Entire networks.* $R=\mathbb R^P$.

## R-H0p (premise, whole contract)
- The options and readings in BEST_STEP terms:
  - (a) which problems the scout's candidates are judged on: a measurement choice, with no theory object;
  - (b) whether yardstick-only findings carry: a labelling question;
  - (c) tuned reference rates per problem: reference points, never a bar (L5, L33). Nothing reads a reference as a bar.
  - "re-ranked" (L3, L27) ranks the scout's candidates by one-step measurements, as the owner ordered for the scout. It is not a ranking of SOAP, Adam or Muon. PASS.
- Theory statements made (L19–22):
  - P-cls entire ⇒ R = ℝ^P: correct (BEST_STEP §2 L35, Theorem 1.3 L45). The CE softmax is in the loss, not the network, and R involves outputs only (L40).
  - P-lm analytic: correct (§2).
  - P-dyn: "tanh poles are the sources (Theorem 3; Theorem 2's form per conv unit)" (L22) misstates scope. Theorem 2 is one hidden layer of tanh. In a 4-layer net the source zeros are found layer by layer (Theorem 3), and Theorem 2's per-unit form there is the linearised rate, a truncation (DESIGN O5 L139: "for deeper nets the linearised source zero is a truncation"). WORDING: it changes nothing in the method, since R is a labelled root-test estimate and not the focus (CHARTER, R is not the focus).
  - P-lm: "R from the LN sources as on the yardstick (theory/H1_removable_sources.md)" (L21). H1 is proved for the bench transformer under (N_LN), with G′ at inner-LN zeros [open]. P-lm has 4 blocks and a tied embedding, so carrying H1 is a hypothesis to state. WORDING: the method uses the root-test estimate, labelled.
- R-H0p: PASS. No option treats a theory object as a design choice, no estimate stands for a quantity, no divergence is read, there is no bar, and nothing about the end loss is called theory. The two scope misstatements are WORDING.

## Which theory tools apply (brief item 2)
- **P-cls (CIFAR-100, conv, exact GELU, CE).**
  - [exact] R = ℝ^P (Theorem 1.3). The cap never binds, the root test has no finite limit (the harness check should show ρ̂_K rising with K), and DESIGN O5 has no cap.
  - O6 has no sources, so C = 0 and μc_k = 0: O6 reduces to the unconstrained (pseudo-inverse) diagonal step.
  - The CE G = ΨᵀH_ℓΨ/n is the order-2 loss truncation (DESIGN §3).
  - DESIGN M2's CE transport radius is set by the loss-softmax zeros alone (DESIGN L71, CE scope). An outputs-only root test does not see them.
  - MEMORY_GAIN Thms 5/5W (second moments) and E1/Theorem 11 apply, with images as sampling units.
  - Per-mode CE is not proved (L189).
  - ReLU was avoided: correct. With ReLU, R would be the activation cell (Theorem 1.2), and the root test on the cell polynomial is meaningless there (L80–81).
- **P-lm (FineWeb, tanh, softmax attention, parameter-free LN, CE).**
  - Analytic. R has a finite radius from LN sources (H1, a hypothesis at this depth) and a root-test estimate.
  - O1–O6 as on the yardstick CE. The units of Theorem 11 / E1 are the windows (sequences), not tokens.
  - The memory-gain statements apply.
  - Published SOAP is one-sided on the 50257×128 tied embedding (L21, stated).
- **P-dyn (KS_var, tanh conv, MSE).**
  - Analytic, with no LN, so the tanh poles are not removed (unlike H1). Theorem 3.2's bound applies; G′ is not checked.
  - Squared error, so DESIGN M2's radius bound is the network's own.
  - O1–O6, Theorems 11–12 (squared error: per-mode statements hold), Theorem 13 and MEMORY_GAIN all apply.
  - Theorem 11 units are (u_t, u_{t+1}) pairs drawn uniformly from the train set. Correlation between frames does not break Theorem 11, which holds for any finite set.

## Prediction (brief item 3: ordering of difficulty of the references, SOAP / Adam / Muon)
- **[theory decides nothing]** No end-loss or per-flop ordering of references on any problem (§8 L191). Everything below about end metrics is fact-based.
- **[exact]** P-cls: cap-set fraction 0 for any capped candidate. Root-test ρ̂_K grows with K, with no finite limit.
- **[truncation: order 1, R dropped; DESIGN O3]** An operator error costs in proportion to the eigenvalue of the direction it lies in. The operator's share of one-step headroom grows with the spread of G's spectrum over the directions carrying the residual. It is largest for squared-error regression of small increments (P-dyn) and smaller where the CE information limit binds (ACCOUNTS (1), a facts-based account).
- **[facts-based]** Spread between tuned references, in units of each problem's paired seed spread: P-dyn largest, then P-lm, then P-cls (45%). Alternatives: P-lm largest (30%); P-cls largest (25%).
  - Basis: yardstick MSE spread is large (MF2 settle: Muon − SOAP −8.33 end/floor, se 0.84, 3 seeds; equal steps), while CE is small (−0.146, se 0.0097).
  - On P-lm, 89% of the weights (the tied embedding) get Adam-type updates under published Muon (aux group, muon.py L55, L152–158) and one-sided SOAP. That narrows the reference spread on those weights.
  - P-cls batches carry more information per step (128 images) than yardstick CE (F20 memory share 0.95, 1 seed, preliminary).
- **[facts-based]** Per-step order on P-dyn: SOAP and Muon ahead of Adam (yardstick MSE: AF3/AF4, MF2). On CE problems the per-flop order is not predicted (yardstick CE: Adam ahead per flop, AF3; the theory decides nothing).
- Proposer's predictions (L36–38): rate ≥2× on ≥2 problems, 65% (agree in direction; rates scale with problem normalisation); seed spread larger on P-cls, 55%; scout top stays top on ≤2 of 3, 60% (the P-cls cap is inert and per-mode CE is not proved, so cap- and per-mode-based candidates lose their yardstick basis there).

## Row (each with evidence; STRUCTURAL blocks, WORDING never blocks)
- R-H0: PASS. Decision (L4–8), Needed? (L29–33) and Lookups (L45–49) are present.
- R-H0a: NOT_ANSWERED for the measured quantities (end metrics, tuned rates; §8 L191). The part the theory answers, which tools apply and R per problem, is done in the contract as a computation (L19–22). Correct apart from the two WORDING scope fixes above.
- R-H00: PASS. Decisions (a) and (c) are served by deliverables 2–3; the precision (one grid step, paired seed spread) fits; effort large, ordered by the owner.
  - WORDING: decision (b) (L5, "whether P7's L, the OH1 v4 CE tie and MSEgap's gain-object conclusion are stated as yardstick-only or carried") is served by no deliverable. None of deliverables 1–3 measures P7's lag, the OH1 v4 tie or MSEgap on a new problem, and CHARTER L408 already labels them single-problem. Drop (b) or state that it is settled by L408.
- R-H1: FAIL (one STRUCTURAL finding). The Muon reference on P-dyn is undefined.
  - All of P-dyn's hidden weights are 1-D conv kernels, 3-D tensors (out, in, k).
  - Published muon.py flattens only 4-D tensors (L37: `if update.ndim == 4: # for the case of conv filters`). A 3-D tensor goes to the batched Newton–Schulz (L15: "batched Muon implementation"), which orthogonalises each output channel's in×k slice separately. Its README says "Hidden convolutional weights can be trained using Muon by viewing them as 2D and then collapsing their last 3 dimensions" (L56–58).
  - The two readings are different arms. The contract (L26: "Muon (94073fa1…) … published code unmodified") does not say which; the tuned Muon rate (decision c) and every later P-dyn comparison depend on it; and the code auditor cannot settle it from the contract.
  - Minimal fix: one line saying how 3-D conv weights are given to published Muon (as the code does, batched per output channel; or viewed as (out, in·k), as the README's conv rule), with the reason.
  - WORDING: state that P-lm's tied embedding is in the aux-Adam group, as published (muon.py L55 and the example L152–158). It holds 6.4M of the 7.2M weights.
- R-H1b: PASS as planned. The contract requires the theory R-H1b on the held-out metric and the flop count before any GPU (L25). It is due at the harness audit.
- R-H2: PASS. R per problem is stated by theorem (P-cls exact) or as a labelled root-test estimate (P-lm, P-dyn). It is never used to question the definition.
- R-H2a: PASS. A rough R is enough (no decision here needs R).
- R-H3: PASS. Deliverables 1–2 have no truncation; K = 1000 is a stated parameter (L17); deliverable 3 inherits the scout's labelled truncations.
- R-H6: PASS. The task rests on an owner rule, not a design. Its constants are disclosed: K, the 5 rates × 3 seeds, B, model sizes, held-out sets and seeds. The decision does not depend on an underived constant beyond the tuned rates it measures.
- R-H7: PASS. Nothing open bears on reference tuning on new problems; the per-problem order rule is at L24. P7's stopped solver path and MSEgap do not feed BENCH2.
- R-H8: PASS. The predictions are labelled fact-based (L35); the theory admin's are above.
  - Flops checked: P-cls ≈2.06e7/image (conv 1.77e6 + 9.4e6 + 9.4e6 + linear); P-lm 1.47e7/token; P-dyn ≈3.3e7/sample; per line 1.2e13 / 2.7e14 / 9.9e12; total ≈1.8e16.
  - Wall: ≲5 min/line, to be replaced by measured timing lines (L42, L25).
- R-H11: PASS. Results stay preliminary until 3 seeds; yardstick facts are relabelled single-problem (L26, L49).
- R-H14: PASS. New item, no loop.
- Required fix (STRUCTURAL, 1): the R-H1 line on Muon's treatment of P-dyn's 3-D conv weights.
- WORDING (4): L22 Theorem 2 scope; L21 H1 at 4 blocks is a hypothesis; L5 decision (b); the tied-embedding group on P-lm.

VERDICT: BLOCK
R-H0a: NOT_ANSWERED
SIGN gate=BENCH2 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm3 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0a
ROW: FAIL
SIGN gate=BENCH2 role=theory rule=ROW verdict=FAIL by=theory_admin:tm3 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Round 2 (delta, rev 2) — theory admin tm3, 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md`, md5 638d357183eff166b16a645e0973718a (diff against rev 1 read in full).
RULES_AT: 18340db HEAD: 7195553 FRAME_DIFF: read (no frame change since round 1 at ba97c83)
RULINGS: as round 1 (L9, L19, L21, L23, L189, L191), all still obeyed by rev 2.
OWNER QUESTION: none.
QUOTE: best_step/BEST_STEP.md | entire networks (every activation entire, for example exact GELU
- **R-H0p, on the whole revision: PASS.**
  - The new parts are the reference-split section, deliverables 1–3 as code-rule plans with pass/stop markers, the per-problem reproduction check and the lane plan. None treats a theory object as an option, reads a reference as a bar, uses an estimate as the quantity, or calls the end loss theory.
  - Deliverable 3 is labelled preliminary (1 seed, 2 states).
  - Scope statements are corrected (L33–35): Theorem 2 is one hidden layer; H1 at P-lm's depth is a hypothesis; P-cls per-mode CE is not proved (§8 L189).
- **S1 (R-H1, Muon on P-dyn's conv kernels): RESOLVED.**
  - Rev 2 stores each 1-D kernel as a 2-D parameter (out, in·k), viewed to (out, in, k) in the forward, and states it for every optimizer.
  - muon.py 94073fa1 (unmodified) then takes the plain 2-D path. `muon_update` reshapes only ndim 4 (L37); a 2-D update goes straight to `zeropower_via_newtonschulz5` on the (32, 160) matrix (L15–31), with scale max(1, 32/160)^½ = 1 (L40). That is exactly the README's conv view (L56–58).
  - No code change or re-implementation is implied (R-H4 holds: the change is the harness parametrisation, the same function and weights, disclosed).
  - The reference is now defined: "Muon reference, README conv view", split per muon.py L55 and L152–158.
  - SOAP then preconditions out × in·k rather than three 3-D factors. This is disclosed and applies to every arm (a knowledge/closed matter, not a theory one).
- **Round 1 WORDING findings: all four applied.**
  - P-dyn uses Theorem 3, not Theorem 2.
  - H1 is carried as method only, as a hypothesis at 4 blocks.
  - Decision (b) is now settled by L408.
  - P-lm's tied embedding is in the aux group.
- **Brief item 3: the P-cls R claim is confirmed.** Architecture line (rev 2 L13): "3 conv layers 3→32→64→128 (3×3, 2×2 avg-pool after each), exact GELU, global avg-pool, linear 128→100; no BatchNorm, no LayerNorm".
  - Every operation is linear (conv, average pools, linear) or entire (exact GELU = xΦ_N(x)).
  - There is no ReLU, max-pool, BatchNorm, LayerNorm, or tanh-approximate GELU.
  - So the network is entire (BEST_STEP §2 L35), and R = ℝ^P with the cap never binding (Theorem 1.3, L45) [exact].
  - Condition for the code (R-H1b at the harness audit): the GELU must be the erf form (`torch.nn.GELU(approximate='none')`, torch's default). The tanh approximation has tanh poles, which would make R finite.
- **New WORDING (non-blocking):** rev 2 L35 says "squared error, so per-mode statements (Theorems 11–12) hold". Theorem 11 holds. Theorem 12 holds only under its own hypothesis, an affine conditional mean in the reading; read it as "are not excluded as for CE".
- Row items as round 1 (R-H0, R-H00, R-H1, R-H1b, R-H2, R-H2a, R-H3, R-H6, R-H7, R-H8, R-H11, R-H14), all PASS:
  - Rev 2's lane plan restates the cost: ≈1.75e16 flops and ≈3.7 node-h, which I checked against round 1's per-line flops.
  - P-dyn's flops are corrected to ≈3.3e7 per sample, matching round 1's own count.
- **Prediction:** unchanged from round 1.
VERDICT: PASS
R-H0a: NOT_ANSWERED
SIGN gate=BENCH2 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:tm3 contract_md5=638d357183eff166b16a645e0973718a items=R-H0a
ROW: PASS
SIGN gate=BENCH2 role=theory rule=ROW verdict=PASS by=theory_admin:tm3 contract_md5=638d357183eff166b16a645e0973718a items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Format only (COORD term 2), no re-sign; verdicts unchanged. theory_admin:tm3 fork, 2026-11-30 16:19. DECISION copied verbatim from BENCH2_active.md L43.
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use

----

# BENCH2 rev 3 (stage 1): theory role audit (job 20261214-022702_BENCH2_audit_f78c, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH2.md, md5 56cc834dcc6d7c9dcd64d3b776a5f259 (checked on disk). HEAD f0458da. Read only; no GPU, no run.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | No BEST_STEP statement covers any optimizer's end loss on any problem
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | no decision here reads it.
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use

Rows (whole contract):
- **R-H0p PASS.** SOAP, Adam and Muon are called references, never bars; stage 3 is a one-step, preliminary re-ranking; no end-loss statement is called theory; no theory object is a design choice; no R, cap, gain or series order enters this stage.
- **R-H0a NOT_ANSWERED.** Seconds per step, pin values and tuned rates are not decided by BEST_STEP (§8). Flops per step are a count, and the run prints them (predictions below).
- **R-H00 PASS.** Login GPU or node session is a real branch (P3 gives both outcomes weight); effort fits three runs under 1 h.
- **R-H1 PASS.** Harness as staged (MD5SUMS 0c10d27c, the four file md5s match the contract). Muon's handling of the dyn kernels (stored 2-D) is carried from rev 2.
- **R-H1b PASS (flop trace; no theory quantity is computed).** bench2.py make_opt: SOAP 3F + 4 rotations per step + eigh refresh, Grams not counted and labelled so: THEORY §5.11b rows 1 and 7b, FL1 convention. Adam 3F. Muon 3F + Newton-Schulz. The erf GELU asked for at rev 2 is in the code (approximate="none", L148). lm F = 6.0e10 checked (1.47e7 per token x 4096); "under 2e14 flops in all" holds.
- **R-H2, R-H2a N/A.** No estimate of rho is used. Dropping the root-test harness check removes no decision's input. **R-H2b N/A** (no run yet).
- **R-H3 N/A** (no truncation in this stage). **R-H6 PASS** (25 lines, 60 min, the 1.3 factor are stated practical constants). **R-H7 N/A.**
- **R-H8 PASS with one non-blocking correction.** P1-P3 are numbers and labelled guesses; cost is given in flops and time.
- **R-H11 PASS** (pins labelled self-pinned; timing stated as an estimate). **R-H14 PASS** (new current-format revision; movement stated).

Correction (non-blocking, wording: it routes only the later stage-2 revision, which is audited with its own run specs): L46 calls 75 lines "an upper count". It is not the code's maximum. sweepB2_pool.py allows SOAP and Adam 5 + 2 extension rates x 3 seeds = 21 lines each, and Muon steps A-C with 3 extensions per axis and a second round, roughly 100 lines: about 140 in all. 75 is the sizing count (about one edge round each, no second Muon round). At the 60-min routing limit a maximal sweep would need about 110 min, the lane's B2_TALL default (stop "FAIL whole-lane timeout"). The stage-2 revision should call 25 per optimizer a sizing count and state B2_TALL, or what happens at the deadline.

Predictions for b2_timing and b2_repro (before the run; theory decides no seconds):
- F/step printed, Adam: 3.000 on all three problems [count]. Muon: cls 3.09, lm 3.04, dyn 3.005, each to about 0.01 [count from the shapes, contract's F]. SOAP: above 3 on all three; lm between 3.1 and 3.3 [count, rough]. A miss on Adam or Muon is a flop-counter or shape bug.
- b2_repro equals b2_pin to the 6 printed decimals on all three (deterministic flags and fp32 are set in bench2.py); a fact-based expectation, not theory.

VERDICT (theory): pass

----

# BENCH2 rev 4 (stage 1): theory role audit (job 20261214-023537_BENCH2_audit_fec1, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH2.md, md5 05fd625bb73fb223cd50e83c70c62c14 (checked on disk). HEAD 8bf9eee. Read only; no GPU, no run.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | No BEST_STEP statement covers any optimizer's end loss on any problem
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | No code file, rule or threshold changed.
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use

Rev 4 changes b2_timing's command only (two nvidia-smi queries before the first timing line). The rows are on the whole contract.
Code path: held/BENCH2/code_v3/bench/ (the four md5s match the contract); run_task.py, check_repro.sh, repro_ok.sh and runq.sh at HEAD.

- **R-H0p PASS.** SOAP, Adam and Muon are references, never bars. No end-loss statement is called theory. No theory object is a design choice. No R, cap, gain or series order enters this stage.
- **R-H0a NOT_ANSWERED.** Seconds per step, pin values and tuned rates are not decided by BEST_STEP (§8). Flops per step are a count, and the run prints them.
- **R-H00 PASS.** The login-GPU or node branch has both outcomes live (P3); three runs under 1 h.
- **R-H1 PASS.** The runs do what the contract's table says. The timing estimate's definition is in the first non-blocking item below.
- **R-H1b PASS (flop trace; no theory quantity is computed).** bench2.py make_opt: SOAP 3F + 4 rotations per step + eigh refresh, Grams not counted and labelled so (THEORY §5.11b rows 1 and 7b, FL1 convention); Adam 3F; Muon 3F + Newton-Schulz. lm F = 14700800 per token x 4096 = 6.02e10, as the contract states. GELU is the erf form.
- **R-H2, R-H2a, R-H2b N/A** (no estimate of rho; no run yet). **R-H3 N/A.** **R-H6 PASS** (stated practical constants). **R-H7 N/A.**
- **R-H8 PASS.** P1-P3 are numbers and labelled guesses; cost is given in flops and time. The F/step and repro predictions of the rev 3 note above stand unchanged.
- **R-H11 PASS.** **R-H14 PASS** (rev 4 carries a change asked by an audit).
- **Runner fit (read, not run).** run_task.py sets REPRO_LOG, which sweepB2.sh timing reads through repro_ok.sh; check_repro_b2.sh needs only SCRATCH, HOME, /usr/bin and shifter. No theory-side fault found; the fit is owed by the code role.

Non-blocking:
1. L9 takes "the timing line's estimate, good to about a factor 1.3". sweepB2.sh forms it as setup + 1000·s/step + 21·s/eval, and bench2.py starts the step clock after the batch generator has yielded (L417-418), so batch assembly is left out. On lm that is 32 memmap reads of train.bin per step (L228); on cls and dyn the data are on the GPU. Its size is unmeasured, so the 1.3 is unsupported for lm. Each timing END line prints wall= and setup=, so the omitted time is readable from the same log: the stage-2 revision should compare wall − setup with 50·s/step + 2·s/eval before routing lm.
2. L46 still calls 75 lines "an upper count" (rev 3 note above). It is the sizing count, not the code's maximum: SOAP and Adam may each extend, and Muon may run a second round. The stage-2 revision should say so and state B2_TALL or what happens at the deadline.

VERDICT (theory): pass

----

# BENCH2 b2_pin scored (theory, job 20261214-045233_BENCH2_score_judgement_f59e, HEAD 3f426a2)

SCORED: b2_pin | no prediction names this label: P1 and the "b2_repro equals b2_pin" expectation are about b2_repro; P2, P3 and the F/step expectations are about b2_timing; contract "Done means: three pins" | exit=0; three pins set on NVIDIA_A100-PCIE-40GB (login13): cls 4.508384, lm 8.372066, dyn 23.720036 ($SCRATCH/hn_logs/node/b2_pin.log L2, L6, L10); B2 PIN DONE for all three; installed bench md5s = code_r01 | not scorable | self-pinned first measurement: the pins reproduce nothing until b2_repro; SOAP F/step and s/step on these 30-step lines are not the b2_timing readings and are not scored here

----

# BENCH2 b2_repro scored (theory, job 20261214-055957_BENCH2_score_judgement_b4fc, HEAD 1503dbe9)

SCORED: b2_repro | P1: REPRO OK on all three at first try (85%; contract L52) | REPRO OK and B2 REPRO PASS for cls, lm, dyn; one b2_repro entry in done.txt (L276), exit=0 ($SCRATCH/hn_logs/node/b2_repro.log L4-5, L8-9, L12-13) | hit | fact-based guess, not theory
SCORED: b2_repro | equals b2_pin to the 6 printed decimals on all three (rev 3 note above) | cls 4.508384, lm 8.372066, dyn 23.720036, each equal to its pin; pin md5s 14e2c759, 0f1637a2, ad029356 as set by b2_pin (b2_repro.log L3-4, L7-8, L11-12) | hit | same login13 GPU uuid as the pin step, so it says nothing about another GPU; the F/step, s/step and P2/P3 predictions are about b2_timing and are not scored here

----

# BENCH2 b2_timing scored (theory, job 20261214-071344_BENCH2_score_judgement_3002)

Log: /pscratch/sd/c/cainslie/hn_logs/node/b2_timing.log (exit=0, login13, 07:09-07:12). The GPU was shared: before the run another user's process held 22060 MiB at 97% utilisation on GPU-f1359c3f (L3, L5), the uuid on the gpu line of all three timing folders' provenance_timing.txt. The seconds are readings under that load. SOAP F/step excludes its factor-update flops (L6, L10, L14). The theory decides no seconds: P2 and P3 are fact-based guesses.

SCORED: b2_timing | Adam F/step = 3.000 on all three [count] | 3.0000, 3.0000, 3.0000 (L7, L11, L15) | hit |
SCORED: b2_timing | Muon F/step cls 3.09, lm 3.04, dyn 3.005, each to about 0.01 [count] | 3.0892, 3.0418, 3.0051 (L8, L12, L16) | hit |
SCORED: b2_timing | SOAP F/step above 3 on all three; lm between 3.1 and 3.3 [count, rough] | 3.0601, 3.1750, 3.0160 (L6, L10, L14) | hit |
SCORED: b2_timing | P2 cls: one-line estimate 15-45 s for every optimizer | SOAP 42, Adam 22, Muon 28 s (L6-8) | hit |
SCORED: b2_timing | P2 lm: 45-150 s | SOAP 149, Adam 65, Muon 101 s (L10-12) | hit | SOAP 1 s inside the edge
SCORED: b2_timing | P2 dyn: 15-45 s | SOAP 51, Adam 23, Muon 29 s (L14-16) | miss (SOAP, 6 s over) | 50% guess with no A100 measurement; shared GPU; T_dyn stays under 60 min
SCORED: b2_timing | P3: T_cls <= 60 min | 25 x (42+22+28) = 2300 s = 38 min (L6-8) | hit |
SCORED: b2_timing | P3: T_dyn <= 60 min | 25 x (51+23+29) = 2575 s = 43 min (L14-16) | hit | margin 1.40, against the estimate's stated 1.3
SCORED: b2_timing | P3: T_lm > 60 min | 25 x (149+65+101) = 7875 s = 131 min (L10-12) | hit | batch assembly is left out of s/step (rev 4 note), which can only raise T_lm
