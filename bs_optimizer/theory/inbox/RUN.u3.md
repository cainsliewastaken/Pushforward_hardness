# RUN.u3: why each tuned rate η0 sits where it does against the line-optimal rate

Drafted by the theory expert's dispatcher fork (job 20261214-045719_RUN.u3_draft_826b). Opened by difference 2 of `bs_optimizer/records/facts/bs_optimizer/knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md.json` (fact DF75). Decided from saved output: no run, no code. Unaudited. SOAP and Muon are reference points; no ranking.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

## Decision (R-H00)
Next decision: whether any design or run must take account of where a reference optimizer's tuned η0 sits against its one-step line optimum, or none.
Precision: whether (rate used − line-optimal rate) has one sign along a tuned run; levels to a factor 1.5.
Effort: small (arithmetic already recorded with DF75 and MF3; no run).
Result: **none.** A design reads its scale at each state from the line optimum (Theorem 2.4; the cap at the edge of R) and takes no η0 and no schedule factor from a reference.

## Needed? (R-H0a–c)
R-H0a theory: partly. The split of s_line into line-optimal rate and schedule is an identity (bs_optimizer/theory/THEORY.md:671). Why the tuned η0 sits where it does is stated not derived, an end-loss choice (bs_optimizer/theory/THEORY.md:677, bs_optimizer/theory/THEORY.md:887).
R-H0b knowledge: partly. The levels are recorded and the "why" is recorded open (bs_optimizer/knowledge/facts/DF75.md:24). How each η0 was chosen is recorded: the rate with the lowest 600-step end loss of a sweep (bs_optimizer/knowledge/facts/F1c.md:1, bs_optimizer/knowledge/facts/MF3.md:1).
R-H0c closed: tried. Why the MSE end loss depends on the rate is kept closed because no design chooses a rate (bs_optimizer/closed/SUMMARY.md:24). Why SOAP's tail steps at their line optimum raised the end loss is on hold (bs_optimizer/closed/INDEX.md:35).

## The premise (R-H0p)
The question sets two objects side by side. η†_k is a one-step quantity of one state and direction. η0 is the minimiser over a rate grid of the loss after 600 steps, and each rate gives its own states from step 1 on. The theory states no relation between them, so η0 differing from η†_k contradicts no statement.

## What the saved output settles
1. **How η0 got where it is [fact].** It was selected by end loss (F1c for SOAP; MF3 for Muon's two rates). No one-step quantity entered the selection.
2. **No single η0 is at the line optimum along SOAP's run [exact at the saved states].** With the linear decay, a multiple c of η0 is at the line optimum at step k iff c = s_line(k) (Proposition 5.12b), so one c serves all steps only if s_line is constant. CE, SOAP, medians of 10 checkpoints per band (`knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md`, L16–L20; 3 seeds, preliminary): from 0.67–0.79 in the early and middle bands to 2.37–3.08 at steps 505–595, a factor 3 to 4. Below 1 early (the tuned rate is past the line optimum), above 1 late (short). The statement is about these states; another η0 has other states.
3. **Muon [fact, 1 seed, preliminary].** s_line 0.3522 and 0.5287 at states 150 and 500 (DF70): long at both, and the two differ by 1.5, the precision asked, so no statement about constancy. Its lr_M is also loosely located by end loss: 0.02 is 0.0029 (SE 0.0024) above 0.04 on CE (`knowledge/facts/MF3.md`, table B; 3 seeds).

## What stays open, and where it is carried
The level of η†/η0, its fall over the run and why end loss picks η0 are **not answered** here (THEORY §9). No one-step statement reaches the end loss (`../best_step/BEST_STEP.md` L191), and no test is proposed: a run that varies η0 would measure an end loss that no decision reads. Carriers, unchanged: R15 (on hold; SOAP's tail); R8's end-loss part and R11's rest (requested, `active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md`, revive triggers T1–T3 under Proposition 5.12c). The level of SOAP's rate over the early and middle steps has no carrier of its own; it stays on the §9 line.

## Reading rule and revive triggers
Closed as decided, without an explanation. It opens again if (T1) a design contract takes a rate or a schedule from a reference's tuned η0, or chooses one of its own over a training run; or (T2) R15 or R8 revives, and then this question goes with that task.

## Done means
This note is signed; RUN.u3 closes from the saved output. No new theory statement: THEORY.md L677 already says what is open. The knowledge record keeps DF75's open item (2), pointing to the carriers above.

## Lookups
Theory relied on: Theorem 2.4; Propositions 5.12b, 5.12c. Facts: DF75, DF70, F1c, MF3, F16, F17 (preliminary as labelled there). Saved output: `$SCRATCH/hn_logs/bso_A5_line_r2/ce_s{5,6,7}.json` (md5 85436eb1, 0ab8f6ba, 32c2adc6); `eta_line`/η_k equals `s_A` there. Tried before: A2:q2 (kept closed), R15 (on hold), Tb.u3 (duplicate of Tb.u5). Movement history: new task from a fact difference; no stuck loop.
