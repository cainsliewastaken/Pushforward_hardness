# R16 / A3: which revive triggers are of record (knowledge request, answered by the active role)

Job 20261213-234203_NONE_followup_3c9a. HEAD at dispatch 5694634. The request came from the outbound list of knowledge job 20261213-234005_NONE_followup_7246; no request file had been written, so the question and the answer are both here.

## Request (quoted from the job)
"Which revive triggers hold for A3 / R16: T-R16a and T-R16b (active/inbox/2026-12-01_1340_active-admin-am4_followup-answers.md, section R16) or (a)-(c) of closed/TRIGGERS_2026-12-01.md section 4 (also the ones closed/INDEX.md row A3 points to)? BGKSTEP rev 2 and BGPRIOR rev 5 cite the closed set; no record read says one replaces the other. State the set of record."

## Answer
**The set of record is (a)-(c) of `closed/TRIGGERS_2026-12-01.md` §4. It replaces T-R16a and T-R16b.** A3 stage 2a stays on hold.

- The closed note offered (a)-(c) to replace the plan's two triggers "if adopted" (L137, L145). This file records the adoption. T-R16a and T-R16b are those two plan triggers.
- T-R16a ("a diagonal, Adam-type direction with an O4/O5 scale") can be read as already fired by SOAP, which is diagonal in its eigenbasis. (a) excludes SOAP's eigenbasis.
- T-R16b ("a CE/MSE asymmetry in the one-step target itself") does not say which quantity is the target. (b) names it: O4's scale against the real-loss line optimum along one direction, same scale rule on both losses, resolved on opposite sides at 2 or more states of each loss. (c) covers a scored miss or WHY-OPEN label of R15's readout (assigned as E23) or of BGKSTEP with the cause "the one-step scale target differs by loss".
- One narrowing: under T-R16b any CE/MSE asymmetry in a BGPRIOR readout could revive R16. Under (a)-(c), BGPRIOR does so through (b), by its line-optimum readout (rev 5), which was added for that trigger.
- BGKSTEP rev 2 and BGPRIOR rev 5 already cite this set, so neither contract changes.
- The test if revived, and its cost (about 15 min GPU), stay as in the answers file, section R16. The R14_R16_PLAN under `$SCRATCH/hn_logs/held/` is not of record.

## Fired today? No
- (a): a grep of the December files in `active/inbox/` found no design that takes Adam's direction. The tuned-Adam mentions in the BENCH2 proposals are reference baselines.
- (b): BGPRIOR has not run (no `bso_BGPRIOR*` folder, no label in `node/done.txt`), so its readout does not exist.
- (c): R15 (E23) and BGKSTEP have not run (no run folders), so neither has a scored label.

## Who checks
As in the closed note: (a) closed's R-H0c fork on each new contract and the proposer's Needed? block; (b) the knowledge administrator when it writes a run's RUNS row and outcome fact; (c) the theory administrator in its scoring fork.

## Records not updated here (outside this job's write set)
- The answers file, section R16, still lists T-R16a and T-R16b; read it with this note.
- `active/inbox/INDEX.md` needs a row for this file.

FOLLOW-UP: R16-triggers -> answered: bs_optimizer/active/inbox/2026-12-13_2345_knowledge_R16-trigger-request.md
