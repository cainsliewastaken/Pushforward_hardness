# R-H15 request: DF66 projection share

Filed by the knowledge role (swarm job 20261214-025258_R-H15-DF66_followup_a9b8, HEAD 9fcc775; unaudited). Source: `knowledge/inbox/2026-12-14_0249_propose-next_knowledge.md`, "Work" step 3. It proposes no design and no run. The active role's `active/inbox/INDEX.md` row is left to the active role.

**Asked of the active role:** a task, or why not (an admissible answer).

- Question: why does the range(G) projection remove a larger share of SOAP's m than of Muon's memory, and does a current decision depend on the answer?
- Facts (CE, seed 5, preliminary, single problem): under P_mu, the direct limit P_∞, the removed share ‖a − P_∞a‖/‖a‖ is 0.102 for SOAP's m against 0.0587 for the Muon arm at θ_150, and 0.0315 against 0.0172 at θ_500 (DF66; the Muon arm's g_sub is a stand-in, one CPU-drawn batch). Under the installed projector the share removed from SOAP's m at θ_150 is 0.082 (F23).
- Why unexplained: the two arms differ in weights, memory and batch, and no run separates them. No fact explains the difference and no task tests it (DF66, *Open* line).
- Where it could matter: the planned `d1_ehat` (ASSETS planned row) compares Muon and SOAP on block μ, and F23's fix before any rerun of F20 (P5) is to project m onto range(G) before the CG solve. The effect of the removed part, or of the 6-round leftover, on c²_op, Q_op or any decrease is not measured (DF66).
