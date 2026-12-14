# BGPRIOR.u1: theory note (scoring)

DECISION: what made the sign of α (DF82): the previous step's scale (slope estimate, curvature estimate, order) or the direction G̃⁺m⁻ having moved away from the previous step
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | Both replays print REPLAY OK and SAVE OK.

## bgpu1_replay (scored 2026-12-14)

SCORED: bgpu1_replay | contract theory/inbox/BGPRIOR.u1.md, Verification: both replays print REPLAY OK and SAVE OK; the four PREDICT lines all name bgpu1_read, none this label | exit 0; REPLAY OK twice (worst relative difference: held-out 0, per-step eta/eta*/rho 1.08e-15 and 8.72e-16), SAVE OK 6 and 4 states, BGPU1 OK, PROVENANCE UNCHANGED; logged capped 0 at all five previous steps (a1 k=59, 99, 299; a2 k=59, 99) ($SCRATCH/hn_logs/node/bgpu1_replay.log L30-L38, L57-L68, md5 ea4786ead2893e6341e02734ec0cd31e) | held | 1 seed (5), CE, preliminary; nothing of BGPU1_STATE_MAX, ALPHA_REPRO_MAX, LINKED_N or SIGN_N is read here: they wait for bgpu1_read
