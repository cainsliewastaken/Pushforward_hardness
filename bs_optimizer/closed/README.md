# Closed directions

Nothing here is rerun. Closing is rare and deliberate: an entry meets all five conditions of the charter's closure standard (§8), including the owner's explicit approval, and it states the narrow scope that is closed.

On 2026-11-28 entries C1–C5 and C7 were closed too quickly. They were moved back to `../active/ON_HOLD_2026-11-28.md` as **on hold: inconclusive** (H1–H6).

## C6. The SOAP re-implementation inside `bso.py` as a baseline (**pending the owner's approval**)

**Scope:** only the use of that re-implementation as the baseline. Nothing about any optimizer direction is closed.

**Fact:** it matches published SOAP only at CE rate 0.02 (1.3652 against 1.3642; the published value is from the session output only).

| Rate | Re-implementation | Published |
|---|---|---|
| CE 0.03 | 1.3459 | 1.3680 |
| CE 0.04 | 1.3502 | 1.4699 |
| CE 0.05 | 1.4640 | 1.4719 |
| CE 0.06 | 1.4807 | 1.8007 |
| MSE 0.01 | 11.77 | 12.34 (session only) |
| MSE 0.015 | 11.68 | 12.33 |
| MSE 0.02 | 10.60 | 14.53 |
| MSE 0.025 | 10.67 | 23.21 |
| MSE 0.03 | 16.92 | 10.95 |

The flop counts differ too: 4.78e11 against 3.75e11 for 600 steps.

Code: `../bench/bso.py`. Logs: `$SCRATCH/hn_logs/bso_slurm/arm0` and `arm20`, `bso_controls_*.json`, `bso_soapT_*.json`.

Candidate causes, not verified:
- an `eigh` refresh instead of QR;
- stepping at $k=1$;
- the basis during the first 10 steps;
- eps added after the bias correction.

**Why closed:** the charter (§4) makes published SOAP the only baseline.

## C8. Plan v2 ("tune SOAP's settings by the derivative, then design")

**Done:** `PLAN_v2_rejected.md` in this folder.

**Scope:** only that plan as the project's method. The derivative of the gap remains a tool (`../theory/TOOLS.md` T1) and may be used in a direction (H6).

**Why closed:** rejected by the owner, 2026-11-28: "Figure out WHY something works, and what can be improved... Then design improvements."

`C1_bench_snapshot/` and `logs/` hold code and logs that the H entries cite.
