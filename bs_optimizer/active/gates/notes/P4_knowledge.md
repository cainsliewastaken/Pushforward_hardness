# Knowledge admin gate: P4, the information gap against a perfect K-step memory (`held/active_admin/proposals/P4_memory_horizon.md`, rev 1), 2026-11-29
Calibration: PASS this session.

**R-H0b: not measured.** No fact measures the decrease of a transported K-batch mean. P2 gives the two ends: SOAP's EMA m (corner a) and $g_D$ (corner b) [F20]. F4 gives only m's error energy.
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "The 1024-sequence gradient uses 32× the data, so it is not what memory gives."

**Numbers checked against F20 and `bso_A1s3_r1`:** θ_150 a 0.00188, b 0.06896 (edge); θ_500 a 0.00098, b 0.01709. All match. F8's quote is verbatim.

**Row items:**
- **R-H2 PASS.** The region is labelled as the root-test estimate, and the edge flag is reported per corner.
- **R-H11 PASS.** Labelled 1 seed, 2 states, CE, preliminary.
- **R-H12 PASS** once the citations below are fixed. The fact goes to `knowledge/inbox/`, which is right: it is a fact about SOAP's memory.
- **R-H14 PASS.**
- **R-S1 PASS.**
- **R-S2 PASS.** I_K is named a stand-in (equal weights), and the decision does not rest on the ½.

**Required fixes:**
1. **Cite F20 by id.** QUOTE: "the P2 result (`bso_A1s3_r1`; 1 seed, 2 states, CE; preliminary; to go through the knowledge admin)". It is now merged as F20.
2. **Give F4's full label.** QUOTE: "F4 gives m's noise energy, 0.20 of the batch gradient's (one seed)". F4 is one state (CE, rate 0.02, step 105, an untuned rate) and session output only, with no saved log. Say so, and do not use it as a basis for predictions.
3. **Carry F20's flag.** At θ_500, the stage-3 and late-state code paths disagree on $L_D(\theta)$ (2.548147 vs 2.549817). I_K must be computed in the stage-3 path (`a1s3_split.py`) so that R(K) shares one denominator with F20's corners. State this.
4. **Pin the replay.** I_K uses SOAP's own past batches, replayed by the state code. The fact must pin the replayed pool (the indices or md5 of the K batches) and the state md5s (theta_500 abecb63c…, d_soap 76869d38…, as in F20).

R-H0b: NOT_MEASURED
ROW: PASS

---
## Rev 2 audit (2026-11-29, md5 47856bfc0aeb69f86d2d5456bb2c3b89)
A knowledge NUMBER AUDITOR checked the numbers and the R-H0b+ search (part-audit). 25 numbers match: F20 corner a, the KG2 flag values, the state md5s, F4's 0.20 with its label, the F8 quote and the cost arithmetic. My rev-1 fixes are applied.

**R-H0b: not measured.** No replayed or windowed K-batch mean appears in any log or inbox. Partly related, and to be cited (R-H0b+): F8 gives the two fresh-data ends of the curve at CE 50/150/300/500. These are soapP_b (one fresh batch) 1.9 / 14.8 / 5.1 / 4.0 and soapP_L (1024 fresh sequences) 6.1 / 70 / 21 / 29, at rate 0.02, one draw, as multiples of SOAP's own decrease. F4's ḡ is a mean of 32 fresh batches.
QUOTE FILE: knowledge/soap/FACTS.md
QUOTE: "| CE 150 | 14.8 | 70 | 108 | 93 | 13.6 / 10.7 / 7.3 | 107 |"

**ROW: PASS** (with required fixes)
1. **Cite F8's soapP_b and soapP_L columns** as the fresh-batch ends of the dec(K) curve: different rate, linearised cap, one draw.
2. **Fix the root-test time source.** "about 1.7 s each, F20" is not in F20's text; it comes from `bso_A1s3_r1/s150.log` and `s500.log` (1.63–1.75 s). Cite those.
3. **Source or recompute the "5e11 root test" flop figure.** It was not found in any source checked.
4. **Draw the sets under F20's TF32 setting** (off before the draws, as `a1s3_split.py` does), so that R(K) shares its denominator with F20 (KG2).

R-H0b: NOT_MEASURED
ROW: PASS
