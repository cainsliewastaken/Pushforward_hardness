# Theory proposal: state DERIV stage S4 (the CE per-flop objective) on the merged S1 counts

Proposer: theory expert fork (propose_next job 20261214-010609_NONE_propose_next_b265, HEAD a3627a3), 2026-12-14.
Unaudited. No run, no GPU. The proposal is followed by the S4 statement, added by a follow-up fork.

## Gap
- DERIV is the main line (CHARTER L405). Its contract's last theory stage is S4, and it stops when S4's CE update is
  stated with its marks and every input is labelled measured, derived or open
  (`active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md` L16, L74–91).
- What theory/ holds in its place is §10.2, "the per-flop template", under "Not yet theory", with
  `OWED: turn §10.2 (the per-flop template) into a theory statement or drop it | theory | none` (`theory/THEORY.md`
  L801). The debt check lists it with no follow-up (OW-025130aaab). It was written before S1 and has no costs.
- S1 and S4's cost totals are now merged (§5.11b). Assignment E12 (`active/gates/ASSIGNMENTS.json` L149) gives S4 on S1
  to a theory fork, checked by a separate one. No theory job is queued for it. (The swarm's DERIV record still reads
  "next: stage S1 cost model"; that is stale and is not theory's to edit.)

## Decision value (R-H00)
- Next decision: which design piece is built next, by E[Δ_c]/(S1 cost), and what S5COMMON's readout has to supply to
  decide it. The statement should be fixed before that readout runs (it is blocked on the TF32POOL install).
- Precision: exact statements and counts; candidates within about 15% are ties (DERIV L12).
- Effort: small (one derivation from merged statements, one separate check; no GPU, no run).

## Needed? (R-H0)
- R-H0a: partly in theory/. The pieces are exact (Definition 5.1, Propositions 5.10, 5.11, 6.2, Theorem 5.7); the S4
  statement that joins them for CE with costs is not there.
- R-H0b: costs are counted (§5.11b). Decreases at common states are not measured (S5COMMON, not yet run).
- R-H0c: tm4's stage 5 note (merged as §10.2) is the earlier form, on provisional costs. What is new: the S1 counts and
  Δ*, the noisy operator value, in place of D₁δcos²_G.
- CAPEST (`active/inbox/2026-12-14_0047_propose-next_active.md`) decides which cap estimator CE designs carry. S4 keeps
  c_R as a parameter and does not decide it.

## What the statement has to contain
1. The CE objective and the pair rule U_ij = C_jΔ̄₁(d_i) − C_iΔ̄₁(d_j), with Δ₁ labelled [truncation: order 1, kernel
   at θ] and the measured real-loss decrease as what decides.
2. The necessary condition per pair that cost alone gives: candidate c is above SOAP per flop only if
   Δ_c/Δ_S > C_c/C_S, with C from §5.11b and c_R a parameter. With a whole-batch root test the ratio is about 31–40
   (§5.11b), so that candidate class needs a stated reason for such a decrease ratio or a cheaper cap.
3. Theorem 5.7 with a cap read on the training batch. Such a cap scales with b, so it belongs in κ, not in c₀
   (§5.11b: c₀ = C₀/(3Fκ)). With C₀ = S − 3 and a K = 24 root test (κ = 25) c₀ falls 25-fold from SOAP's and b*
   5-fold, if r is unchanged. To be checked, including which part of each candidate's cost scales with b.
4. The input table: each input of the CE update marked measured (with its fact), derived (with its statement) or open
   (with what settles it). MSE stays [open].
5. §10.2 replaced by the statement, with its DONE line.

PROPOSE: followup | DERIV | state DERIV S4: the CE per-flop objective and input table on the merged S1 counts, replacing THEORY.md §10.2; separate theory check before merge | bs_optimizer/theory/inbox/2026-12-14_0106_propose-next_theory.md

---

## S4 statement

Author: theory follow-up fork (job 20261214-010834_DERIV_followup_9e68), 2026-12-14, on the merged `theory/THEORY.md`
and contract DERIV rev 1.10. Unaudited; not merged. No run, no GPU. The text between the two rules is the proposed
`theory/THEORY.md` §5.14.

---

### 5.14 The per-flop objective on cross-entropy (DERIV stage S4)

**Scope.** One step at one state θ and information $\mathcal I_{t-1}$. Cross-entropy; squared error is **[open]** in this
statement. Reading it as accuracy per flop over training is **[model: stationary per-step decrease]** (BS §8). No best
step and no batch best step is computed by it (BS §0). Published optimizers are read beside it, not as a bar.

**Objects.** A candidate is a computable step rule $d_i$ with matrix-product cost $C_i>0$ (§5.11b) and expected decrease
$\Delta_i=\mathbb E[J(\theta)-J(\theta+d_i)\mid\mathcal I_{t-1}]$. Its step stays inside $R$ (§6). Its per-step
efficiency is $\varepsilon_i=\Delta_i/C_i$ (Definition 5.1).

**(a) The pair rule [exact].** $\varepsilon_i\ge\varepsilon_j\iff U_{ij}:=C_j\Delta_i-C_i\Delta_j\ge0$. The order is
read only between candidates whose $\Delta$ is positive: at $\Delta<0$ the ratio orders the dearer rule higher.
*Proof.* Multiply by $C_iC_j>0$. ∎
- At order 1, $\Delta_1(d)=-\mathbb E\,\Phi_1(d)=\bar D-\tfrac12\mathbb E\|d-d_{\rm GN}\|_G^2$, $d_{\rm GN}=-G^+x$,
  $\bar D=\tfrac12\mathbb E\,x^\top G^+x$ (Theorem 2.3) **[truncation: order 1, $R$ dropped, kernel at θ, cross-entropy
  to order 2]**. $\bar D$ is common to the candidates and is not estimated: $U$ is read from each candidate's own
  decrease.
- What decides is the measured real-loss decrease of each candidate's step on a set $F$ independent of the step, on $B$
  batches crossed with $F$. $U$ is linear in the per-sequence values, so §8(b)'s two-term SE applies to
  $z_{bs}=C_j\ell_{i,bs}-C_i\ell_{j,bs}$, with $\ell$ the per-sequence decrease. $\Delta_1$ predicts and attributes; it
  does not decide.

**(b) The ratio a candidate needs [exact, from the counts].** For $\Delta_S>0$ (the reference step, published SOAP),
$\varepsilon_c>\varepsilon_S\iff\Delta_c/\Delta_S>C_c/C_S$. With $C_c=S+a+c_R$, $S$ the SOAP step (4.136 F by FL1), $a$
the candidate's other pieces and $c_R$ its cap, $\Delta_c/\Delta_S>q$ suffices for no more than
$c_R<(q-1)S-a$.

| candidate (§5.11b) | $C_c$ (F) | $C_c/S$ |
|---|---|---|
| ppool gain, two-halves noise, SOAP's scale, no cap (**stand-in**) | S | 1.00 |
| the same with per-sequence noise (**stand-in**) | S + 3 | 1.73 |
| per-sequence gain, order-1 scale, numerator from the per-sequence gradients, no cap (**stand-in**) | S + 6 = 10.14 | 2.45 |
| the same with a K = 24 cap on $b_R$ sequences of $B$, $\beta_R=b_R/B$ | 10.14 + 72.0 $\beta_R$ | 3.0 at $\beta_R=1/32$; 19.9 at $\beta_R=1$ |
| D3 as signed ($\beta_I$ = 16, K = 32, $\beta_R$ = 1) | 161.4 | 39.0 |
| D6-a as signed ($\beta_I$ = 16, K = 24, $\beta_R$ = 1) | 130.1 | 31.5 |

So a candidate with a per-sequence gain and its own scale needs $\Delta_c/\Delta_S>2.45$ before any cap. To stay below
3 its cap may cost at most 2.3 F per step on average; a K = 24 root test on the whole batch costs 72 F. The cap is the
largest term of every capped candidate, and it is paid on steps where it does not bind. Proposition 6.2 allows it to be
computed only where a cheaper certificate does not show $\tilde s<\rho(u)$: then
$c_R=c_{\rm cert}+p\,c_K\beta_R$, $p$ the fraction of steps the certificate leaves undecided and $c_K$ = 72.0 or 106.33.
On the pre-LN bench no certificate with a proof and a count is in hand (§6.2: $1/\hat m$ has no count; linearised rates
are a **[truncation]**), so $p$ and $c_{\rm cert}$ are **[open]**.

**(c) The batch with the cap in the cost [exact for $\varepsilon(b)=\Delta(b)/C(b)$].** Write
$C(b)=3Fκ\,b+C_0$: $κ$ collects the pieces read on the whole training batch, $C_0$ the pieces that do not grow with $b$.
Then $\varepsilon(b)=\Delta(b)/(3Fκ(b+c_0))$, $c_0=C_0/(3Fκ)$, so Theorem 5.7 holds with this $c_0$.
- A root test on the whole batch adds $c_K/3$ to $κ$ (or $(c_K-1)/3$ if it reuses the gradient pass's primal); a scale
  denominator on the batch adds 1. A numerator set of fixed size goes into $C_0$.
- For homogeneous modes and $A=0$, $b^*=\sqrt{rc_0}$. If the cap is the only piece added to SOAP (K = 24, counted with
  its primal): $κ$ = 25 against 1, $C_0$ unchanged, so $c_0$ is 25 times smaller and $b^*$ 5 times smaller at the same
  $r$. With the fixed 48 F numerator of the signed D3 and D6 also added, $C_0=(1.136+48)$ F and
  $c_0=49.136/75=0.66$ against SOAP's 0.38, and $b^*$ is 1.3 times larger. The direction of the change in $b^*$ is set by which pieces scale with $b$.
- Use on cross-entropy: Theorem 5.7's $\Delta(b)$ is Lemma 5.6's, derived per mode for squared error at order 1. On
  cross-entropy it needs an affine model in weight space **[truncation: BS Theorem 13 at $m=1$]** and steps where the
  cap does not bind. Otherwise the best $b$ is a finite search over measured $\Delta(b)/C(b)$.

**(d) The update.** Each line with its mark.
1. Read $b$ base batches: $\hat x$. Carry a predictable prior $m^-$, transported (Theorem 3.2) **[truncation: transport
   order, a parameter]**, projected on ${\rm range}(G)$ (§2.8).
2. $m=m^-+g\nu$, $\nu=\hat x-m^-$, $g$ predictable, current reading excluded (Theorem 4.4(5)). Target: the maximiser of
   Theorem 4.13(2) for the coupled form, $g^*_{\tilde G}$ (Theorem 4.9(5)) for one tensor **[truncation: order 1, one
   gain per tensor]**. The pooled $g^*_I$ (Theorem 4.6) is a **stand-in** for it. Where the scale depends on the gain,
   Theorem 4.10 applies.
3. $u=-\tilde G^+m$, $\tilde G$ from a structure class with no damping constant. A class is added by Proposition 5.11
   with its noisy value $\Delta^*$ (Proposition 5.10), not $D_1\delta\cos^2_G$ **[truncation: structured $G$]**.
4. Scale: a predictable estimate of $s^*$ (Proposition 5.12). The computable ratio of a numerator independent of $u$ to
   $u^\top G_Bu$ is a **[batch estimate]** whose bias is **[open]**. Order above 1 by Proposition 5.13; on cross-entropy
   an order-$k$ scale also needs the loss series' own radius **[open]**.
5. Cap: $|\eta|$ at most the edge $\rho(u)$; $\hat\rho$ labelled, computed where a certificate does not decide (item (b)).
   A step at an estimated cap is "left R or unclassified" (§6.1).
Memory: the carried prior, $O(1)$ per tensor for the pooled readings, and the class's own state (§5.11a, §5.11b). A
piece is added while its noisy $\delta\Delta/\delta C$ exceeds the current $\Delta/C$ (Proposition 5.11): exact for one
addition; whether greedy addition reaches the maximum is **[open]**. This is not the best step: the direction is order 1
and the kernel is at θ.

**(e) Inputs.** Fact labels are the facts' own.

| input | status | source, or what settles it |
|---|---|---|
| $S$ and each piece's product count | derived [count] | §5.11b |
| cost of $1/\hat m$ | open | a count |
| cap estimate's error, cross-entropy | measured (F21; 1 seed, preliminary) | batch root test K = 24, 32 within a factor 2 of the pool-and-batch order-32 estimate at 40 points; not an error against $R$ |
| certificate and its undecided fraction $p$ | open | the cap-estimator choice (active CAPEST), then a count and a measurement |
| how often the cap binds for these candidates | open | DF60's counts are for an order-$k$ design, not these |
| $\Delta_S$, one step | measured (F20; 1 seed, preliminary) | 3.2356e-4 at θ_150 and 8.715e-4 at θ_500 nats on $F$, one batch each |
| $\Delta_c$ at common states, each candidate at its own scale and cap | open | the S5COMMON readout (replay done, DF8; readout not scored) |
| gain target | derived (Theorems 4.9(5), 4.13(2)) | |
| gain value at the S5COMMON states | open | F5 and DF1 are other states and stand-ins |
| $R_V$, $M_{\rm off}$ | open | Lemma 4.12(3), Theorem 4.13(4) |
| heterogeneity of χ under $W$ | open | O2-c |
| $r$, $A$, prior variance | open | O2-a |
| H_aff | open | O2-e |
| transport's one-step value | measured, preliminary (DF6; 4 batches, no SE) | b − a positive on 4 of 4 batches, 0.6–15% of the arm's decrease |
| $\Delta^*$ and cross term per operator class | open | M-op |
| value of an operator lag $L$ | open | DF40, DF41 measure lag errors, not a decrease per flop |
| re-evaluating $K$ seen batches | measured (DF43; 1 seed, preliminary) | per flop K = 1 chosen at θ_150 and θ_500 |
| bias of the independent-numerator scale | open | Proposition 5.12; the self-memory numerator overshoots 5.7–17.6 times (DF10, measured) |
| $\beta_I$, $b_\varsigma$, $b_R$, $K$, $L$ | design parameters | stated by each contract |
| squared error | open | the MSE gain misses (§10.9) |

No candidate can be selected from this table: every $\Delta_c$ is open. What it fixes now is the cost side of (b): a
capped candidate that runs a whole-batch root test every step needs a decrease of about 20 to 40 times SOAP's to reach
its per-step efficiency.

---

## For the checker
1. (a): the sign condition; that $\bar D$ needs no estimate; the SE of $U$ under §8(b) with $C_i$, $C_j$ as constants.
2. (b): each row against §5.11b; $c_R<(q-1)S-a$ and the two numbers 2.45 and 2.3 F.
3. (c): $c_0=C_0/(3Fκ)$; $κ$ = 25; the 0.66 against 0.38 case; the scope line for cross-entropy.
4. (e): each "measured" row against its fact, including the F20 numbers, DF6's 0.6–15% and DF43.
5. Two corrections to the proposal above: its item 2 gives the ratio test as necessary only (it is necessary and
   sufficient for $\Delta_S>0$), and its item 3's "5-fold" holds only when the cap is the only added piece.
6. Merge: add §5.14, remove §10.2 with its OWED line (old text to `theory/history/`), record the discharge with that
   exact "what", and repoint any citation of §10.2.

---

## S4 check

Theory follow-up fork, job 20261214-011627_DERIV_followup_6461, HEAD 08760ac; it did not write the S4 statement. No run,
no GPU. Checked against merged `theory/THEORY.md` (§4, §5, §6, §8(b), §10.2) and the fact files F20, F21, DF1, DF6, DF8,
DF10, DF43, DF60 under `knowledge/facts/`.

**Verdict: PASS with corrections C1–C8**, applied at merge. The pair rule, the ratio test, $c_0=C_0/(3Fκ)$, $κ$ = 25 and
the table's ratios are right. The corrections change wording, one scope and three rows of the input table; the
conclusion (no candidate is selected; the whole-batch cap sets the cost) stands.

Checked and held:
- (a): $U_{ij}$ and the sign restriction; $\Delta_1=-\mathbb E\Phi_1=\bar D-\tfrac12\mathbb E\|d-d_{\rm GN}\|_G^2$
  (Theorem 2.3); $U$ is linear in the per-sequence values, so §8(b) applies with $C_i$, $C_j$ constants.
- (b): every row against §5.11b (S + 3, S + 6, 10.14 + 72.0 $\beta_R$, 130.1; the ratios to S); the cap budget
  $(q-1)S-a$. The two-halves row is rightly S: a pooled trace is basis-invariant, so no rotation is needed.
  §5.11b's D3 total is 161.47 F from its own rows, so it rounds to 161.5, not 161.4 (the ratio 39.0 holds).
- (c): $c_0$, $κ$ = 25, $c_0$ 25 times smaller and $b^*$ 5 times smaller when the K = 24 cap is the only added piece;
  0.66 against 0.38 for the illustration as computed.
- (e): F21 (cross-entropy, K = 24 and 32, 0 of 40 points outside a factor 2); F20's two $\Delta_S$; DF6's transport
  range and 4 of 4; DF43's K = 1; DF10's 5.7–17.6 (against the set-D stand-in).

Corrections.
- **C1, (a).** $\bar D$ is common to the candidates but does not cancel in $U$ when $C_i\ne C_j$ (it enters as
  $(C_j-C_i)\bar D$). Replace "$\bar D$ is common ... own decrease" by: "Each $\Delta_1(d_i)=-\mathbb E\,\Phi_1(d_i)$ is
  computed from the candidate's own step, so $\bar D$ is not estimated." Add: "The batch draw $b$ is every sequence set
  either step reads; both decreases are resolved positive (§8(d)) before the order is read. A cost that varies between
  steps (a cap computed on some of them) enters as its expectation, and $\varepsilon$ is then the ratio of expectations
  [definition]."
- **C2, Objects and (b).** "Its step stays inside $R$" conflicts with the table's no-cap rows. Add: "The no-cap rows are
  the cost floor ($c_R=0$) of a stand-in, not candidates. $S$ (published SOAP, uncapped) is the unit the counts are
  compared in, not a bar (CHARTER §1)."
- **C3, (b).** Replace the sentence "With $C_c=S+a+c_R$ ... $c_R<(q-1)S-a$." by: "With $C_c=S+a+c_R$, $S$ the SOAP step
  (4.136 F by FL1), $a$ the candidate's other pieces and $c_R$ its cap: a candidate whose decrease is $q\,\Delta_S$ is
  above SOAP per flop iff $c_R<(q-1)S-a$."
- **C4, (b).** "Needs $\Delta_c/\Delta_S>2.45$ before any cap" holds at $\beta_\varsigma=\beta_u=1$ with the numerator
  read from the per-sequence set (both as coded; $\beta_u$, $\beta_\varsigma$ are design parameters): say so. Write
  2.27 F for "2.3 F". Replace "The cap is the largest term of every capped candidate" by "With a whole-batch root test
  ($\beta_R$ = 1) the cap is the largest term of the candidate" (at $\beta_R=1/32$ it is 2.25 F, below $S$).
- **C5, (c).** The 0.66 case is an illustration (the K = 24 cap and the 48 F numerator only, $κ$ = 25), not the signed
  D3 or D6. Say so and add: "With their other batch pieces, D6-a has $c_0$ = 0.61 to 0.67 ($κ$ = 27 or 26, as the
  per-sequence set does or does not grow with $b$), $b^*$ 1.3 times SOAP's; D3 (K = 32, $κ$ = 37.4) has $c_0$ = 0.44,
  $b^*$ 1.07 times SOAP's, all at SOAP's $r$." In the scope bullet add: "Lemma 5.6 is for the exact operator; with a
  structured $\tilde G$ the information weight is $M$ and $X$ is added [truncation]."
- **C6, (d).** Line 3: $\tilde G$ predictable (Proposition 5.10). After the list add: "A per-direction shrinkage of the
  gains (Theorem 4.8) would raise an owner question; this update has none (from §10.2)." In "Memory", the carried prior
  is one weight-sized vector (§5.11b row 9a); the pooled readings are $O(1)$ per tensor.
- **C7, (e), three rows.**
  - "how often the cap binds": | measured in part, preliminary | at θ_150 and θ_500, D6's arms with the independent
    numerator are capped on 0 of 4 batches, with the self-memory numerator on 4 of 4 (DF6; cap ρ̂₂₄); D3's set-D
    stand-in scale is below the cap at all six states (DF10); DF60's counts are for an order-k design; open for a signed
    candidate |
  - "gain value at the S5COMMON states": | stand-in only | DF8's shadow readings at k = 150, 300, 500, 550: medians
    0.161, 0.156, 0.102, 0.095; the target's value is open |
  - "value of an operator lag": | open | DF40 has stand-in line-optimum decreases by lag and no per-flop value; DF41
    measures drift |
- **C8, (e), closing text.** After "every $\Delta_c$ is open" add: "(DF6 and DF10 hold stand-in decreases at states
  along SOAP; they are not paired with SOAP's step on one $F$ and batch, so they give no $U$)". In the DF43 row add
  "(θ_500 not resolved between K = 1 and 2)".

Merge: add §5.14 with C1–C8; remove §10.2 and its OWED line (the old text stays in git at 08760ac; cite that commit,
since the merge job writes THEORY.md only); record
`DONE: turn §10.2 (the per-flop template) into a theory statement or drop it | <path:line>`. The only citation of §10.2
in THEORY.md is that OWED line.
