## Active audit of Tb.u5, md5 3351ba2ca8e104c58712f6e5b2da5812 (active fork, job 20261214-033641_Tb.u5_audit_fe4e, 2026-12-14), HEAD 161986a (job named 7e474bf)
CONTRACT: bs_optimizer/theory/inbox/Tb.u5.md
contract_md5 3351ba2ca8e104c58712f6e5b2da5812 (md5sum checked). Active row only, not the consolidated verdict. The other roles' Tb.u5 notes were not read.

RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether the SOAP/Muon sign difference calls for a measurement or a design change on a design's scale, or none
QUOTE: bs_optimizer/theory/inbox/Tb.u5.md | SOAP and Muon are reference points measured to understand a scale effect; no ranking.

Checked: md5 of the three A5 json (85436eb1, 0ab8f6ba, 32c2adc6, match). SOAP table recomputed from them: all 15 band medians, the short counts, phi ranges, s_line 1.73/2.37/2.02 at step 505 and 34-40 at 595, the range below a factor 3 over steps 505-595 (0.139-0.400), and step 495 (0.261, 0.306, 0.223 against phi 0.177) agree. DF70: 0.3522 x 0.75 = 0.264, 0.5287 / 6 = 0.088; factors 2.5-3.5 at step 500 agree. Item 1's linearity: bench/a5_line.py L104 and bench/bso.py L554-L555 (weight decay 0), muon_set_lr decays both groups. T1's decay=1 and eta='sched' exist (bso.py L22-L24, L436). Cites THEORY L157 and L848, closed/INDEX L24 hold. No GPU, no run.

R-H0p PASS: an identity plus saved readings; nothing on the final loss; no bar.
R-H00 PASS: a sign not accounted for by the schedule would have opened a task; effort seconds.
R-H0a-c PASS: present, answers accepted.
R-H5 PASS with findings 1 and 2: facts, A3 and A5 checked. The duplicate Tb.u3 is to be closed, not this unit (Tb.u3 audits, same record difference 2). At this draft's head (c543bcc) Tb.u3 was not yet committed.
R-H6 PASS. R-H8 N/A (saved values, no forecast). R-H10, R-H13 N/A (no run). R-H14 PASS (no move of an existing item). R-S3 PASS once Tb.u3 closes.

Findings (none must).
1. L55 "Movement: first contract for this difference" and Lookups: theory/inbox/Tb.u3.md (committed 8a08834, while this was being drafted) asks the same question and is the one to close as a duplicate. Name it.
2. L38 "Muon's line optimum is 2.5 to 3.5 times lower than SOAP's" holds at the late state (step about 500) only; near step 150 the factor is about 2. Say which state, so item 4's "level" is not read as constant. Tb.u3 also holds the matched-step ratios (1.9-2.2 near 150, 2.4-4.5 near 500) and median s_A by window.
3. L41 cites F17 without its label: 2 admissible seeds (5, 7), rate 0.025, preliminary, interpretation open. No decision rests on it.
4. L40-L42: the identity places the sign in the level eta-dagger/eta0, which stays unexplained; T1 and T2 do not revive that gap. L41 gives the reason no task follows (end-loss chosen eta0, section 8, no design reads it). The SUMMARY bullet (L102, now REQUESTED on R16) should, on becoming COVERED, keep that part named as open (knowledge's page).

ROW: PASS
