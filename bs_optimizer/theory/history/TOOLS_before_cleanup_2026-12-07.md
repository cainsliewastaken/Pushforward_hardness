# Tools that use the explicit best step

The best step has an explicit formula (BEST_STEP Theorem 5) and explicit conditions (Theorems 6 and 8). These are tools for studying the best step and comparing optimizers with it. They can be used to find a better optimizer, or to determine the hyperparameters of an existing one. A new application of these tools is a valid direction in `../active/`, in the same way a new optimizer is.

Marks: **[exact]**, **[truncation: what, parameter]**, **[open]**. Notation as BEST_STEP §2. $\bar J$ is the expected full-data objective given what the step sees (BEST_STEP Theorem 9); for full data, $\bar J=J$.

## T1. The derivative of the gap (owner's method, 2026-11-26; restated on BEST_STEP's definition)

**Setting.** An optimizer's step is an explicit function $d(h)$ of its settings $h\in H$, with $H$ open in $\mathbb R^q$. Here $h$ means the settings that act on this step, given the optimizer's state, for example the rate, the moment weights as they enter this step, and $\epsilon$. Define $F(h)=\bar J(\theta+d(h))$. The gap to the best step is $F(h)-\bar J^*\ge0$, where $\bar J^*$ is the best value (BEST_STEP Theorem 5.1, which needs no existence of a best step).

1. **[exact; $d$ and $\bar J$ differentiable]** $\nabla_hF(h)=S(h)^\top\nabla\bar J(\theta+d(h))$, with $S=\partial d/\partial h$ the $P\times q$ sensitivity of the step to its settings. It is not the network Jacobian.
2. **[exact]** If $h^*$ is a local minimiser of $F$ with $d(h^*)$ in the interior of $R$, then $S(h^*)^\top\nabla\bar J(\theta+d(h^*))=0$.
3. **[exact under a constraint qualification; the analogue of BEST_STEP Theorem 8 in $h$]** If $d(h^*)$ is at the edge, with active sources $A$ satisfying condition (S), and $h^*$ minimises $F$ over $\{h:\ d(h)\in\bar R\}$, then there are $\mu_u\ge0$ with $S^\top\nabla\bar J=-\sum_{u\in A}\mu_uS^\top\nabla r_u(d(h^*))$, provided the Mangasarian–Fromovitz condition holds in $h$. **[open]:** it is not automatic in $h$, unlike in $d$ (where it follows from homogeneity, BEST_STEP Theorem 8's proof). It does hold when $h$ contains an overall rate factor, since $d$ is then homogeneous in it.
4. **The family's best step** $d_F=d(h^*)$ is a stand-in, never called the best step. The gap $F(h^*)-\bar J^*$ is what no setting of this optimizer can recover at this state.
5. **[truncation: linearisation in $h$]** Let $\delta=d^*-d_F$, with $d^*$ the best step. To first order in $h$, the changes the settings can reach span the columns of $S$. The part of $\delta$ outside that span, projected in the $G$-norm (`DESIGN.md` O3; **[truncation: order 1, Gauss–Newton]**), points to structure the optimizer lacks. Its one-step value is measured on the real objective.

**Nuances** (owner, 2026-11-26):
- Settings that are not differentiable, or discrete (refresh interval, which basis, clamps), are compared directly on $F$.
- Structure the optimizer does not have yet cannot appear in $S$. Item 5 is the way to see it.
- Settings that act on later steps through the optimizer's state (moment weights over time) are outside a one-step objective (BEST_STEP §8: nothing about more than one step). Their effect on this step is covered; their effect on later steps is **[open]**.

**Uses:**
- determine an existing optimizer's per-step settings exactly, at each state;
- describe them as functions of training time;
- check them against derived formulas;
- find missing structure (item 5).

**Requirement:** $d^*$ (or $\bar J^*$) must be computed as the theory defines it, with $R$ from the exact source zeros of BEST_STEP Theorem 3 (and $\nabla r_u$ from condition (S)), before item 5 is read. The root test on $K$ terms is a cross-check only **[truncation: finite $K$]** (charter §2, "Exact before estimate").

## T2. Other applications of the explicit formula

**[open; listed, not derived]** Each is a possible direction for `../active/`. Any of them must be derived (statement and proof) before it is used.
- **The operator of the best step:** the end-kernel condition $K(\theta')g'=-\Psi(\theta')\nabla\Omega(\theta')$ (BEST_STEP Theorem 6.1) and its edge form (Theorem 8.4). The spectrum of $K(\theta')$ at the best step says which kernel modes the best step fits and which it leaves. Comparing it with the kernel at the end of an optimizer's step shows which modes that optimizer under- or over-fits.
- **The multiplier** $\nu=-\nabla J(\theta')\cdot\bar d$ of BEST_STEP Theorem 8.2. It is computed from the finished step; how it varies over training would say when the edge of $R$ binds.
- **The Laplace family** $\mu_\beta$ of BEST_STEP Theorem 5: its mean gives $d^*$. Its spread at large $\beta$ would describe the shape of the objective around the best step: which directions are flat, and where steps are tied (BEST_STEP §5.1).
- **Comparing an optimizer's operator with the best step's operator.** Write a step as an operator applied to the gradient estimate. Compare it, in the $G$-norm, with the operator that maps the conditional-mean statistics to $d^*$ (BEST_STEP §7; `DESIGN.md` O1–O3 at order 1).

New entries are added here once derived.
