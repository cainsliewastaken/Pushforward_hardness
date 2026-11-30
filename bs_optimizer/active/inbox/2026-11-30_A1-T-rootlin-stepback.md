# A1-T-rootlin (= T-a): step-back after two blocked versions (charter §6). Proposal by active_admin:am (fork, proposer), 2026-11-30; unaudited; nothing moved.
RULES_AT: 1919c28 HEAD: fe695f5 FRAME_DIFF: read
**Question asked:** can T-a be made worth a decision at an affordable cost? **Answer: no, not now.**
- **Versions.**
  - Rev 1 (`active/A1-T-rootlin.md`, 2026-11-28): the linearised edge against exact source zeros. It was revised after the backlog audits (`audits/backlog_2026-11-28_*.md`), never passed, never ran.
  - Rev 2 (`inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md`, md5 3ef698c1): blocked by all four admins (A1Trootlin_{theory,closed,knowledge,active}.md).
    - The computed 1/m̂ from `srcR.py` is uncertified. A missed zero only raises it, so it was read as the theory's lower bound when it is not.
    - "Outside {m̂ < 1}" was read as "beyond R" without G′.
    - No rule for marking F2 and F8 stands / falls.
    - F8's part (≈1.7e14 of 2.1e14 flops) serves no decision.
    - `srcR.py` has never completed an evaluation: >150 s per point, 3150/3664 Newton rows failed (dbg_s1bred_2), so the wall is ≥65 min plus unknown debugging.
- **Why no affordable version serves a pending decision.**
  1. The decision it named, which estimate of ρ(u) the MSE cap uses, is taken and running. OH1v4_MSE rev 2 is signed ALL_FOUR_PASS with the 256-pool root test (`active/inbox/2026-11-30_OH1v4-MSE-rev2.md` L12). Its T6 runs measure binds 90–92/100, 256-pool vs 1024-pool within 2× at every check, non-finite 0 and rises 0 (OH1v4MSE_theory.md L114–116; RUNS.md L383–385).
  2. The owner set that cap's precision against the order-32 reference for design guidance ("Factor 2 is fine", CHARTER L397; "a relatively accurate guess on R is more than enough", L396). An error against R itself asks more than that decision needs (R-H00, R-H2a).
  3. "Use 1/m̂" is not an affordable per-step cap: ≥150 s per evaluation against OH1v4_MSE's ~3 s/step. So no outcome of T-a can switch the design to it.
  4. A certified version (argument-principle counts per point, G′ at the attaining LayerNorm) is the C10-class work the owner stopped (closed/README C10; R-H2a worked example).
  5. Nothing needs classifying: no MSE step so far is non-finite or rising. E10's "left R or unclassified" labels the capped steps without needing an error bound.
- **What stays open.** The knowledge R-S2 requests R2 and R7 (Adam vs SOAP past the estimated edge; the linearised estimate's reliability for Adam) are not covered. They stay REQUESTED, as `knowledge/SUMMARY.md` lists them.
- **Revive trigger, any one of these:**
  - (a) an MSE design decision that depends on R itself rather than the order-32 reference, e.g. an R-H2b miss diagnosed to the cap's position;
  - (b) an MSE step with a non-finite loss, or rises, that must be classified (E10 classes i/ii) and cannot be from the logged scale and ρ̂;
  - (c) a source-radius evaluation that completes in minutes per point, after a code-audited fix of `srcR.py`.
- **Proposed status:** "proposed, not scheduled" (STATUS A1-T-rootlin), with (a)–(c) as its condition. Its stale "next" line ("exact source zeros (not the root test)") is replaced by this note. Not a closure (charter §8): nothing ran.
- For the coordinator, to re-justify to the owner per charter §6 ("Two blocked versions, then step back"); rev 3 is not written.
