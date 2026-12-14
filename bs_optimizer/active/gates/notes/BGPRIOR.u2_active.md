# BGPRIOR.u2 — active note (audit job 20261214-111112_BGPRIOR.u2_audit_d7e5, HEAD 8422e1ed)

CONTRACT: bs_optimizer/theory/inbox/BGPRIOR.u2.md md5 cdbc12613fcd44261888fa627ec9aae6
DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error, and whether it is the part BGPRIOR.u1 names on cross-entropy
QUOTE: bs_optimizer/CHARTER.md | Per-step causes first; path effects last

VERDICT: PASS (no musts, 5 shoulds).

## Items
- R-H00 PASS: decision, precision, effort and stop condition at L11-L15; N, C, R and K change different things. One replay and one read on the login GPU is in proportion. See S1.
- R-H0a PASS: THEORY §2.1 and Proposition 5.12a item 1 give no size of N, C or R at a state. R-H0b PASS: DF97 has α and SE only; the steps_log of mse_s5_a1.json holds no H0x, Q or Qx; the BESTGAIN MSE states hold step k only (ASSETS rows state_k100, state_k300). R-H0c PASS: CR56 never ran; CR56.r1 and BGPRIOR.u1 are CE.
- R-H5 PASS (Lookups has facts, assets with paths, produced assets, tried-before, movement history). See S3.
- R-H6 PASS: identity re-derived (m- = (1 - eta Pi) m_{k-1}, a = (1 - eta) u_{k-1}, alpha = -(1 - eta) S / eta). Arm: gne 2, trans gnd, decay 0 by default, so even steps do not read lambda^. S = N + C + R + K and K = (1 - eta/eta*) H0x hold.
- R-H8 PASS: four scored predictions, labelled judgement. See S4. R-H10 PASS (no allocation, smoke and check_repro first, GATE refusal). R-H13 PASS. R-H14 PASS (new item).
- R-S3 PASS.

## Checked
- Table at L24-L30 against the logged records: eta, capped, eta/eta*, eta/rho32 and the implied S agree. Steps 50-99 capped 0.88.
- md5s: mse_s5_a1.json a0bf2041, align_mse/summary.json a0e3ca3d, BESTGAIN state_k100 95b5fd92, state_k300 95fad7bd. All agree; states_mse has no arm folder.
- bench/bgpu1_read.py: per_seq is softmax-specific and read_state joins bgdir with the arm, so the new driver must supply the squared-error per_seq (contract L51 says so) and do the state and alpha checks for the arm-less BESTGAIN folder. For the code audit.

## Shoulds
- S1 (L13): the decision has no rule for two squared-error states that name different terms, or for "several". K can occur only at k = 100 (K = 0 at k = 300), so a split is likely. State it: e.g. an item is chosen only if both states name the same of N, C, R; K at k = 100 sends rho^ to be checked and leaves k = 300 to stand alone; otherwise no item.
- S2 (L44): X/S > 1/2 is read from point values. read_state already returns H0_se and Q_se; print them with a paired SE for R, and read "several" where X/S - 1/2 is within 2 SE. Each state is one draw of 32 sequences: the fact says N and C are that draw's, not a mean over batches.
- S3 (L93): "no scale-short-or-past trigger is read here" has the wrong reason. At an uncapped step the sign of S is O4's scale short of or past F's line minimum along the step. Saved output gives MSE short at 1 uncapped state (k = 300) and CE past at 3 (k = 60, 100, 300), so closed/TRIGGERS_2026-12-01.md §4(b) (>= 2 states each) is not met; k = 100 is capped and eta_F there is order 1, not a real-loss line optimum. The fact should record this count.
- S4 (L75-L83): wall minutes are given, flops are not (R-H8).
- S5 (L53): if BGPRIOR.u1's summary is absent, BGPRIOR.u1's signed contract does not carry the comparison. The fact writes it as an OWED line.
