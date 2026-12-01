# TF32POOL — code review (bench-wide machinery finding): the TF32 flag changes the training pool, and replays do not check the pool

This note is by code_auditor:cam, a fork of the calibrated code expert, dated 2026-12-01. It was dispatched by the code lean administrator (term 3). It is a read-only review: no GPU was used, no code was changed and nothing was committed. It records a finding for machinery that the active administrator will stage; it is not a verdict on any task's code. The D1 delta audit of d1_scale.py is a separate task.
RULES_AT: 66e622a HEAD: 8c2a6e0 FRAME_DIFF: read
(The frame diff 66e622a..8c2a6e0 touches CHARTER.md only, in its 2026-12-01 appendix lines: the GPU node need not be empty, the PS11 key, administrators commit their own notes, and the D1 unsigned GPU diagnostic was approved. None of these changes the code row.)

Sources read:
- D1_theory.md, section "Replay diagnostic 2026-12-01 and rev 2.7 decision" (L434ff, tm5, commit fb06096).
- The diagnostic log $SCRATCH/hn_logs/held/D1/diag_replay/gpu_replay_2026-12-01.log.
- gpu_replay_test.py, L25–L40.
- bench/ at HEAD 8c2a6e0: every allow_tf32 site and every make_pool caller, listed below.
- knowledge/RUNS.md L503, L515, L529.
- knowledge/soap/FACTS.md L285, L315, L439 (KG2 labels).

## (1) Mechanism: confirmed from the code
- **How the pool is drawn.** bench/bso.py L64–67 `make_pool(K)` seeds `ys.gs` (L65) and draws the training stream in chunks with `ys.draw` (L66). For CE, bench/yardstick_seq.py L84–88 fills each token as follows: `pr = torch.softmax(TEMP * fwd(TEACH, x[:, :T])[:, t], -1)` (L86), then `x[:, t + 1] = torch.multinomial(pr, 1, generator=gen)` (L87).
  - The teacher forward is a float32 matmul path. The global flag `torch.backends.cuda.matmul.allow_tf32` changes `pr` in its low bits.
  - A uniform draw that falls near a cumulative boundary then flips a token, and every later token of that sequence is conditioned on the flipped one. So on GPU the pool itself depends on whatever flag is set when make_pool runs.
  - For MSE, L81–83 draws x with randint, so the tokens do not depend on the flag. The targets `fwd(TEACH, x) + noise` do depend on it, in their low bits. The pool md5 as gpu_replay_test.py L33 defines it hashes pool[0], the tokens only, so for MSE it would not see the target difference.
  - On CPU the flag does nothing, so CPU smokes are unaffected.
- **The flag at save time and at replay.** Neither bso.py nor yardstick_seq.py sets the flag. The image default is on: tm5 checked `allow_tf32 True`, `float32_matmul_precision 'high'`, override 1. So every saved run made through bso.run_soap / run_muon (sweepM.sh L307 for P6; F1c) drew its pool with TF32 on.
  - d1_scale.py L877 sets `allow_tf32 = False` before `POOL = bso.make_pool(K_RUN)` at L882. Its replay therefore uses a different stream.
- **The log agrees.** With TF32 False the pool md5 is 18eb45c8…, and A and B differ from the saved run by 0.833 and 0.364. With TF32 True the pool md5 is 718b0b1b…, and both A and B reproduce exactly (max|diff| 0). Repeats are bitwise equal under both settings.
  - B's 0.364 is d1_repro's 0.3639. The mechanism is confirmed: 1 seed, an unsigned diagnostic.
- **Correction to the brief's scope.** The flag also changes evaluation, not only the pool. RUNS.md L529 records s5c_readout13_ce_s5's first attempt stopping on "REPLAY MISMATCH k=150: held-out 3.050056934 vs F1c 3.050064564 (rel 2.5e-06)". All four state md5s matched there, and the held-out was evaluated with TF32 off (s5c_readout.py L547) against F1c's value, which was logged with TF32 on.
  - code_r16 turned that comparison into a cross-run record, with no stop.
  - The same effect is what KG2 records for the set draws (FACTS L285, L315, L439: F13 sets drawn TF32 on, F18–F20 TF32 off).

## (2) Every site that sets or depends on the flag, and every pool builder: does the mismatch apply?
Rule: the mismatch applies where make_pool (or a copy of it) runs under a flag different from the one that built the saved run it replays, extends, or is checked against. The saved runs (F1c/F20 SOAP states, P6/MF3 Muon states, OH1/BESTGAIN references) were all built at the image default, TF32 on.

**Affected.**
- **d1_scale.py.** L877 sets False, then L882 calls make_pool, then replay() (L345–369) and muon_step() (L304–343). These are compared with the P6 states, saved TF32 on: mismatch. This is the known D1 case. tm5's rev 2.7 decision covers it, as does the separate D1 delta audit.
- **s5c_readout.py, cmd_readout.**
  - L547 sets False globally. Then draw_sets() (L247ff) builds `pool = bso.make_pool(K)` at L261. Its token hashes hP (L262) are the "training stream" in the OVERLAP check: F_train, D_train, scored_train and sigma_train at L270–273, stop at L279.
  - The states it reads were made by s5c_replay_ce_s5 (RUNS L503) at the image default. So the overlap check compares F/D/B/S against a TF32-off pool, not the stream that trained the states.
  - The D6 shadow xsep draws (generator 7070+SEED, L269) are also drawn TF32 off, while the replay that defines them ran at the default.
  - The check's stated object is "never trained on", and it is not checking that object. An actual overlap of random length-T sequences is unlikely, so a missed overlap is improbable, but the check does not hold as written.

**Not affected: the pool or replay is built at the default before the flag is set off.**
- a1s3_split.py: L246 `state()` builds the pool at the torch default, then L247 sets False. L248–250 also abort unless the rebuilt θ and d_SOAP equal the pins bitwise, which in effect checks the pool.
- d3_scale.py: replay() L265ff (pool L269) runs first in mode_repro L442, mode_states L522 and mode_onestep L804. tf32_off() is called only in draw_sets L427, afterwards.
- d4_onestep.py: replay (L285) runs in the separate cmd_replay process (L333). cmd_onestep L1045 loads states and sets False at L1063.
- a1late.py: each item replays first, then sets False (L788, L913, L1074, L1413). One item runs per process (main L1615: `{1: item1, 2: …, 3: item3}[ITEM]()`), so an earlier item never leaves the flag off for a later replay.
- p1_rough.py: replay() L295 runs first, then L500 sets False.
- tb_split.py: the replay mode (L187, L359) runs at the default ("replay TF32 at the image default", run_tb.sh L58). The analysis main (L520) sets False at L524 and does not build a pool.
- bestgain_grid.py: the BG_TRAINCHECK pool (L196) is built outside `with TF32Off()` (L180–186, which restores the flags), so at the default. This matches the OH1 references.
- p7i2.py: L200 sets False, but there is no make_pool; it loads md5-pinned states.

**Not affected: the flag is never set, so the pool is built at the default, as the saved runs were.**
- bso.py (main L581), oh1.py L1307, muon_replay.py L144, a2_steps.py L258, stepgap.py L176, a1late_state.py L98, a1s1a.py L199, bestgain_save.py L274, dgap.py L49, diag.py L48, xmodel.py L65.
- a5_line.py L91 and a5_tail.py L89, which use a copied make_pool, the same draw.
- d6_onestep.py L172.
- Note: d6_onestep never sets the flag at all, so its own sets (F L402, batches L468) are drawn TF32 on, unlike KG2's off convention in D3/D4. That is a set-convention question for theory, not a pool mismatch.

**Checked as the brief asked; the pool mismatch does not apply.**
- **a1s2_ladder.py L132** sets False at the top of main. It never calls make_pool and never replays: it loads md5-checked states from 1a/1b (L151–154) and draws D and F (seeds 31001/31002, L155–157) with TF32 off.
- **a1s1b_red.py L464** is the same: False at the top of main, no make_pool, md5-checked states (L481–484), D and F drawn TF32 off (L485–487). a1s1b.py L557/L586 is the same pattern.
- Their sets have the same seeds as a1s1a.py's D and F (L238–240), which were drawn at the default. So their "D" and "F" are not 1a's sequences. This is the set-draw difference KG2 already labels (F13 vs F18/F19, FACTS L439), not a pool or replay mismatch.

## (3) Tasks and recorded results that may be affected
These are flags for theory to judge; the science is not judged here.
- **D1 (signed): d1_repro (RUNS L475, exit 6).** The cause is this mismatch. tm5 has already routed it (MISS-ROUTED d1_repro, D1_theory.md). d1_scale and d1_ehat have not run. No recorded D1 result exists to be affected.
- **S5COMMON (signed): s5c_readout13_ce_s5, the next run.**
  - Its OVERLAP independence check (s5c_readout.py L261–279) hashes a TF32-off pool, not the replayed stream.
  - The first attempt (RUNS L515/L529, stopped, no measurement) showed the related evaluation effect, rel 2.5e-6 on held-out.
  - No recorded S5COMMON result exists yet. When readout13 runs, its "F_train / D_train / scored_train / sigma_train = 0" lines will not mean what they say until the pool is built at the replay's setting.
- **A1 stage 1b / stage 2 (closed or history; F18, F19; RUNS L111, L114, L147, L158).** No pool mismatch. Their D and F differ from 1a's sets of the same seeds, which KG2 and FACTS L439 already label. Nothing new from this review.
- **Everything else** listed under "not affected" in (2) replays at the default, as the saved runs did. I found no other recorded result whose pool could differ from its reference.
  - One limit: the default itself was never logged by run_soap / run_muon. "Saved at TF32 on" for F1c, F20 and P6 is an inference from the code (no flag set) plus tm5's check of the image default. The P6 states are the only ones proven, by the log.

## (4) Musts for the fix (machinery for the active administrator to stage; the code auditor reviews it before install)
- **M1: log the flag and the pool md5 at the source.** bso.py is the smallest place, since run_soap, run_muon and every sweep go through it.
  - Add one helper `pool_md5(pool)` with the exact definition of gpu_replay_test.py L33, `md5(pool[0].cpu().numpy().tobytes())`. For MSE also hash pool[1] (the targets), or state that the md5 covers tokens only.
  - Add a helper `tf32_flags()` returning cuda.matmul.allow_tf32, cudnn.allow_tf32, float32_matmul_precision, NVIDIA_TF32_OVERRIDE and TORCH_ALLOW_TF32_CUBLAS_OVERRIDE, as d4_onestep.py L205–209 already does.
  - Write both into bso.main's result json (L579–600) and print them once in the log. Write them into muon_save's meta (L512–518) and the SOAP state saves, so every saved state carries the pool md5 and flags it was trained on.
  - make_pool's draw and its default behaviour stay unchanged: changing the draw would orphan every pinned trajectory, as tm5 notes.
- **M2: every replay or extension asserts the pool md5.** The smallest common place is one bso.py helper, `make_pool_at(K, tf32, want_md5)`. It sets the given cuda.matmul flag (and cudnn) around make_pool, restores the previous flags, computes pool_md5, and stops with a column-0 `POOL MD5 MISMATCH: got … want …` and a non-zero exit before any step uses the pool.
  - Callers pass the md5 recorded for the run they replay (from M1's json or state meta, or a pin in the contract). For legacy runs without a record, they pass a pin established once on GPU: P6 CE seed 5 = 718b0b1ba5c9ac500396aa6699f3d693 (diagnostic log). F1c/F20 SOAP CE seed 5 has no pin yet and needs one GPU pin run (seconds) before its replays can assert.
  - Callers that must use it: d1_scale.py (part of the D1 delta), s5c_readout.py draw_sets L261, which should build at the replay's setting or take the replay's md5. In order of risk after that: tb_split.py replay, d3_scale.py replay, d4_onestep.py cmd_replay, a1late.py replay, p1_rough.py replay, muon_replay.py, d6_onestep.py replay, bestgain_save.py, and bestgain_grid.py BG_TRAINCHECK.
  - a1s3_split.py already asserts bitwise θ/d_SOAP equality and is covered.
- **M3: overlap and "never trained on" checks hash the pool of the run they protect**, built through M2's helper at that run's flag and md5. Today this is s5c_readout.py L261/L269.
- **M4: the stop marker must reach the gate.** `POOL MD5 MISMATCH` contains no gate v6 stop word. Either print it with `INVESTIGATE` on the same line, or have the contract list it as a stop marker and exit non-zero. Both together are best.
- **M5: smallest scope per file.** M1 and M2 are new helpers in bso.py, the one shared module every caller already imports; wrap_common has no Python side. Each caller changes only by calling the helper. The wrappers need no change, beyond grepping `POOL MD5` into provenance where they already grep pass/stop markers (run_s5c.sh, run_d1.sh, run_tb.sh, run_d3.sh, run_d4.sh, run_a1late.sh).
  - A bso.py change moves the md5 that check_repro.sh and repro_ok.sh pin (md5_bso), so it needs a fresh REPRO OK after install. It changes no number if the helpers are not called on the repro path.

## Finding (prose; not a verdict on any task's code, no gate line)
The bench has no guard tying a replay's training pool to the run it replays. The pool depends on the global TF32 flag at draw time. Two callers build it under a flag different from their reference: d1_scale.py (known, routed) and s5c_readout.py (overlap check; new). Fix M1–M4 as above, staged as MACHINERY and reviewed by the code auditor before install. Until then, a contract whose code replays a saved run states the flag at its make_pool call and checks it against the reference's.

QUOTE: bs_optimizer/bench/d1_scale.py | torch.backends.cuda.matmul.allow_tf32 = False                     # contract L67 (KG2)
QUOTE: bs_optimizer/bench/s5c_readout.py | pool = bso.make_pool(K)                            # the training pool (seed 555 + 1000 (SEED - 5))
