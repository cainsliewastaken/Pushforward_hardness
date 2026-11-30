# OH1v4_MSE contract rev 2 (active/inbox/2026-11-30_OH1v4-MSE-rev2.md, md5 fa272f218e0563c44ea6325b95e44c96), lines 45-52, verbatim
- **Runs:** arms 1 and 2 × 3 seeds + arm 3 at seed 5 = 7 runs × 600 × 1073F × 1.51e8 ≈ 6.8e14 flops. T6 (MSE, 100 steps, 3 arms) ≈ 4.9e13. Total ≈ 7.3e14.
- **Wall:**
  - OH1 v4's T6 measured about 0.7 s/step at about 251F (CE); scaled by root-test rows (1073/251), about 3 s/step (2–4), about 30 min per run; 7 runs on 4 lanes in 2 rounds, about 1 h;
  - the timeout is set from T6's measured s/step (1.5 × 600 × s/step).
  - A smaller pool would cut this but is untested by F21; it is not proposed here.
- **Compute:**
  - one shared 4-GPU node, requested from the owner (account, QOS and time asked at the request);
  - the order: the gate, check_repro, T6, the smoke (20 steps, printing the pool and batch ρ̂ every step), then the runs.
