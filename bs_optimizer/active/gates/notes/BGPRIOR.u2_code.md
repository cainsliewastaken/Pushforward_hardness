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

## code review of held/BGPRIOR.u2/code_r02 (diff md5 ff6d5986b58987f2e03ed115ab0a02ec), contract cdbc12613fcd44261888fa627ec9aae6, job 20261214-114334_BGPRIOR.u2_code_review_6adc

### RULINGS (BEST_STEP, as quoted in the contract; obeyed by the code?)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." No step and no statement about R in the code; G_F and Q are labelled an order-1 truncation and rho^_32 an ESTIMATE. Obeyed.
- "Anything about more than one step or about the final loss." One previous step is read at each of two saved states. Obeyed.

### Files
bgpu2_read.py 53897928 (byte-identical to r01), run_bgpu2.sh 1e751859. The only change from r01 is line 84, the replay's inner limit 20m -> 50m. CONMD5 = the contract's md5 at HEAD. Today's md5 of soap.py, mse_s5_a1.json, BESTGAIN states k100 and k300 and align_mse/summary.json equal the pins; the two state md5s equal DF97's state_md5 (tags a1_k100, a1_k300).

### Theory-to-code trace (R-H1, R-H1b)
Read again on the staged files: per_seq_mse (mean over positions of (z - y).dz and dz1.dz2, summed over outputs); S, H0, Q, H0x, Qx, N, C, R, K from the imported read_state with that per_seq; alpha and a = -G~^+ m^- as in DF97; the checks of the contract's Verification with its tolerances, a failure exiting 8 before any table line; the reading rule X/S > 1/2 over N, C, R, K; the four PREDICT keys. All agree with the contract. The non-smoke branch was not run by the smoke; checked by reading.

### Finding (must): the replay is still killed at 30 min
The r01 finding is not fixed in effect. swarm_run.py L140 gives the whole wrapper a limit of 1.5 x the stated minutes, and the signed run record states 20 for bgpu2_replay (contract L78 "about 10 min, 20 allowed"): 1800 s, after which run_task.py kills the process group. The wrapper's 50m never applies. The same replay took 1497 s under BESTGAIN (states_mse_wrap/save.log, "RUN steps 300"); the CE arm a1 replay under BGPRIOR.u1 on login13, the present GPU node, took 728 s against 412 s under BESTGAIN (1.77 x), which would put this one near 2650 s. login13's GPU read 100 % utilisation and 37233 of 40960 MiB used at this review. States are written only at the end (bestgain_save.py L299-L309), so a kill leaves no state, the plan stops and the rerun needs a revised contract with a new label.
No file of the code job can change this. The fix is the theory author's: state 40 min for bgpu2_replay (limit 3600 s, above the wrapper's 3000 s, still class (a)) in the run record and contract L78; the next code round then changes only CONMD5 (run_bgpu2.sh L2 and L21).

### Wrapper
As at r01: refusals precede writes; read refuses unless the replay's provenance ends BGPU2 OK with the current bestgain_save.py and oh1.py; INVESTIGATE and NONFINITE give exit 8.

Verdict on code_r02: FAIL.
CODE: FAIL

DECISION: which part of the previous step's scale the next design item on the carried prior changes on squared error
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u2.md | N, C or R on both losses means one item
