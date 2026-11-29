# Knowledge admin gate: OH1-r3 contract rev 6 / 6.1 (`$SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md`, md5 135e73b2cca29a8f657ee5e2f3f23b9a; CHANGES 27–37), 2026-11-29
Calibration: PASS this session. History of earlier revisions: `$SCRATCH/hn_logs/held/knowledge_admin/gate_oh1_v3.md`.

QUOTE FILE: held/oh1/v3/CONTRACT.md
QUOTE: "**Tuned Adam at SOAP's flops (a reference point, not a bar):** CE seed 5 = 1.3396 at rate 0.02 [AF4]; the rate sweep is [AF3]."
QUOTE FILE: knowledge/adam/FACTS.md
QUOTE: "| CE | **0.02** | 1.3396 / 1.3026 / 1.3252 | **1.3225** | 0.025, 1.3419 | **−0.0194 (0.0028)** | 3/3 |"

**R-H0b, partly measured.** The v2 const arms are measured on CE at 3 seeds (active/inbox OH1 v2 results file, logs `bso_OH1_v2_ce`, `_ce_s6_r3`, `_ce_s7_r3`) and are cited, not rerun. Not measured: pi1 with xsep, any v3 arm at 600 steps, and the noise twins (arms 7 and 8).

**Row items:**
- **R-H2 PASS.** The stage-2 claim is scoped to d_(1), inside the root-test estimate of R [F19]. The order-1 error at SOAP's own step, 3.21e-4 [F19], sits beside SOAP's own decrease, 3.2356e-4 [F18]. No arm uses R.
- **R-H11 PASS.**
  - The seed count n is set by a measured noise step (σ_r rule).
  - Every result is labelled "conditional on SOAP's memory constants (underived; DESIGN §1 item 3 open)", interim and not finalized; arm 4 is also conditional on etol and nback.
  - "At SOAP's flops" is labelled a stand-in.
- **R-H12 PASS.**
  - The contract is pinned (path plus YCONMD5) and the scoped clean-tree check is restored.
  - Cited facts carry ids: F1c, AF3, AF4, F18, F19.
  - Results go to `active/inbox/`, as for our own design (charter §6).
  - Data per step is listed beside the flops: 1.25–2× SOAP's sequences.
- **R-H14 PASS.** The contract has changed with each revision.
- **R-S1 PASS.**
- **R-S2 PASS.** It states there is no bar, and SOAP (1.3604 mean end; 1.3595 interpolated) and Adam (1.3396 [AF4]) are reference points.

**Non-blocking (fix when the fact is written):**
- The fact text at line 139 still says "3 decision arms and 3 control arms". It should also cover noise-twin arms 7 and 8, if they are reported, and give the sequences per step in the fact itself.
- The step-1 flop mismatch with the theory admin's note (8.3e12 vs about 2e12) is the active and theory admins' to settle; it is not a knowledge item.

R-H0b: PARTLY_MEASURED
ROW: PASS

Confirmed 2026-11-29 against rev 6.3.1, CONTRACT.md md5 4de83f9c62304830a4e2fa91e042bb4e (md5 re-checked). CHANGES 41–48 touch no knowledge item, and the F18, F19, AF4, _r3 and active/inbox citations are unchanged.
R-H0b: PARTLY_MEASURED
ROW: PASS
