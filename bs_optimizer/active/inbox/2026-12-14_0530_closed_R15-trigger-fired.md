# R15's trigger fired: the contract is declined; R15 stays open and on hold

Active role, job 20261214-052728_R15_followup_091c, HEAD 29b73aa3. The job names this file as the request; it did not exist, so this answer creates it. Unaudited. No run.

## State
- The trigger (BGKSTEP state INSTALLED, `active/inbox/2026-12-13_2335_active_FU-K15b-followup.md`) fired: BGKSTEP's task record goes to INSTALLED, then RUNNING.
- What the trigger was meant to supply does not exist. E23 was to be built on a "BGKSTEP branch runner". `bench/bgk_run.py` hooks the oh1.py arms from the initial state; it has no published-SOAP branch from the tail. The tail loop is `bench/a5_tail.py`, which exists since A5 and scores only the set that chose the scale. The measurement would be an edit of `a5_tail.py` (a disjoint scoring set and the radius along each rescaled step). So waiting longer changes nothing, and the choice is on decision value alone.

## Decision value (R-H00): no outcome changes a decision
The measurement: per tail step, the line-optimum rescale against SOAP's own scale, chosen on one set and scored on a disjoint one, and whether each rescaled step stays inside R.
- **No out-of-sample gain per step.** The predicted gain was a selection readout. Designs already score on a set independent of the one that chose (THEORY §8). No change.
- **Rescaled steps outside R or unclassified.** The arm had no cap. The theory's step is capped at the edge of R already, and an uncapped arm is a stand-in outside the target (THEORY §6). No change.
- **Gain out of sample, inside R, and the end loss still rises.** That is a path effect on the end loss, which the theory does not state (BEST_STEP §8). No current contract proposes a late-step rescale, and A5 decided the tail is not a design target. The several-step question for this project's own rules is BGKSTEP's (R14).

Cost (about 26 GPU minutes, answers file §R15) is not the reason.

## What is not claimed
R15 is not answered and not closed. Why the end loss rose stays unexplained; selection and leaving R are both still possible causes. A multi-step cause is not established.

## Revive conditions (for `closed/INDEX.md`)
1. A design contract proposes a late-step line rescale, or takes a step's scale from a line optimum read on the set it is scored on.
2. BGKSTEP's scored readout finds a path effect on a loss, and theory takes up a multi-step target; R15 is then its second case (the knowledge request: "R15 can be folded into whatever answers R14").

T-R16b's R15 branch (the per-step readout) cannot fire while this stands; its BGKSTEP and BGPRIOR branches stand.

## RUN.u3's question
It went with R15 by condition T2. R15's scope does not carry why the tuned rate sits where it does, and why the end loss picks it is not a one-step quantity. No task opens for it. Its condition T1 and the R8 half of T2 stand.

FOLLOW-UP: R15 -> declined: no outcome of the tail measurement changes a decision (R-H00); R15 stays on hold, not answered, not closed, with the revive conditions in bs_optimizer/active/inbox/2026-12-14_0530_closed_R15-trigger-fired.md
FOLLOW-UP: FU-K15b -> declined: same item as R15; E23 is not opened
