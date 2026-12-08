# A5. Explain why SOAP's late steps on CE are short of their line optimum

**Status (active admin, merge of 2026-11-29; supersedes the line below):** done (contract v2, no delta audit; stage-2 code a5_tail.py not code-audited): F16 (k_x 495, G_tail 0.0353 × floor), F17 (greedy tail line optimum raises the end loss, seeds 5, 7; seed 6 inadmissible); the rule was not met, so the tail is not a design target. P1–P6 scored only in the merge triage (G3).

**Status:** proposed (opened by the knowledge admin, 2026-11-28). Not audited, not approved to run.

## What is unexplained (knowledge F3)
At CE rate 0.02, from step 505 on, the line optimum of SOAP's actual step is 1.9 up to 8 times the step SOAP takes (the grid top), against 0.59–1.33 mid-run. The linear decay of the rate is the obvious suspect; no theory account is recorded.

## Why it matters
If SOAP under-steps late in training at its tuned rate, part of its accuracy per flop is lost to its schedule. BEST_STEP Theorem 5 defines the best step at each state, with no schedule. The rate schedule is one of the settings theory/THEORY.md Theorem 7.1 (formerly TOOLS T1) could determine.

## Plan
To be written as a contract. It must first re-measure F3 at the tuned rate (0.025) and at 3 seeds.
- **The contract:** `active/inbox/2026-11-29_worker_A5-contract-v1.md`. Active audit: BLOCK on one line, the `edge_lin` grid cap (`audits/a5_v1_active.md`).
- **Its scope:** explanation only (charter §3 stage 3). No setting is tuned. A tail-rate design would be a separate stage-4 proposal, and would need the owner's view (OH6).

## Overlaps (active admin, 2026-11-29)
- **A6:** A5's stage 1 produces F3 on CE at the tuned rate. A6 cites it and does not rerun it. F3 on MSE stays in A6.
- **A3:** A3's stage 2a measures the same SOAP-CE line optima at the same rate and seeds (reworded 2026-11-29 after `audits/backlog_fix_active2.md` Step 3).
  - **A5 supplies SOAP-CE line optima to A3.** A3 adds its own m(d) evaluations at A5's saved checkpoints.
  - If A3 runs first, it supplies A5 only if it uses A5's protocol: a disjoint scoring set, A5's checkpoint spacing, and A5's grid.
  - The "no `edge_lin` cap" in A6's and A3's notes holds for A5 only once **A5 v2 removes the cap** (v1 is blocked on it).

## Merged from inbox (active admin, 2026-11-29)
- **Contract v1**, `inbox/merged/2026-11-29_worker_A5-contract-v1.md`, md5 34bf42416837288d9f2d16ef4fa53073. Superseded. Audits: active BLOCK, closed BLOCK, theory FIX F1 (edge_lin cap) with P1–P8, knowledge PASS (`audits/a5_v1_*.md`). Not run.
- **Contract v2**, `inbox/merged/2026-11-29_1800_worker_A5-contract-v2.md`, md5 d0b5dc59697e541a0c3e0af6e80257e7. Cap removed; m(d) dropped. **No delta audit on file.** Code stage 1: active PASS; knowledge NOT READY (K-C1), fixed in the committed run_a5_line.sh:34, not re-audited. Stage 2 code (`a5_tail.py` 6caf1f32): **no code audit**. Ran: `bso_A5_line_r2` (A5 STAGE1 OK) → F16; `bso_A5_tail` → F17 (seed 6 exit 4, FRESH SETS OVERLAP, inadmissible). Void: `bso_A5_line` (dirty tree). Rule (Δ ≥ 0.0063 on all 3 seeds): not met; Δ = −0.0046 / −0.0057 (seeds 5, 7). Theory P2, P5, P6 and P8 held; P1 held in range at all four k (mean 0.73 / 0.36 / 0.33 / 0.34, point values off at 585); P3 missed at 2 of 3 seeds (s_A 13.3, 13.3, 11.4 vs 4.5–13); P4 missed at seed 7 (4.7% vs 5–30%); P7 missed. Only P7 and P8 were scored by the theory admin (theory/THEORY.md §10.10 item 2 (formerly ACCOUNTS (2))); P1–P6 are scored here and nowhere else.
- A3 overlap (lines 18–21): A5 saved no checkpoints, so "A3 adds its own m(d) evaluations at A5's saved checkpoints" needs a rerun or a reword.

_Pinned contracts (paths referenced by bench/ wrappers) stay in `active/inbox/`; the others moved to `active/inbox/merged/`. See inbox/README.md. Merge triage: `$SCRATCH/hn_logs/held/active_admin/merge/G1–G4.md` (merge auditors; flags reported to the main agent)._
