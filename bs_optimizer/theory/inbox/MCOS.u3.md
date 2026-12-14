# MCOS.u3: why F4 reads m − ḡ along ḡ at "−1% to −8%" and MCOS reads −0.98

Drafted by the theory expert's dispatcher fork (job 20261214-055334_MCOS.u3_draft_5d77). Opened by `bs_optimizer/records/facts/mcos_ce.json`, difference 3. Read from code and saved output: no run, no new code. Unaudited.

Labels: F4 is 1 seed, one state (CE, rate 0.02, step 105), no saved log. DF81 is 1 seed (5), CE, published SOAP's trajectory (rate 0.025), preliminary. Published SOAP is where the states come from; it is not a bar. Nothing here is about a step, the cap or R.

## Decision (R-H00)
Next decision: whether F4's along-ḡ figure stays on record as a percentage of |ḡ| (and so as evidence that SOAP's first moment lags ḡ by only a few percent at step 105), or is corrected.
Precision: yes or no, is the number F4 quotes a fraction of |ḡ|.
Effort: small (reading one line of code; no run).
Result: **corrected.** The script prints the component in gradient units, not as a fraction of |ḡ|.

## Needed? (R-H0a–c)
R-H0a theory: not_answered. No statement in THEORY.md concerns this measurement.
R-H0b knowledge: partly. The two readings and their disagreement are recorded as unexplained (bs_optimizer/knowledge/facts/DF81.md:35, bs_optimizer/knowledge/facts/F4.md:6, bs_optimizer/knowledge/facts/F22.md:12). No record reads F4's script.
R-H0c closed: not_tried. A6, which would have re-measured F2–F9, closed without a re-measurement (bs_optimizer/closed/INDEX.md:25).

## What the script computes
`bench/xmodel.py` (md5 e26d0094), line 121:

    bias = ((m - gL) * gL).sum() / max((gL**2).sum() ** 0.5, 1e-30)

that is $p_t=(m_t-\bar g_t)\cdot\bar g_t/|\bar g_t|$ per tensor $t$, **divided by $|\bar g_t|$ once**. It has the units of the gradient. It is printed with `%+.2g` (line 156) with no percent sign and no second division. The fraction of $|\bar g_t|$ is $p_t/|\bar g_t|$, and $|\bar g_t|$ is not printed. The error ratio on the same line, $|m-\bar g|^2/|\hat g-\bar g|^2$, is a ratio and is what F4 says it is.

So "−1% to −8% of $|\bar g|$" is the printed range −0.01 to −0.08, an absolute number, read as a percentage. The relative size per tensor cannot be recovered from F4.

**What this rests on.** The kept file is the one after a label rename; F4 states the run used the file before it, and that version was not kept. The reading assumes the rename did not touch line 121.

## Check against DF81 (arithmetic on saved numbers; not a proof)
- At $k=105$ (rate 0.025), $|\bar g|=0.175$ and the total component is $(a-1)|\bar g|=-0.978\times0.175=-0.171$ in gradient units (`results.json`, md5 cf4f5dce).
- The bench model has 20 tensors. Per-tensor components with root-mean-square 0.038 combine to 0.171 when $m$ holds almost none of $\bar g$ in each tensor, and 0.038 lies inside 0.01–0.08. So the absolute reading of F4 is compatible in size with DF81.
- The percentage reading is not compatible with DF81 as a like-for-like number [exact]: if $(m_t-\bar g_t)\cdot\bar g_t\ge-0.08\,|\bar g_t|^2$ in every tensor, the sum gives $(m-\bar g)\cdot\bar g\ge-0.08\,|\bar g|^2$, against $-0.98\,|\bar g|^2$. It would need $m$ to hold at least 92% of $\bar g$ at rate 0.02 and 2% at rate 0.025.
- F4's rate, state and $\bar g$ sample (1024 sequences) differ from DF81's, and F4's own $|\bar g|$ is not saved. So this does not give F4's relative component, and does not say the two runs agree on it.

## Answer
The disagreement is a unit error in F4's text, not a measured difference between the runs: F4 holds no number for the component as a fraction of $|\bar g|$. Rate, sample size and per-tensor reading (the three candidates DF81 names) are not needed to account for the printed gap. F4's error ratio 0.20 is unaffected.

## For knowledge (when this note is signed)
- `knowledge/facts/F4.md`: replace "−1% to −8% of $|\bar g|$ per tensor (staleness)" by "−0.01 to −0.08 per tensor in gradient units (`bench/xmodel.py` line 121; $|\bar g_t|$ not saved, so no fraction)"; drop the DF81 disagreement note or mark it resolved by this.
- The same figure in `knowledge/soap/SUMMARY.md` line 44 and line 67, `knowledge/SUMMARY.md` line 123 (third clause), `knowledge/facts/F22.md` line 12 and `knowledge/facts/DF81.md` line 35 is corrected with it.

No statement of THEORY.md changes.

## Done means
This note is signed; MCOS.u3 closes as decided from the saved code and output. No prediction is owed (no run).

Revive: a signed contract needs SOAP's along-ḡ error at rate 0.02, step 105, as a number. Then one replay with `mcos.py`'s estimators at that rate; it is not run now, since no task reads it.

## Lookups
Facts: F4, F22, DF81 (preliminary). Code read: `bench/xmodel.py`. Output read: `$SCRATCH/hn_logs/bso_MCOS/ce/results.json`. A search of `$SCRATCH/hn_logs` top-level and `node/` logs found no saved `xmodel.py` output. Movement history: first task on this difference.
