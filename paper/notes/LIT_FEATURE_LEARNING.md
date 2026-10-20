# What "better through feature learning" means in the literature, against what we measured (2026-10-19)

Written after the lift tests of LIFT_STEP.md (sections 8-11) closed every optimizer route to growing the kernel along the held error,
and the user asked what it means, at a fundamental level, for a network to get better by feature learning. Sources: Exa searches
(2026-10-19) over kernel alignment, lazy/rich theory, the neural feature ansatz, catapults and the edge of stability, grokking,
feature learning in transformers, spectral bias, representation geometry, and weight decay; the papers below were read at least to
their main results. Each thread ends with what our own measurements (Swin on 2D turbulence, SOAP checkpoints 6k-24k) say about it.

## 1. The question, stated in the paper's terms

The chain says the kernel at T is the squared accumulated feature change along the drive history (THEORY Thm 12-13), and the
held-rough floor says the error the current kernel cannot reach decays only as the kernel grows there. Our late-stage data say the
kernel on the held residual does not grow (LIFT_STEP 11), so "feature learning" in the sense of kernel growth along the error is over
by step 6k on this problem, and the question becomes: what else changes in a network that makes it better, and is any of it under
the optimizer's or the designer's control?

## 2. Six things the literature means by feature learning

### 2.1 Kernel-target alignment: the top eigenvectors rotate onto the target, early
- Kopitkov & Indelman (1910.08720; ICANN 2020): the NTK's top eigenfunctions align with the target almost immediately; 20 top
  eigenvectors hold 90 % of the target for almost all t; the network's output is spanned by them throughout.
- Baratin et al. 2021, Fort et al. 2020 (2010.15110), Geiger et al. 2020, Paccolat et al. 2021: the same, empirically, in practical
  networks. Fort: the data-dependent NTK after 15-45 % of training already matches the fully trained network's performance; there is a
  rapid "kernel learning" phase and then "linear fitting" with a nearly static kernel. Loo et al. (NeurIPS 2022, benign and adversarial
  training): the kernel converges to within a small distance of its final value within ~30 epochs.
- Shan & Bordelon (2105.14301): a theory of alignment; it emerges because it accelerates training; stronger in deeper networks;
  "kernel specialisation" per output head.
- Atanasov, Bordelon, Pehlevan (2111.00034, silent alignment): with small init the kernel aligns its eigenvectors before the loss moves,
  then grows in scale; the trained network is a kernel machine with the FINAL kernel.
- Jiang, Cohen, Li (NeurIPS 2025): at the edge of stability, larger learning rates give a final NTK whose leading eigenvectors are more
  aligned with the target ("alignment shift"), and the alignment jumps during the sharpness-REDUCTION phases of the oscillation;
  derived for a two-layer linear network, reproduced for ViTs and language transformers; the central-flow sharpness penalty increases
  alignment.
What "better" means here: the target's energy moves into the top eigenvectors, so the fit is faster and the kernel-regression solution
with the trained kernel generalises better than with the initial one.
Against our data: this is a statement about the top of the kernel and about the target, and it happens early. Our checkpoints start at
6k; from 6k to 24k the residual's held share is constant (0.75-0.83, 0.64-0.65, 0.73), the top eigenvalue falls 260-280 -> 195-200,
and the held leverage is flat. Alignment, as they measure it, is the complement of our held share: the part of the target the top has
aligned to is fitted, the rest is held. On this problem the alignment had saturated by 6k, which is Fort's two-phase picture. The
EoS mechanism of Jiang et al. (alignment gained in sharpness-reduction phases) is consistent with our finding that the per-step
second-order lift is large but cancels between alternating steps: what the bounce leaves behind is a rotation of the top's
eigenvectors (their alignment), not a growth of the kernel on the held part (our leverage). We did not measure their metric along our
run; the residual's energy by eigenvalue band is the closest thing we have and it did not move.

### 2.2 The neural feature ansatz: features are the input directions the predictor is sensitive to
- Radhakrishnan, Beaglehole, Pandit, Belkin (2212.13881; Science 2024): the Gram of a layer's weights is proportional to (a power of)
  the average gradient outer product (AGOP) of the predictor with respect to that layer's input; depth amplifies it; holds for MLPs,
  CNNs (patch AGOP, 2309.00570), ViTs and GPT-2. Recursive Feature Machines use the AGOP to give kernel machines feature learning and
  beat MLPs on tabular data (up to 31 % over the Laplace kernel; only on datasets above ~1,000 samples).
- "Feature learning as alignment" (2402.05271): the NFA is the alignment of the weights' left singular structure with the
  pre-activation tangent features; a centred correlation and an optimisation rule that increases it.
- Zhu, Liu, Radhakrishnan, Belkin (ICML 2024, catapults in SGD): loss spikes are catapults in the top eigenspace of the tangent kernel;
  each lowers the top eigenvalue; more catapults (smaller batches) give higher AGOP alignment with the true predictor and lower test
  error; AGOP alignment correlates with test error across optimizers.
What "better" means here: the network's input Jacobian concentrates on the task-relevant input directions; the measure is the
alignment of the AGOP with the true function's AGOP. This is a statement about sensitivity in INPUT space, not about the parameter
kernel.
Against our data: nothing in the record measures it, and for an emulator it has a physical meaning the kernel does not: the
network's input Jacobian is its tangent-linear model of the flow, and its agreement with the true solver's tangent linear operator
is what governs rollout error growth (the eigenanalysis of the predecessor paper, arXiv 2608.16084). The Kalman result's rollout gain
being larger than its validation gain (KALMAN_PLAN 2) is the kind of effect this metric would see and validation loss does not.

### 2.3 Lazy versus rich: feature learning as a controllable strength
- Chizat, Oyallon, Bach 2019; Geiger, Spigler, Wyart (1906.08034): the output scale alpha sets the regime; the kernel change scales
  as (sqrt(h) alpha)^-a; which regime generalises better depends on architecture and data (their fully connected nets did better lazy,
  convolutional nets rich).
- Yang & Hu (2011.14522, muP), Bordelon & Pehlevan (2205.09653 DMFT; finite-width 2024): in the feature-learning limit the kernel
  evolves and is described by self-consistent order parameters; the strength is one dial (gamma_0); the lazy limit cannot do transfer
  learning at all. Lauditi, Bordelon, Pehlevan (ICML 2025): the rich infinite-width network is a kernel machine with a data-adapted
  kernel, and that kernel predictor has lower test loss than the lazy one on benchmarks.
- Noci et al. (2402.17457): learning-rate transfer under muP comes from a width-independent sharpness, itself from feature learning
  driving the NTK's top eigenvalue to the EoS value; in the NTK regime the sharpness never gets there. Kosson et al. (OPT 2025): in LLM
  training muP's alignment assumptions hold only briefly; for most of training weight decay sets the relative update size
  ||dW|| / ||W|| ~ sqrt(eta lambda) and is what makes learning rates transfer.
- Goering et al. (2507.19680, "feature learning is decoupled from generalization"): every current definition of feature learning
  (NTK change, conjugate-kernel change, weight metrics) measures its STRENGTH; they define feature quality as the gap between the
  network and its linearisation at the end, and show strength and quality are decoupled: large representation change without better
  generalisation, and good generalisation with little change when the initial kernel already fits.
What "better" means here: nothing by itself. Richness is a dial that sets how much the kernel can move; whether the movement helps is a
property of the task and architecture.
Against our data: our tests measured strength (leverage growth, lift per step) and found the late-stage strength to be nil along the
held error. Goering et al. say that even where strength is large it need not be quality. Both say the same thing from different
sides: the kernel's motion is the wrong thing to optimise for.

### 2.4 Grokking and delayed feature learning
- Kumar, Bordelon, Gershman, Pehlevan (ICLR 2024): grokking is a lazy-to-rich transition; it needs initial misalignment of the NTK
  with the target, a data set large enough to generalise, and a lazy start; the rate of feature learning is set by the output scale.
  Worse initial alignment gives a LOWER final test loss because it forces feature learning.
- Lyu, Jin, Li, Du, Lee (2311.18817): early-phase kernel bias and late-phase norm-minimisation bias; with weight decay 0 the
  transition is no longer sharp.
- Zheng, Daruwalla, Benjamin, Klindt (UniReps 2024): on image tasks the NTK leaves its initial state long before grokking; what
  coincides with the test-error drop is a jump in manifold capacity and effective geometry, not the kernel change.
What "better" means here: a different solution on the zero-loss manifold, reached late, with a lower norm and a lower-dimensional
representation; kernel change is necessary but not the thing that generalises.

### 2.5 Representation geometry and compression: the late phase is about rank and norm
- Ansuini et al. 2019 (1906.00443): representations expand then compress in dimension across layers; SGD balances the two.
  Huh et al. (2103.10427): deeper networks are biased to low effective rank embeddings, at init and after training. "Learning to
  compress" (2410.07687): local rank falls in the terminal phase of training across all layers. Chen et al. (2310.01770): in the final
  phase flatness implies compression of the representation volume. Sukenik, Lampert, Mondelli (NeurIPS 2024): the low-rank bias of
  multi-layer l2 regularisation beats neural collapse itself beyond two layers or two classes.
- Weight decay as the late-time driver: Dragomir (NeurIPS 2025, 2505.20172): with small decay the trajectory first follows the
  unregularised flow to the critical manifold, then at time ~1/lambda drifts along it minimising the parameter norm, which they offer
  as the mechanism of grokking; "The geometry of grokking" (2511.01938): post-memorisation learning is norm minimisation on the
  zero-loss manifold, proved for small lr and decay; Galanti et al. (2025): SGD with weight decay minimises the ranks of the weight
  matrices, more so at small batch, high lr, strong decay, with a noticeable but marginal effect on test error; Han, Bordt, Zhang,
  Kakade (2602.11137): weight decay in LLM pretraining lowers attention-matrix rank and gives more linearly accessible representations
  and better plasticity; "Norm-hierarchy transitions" (2603.07323): a log(norm ratio) / (eta lambda) delay law for the shortcut-to-
  structure transition, validated on four domains.
What "better" means here: a lower-norm, lower-rank, more compressed representation reached by continued training after the loss is
already low, on a timescale set by eta x weight decay, which no first-order-efficient fit of the current kernel would produce because
it moves along the zero-loss manifold rather than down the loss.
Against our data: this is the one thread that describes our late stage as we measured it. From 6k to 24k the top eigenvalue of the
kernel FALLS by 30 % at constant lr while the held leverage stays flat and the loss keeps falling 1.7x: a drift at fixed kernel on the
residual, with sharpness decreasing, which is what weight decay on the plateau does (OPEN_PROBLEMS A1: weight decay lowers the EoS
plateau by a fixed fraction per period). The per-mode runs had no weight decay at all (17.21), the polys runs 4.24e-5 per step only in
17.20; the SOAP baselines decay at 0.01 x lr. That difference was never controlled, and this thread says it is not a detail.

### 2.6 Spectral bias and rough targets: the kernel does not grow toward high frequencies on its own
- Tancik et al. (NeurIPS 2020, Fourier features), Basri et al., Xu et al. (F-principle): standard MLPs fit low frequencies first and
  effectively never fit high ones; the remedy is to change the kernel's spectrum by an input mapping, not to train longer.
- Lobo, Loureiro, Tran-Thanh, Liu (2605.17718, 2026): after one large gradient step a two-layer network's feature covariance becomes a
  target-dependent spiked Gaussian; the induced kernel selectively amplifies eigenvalues aligned with the target direction and mixes the
  leading eigenfunctions. The amplification is along the signal's direction, i.e. the part already being learned.
- Qin et al. (2404.07200, SpecB-FNO): FNOs learn the dominant frequencies of the target and fail on the non-dominant ones however
  large the Fourier kernel; residual modules trained on the previous module's prediction residual recover them (average improvement
  50 % across PDEs).
What "better" means here: for the rough part of a target, nothing the optimizer does changes which frequencies the network can reach;
the architecture (input features) or a boosting-type residual module does.
Against our data: this is the drive check (LIFT_STEP 10) in other words. The slow-part drive lifts the held error 20x less than the
gradient does, and the lift goes to the fast part; the 2026 result says the single-step kernel deformation amplifies the target-aligned
direction, which for us is the fitted part. The held 60-80 % of the error on the Swin is where this literature says to stop
optimising and change the model.

## 3. Synthesis: three different things, on three timescales

1. **Early (first few percent of training): the top of the kernel aligns with the target.** Fast, driven by the drive, helped by large
   learning rates and the edge of stability (alignment gained in sharpness-reduction phases). This is kernel growth along what is
   being learned. It is over by 6k on our problem. Our chain theory describes it exactly (the stage identity's Cross + Q with the spike
   structure), and our lift tests show that late in training it cannot be revived by choosing directions.
2. **Throughout, but measured in input space: the network's sensitivity concentrates on task-relevant input directions (AGOP).**
   This is the quantity the catapult literature ties to test error, and for an emulator it is the tangent-linear fidelity that governs
   rollouts. It is not a kernel statement and we have never measured it.
3. **Late (after the loss is low): norm and rank go down along the zero-loss manifold, on the weight-decay timescale.** The kernel on
   the residual is frozen; the top eigenvalue falls; the representation compresses. This is where our 6k-24k data sit, and it is the
   phase whose dial is weight decay (and lr x wd, batch), not the step rule.
And one caution over all three (Goering et al.): the amount of feature change is not its quality; none of the strength measures,
including ours, predicts generalisation by itself.

## 4. What this suggests we measure and change (design choices, none of them an optimizer basis)

1. **Measure quality, not strength.** Two quantities, both cheap on stored checkpoints: (a) the feature-learning gap, the error of the
   network against kernel regression with its own current kernel from the same point (Goering et al.'s Delta_NT; our Krylov machinery
   gives the kernel-regression solution on a batch); (b) the AGOP / input-Jacobian alignment with the true dynamics' tangent linear
   operator on the same inputs (the solver is differentiable in py2d; one Jacobian-vector product per direction), and its relation to
   the 20-step rollout error we already log. If (b) tracks rollout error across the runs in the record (SOAP, Kalman variants, hybrid
   arms), it is the "better network" metric this project has been missing, and it ties this paper to the predecessor's eigenanalysis.
2. **Treat the late stage as geometry: control weight decay, not the step.** A controlled sweep of decoupled weight decay on the
   cooldown (the 17.23 protocol, SOAP's own step), measured by validation, rollout and (b), with the top eigenvalue and the held share
   logged. The literature predicts a timescale ~1/(eta lambda) and a rank/norm drop; our record has never varied the decay with
   everything else fixed, and the per-mode arms ran without it.
3. **Hand the held error to a second model.** The held 60-80 % cannot be lifted by any step we tried; the spectral-bias literature says
   to change the model. The cheapest form is boosting: a second network trained on the first's residual (the SpecB-FNO device, +50 % on
   PDEs). The chain gives the reason it can work where continued training cannot: a fresh network's drive is the held residual alone, so
   its kernel grows along it from the start, and its initial kernel's misalignment is, by Kumar et al., what forces feature learning.
   The Gram smoothing caveat (LIFT_STEP 10) still applies to its hidden layers; whether the first layer's data Gram lets a fresh network
   reach the rough part is the measurement.
4. **Where the lift happens, use the dial that exists.** Richness (output scale, lr, lr x wd) controls how much the kernel moves in the
   early phase; the edge of stability's sharpness-reduction phases are where alignment is gained (Jiang et al.). For a new run the
   theory's quantity to log is the held share of the residual against time: the point where it stops falling is the end of feature
   learning on the task, after which the decay is the only lever.

## 5. What the literature does not have

A theory that connects the kernel's late-time frozen state, the norm/rank drift under weight decay, and the test error in one
calculation; a definition of feature quality that is predictive rather than retrospective; and, for emulators, any statement about the
rough part of the target other than "change the architecture". The chain's exact identities cover the first of these (the drift is a
trajectory on the zero-loss manifold with a frozen kernel on the residual, which is the fixed-basis case of THEORY Thm 36 with its
hypothesis now measured), and that is the place where this paper can say something the literature has not.
