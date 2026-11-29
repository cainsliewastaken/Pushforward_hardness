# OH1 v2: delta from v1 (worker contract draft, 2026-11-29; arm list finalised from v1's F->soap column)

**Decision.** v2 decides whether the cheaper OH1 at about 16F per step can win **per flop**. v1 cost 80F per step; SOAP costs 4.2F. A v2 arm earns a 3-seed run only if it reaches SOAP's 600-step end (1.3604, seed 5) with fewer flops than SOAP. Otherwise OH1 stops at this design and work moves to the order-1 information defect (the memory direction, theory admin b). The bar is tuned SOAP; tuned Adam is lower per flop on CE (theory admin d), so a win over SOAP is necessary, not sufficient.

**Code: `oh1.py`** (md5 in the report). It gains seven options. With their defaults, v1 is reproduced exactly: 1.8695 / 1.7572 / 1.8875 at 100 steps, as before (`dbg_oh1_v2a/reg.log`).
- `xfit`: the step's scale is read on the next pool batch. The jvp's a_1 and u^T G u, or the whole line objective with raw residuals, come from points independent of u. This is the cheap first step toward Theorem 9 with shrunk ē_k (theory admin b).
- `rint`: the root test runs every n steps. In between, the cap is carried as R·|z_1(u)|.
- `gne`: λ every n steps.
- `a1=shrink`: a_1 = m·u + Σ χ_k² ς_k²/λ_k (control).
- `beyond=real`: when c·η* > R, the step uses the best real loss among 5 points between R and c·η*, instead of the cap (theory admin c).
- `decay` on the line step (theory admin a, A5).
- `ngrid` (line-search grid points).

**Debug, 100 steps, CE seed 5** (`dbg_oh1_v2a`). All arms use samp/gn/gnd, gne=2, rint=10.

| Arm | end/floor @100 | F per step | ×SOAP | Steps at the cap |
|---|---|---|---|---|
| const, jvp, xfit | 1.7666 | 16.1 | 3.9 | 37% |
| pool, jvp, xfit | 1.7761 | 16.6 | 4.0 | 28% |
| const, line k=2, xfit | 1.7647 | 19.0 | 4.5 | 41% |
| const, jvp, xfit, beyond=real | 1.7584 | 20.2 | 4.8 | 82% past R |
| const, jvp, shrink (no xfit) | 1.7600 | 16.6 | 4.0 | 99% |
| const, jvp, xfit, decay | 1.8254 | 16.1 | 3.9 | 31% |
| v1 const line (ref) | 1.7572 | 80.1 | 19 | 99% |
| SOAP 0.025 (K=100) | 1.8695 | 4.2 | 1 | — |

- With `xfit` the cap stops binding: 28–41% of steps against v1's 99%, as expected if the over-prediction came from m·u on the batch that built u.
- Shrink on the same batch leaves the cap binding on 99% of steps.
- **Root test checks:**
  - R carried 8 steps lies 0.4–2.6× from the fresh R, mostly above it late. The carry is unreliable as a cap.
  - R12/R24 = 0.99–1.14, so order 12 overstates R by at most 14%.
  - Option for v2.1: R every step at order 12 (30F), or every 10 steps at 24 with min(carried, last fresh R). Pick it from v1's cap statistics.
- **Per flop, rough:** tuned SOAP (K=600) at the same flops is at step about 390–490 with held/floor 1.39–1.44. The v2 arms are at 1.76–1.78 there. Per step they beat SOAP's own step-100 value by only 1–6% (1.7795 on the K=600 schedule). At 4× the cost, v2 can win per flop only if its per-step lead grows several-fold by step 600.

**Arms (CE, seed 5, K=600).** The list below is provisional, to be confirmed against v1's F->soap column.
- 0: SOAP 0.025.
- 1: the best v1 gain with jvp+xfit (const, unless v1 says pool).
- 2: the same with beyond=real.
- 3: the same with line k=2.
- 4: decay control (theory admin a).
- The capped jvp arm stays as 1 (owner's fix 4); 2 is its comparison with the real loss beyond R.
- **Cost:** about 15–22 s per 100 steps each, so about 2 min per arm at 600 steps, about 8 min in all plus the smoke and check_repro runs. Each arm is one runq process via `run_oh1.sh` with ARMS replaced.

**Prediction slots** (end/floor at 600; "beats SOAP per flop" = reaches 1.3604 with fewer flops than SOAP's 3.75e11):

| Arm | Worker's guess | Theory admin | Per-flop win? |
|---|---|---|---|
| 1 | 1.34–1.38 | | unlikely |
| 2 | 1.34–1.38 | | unlikely |
| 3 | 1.34–1.38 | | unlikely |
| 4 | 1.33–1.37 | | unlikely |
