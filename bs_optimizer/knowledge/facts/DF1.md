# DF1. BESTGAIN rev 1.5, CE: derived ĝ beats g = 0.1 one step at all three OH1 v4 arm-1 states; per-step best g censored at the grid top g = 1
Area: designs

One scalar gain g on every tensor (run bestgain_grid_ce). CE, seed 5, 1 seed, **preliminary**; 8 batches per state (seeds 41000–41007); F 2048 (seed 31021). States: OH1 v4 CE arm 1 (gain = ppool) at k = 60, 100, 300, replayed exactly (DF3). Both gains share the arm's carried prior m⁻ at the state, with the design's scale and cap (0.999·ρ̂₃₂). J̄(g) = mean change of the F loss over the 8 batches for one step at gain g (negative = decrease); SE: E12 (b) crossed SE, 7 dof, 2-SE convention.

Rows: state k. Columns: argmin g on the grid; bracket and 2-SE union bracket; resolved or not; J̄ at g = 0, 0.1, ĝ, 1; J̄(ĝ) − J̄(0.1) (SE); vertex of the (ii) quadratic fit (SE); cells with η̂* < 0; cap-set cells.

| k | argmin g | bracket; 2-SE union | resolved | J̄(0) | J̄(0.1) | J̄(ĝ) | J̄(1) | J̄(ĝ) − J̄(0.1) (SE) | (ii) vertex (SE) | η̂* < 0 | cap-set |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60 | 1.0 | [0.95, 1.0]; [0.95, 1.0] | no | +7.8e-5 | +5.3e-5 | −0.00786 | −0.01734 | −0.00792 (0.00076) | 0.612 (0.015) | 13 of 120 | 23 of 120 |
| 100 | 1.0 | [0.95, 1.0]; [0.95, 1.0] | yes | −0.00388 | +2.46e-4 | −0.00279 | −0.01648 | −0.00304 (0.00066) | 0.477 (0.011) | 25 of 120 | 0 of 120 |
| 300 | 1.0 | [0.95, 1.0]; [0.8, 1.0] | no | +6.24e-4 | +1.51e-4 | +1.9e-5 | −0.00498 | −0.000132 (2.6e-5) | 1.113 (0.044) | 13 of 120 | 0 of 120 |

- ĝ beats g = 0.1 at all three states, each difference beyond 2 SE.
- Best gain censored, not located: argmin is the grid top g = 1 at every state; the grid stops at 1.
- J̄(0.1) at CE is near zero (point means +5e-5 to +2.5e-4); per-batch J at g = 0.1 was not saved, so its SE is unknown: a readout, not a resolved sign.
- Prior direction u(0) (g = 0), η̂* over the 8 batches: mean −2.42e-3 / −8.61e-3 / −2.84e-3, SE 9.42e-4 / 1.36e-3 / 2.09e-3, mean/SE −2.57 / −6.34 / −1.36, negative in 7 / 8 / 6 of 8 batches (k = 60 / 100 / 300): resolved negative (prior points uphill on fresh data) at k = 60 and 100 only; k = 300 a readout.
- (ii) fit excluded g = 0.7 and 1.0 at k = 60 and 100, none at 300. BG2 (diagonal G/S in SOAP's basis, a stand-in) g† 26.1 / 13.0 / 28.3, "agree: no" at every state; no decision reads it.
- S6 trigger fired at k = 100 ((i) bracket and (ii) vertex differ by more than 0.1); not evaluated (null) at k = 60, 300.
- U check u(ĝ, saved ν) against taken u: max |diff| 0 at every state; den ≤ 0 cells 0.
- Flops 1.18e13 (78024 F).

Run: `$SCRATCH/hn_logs/bso_BESTGAIN/grid_ce/` (041337e; contract BESTGAIN rev 1.4). Scored: missed (best gain about 1, not near ĝ or 0.1). **Open.** WHY-OPEN: the carried prior m⁻ points uphill on fresh data at CE k = 60/100, so the per-step best gain goes to the grid's top; TEST `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (one-step tests). Contrast with the arms' own trajectories (DF2): `knowledge/SUMMARY.md` R14, REQUESTED. Design-fact submission: `active/inbox/2026-12-01_1345_active-admin-am4_BESTGAIN-grid-design-fact-r3.md`.
- Per-batch scale sign (from `knowledge/inbox/merged/2026-12-07_1800_main_theory-merge-facts.md`, merged 2026-12-08) (theory MEMORY_GAIN §11.2 scope note; info[g].es = per-batch scale before the cap): the sign of the per-batch scale is mixed at 2/15, 3/15 and 6/15 gains (k = 60, 100, 300), i.e. the numerator's noise there is as large as its mean. Cap-set cells as above (23/120, 0/120, 0/120).

Records (contracts, submissions and runs this fact was taken from): `2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md`, `2026-12-01_1227_theory-admin_bestgain-prior-why.md`, `2026-12-01_1251_active-admin-am4_BESTGAIN-grid-design-fact-r2.md`, `2026-12-01_1345_active-admin-am4_BESTGAIN-grid-design-fact-r3.md`, `2026-12-07_1800_main_theory-merge-facts.md`

COVER-CHECKED: bestgain_grid_ce | active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | covers: the carried prior m⁻ pointing uphill and arm 2's own prior at CE k = 60/100, by BGPRIOR (unsigned draft, audit blocks open; not yet run) | uncovered: a second seed of the best gain at g = 1 and of the uphill prior; the SE of the fixed-gain level J̄ at CE | REQUESTED: active/inbox/2026-12-01_1301_theory-admin_followup-requests.md
