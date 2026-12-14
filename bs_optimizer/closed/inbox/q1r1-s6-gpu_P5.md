# Closed review of q1r1_s6_gpu:P5 (job 20261214-030445_NONE_closed_review_ac06, closed role)

**Decision: keep_closed** (no new task). P5 is an owner hold, not a research closure; this decision only says that no second task is opened for it.

## What P5 holds
- P2's information/operator split of SOAP's one-step decrease, re-measured on MSE. Nothing ran. Owner hold 2026-11-30: it measured without asking why. SRC: closed/INDEX.md:26
- Revive condition: a why question that the MSE split answers, tied to a named design decision. SRC: active/ON_HOLD_2026-11-28.md:272

## What the result changes
- The revive condition was already met before this run. Contract q1.r1 v2 names itself as the revival of P5, with the why question (why the failing SOAP MSE run gains less per step, and why that depends on the seed) and the decision (which part of SOAP's step a design of ours replaces first on squared error). SRC: active/inbox/2026-12-13_q1.r1.md:17, :59
- Run q1r1_s6_gpu is that task's first GPU run: the split on MSE at the F14 pair states, seed 6. SRC: knowledge/facts/DF68.md

## The split is still not established, and that is carried
- Corner c (-G_D^+ on SOAP's m) is not a G+ solve at 7 of 7 states (true residual 0.867 to 50.1 against the 0.2 acceptance setting), so I, O, i and o are not established at any state. The printed values are not to be cited. SRC: knowledge/facts/DF68.md
- Seeds 7 and 5 are not run; rate 0.03 calls 37 and 77 and the pair bootstrap are missing (exit=124, launcher timeout).
- Follow-ups opened by the knowledge record: q1.r1.u1 (the difference and its seed dependence), q1.r1.u2 (why the corner solve fails on MSE), q1.r1.u3 (m's share outside range(G_D)). SRC: records/facts/q1r1_s6_gpu.json
- q1.r1's seed 7 and seed 5 runs use the same 250-iteration CG, so they may leave c unsolved as on seed 6. That is q1.r1.u2's question. It does not call for a second copy of the split under P5.

## Why not reopen
- A task reopened from P5 would ask what q1.r1 asks, on the same states and with the same split: a duplicate (R-H5).
- Without q1.r1's why question, the bare split is what the owner put on hold.

## For the closed merge job (closed/INDEX.md, line P5)
- The entry's state is out of date. Proposed line: state "revived as q1.r1 (2026-12-13)"; how it ended: "Nothing ran under P5; the MSE split is taken up by q1.r1, whose seed 6 run did not establish information against operator (corner c unsolved, DF68)"; revive: "Only through q1.r1 and its follow-ups; no separate P5 task while they are open"; record: `active/inbox/2026-12-13_q1.r1.md`.
- q1.r1's contract says the closed role records this change (line 59).
