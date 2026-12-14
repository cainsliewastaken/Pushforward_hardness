# Knowledge conventions: definitions and labels every fact uses

Read once with INDEX.md. Each fact file names its area (`Area: setup|soap|adam|muon|designs`, or an area added later); the set-up section and the section of that area apply to it. A new area (e.g. a newly measured optimizer) gets its own folder with a `SUMMARY.md`, a section here, and a line in `knowledge/SUMMARY.md`, in the commit of its first fact.

## Experimental set-up (`Area: setup`)

Facts about the bench, the data sets, the flop count and the measuring tools, not about one optimizer: FL1, KG1–KG3. What follows holds for every area.

**Single-problem:** every fact in knowledge/ is for one problem, the synthetic teacher-sequence bench `bench/yardstick_seq.py` (CE and MSE are two losses on it), unless the fact names another. Flops: FL1.

**BENCH2** (`bench/bench2.py`): further problems, named `cls` (CIFAR-100, CE), `lm` (FineWeb-Edu GPT-2 tokens, next-token CE) and `dyn` (1d_KS_var, held-out MSE ÷ Var(Δu)). F there is one forward pass on that problem's batch, not the yardstick's. So far: F24.

**Bench:** transformer, 2 blocks, $D=48$, $T=32$ positions, vocabulary and outputs 256, 82 144 weights, tanh MLP, parameter-free LayerNorm, single-head causal attention; teacher of the same architecture. Fresh batch of 32 sequences per step (streaming), 600 steps, seed 5 unless stated.
- CE floor 1.8415 (seed 5, GPU). CPU debug runs at seed 5 print CE floors 1.7920 and 1.8440 (`$SCRATCH/hn_logs/held/oh1/v3/dbg/t7*.log`, `t3c*.log`): the teacher draw, and the floor, depend on device and code path (cf. KG2). CPU numbers are not compared with GPU facts.
- MSE floor 1.28.

## SOAP (`Area: soap`)

**Optimizer.** Published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, class `SOAP`, unmodified): betas (0.9, 0.95), precondition frequency 10, no weight decay, rate with linear decay to 0.

**Labels:** *measured* = the number as computed; *interpretation* = a reading, open until explained. Everything is **one seed, preliminary** unless the fact says otherwise (F1b, F1c, F14–F17 have three), and kept out of explanations until repeated. Every ρ̂ is the root-test estimate [truncation: finite order], a cross-check, never R; R (exact source zeros, BEST_STEP Theorem 3) has not been computed anywhere here. Line optima, `lbmin`, "lowest found" points and corners are stand-ins, never the best step $d^*$. **E12 label** (theory/THEORY.md §8 (formerly ESTIMATORS E12)): a ratio to SOAP's decrease is a readout only; one-step decreases on one draw of D/F have no SE over F, so comparisons read from them are not decided under E12.

**Code at run time:** runs used `bs_optimizer/bench_dev/`, now `bench/`. `diag.py` ran before its audit fixes (pre-fix file not kept).

**Names:** "line optimum" / `s_line` (logs: `s_best`, "best in R") = the best multiple of one given direction on fresh data; a stand-in, not the best step.

### SOAP: Not yet computed (active/A1)

The best step $d^*$ (R by the root test within what the decision needs); a converged series ladder $d_{(n)}$, $n\ge2$ (F19's orders 2, 3 did not move); SOAP's place on it. F18's lowest found point is the nearest stand-in (INCONCLUSIVE).

## Adam (`Area: adam`)

**Single-problem:** every fact here is for the synthetic teacher-sequence bench `bench/yardstick_seq.py` (CE and MSE are two losses on it); the other problems in `$SCRATCH/training_data` are not measured. Flops: FL1. Bench: the set-up section above.

**AF1–AF2:** `torch.optim.Adam`, betas (0.9, 0.999), eps 1e-8, rate 0.003 **untuned**, linear decay; seed 5, one run per loss, so preliminary. Run: `$SCRATCH/hn_logs/bso_diag/` (commit not recorded; `bench_dev/diag.py` before its audit fixes, file not kept).
"Line optimum" / `s_line` (`s_best` in logs): best multiple of Adam's own step on fresh data; a stand-in, not the best step.

## Muon (`Area: muon`)

**Optimizer:** published Muon, `$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py` (upstream f98f1cacc026), unmodified; on one GPU the class `SingleDeviceMuonWithAuxAdam` of that file (`MuonWithAuxAdam` needs a `torch.distributed` process group). Muon on the hidden 2-D weight matrices, its published auxiliary Adam on the rest. Flops: matrix products only, as `bench/bso.py`, Newton–Schulz iterations counted.
**Bench:** the set-up section above. Ids start at MF1.

## Our designs (`Area: designs`)

Every run of our own designs (OH1, BESTGAIN, the D-series, P7/P7i2, S5COMMON, MSEgap) and of design tasks on published optimizers gets a fact here, its explanation open or not. All facts are for the synthetic teacher-sequence bench `bench/yardstick_seq.py` (CE and MSE are two losses on it); flops follow FL1 (`knowledge/facts/FL1.md`). Ids DF1, DF2, … are never reused; newest run first. Reusable outputs (saved states, readings, reference runs) are also listed in `knowledge/ASSETS.md`.

**Common labels.** R is never computed here: every ρ̂ is a root-test estimate at the order named; "cap-set" means the step sits at 0.999 of that estimate; no step is read as "inside R". Gains (ppool, pool, ĝ) are weight-basis stand-ins, never BEST_STEP Theorem 12's χ_k. End losses are measurements; BEST_STEP §8 gives no end-loss statement. SE conventions are E12's (theory/THEORY.md §8 (formerly ESTIMATORS)); a one-step comparison without an SE is a readout only.
