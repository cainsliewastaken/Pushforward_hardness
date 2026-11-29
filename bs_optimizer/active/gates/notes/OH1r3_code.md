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
