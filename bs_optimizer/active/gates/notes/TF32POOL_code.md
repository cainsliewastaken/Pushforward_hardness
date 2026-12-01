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

## Second look at the "not affected" classification (2026-12-01) — code_auditor:cam (expert fork, read-only)
Dispatched by the code lean administrator, term 3. HEAD 6609e5e. No GPU was used, no code was changed and nothing was committed. The classification in (2) above was treated as a claim to test and was rebuilt from the code at HEAD.
RULES_AT: 66e622a HEAD: 6609e5e FRAME_DIFF: read
(CHARTER appendix 2026-12-01 only: the PS11 key, administrators' commits, the D1 diagnostic, the GPU node need not be empty, and knowledge records every result. None of these changes the code row.)

Method:
- Grepped bench/*.py and *.sh at HEAD for allow_tf32, cudnn.allow_tf32, float32_matmul_precision and the two TF32 override variables, then for make_pool, replay(, ys.draw( and multinomial.
- Followed each call chain: a1late.replay, d6.replay, sg.bso.make_pool, mgo.replay and the in-function imports.
- Checked import-time effects. No module sets the flag at import. yardstick_seq draws XH at import (L97–L98), before any script sets the flag, so XH is always drawn at the image default.
- Checked process boundaries. Each wrapper mode is its own python process (d4 cmd_replay/cmd_onestep, tb_split replay/analysis, s5c replay/readout, one a1late item per process).
- Samplers that draw from a float32 softmax: yardstick_seq.draw (L86–L87, the CE pool and every CE set) and bso.sampled_vector (L72–L77, multinomial; the G̃ / shadow sampled outputs).

The image default is TF32 on, and the gated (runq env -i) path is evidenced by these logs:
- node/d4_repro_ce.log L39 logs the flags at the replay ({'cuda.matmul.allow_tf32': True, …}, "torch defaults, F20's path"), and L41 reproduces F1c's held-out 3.050064564 at k=150.
- held/D1/diag_replay/gpu_replay_2026-12-01.log L3/L6: pool md5 18eb45c8… with TF32 False and 718b0b1b… with TF32 True. Only True reproduces P6's saved states (L8 "max|diff| vs saved 0 / 0 … REPRODUCES").
- So the saved references were trained at TF32 on: F1c/F20 SOAP CE seed 5 and P6 Muon CE seed 5 (evidence above). The OH1 v4 references are inferred: oh1.py never sets the flag, and bestgain_replay_mse/_ce reproduced them, REPLAY OK (RUNS L523–L524).

Table. Flag lines and pools/draws are given in execution order. "default" means the image default, TF32 on.

| caller | flag changes and pools/draws, in order | reference to match, and its flag | verdict |
|---|---|---|---|
| d1_scale.py | main L877 allow_tf32 = False → L882 POOL = bso.make_pool(K_RUN) → L886 replay(150,160,160) | P6 Muon states, TF32 on (D1 diagnostic L6/L8) | **AFFECTED** (as the first note; rev 2.7 code owed) |
| s5c_readout.py | readout process: XH at import (default) → L547 False → L249–L253 F/D/B/S inside d4.tf32_off (off, as the contract) → **L261 make_pool (off)** → **L266–L269 shadow xsep draws gen 7070+SEED (off)** → L270–L280 overlap stop. The states come from the replay process (cmd_replay L455–L456 → d6.replay at default). | the stream that trained the states and d6.replay's xsep draws, TF32 on (replay.log L15–L23: REPLAY OK, STATE MATCHES F20 rel 0) | **AFFECTED** (as the first note): the overlap stop hashes TF32-off streams |
| d3_scale.py | each mode replays first: replay L265–L269 make_pool at default (mode_repro L442, mode_states L522, mode_onestep L804) → draw_sets L426–L432 tf32_off then D/A/F | F1c held-out exact; F20 pins bit-exact (node/d3_states.log L21–L22 "PIN 150 OK … bit-exact", "PIN 500 OK"); D3 repro against F20 corner a, whose sets were drawn off (a1s3_split L247 before L261) | NOT AFFECTED (proven by the pins) |
| d4_onestep.py | cmd_replay process: run_loop L280–L285 make_pool at default; L355 saves pool_hashes.json from that pool. cmd_onestep process: L1063 False → L1066–L1075 sets off → L1082 overlap uses the SAVED pool hashes | F20's path, TF32 on (d4_repro_ce.log L39/L41) | NOT AFFECTED. Its overlap check already reads the replay's own pool (the pattern M3 asks for) |
| a1late.py (items 1, 2, 3, 2r5) | replay L401–L410 make_pool at default (called first: item1 L787, item3 L911, item2 L1072, item2r5 L1411) → the item sets False (L788/L913/L1074/L1413) → draw_sets L530–L535 inside tf32_ctx(False) → item 1's sampled_vector L856 inside tf32_ctx(Y1TF32), readings only | F20/P4 pins, bit-exact on GPU (pin_check L465ff); F1c | NOT AFFECTED |
| p7i2.py | run L198 P.replay → **a1late.replay L410 bso.make_pool at default** → L200 False → L201 P.draw_sets (off) | item 2r5's replay at k=400 (same path, same flags); F20's trajectory (TF32 on). The k=500 run reproduced item 2 exactly: node/p7i2_solve_k500.log L33 "REPLAY OK k=500: L_D … rel 0" | NOT AFFECTED. **Disagreement with the first note**: it said "no make_pool; loads md5-pinned states". p7i2 does build the pool (L198 → a1late.py L410), at the default, which is right |
| p1_rough.py | main L499 replay (L293–L295 make_pool, default) → L500 False → L504 xP = its own 256-sequence root-test pool, seed 31041 (off; md5 recorded, L505) | F1c (default); xP is not a saved stream | NOT AFFECTED |
| tb_split.py | replay process: module-level MODE == "replay" exits at L358–L359 before the analysis imports; replay L187–L241 make_pool at default; reproduction against the MF3/P6 run, refusing unless usable (L307, L335, L351). Analysis process: L362 import a1s1b_red (XH at import, default) → L524 False → L583 D/F/A sets (off); no pool | P6 Muon states, TF32 on (D1 diagnostic L6/L8) | NOT AFFECTED (inferred from the code plus the P6 evidence; the replay's own REPRODUCES gate guards it at run time) |
| a1s3_split.py | main L245 reads the flag → L246 state() L106–L108 make_pool at default → L247 False → L248–L250 abort unless θ and d_SOAP equal the pins bitwise → L261 sets (off) | F18/F20 pins, bit-exact | NOT AFFECTED (proven by the bitwise abort) |
| bestgain_save.py | no flag set: L274 make_pool and L275 oh1.run_oh1 at default (xsep and sampled draws inside oh1 at default); L284 mgo.replay is a JSON comparison | OH1 v4 reference run (inferred on; REPLAY OK, RUNS L523–L524) | NOT AFFECTED |
| bestgain_grid.py | cap pool LOADED from pools.pt with its hash list checked (L470–L479); L180–L186 F, batches and their xsep inside TF32Off (fresh scoring draws; the contract says TF32 off); L196 BG_TRAINCHECK pool outside TF32Off (default; BG_TRAINCHECK is refused on gated runs, run_bestgain.sh L48) | state xsep hashes saved by bestgain_save (default) | NOT AFFECTED |
| bestgain_t0.py | no flag, no draw; loads pools.pt and state files (L122, L144) | — | NOT AFFECTED |
| d6_onestep.py | replay L165–L172 make_pool, L204 sampled_vector (gen 4242), L208 xsep (gen 7070) all at default (no flag anywhere in the file); onestep L402 F and L445/L468 batches and G̃ at default; no train-overlap check | F1c k=10/20 and F20 pins (replay.log REPLAY OK, STATE MATCHES rel 0) | NOT AFFECTED for the pool. F (seed 31002) is drawn on, not as F20's off F; the D6 contract rev 4.8 L25 does not claim it equals F20's set. Set convention already recorded (RUNS L542 (a)) |
| muon_replay.py | no flag: L144 make_pool at default (called from sweepM.sh's own process) | the P6 run it replays (on) | NOT AFFECTED |
| oh1.py (OH1 v4, MSEgap arms) | no flag: L1307 make_pool, L866 cap pool, L956 xsep at default | its own run / the OH1 v4 reference (on) | NOT AFFECTED |
| mse_gap_onestep.py, mse_gap_sched.py, measerr.py | JSON and log comparisons only; no make_pool, no draw, no flag | — | NOT AFFECTED |
| bso.py main, a1late_state.py, a1s1a.py, a2_steps.py, stepgap.py, dgap.py, diag.py, xmodel.py, a5_line.py, a5_tail.py | never set the flag; pools and sets at default | F1c (they are on its path) | NOT AFFECTED |
| a1s1b.py, a1s1b_red.py, a1s2_ladder.py | False at the top of main (L557, L464, L132), no make_pool, md5-checked states, D/F sets drawn off | — | NOT AFFECTED for the pool. Their D/F differ from a1s1a's same-seed sets drawn at default; this is the KG2-labelled set difference (FACTS L439), as the first note says |

Disagreements with the first note:
1. p7i2.py: the first note said "L200 sets False, but there is no make_pool; it loads md5-pinned states". That is wrong. L198 calls a1late.replay, which builds bso.make_pool at a1late.py L410 at the default, before L200. The verdict NOT AFFECTED stands on the corrected evidence (pool at default, the same flag as the reference; k=500 replay rel 0 against item 2).
2. Callers the first note did not list are added here, all NOT AFFECTED: bestgain_save.py, bestgain_t0.py, muon_replay.py's process context, oh1.py, mse_gap_onestep.py, mse_gap_sched.py, measerr.py and the bso.sampled_vector draws (d6 replay L204, a1late item 1 L856).
3. No other verdict changes. In particular, the first note's tb_split and a1s3_split entries are confirmed, with the added detail that tb_split's analysis process draws XH at import before L524.

AFFECTED or NOT PROVEN beyond d1_scale and s5c_readout: none.

Tb and P7i2 signs of 2026-12-01: this review does not contradict either. Tb's replay builds its pool at the default, the same flag as P6 (TF32 on, proven by the D1 diagnostic). P7i2's replay builds its pool at the default, the same flag as F20 and item 2r5. Both signs stand on this point.

Runs that depend on the two AFFECTED callers (flags for theory to judge; the science is not judged here):
- d1_scale.py: d1_repro (RUNS L475, exit 6, already MISS-ROUTED). d1_scale and d1_ehat have not run. The D1 rev 2.7 code round (pool at TF32 on, POOL MD5 MISMATCH stop) is still owed.
- s5c_readout.py: s5c_readout13_ce_s5 (RUNS L515/L529, stopped, no measurement). No recorded S5COMMON measurement depends on the overlap stop yet. The code_r17 musts in S5COMMON_code.md stand.

## Round 1 review of the staged TF32POOL set (code_r01, am4) — code_auditor:cam (expert fork), 2026-12-01
Dispatched by the code lean administrator, term 3. Review only: no install, no sign, no GPU, nothing committed.
RULES_AT: 66e622a HEAD: 3cb8a50 FRAME_DIFF: read
(The frame diff 66e622a..3cb8a50 touches CHARTER and SWARM_SETUP only. The changes are: the GPU node need not be empty; knowledge records everything new as a fact; tests run in parallel; the point of the secondary roles; debt is tracked by code; and the gate will refuse a run whose earlier runs have no outcome fact. None of these changes the code row. The code findings below are "new" in that sense, so they are knowledge's to record as a fact.)

Scope: `$SCRATCH/hn_logs/held/machinery/tf32pool/code_r01/`. MD5SUMS were verified, and each staged file was checked against the stated md5: bso.py 9b09d4b0, d1_scale.py 6143fa07, s5c_readout.py 91facff1, run_s5c.sh 27ec5d0f, run_d1.sh 4835f7d4. The base/ copies are byte-identical to the installed files at HEAD (bso.py 6e264a04, s5c_readout.py 7b10b604, run_s5c.sh b52b02c9, d1_scale.py 5227b20f, run_d1.sh b7b86967). I made my own diffs against the installed files and did not rely on the staged .diff files. This section covers bso.py, M1–M4 and the re-sign list. S5COMMON code_r17 is in S5COMMON_code.md and the D1 delta is in D1_code.md, both under today's date.

### bso.py: every changed line, traced
Only additions; make_pool (L64–L67) is unchanged.
- L70–L76 `pool_md5(pool)`: md5 of the pool[0] bytes, as gpu_replay_test.py L33. The docstring says it covers tokens only (MSE targets are not covered). Traces to M1.
- L79–L85 `tf32_flags()`: the five flags of d4_onestep.tf32_flags. Traces to M1.
- L88–L105 `tf32_set(on)`: traces to M2.
- L108–L109 `PoolMD5Mismatch`: traces to M2 and M4.
- L112–L134 `make_pool_at(K, tf32, want_md5)`: traces to M1 (print), M2 and M4.
- L607 run_muon meta gains pool_md5 and tf32_flags, written into every saved Muon state. Traces to M1.
- L649–L650 and L669: bso.main prints the pool md5 and flags once, and its result json gains the two keys. Traces to M1.
- No line traces to none.

### tf32_set (what the staging fork asked me to check)
- Save, set and restore:
  - `__enter__` saves (precision, matmul, cudnn) before it sets anything, then sets matmul and cudnn allow_tf32 to `on`.
  - `__exit__` restores the precision, then matmul, then cudnn. It returns False, so exceptions propagate.
  - A `with` block calls `__exit__` on every exit path, exceptions included. Nothing in the class can leave the flags changed.
- Checked in the image on CPU (torch 2.10; the flags are settable without a GPU), in the order the callers use them:
  - default ('high', T, T);
  - s5c L561 matmul off ('highest', F, T);
  - in tf32_set(True) ('high', T, T);
  - after exit ('highest', F, T);
  - inside and after d4.tf32_off (unchanged);
  - after an exception raised inside tf32_set(True) ('highest', F, T), i.e. restored;
  - tf32_set(False) from the default: (F, F) inside, (F, T) restored.
- Torch 2.10 couples precision and the matmul flag: setting matmul allow_tf32 sets 'high'/'highest'. So restoring precision first and the flag second ends in the saved pair for every pair this project uses.
- WORDING / should S1 (non-blocking):
  - If a caller had set precision 'medium' with the legacy API, the legacy flag write in `__exit__` would leave 'high'. In this image, the next `torch.get_float32_matmul_precision()` (inside tf32_flags) then raises RuntimeError ("mix of the legacy and new APIs"); I reproduced this with set 'medium' then `allow_tf32 = True`.
  - No bench file sets 'medium', so it is not a must.
  - The docstring says the precision is set on enter; in fact it follows the flag. Say so.

### make_pool_at
- The md5 is computed from the pool it would return (`got = pool_md5(pool)` after the draw).
- On a mismatch it prints the column-0 `POOL MD5 MISMATCH: got <md5> want <want> INVESTIGATE` and raises PoolMD5Mismatch. The pool is never returned, and the flags are already restored (the draw is inside tf32_set).
- With want None on cuda it raises ValueError before drawing, so a GPU path can never go unchecked.
- On CPU with want None it prints `POOL MD5 NOT CHECKED (cpu)` and returns.
- On CPU with a want it compares and stops. The CPU smokes use this to exercise the stop. CPU TF32-on pool md5 at seed 5, CE, K 600: 1944443eb06534e5d6f4bccbdc3d63fd, not the GPU pin, as expected.
- The exception path was run on both callers (sections below).

### Existing callers when the new helpers are not used
Every existing caller of bso.py reaches only make_pool, run_soap, run_muon or main.
- make_pool and run_soap are unchanged.
- run_muon gains two meta keys. pool_md5 reads `pool[0].cpu()` bytes: no RNG, no arithmetic on the step path.
- main gains one print line and two json keys.
- No existing code reads the new keys or parses that line:
  - repro_ok and check_repro grep `^ARM` (exactly one) and `end/floor`; the new line starts with "POOL MD5" and contains no gate stop word.
  - d1_scale and muon_replay load saved states by key (`params`, ...), and extra keys are ignored.
- Saved Muon state files made after install will have new md5s. Existing pinned states are untouched.

My own identity check (scratch clone at HEAD 378b6dc with the staged files committed, CPU, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, `bso.py 20` with a SOAP arm 0.02 and a Muon arm 0.04/0.16 with saved states):
- 1 thread, installed vs staged: the held-out histories of both arms are identical; end/floor is 2.5605 / 2.3082 for both versions; the params of the saved Muon states at 0, 10 and 20 are equal bitwise. The staged json and states carry only the two extra keys (pool md5 5fce8106 for K = 20 on CPU).
- 4 threads, installed twice: the histories differ (SOAP end/floor 2.5588 vs 2.5591; Muon 2.3081 both, histories not equal). This is pre-existing CPU thread nondeterminism (reduction order with OMP threads > 1), present with the installed file alone. am4's 2.5589 vs 2.5595 is the same effect.
- It does not weaken the identity claim:
  - At 1 thread the installed file is deterministic and the staged file reproduces it bitwise.
  - The diff adds no arithmetic on any step path.
  - The GPU's bitwise reproduction is checked separately, by check_repro after install (below).

### M1–M4 against the staged set
- M1 partial:
  - Done: bso.main's print and json; every saved Muon state.
  - Not done: SOAP-state saves (d6_onestep.replay, a1late_state, bestgain_save; bso.py saves no SOAP state).
- M2 met: one helper, make_pool_at. D1 and S5COMMON call it; no copy.
- M3 met for s5c_readout: the overlap pool and the shadow draws are at the replay's flags (S5COMMON_code.md).
- M4 met: the INVESTIGATE word is on the mismatch line. D1 exits 9 (wrapper 6); S5COMMON exits 8.

### Ruling on M1 partial and the unchanged replay callers: a recorded follow-up, not a must for this round
A must needs a path by which a wrong number or a silent mismatch can happen now.
- The second look (c0a57c4) traced the 29 other pool and replay callers. Every one builds its pool at the image default, the setting under which its reference was saved, or checks its states bitwise against pins.
- Only d1_scale and s5c_readout were AFFECTED, and both are fixed in this set.
- With no other caller changing the flag before make_pool, no recorded or pending run can draw a different pool today. What is missing is a guard against a future change, so this is not a must.

OPEN ITEM TF32POOL-F1 (owner of the assignment: the active administrator; check: the code auditor, in each owning task's code round):
- (a) Move every remaining replay or extension pool to bso.make_pool_at with its reference's md5 and flag: tb_split.py replay, d3_scale.py replay, d4_onestep.py cmd_replay, a1late.py replay (which p7i2 reaches through it), p1_rough.py replay, muon_replay.py, d6_onestep.py replay, bestgain_save.py, and bestgain_grid.py BG_TRAINCHECK.
- (b) Record pool_md5 and tf32_flags in every SOAP-state save: d6_onestep.replay, a1late_state.py and bestgain_save.py.
- Deadline: in the next code round of the task that owns each file, and before any of those replays runs under code that sets the flag before make_pool.
- It matches theory's follow-up #10.
- Until it is closed, my code-row checklist adds one item: any new or changed code that sets a TF32 flag before a pool or replay draw must use make_pool_at with a pin, or it FAILs.
- Pins: P6 Muon CE seed 5 and F1c/F20 SOAP CE seed 5 share 718b0b1b (same seed, K, B and loss; S5COMMON_theory.md). Other seeds and losses have no pin yet.

### What the CPU run cannot show, and the GPU check that covers it
1. The GPU pool md5 is 718b0b1b under make_pool_at(True).
   - check_repro after install runs `bso.py 600` at CE seed 5 with the image default, and its log now prints `POOL MD5 <md5>`. It must read 718b0b1b, which also checks the F1c/F20 inference directly.
   - Then the `POOL MD5 OK 718b0b1b…` line of the first gated run of each task: s5c_readout13_ce_s5, and d1_repro.
2. The overlap counts on the real pool: the OVERLAP/SETS line of s5c_readout13_ce_s5, the first run after the fix (contract rev 1.4 L35).
3. GPU bit identity of bso.py:
   - check_repro must print REPRO OK 1.3642. It is needed after install anyway, since md5_bso changes and repro_ok refuses older logs.
   - d1_repro's 150 → 160 bitwise replay with the TF32 regions on.

### Re-signs after install (bound to USES; my check of am4's list)
Re-sign at the install HEAD:
- S5COMMON: bso, s5c_readout, run_s5c, d1_scale and run_d1 are all in USES.
- D1: bso, d1_scale and run_d1.
- P7i2 and Tb: bso. Both have pending runs.
- D6: bso.
- BESTGAIN: bso, only if it runs again; BGPRIOR gets its own code round.
- D4: bso only. Its USES has no d1_scale or run_d1; that was a mislabel in am4's list. Fold the re-sign into code_r25.
Correction: D3's USES does hold bso, d1_scale and run_d1, but D3 is finished. Re-sign it only if it runs again.
Tasks with no USES bind the whole tree (P1, P6, P7, OH1v4, OH1v4MSE, OH1v5, MSEgap, OH1r3) and are finished: re-sign only if they run again.
Before any of these runs, the GPU node needs a fresh check_repro (REPRO OK) after the install, because md5_bso changes.

Verdict on the bso.py machinery (M1 partial, with M2–M4 met): PASS. Findings for its next revision, none blocking:
- S1: tf32_set's docstring and the 'medium' edge.
- Open item TF32POOL-F1 as written above.
Install by the active administrator; signs follow at the install HEAD.
CODE: PASS
