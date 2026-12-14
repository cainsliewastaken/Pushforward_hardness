# E9R.u1.u2 code notes (append-only)

## Code review, held/E9R.u1.u2/code_r01 (diff md5 af6f6de6dfb2294286b4f637205b3c30) (dispatcher fork of the code expert, job 20261214-124218_E9R.u1.u2_code_review_c79c, HEAD b25cc567): PASS

RULINGS (BEST_STEP): none touched; the script measures one published code's arithmetic, with no statement about a step or about training.

Reviewed: e9ru1_soapmem.py md5 a14388b1fa1b249c7a35d51b7d7181d9 (the only file; a new file, bench/e9ru1_soapmem.py does not exist) against theory/inbox/E9R.u1.u2.md revision 1.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u2.md | At call t set p.grad = g_t and call `step()`. The memory depends only on the gradients, not on p or on the rate.

## Contract to code (R-H1)
- Inputs: soap.py md5 d90c23e2 and replay_soap.pt md5 e7be0973 are pinned (L31, L33) and checked before import and load (L177-L181); both md5s recomputed here and equal. soap.py is imported unmodified from the pinned folder (L182-L183). The file holds the keys the script indexes: g_mu float32 501 x 55296, 12 names, live_memory float32 at keys 150 and 500, calls 501.
- Feed: soap.py read. step() skips call 1 (so c_1 = 0); exp_avg, Q and GG depend on the gradients only (weight_decay 0; the default lr moves p, which feeds nothing back into the memory). L144-L158 matches e9ru1_mem.py replay_soap L236-L249: at k = t-1, before call k+1, project_back(0.9 exp_avg + 0.1 project(g_{k+1})). max|Q^TQ - I| is taken at the same two k.
- a_k (L113-L118): c_t = 0.1 * 0.9^(k+1-t) for 2 <= t <= k+1, c_1 = 0, float64; row t-1 of g is g_t. Computed from the saved file on CPU: |a - live|/|live| = 0.0020257 and 0.0020857, which agrees with the contract's 0.0020 and 0.0021 and fixes the row order and weights.
- e_arm = |m - a|/|a|, per tensor in names order; |m_on - m_off|/|m_off|; r = e_off/e_on; (a) both <= 0.1, (b) both >= 0.5, else (c) (L204-L250). Verification 1 (1e-4), 2 (10%), 3 (flags of both arms, difference > 0) as written; non-finite and NaN comparisons fail. A failed check halts with exit 9 before any E9RU1SM_E_ key or end state is printed (L232-L237).
- Arms: one flag changed by bso.tf32_set around the whole arm; L138 sets the float32 precision to match, so tf32_flags() can be read after a tf32_set block has exited. Arm on reproduces the replay's flags (mem/log.txt L4: True, True, 'high').

## Run
- Staged smoke held/E9R.u1.u2/smoke_r02: same file md5, both arms, real inputs, ends SMOKE_E9RU1SM OK in 9.4 s on CPU; yardstick_seq.py and bso.py md5s equal bench at HEAD. 500 calls per arm on the GPU fit the contract's 3 minutes.
- The real-mode decision path the smoke does not run (L212-L257) was run on the login CPU with a copy in a temporary folder, the cuda refusal removed and run_arm replaced by saved or made-up vectors (no SOAP pass, nothing measured, folder deleted): end states (a), (b), (c) each print with the four keys, exit 0; identical arms halt on V3, exit 9.
- RUN line: cwd bench after the install map; YDEV is the only environment variable the script needs beyond SCRATCH (the run above set no YLOSS or YSEED). The output folder bso_E9Ru1/soapmem does not exist and an existing one is refused.

## Non-blocking notes
1. The two arms' moment vectors are not saved (L193-L198). The contract's Lookups list of products (log.txt, results.json) is met; its R-H0b products line also says the two first moments are "made". Saving them would let a later question be answered without a rerun.
2. The PREDICT lines are in the contract file only; node/predict_score.py reads active/gates/notes/E9R.u1.u2_theory.md, which does not exist, so theory scores this run by hand unless that note is written before the run.
3. The device is not fixed by the script; V1 would halt the run if the GPU did not reproduce the replay's arithmetic within 1e-4.
