# R-S2 requests R18–R20: gaps in the facts that no open or held task covers (knowledge_admin:km3, fork of the knowledge expert knowledge2, 2026-12-01 13:04)

RULES_AT: 100f12d HEAD: 6f4cf25 FRAME_DIFF: read (100f12d: "The point of the secondary roles"; 38ae9e5: knowledge records every result, open results get tasks)

**Purpose.** CHARTER §7 ("Every optimizer explained"), CHARTER L428 (knowledge's standing trigger), appendix 2026-12-01 "Knowledge records every result; open results get tasks" and "The point of the secondary roles" ("If we don't record gaps in our understanding, and if we don't follow up, this whole swarm becomes useless"), rubric R-S2, SWARM_SETUP §0c Purpose (L34). Request of record for the `knowledge/SUMMARY.md` bullets marked `REQUESTED:` with this path. These gaps were listed in the per-optimizer summaries but left unfiled by an earlier fork (`$SCRATCH/hn_logs/held/admins/knowledge3/forks/bestgain_diff_3.report.md` §4, items 9, 12 and 15) for the reasons quoted below; under the owner's ruling a gap is recorded and followed up even when an owner rule makes it low priority. Two of them (R18, R19) may well be answered "hold": if so, the active admin is asked to **record the hold as a task state** (a STATUS entry with status on_hold_inconclusive, the reason and the revive trigger), so the gap has a recorded cover rather than an absence. It proposes no design and prescribes no outcome.

## R18. Why does fitting D outside the root-test estimate lower L_F much less than L_D, or raise it?
- **Facts** (`knowledge/soap/FACTS.md` F11 L296ff, F13 L335ff; CE θ_150, published SOAP rate 0.025, seed 5, one state, preliminary; D 1024 and F 2048 fresh sequences drawn at TF32 on, KG2): the capped `ceiling` step lowers L_D by 0.2104 and L_F by 0.10764; L-BFGS from it ends at L_F 3.0601 against θ's 3.045327 (worse than the start) while L_D falls to 2.159 (F12, F13).
- **Why unfiled before:** "a property of the reference solve on a finite D (KG1), and the reference-free route was the owner's choice" (CHARTER L362, owner option 2: stage 2 reference-free); "R is not the focus" (CHARTER L401).
- **Why it still needs a recorded cover:** every full-data stand-in in F8, F11, F12, F18–F20 and the BESTGAIN/D-series scoring sets reads a decrease fitted or chosen on a finite set and scored on another; how much of the D-decrease is fitting D itself bears on every such readout. No task asks it.
- **Cheapest test if opened:** CPU, saved tensors only (`bso_A1s1a_pilot/tensors/`, F18's `bso_A1s1b_rt/tensors/`): L_D and L_F along each saved solve's path, against the number of D-sequences, from the logged iterates.
- **Revive trigger if held:** a decision that reads a full-data reference's decrease on F (A1 stage 3's trigger, STATUS A1 L17).

## R19. KG1: is the 1024-sequence set D a stand-in for the data, at the precision the facts read?
- **Facts** (`knowledge/soap/FACTS.md` KG1 L620–L624): no fact measures how much the one-step decreases of F10–F13 and F18–F20 change with another draw of D or F; E12 (d)'s 1e-4 nat floor is a convention set from code-path sign differences (F13 against F18), and that difference is now explained by the TF32 flag at the draw (KG2; `active/gates/notes/S5COMMON_theory.md` "TF32 / pool md5 judgement (2026-12-01)"; RUNS.md TF32 label block), not by sampling. So the floor rests on nothing measured.
- **Why unfiled before:** "KG1's floor is E12's convention" (bestgain_diff_3 §4 item 12).
- **Why it needs a cover:** every "not decided under E12" label in F8, F11–F13, F18–F20 and AF1 rests on that floor; since KG2's cause is now the flag, the floor has no measured basis left.
- **Cheapest test if opened:** CPU, a per-sequence bootstrap of saved per-sequence losses where they exist (E12 (b)'s SE tables in the D-series and BESTGAIN outputs), else one re-draw of D and F at TF32 off on the login node CPU at the two F20 states (minutes).
- **Revive trigger if held:** any comparison whose decision falls within 1e-4 nat of the floor.

## R20. Why is the cosine between SOAP's first moment and the set-D gradient so small (F22)?
- **Facts** (`knowledge/soap/FACTS.md` F22 L555ff; CE, published SOAP rate 0.025, seed 5, six states, preliminary): cos(m, g_D) 0.048 / 0.049 / 0.009 / 0.075 / 0.121 / 0.160 at k 105 / 150 / 305 / 500 / 545 / 585. F22's own reading: a cosine near 0.05 fits |m| ≈ 20|ḡ| if batch noise dominates, but "the log does not print |m|, |g_D| or |ĝ|, so the size of |m|/|g_D| is not measured"; the status line says "why the cosine is this small is not measured".
- **Why unfiled before:** "Theory's D3 diagnosis reads it; ... covered through the prior-why request and R14" (bestgain_diff_3 §4 item 15). Checked: the prior-why request (`2026-12-01_1227_theory-admin_bestgain-prior-why.md`, tests 1–3) and R14 read α on OH1 v4 design states, not on published SOAP's trajectory; neither prints |m| or |g_D| at F22's states. So F22's question has no cover.
- **Why it matters for the design:** the memory direction rests on what m carries (F20's information share 0.954 is the gap between m and g_D); whether the small cosine is noise (|m| ≫ |ḡ|) or a stale, misaligned signal decides whether the fix is averaging or transport.
- **Cheapest test:** CPU or seconds of login GPU on the saved D3 states (`bso_D3/d3_states`, md5s in DF11): |m|, |g_D|, |ĝ| and the split of m into its g_D-parallel and orthogonal parts at the six states.

## For the active admin
- Answer each: open a task, fold it into one (R20 may join BGPRIOR's test 1 as a published-SOAP reading), or record a hold with its revive trigger as a STATUS entry.
- INDEX.md: this file is new; recording it in `active/inbox/INDEX.md` is the active admin's job.
