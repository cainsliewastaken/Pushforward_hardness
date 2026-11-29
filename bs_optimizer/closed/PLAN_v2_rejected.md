# Plan: an optimizer that beats SOAP on accuracy per flop, led by BEST_STEP.md (2026-11-28, for the owner's approval)

Nothing runs until the owner approves this plan. Every stage has:
- an independent audit against BEST_STEP.md and USER_RULES before it runs;
- a written prediction;
- a stop rule: a result that disagrees with its prediction is explained before anything else runs (A16).

**Criterion:** held-out loss against cumulative flops, against published SOAP. Rate tuned so that the best rate lies inside the range, 3 seeds, both losses, one flop count for every arm.

## What the theory fixes before any experiment

- **The reference.** The batch best step (BS §7) is the lowest expected full-data loss after the step, given what the step saw, inside $R$ (BS §3, §4). $R$ is computed as BS Theorem 5 states: from the series' own coefficients (root test), not from my linearised estimate.
- **Where the per-step gap can be.** By BS Theorems 9, 10 and 12, a step's expected loss is set by how well it estimates the conditional-mean residual $\bar E$ (memory: the kernel and the uncertainty per mode). The operator only pays once $\bar E$ is estimated well; a sharper operator on a noisy estimate fits the noise. So the order of work is **memory first, then operator**. This was the owner's first direction, and the measurements agree.

## Stage 0: the yardstick (no new method)

- Published SOAP only. Rate sweep until the best rate is inside the range; 3 seeds; cross-entropy and squared error.
- One flop count for SOAP, used for every arm.
- My SOAP variant is retired as a baseline. Any later arm is built on top of the published SOAP code.
- **Prediction:** none; this is the measurement of the yardstick.

## Stage 1: the derivative of the gap (the owner's plan), measure-only along tuned published SOAP

- At checkpoints, express SOAP's step as an explicit function of its settings $h$ (per tensor: rate factor, $\beta_1$, $\beta_2$, $\epsilon$). Check that it reproduces the actual step to $10^{-3}$ or better.
- **Solve** $\min_h\bar J(\theta+d(h))$, with $\bar J$ estimated without bias on fresh data, and with a second independent fresh set for every reported number. Then report the radius of $d(h^*)$ by the root test of the true series.
- **Output 1:** $h^*$ per tensor as a function of training time. Compare it with the quantities the theory names: $1-\beta_1^*$ against the gain $\chi$ (Theorem 12 restricted to one reading); $\beta_2^*$ and $\epsilon^*$ against what Theorem 5.6 and BS §7 imply.
- **Output 2:** the part of (reference step − $d(h^*)$) outside the span of $\partial d/\partial h$, in the $G$-norm. Its one-step value says how much is left beyond SOAP's family, and its overlap with named candidates says what that missing part is. The reference is a stand-in for the best step and is named as such.
- **Prediction, from the measured gain:** on squared error $1-\beta_1^*$ is well above 0.1, on cross-entropy near 0.1. If the out-of-span value is small, SOAP's family is near the reachable optimum per step, and further gains must come from cost, not from per-step quality.

## Stage 2: the design (only from Stage 1's outputs)

- For each setting whose $h^*$ differs from SOAP's: a formula for $h^*$ from measurable quantities, derived and checked against the Stage 1 values before any training run.
- For each missing structure with a large out-of-span value: estimate its per-step value and its flop cost from Stage 1. Build it only if value ÷ cost beats SOAP.
- One change at a time, on published SOAP. Written prediction of the per-flop gain; audit; 3 seeds; both losses.

## Stage 3: scale

Only after a change wins per flop on the bench at 3 seeds: a larger model (Swin or CIFAR-100 ResNet-18), which needs Slurm approval.

## Decisions for the owner

1. Approve this plan, or change it.
2. In Stage 1, the radius is checked by the root test on the series of the batch outputs. Confirm that is the $R$ you want, or say what $R$ should be computed on.
