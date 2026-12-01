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
