# Contract excerpts (verbatim): OH1_v4.md rev 3.1, md5 8a2fa97a622da0dda1487d7a9c71fba9

## Lines 107-109
## Pre-run check (in T6 and the smoke; k5 R-H0b+ 2)
- ppool's g_t is printed against arm 9's 0.033–0.270 and F5's 0.046–0.224 (CE), shifted down by the bounded offset above, with its sd √(v_pool/T). A g_t of 0.4 or more, the current-reading level, is investigated before the runs.
- Separately, the pi1-shadow χ̂ is printed against pi1's 0.41–0.58 (dev runs 0.45–0.52, FLAG-4), with its error.

## Lines 203-212
- **Compute:**
  - one shared 4-GPU interactive node, requested from the owner (account, QOS and time limit asked at the time), one run per lane under its own lock;
  - order:
    - the gate and check_repro;
    - T3c: arm 2 at v2's settings (xfit = 1), edge = R with carry, against v2's logged values;
    - T6 (F/step by series_flops, finiteness, s/step);
    - the pre-run check;
    - the smoke of the exact command (20 steps, printing every logged field);
    - then the CE runs; MSE after P1's result.
  - Fallback: the login GPU, one run at a time, with a memory check.

## Line 186
  - Late g_t (k > 300): CE 0.06 (0–0.15) (t6, with the innovation), MSE 0–0.5 (F5's 0.077 lower end and AF2's 0.016) (55%). By the bounds above, ppool sits at or below arm 3's gain by up to about ½√v_pool plus the coupling.
