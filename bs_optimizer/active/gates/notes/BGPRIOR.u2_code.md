## code review of held/BGPRIOR.u2/code_r01 (diff md5 ec2166bc7fa21ff076d7f6eee1e1ed9e), contract cdbc12613fcd44261888fa627ec9aae6, job 20261214-113314_BGPRIOR.u2_code_review_0127

### RULINGS (BEST_STEP, as quoted in the contract; obeyed by the code?)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." The code makes no step and no statement about R; G_F and Q are labelled an order-1 truncation and rho^_32 an ESTIMATE in summary.json and in the header. Obeyed.
- "Anything about more than one step or about the final loss." One previous step is read at each of two saved states. Obeyed.

### Files
bgpu2_read.py 53897928, run_bgpu2.sh a2400db0 (MD5SUMS agree, wrapper executable). Unchanged and imported: bgpu1_read.py f358ec6e, bgprior_align.py 0c45e127, bestgain_save.py 109dd186, oh1.py d627076d. Pins equal the files' md5 today (align_mse/summary.json, BESTGAIN MSE states k100 and k300, mse_s5_a1.json); the two state md5s equal DF97's state_md5 and its tags are a1_k100, a1_k300. CONMD5 = the contract's md5 at HEAD. The gated root does not exist yet.

### Theory-to-code trace (R-H1, R-H1b)
- per_seq_mse: per sequence, mean over positions of (z - y) . dz and of dz1 . dz2, summed over outputs. Same as oh1.py's den and a1h and bgprior_align.curv at mse (sum / (B T)). Agree.
- S, H0, Q, H0x, Qx, N, C, R, K: bgpu1_read.read_state with the squared-error per_seq put in its module. Agree with Identity 1.
- a = s1.back(s1.mm) and alpha = alpha_on_F: the same calls as DF97's align_state. Premise checks |a - (1-eta)u| and S = -eta alpha/(1-eta): computed as written; smoke at k = 13 gives 5.0e-6 and 2.2e-8 on a capped step.
- K identity |K - (1 - eta/eta*) H0x| / |H0x|: agrees (K_id_rel 0 in the smoke).
- Reading rule X/S above 1/2 over N, C, R, K, else several; eta_F = -H0/Q and eta times it; the three ratios: as written.
- Verification: all seven items of the contract are applied with its tolerances; a failure prints INVESTIGATE and exits 8 before any table line. The four PREDICT keys are printed as written.
- The non-smoke branch (BESTGAIN states, DF97 values) was not run by the author's smoke; checked by reading against the files it loads.

### Wrapper
Refusals precede writes; read refuses unless the replay's provenance ends BGPU2 OK with the current bestgain_save.py and oh1.py; REPLAY OK and SAVE OK are required; INVESTIGATE and NONFINITE give exit 8. Final-file smoke (read2.out, replay2.out) ends BGPU2 OK with the two staged md5s.

### Finding 1 (must): the replay's time limit is shorter than the replay
run_bgpu2.sh line 84 kills bestgain_save.py after 20m. The same replay (arm mse_s5_a1.json, K 600, stop 300) took 1497 s = 25.0 min under BESTGAIN ($SCRATCH/hn_logs/bso_BESTGAIN/states_mse_wrap/save.log line 15; done.txt bestgain_replay_mse 04:39:02 to 05:04:28). The states at 299 and 300 are written only at the end, so the gated replay would end exit 6 with no usable state, and the signed RUN line could not be retried on the same root (states_mse_wrap is no longer empty). Set the limit well above 25 min: the CE replay of BGPRIOR.u1 ran 728 s against 412 s for the same arm under BESTGAIN, so 50m is a reasonable figure.

### Finding 2 (not must): the stated time
The contract's "about 10 min, 20 allowed" gives run_task.py a kill at 30 min (1.5 x the stated minutes), 5 min above the measured replay. The stated minutes for bgpu2_replay should be raised with the wrapper limit (about 35).

Verdict on code_r01: FAIL.
CODE: FAIL

DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | N, C or R on both losses means one item

DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error, and whether it is the part BGPRIOR.u1 names on cross-entropy
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | N, C or R on both losses means one item
