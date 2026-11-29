# Closed admin: final note on OH1-r3 (CONTRACT rev 6/6.1, md5 135e73b2cca29a8f657ee5e2f3f23b9a)
Auditor: closed admin, calibrated this session (`$SCRATCH/hn_logs/held/closed_admin/calibration.md`, 7/7 closed cases). Not the author. Earlier rounds are in `$SCRATCH/hn_logs/held/closed_admin/gate_oh1_v3.md` (rev 1 FAIL, rev 3 FAIL then PASS, rev 4 PASS).

Rev 6 delta (CHANGES 27–36): arms 7 and 8 are lean=0 twins of arms 1 and 2, used for the noise step. They touch no closed or on-hold entry (no cap, no R estimate, no root test as edge, no fixed β₁ beyond control arm 3). The other changes (pins, provenance, orders as parameters, disclosed SOAP constants under 18ab70d, labels) are inside my row and do not alter it.

Items:
- R-H0c: NOT_DONE_BEFORE. The cut-cost OH1-r3 arms were never run. "This task does not settle OH1", and the contract lists what would (MSE, components singly, ON_HOLD note 4). OH2, OH3 and OH5 are cited, each with why it is not settled.
- R-H9: PASS. No closure of OH1 or of cost cutting; results are labelled conditional on SOAP's constants.
- R-H14: PASS. No move is proposed; every revision brings new content.
- R-H5: **FAIL (stale quote, one-line fix).** Line 112 quotes closed/SUMMARY as "No underived constant paired with a derived quantity outside a stated control arm. …". That line was reworded after the owner's rule change (833f6be/18ab70d). closed/SUMMARY now reads "No arbitrary constant where the theory or a measured fact gives the value. …", and the old text is no longer in closed/. Line 47 ("the pairing [OH2] forbids outside a control arm") is stale for the same reason. The design does not need to change: keeping β₁ only in control arm 3 remains correct, because the OH2 lesson is that the value was predictable from measured ηpλ [F9].
- R-H1: PASS. Named "OH1-r3, a reduced OH1"; stand-ins labelled.
- R-H3: PASS. ktr, gdeg and kedge are parameters, fixed at 1, recorded, and raise otherwise. Order 1 is stated as a truncation, and settling OH1 still needs k > 1, as the contract says.
- R-H4: PASS. Published SOAP at tuned CE 0.025, the same seeds, one flop count; data per step stated (×SOAP column).
- R-H11: PASS. 3 seeds (with the noise-step rule for more), CE only, labelled preliminary and conditional.

QUOTE FILE: bs_optimizer/closed/SUMMARY.md
QUOTE: No arbitrary constant where the theory or a measured fact gives the value.
QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: ## OH3. Transport + measured gain

Fix (minimal): replace the quote at line 112 with the current closed/SUMMARY line ("No arbitrary constant where the theory or a measured fact gives the value. … [OH2, F9]") and reword line 47 to "the [OH2] pairing (fixed β₁, whose value measured ηpλ could have set)". With that, my row passes; I only check that the two lines changed.

R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Delta: rev 6.2 (md5 18ae31699dbc43e967e49609a2081e87), CHANGES 38–40
- Line 112 now quotes the current closed/SUMMARY line; checked verbatim against closed/SUMMARY.md. R-H5: PASS.
- Line 47 is reworded to "(the [OH2] pairing) … used only as a control, and no decision rests on it", which agrees with 18ab70d and the OH2 lesson. PASS.
- All other items are unchanged from the rev 6 note above and PASS (R-H9, R-H14, R-H1, R-H3, R-H4, R-H11).
QUOTE FILE: bs_optimizer/closed/SUMMARY.md
QUOTE: No arbitrary constant where the theory or a measured fact gives the value.

R-H0c: NOT_DONE_BEFORE
ROW: PASS

---
Delta rev 6.3.1 (md5 4de83f9c62304830a4e2fa91e042bb4e), CHANGES 41–48: the (b2) ruling, constants wording, line counts, check scripts and the σ_r definition do not change my row. Re-checked against this md5: "does not settle OH1" is still there, OH2/OH3/OH5 are still cited, and the line-112 quote is still verbatim in closed/SUMMARY.md. (b2) now only opens the GG-averaging derivation task, which touches no closed or on-hold entry.

R-H0c: NOT_DONE_BEFORE
ROW: PASS
