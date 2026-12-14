## Audit of theory/inbox/RUN.u3.md (md5 31239552d3ff236d204cf2edf83c2e7c), closed, 2026-12-14, HEAD 763ab69, job 20261214-050144_RUN.u3_audit_1e3d

VERDICT: PASS.

RULINGS:
- BEST_STEP §8 non-result: "Anything about more than one step or about the final loss." Obeyed: line 20 states that η†_k and the end-loss-chosen η0 are two objects with no theory relation; line 28 answers nothing about the end loss and proposes no test of it; F17 is kept as consistency only.

R-H0c PASS (first), with wording findings W1, W2. Tried: yes. The question of line 1 is item (2) of DF75, already written up by the signed closure theory/inbox/Tb.u5.md L41 ("Why the tuned η0 sits where it does": end-loss choice, F1c and MF3, BEST_STEP §8, no design reads η0, closed as decided). This contract reaches the same answer (no decision changes, no run) and adds: the statement that no single multiple of η0 is at the line optimum along SOAP's run (item 2, line 24), the carriers (line 28), and a wider trigger T1 (a rate chosen over a training run). Nothing is rerun. Not closed or held elsewhere: closed/INDEX.md has A2:q2 (L33, a different question: MSE non-monotonicity), A5:q1 (L34) and R15 (L35, per-tail-step readout, held), none of which settles the placement of η0.

R-H9 PASS: a task closed from saved output with the why left recorded and open (lines 28, 32, 34); no direction or avenue is closed; carriers and the §9 line are named; triggers T1, T2 given.
R-H14 PASS: opened from a fact's open item; no directory move. The cycle to guard against (closure with an open why, the knowledge record lists it again, a new task with no new fact) is closed off by W5.
R-H5 PASS: no run; the Needed? and Lookups sections are present; their omissions and one misstatement are W1-W3 (citations, no decision moves).
R-H1 PASS: s_line = (η†/η0)/φ matches theory/THEORY.md Proposition 5.12b (L671-L673). Recomputed from bso_A5_line_r2/ce_s{5,6,7}.json (md5 85436eb1, 0ab8f6ba, 32c2adc6): median s_A at steps 505-595 is 3.08 / 2.37 / 3.01, in bands 105-395 it is 0.67-0.79, as written.
R-H3 PASS: no truncation is used as a target.
R-H4 N/A: no baseline run or comparison for a decision.
R-H11 PASS: 3-seed CE and 1-seed Muon readings labelled preliminary (lines 24, 25).

Non-blocking (wording):
- W1 (line 37, line 17): name Tb.u5 itself as tried before (theory/inbox/Tb.u5.md L40-L46) and say what is new here (item 2's no-single-multiple statement, the carriers, the wider T1). Lookups names Tb.u3 and not Tb.u5.
- W2 (line 17): closed/SUMMARY.md:24 (A2:q2) is about why the MSE end loss is non-monotone in the rate, not why it depends on the rate.
- W3 (line 28): R11 is requested in active/inbox/2026-11-30_1609_knowledge-admin-km2_R-S2-requests-R10-R11.md, not in the 1303 file (which holds R8). R15's scope (closed/INDEX.md:35) is the tail steps' per-step readout and R membership; it does not carry why η0 sits where it does, and T2 should be read so.
- W4 (line 24): the saved files also hold steps 5-95 (median s_A 1.00 / 0.92 / 1.08, at the line optimum) and steps 405-495 are 0.92-1.09; "early and middle" means steps 105-395. The sign is still not one along the run. The factor between bands is 3 to 4.6, not 3 to 4. "[exact at the saved states]" holds for the identity; that s_line is not constant is a measured reading.
- W5 (line 34): Done means should have the knowledge SUMMARY bullet point to this closure with triggers T1, T2 (so item (2) is not opened again without a new fact), and the closed/INDEX.md line be added as "kept closed with revive conditions, not a research closure".

QUOTE: bs_optimizer/theory/inbox/Tb.u5.md | **Why the tuned η0 sits where it does**
