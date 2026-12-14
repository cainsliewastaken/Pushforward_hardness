# Tb.u5: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-033641_Tb.u5_audit_8c98)
CONTRACT: bs_optimizer/theory/inbox/Tb.u5.md, contract_md5 3351ba2ca8e104c58712f6e5b2da5812 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: every number read is a one-step line optimum along an optimizer's own step; the tuned rate's end-loss origin is stated as not reached.

## First item, R-H0b: the answer is not on record as written; no run or product is asked for (PASS with W1, W2)
INDEX.md and ASSETS.md read whole by the expert this fork holds; new lines DF65-DF70 read at HEAD. Opened: F3, F16, F20, F1c, MF3, DF70, DF28, DF12, records/facts/tb_ce.json, SUMMARY L101-L103, the A5 json files.
- No fact writes s_line as a line-optimal rate against the schedule. The reading is new and reuses the A5 rows (ASSETS row bso_A5_line_r2); nothing is re-made.
- Not cited: F20 holds SOAP's s_A at the very two states DF70 uses (CE theta_150 0.527, theta_500 1.894; A 1024, seed 31021; inside the root-test estimate). DF70 does set the two optimizers side by side and says no fact explains it, so "none compares" is loose.

## Numbers checked
- Item 2: all 15 medians and 15 short counts recomputed from bso_A5_line_r2/ce_s{5,6,7}.json (md5 85436eb1, 0ab8f6ba, 32c2adc6 match); late eta+ spread 1.81 / 2.73 / 2.27 per seed (< 3).
- Item 3: 0.3522 x 0.75 = 0.264; 0.5287 / 6 = 0.088 (tb_ce.log calls 151, 501: lr_M 0.03, 0.00666667). Item 4: 0.261 / 0.306 / 0.223 at step 495.
- F20 gives eta+/eta0 0.395 at theta_150 and 0.316 at theta_500 for SOAP. At theta_500 it is above phi = 1/6 (short) and 3.6 times Muon's 0.088: item 4's sign and level hold at the matched state. At theta_150 it is 1.5 times Muon's and 1.5 times below item 2's band median (0.59), at the stated level precision.

## Row
- R-H0p PASS: line optima are stand-ins read one step at a time; SOAP and Muon are reference points, no ranking; nothing about the best step or R.
- R-H0b+ N/A: no estimator in a design.
- R-H2 PASS: ratios of line optima; the rho-hat limit of Muon's reading and SOAP's unchecked membership are stated.
- R-H11 PASS: SOAP 3 seeds "preliminary as F16", Muon 1 seed two states "preliminary", CE only.
- R-H12 PASS with W3: run folder, field and md5s named; the commit (ac220ff, in F16) is not.
- R-H14 PASS: first contract for this difference; closes from saved output with revive triggers T1, T2.
- R-H15 PASS with W4: the difference gets an account in the facts' quantities (schedule against eta+/eta0). The remainder (why eta0 sits where it does relative to eta+) is carried elsewhere for Muon's aux part (theory/inbox/Tb.u6.md) and for SOAP's tail (SUMMARY R15), and the note names neither.
- R-S1 PASS. R-S2 PASS with W2.

## Findings (all wording or record detail; none changes the reading "none")
- W1 (item 2 or Lookups): cite F20's s_A at theta_150 and theta_500; it is a matched-state reading of item 4.
- W2 (Needed?): "none compares the two optimizers" -> DF70 places them side by side ("No fact explains this and no task compares them").
- W3 (item 2): add commit ac220ff.
- W4 (What this does not explain): name the carriers of the remainder, Tb.u6 (and R8's end-loss part) and R15. Knowledge record: the SUMMARY bullet (L102) closes as COVERED: Tb.u5 for the schedule account, with the level difference stated as open and pointed to those carriers; the per-band eta+/eta0 table is a derived reading of A5's rows and enters as a fact or an addition to F16.

QUOTE: bs_optimizer/theory/inbox/Tb.u5.md | F3 (`knowledge/facts/F3.md`), F16 (`knowledge/facts/F16.md`) and DF70 (`knowledge/facts/DF70.md`) measure s_line. None writes it as a line-optimal rate against the schedule, and none compares the two optimizers.
QUOTE: bs_optimizer/knowledge/facts/DF70.md | No fact explains this and no task compares them.
QUOTE: bs_optimizer/knowledge/facts/F20.md | | θ_500 | 0.000984 ($s_A$ 1.894)
