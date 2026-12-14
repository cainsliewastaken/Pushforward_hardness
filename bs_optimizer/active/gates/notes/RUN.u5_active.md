## Audit of theory/inbox/RUN.u5.md (md5 8a862ce865f798b5c07d85478348a6e8), active, 2026-12-14, HEAD d836e83, job 20261214-050742_RUN.u5_audit_72b8

VERDICT: PASS (stays on hold under LSORD.u1; no run). Two non-blocking notes.

Read: the contract; records/pipeline/RUN.u5/draft_8a862ce8.json; theory/inbox/LSORD.u1.md (md5 c4c9d5f5); knowledge/facts/DF49.md, DF69.md; the fact record of knowledge/inbox/2026-12-14_0359_theory_LSORD.u1.md; closed/INDEX.md L16, L37; theory/THEORY.md L700, L702; STATUS.json (OH1, OH1v4, OH1v4_MSE, OH1v5); compact/AUDIT_RUBRIC.compact.md. No file was recomputed from run tensors.

Checked: end-over-floor differences 0.9527 / 3.9332 / 0.7420 and 4.58 against 3.88 SOAP flops (DF49); 1 of 3 at SOAP's flop total (DF49); cap-estimate ratio 0.35-2.83 (DF49); DF69's k = 60, 100 same step and k = 300, 500 negative and indeterminate; closed/INDEX.md:37 carries the question, the settling runs and the revive condition as quoted. A search of the 2026-12-14 contracts in active/inbox for an order-2 or line-order choice found none.

Note 1 (not must). The revive check (L28) names the 2026-12-14 contracts only. OH1v4_MSE is approved_to_run with unrun lines and OH1v5 is on hold; the OH1 v4 design reads the order-1 jvp scale (active/inbox/2026-11-30_OH1-v4-rev3.1.md L48), so neither makes an order choice that depends on the several-step effect. The result holds.

Note 2 (not must). Done means (L34) asks that the knowledge record's difference point to closed/INDEX.md:37. The record has cover "none", opened "RUN.u5", so after this close it points at a closed task; the knowledge role is the one to repoint it, and the note does not name it.

Items: R-H00 PASS (decision named: run the per-step pair now or hold; precision yes/no on a revive condition; effort small, reading only). R-H0a-c PASS (theory partly, knowledge partly, closed tried; cites hold). R-H5 PASS (a repeat of LSORD.u1; it reruns nothing and states that the revive condition is not met). R-H6 PASS. R-H8 N/A (no run, no prediction). R-H10 PASS (orders and caps labelled as truncation and estimates; no several-step theory claim). R-H13 N/A (no GPU run). R-H14 PASS (opened from a recorded difference, closed with no new fact). R-S3 PASS.

QUOTE: bs_optimizer/theory/inbox/RUN.u5.md | No current design takes its line order from the several-step MSE effect
