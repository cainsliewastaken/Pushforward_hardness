# code audit of OH1v4 — code_auditor:code3, 2026-11-30
DECISION: which memory task opens next, and with what the derived gain is carried into it.
Contract: bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md (md5 8a2fa97a622da0dda1487d7a9c71fba9) and 2026-11-30_OH1-v4-ERRATA.md (T1–T3).
Staged code, held/OH1v4/code/bs_optimizer/bench/:
- oh1.py c42358b65f52e157038d297bfc50fddf (base 14479047…)
- run_oh1.sh a4f089c249869032f396e8273f3c9b10 (base 7dfd0455…, the repo's)
- oh1v4_summary.py e3b7abef15ad5fe1004d3096e18ad181 (new)

I read TRACE.md, both diffs and the smoke folder. The theory admin's R-H1b trace runs in parallel; this note covers the code items. My earlier findings (INVENTORY_bso_oh1.md) were checked against the new code.

## Checked
- **GATE in the environment (P1's C1): PASS.** run_oh1.sh does not require GATE. Under the staged runq.sh v5.1 it runs inside the outer lock (INSIDE=1), where RQ runs commands directly.
  - Outside a lock, its inner `$BENCH/runq.sh LABEL env … timeout … shifter …` call would be refused by gate v5.1 (not the RUN-line shape). That fails closed.
- **Unchanged v1/v2/v3 paths: PASS (worker's test, not rerun by me; my rerun was not permitted in this session).** Every new key defaults off. All 14 removed lines in oh1.py.diff are either replaced by an equivalent under `if v4` / `if a["cap2"]`, or extended (key lists, imports, the ARM0 dict).
  - The xsep draw moved before `opt.direction`. It uses the same gsep stream, and direction() does not draw from it.
  - run_same.sh (CPU, tiny model, 12 steps, committed vs staged oh1.py): identical hl, diag, end, mem and capped on 5 old arm dicts, including the T3c v2 dict. UNCHANGED PATHS PASS (smoke/same.out).
  - Not covered by that test: an old arm with xsep=1 and edge=R (r3's real configuration). The two r3 dicts used edge=none.
- **v4 arms are confined to the contract's configuration: PASS.** oh1.py:600–608 refuses a v4 arm unless eta=jvp, edge=R, beyond=cap, rint=1, rsub≥B, xsep=1, cap2=1, plog=1, 0<kR2<kR, decay=0, c=1. So no uncapped or beyond-R v4 arm exists (closes INVENTORY E for v4).
- **Two-sided cap at 0.999·ρ̂₃₂, with ρ̂₂₄/ρ̂₃₂ from one series, the estimate never called R: PASS.**
  - η = sign·min(|η*|, top) (oh1.py:782–785).
  - The diag key is `rho_hat_rt` for v4 (INVENTORY E label).
- **Per-step logging and divergence classes: PASS.** steps_log holds every step's η*, η, top, ρ̂₂₄, ρ̂₃₂, binds, `left`, cls (L/U, never "inside R") and Lb.
  - A non-finite gradient, scale, parameter or held-out loss stops the run and names the first non-finite tensor (nf_report).
  - This closes INVENTORY F for v4. The training loss after the step is not logged (named in the TRACE); the class is still decidable from `left`/`cls`.
- **ppool against the contract: PASS.**
  - The window holds steps < t only; the worker's smoke reproduces g_t from the logged readings on 120/120 tensor-steps, and including step t changes it.
  - ς̂² is the per-sequence sample variance over 32 xsep sequences × c_B=1/32, f=31.
  - b is the plug-in b_T; b_alt is logged and unused; the ε-bounds are reported, not used.
  - v̂ uses the ERRATA T2 xsep form; arm 3's offset uses no coupling term (ERRATA T1).
  - Choices 1–13 in the TRACE are disclosed interpretations. None conflicts with the contract or BEST_STEP §0–§1 as a design choice.
- **MSE guard: PASS as a guard, recommended to harden.** `LOSS=mse` exits unless `P1_RESULT=1` (run_oh1.sh:71).
  - P1_RESULT is a free env word, so any RUN line can set it. The binding control is that MSE RUN lines are not in the signed notes until P1's result is in.
  - Recommended: instead require a committed file naming P1's result (e.g. the P1 fact in active/inbox/ or knowledge/), checked by path and md5.
- **Timeout from T6's SPS: PASS, with one recommendation.** tmo = ceil(1.5·steps·SPS) (+120 s for runs under 100 steps, disclosed). SPS is required for v4. T6=1 uses SPS=3.1.
  - The TRACE itself expects s/step "well above r3's 2.0–3.1" (an order-32 instead of order-24 series, plus the 256-pool series and late readout every 10 steps). So T6's own 100-step runs (465 s limit) may time out before they measure anything.
  - Recommended: either set T6's SPS from the 20-step GPU smoke's measured s/step × 2, or use SPS=8 for T6. The limit only caps waste, so it is safe to be generous for T6.
- **Flops:** one counter for all v4 arms by series_flops parts, plus SOAP's row at 4.1427 F. T3c keeps the old counter for comparison with v2. PASS.

## Blocking (CODE: FAIL)
- **O1. run_oh1.sh is built on the repo's version (7dfd0455), not on G1's staged version (861585b4).**
  - It keeps the old inline repro() (lines 120–129): REPRO_LOG checked by one grep, and the inline bso.py run under a held lock writes a log with no trailer.
  - G1 replaces exactly this with `repro_ok.sh`. Installed after G1, this file would revert G1's change to run_oh1.sh. Installed before, it conflicts with G1's commit.
  - Fix: rebase the v4 diff onto held/G1/stage/bs_optimizer/bench/run_oh1.sh, so that repro() goes through `$BENCH/repro_ok.sh` and the inline run is removed. Re-pin its md5.

## Device (owner-facing recommendation; same issue as P1)
- yardstick_seq.py:32 picks cuda whenever torch sees one, and shifter exposes login05's GPU. A hand-run "CPU" smoke therefore used the login GPU, twice now (P1, OH1v4). The GPU gate only sees runs through runq.
- Recommended rule for all bench scripts and wrappers:
  1. Every entry script reads `YDEV` (cpu or cuda, required), and right after `import yardstick_seq` exits if `YDEV != ys.DEV`, before any tensor is made.
  2. Wrappers set it: runner lanes `YDEV=cuda`; a CPU smoke `env CUDA_VISIBLE_DEVICES= YDEV=cpu shifter …`. CUDA_VISIBLE_DEVICES is set outside shifter, as the worker's rerun did. The assert then catches a GPU that is still visible.
  3. Smokes that need a GPU go through runq and the gate like any run.
- A one-line change to yardstick_seq (`DEV = E("YDEV", default)`) would do the same in one place. It changes yardstick_seq's md5, pinned by every past fact's provenance, so the per-script assert is the lower-impact fix.

## md5s covered
c42358b65f52e157038d297bfc50fddf  bs_optimizer/bench/oh1.py (held/OH1v4/code)
a4f089c249869032f396e8273f3c9b10  bs_optimizer/bench/run_oh1.sh (held/OH1v4/code)
e3b7abef15ad5fe1004d3096e18ad181  bs_optimizer/bench/oh1v4_summary.py (held/OH1v4/code)
Bench tree: not signable yet. G1 is not installed, and run_oh1.sh must be rebased on it. Re-sign with BENCH_TREE, RUN lines and SIGN once G1 and OH1v4 are committed.
CODE: FAIL
