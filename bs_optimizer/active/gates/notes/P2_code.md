# Code audit note: P2 (A1 stage 3 split), 2026-11-29
Auditor: code auditor (not the author). Full audit: $SCRATCH/hn_logs/held/P2/CODE_AUDIT.md (md5 f990a1636a64bc2126564d92d084268a).
Code audited: a1s3_split.py 83b0c96ea512b2db201efadd1b528181, run_a1s3.sh d6d070e173d2da421ad6363026de6f85, a1late_state.py c823921cdf1c22c461d4870626fef824.
Contract checked: rev 5.2, md5 d40099b3a7e38f27ab4fcbf8df7f9fa2 (HEAD). The code was built against rev 5.1 (5b146392…).
QUOTE FILE: bs_optimizer/active/inbox/2026-11-29_1434_active-admin_P2-stage3-decomposition.md
QUOTE: design effort is split between memory and operator in the ratio I : max(O, 0), averaged over the two states.
QUOTE FILE: $SCRATCH/hn_logs/held/P2/a1s3_split.py
QUOTE: if all(i >= 3 * max(o, 0) for i, o in zip(I, O)):
Required fixes (details, with exact text, in CODE_AUDIT.md):
1. a1s3_split.py:29-51: implement the rev 5.2 split I : max(O, 0), with the edge clauses and both averaging readings, for the averaged effects and for each fixed order. The threshold becomes a label only. Update the rev references.
2. QUEUE.md: YCONMD5 -> d40099b3a7e38f27ab4fcbf8df7f9fa2 (the current value would abort at run_a1s3.sh:66).
3. run_a1s3.sh:82-84: abort if a1late_state.py exits nonzero, and pin theta_500 abecb63c0f48c130eec4fb0405605ad8 and d_soap 76869d38a2a48430850006cc36e6c4e8. The θ_500 check is self-referential today.
4. run_a1s3.sh:24/59-63: require the REPRO_LOG to be from $(hostname). Today an override gives a mislabelled "REPRO OK … on <this node>".
Accepted: the four corners and one scaling rule as defined, (I1,P1) = CG −G_D⁺g_D, P in float64 with m_rot/v in SOAP's TF32 arithmetic, corner a = d_SOAP, the 25-point grid, the θ_150 bit-exact check, lbmin side by side, labels, scoped provenance, runq, new output folders, orders as parameters.

# Delta re-audit, 2026-11-29: a1s3_split.py dd0ce4ed8420025a399077c788eac405, run_a1s3.sh e87d66caf5cfe4a03daa9970c268bf0e
CODE_AUDIT.md md5 now 6a32f0b8189bb47075f143a26b8781d6 (delta appended). All four required fixes are applied and checked: the rev 5.2 split with its edge cases and both averaging readings; YCONMD5 = d40099b3…; the θ_500 and d_soap pins, with an abort on an a1late_state failure; the REPRO_LOG node check. The non-blocking items N2, N3 and N5 are also applied. The first verdict above (FAIL) is superseded.
QUOTE FILE: $SCRATCH/hn_logs/held/P2/a1s3_split.py
QUOTE: rev 5.2 decision: effort memory : operator = I : max(O, 0), averaged over the two states.
CODE: PASS
