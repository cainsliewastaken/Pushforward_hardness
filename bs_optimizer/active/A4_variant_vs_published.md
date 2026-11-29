# A4. Find why the SOAP re-implementation in bench/bso.py differs from published SOAP

**Status:** proposed (opened by the closed-directory auditor, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained (`closed/README.md` C6)
The re-implementation matches published SOAP at CE rate 0.02 and differs elsewhere, for example MSE at rate 0.02: 10.60 against 14.53 at seed 5. Published SOAP's own spread across seeds is large there (F1b), so part of the gap may be noise.

## Why it matters
The on-hold directions OH1–OH5 were measured on the re-implementation. Their results can be read only once the difference is understood.

## Plan (from the auditor)
A diagnostic, measure-only:
1. Compare the two codes step by step from the same start: same batches, same state.
2. Switch the four candidate causes one at a time:
   - the `eigh` refresh instead of QR;
   - stepping at $k=1$;
   - the basis during the first 10 steps;
   - eps after the bias correction.
3. Use 3 seeds, both losses and one flop-counting method.

To be written as a contract.
