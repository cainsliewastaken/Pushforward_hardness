# Code audit note: P1 (MSE scale vs cap), revision 2 (arm 2 removed), 2026-11-29
Auditor: code auditor, fresh instance code_auditor2 (not the author). Calibration: CAL33 blind, MATCH (held/code_auditor2/calibration.md).
Full audit: $SCRATCH/hn_logs/held/P1/CODE_AUDIT.md (md5 cac3d610dd840556de69e5638ec73b99).
Code audited: held/P1/run_oh1.sh 3e11c9e78559dacaa256f3fc3de7c4a9, held/P1/check_p1_repro.sh fef0c0735ea4a0a17af79dd351c468b8, bench/oh1.py 14479047485b9a949d81a3a9d996a0f4 (unchanged).
Contract checked: rev 6.2, md5 80e0284b0df8aad376085a1556e1f965. It still lists arm 2; the revision that drops it is pending.
QUOTE FILE: bs_optimizer/active/inbox/2026-11-29_1434_active-admin_P1-mse-scale-vs-cap.md
QUOTE: `lean=1` is claimed exact (E1/E2), and `jsub=32` equals B. So arm 1 differs from v2 arm 1 only in `edge=none` (no root test, no cap).
QUOTE FILE: $SCRATCH/hn_logs/held/P1/run_oh1.sh
QUOTE: X='"eta":"jvp","xfit":1,"lean":1,"jsub":32'
- F1 (blocking, R-H1): the quoted premise fails.
  - lean's E2 transport differs from the full path by 2.4e-4 relative at k=3 (κ(λ)·eps, not float eps).
  - With edge=none and no cap at all, lean=1 vs lean=0 differ by 8.4e-3 in held loss at k=20, and η differs by O(1) from k=13 (CPU, seed 5; held/code_auditor2/{e2check,lean_nocap}.py). TESTED.md's "amplified through the cap" is wrong.
  - So the 1e-6 20-step check (PCHK lean=1) will fail on GPU, and arm 1 carries an unstated perturbation against v2.
  - Fix: lean=0 in arm 1 and PCHK (bitwise v2 on CPU, worker T4), with the contract text and F/step updated; or the admins replace the tolerance with a measured run-noise bound.
- Estimators (13 listed in CODE_AUDIT.md): the λ reading, uᵀGu (MSE), O4 η*, GN transport and published SOAP agree with their definitions or named truncations.
  - Stand-ins held equal across the compared arms: gain=const β₁, the inherited pi1 λ averaging (bias underived), the raw xfit numerator.
  - Non-blocking labels: E2 for arm 1; lamavg=pi1.
- v3 path unchanged: PASS (base = HEAD, label byte-identical, guarded lines, harness IDENTICAL).
- Repro design run_oh1(arm, 20, make_pool(600)): PASS. It is correct and needed, because make_pool(20) changes y.
# Delta: revision 3 (run_oh1.sh 82d40aaef0d6cd06aad3c7aede94caae, check_p1_repro.sh 3342504eea0a18cb639f471d34139061); CODE_AUDIT.md md5 now 600be4dd81a2a571ce322ab9bec2c508
QUOTE FILE: $SCRATCH/hn_logs/held/P1/run_oh1.sh
QUOTE: X='"eta":"jvp","xfit":1,"lean":0,"jsub":32'
- F1 fixed. On CPU, PCHK and arm 1 are BITWISE equal to v2 arm 1's keys (arm 1 with edge none), checked by held/code_auditor2/rev3.py.
- The E2 and lamavg=pi1 labels are in SUMLBL. The v1/v2/v3 paths are unchanged.
- At commit: re-pin YCONMD5 and the "rev 6.2" text to the contract's rev 7.1 (on disk it is still 80e0284b…).
CODE: PASS
