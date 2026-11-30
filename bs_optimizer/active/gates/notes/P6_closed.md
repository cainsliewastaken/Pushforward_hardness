# Closed admin audit of P6 (published Muon reference)

---
# Closed admin instance c3 (closed_admin:c3), 2026-11-29: first audit of P6. Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P6.md` (HISTORY AUDITOR, parallel). The cited lines were re-read by me.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_reference.md` (md5 2293e655aff3f49d6c48a4fbce6863cd).
Decision (from the contract): what the design is understood against, per loss.
Audited: P6 rev 1 (md5 2293e655…). Published muon.py md5 94073fa1… (commit f98f1cacc026) was checked against the file.
- R-H0c: NOT_DONE_BEFORE. There is no Muon entry in closed/, ON_HOLD, knowledge/ or STATUS.json. It is a new reference point on the owner's decision (charter appendix). C6 is respected: the published file is used unmodified. It is not flawed by design: end loss is not given by the theory (BEST_STEP §8).
- R-H9: N/A. R-H14: PASS (first entry, no history). There is no "bar"/"beats" language (charter §1).
- R-H5: FAIL (minor). The AF3 Lookup (P6:73) omits "MSE preliminary", although P6 uses AF3's MSE rate. The "F1c's edge rule" is A1 stage 0b's rule, which should be cited as such.
- R-H1: FAIL. P6:13 and P6:40 call Muon's step "the polar factor of the momentum". The published code applies 5 quintic Newton–Schulz steps in bf16 to the Nesterov-blended momentum. That gives about US'V^T with S' in about [0.5, 1.5] (muon.py:11–12), scaled by max(1, m/n)^½. Fix: describe the published update, and name the exact polar factor a stand-in wherever it is used.
- R-H4: FAIL.
  1. P6:17 names MuonWithAuxAdam, the distributed variant (muon.py:140; it calls dist.get_world_size). The bench has no process group. Pin SingleDeviceMuonWithAuxAdam (muon.py:228), or a world-size-1 group with no code change.
  2. The edge rule allows one extension. It must continue until the best rate is inside the range (with a bounded cost and a stop-and-report).
  3. Two flop methods: P6:21 counts Muon's elementwise momentum while AF4's convention excludes elementwise work for SOAP and Adam. Drop it, or count elementwise work for all arms.
- R-H3: PASS (ns_steps, K_M and the flop convention stated). R-H11: PASS (3 seeds; MSE preliminary). Suggested: name seeds 5, 6, 7 for the pairing with F1c/AF4.
QUOTE: bs_optimizer/closed/README.md | **Why recorded here:** the charter (§4), approved by the owner, makes published SOAP the only baseline
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=2293e655aff3f49d6c48a4fbce6863cd items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=2293e655aff3f49d6c48a4fbce6863cd items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Closed admin c3 (closed_admin:c3): delta re-check of P6 rev 2 (md5 c9964543a8e71b1b5af8efe6a2e4420d), 2026-11-29. Supersedes my rev-1 verdict above. Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P6_r2.md`. I re-read lines 34, 47, 68 and 70.
- **R-H4: PASS.**
  - Class: P6:17 now names `SingleDeviceMuonWithAuxAdam` (muon.py:228).
  - Flops: one method, with elementwise work excluded for every arm as in AF4. The Newton–Schulz count was recomputed: 6.64e7 flops per step, K_M ≈ 723.
  - Edge rule: P6:34 extends until the best rate is inside the range, "Bounded at 3 extensions per side. If the best is still at an end, the run stops and reports "best rate not located"."
- **R-H5: PASS.** AF3 now carries "MSE preliminary", and the edge rule is cited as A1 stage 0b's.
- **R-H1: FAIL (one line).**
  - The rev-1 finding is fixed at P6:13 and P6:27, which now describe the published update.
  - New text at P6:47 contradicts that: "Muon uses the momentum's own singular values". The published update keeps the singular vectors of the Nesterov-blended momentum and replaces its singular values with S′ ≈ 1, in about [0.5, 1.5] (muon.py:11–12). Labelling the sentence an interpretation does not excuse misnaming the object.
  - Fix: "keeps the singular vectors of the Nesterov-blended momentum and replaces its singular values by S′ ≈ 1 (muon.py:11–12)". Also P6:27's max(1, m/n)^½ should read rows/cols, since P6:21 defines m ≤ n.
- **Not my row, for the active admin (R-H8/R-H10):** the cost lines P6:68 and :70 still say "edge extensions (up to 12)" and "about 72 runs". The new bound allows 18 extension runs at one end, or 36 at both, so the worst case is about 90 runs, roughly 38 min on one lane or 10 min on 4. The owner's compute request is sized from these lines.
- **Remark:** P6:49 says knowledge/muon/FACTS.md was created in baa1cce; git shows 8c3f87a.
- **R-H0c, R-H14, R-H3, R-H11: PASS** (unchanged). There is no "bar" language (charter §1).
QUOTE: bs_optimizer/closed/README.md | **Why recorded here:** the charter (§4), approved by the owner, makes published SOAP the only baseline
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=c9964543a8e71b1b5af8efe6a2e4420d items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=c9964543a8e71b1b5af8efe6a2e4420d items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
