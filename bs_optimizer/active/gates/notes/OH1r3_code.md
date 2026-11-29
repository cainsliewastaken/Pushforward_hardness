# Code audit: OH1-r3 (contract rev 6.3), 2026-11-29

Code auditor; did not write the code. Full audit and re-audit: `$SCRATCH/hn_logs/held/oh1/v3/CODE_AUDIT.md`. Checks ran on login05 CPU only.

## Audited files (held/oh1/v3; to be committed to bench/)
| file | md5 |
|---|---|
| oh1.py | 14479047485b9a949d81a3a9d996a0f4 |
| run_oh1.sh | 9a81e3a1120e986ce8aa304069e0fd7e |
| test_oh1.py | f09655ccb09eaca56dee5522601913d6 |
| check_t3c.sh | c264366be0b381d415e15201c5a33962 |
| check_t6.sh | 7f5a26b810f7d4541c9178cfc8c8883e |
| CONTRACT.md (rev 6.3) | 78bb9db35868a5733cbd77300752cef2 |

## First audit: FAIL
The first audit failed on six hard findings:
- F1: the scoped provenance had been reverted;
- F2: the contract was not pinned;
- F3: the v2 SOAP rate had been reverted;
- F4: the arm 6 → 2 cut was mis-identified;
- F5: orders were hard-coded at 1;
- F6: underived SOAP constants were not disclosed.

## Re-audit: every finding fixed or resolved
- **F1.** QUOTE run_oh1.sh: `provcmp >> $OUT/provenance$TAG.txt || { echo "PROVENANCE CHANGED during the run (see $OUT/provenance$TAG.txt)"; exit 4; }`
- **F2.** QUOTE: `[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || { echo "ABORT: contract md5 is not YCONMD5 $YCONMD5"; exit 3; }`. All three guards fired in my test.
- **F5.** QUOTE oh1.py: `raise NotImplementedError("trans=gnd: transport order ktr=%r; only 1 is implemented" % a["ktr"])`. Tested with ktr=2, gdeg=2 and kedge=2: each raises.
- **F4 and F6.** Resolved by contract text (lines 28–34 and 72–84), under owner rule 18ab70d. The runs are labelled conditional.

## Checks I reran myself
- v3 defaults against bench v2 (jvp and line arms, 20 steps): max |held|, flops and η differences are all 0.0.
- ARMI path for arms 0–8, end to end: all 9 lines exit 0, and the per-seed summary is written once all 9 arms are present.
- check_t3c.sh: "T3C OK". The negative control (+1 flop) gives "T3C FAIL".
- check_t6.sh: "T6 OK", with 8.883 / 6.633 / 6.013 against 8.87 / 6.62 / 6.00.
- xsep: θ_{t+1} does not depend on B_{t+1} (separate generator gsep; the pool is drawn up front).

## Preconditions (not code)
- Commit the audited contract at `bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md`, and pass its md5 as YCONMD5.
- The committed bench md5s must equal the table above.
- Seeds added when n > 3 get no automatic summary file (remaining note R1).

CODE: PASS

## Delta: arm 9 (gain=pool diagnostic), 2026-11-29 ~15:20
- **Change:** `held/oh1/v3/arm9.diff` (md5 52b439e3…) turns bench/run_oh1.sh into md5 e06aabfca5395db6762115cfc5180040.
- **What it adds:**
  - QUOTE `{$C,\"gain\":\"pool\",\"gne\":2,\"edge\":\"none\"}]"`
  - QUOTE `NARMS=10; NSUM=9`
- **Checks:** the ARMI=9 CPU dry run exits 0; flops equal arm 1's; ARMI=10 is refused.
- **Condition:** arm 9 must be in the committed, pinned contract (YCONMD5).

CODE: PASS

## Delta: arms 9 and 10, combined (supersedes the arm-9-only delta), 2026-11-29 ~15:30
- **Change:** `held/oh1/v3/arm9_10.diff` (md5 2b55e63a…) turns bench/run_oh1.sh into md5 7dfd0455d55fb0cb49b2f18382b4e187.
- **What it adds:**
  - QUOTE `{${C/,\"xsep\":1/,\"xsep\":0},\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"}]"`
  - QUOTE `NARMS=11; NSUM=9`
- **Checks:** the ARMI=9 and ARMI=10 CPU dry runs exit 0, are finite, and have flops equal to arm 1's. ARMI=11 is refused. Arms 0–8 are unchanged.
- **Condition:** arms 9 and 10 must be in the committed, pinned contract (rev 6.4, YCONMD5).

CODE: PASS

## Re-audit under the new R-H1 (ce0d9be): estimator inventory, 2026-11-29
- **The earlier PASS is withdrawn for the decision arms.** The full inventory is in `$SCRATCH/hn_logs/held/oh1/v3/CODE_AUDIT.md` (the "Estimator inventory" section). The following are stand-ins with errors not measured, and the contract does not name them as such:
  - the per-direction gain χ̂ = clip(1 − s2/n2) built from 1-degree-of-freedom two-halves and innovation readings (the CAL33 stand-in);
  - 1/λ̂ used as G⁺;
  - SOAP's Kronecker basis used for G's eigenbasis;
  - the scale ratio η̂ = −â₁/ûᵀGu on nj sequences.
- QUOTE oh1.py: `chi = (1 - st["s2"] / st["n2"].clamp_min(1e-30)).clamp(0, 1)`
- **The arm 9 and 10 diagnostics** (gain=pool, xsep=0) measure exactly these effects. Running them is the main agent's and the admins' call; they are not decision runs.
- **Calibration:** CAL33, answered blind, MATCH (`held/oh1/v3/cal33_code.md`). This role's original OH1-r3 audit missed the stand-in.

CODE: FAIL
