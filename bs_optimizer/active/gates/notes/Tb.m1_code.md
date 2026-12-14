## Code review of held/Tb.m1/code_r01 (diff md5 076d4409c65cb6e49cbda6c514619759), fork of the code expert, job 20261214-042018_Tb.m1_code_review_7cab, HEAD 64e2650

VERDICT: FAIL (one must finding)

RULINGS: MEASURE-ONLY task. No ball, damping or trust level enters; rho_hat_32 is used only through Tb's line rule, labelled a root-test estimate of R. No §8 non-result is read: one step per state, nothing about training or the end loss.

Read: the contract (md5 f5efcc2f), tb_m1.py, run_tbm1.sh, smoke_tbm1.sh, tb_split.py (restricted, mask, Gfull, line_dir, boot_ratio, set draws), muon.py, bso.py (run_muon, muon_state, tf32_set), d1_scale.py make_project, stepgap.py cg and line, wrap_common.sh, the state file keys, Tb's replay and state results, and the smoke run_20261214_041720_440123.

### Must fix
1. tb_m1.py:303 `pub[n] = -lrM * upd.reshape(gB[n].shape)`. `upd` is bfloat16 (muon_update returns the Newton-Schulz output in bfloat16), and a Python float times a bfloat16 tensor stays bfloat16, so the product is rounded to 8 significant bits. The published step `p.add_(update, alpha=-lr)` forms it in float32. Measured on CPU with the saved states (same shapes, the momentum buffer as the Newton-Schulz input, lr_M of the call): the code's `pub` against the `add_` step differs by 1.73e-3 (k=150) and 1.64e-3 (k=500) of |d_mu|; with `upd.float()` first, 1.6e-6 and 5.7e-6. Gate 2 allows 1e-3 per group, so tbm1_gpu would stop at gate 2 at both states with exit 8 and no reading. The smoke cannot see it because gate 2 is printed and not gated there. Fix: `-lrM * upd.float().reshape(...)`, or `q = param.clone(); q.add_(upd, alpha=-lrM); pub = q - param`, which also reproduces the float32 addition. The wmu line already converts before multiplying, and the aux line is float32.

### Checked and in order
- Call k+1: batch rows 32k to 32(k+1) (bso.py run_muon), rates at dec = 1 - k/600 and equal to Tb's captured rates, w = 0.05 + 0.95(1 - 0.95^(k+1)), Adam step count t = adam_step + 1, buffers cloned before the published functions write into them.
- make_pool under tf32_set(True) in place of make_pool_at: the state files hold no pool_md5 or tf32_flags (keys read), so the contract's call cannot be made as written; the substitute is stated in the output and gate 2 checks the batch once item 1 is fixed.
- Polar operator: h(s) is the product of p(x)/x along the five iterates; Q X or X Q with X = M/(|M|+1e-7) matches muon.py L18-L29; Pt ghat equals lr_M max(1,m/n)^(1/2) Q X. Recursion check 4e-15 on both shapes.
- Projector: equals d1_scale.py make_project(scale_term=False, keep=x) with the hb and head removals dropped.
- v_x: stepgap.cg solves G d = -g with g = Pi ghat under tb_split.restricted, so the iterate is the descent step; gate 7 catches a flip (forced run exit 8).
- K, K10r, the Proposition 5.3 identity (algebraic for any s*; closes to 1e-16 in the smoke), the reading rule and its qualifiers, PRED keys (the PREDICT metric keys, state 500 only, none in a smoke).
- Gates 4 and 5: same seeds, set sizes, TF32 setting and line_dir as Tb; run_tb.sh sets no size variable that run_tbm1.sh omits.
- Wrapper and smoke: refusals run before writes, pins and contract md5 pass, outputs stay under $SCRATCH/hn_logs (bso_Tbm1, held/Tb.m1), the smoke commits only in its own clone. Tb took 188 s per state; nine lines fit the 14 min limit.

### Not blocking
- tb_m1.py:470: a KEPT line is marked only when z's own line is cap-set. At state 150 the rays are cap-set, so those ratios have cap-set denominators and the line does not say so (the ROW note does).
- tb_m1.py:454: good() tests cap_set only; a line that ends at the low end of the grid (grid_end "lo") would be read as an optimum. The smoke showed none.
- The smoke does not exercise item 1. A CPU check of `pub` against `add_` on the same batch would.

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | 2. `muon_update` and `adam_update` (the published functions, on clones of the saved buffers and g_B) with the call's rates give −d to ‖Δ‖/‖d‖ ≤ 1e-3 per group;

## Code review of held/Tb.m1/code_r02 (diff md5 b84ed5ebf39a5e4a1df85a9689503a86), fork of the code expert, job 20261214-043058_Tb.m1_code_review_fa4e, HEAD 40b11e1

VERDICT: PASS

RULINGS: MEASURE-ONLY task. No ball, damping or trust level enters; rho_hat_32 is used only through Tb's line rule, labelled a root-test estimate of R [truncation: K = 32]. No §8 non-result is read: one step per state, nothing about training or the end loss.

### The must finding of code_r01 is fixed
- `applied()` (tb_m1.py L303-L309) forms theta_{k+1} - theta_k with `q.add_(update, alpha=-lr)` on the float32 weight, the operation of muon.py L269 and L284; it is used for both groups (L313, L317). The difference in float64 is formed as Tb forms d (tb_split.py `d = A.add(th1, th, -1.0)`).
- A smoke-only PUB CHECK (L318-L338) compares it with `SingleDeviceMuonWithAuxAdam.step` on the same batch and buffers: 0 for both groups at states 150 and 500 (held/Tb.m1/smoke_r02.log). Its 1e-6 tolerance is below the 1.6e-3 the old line gave, so it would have caught it. The class gets clones; the saved buffers are not written.

### The rest
- The diff against code_r01 is that function, the PUB CHECK, TOL_PUB, and the two grep patterns and one `need` line in the wrapper and smoke. MD5SUMS matches the three files; the smoke ran these md5s and ended SMOKE OK, rc 0, provenance unchanged.
- Re-checked: muon_update's blend against the linear form (M = 0.05 g_B + 0.95 m'), the scale factor max(1, rows/cols)^0.5, adam_update's moments, bias correction and eps against the diagonal operator, `muon_set_lr` (dec = 1 - k/600 at call k+1), the reading rule with qualifiers (i)-(iv), and the PRED keys against the four PREDICT metric keys (state 500, none in a smoke). The contract md5 is f5efcc2f. The other items listed for code_r01 are in unchanged lines.
- Gate 2 is gated only in the GPU run and has not been exercised on the GPU; the CPU check bears on the rounding only, the batch gradient is what gate 2 itself tests.

### Not blocking (unchanged from code_r01)
- A KEPT line is marked cap-set only for z's own line; at state 150 the rays are cap-set and the ratio line does not say so (the ROW note does).
- good() tests cap_set only; a line ending at the low end of the grid (grid_end "lo") would be read as an optimum. Neither smoke shows one.

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | 2. `muon_update` and `adam_update` (the published functions, on clones of the saved buffers and g_B) with the call's rates give −d to ‖Δ‖/‖d‖ ≤ 1e-3 per group;
