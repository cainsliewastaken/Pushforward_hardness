# Closed-admin delta audit: A1-T-asym contract v2 (`proj/A1-T-asym_contract_v2.md`)

Role: closed admin (charter §7). I passed v1 (`calib/asym_v1_closed.md`) with notes NB1–NB3. I did not write v2. I ran no code and edited no file except this one.
Read: the v1→v2 diff (the change table, then the sections it names), `STATUS.json`.

```
VERDICT: PASS (no blocking items)
```

## My v1 notes

- **NB1 (OH6): applied.** Lookups line 442 says v2 covers only part 1 of OH6's settle conditions, and only one ingredient of it: $K_{\rm rt}$, the estimator and δ, at one state and one seed. It lists what OH6 still needs: the constrained solve, the owner's view, and 3 seeds × several states.
- **NB2 (infeasibility under H-lc): applied.**
  - T2(c) states H-lc as a hypothesis that no finite order can verify. It also says "This is not a certificate", and it gives a counter-case under which $\hat\rho_K$ underestimates $\rho$.
  - C2 is now a consistency check only.
  - D1 and D2 label infeasibility "outside R under H-lc (checked to order $K$)". 1b may use it only as a labelled hypothesis.
- **NB3 (θ_150 only): applied.** T3 (line 164), the §8 preamble (line 384), D1/D2 and §9 all state this. Results must be re-checked before use at any other state, seed or loss. §2.4 excludes the other states and MSE.

## New in v2

- **Not a repeat.** v2 makes these changes:
  - L2 is restated, with a new L2′ and the catalogue split into 2a/2b plus an $A=0$ row;
  - the rounding check now uses non-dyadic scales;
  - the provenance wrapper and manifests are tightened;
  - the higher-order expectations become scored blind predictions;
  - the Lemma E0 rename and the 11 vectors + 1 array.

  All of this is derivation or provenance mechanics on the saved 1a data. None of it touches `closed/` (C6, C8, SUMMARY) or an on-hold settle condition beyond OH6 part 1 as scoped. F2 is still cited as history only. D2′(ii) names a possible new theory task (Theorem 3.2 with exact source roots) only as an owner option. That is not OH6 work.
- **C6/C8:** published SOAP at 0.025 (F1c). No re-implementation, no derivative tuning. No conflict.
- **Stuck loop: none.** `STATUS.json` A1-T-asym is proposed, with no `history`. v2 is new content made in response to the v1 BLOCKs (theory, knowledge). D3 leads to a v3 with a delta audit only after the miss is explained (charter §6), and §5 runs under D3 only with the owner's approval. So no return is unchanged or automatic.

## Scores (my items)

R-H9, R-H14, R-H5, R-H1, R-H3, R-H4 and R-H11 all PASS. The evidence is as in v1, and v2 has strengthened it for R-H1, R-H3 and R-H11.
