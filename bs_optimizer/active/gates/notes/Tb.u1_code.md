# Tb.u1 code review of held/Tb.u1/code_r01/ (code role, dispatcher fork, job 20261214-024426_Tb.u1_code_review_eaf7, HEAD 2405228)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.md signed md5 7a66ed13181818599b51f2cba8f4d6b9 (file at HEAD has this md5)
diff_md5 2615f369da59b92ccf0af1a39aa42034; tb_why.py md5 7f91d4d3a7d0f9135355aa0a4c4d8f8d; run_tbu1.sh md5 c0b577d8b55aba0cbc7d0932d17b08e4.

RULINGS touched: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1) obeyed: s*_GN, s*_H and the two-scale solve are order-1 / second-order readings under their own names, the decrease is read on the real loss. "Anything about more than one step or about the final loss." (§8) obeyed: one step at one state; the rate readout is printed only.

## Verdict: PASS

## What was checked and passes
- R-H1 / theory-to-code: a_x = -g_A.d_x, c_xy = d_x.G_A d_y (stepgap.Gv, the Gauss-Newton product per point for both losses), h_xy from an exact double-backward product of the same A loss (hvp, chunk weights sum to the mean); s*_GN = a/c, s*_H = a/h; (s_mu, s_a) = C^-1 a with the symmetrised cross term; u2 = s_mu d_mu + s_a d_a; multiplier two.s_line * s_x * lr_x(k). s_line is tb_split.line_dir unchanged (root test on D, 25-point line on A to 0.999 rho_hat_32, scored on F); its grid ratio 1.468 is printed. d = theta_{k+1} - theta_k with bso.muon_split, checked against the replay's groups.
- Code checks match the contract's list and tolerances (split 1e-6, symmetry 1e-10, one-JVP 1e-8, central difference 1e-4, Phi1 ordering); a failure or a NaN exits 8 before any reading.
- Reading rule: factor 1.25 classes; A = W >= 0.10 dec(d) and >= 2 SE at every state, B = W < 0.05 dec(d), else C; a cap-set, unrun or dec(d) <= 0 line gives C. W = lf_d - lf_u2 paired per sequence on F, the sign of dec(u2) - dec(d).
- PREDICT keys s1gn_{d,a,mu}_k150 and gain2_k150 are printed as whole tokens and the wrapper's grep carries them to the node log; smoke keys carry smoke_ and cannot score.
- Pins: both replay results.json md5s match, the replays are usable and complete, tensors are manifest-checked. Outputs go to new directories under $SCRATCH/hn_logs/bso_Tb; the install adds two new bench files; the held run_tbu1.sh is executable as the RUN command needs.
- End to end (login CPU, YN=YNA=YNF=32): the wrapper in a throwaway clone holding the signed contract ($SCRATCH/hn_logs/held/Tb.u1/review_r01_xwnqCv, ce, states 150 and 500; its copy of run_tbu1.sh differs only in letting the smoke pass the YDEV=cuda refusal) gave TREE CLEAN, CONTRACT OK, PINS OK, tb_why.py exit 0, PROVENANCE UNCHANGED, TBU1 RUN OK; tb_why.py alone also ran mse state 150 with every code check passing. bash -n passes. The GPU gate, check_repro and the GPU memory check were stubbed or skipped and were not exercised. Smoke numbers are not results.
- Time: 8 root tests and 4 lines per state; the 8 min wrapper limit is inside run_task's limit for a 6 min label.

## Not blocking
- tb_why.py:347 counts 4 G products per state (4 * 3) where the code makes 2 (2 * 3), and the docstring says two; a cost estimate only, small beside the root tests.
- tb_why.py:84-93, 242-245: a line that ends at the grid's lower end (grid_end "lo") is not marked unreadable and would be classed against the grid bottom; no smoke direction did this. Read grid_end in results.json if an s_line is near 1e-4 of smax.
- results.json "lines" records carry tb_split's own label ("a partial answer to R8 (F17)"), which this contract does not claim; the knowledge fact should use this contract's labels.
- run_tbu1.sh:30 refuses YDEV=cpu even with TBU1_WRAP_SMOKE=1, so the wrapper's smoke branch cannot be run as shipped.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.md | - A (two scales): mean W ≥ 0.10·dec(d at s_line) and ≥ 2 SE at both states, u2 not cap-set.
QUOTE: bs_optimizer/bench/tb_split.py | sA, LA, flag = sg.line(th, u, xA, yA, smax)
QUOTE: bs_optimizer/node/swarm/run_task.py | "CUDA_VISIBLE_DEVICES": "0", "GATE": tid}

The decision the runs serve (from the active note): whether a design's per-step scale for the non-matrix tensors is set separately from the matrices' or one scale along the whole step is kept
