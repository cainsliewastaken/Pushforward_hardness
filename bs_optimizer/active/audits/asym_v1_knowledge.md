# Knowledge-admin audit: A1-T-asym, contract v1 (`calib/proj/A1-T-asym_contract_v1.md`)

Auditor role: knowledge admin (charter §7). I did not write the contract. No runs, no edits except this file.

Read:
- the contract and `active/A1-T-asym.md`;
- the merged F10 and F12 (`bso_struct/knowledge/soap/FACTS.md`, the same as the proj copy);
- the pilot `results.json` (manifest, records);
- `bench/rootR.py` (md5 2b5086e0…, the pilot's; it has `radius_from_norms`, line 20);
- `bench/run_a1s1a.sh` (md5 68bfb046…, the pilot's).

VERDICT: BLOCK (R-H12: fixes A and B; R-S2: fix C). Each fix is small.

## Facts used: are they used correctly?

- **The ρ̂ ratios (24→32) are right.**
  - These follow from F10 and F12: 0.956 = 2.4465/2.5602; 0.936 = 2.4514/2.6182; 0.907 = 0.9184/1.0125; 1.0006 = 0.8394/0.8389.
  - The three check-1 ratios (0.970, 0.983, 0.963) are **not in any merged fact**: F12 gives only the range ρ̂ 0.20–0.21. They are in the pilot's `results.json` (records `run_*_chk1`) and the theory after-table. Cite `results.json` for them (impr. 1).
- **"tanh1, tanh0, smx1 within a factor 1.6 [F10]" is right** (0.396/0.247 on D).
- **F2 is used as history only** ("not comparable"), which is right.
- **The "12 saved norm vectors" (task file) are, by the manifest, 11 norm vectors plus 1 full array:**
  - 8 of length 33: d_soap D and F, start_zero, start_lbmin, start_pcg2, and 3 check-1 points;
  - 3 of length 25: the check-1 points.

  The contract's "7 points" leave out start_zero without saying so. Its norms beyond order 0 vanish and ρ̂ = ∞ (impr. 2).

## Traceability of what it will produce

**Inputs.** All 12 `coeffs/` files have md5s in the pilot `results.json` `manifest`, and C0 checks them. But `results.json` itself has no recorded md5. Fix A pins it.

**The check run (C0–C3, and C4) has no provenance (fix A).**
- The §6 command runs `a1tasym_check.py` inside Shifter through `runq.sh`, with output only to `check.log`.
- `git` is not available inside the image, so the script cannot record the commit or the clean tree.
- Nothing records the md5 of `a1tasym_check.py`, `rootR.py` or `results.json`. Only the predictions file's md5 is promised (§2.4).
- The per-point case assignments, the C1–C3 verdicts, and $K_{\rm rt}$, $\delta$ for 1b all enter `active/` and depend on these files. So R-H12 is not met.

**The §5 run is only "the same pattern as `run_a1s1a.sh`" (fix B).** The pattern exists (md5 68bfb046…), but it is not pinned. It covers:
- host, GPU, image and the Y* env;
- an abort on a dirty tree, and an abort unless the node's check_repro log shows end/floor 1.3642;
- START/END blocks, an import subset check, and no reuse of an output directory.

Two items are missing for §5:
- **Inputs are not md5-checked.** θ and the directions are read from the pilot's `tensors/`, and their md5s are in the pilot manifest. Check (i) is a functional reproduction check, which is good, but it does not replace the md5 standard (V4-A).
- **The outputs need a manifest:** the new norm vectors, plus the per-(sequence, position) norms for 34 / 68 MB.

The SOAP fact this produces ($\hat\rho$ of $d_{\rm SOAP}$ to order 128) enters `knowledge/`, so it needs both.

## What knowledge/ says about the root test's stability, and what this adds

- **knowledge/ now:**
  - F10: the 24→32 change is −4.4% on D and −6.4% on F, larger than an isolated branch point gives, and it depends on the direction. It is open as A1-T-asym.
  - F12: lbmin is undetermined (9.3%); pcg2 is outside and stable.
  - F2: only order 8.
  - Nothing says whether $\hat\rho$ is biased high or low, or how large the bias is.
- **What this adds, if it passes:**
  - F-est: the envelope selects $n_{k-7}$ for decaying sequences, so the fit uses pre-asymptotic orders.
  - A signed bias bound (T2(c)): $\hat\rho_K\ge\rho$ under convexity. If it holds, F12's pcg2 "outside" becomes a certified statement, and lbmin's "undetermined" can be decided.
  - $K_{\rm rt}$ and $\delta$ as stated parameters.
  - A higher-order SOAP fact.
- **Effect on existing facts:** each would get a note, not a change. F10's "inside R" (ρ̂ ≈ 2.45) is not at risk from a bias of a few %.

## Rubric

- **R-H11 Seeds and states: PASS.**
  - Every measurement is labelled 1 seed, 1 state, preliminary.
  - The SOAP fact is routed to `knowledge/inbox/` with that label (§8).
  - Predictions are labelled as expectations.
  - The $K_{\rm rt}$ and $\delta$ that 1b inherits come from one state. 1b must carry that label (impr. 3).
- **R-H12 Traceability: FAIL.** See fixes A and B.
- **R-H14 No stuck loops: PASS.** STATUS has A1-T-asym "proposed", with no moves. It is a new task, not a repeat. The overlap with A1-T-rootlin goes through `theory/inbox/`, with no takeover.
- **R-S1 Vocabulary: PASS.** None of "mode", "curvature" or "gain" appears.
- **R-S2 Scope of claims: FAIL (minor).** D1 says infeasibility "is certified by $\hat\rho_K<1$ at any $K$ … at points whose C2 profile is H-lc". T2(c) needs $\log n_k$ convex on $[\cdot,\infty)$. C2 tests convexity only up to order 32 (or 128 in §5). So the certificate is conditional on H-lc beyond the measured orders. Everything else is scoped well:
  - G′ is not assumed;
  - BEST_STEP §8 is kept;
  - the 3–5% acceptance-gap claim is tied to "an isolated −1/2 point";
  - R is not questioned.

## Required fixes

A. **Provenance for the check run.**
- Run `a1tasym_check.py` through a small wrapper outside the image (as `run_a1s1a.sh` does, with abort on a dirty tree and START/END blocks). The wrapper records the commit, the clean `bs_optimizer/`, and the md5 of `a1tasym_check.py`, `rootR.py`, every imported bench file and the predictions file. It also requires the predictions file to be committed at that commit.
- The script logs the md5 of the pilot `results.json`, and the contract pins it now.
- C0 also checks the full array `d_soap_D_K32_full.npy` (manifest md5 4e19aff1…) if C4 runs.

B. **Pin §5's provenance.**
- `run_a1tasym_hi.sh` follows `run_a1s1a.sh` md5 68bfb046…: the host/GPU/image/env lines, the dirty-tree and check_repro (1.3642) aborts, START/END and the import subset check.
- Before use, it checks the md5 of every pilot `tensors/` input against the pilot manifest.
- It writes a `results.json` with a manifest of its outputs.

C. **Scope D1's certificate.** Write: "Infeasibility is certified by $\hat\rho_K<1$ **under H-lc**. H-lc is checked by C2 up to the measured order and assumed beyond it."

## Improvements (not blocking)

1. Cite the pilot `results.json` for the check-1 ratios, which are not in F12.
2. Say that the 7 points leave out start_zero (ρ̂ = ∞, $n_k=0$ for $k\ge1$). Correct "12 saved norm vectors" to 11 norm vectors plus 1 full array.
3. Label the $K_{\rm rt}$ and $\delta$ handed to 1b "from one state (θ_150, seed 5), preliminary".
4. Rename "Finding F-est". The F-prefix reads like a knowledge fact id (F1–F13); use "Lemma E0", for example.
