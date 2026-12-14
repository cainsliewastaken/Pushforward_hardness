# BENCH2 — knowledge admin note (knowledge_admin:km2, fork of the calibrated knowledge master; did not write the proposal)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1606_active-admin_BENCH2-multi-problem.md, md5 0bc361dd2ce50c93132e963e1d4d1933 (verified with md5sum)
RULES_AT: 1a605cf HEAD: ba97c83 FRAME_DIFF: read
Frame diff 1a605cf..HEAD: CHARTER +9 lines (L401 R is not the focus; L402 structural vs wording; L403–L406 node rules; L407 coordinator creates masters; L408 do not optimize for one problem; L409 owner answers), SWARM_SETUP +12 lines. Read; L408 and L401 bear on this contract.

RULINGS:
- BEST_STEP L9: "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level" — obeyed: P-cls has R = ℝ^P (exact GELU + conv/linear/avg-pool, entire; Theorem 1.3, BEST_STEP L45), P-lm/P-dyn use the root-test estimate, labelled (contract L20–L22).
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss" — obeyed: contract L30 "No BEST_STEP statement covers any optimizer's end loss on any problem"; predictions labelled "from facts, not theory" (L35).
- CHARTER L11 (owner): "There is no bar" — obeyed: SOAP/Adam/Muon tuned as reference points, no pass/fail against them.
- CHARTER §2 (owner): "Older work is redone, not reused" — obeyed: contract L31 reuses no pre-project result. (Pre-project KS runs exist in $SCRATCH/hn_logs/ks1, ks_var, ks_kernel, ks_arch, ks_costmatch, ks_early*; they are another project's, not swarm evidence, and the contract rightly does not use them.)
- CHARTER L408 (owner): "we need to make sure we don't optimize for a spesific problem" — obeyed in substance (cifar100, fineweb_edu, 1d_KS_var); see W5 for the unlisted folders.

## R-H0p (whole contract): PASS
In BEST_STEP terms: the three problems are new settings of §2's networks (P-cls entire; P-lm, P-dyn analytic), each with its R as the theory defines it (estimated where not ℝ^P, labelled); references are published, unmodified, tuned to F1c/AF3/MF3's protocol and read as reference points; the end metric is a measurement the theory does not decide (§8). No theory object is a design option; no estimate is called R; no end-loss theory claim; no owner decision contradicted.

## Data check (read-only metadata, login node, seconds): PASS, all present as described
- P-cls: training_data/cifar100/cifar-100-python/{train,test,meta}: train data (50000, 3072), 50000 fine labels; test (10000, 3072); matches "50k train", 2k held-out drawn from the 10k test. Files dated 2010 (the published archive), tar.gz alongside. No md5 cited by the contract.
- P-lm: training_data/fineweb_edu/gpt2/{train,test}.bin, uint16 memmap lengths 749876657 and 2220835 tokens = meta.json train_tokens 749876657, test_tokens 2220835; contract "750M train / 2.2M test; uint16": matches. Tokenizer training_data/tokenizers/gpt2/tokenizer.json present (meta.json names it).
- P-dyn: training_data/1d_KS_var/KS_var_1024.h5 (111 754 584 bytes; "112 MB" matches): u (32, 850, 1024) float32, lam (32, 850, 3) float32, x (1024,), attrs frame_dt 0.1, train 24 [0,1,2,4,5,6,7,9,10,11,12,14,15,16,17,18,19,20,21,22,24,25,27,30], val 4 [8,13,23,28], test 4 [3,26,29,31]: matches "32 traj × 850 frames × 1024", "lam (32 × 850 × 3)", "train 24 / val 4 / test 4". Also present: KS_var_1024_n128*.h5 and _n512.h5 variants (not used; fine).
- Deferred sets: training_data/1d_KS/KS_1024_full.h5 105 712 091 528 bytes (99 GiB; "106 GB" matches in decimal GB). All paths are under $SCRATCH/training_data (readable scope, charter appendix 2026-11-29); nothing is written there.

## Sizes and cost (recomputed; flops at 2 per multiply-add, the convention that gives the yardstick's F = 1.51e8)
- Yardstick check: 1024 tokens × (2 blocks × 12D² + 2·2TD + DV) = 1024 × (55296 + 6144 + 12288) = 75.5M MAC = 1.51e8 flops: the convention matches bso.py's F.
- P-cls: weights 896 + 18 496 + 73 856 + 12 900 = 106 148 ("≈0.11M" matches); per image (pool after each conv) 0.88M + 4.72M + 4.72M MAC = 10.3M MAC = 2.06e7 ("≈2.1e7" matches); × B 128 = 2.6e9 (matches).
- P-lm: blocks 4 × 12D² = 786 432, tied embedding 50257 × 128 = 6 432 896, total ≈ 7.2M ("≈7.2M, 6.4M of it embedding" matches); per token 4(24D² + 4TD) + 2DV = 1 835 008 + 12 865 792 = 1.47e7 (matches), × 4096 tokens = 6.02e10 (matches).
- P-dyn: **mismatch (W1).** With "4 periodic 1-D conv layers, 32 channels, kernel 5" and input 4 channels (u + 3 lam), output 1: 672 + 5152 + 5152 + 161 = 11 137 weights, and per sample 1024 × 11 040 MAC = 2.26e7 flops; the stated "≈16k" and "≈3.5e7" fit 5 conv layers (16 289 weights, 3.31e7 flops). Cost moves by ≈1.5× on P-dyn, ≈3% of the total; no decision changes.
- Lines: 1000 × 4.5 F × {2.6e9, 6.0e10, 2.2e9} = {1.17e13, 2.70e14, 9.9e12}; × 60 = {7.0e14, 1.62e16, 5.9e14}; total 1.75e16 (contract 1.8e16): matches.

## Knowledge row
- **R-H0b: NOT_MEASURED (PASS).** Searched knowledge/ (all FACTS, SUMMARY, RUNS.md, inbox), closed/, theory/, active/ and active/inbox, $SCRATCH/hn_logs/{held,node,bso_*,dbg_*}: no fact, observation or run row on CIFAR-100, FineWeb-Edu or KS_var; closed/PLAN_v2_rejected.md L38 names "CIFAR-100 ResNet-18" only as a later step of a rejected plan. The $SCRATCH/hn_logs/ks_* folders are pre-project work (charter §2: redone, not reused); the contract's L31 search statement is accurate. Quote checked: "No fact, observation or RUNS row on CIFAR-100, FineWeb-Edu or KS_var" (L31).
- **R-H0b+: PASS, with two WORDING items.** The design's estimates of measured quantities: (i) "≈4.5 F/step for the heaviest reference" against the yardstick facts: SOAP 3.753e11/600/1.51e8 = 4.14 F (F1c), Muon 5.193e8/1.51e8 = 3.44 F (MF1/MF3), Adam 3.714e11/828/1.51e8 = 2.97 F (AF4): the bound covers them on the yardstick; on P-lm the optimizer-to-forward ratio is model-dependent (6.4M embedding, one-sided preconditioning), so 4.5 is an estimate there until the timing lines (the contract says "to be replaced by the measured timing lines"; W2: label it an estimate per problem). (ii) "yardstick CE: 0.1–0.4%, F1c" (L6): F1c's paired SEs on CE are 0.0004–0.0036 on a mean of ≈1.34, i.e. 0.03–0.27% (rate differences 0.47–8%); W3: cite the paired SE range and add that the yardstick MSE spread is far larger (F1c MSE paired SE 0.2603 and 0.7193 on 10.88, preliminary; AF3, MF3 MSE likewise), which bears on P-dyn (MSE): its tuned rate may be labelled preliminary under the same rule, and the charter §3 seed rule ("more seeds where seed-to-seed variance is known or seen to be large") applies.
- **R-H2: PASS.** "R from the LN sources as on the yardstick ... estimated by the root test, labelled an estimate" (L21); P-dyn "root-test estimate as above" (L22); P-cls R = ℝ^P is exact (Theorem 1.3). No estimate stated as R; R not the decision's object (CHARTER L401).
- **R-H11: PASS.** "Facts filed per problem, labelled preliminary until 3 seeds" (L26); labels "problem name, 3 seeds or preliminary, K" (L49).
- **R-H12: PASS, with one WORDING item.** Provenance is planned ("facts ... filed ... (3 seeds, provenance)", L8; published code md5s d90c23e2…, 94073fa1…, torch adam.py; harness prints SETTINGS, flops as bso.py). W4: the contract cites no data-file md5s; the harness provenance must record the md5 (or size + mtime, for the 1.5 GB bin) of every data file read (cifar-100-python/{train,test}, fineweb gpt2/{train,test}.bin and meta.json, KS_var_1024.h5) and the held-out draw seeds, or the facts filed later fail R-H12 at merge.
- **R-H14: PASS.** New item; "Movement history: new item; stuck loop: no" (L48); STATUS.json has no BENCH2 history.
- **R-S1: PASS.** "GN products" (L20–L21) used as computations, not called curvature; "mode" not used loosely.
- **R-S2: PASS.** Claims scoped: "its ranking is single-problem until deliverable 3" (L5); "the cap never binds" for P-cls is exact (R = ℝ^P).

## Findings (none STRUCTURAL on the knowledge row)
- W1 (WORDING): P-dyn: "4 periodic 1-D conv layers" gives 11 137 weights and 2.26e7 flops/sample, not "≈16k" and "≈3.5e7"; state 5 layers or correct the numbers (and the P-dyn line cost).
- W2 (WORDING): label "≈4.5 F/step" an estimate per problem until the timing lines.
- W3 (WORDING): replace "0.1–0.4%" with F1c's CE paired SE range (0.03–0.27%) and note the larger MSE spread (F1c/AF3/MF3) and its consequence for P-dyn's labels and seeds.
- W4 (WORDING): add data-file md5s (or size + mtime) and held-out seeds to the harness provenance plan.
- W5 (WORDING): CHARTER L408 lists mixed_text (language) and hine_data_lowres (dynamics); the "later" list (L16) names neither; add them with the reason for deferral.
- For the knowledge master (not a contract fault): CHARTER L408 says every existing fact "is labelled so" (single-problem); knowledge/ carries no "single-problem" label yet. Knowledge housekeeping item.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Paired by seed, the other rates minus the tuned one, as mean (standard error), with every seed favouring the tuned rate
DECISION: the tuned reference rates (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use
R-H0b: NOT_MEASURED
SIGN gate=BENCH2 role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km2 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0b
ROW: PASS
SIGN gate=BENCH2 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=0bc361dd2ce50c93132e963e1d4d1933 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 2: rev 2 (638d357183eff166b16a645e0973718a), knowledge_admin:km2, 2026-11-30
RULES_AT: 1a605cf HEAD: 7195553 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +9 lines, SWARM_SETUP +12 lines (owner answers L401–L409 incl. L408 "do not optimize for one problem"); none changes the knowledge row's items for this contract. Contract md5 verified with md5sum (rev 2 file `active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-problem-rev2.md`); diffed against rev 1 (0bc361dd2ce50c93132e963e1d4d1933).

### R-H0p on the whole rev 2: PASS
The three problems remain §2 networks with R as the theory defines it (P-cls entire, R = ℝ^P, Theorem 1.3; P-lm and P-dyn analytic, R estimated by the root test, labelled); the H1 removable-sources result is now "carried as the method only — at 4 blocks with a tied embedding its removability is a hypothesis" (L24), which is the correct status. References are published, unmodified, tuned by F1c/AF3/MF3's protocol and read as reference points; the end metric is undecided by the theory (§8 L191, L38). The new Muon/aux split is the published usage (checked below), disclosed as "the reference split, not a tuned choice" (L18). Decision (b) is removed as settled by CHARTER L408 (L5), consistent with the owner's ruling. No theory object is offered as a design option, no estimate is called R, no end-loss theory claim.

### Round-1 items (all WORDING): all five applied
- W1 FIXED: "5 periodic 1-D conv layers (4→32, three 32→32, 32→1), kernel 5, tanh (16 289)" and "≈3.3e7 per sample × B 64 ≈ 2.1e9" (L15). Recomputed: weights 4·32·5+32 + 3·(32·32·5+32) + 32·5+1 = 672 + 15 456 + 161 = 16 289; MAC per sample 1024·(640 + 3·5120 + 160) = 1024·16 160 = 16.5M = 3.31e7 flops; × 64 = 2.12e9. Line cost 1000 × 4.5 × 2.1e9 = 9.45e12 ("9.5e12", L35); × 60 = 5.67e14 ("5.7e14"); total 1.17e13·60 + 2.70e14·60 + 5.67e14 = 1.749e16 ("≈1.75e16"): all match.
- W2 FIXED: "Flops (estimate, 4.5 F/step until measured)" (L35); "the numbers below are estimates until deliverable 1(iii)" (L32); F/step per optimizer per problem measured in 1(iii) (L28).
- W3 FIXED: "Yardstick CE paired SEs are 0.03–0.27% (F1c); yardstick MSE spreads are far larger (F1c MSE paired SE 0.26 and 0.72 on 10.88, preliminary; AF3, MF3 likewise), so P-dyn's tuned rates may be labelled preliminary ... and get more seeds where the spread is large" (L6). F1c: 0.2603 and 0.7193 on 10.8754: matches. Prediction L44 updated to 0.03–0.27%.
- W4 FIXED: the harness "prints SETTINGS with data-file md5s (size + mtime for the 1.5 GB train.bin) and held-out seeds" (L28); held-out seeds named per problem (L13 seed 31002, L14 seed 31021).
- W5 FIXED: "mixed_text (tinystories, wiki, code) because FineWeb-Edu already covers language with the same tokenizer ...; hine_data_lowres, data_lowres, py2d_turb_sims not yet inspected (format and size unknown)" (L16).

### New content (rev 2), checked
- Muon/aux split (L19): checked against muon.py (94073fa1…): L37 `if update.ndim == 4: # for the case of conv filters` flattens only 4-D tensors (matches); zeropower_via_newtonschulz5 normalises over dims (-2,-1) and uses .mT, so a 3-D tensor is orthogonalised per leading slice (the contract's reading is right); L49–58 docstring ("Muon should only be used for hidden weight layers. The input embedding, final output layer, and any internal gains or biases should be optimized using a standard method such as AdamW") and L152–158 example (embed/head/scalar groups to aux): matches the split stated per problem. W6 below on the citation.
- P-dyn 2-D-stored conv kernels, same parametrisation for every optimizer, disclosed and labelled "Muon reference, README conv view": no knowledge fact bears on it; it changes no existing fact.
- R-H0b statement (L39): "No fact, observation or RUNS row on CIFAR-100, FineWeb-Edu or KS_var (knowledge/, closed/, theory/, active/, hn_logs held/node/bso_*/dbg_*); pre-project ks_* logs are another project's": still true at HEAD (19 ks_* folders in $SCRATCH/hn_logs are pre-project; no RUNS row or fact names these problems).
- Lane plan / node-hours (L32–L34): not on the knowledge row (active); no fact is cited there.

### Row on what changed
- **R-H0b: NOT_MEASURED (PASS)**, unchanged (above).
- **R-H0b+: PASS.** The 4.5 F/step estimate is labelled and to be replaced by measured F/step per optimizer per problem (L28, L35); against the yardstick facts it bounds SOAP 4.14 F (F1c), Muon 3.44 F (MF1/MF3), Adam 2.97 F (AF4). Seed-spread precision now cites F1c's measured values (L6).
- **R-H2: PASS.** H1 "a hypothesis" at P-lm's depth (L24); root-test estimates labelled (L24, L25).
- **R-H11: PASS.** Deliverable 3 "labelled preliminary (1 seed, 2 states)" (L30); facts per problem at 3 seeds or preliminary (L8, L50).
- **R-H12: PASS** (W4 applied); W6 is a citation slip, not a missing record.
- **R-H14: PASS** (new item; rev 2 brings the round-1 fixes).
- **R-S1: PASS. R-S2: PASS**, with W7.

### New findings (WORDING only; none STRUCTURAL)
- W6 (WORDING): "README L56–58" (L19) cites a file that does not exist in third_party/muon/ (COMMIT, LICENSE, muon.py only); the quoted text "viewing them as 2D and then collapsing their last 3 dimensions" is muon.py's docstring, L57–58. Cite muon.py L57–58.
- W7 (WORDING, for the theory admin's row as well): "squared error, so per-mode statements (Theorems 11–12) hold" (L25): Theorem 11 is exact for squared error; Theorem 12 holds under its own hypothesis (conditional mean affine in the reading). Add "under their hypotheses".

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | 0.01: +0.4567 (standard error 0.2603), all three seeds favouring the tuned rate
DECISION: the tuned reference settings (SOAP, Adam, Muon with its aux rate) each problem's later comparisons use
R-H0b: NOT_MEASURED
SIGN gate=BENCH2 role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km2 contract_md5=638d357183eff166b16a645e0973718a items=R-H0b
ROW: PASS
SIGN gate=BENCH2 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=638d357183eff166b16a645e0973718a items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 3 (active/inbox/2026-12-14_BENCH2.md, md5 56cc834dcc6d7c9dcd64d3b776a5f259), knowledge expert fork, job 20261214-022702_BENCH2_audit_0eea, HEAD f0458da

RULINGS:
- BEST_STEP §8: "Anything about more than one step or about the final loss" — obeyed: contract L14 answers R-H0a not_answered for end losses; P1-P3 are labelled fact-based guesses (L51).
- CHARTER §1 (owner): "There is no bar" — obeyed: SOAP, Adam, Muon are tuned as reference points; no arm is passed or failed against them.
- CHARTER §2 R definitions / R not the focus — obeyed: no root test or R reading in this revision (L32).

R-H0p (whole contract): PASS. This stage installs a harness, pins a reproduction value and times lines; no option or reading rule claims anything about R, the best step, Phi_k or the gain.

### Prior measurements: none (R-H0b passes)
- Run's answer and products: three pins, three repro checks, nine timing lines (s/step, F/step), the installed harness. INDEX.md and ASSETS.md read whole: no fact and no made asset on CIFAR-100, FineWeb-Edu or KS_var; RUNS.md has no b2_ row. ASSETS.md holds only the planned harness row (rev 2 file; knowledge's own update when this revision is approved, not a contract fault). $SCRATCH/hn_logs has no bso_B2_* or dbg_b2_* folder; node/*.log names none of the three; the held/BENCH2 smokes are CPU (YDEV=cpu in smoke2/timing_dyn provenance), so no A100 pin or timing exists. Contract L15, L17 are accurate.
- The four staged files match the md5 prefixes of L30 (bench2.py 9a052031, sweepB2.sh 8084c139, sweepB2_pool.py 18abf0b8, check_repro_b2.sh 8b4c9345).

### Row
- R-H0b+: PASS. No knowledge/ fact measures a quantity estimated here. Stage-2 grids contain the yardstick's tuned rates (F1c, AF3, MF3), used only to place them (L66).
- R-H2: PASS. No R estimate.
- R-H11: PASS. Seed 5 pins and timings feed no explanation; stage-2 labels are named (L61).
- R-H12: FAIL (K1). Provenance of harness, data and pins is recorded (sweepB2.sh prov: git HEAD, bench md5s, soap/muon/adam md5s, data md5s; pin line: host, GPU uuid, bench2 md5, log md5). The GPU occupancy that L42 says the timing row states is recorded nowhere.
- R-H14: PASS. New content (run plan, classmap ruling); no move.
- R-H15: N/A (no run that compares end losses).
- R-S1: PASS. R-S2: PASS.

### Findings
- K1 (must): L42 "b2_timing's row states whether other jobs held the GPU (nvidia-smi before the run)". No step runs that query: the b2_timing command (L39) does not, sweepB2.sh records only GPU name, uuid and driver, node/swarm/run_task.py records none, check_repro.sh records only the uuid, and swarm_run.py reads memory.free to choose a node without logging it on a normal launch. It cannot be recovered after the run, and the timing is the sole input of decision (i) (60 min, precision 1.3 on a shared login GPU). Minimal fix: begin the b2_timing run-spec command with `nvidia-smi --query-gpu=name,memory.used,utilization.gpu --format=csv && nvidia-smi --query-compute-apps=pid,used_memory --format=csv && ` (output goes to the run log).
- K2 (non-blocking, for the active and theory rows): L46 "T_p = 25·(X_soap + X_adam + X_muon), an upper count of 75 lines" weights the three optimizers equally; the lines are 15 SOAP, 15 Adam, up to 45 Muon, so it bounds the time only if X_muon is not the largest. 15·X_soap + 15·X_adam + 45·X_muon is the bound.
- K3 (non-blocking, fact labels): the F/step of a 50-step timing line includes the step-1 refresh averaged over 50 steps, so it is filed as F/step at K = 50 (not the K = 1000 value), one seed, one host; SOAP's with its uncounted factor updates (L42).

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | b2_timing's row states whether other jobs held the GPU (nvidia-smi before the run)
DECISION: from this stage, where the tuned-reference sweeps run (login GPU or node sessions)
R-H0b: NOT_MEASURED
ROW: FAIL

## Rev 4 (active/inbox/2026-12-14_BENCH2.md, md5 05fd625bb73fb223cd50e83c70c62c14), knowledge expert fork, job 20261214-023537_BENCH2_audit_99e7, HEAD 8bf9eee

RULINGS:
- BEST_STEP §8: "Anything about more than one step or about the final loss" — obeyed: contract L14 answers R-H0a not_answered for end losses; P1-P3 are labelled fact-based guesses (L51).
- CHARTER §1 (owner): "There is no bar" — obeyed: SOAP, Adam, Muon are tuned as reference points; no arm is passed or failed against them.
- CHARTER §2 R definitions / R not the focus — obeyed: no root test or R reading in this revision (L32).

R-H0p (whole contract): PASS. The stage installs a harness, pins a reproduction value and times lines; no option or reading rule claims anything about R, the best step, Phi_k or the gain. The only change from rev 3 (git diff 5884bd1) is the b2_timing command, the Records line and the change note.

### K1 (rev 3, must): met
- L39 now starts b2_timing with `nvidia-smi --query-gpu=index,uuid,name,utilization.gpu,memory.used` and `--query-compute-apps=gpu_uuid,pid,process_name,used_memory`. node/swarm/run_task.py runs the command with `bash -c` (L105) and its output goes to the run log; nvidia-smi is /usr/bin/nvidia-smi, on the run's PATH.
- L42 names the matching key: the uuid on the `gpu` line of provenance_timing.txt. sweepB2.sh L88 writes that line (name, uuid, driver), and the CPU smoke smoke2/timing_dyn/provenance_timing.txt carries it. The reading is scoped "as read before the run".

### Prior measurements: none (R-H0b passes)
- Unchanged from the rev 3 section: no fact, made asset or RUNS row on CIFAR-100, FineWeb-Edu or KS_var; no b2_ run; no A100 pin or timing. The knowledge commits since f0458da are RUNS rows of other labels (lsord_smoke, e9r_rounds). ASSETS.md holds only the planned harness row, still citing rev 2 (knowledge's own update on approval).
- The staged bench files still match the md5 prefixes of L30.

### Row
- R-H0b+: PASS. No knowledge/ fact measures a quantity estimated here.
- R-H2: PASS. No R estimate.
- R-H11: PASS. Seed 5 pins and timings feed no explanation; stage-2 labels are named (L61).
- R-H12: PASS. Harness, data and pins are recorded (sweepB2.sh prov, the pin line, L42); GPU occupancy is now in the run log.
- R-H14: PASS. New content in the run command; no move.
- R-H15: N/A (no run that compares end losses).
- R-S1: PASS. R-S2: PASS.

### Findings (non-blocking)
- K2 (for the active and theory rows, carried): L46 T_p = 25·(X_soap + X_adam + X_muon) bounds the 15 SOAP + 15 Adam + up to 45 Muon lines only if X_muon is not the largest; 15·X_soap + 15·X_adam + 45·X_muon is the bound.
- K3 (fact labels, carried): F/step of a 50-step timing line includes the step-1 refresh over 50 steps, so it is filed as F/step at K = 50, one seed, one host; SOAP's with its uncounted factor updates (L42).

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH2.md | so both are in the run's log; its row states whether other jobs held the GPU the lines ran on
DECISION: from this stage, where the tuned-reference sweeps run (login GPU or node sessions)
R-H0b: NOT_MEASURED
ROW: PASS
