# Tb.u6 code review of held/Tb.u6/code_r01/ (code role, dispatcher fork, job 20261214-041309_Tb.u6_code_review_e89b, HEAD 88f5bf4)
CONTRACT: bs_optimizer/theory/inbox/Tb.u6.md signed md5 369c2e2e74316696e7f53b7ee01cf914 (file at HEAD has this md5)
diff_md5 5c6406603bbdb8feab93e736b408a065; tb_u6.py md5 4f0e77d110f7fd2e491da45f101bf66f; run_tbu6.sh md5 18c47b8883fae6b90f3235d9c8ea98d4.

RULINGS touched: "Anything about more than one step or about the final loss." (§8) obeyed: one step at states 150 and 500, the F loss is read, nothing about training or the end loss is printed. Muon is a reference point; no ranking.

## Verdict: PASS

## What was checked and passes
- R-H1 / theory-to-code (read against tb_split.py, bso.py, a1s1b_red.py): the replay loop is run_muon's call (muon_set_lr, zero_grad, batch loss, backward, step) on bso.make_pool(600) under the replay's TF32 flags; snapshots before calls 151 and 501 are deep copies of weights and opt.state_dict(); every call copies the weights in and loads a fresh deep copy of the state, then sets the rates of call k+1; all 66 calls per state run before TF32 goes off. d^b is split by the muon_build groups (bso.muon_split, checked against the replay's names). z = L(theta+d^b) - L(theta+d_mu^b) per sequence on tb_split's F (seed 31002, float64, TF32 off, seq_losses), so Delta_hat has the contract's sign; the two-term SE is THEORY §8(b)'s (var of batch means / 64 plus var of sequence means / 2048). The reading rule (2 SE, share > 0.5) is the contract's. No other theory quantity is estimated.
- Code checks are the contract's list: four theta tensors bit for bit, restored pool call before and after the fresh batches, pool z against DF70 to 1e-8, split to 1e-6. A failure or a non-finite value exits 8 and prints no key.
- DF70 pins: the code's constants differ from the full-precision differences in $SCRATCH/hn_logs/bso_Tb/ce/s150 and s500 results.json by 1.1e-9 and 5.4e-11, inside 1e-8. The pinned smoke_ce replay's theta_150/151/500/501 have the same md5s as the ce replay's, which DF70 read.
- Pins and paths: smoke_ce replay results.json md5 8e64ebbc matches, usable and complete; YOUT u6_ce does not exist; the install adds two new bench files; run_tbu6.sh is executable in held and the installer copies the mode. The keys auxs1_k150, auxs1_frac_k150, auxs1_k500 are whole tokens at line start and reach the node log through the wrapper's grep.
- Smoke (submitter's $SCRATCH/hn_logs/held/Tb.u6/smoke_r02, login CPU, results.json records tb_u6 md5 4f0e77d1): exit path TBU6 PY OK; the restored pool calls reproduce theta_{k+1} with max abs 0 under one thread. smoke_r01's 2.38e-07 failure is the multi-thread CPU case the code now pins.
- Wrapper, end to end in a throwaway clone ($SCRATCH/hn_logs/held/Tb.u6/review_r01_GkqH, shifter, nvidia-smi and repro_ok.sh stubbed, smoke_r02's log as the Python output): TREE CLEAN, CONTRACT OK, PINS OK, PROVENANCE UNCHANGED, TBU6 RUN OK; a rerun on the same YOUT and a run without GATE are refused with exit 3. bash -n passes.
- Time: Tb's 600-step GPU replay logged 17.7 s; the 6 min wrapper limit is inside run_task's limit for a 5 min label; 4096 MiB matches the run spec.

## Not exercised
- The GPU path: replay bit for bit, DF70 to 1e-8, check_repro, the gate and the GPU memory check run first in tbu6_ce.

## Not blocking
- The generator (seed 31111) is re-seeded per state, so both states read the same 64 batches; the docstring says so. The knowledge fact should say it: the two states are not independent batch samples.

QUOTE: bs_optimizer/theory/inbox/Tb.u6.md | 3. On F (2048 sequences, seed 31002; float64, TF32 off; `tb_split.seq_losses`): per sequence, z_bs = loss(θ + d^b) − loss(θ + d_μ^b).
QUOTE: bs_optimizer/theory/THEORY.md | - so the two-term $SE^2={\rm Var}_i(\text{batch means})/B+{\rm Var}_s(\text{sequence means})/|F|$ has expectation
QUOTE: bs_optimizer/bench/tb_split.py | def seq_losses(p, x, y):

DECISION: whether tbu6_ce is run as written
