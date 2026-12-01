# Addendum to the O4 self-numerator survey (active admin am4, housekeeping fork, 2026-11-30)
Amends `active/inbox/2026-11-30_1934_active-admin_O4-self-numerator-survey.md` (md5 516ce0dc; not edited). Sources: tm5's check `$SCRATCH/hn_logs/held/masters/theory5/o4_survey_check.md` (md5 8cb791e3), which found the omission; km3's list of affected results (relay to am4, 2026-11-30). Unaudited until the knowledge delta check.

Paths the survey missed (O4 scale with a numerator built from the direction's own memory):

| # | Path | Numerator, and what defines u | Results resting on it | Routing |
|---|---|---|---|---|
| 11 | `bench/bso.py` L363–367 (`eta=jvp`) | num = −Σ mfil·upd, upd built from mfil (self) | 11-28 OH1 grid arms with `eta=jvp`: arm14 (c=1, NaN; RUNS L35), arm15 (c=0.5, 1.6396; L26), arm16 (c=2, NaN; L34), arm19 (`gncap` + jvp, NaN; L39); ON_HOLD OH1 L13 ("arms 14 and 16 … ended NaN") and L26 ("the `jvp` arms had no R cap") | label: conditional on the scale's numerator |
| 6′ | `bench/oh1.py` default `xfit=0` (L64; survey row 6) used in jvp arms | a₁ = m·u on the same batch (self) | jvp arms of dbg_oh1_gpu1 (1.8875; RUNS L118), dbg_oh1_gpu2 (1.8432; L119), dbg_oh1_v2reg (L130); quoted in contract flags L400 FLAG-1 and L402 FLAG-3 | label: conditional on the scale's numerator |

Not self (km3): OH1 grid arms 1–13 (`eta=line`), arm0/arm20, C6; OH1 v2 (`xfit=1`, next-batch numerator, independent though without xsep); v3/r3 and the ACCOUNTS (4) pi1 values (`xfit=1 xsep=1`); v4. No FACTS or SUMMARY entry is affected (km3). km3 will add an append-only RUNS correction section for L26/34/35/39/118/119/130/400/402 when the hold lifts.

Reading: these NaN / no-cap readings are conditional on a self-memory numerator; they are not evidence about the design's scale or about the theory (per-step cause: the numerator, cf. tm5's D3 and D6 scoring).
