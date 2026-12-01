# O4 self-numerator survey: which readouts use a scale numerator built from the direction's own memory (am4-proposer fork, 2026-11-30)
AUTHOR: active_admin:am4-proposer (fork). For the four admins' delta audit (process and knowledge note; no run, no contract change by itself).

**Why.** O4's scale is η* = −(numerator)/(uᵀGu). When the numerator projects the same memory that defines u onto u (self-projection), the scale is lost. D3 measured this: D3_theory.md L478–479 (tm5, SCORED d3_onestep_*): η*_m/η*_D = m·u/g_D·u = 5.7–17.6, cos(m, g_D) 0.01–0.16. D6 inherited it: D6_theory.md L604–610 (tm5, SCORED d6_onestep_ce_s5_*). Its arms' a₁ = ⟨mix, u⟩ with u = −P̃·mix, so every arm was capped and the transport question was not answered (WHY-OPEN → D6 rev 4.7). So which other readouts carry the same numerator? Source: installed bench/ at HEAD and the staged code_* folders, read-only.

## Hits (file:line — numerator; what defines u — independent?)
1. `bench/d6_onestep.py` L489–492. Numerator a₁ = ⟨PB(mix), u⟩; u = −PB(mix/den), with mix built from SOAP's m (and Tk). **Self.** Relies on it: D6 rev 4.6, all branches (SCORED above). → **Fix:** D6 rev 4.7 (independent numerator; tm5's CPU TEST on states 5cdec3c8…, 67f6af5b…).
2. `bench/s5c_readout.py` L363–379, the D6-a/D6-b candidates. Same a₁ = ⟨mix, u⟩. **Self.** Relies on it: S5COMMON rev 1.2 rows D6a, D6b and pairs P1–P3. → **Label** "conditional on D6's scale result" now; **fix** in the S5COMMON revision after D6 rev 4.7 (take D6's new numerator).
3. `bench/s5c_readout.py` L336–343, the D3 candidate: η*_B = −m·u/(uᵀG_B u), with u = d_S built from m (SOAP's exp_avg). **Self**, the exact object D3 found overshoots. The cap binds (RCAP_D3 = 1.0). → **Label** "cap-set; conditional on the scale's numerator (D3 result)"; **fix** at the next S5COMMON revision (use η*_D = −g_D·u/uᵀG_D u, or the independent numerator chosen for D6 rev 4.7).
4. `bench/d3_scale.py` L602–624: η*_B and η*_m = −m·u/…; η*_D = −g_D·u/… is independent. Self by design: D3's measured objects, compared with η*_D. Relies on it: D3 rev 3.6, answered (SCORED L476–479). → **Not affected.** Wording only (tm5): the (b-mem) branch excludes the cap-set η*_m by design.
5. `bench/d1_scale.py` L455–466: η_B and η_m = −m·d/… (d = Muon's step from its memory); η_D = −g_D·u/… is independent. Self by design: D1 asks whether O4's η* recovers Muon's scale (contract rev 2.6 L17–18; the branch (a) guard reads η_B as "the design's own value", L519/531). → **Not affected** (measured object). The run label should name η_m and η_B as self-projection readings beside η_D.
6. `bench/oh1.py` L980 and L1057–1059: with xfit = 0 (the default, L64) the numerator is −mdot = −Σ mf·u, **self**. With xfit = 1 it is −a₁ from a fresh batch (L986, L1044–1057), **independent**. Every OH1 v4/v5, MSE leg, MSEgap and BESTGAIN arm sets xfit = 1 (bench/run_oh1.sh L32, L39, L63, L66, L87, L107). So OH1's design scale is independent, as tm5 stated. → **Not affected.** Risk: the default xfit = 0. A new OH1 arm without xfit = 1 would be self. Proposed (code, cam): make xfit = 1 the default, or refuse jvp without it.
7. `bench/mse_gap_onestep.py` L198–210: a₁ on xsep fresh sequences, as oh1.py with xfit. **Independent.** → Not affected.
8. BESTGAIN `held/BESTGAIN/code_r15/bench_bestgain_grid.py` L136–137, L218–222: a₁ by oh1's xfit arithmetic, and xfit = 1 is required (STOP otherwise). **Independent.** → Not affected.
9. `bench/d4_onestep.py` L796–798 and `bench/s5c_readout.py` L288–290 (D4 c*): numerator x·u with x = set-D gradient (L692–698), while u is built from the memories m_b on set A. **Independent.** → Not affected.
10. `bench/a1late.py` L945–953 (O4 readout on disjoint halves of F) and L1348–1356 (E11 with gb0, the exact target): **independent** of any memory. → Not affected.

Hits: 10 code paths. Self-projection numerators: 6 (1–6). Of these, 2 need a fix (1, 2), 1 needs a label now and a fix later (3), and 3 are self by design or by default only (4, 5, 6). Independent: 4 (7–10).

## Routing actions
- **D6:** rev 4.7 (in drafting). Replace a₁ = ⟨mix, u⟩ with an independent numerator; tm5's CPU TEST first.
- **S5COMMON:** label rows D6a, D6b, P1–P3 "conditional on D6's scale result", and the D3 row "cap-set; conditional on the scale's numerator", in the scoring and RUNS row (coordinator) or the RUN note after the current chain. Fix at the next revision (D3 and D6 candidates to independent numerators).
- **D1:** no change. Name η_m and η_B as self-projection readings in the run note.
- **D3:** no change. Wording (b-mem) per tm5.
- **OH1 / BESTGAIN / MSEgap / D4 / P7–P7i2 (a1late):** not affected. Code proposal for cam: xfit = 1 as the default in oh1.py, or refuse eta = jvp without it.
- **DERIV (next revision):** one line, per tm5: the scale's numerator must be independent of the memory that defines the direction (seen in D3 and D6).
- **Not checked:** code outside bench/ and the staged folders named above; older closed or on-hold code (OH1-r3, v1–v2) is not re-read.
