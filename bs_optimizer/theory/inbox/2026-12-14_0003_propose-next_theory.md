# Theory proposal: discharge the §10 "not yet theory" debt (all of §10 except §10.2)

Proposer: theory dispatcher fork (propose_next job 20261214-000330_NONE_propose_next_23a1), 2026-12-14.
Unaudited. No run, no GPU.

## Gap
- `theory/THEORY.md` §10 holds ten records, each with `OWED: turn §10.x ... into a theory statement or drop it | theory | none`.
  `node/debt_check.py` lists them for theory with no follow-up (`$SCRATCH/hn_logs/node/debt/DEBT_theory.txt`).
- §10.2 is in hand: the S4 statement (§5.14) and its check are in
  `theory/inbox/2026-12-14_0106_propose-next_theory.md`; its merge removes §10.2. No theory job covers §10.1 or §10.3–§10.10.
- §10 is about 26 kB of the 167 kB of THEORY.md, which every theory expert reads again on each update.

## Value
- CHARTER §10: debt is removed once detected. The next design choice does not depend on this, so it ranks behind the
  S4 merge and any audit or scoring job.
- Effort: small. One sorting note, one separate check, one merge.

## Needed? (R-H0)
- R-H0a: nothing to derive for the records; theory/ already holds the statements they cite.
- R-H0b: §10.9 and §10.10 are accounts of facts already in knowledge/.
- R-H0c: no earlier attempt to discharge these lines was found.

## What the follow-up does
One row per section: **statement** (name it, with proof), **drop** (text stays in git; cite the commit), or **move**
(say where). Starting view, for the fork to check against each section's text:

| section | content | starting view |
|---|---|---|
| 10.1 | SOAP settings and their replacing statements | drop after checking every row's statement exists; warmup stays [open] in §9 |
| 10.3 | pooled predictable gain as a design | the exact claims are Theorems 4.1–4.9; drop the design prose, keep any claim not stated there |
| 10.4 | applications of the best step, not derived | drop the list; a proposal derives one when a decision needs it |
| 10.5 | prior work | drop |
| 10.6 | owner question Q4 (order-1 direction) | do not drop silently: route as an owner question or record it closed with the ruling that closed it |
| 10.7 | implementation choices in `bench/bso.py` | move to knowledge/setup/; keep in §2 or §6 what theory statements cite |
| 10.8 | design-scout predictions and costs | drop; costs are superseded by §5.11b |
| 10.9 | MSEgap arm A record | drop; a fact record |
| 10.10 | accounts of measured results | drop the accounts; keep item 3's scope sentence that §6.1(4) cites |

Before the merge:
1. Repoint every citation of a removed section: THEORY.md L7, L336, L349, L472, L506, L585, L636, L712, L725, L736,
   L792, L853, L873 (lines at HEAD fff9e03), and knowledge/INDEX.md DF37 (by the knowledge role).
2. Coordinate with the §10.2 merge, which edits the same file: run after it.
3. A theory fork that did not write the table checks it, then sends the merge as outbound to `theory/THEORY.md`, with one
   `DONE:` line per discharged OWED line, using that line's exact "what".

PROPOSE: followup | NONE | discharge THEORY.md §10 OWED records (10.1, 10.3-10.10): statement, drop or move per section, citations repointed, after the S4 merge; separate theory check | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md

## Sorting note (theory fork, job 20261214-012115_NONE_followup_d007)

Unaudited. A theory fork that did not write it checks it before any merge. No run, no GPU. Citations are given by
the citing text, not by line number: the DERIV S4 merge edits the same file and shifts lines (at the time of writing
`theory/THEORY.md` as committed had no §5.14). §10.2 belongs to that merge and is not touched here.

### A. New statements (to be checked, then merged)

**Lemma 2.10 (sampled-output estimate of diag G; Kronecker basis)** [exact; second moments; place after §2.9].
1. At each of the n points draw ξ_i, independent across points and of nothing but θ, with E ξ_i = 0 and Cov ξ_i = H_ℓ(i)
   (squared error: any such draw with covariance I; cross-entropy: ξ_i = p_i − e_y with y drawn from the softmax p_i,
   so Cov = diag p_i − p_i p_iᵀ). The draw is a probe, not an assumption about the data. Let h = (1/n) Σ_i Ψ_iᵀ ξ_i.
   Then n E[h hᵀ] = G, so for a basis Q fixed before the draw, n E[(Qᵀh)_k²] = (QᵀGQ)_kk.
2. For a weight matrix of size a×b with its diagonal block G_W = A⊗B (A: a×a, B: b×b): with H the a×b block of h,
   n E[H Hᵀ] = tr(B) A and n E[Hᵀ H] = tr(A) B. So when tr A, tr B > 0 the eigenvectors of the two second-moment
   factors give a product basis that diagonalises G_W. Gradients taken with the true labels do not have this second
   moment in general.
Proof. (1) Independence and mean zero remove the cross terms: E[h hᵀ] = (1/n²) Σ Ψ_iᵀ H_ℓ(i) Ψ_i = G/n.
(2) Partial traces of A⊗B; a product of eigenbases of A and B diagonalises A⊗B. ∎

**Lemma 4.5a (a diagonal state across a basis refresh)** [exact for the diagonal of a matrix diagonal in the old basis].
For a state s_ij held in the basis (Q_L^old, Q_R^old), the diagonal of the same operator in (Q_L^new, Q_R^new) is
(M_L∘M_L) s (M_R∘M_R), M_L = Q_L^new⊤ Q_L^old, M_R = Q_R^old⊤ Q_R^new (∘ entrywise). The off-diagonal parts are
dropped [truncation]. Proof. The new basis vector (k,l) has overlap (M_L)_ki (M_R)_jl with the old (i,j); the diagonal
entry is Σ_ij (M_L)_ki² s_ij (M_R)_jl². ∎

**Proposition 4.7a (the pooled window gain)** [truncation: first order in T^(-1/2) and in the drift; finite 4th moments;
steps uncorrelated at 4th order]. ĝ = 1 − Σ̄^ς / [Σ̄^ν (1+b)] over the past T steps, Σ^ν = Σ_q ν_q², Σ^ς = Σ_q ς̂_q².
1. At g ≈ 0, with directions uncorrelated at 4th order and diagonal S, b = 2/(T N_eff), N_eff = (tr S)²/tr S².
   Proof: the ratio's first-order bias is −(1/T) Σ_q S_q²[(k_q−1) − c_q]/(tr S)², and (k_q−1) − c_q = 2 at χ_q = 0
   (Theorem 4.4(2)); g = 0 with χ_q in [0,1] forces χ_q = 0 where S_q > 0.
2. Its variance is (1−g)² v_pool(g)/T, v_pool(g) = Var(Σ^ς/E Σ^ς − Σ^ν/tr S) (at g = 0 this is Proposition 4.7's v_pool).
3. With a drift ġ of the target: the bias is at most ε if T ≥ v_pool/ε² (clip part ≤ ε/2, Proposition 4.7) and
   T ≤ ε/|ġ| − 1 (lag part (T+1)|ġ|/2 ≤ ε/2; Theorem 4.4(1), (4)). The mean-square optimum of (1−g)² v_pool/T + (ġT/2)²
   is T = [2(1−g)² v_pool/ġ²]^(1/3). ∎

**Addition to Theorem 4.6** [exact]. For a predictable scalar g the effective weight of the pool is
E[g |ν|²]/E|ν|² = E[g tr S]/E tr S (condition on the past: E[|ν|² | past] = tr S).

### B. Disposition per section

| section | disposition | what goes where |
|---|---|---|
| 10.1 | statement (Lemma 2.10), drop the table | Gain: Th 3.3, L 3.4, Th 4.4, 4.6, 4.10. Transport: Th 3.2, L 3.5(2). Scale: Th 2.4, 2.6, Prop 5.12. Operator and ε: Th 2.1, 2.7, BS Th 5.6. Weight decay and clipping: §0, Th 6.1. Sampled-output estimate and Kronecker basis: Lemma 2.10. Add to §9 as [open]: a warmup rule; a learning-rate schedule outside Theorem 3.6's first case; a rule for the refresh interval; a rule for averaging the kernel estimate. |
| 10.3 | statement (Prop 4.7a, addition to 4.6), drop the rest | Other exact claims are Th 4.2, 4.4, 4.6, 4.8, Prop 4.3, 4.7, L 4.1(2). The "O(1/(T N_eff)²) after b" remainder is not carried: it needs more than 4th-order independence. Logging list: design, dropped. |
| 10.4 | move to §9 | One [open] line: "applications of the best step, none derived: the end kernel (BS Th 6.1, 8.4), the multiplier (8.2), the Laplace family (Th 5), the operator comparison (BS §7)". CHARTER.md cites "§10.4" twice as the place of this list: after the merge the coordinator repoints it to §9. |
| 10.5 | drop | Nothing cites it. |
| 10.6 | move to §9 | "[open] owner question Q4: is an order-1 direction, with order k only in the scale along it, acceptable for now?" It is already in the owner queue (item 199, open, not yet marked asked), so it is not dropped. |
| 10.7 | statement (Lemma 4.5a), move the rest | Float64: already in Th 2.6. 0.999 guard: one line in §6 ("a numerical guard on the estimate of ρ(u), not part of the theory's step"). Batch radius: one line in §6 ([exact for the exact r_u] a radius over a subset of the points is at least the radius over all of them; nothing is claimed for the root-test estimate). Pseudo-inverse rank rule, line-search grid, F21 scope numbers: knowledge/setup/ (knowledge role; F21 holds the numbers). |
| 10.8 | drop | Design guidance and facts; costs are superseded by §5.11b. |
| 10.9 | drop | Fact record; the numbers are in knowledge DF26. |
| 10.10 | drop | Accounts of facts in knowledge. Item 3's sentence already stands in Theorem 6.1(4); item 6's label rule in §1.8; item 5's null-space point in §2.8. |

### C. Citations to repoint in `theory/THEORY.md` (same merge)

| citing text | change |
|---|---|
| Corollary 4.5, "transport truncation at a refresh (§10.7)" | "(Lemma 4.5a)" |
| Theorem 4.8, "§10.3's primary recommendation does not use it" | "Proposition 4.7a does not use it" |
| Proposition 5.8a, "ν² and ς̂², §10.3" | "Theorem 4.4" |
| 5.11a table, "sampled-output backward (§10.1)" | "(Lemma 2.10)" |
| per-candidate totals, "(§10.3, Theorem 4.9's plug-in)" | "(Proposition 4.7a, Theorem 4.9's plug-in)" |
| Theorem 6.1(4), "; §10.10 item 3" | delete |
| §8(c)4, "the 0.999 guard, §10.7" | "§6" |
| §9, "raising it: Q4, §10.6" | "raising it: owner question Q4, below" |
| §9, "the per-step cause of the MSE gap (§10.9)" | "(knowledge DF26)" |
| any "§10.9" added by the S4 merge (§5.14's squared-error row) | "(knowledge DF26)" |
| file header, "the fact records kept in §10 as debt items" | "facts are in knowledge/" |

Outside theory/ (after the merge): knowledge/INDEX.md DF37, knowledge/facts/DF37.md and knowledge/designs/SUMMARY.md
cite §10.8, §10.9 and §10.10; the knowledge role points them at the last commit that holds §10. closed/ and history/
entries are records and keep their old citations.

### D. Merge
Old text of §10 stays in git (cite the last commit holding it). Remove §10 (all sections and OWED lines) once the S4
merge is in. One line per discharged OWED line, with its exact "what":
`DONE: turn §10.1 (each setting and its replacing statement) into a theory statement or drop it | <path:line>`
`DONE: turn §10.3 (the pooled predictable gain as a design) into a theory statement or drop it | <path:line>`
`DONE: derive the applications listed in §10.4 or drop them | <path:line>`
`DONE: turn §10.5 (prior work) into a theory statement or drop it | <path:line>`
`DONE: turn §10.6 (the open owner question Q4) into a theory statement or drop it | <path:line>`
`DONE: turn §10.7 (implementation choices in bench/bso.py) into a theory statement or drop it | <path:line>`
`DONE: turn §10.8 (design-scout candidate predictions) into a theory statement or drop it | <path:line>`
`DONE: turn §10.9 (MSEgap arm A record) into a theory statement or drop it | <path:line>`
`DONE: turn §10.10 (accounts of measured results) into theory statements or drop them | <path:line>`
