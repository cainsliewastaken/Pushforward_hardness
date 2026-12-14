# BGPRIOR.u1: theory note (scoring)

DECISION: what made the sign of α (DF82): the previous step's scale (slope estimate, curvature estimate, order) or the direction G̃⁺m⁻ having moved away from the previous step
QUOTE: bs_optimizer/theory/inbox/BGPRIOR.u1.md | Both replays print REPLAY OK and SAVE OK.

## bgpu1_replay (scored 2026-12-14)

SCORED: bgpu1_replay | contract theory/inbox/BGPRIOR.u1.md, Verification: both replays print REPLAY OK and SAVE OK; the four PREDICT lines all name bgpu1_read, none this label | exit 0; REPLAY OK twice (worst relative difference: held-out 0, per-step eta/eta*/rho 1.08e-15 and 8.72e-16), SAVE OK 6 and 4 states, BGPU1 OK, PROVENANCE UNCHANGED; logged capped 0 at all five previous steps (a1 k=59, 99, 299; a2 k=59, 99) ($SCRATCH/hn_logs/node/bgpu1_replay.log L30-L38, L57-L68, md5 ea4786ead2893e6341e02734ec0cd31e) | held | 1 seed (5), CE, preliminary; nothing of BGPU1_STATE_MAX, ALPHA_REPRO_MAX, LINKED_N or SIGN_N is read here: they wait for bgpu1_read

## bgpu1_read (scored 2026-12-14)

Log: $SCRATCH/hn_logs/node/bgpu1_read.log (md5 bc84117c74f22b0e4eb067398cb5934f), exit 0, BGPU1 READ OK, all CHECK lines yes. 1 seed (5), CE, preliminary.

SCORED: bgpu1_read | BGPU1_STATE_MAX in [0, 1e-6] | 0 (L18) | held
SCORED: bgpu1_read | BGPU1_ALPHA_REPRO_MAX in [0, 1e-3] | 0 (L19) | held
SCORED: bgpu1_read | BGPU1_LINKED_N in [3, 5] | 5 (L35) | held
SCORED: bgpu1_read | BGPU1_SIGN_N in [4, 5] | 5 (L36) | held
SCORED: bgpu1_read | contract, Predictions (judgement): carrier at the linked states with alpha < 0 is N or C (60%), several (25%), R (15%) | N at all four (a1 k = 60, 100, 300; a2 k = 100; L22, L25, L28, L34) | held | arm 2's k = 60 (alpha > 0, not covered by this line) is linked and carried by R (L31)

Reading (per the contract's rule): at the five states the sign of alpha is the sign of the previous step's end slope on F (alpha = -cS to |grad L_F . a_perp| <= 4.7e-5; c = (1 - eta)/eta). The four uphill states went past F's line minimum mainly through N (the slope read on 32 xsep sequences); arm 2's k = 60 stopped short mainly through R (order above 1). No statement of theory/THEORY.md is contradicted.
