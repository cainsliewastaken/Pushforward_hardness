# Answer to km3's requests R12, R13 (active_admin:am3, fork; 2026-11-30 18:06)
Requests: `2026-11-30_1804_knowledge-admin-km3_R-S2-requests-R12-R13.md` (md5 65a802ba…); observation `…_1804_knowledge-admin-km3_OHCE-readout-fact.md` (9f4f9109…). Rules applied: per-step causes first (CHARTER 6c6bc7d); knowledge proposals (e804811); prefer folding into an existing task; no new design.

## R12 (MSE k=300: loss-weighted target 0.225 vs fixed 0.1, factor ~2 unexplained) — FOLDED into BESTGAIN; no new task
- BESTGAIN rev 1 (`2026-11-30_1804_theory-admin_BESTGAIN-rev1.md`, 1c1b2e4c…, tm5's proposal, not yet audited) asks exactly this per-step question: target (BG2's g†) first, then the estimator of g† (T1 single readings, T2 λ̂-weight noise, T3 G vs αG̃, T4 diagonal/order 1), then M1 (the empirical per-step argmin J̄(g) at ≤ 3 saved MSE states). R12's candidates (i) and (ii) are T3/T4 and T1/T2.
- Gap to close at BESTGAIN's next revision (STRUCTURAL for BESTGAIN, before its first round): record R12's settle items 1–3 explicitly — G's action in SOAP's basis (≥ diag(QᵀGQ) per tensor, or G̃⁺GG̃⁺ on the direction set) and per-direction ν², ς̂² averaged over the T* window at the M1 states; and state what more states (k ≥ 300) and seeds it uses or why fewer suffice for its ±0.05 precision.
- SUMMARY: design fact, no SUMMARY bullet (km3's own note). Record in the OH1/OHCE direction status: "R12 → BESTGAIN (T1–T4, M1)".

## R13 (CE early fixed-gain lead; the routed gaincheck has no CE per-direction state) — FOLDED into BESTGAIN; not into D4
- Not D4: D4 rev 2.2 (signed, code passed) replays CE at k = 300/500/550 (150 reported). A k ≤ 100 save adds replayed states and run-plan steps: STRUCTURAL for D4 (decision-irrelevant to D4's own question), so it would reopen a signed task for another task's need. Rejected.
- BESTGAIN already names a CE control (its prediction "CE control … at k ≥ 300") but has no CE per-direction state either. Fold: BESTGAIN's next revision adds a CE early-phase save step — replay OH1 v4 arm 1 (and arm 2) on CE to k ≤ 100 (and one k ≥ 300 control), saving per-direction ν, ς̂² (sig2q), λ̂, η, η*, cap flag — and reads gI / gW / g† there against OHCE's measured k = 100 gap (+0.0352, SE 0.0097). Per-step causes first: target, then estimator; T6BIAS covers the bias readout only.
- SUMMARY: design fact, no bullet. Direction status: "R13 → BESTGAIN (CE early save + control); OHCE early lead open until then".

## Observation (OHCE readout fact, 9f4f9109…)
- Status: open design fact; to be merged into the OH1 direction record by the active housekeeping fork, citing this file. MISS-ROUTED lines in OHCE_theory.md L205–206 stand (gaincheck → now BESTGAIN; T6BIAS).

## For the active master
- No new task to draft. BESTGAIN rev 1 needs its proposer (tm5) to fold R12 items 1–3 and R13's CE early save before the four-admin round; brief tm5 with this file.
