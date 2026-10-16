"""Scaling study harness: memory, time and accuracy of KronQ (Kronecker sign push + Gauss-Newton cap + per-mode
hypergradient push weights) against AdamW, Muon and SOAP on the field problem, as width grows.

Problem (online, no reuse): u = Gaussian random field on a 16x16 periodic grid (spectrum (1+k^2)^-2, unit std);
target y = tanh(2 N[(-Lap)^p u]) (p = 0 smooth ... p = 2 rough), as in mkfield.py / muon_field.py. Every minibatch is a
fresh draw, so there is no training set to overfit; validation is a fixed held-out draw of --nval fields.
Model: MLP 256 -> w x depth -> 256, GELU, fp32. Loss: mean squared error. Linear lr decay to 0 after --warmup steps.

Optimizers (--opt):
  adamw   torch AdamW (betas 0.9/--b2, weight decay --wd on matrices)
  muon    Nesterov momentum 0.95 + Newton-Schulz(5) orthogonalisation, scale sqrt(max(1, out/in)), on hidden matrices;
          AdamW (lr --lr_adam) on input / output matrices and biases
  soap    per layer L = EMA(G G^T), R = EMA(G^T G) (Shampoo factors), eigenbases every --refresh steps, Adam (betas
          0.9/--b2) in the rotated basis; optional blocks (--block) and one-sided (sides wider than --max_dim stay unrotated)
  kronq   per layer Kronecker Gauss-Newton basis: A = EMA(a~ a~^T) of layer inputs (with bias column), S = EMA(d d^T) of
          backprop signals for one random +-1 output combination per sample (unbiased GN estimate; one extra backward per
          statistics update); D_ij = w_ij sign(C_ij) on live modes (lam_ij = eS_i eA_j > reltol lam_max), capped at the
          Gauss-Newton step |Gr_ij| / (lam_ij lr L); per-mode push weights w = exp(u) learned online by the one-step
          hypergradient (--hyper 1): u -= beta_u hg / sqrt(EMA hg^2), hg = -lr (Gr_t)_ij D_{t-1,ij}.
          --block, --max_dim as for SOAP; --compress 1 stores u and D_{t-1} in bf16 and factors the normaliser EMA by
          rows and columns (Adafactor style); --mom_bf16 1 keeps the momentum in bf16.
Logs (jsonl): validation MSE on a step grid with wall time; per-step time split (fwd/bwd, statistics, eigh, update);
peak GPU memory; exact optimizer-state bytes (/4 bytes per parameter = "state per parameter").
"""
import os, sys, json, math, time, argparse
import numpy as np, torch

p = argparse.ArgumentParser()
p.add_argument('--opt', required=True, choices=['adamw', 'muon', 'soap', 'kronq', 'kronqf', 'kronq_main', 'kronm_main', 'kronqx', 'krylov'])
p.add_argument('--kx_mode', default='probe', choices=['probe', 'fused', 'emp', 'gradfac', 'aonly', 'severy', 'kfra'], help='kronqx (TEST variants, kronqx.py): how the Kronecker factors are obtained'); p.add_argument('--kx_s_every', type=int, default=4, help='kronqx severy: probe / S factor every k steps (A every step)'); p.add_argument('--kx_probe_rows', type=int, default=0, help='kronqx fused: probe on this many rows of the batch (0 = all)'); p.add_argument('--kx_kfra_every', type=int, default=10, help='kronqx kfra: recompute the top-down S factors every k steps'); p.add_argument('--kx_s_beta', type=float, default=-1.0, help='kronqx: EMA factor of the S statistics only (-1 = beta_stats)'); p.add_argument('--kx_tail_rot', type=int, default=0, help='kronqx: random rotation of the tail of each S block at every refresh'); p.add_argument('--kx_s_noise_rows', type=int, default=0, help='kronqx: add Wishart-shaped noise to the S batch estimate equal to that of an N-row estimate'); p.add_argument('--kx_probe_layers', default='all', choices=['all', 'last', 'hidden']); p.add_argument('--kx_s_rw_rows', type=int, default=0); p.add_argument('--kx_out_identity', type=int, default=0); p.add_argument('--kx_s_lag', type=int, default=0); p.add_argument('--kx_decay', default='tied', choices=['tied', 'const', 'floor', 'hyper', 'clamp', 'clampg', 'uq', 'sq', 'cut', 'constcut', 'linto']); p.add_argument('--kx_decay_floor', type=float, default=0.3); p.add_argument('--kx_decay_cut', type=float, default=2.0 / 3.0); p.add_argument('--kx_hyper_every', type=int, default=10); p.add_argument('--kx_hyper_beta', type=float, default=0.03); p.add_argument('--kx_hyper_init', type=float, default=1e-3); p.add_argument('--kx_hyper_src', default='train', choices=['train', 'holdout']); p.add_argument('--kx_sat', type=int, default=0); p.add_argument('--kx_hyper_trace', type=int, default=0); p.add_argument('--kx_gstar', type=int, default=0); p.add_argument('--kx_clamp_target', type=float, default=3e-4); p.add_argument('--kx_clamp_rate', type=float, default=0.07); p.add_argument('--kx_uq', type=int, default=0); p.add_argument('--kx_gsnr', type=int, default=0, help='kronqx: log the per-mode within-batch GSNR transfer estimate every N steps (0 = off); with --kx_gsnr_val 1 also the measured ratio from a validation batch (scoring only)'); p.add_argument('--kx_gsnr_val', type=int, default=0); p.add_argument('--kx_slow_hold', type=float, default=0.0); p.add_argument('--kx_prenorm', type=int, default=0); p.add_argument('--kx_decay_layers', default=''); p.add_argument('--kx_norm_sched', default='', help='FILE:LAYERS - follow the weight-norm trajectory logged (full_log) in FILE for these layers'); p.add_argument('--kx_angular_layers', default=''); p.add_argument('--kx_fixnorm', type=int, default=0); p.add_argument('--kx_anchor', type=float, default=0.0, help='kronqx: decay toward a running average of the weights with this rate (0 = toward zero)'); p.add_argument('--kx_resume', type=str, default='', help='kronqx: FILE,STEP - start from the weights saved at STEP (fresh optimizer state) and run steps STEP+1 .. --steps on the same schedule'); p.add_argument('--kx_decay_sel', default='all', choices=['all', 'slow', 'fast']); p.add_argument('--kx_ckpt', type=str, default='', help='kronqx: directory; save the weights at every 10 %% of the run and the final basis'); p.add_argument('--kx_rough', type=int, default=0, help='kronqx: before step 1, the roughness of the target at initialisation on 1024 training samples: share of the initial residual energy outside the top 32 / 128 eigenmodes of the initial kernel (8 fixed output directions), and the energy-weighted mean log eigenvalue relative to the top'); p.add_argument('--kx_dswitch', type=str, default='', help='FRAC,WD: tied decay coefficient becomes WD at FRAC of the steps'); p.add_argument('--kx_full', type=str, default='', help='FROM,TO: full statistics every 10 steps between these fractions of the run, every 100 otherwise'); p.add_argument('--kx_uq_target', type=float, default=3.0); p.add_argument('--kx_uq_layer', type=int, default=0); p.add_argument('--kx_uq_gain', type=float, default=0.1); p.add_argument('--kx_uq_to', type=float, default=0.3); p.add_argument('--holdout', type=float, default=0.0, help='turb: hold out this fraction of the training pairs (never trained on) for the online decay hypergradient'); p.add_argument('--kx_phase', type=float, default=0.0, help='kronqx: from this fraction of the steps on use --kx_rows_late / --kx_noise_late'); p.add_argument('--kx_rows_late', type=int, default=-1); p.add_argument('--kx_noise_late', type=int, default=-1); p.add_argument('--kx_explore', type=int, default=0); p.add_argument('--kx_u_smooth', type=float, default=0.0, help='kronqx: shrink u toward its S-block mean by this factor at every refresh'); p.add_argument('--kx_kdrift', type=int, default=0, help='kronqx: exact empirical-kernel drift every k steps on a fixed probe set (kronqx.py kdrift_every); emitted once as kdrift_log'); p.add_argument('--kx_kd_m', type=int, default=512); p.add_argument('--kx_kd_spec', type=int, default=0, help='kronqx kdrift: also log the full kernel spectrum and the residual energy per eigenmode'); p.add_argument('--kx_kd_train', type=int, default=0, help='kronqx kdrift: probe on the first m TRAINING pairs (turb) instead of validation pairs'); p.add_argument('--kx_kd_nr', type=int, default=8); p.add_argument('--kx_switch', type=str, default='', help='kronqx: FRAC,PERIOD - from step FRAC x steps on, refresh every PERIOD steps'); p.add_argument('--kx_log', type=int, default=0, help='kronqx: log the basis drift at every refresh (kronqx.py log_refresh); emitted once as refresh_log')
p.add_argument('--km_rule', default='crit', choices=['crit', 'const'], help='kronm_main (TEST variant, kronm_main.py): per-mode momentum beta_k = (1 - sqrt(lr lam_k / lam_max))^2 (crit) or one beta = --b1 for every mode (const)'); p.add_argument('--km_beta_max', type=float, default=0.999, help='kronm_main crit: upper bound on beta_k')
p.add_argument('--rollout', type=int, default=0, help='turb: after training, roll the emulator forward this many steps (of lead) from --rollout_starts start frames spread over the validation slab; emits roll_nmse / roll_acc per horizon (step = horizon)'); p.add_argument('--rollout_starts', type=int, default=64)
p.add_argument('--kr_M', type=int, default=3, help='krylov: CG iterations (Krylov terms) on the batch'); p.add_argument('--kr_mom', type=float, default=0.0, help='krylov: heavy-ball momentum on the scaled step'); p.add_argument('--kr_gamma', type=float, default=1e-3, help='krylov: damping relative to the Rayleigh quotient E^T K E / E^T E'); p.add_argument('--kr_decay', type=int, default=1, help='krylov: 1 = linear decay of the output-space radius rem ||E|| to 0')
p.add_argument('--width', type=int, default=512); p.add_argument('--depth', type=int, default=2)
p.add_argument('--p', type=float, default=2.0, help='target roughness exponent (0 smooth, 2 rough)')
p.add_argument('--steps', type=int, default=5000); p.add_argument('--batch', type=int, default=256)
p.add_argument('--lr', type=float, required=True); p.add_argument('--lr_adam', type=float, default=3e-3)
p.add_argument('--b2', type=float, default=0.99); p.add_argument('--wd', type=float, default=0.0); p.add_argument('--warmup', type=int, default=0)
p.add_argument('--refresh', type=int, default=10, help='statistics + eigenbasis refresh interval (soap, kronq)')
p.add_argument('--block', type=int, default=0); p.add_argument('--max_dim', type=int, default=10 ** 9)
p.add_argument('--hyper', type=int, default=1); p.add_argument('--beta_u', type=float, default=0.01)
p.add_argument('--compress', type=int, default=0); p.add_argument('--mom_bf16', type=int, default=0)
p.add_argument('--reltol', type=float, default=1e-10); p.add_argument('--beta_stats', type=float, default=0.95)
p.add_argument('--nval', type=int, default=4096); p.add_argument('--eval_every', type=int, default=250)
p.add_argument('--seed', type=int, default=1); p.add_argument('--out', required=True)
p.add_argument('--whiten', default='0', choices=['0', 'pca', 'full'], help='input preprocessing from the data covariance of 65536 training inputs, fixed before training: pca = rotate into its eigenbasis (no scaling); full = rotate and scale every direction to unit variance (floor --whiten_floor x the top eigenvalue). Applied to training and validation inputs; the first layer then sees the input-side Kronecker basis as coordinates (REPORT 61 item 52)'); p.add_argument('--whiten_floor', type=float, default=1e-6); p.add_argument('--freeze_after', type=int, default=0, help='kronqf: compute no basis refresh on any layer after this step (0 = refresh as usual); the statistics keep running but the bases and eigenvalues stay fixed'); p.add_argument('--rem_check', type=int, default=0, help='kronqf: one extra forward after the budget rescale to measure the REALISED batch output change (emitted when > 3x the budget or at diag steps)'); p.add_argument('--rem_iter', type=int, default=0, help='kronqf: re-measure after the budget rescale and rescale the remaining step again, up to this many times, until the realised change is within 1.5x the budget (the one-forward rescale is a linear extrapolation)'); p.add_argument('--clip_grad', type=float, default=0.0, help='kronqf: clip the total gradient norm before the step (control: the sign step cannot see it)'); p.add_argument('--wd_gate', type=int, default=0, help='kronqf: decay per mode in the eigenbasis, gated by support: rate gamma (1 - s_k), s_k = clip(|C_k| / sqrt(EMA g_k^2) / q0, 0, 1); a mode the data pushes consistently is not decayed, so the learned weights need not inflate to hold it (item 57)'); p.add_argument('--wd_gate_q0', type=float, default=0.5, help='kronqf wd_gate: momentum SNR at which a mode counts as fully supported'); p.add_argument('--lr_track', type=int, default=0, help='kronqf: lr follows the output budget (scale x (budget / proposed change)^0.3 per step, bounded), so the proposed step sits at the budget instead of being undone; use with --wd_abs'); p.add_argument('--wd_abs', type=float, default=0.0, help='kronqf: decoupled weight decay per step as its own constant (at full lr; follows the lr schedule), in place of lr x --wd; the output budget sets the step, so lr no longer does'); p.add_argument('--u_decay', type=float, default=0.0, help='kronqf: per-step shrink of the log push weight toward --u_floor, u -= u_decay (u - u_floor): the hypergradient (next-batch agreement with the last push) has zero mean on a mode whose push does not transfer, so without a shrink u random-walks; with it a weight above the floor needs sustained agreement (REPORT 61 item 51)'); p.add_argument('--u_floor', type=float, default=-2.3, help='kronqf u_decay: the floor of the log weight (w = exp(u_floor), default 0.1)'); p.add_argument('--u_clamp', type=float, default=4.6, help='clamp on the log push weight u (push w = exp(u) in [e^-c, e^c])'); p.add_argument('--xfold', type=int, default=0, help='kronqf: cross-fitting (item 53): split the training set into two contiguous halves (folds), alternate batches between them, keep a momentum per fold, and log per lambda decile the agreement of the batch gradient with the same fold\'s and the other fold\'s momentum sign and with a held-out gradient (every --xfold_every steps)'); p.add_argument('--xfold_rule', type=int, default=0, help='kronqf xfold: 1 = the learned-weight hypergradient correlates the batch gradient with the push rebuilt from the OTHER fold\'s momentum (no frozen-sample term); 0 = diagnostic only'); p.add_argument('--xfold_every', type=int, default=10); p.add_argument('--xfold_nmode', type=int, default=262144); p.add_argument('--rot_hp', type=int, default=0, help='kronqf: the two activation rotations of the rotated forward pass in full fp32 under TF32'); p.add_argument('--refresh_hp', type=int, default=0, help='kronqf: run the basis refresh (new-basis products, weight and state transports) in full fp32 under TF32'); p.add_argument('--reorth_transport', type=int, default=0, help='kronqf: transform the rotated weights with the re-orthonormalisation factor so the function is unchanged'); p.add_argument('--orig', type=int, default=0, help='kronqf: weights in ordinary coordinates (kronq_orig.KronQOrig): fp32 master weights, statistics in ordinary coordinates, bases recomputed from the statistics at each refresh, only the optimizer state transported; the gradient is rotated in and the update out each step (reference configuration only)'); p.add_argument('--orig_hp', type=str, default='', help='kronqf --orig 1: comma list of parts run in full fp32 while the network stays TF32: rot (gradient in / update out), stats (factor statistics), refresh (subspace iteration)'); p.add_argument('--qr_guard', type=int, default=0, help='kronqf: check each Cholesky-QR rotation for orthonormality (float64) and redo failing blocks by Householder QR in float64'); p.add_argument('--qr_tol', type=float, default=1e-5, help='kronqf qr_guard: max |V^T V - I| accepted (float32 working precision at blocks of 256)'); p.add_argument('--hyper_budget', type=int, default=0, help='kronqf: differentiate the learned-weight hypergradient through the binding output budget: the step taken is kept x proposed, and raising u_k shrinks every mode by d log rho / d u_k ~ lam_k D_k^2 / sum lam D^2; the correction is zero-sum over modes, so the weights cannot all inflate against the budget'); p.add_argument('--spike_diag', type=int, default=0, help='kronqf: from this step on, per step on a fixed probe batch (512 validation samples): the function change across each basis refresh, V / U orthogonality, re-orthonormalisation events, proposed / realised output change, max learned weight, probe loss; prints the record when the probe loss jumps (0 = off)')
p.add_argument('--gmask', type=float, default=0.0, help='>0: push only modes with |G_ij| > gmask * rms(G) (gradient-energy mask, basis independent)')
p.add_argument('--bcurv', type=int, default=0, help='1: live mask and GN cap from the CURRENT batch Kronecker curvature (extra backward per step)')
p.add_argument('--rem', type=float, default=0.0, help='>0: scale the whole step so that ||f(theta+d) - f(theta)|| <= rem * ||E|| on the batch (extra forward per step)')
p.add_argument('--rem_ctrl', type=float, default=0.0, help='>0: two-sided controller: scale the whole step by a running factor so that the measured output change '
               '||f(theta+d) - f(theta)|| / ||E|| on the batch is held at this value (replaces --rem and disables the lr decay)')
p.add_argument('--mom_adapt', type=int, default=0, help='kronqf: per-mode momentum window T_k = clip((v - m^2)/m^2, T_min, T_max) from the mode\'s online SNR; beta_k = 1 - 1/T_k'); p.add_argument('--mom_snr_beta', type=float, default=0.99, help='kronqf mom_adapt: EMA factor of the per-mode signal^2 estimate'); p.add_argument('--mom_T_min', type=float, default=2.0); p.add_argument('--mom_T_max', type=float, default=1000.0); p.add_argument('--alloc2_oneshot', type=int, default=0, help='kronqf alloc2: T_eff = 1 (the completion step, then the budget sets the length)'); p.add_argument('--hyper_rule', default='idbd', choices=['idbd', 'signcorr'], help='kronqf: per-mode weight update: one-step hypergradient (idbd) or the smoothed lag-1 sign correlation of the gradient (signcorr: u += rate * c, c = EMA of sign(g_t) sign(g_t-1))'); p.add_argument('--sc_beta', type=float, default=0.98); p.add_argument('--sc_rate', type=float, default=0.05); p.add_argument('--track', type=int, default=0, help='kronqf: basis-tracking diagnostics (tracking.py) at eval steps that are multiples of --track_every'); p.add_argument('--track_every', type=int, default=500); p.add_argument('--preflight', type=int, default=0, help='kronqf: set block / S_mode / rem from three measurements at step 0 (preflight.py) before training'); p.add_argument('--cap_L', type=int, default=0, help='kronqf: divide the Gauss-Newton bound by the number of layers (1) or not (0)'); p.add_argument('--decay', default='linear', choices=['linear', 'none', 'cosine'], help='learning-rate schedule'); p.add_argument('--fused', type=int, default=0, help='kronqf: torch.compile-fused per-layer update for the reference configuration (hyper + cap + compress + sign)'); p.add_argument('--S_every', type=int, default=1, help='kronqf: refresh the S side only every k-th refresh of the layer'); p.add_argument('--cholqr', type=int, default=1, help='kronqf: Cholesky-QR2 in the subspace iteration (0 = batched QR)'); p.add_argument('--A0_fixed', type=int, default=0, help='kronqf T3: freeze the input layer\'s A eigenbasis after this many refreshes (0 = off)'); p.add_argument('--S_identity', type=int, default=0, help='kronqf T1: no S basis on any layer (per-unit diagonal from a probe at refresh steps only; no probe backward otherwise)'); p.add_argument('--A_identity', type=int, default=0, help='kronqf T2: no A basis either (sign in weight coordinates; diagonal curvature for the cap)'); p.add_argument('--turb_cache', type=str, default=os.path.expandvars('$SCRATCH/l63_held_rough/data/turb64_lead10.npz'), help='turb: cache from make_turb_cache.py'); p.add_argument('--rem_anchor', default='batch', choices=['batch', 'init', 'min'], help='kronqf: the output budget is a fraction of the current batch residual norm (batch), of the residual norm at step 1 (init), or of the smaller of the two (min: no growth loop, still shrinks with progress)'); p.add_argument('--turb_h5', type=str, default='', help='turb: stream the full-resolution trajectory from this HDF5 (omega, frames x 256 x 256) instead of a cache: whole 1024-frame chunks in shuffled order into a rolling buffer of --h5_buffer chunks, batches drawn from the buffer; train frames [--h5_train0, --h5_train1), validation / rollout frames from --h5_test0'); p.add_argument('--h5_train0', type=int, default=20000); p.add_argument('--h5_train1', type=int, default=420000); p.add_argument('--h5_test0', type=int, default=420000); p.add_argument('--h5_lead', type=int, default=10); p.add_argument('--h5_buffer', type=int, default=16); p.add_argument('--turb_ntrain', type=int, default=0, help='turb: use only the first n training pairs (0 = all)'); p.add_argument('--turb_onepass', type=int, default=0, help='turb: sample without replacement through a random permutation (single pass; wraps with a new permutation if steps x batch exceeds the slab, and the number of passes is logged)'); p.add_argument('--turb_cpu', type=int, default=0, help='turb: keep the training pairs in pinned CPU memory and transfer each batch (full-resolution caches that do not fit the GPU)'); p.add_argument('--turb_target', default='delta', choices=['delta', 'direct'], help='turb: predict the normalised increment omega(t+lead) - omega(t) (the rough target; the Euler step residual) or the next state itself (direct; the smooth control)'); p.add_argument('--problem', default='field', choices=['field', 'coord', 'turb'], help='field: the online L63-like field problem (default); coord: coordinate-network image fitting (inputs (x, y) in [-1, 1]^2, outputs the pixel values; the literature\'s rough-target benchmark)'); p.add_argument('--image', type=str, default='', help='coord: image file (png); grayscale or RGB'); p.add_argument('--lowpass', type=int, default=0, help='coord: keep only the lowest k x k Fourier modes of the image (smooth control); 0 = full image (rough)'); p.add_argument('--ff', type=int, default=0, help='coord: Fourier-feature input encoding with this many frequencies per axis (0 = raw coordinates)'); p.add_argument('--slow_adapt', type=int, default=0, help='kronqf: slow adaptation of budget / kappa / regime from measurement windows (slow_adapt.py)'); p.add_argument('--sa_every', type=int, default=250, help='slow_adapt: window period in steps'); p.add_argument('--sa_win', type=int, default=40, help='slow_adapt: window length in steps'); p.add_argument('--sa_thresh', type=float, default=20.0, help='slow_adapt: concentration of the residual on the true kernel top-32 directions over the uniform share (fraction x N / 32) at or above which the regime is smooth (field at init: rough 8, smooth 53)'); p.add_argument('--sa_cap', type=int, default=0, help='slow_adapt: use the held-out break-even only as a CAP on the fixed budget: budget_t = min(rem, sa_kappa_max x 2 c_t); no regime switch'); p.add_argument('--sa_measure', type=int, default=0, help='slow_adapt: measurement only (windows, kappa over horizons W, batch / held-out output-change ratio); no budget or regime change'); p.add_argument('--sa_kappa_max', type=float, default=1.0); p.add_argument('--sa_rem_min', type=float, default=0.03); p.add_argument('--sa_rem_max', type=float, default=0.5); p.add_argument('--kappa_diag', type=str, default='', help='START,LEN: reversal-fraction diagnostic (mechanism.KappaDiag) over LEN steps from START'); p.add_argument('--rem_val_every', type=int, default=1, help='kronqf rem_val_track: measure the held-out alignment every k steps; the batch output change is held to the target every step'); p.add_argument('--rem_val_track', type=float, default=0.0, help='kronqf: budget on a fresh batch that tracks the held-out break-even: rem_t = m x 2 x EMA(alignment) (m ~ 0.8); two extra forwards'); p.add_argument('--ls_val', type=int, default=0, help='kronqf: exact line search along the step on a fresh batch (alpha in [0, 1]); the derived length, no constant'); p.add_argument('--rem_val', type=float, default=0.0, help='kronqf: output-change budget measured on a FRESH batch each step (cross-kernel effect); two extra forwards'); p.add_argument('--zbud', type=str, default='', help='kronqf: per-layer pre-activation budget: scale a hidden layer\'s step so that ||dz|| / ||z|| on the batch <= zbud (the measured per-layer radius)'); p.add_argument('--adam_fair', type=int, default=0, help='kronqf rule adam: apply the learned weight and the cap to the Adam rule too (fair comparison with the sign push)'); p.add_argument('--wrule', default='learned', choices=['learned', 'derived'], help='kronqf: per-mode weight: learned (hypergradient) or derived from the Kronecker SNR (MECHANISM.md: e_k erf(SNR_k/sqrt2)/s_k, normalised to median 1)'); p.add_argument('--wrule_min', type=float, default=0.1); p.add_argument('--wrule_max', type=float, default=10.0); p.add_argument('--acf', type=str, default='', help='kronqf: comma-separated steps at which to record the rotated gradient on 200 modes per lambda decile for --acf_len steps (basis held) and emit its autocorrelation'); p.add_argument('--acf_len', type=int, default=64); p.add_argument('--mech', type=int, default=0, help='1: per-step mechanism diagnostics (mechanism.py) every --mech_every steps'); p.add_argument('--mech_every', type=int, default=250); p.add_argument('--refresh_min', type=int, default=1, help='kronqf: floor on the adaptive refresh period'); p.add_argument('--radius_scan', type=str, default='', help='kronqf: comma-separated steps at which to scan the Taylor radius along several directions (diag)'); p.add_argument('--check_curv', type=int, default=0, help='kronqf: exact autograd check of the residual curvature on a few modes (diag)'); p.add_argument('--alloc2', type=int, default=0, help='kronqf: LOOKAHEAD_THEORY Thm 7 step: ridge with the full curvature lam + c on convex modes, full push (box) on concave ones; no cap/budget/hyper'); p.add_argument('--curv', type=int, default=0, help='kronqf: compute the residual curvature c per mode (for the diagnostics) without using it'); p.add_argument('--cfac', type=float, default=1.0, help='kronqf alloc2: multiplier on the residual curvature (0 = frozen-GN ridge control)'); p.add_argument('--box', type=float, default=1.0, help='kronqf alloc2: per-mode box in units of lr eta; >1 lets the sphere budget sum D^2 <= N bind')
p.add_argument('--alloc', type=int, default=0, help='1: derived per-mode allocation in place of the sign push: D = C / (lam + gamma) / T_rem with gamma solved so that '
               'the layer step length over the remaining T_rem steps equals the budget (T_rem R)^2; no cap, no hypergradient, no live mask')
p.add_argument('--sphere', type=float, default=0.0, help='>0: Euclidean step. Each layer\'s direction is scaled to Frobenius length R_l, and R_l is set by a '
               'controller holding the measured relative Taylor remainder r_f = ||f(th+d) - f(th) - J d|| / ||J d|| of that layer\'s step at this value '
               '(one jvp + one forward, round-robin over layers every --sphere_every steps). The lr decay is replaced by decaying the target.')
p.add_argument('--sphere_every', type=int, default=10)
p.add_argument('--stats_every', type=int, default=0, help='accumulate the factor statistics every k steps (0 = only on refresh steps, the old behaviour)')
p.add_argument('--ekfac', type=int, default=0, help='1: per-mode curvature = EMA of the exact GN diagonal in the Kronecker basis (same-sample pairing), used in the cap and live mask')
p.add_argument('--rot_once', type=int, default=0, help='1: keep the momentum in the rotated basis (exact block transport at refresh): one rotation in, one out per step')
p.add_argument('--tf32', type=int, default=0, help='1: allow TF32 matmuls (tensor cores) for every method')
p.add_argument('--stats_tf32', type=int, default=0, help='kronq_main (TEST): the factor statistics in TF32 (rest of the basis work stays fp32)')
p.add_argument('--eig_iters', type=int, default=0, help='>0: warm-started subspace iteration (k QR steps per block) instead of eigh after the first refresh')
p.add_argument('--adapt_refresh', type=float, default=0.0, help='>0: error-controlled refresh interval: e = |sum|Gr_new| - sum|Gr_old|| / sum|Gr_new| at a refresh, R <- R clip(kappa/e, 1/2, 2) in [2, 200]')
p.add_argument('--rule', default='sign', choices=['sign', 'adam'], help='kronqf: sign push (KronQ) or the Adam rule in the Kronecker basis (ks_adam)')
p.add_argument('--S_mode', default='mc', choices=['mc', 'emp'], help='kronqf: backprop factor from the MC probe or the empirical signal (rescaled to the GN trace once)')
p.add_argument('--last_S', default='stats', choices=['stats', 'identity'], help='kronqf: output layer S factor from statistics or identity')
p.add_argument('--qa', type=float, default=0.0, help='kronqf: input-side weight exponent on every hidden layer, w *= (alpha_j / alpha_max)^(qa/2) (TRUST_REGION: -1 = equal pre-activation change per mode)'); p.add_argument('--q_floor', type=float, default=1e-4, help='kronqf: floor on alpha_j / alpha_max (and lam / lam_max) in the weight exponents'); p.add_argument('--q_in', type=float, default=0.0, help='kronqf: per-mode weight exponent on the INPUT layer only (decile scan: its box radius goes as 1/leverage, so -1 = equal output change per mode)'); p.add_argument('--q', type=float, default=0.0, help='kronqf: fixed per-mode weight (lam/lam_max)^(q/2) when --hyper 0')
p.add_argument('--b1', type=float, default=0.9); p.add_argument('--eps', type=float, default=1e-8); p.add_argument('--cap', type=int, default=0, help='kronqf: per-mode completion cap; REMOVED from the method (user, 2026-10-14): default off, kept only to reproduce old runs')
p.add_argument('--centred', type=int, default=0, help='1: train f(x) - f_0(x) with f_0 the frozen initial network (one extra forward per step)')
p.add_argument('--horizon', type=float, default=1.0, help='kronqf hypergradient: eligibility-trace horizon (1 = one-step)')
p.add_argument('--hyper_shape', type=int, default=0, help='kronqf: 1 = learn the per-mode shape only (mean of u removed)')
p.add_argument('--sign_floor', type=float, default=0.0, help='kronqf: soft sign C / (|C| + floor max|C|) instead of sign(C)')
p.add_argument('--topk', type=int, default=0, help='kronqf: push only the k modes with the largest curvature per layer (0 = all live)')
p.add_argument('--lr_kappa', type=float, default=0.0, help='kronqf: per-layer step multiplier eta_l from the measured function-space remainder, held at kappa (KronQ2 --lr_kappa)')
p.add_argument('--check_every', type=int, default=10)
p.add_argument('--eig_dtype', default='float32', choices=['float32', 'float64'], help='kronqf: dtype of the block eigendecompositions (float64 makes the null-mode exclusion real)')
p.add_argument('--eig_adapt', type=int, default=0, help='kronqf: kronsign per-layer refresh period by basis overlap (x2 above 0.99 up to --eig_max, /2 below 0.9)')
p.add_argument('--eig_max', type=int, default=80)
p.add_argument('--dprev_bits', type=int, default=0, help='1: store the previous step as int8 signs and reconstruct its magnitude from the current push weight (hypergradient state 0.25 P instead of 0.5-1 P)')
p.add_argument('--gnls', type=int, default=0, help='1: per-layer line search of the sign step against the EXACT per-sample GN curvature on the batch, '
               'q = (2/(m NOUT)) sum_x (gz(x)^T dW a(x))^2 (needs --bcurv-style per-sample gz; one matmul per layer); scale = min(1, g.D / (lr q))')
p.add_argument('--diag', type=int, default=0, help='1: at every eval step log per layer the u distribution, clamp fraction, cap-active fraction, '
               'step energy on the lowest decile of modes by Kronecker eigenvalue, weight norm, and hidden-activation saturation')
# --preset current: the method as decided (OPTIMIZER_PLAN 2b, user 2026-10-14), in ONE place so no fix is left out by a launcher. Sets
# defaults only; an option given explicitly on the command line still wins. Decay per step (README, measured 2026-10-15): turbulence
# 400k --lr 1e-4 --wd_abs 1e-2; the rough field --lr 1e-3 --wd_abs 5e-3 (next to an instability).
PRESETS = {'current': dict(opt='kronq_main', block=256, mom_bf16=1, stats_every=1, eig_iters=2, refresh=20, adapt_refresh=0.1, refresh_min=5,
                           reltol=1e-12, tf32=1, cap=0, rem=0.0)}   # kronq_main.KronQ: the main optimizer; everything else is in its file
p.add_argument('--preset', type=str, default='', choices=[''] + sorted(PRESETS), help='set the full configuration of a named version of the method (explicit options override it)')
for _a in p._actions:
    if _a.dest == 'opt': _a.required = False      # required unless a preset supplies it (checked below)
_pre, _ = p.parse_known_args()
if _pre.preset: p.set_defaults(**PRESETS[_pre.preset])
a = p.parse_args()
if a.opt is None: p.error('--opt is required (or use --preset)')
import subprocess
try: GIT = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
except Exception: GIT = 'unknown'
torch.backends.cuda.matmul.allow_tf32 = bool(a.tf32); torch.backends.cudnn.allow_tf32 = bool(a.tf32)
if a.tf32: torch.set_float32_matmul_precision('high')
DEV = 'cuda' if torch.cuda.is_available() else 'cpu'; torch.manual_seed(a.seed)
if a.problem == 'field':
    G = 16; NIN = NOUT = G * G
    kx = torch.fft.fftfreq(G, device=DEV) * G; KX, KY = torch.meshgrid(kx, kx, indexing='ij'); K2 = KX ** 2 + KY ** 2
    AMP = (1 + K2) ** -2.0; PK = (K2 ** a.p) if a.p > 0 else None
    def draw(m, gen):
        z = torch.complex(torch.randn(m, G, G, device=DEV, generator=gen), torch.randn(m, G, G, device=DEV, generator=gen))
        u = torch.fft.ifft2(z * AMP).real; u = u / u.std(dim=(1, 2), keepdim=True)
        v = torch.fft.ifft2(torch.fft.fft2(u) * PK).real if PK is not None else u.clone(); v = v / v.std(dim=(1, 2), keepdim=True)
        return u.reshape(m, -1).float(), torch.tanh(2 * v).reshape(m, -1).float()
elif a.problem == 'turb' and a.turb_h5:   # 2D turbulence, full resolution, streamed from the HDF5 trajectory (no cache)
    import h5py, threading, queue
    _H5 = h5py.File(a.turb_h5, 'r'); _OM = _H5['omega']; TLEAD = a.h5_lead; _CH = _OM.chunks[0] if _OM.chunks else 1024
    _starts = np.arange(((a.h5_train0 + _CH - 1) // _CH) * _CH, a.h5_train1 - _CH - TLEAD + 1, _CH)    # chunk-aligned windows inside the train range
    _rs = np.random.default_rng(1000 + a.seed)
    _st = np.concatenate([_OM[c:c + 256].reshape(256, -1) for c in _rs.choice(_starts, 8, replace=False)]).astype(np.float64)
    TM, TS = float(_st.mean()), float(_st.std())
    def _pairs(c0):                     # a whole chunk (plus the lead) -> normalised (x, y) rows, y = increment or next state
        fr = (torch.from_numpy(np.asarray(_OM[c0:c0 + _CH + TLEAD], dtype=np.float32)) - TM) / TS; fr = fr.reshape(fr.shape[0], -1)
        x = fr[:-TLEAD]; y = fr[TLEAD:] - x if a.turb_target == 'delta' else fr[TLEAD:]
        return x, y
    _x0, _y0 = _pairs(int(_starts[0])); YSC = float(_y0.std())
    _KB = a.h5_buffer; NIN = NOUT = _x0.shape[1]; NTR = len(_starts) * _CH
    XB = torch.empty(_KB * _CH, NIN).pin_memory(); YB = torch.empty(_KB * _CH, NOUT).pin_memory()
    _q = queue.Queue(maxsize=4); H5STAT = {'chunks': 0, 'passes': 0.0, 'wait': 0.0}
    def _loader():
        rng = np.random.default_rng(2000 + a.seed)
        while True:
            for c0 in rng.permutation(_starts):
                x, y = _pairs(int(c0)); _q.put((x, y / YSC))
    threading.Thread(target=_loader, daemon=True).start()
    for k in range(_KB):                 # fill the buffer
        x, y = _q.get(); XB[k * _CH:(k + 1) * _CH] = x; YB[k * _CH:(k + 1) * _CH] = y
    H5STAT['chunks'] = _KB; _repl = max(1, int(round(_CH / a.batch)))           # one new chunk per CH/B steps: each pair drawn about once per pass
    _slot = [0]; _gs = torch.Generator(device='cpu'); _gs.manual_seed(1000 + a.seed); _calls = [0]
    _vf = (torch.from_numpy(np.asarray(_OM[a.h5_test0:a.h5_test0 + a.nval + TLEAD * (a.rollout + 1) + 1], dtype=np.float32)) - TM) / TS
    _vf = _vf.reshape(_vf.shape[0], -1); XVA = _vf[:-TLEAD].to(DEV)
    YVA = ((_vf[TLEAD:] - _vf[:-TLEAD]) if a.turb_target == 'delta' else _vf[TLEAD:]).to(DEV) / YSC; del _vf, _st
    XTR, YTR = XB, YB                   # views for the code that reads a few training rows (roughness probe)
    def draw(m, gen):
        _calls[0] += 1
        if _calls[0] % _repl == 0:      # rotate one chunk of the buffer
            t0_ = time.time(); x, y = _q.get(); H5STAT['wait'] += time.time() - t0_
            s0 = _slot[0] * _CH; XB[s0:s0 + _CH] = x; YB[s0:s0 + _CH] = y; _slot[0] = (_slot[0] + 1) % _KB; H5STAT['chunks'] += 1
        idx = torch.randint(0, _KB * _CH, (m,), generator=_gs)
        return XB[idx].to(DEV, non_blocking=True), YB[idx].to(DEV, non_blocking=True)
    print(f'h5 stream: {len(_starts)} chunks of {_CH} pairs ({NTR} pairs), buffer {_KB} chunks, mean {TM:.4g} std {TS:.4g}, YSC {YSC:.4g}, val {XVA.shape[0]} frames', flush=True)
elif a.problem == 'turb':               # 2D turbulence one-step emulator (Flop_Constrained_Temporal_Scaling data, coarsened; make_turb_cache.py)
    Z = np.load(a.turb_cache); TM, TS = float(Z['mean']), float(Z['std']); TLEAD = int(Z['lead']); TDEV = 'cpu' if a.turb_cpu else DEV
    def prep(x, y, dev):
        x = (torch.tensor(x, device=dev) - TM) / TS; y = (torch.tensor(y, device=dev) - TM) / TS
        if a.turb_target == 'delta': y = y - x
        return x.reshape(x.shape[0], -1), y.reshape(y.shape[0], -1)
    if a.turb_ntrain:                   # first n pairs (matched data size across resolutions); copies, so the full slab is freed
        Z = {k: (Z[k][:a.turb_ntrain].copy() if k in ('xtr', 'ytr') else Z[k]) for k in Z.files}
    XTR, YTR = prep(Z['xtr'], Z['ytr'], TDEV); XVA, YVA = prep(Z['xva'], Z['yva'], DEV); del Z
    YSC = float(YTR.std()); YTR = YTR / YSC; YVA = YVA / YSC              # unit-variance target either way
    if a.holdout > 0:                   # the last fraction of the training pairs, never trained on (online decay hypergradient)
        _nh = int(a.holdout * XTR.shape[0]); XH, YH = XTR[-_nh:].to(DEV), YTR[-_nh:].to(DEV); XTR, YTR = XTR[:-_nh], YTR[:-_nh]
    if a.turb_cpu and DEV == 'cuda': XTR = XTR.pin_memory(); YTR = YTR.pin_memory()
    NIN = NOUT = XTR.shape[1]; NTR = XTR.shape[0]
    gcpu = torch.Generator(device='cpu'); gcpu.manual_seed(1000 + a.seed)
    PERM = {'p': torch.randperm(NTR, generator=gcpu), 'i': 0, 'passes': 0}
    def draw(m, gen):
        if a.turb_onepass:
            if PERM['i'] + m > NTR: PERM['p'] = torch.randperm(NTR, generator=gcpu); PERM['i'] = 0; PERM['passes'] += 1
            idx = PERM['p'][PERM['i']:PERM['i'] + m]; PERM['i'] += m
            idx_d = idx if a.turb_cpu else idx.to(DEV)
            return (XTR[idx].to(DEV, non_blocking=True), YTR[idx].to(DEV, non_blocking=True)) if a.turb_cpu else (XTR[idx_d], YTR[idx_d])
        if a.turb_cpu:
            idx = torch.randint(0, NTR, (m,), generator=gcpu)
            return XTR[idx].to(DEV, non_blocking=True), YTR[idx].to(DEV, non_blocking=True)
        idx = torch.randint(0, NTR, (m,), device=DEV, generator=gen)
        return XTR[idx], YTR[idx]
else:                                   # coordinate-network image fitting (implicit neural representation)
    from PIL import Image
    IMG = torch.tensor(np.asarray(Image.open(a.image)), dtype=torch.float32, device=DEV) / 255.0
    if IMG.ndim == 2: IMG = IMG[..., None]
    H, Wd, CH = IMG.shape
    if a.lowpass > 0:                   # smooth control: keep the lowest k x k Fourier modes
        Fi = torch.fft.fft2(IMG, dim=(0, 1)); k = a.lowpass; mask = torch.zeros(H, Wd, device=DEV)
        mask[:k, :k] = 1; mask[:k, -k:] = 1; mask[-k:, :k] = 1; mask[-k:, -k:] = 1
        IMG = torch.fft.ifft2(Fi * mask[..., None], dim=(0, 1)).real
    IMG = (IMG - IMG.mean()) / IMG.std()
    ys, xs = torch.meshgrid(torch.linspace(-1, 1, H, device=DEV), torch.linspace(-1, 1, Wd, device=DEV), indexing='ij')
    COORDS = torch.stack([xs.reshape(-1), ys.reshape(-1)], 1); PIX = IMG.reshape(-1, CH); NPIX = COORDS.shape[0]
    def encode(c):
        if a.ff <= 0: return c
        fr = 2.0 ** torch.arange(a.ff, device=DEV) * math.pi; ang = c[:, :, None] * fr[None, None, :]
        return torch.cat([c, torch.sin(ang).reshape(c.shape[0], -1), torch.cos(ang).reshape(c.shape[0], -1)], 1)
    NIN = encode(COORDS[:2]).shape[1]; NOUT = CH
    def draw(m, gen):
        idx = torch.randint(0, NPIX, (m,), device=DEV, generator=gen)
        return encode(COORDS[idx]), PIX[idx]
FOLD = {'t': 0, 'last': 0}; SDH = []; SDMIN = [float('inf'), -10 ** 9]
if a.xfold:                             # two folds = two contiguous halves of the training set in storage order (blocked: correlated neighbours stay in one fold)
    if a.problem == 'turb':
        _H = NTR // 2; FP = [{'lo': 0, 'n': _H}, {'lo': _H, 'n': NTR - _H}]
        for fp in FP: fp['p'] = torch.randperm(fp['n'], generator=gcpu) + fp['lo']; fp['i'] = 0
        def draw(m, gen):
            f = FOLD['t'] % 2; FOLD['t'] += 1; FOLD['last'] = f; fp = FP[f]
            if fp['i'] + m > fp['n']: fp['p'] = torch.randperm(fp['n'], generator=gcpu) + fp['lo']; fp['i'] = 0; PERM['passes'] += 0.5
            idx = fp['p'][fp['i']:fp['i'] + m]; fp['i'] += m
            if a.turb_cpu: return XTR[idx].to(DEV, non_blocking=True), YTR[idx].to(DEV, non_blocking=True)
            idx = idx.to(DEV); return XTR[idx], YTR[idx]
    else:                               # fresh data every draw: the fold is a label only (the rule must reduce to the reference)
        _draw_nf = draw
        def draw(m, gen):
            f = FOLD['t'] % 2; FOLD['t'] += 1; FOLD['last'] = f; return _draw_nf(m, gen)
gtrain = torch.Generator(device=DEV); gtrain.manual_seed(1000 + a.seed)
gval = torch.Generator(device=DEV); gval.manual_seed(999); Xv, Yv = (XVA[:a.nval], YVA[:a.nval]) if a.problem == 'turb' else draw(a.nval, gval)
if a.whiten != '0':                     # fixed input transform from the data covariance (item 52: is the rough result mostly input whitening?)
    gw = torch.Generator(device=DEV); gw.manual_seed(777)
    Xw = XTR[:65536].to(DEV) if a.problem == 'turb' else draw(65536, gw)[0]
    MU_W = Xw.mean(0, keepdim=True); Xc = Xw - MU_W; COV = (Xc.T @ Xc) / Xc.shape[0]; ew, Uw = torch.linalg.eigh(COV.double()); ew, Uw = ew.float().flip(0), Uw.float().flip(1)
    scale = (1.0 / ew.clamp(min=a.whiten_floor * float(ew.max())).sqrt()) if a.whiten == 'full' else torch.ones_like(ew)
    WH = Uw * scale[None, :]; del Xw, Xc, COV
    print(f"whiten {a.whiten}: input covariance eigenvalues top {float(ew[0]):.3g} median {float(ew.median()):.3g} min {float(ew[-1]):.3g}; floor {a.whiten_floor * float(ew.max()):.3g}; scaling range {float(scale.min()):.3g}-{float(scale.max()):.3g}", flush=True)
    _draw_raw = draw
    def draw(m, gen):
        x, y = _draw_raw(m, gen); return (x - MU_W) @ WH, y
    Xv = (Xv - MU_W) @ WH

dims = [NIN] + [a.width] * a.depth + [NOUT]
torch.manual_seed(a.seed)
lins = torch.nn.ModuleList([torch.nn.Linear(dims[i], dims[i + 1]) for i in range(len(dims) - 1)]).to(DEV)
L1 = len(lins); P = sum(q.numel() for q in lins.parameters())
acts_cache = [None] * L1; zs_cache = [None] * L1
lins0 = None
if a.centred:
    import copy
    lins0 = copy.deepcopy(lins)
    for q in lins0.parameters(): q.requires_grad_(False)
KQ = None; KR = None
if a.opt == 'krylov':
    from krylov_step import KrylovStep
    KR = KrylovStep(lins, a, DEV, torch.nn.functional.gelu)
if a.opt in ('kronq_main', 'kronm_main', 'kronqx'):   # THE MAIN OPTIMIZER (kronq_main.py); the research options are refused, not ignored
    _REMOVED = ('rem', 'cap', 'slow_adapt', 'xfold', 'u_decay', 'hyper_budget', 'wd_gate', 'lr_track', 'rem_check', 'rem_iter', 'clip_grad', 'rem_val',
                'ls_val', 'rem_val_track', 'zbud', 'spike_diag', 'mech', 'wd', 'orig', 'orig_hp', 'refresh_hp', 'reorth_transport', 'rot_hp', 'preflight',
                'alloc', 'alloc2', 'sphere', 'ekfac', 'gnls', 'mom_adapt', 'S_identity', 'A_identity', 'freeze_after', 'track', 'acf', 'kappa_diag',
                'radius_scan', 'check_curv', 'lr_kappa', 'rem_ctrl', 'qr_guard')
    _bad = [k for k in _REMOVED if getattr(a, k, 0) not in (0, 0.0, '', None, False)] + (['rule'] if a.rule != 'sign' else [])
    if _bad: p.error(f'--opt kronq_main is the main optimizer only; these research options are not part of it: {_bad} (decay: use --wd_abs)')
    from kronq_main import KronQ
    if a.opt == 'kronm_main':                         # TEST variant: per-mode heavy-ball momentum in KronQ's basis (kronm_main.py)
        import functools; from kronm_main import KronM; KronQ = functools.partial(KronM, rule=a.km_rule, beta_max=a.km_beta_max)
    if a.opt == 'kronqx':                             # TEST variants of the curvature statistics (kronqx.py)
        import functools; from kronqx import KronQX; KronQ = functools.partial(KronQX, mode=a.kx_mode, s_every=a.kx_s_every, probe_rows=a.kx_probe_rows, kfra_every=a.kx_kfra_every, s_beta=(a.kx_s_beta if a.kx_s_beta >= 0 else None), tail_rot=bool(a.kx_tail_rot), u_smooth=a.kx_u_smooth, s_noise_rows=a.kx_s_noise_rows, probe_layers=a.kx_probe_layers, s_rw_rows=a.kx_s_rw_rows, out_identity=bool(a.kx_out_identity), s_lag=bool(a.kx_s_lag), decay_mode=a.kx_decay, decay_cut=a.kx_decay_cut, decay_floor=a.kx_decay_floor, hyper_beta=a.kx_hyper_beta, hyper_init=a.kx_hyper_init, hyper_src=a.kx_hyper_src, clamp_target=a.kx_clamp_target, clamp_rate=a.kx_clamp_rate, uq_target=a.kx_uq_target, uq_layer=a.kx_uq_layer, uq_gain=a.kx_uq_gain, uq_to=a.kx_uq_to)
    make_KQ = lambda lins_, a_: KronQ(lins_, torch.nn.functional.gelu, NOUT, lambda shape: torch.randint(0, 2, shape, device=DEV, generator=gtrain).float() * 2 - 1,
                                      a_.lr, DEV, block=a_.block, b1=a_.b1, beta_u=a_.beta_u, u_clamp=a_.u_clamp, reltol=a_.reltol, beta_stats=a_.beta_stats,
                                      eig_iters=a_.eig_iters, refresh=a_.refresh, adapt_refresh=a_.adapt_refresh, refresh_min=a_.refresh_min,
                                      stats_every=a_.stats_every, weight_decay=a_.wd_abs, mom_bf16=bool(a_.mom_bf16), stats_tf32=bool(a_.stats_tf32))
    KQ = make_KQ(lins, a)
    if a.opt == 'kronqx' and a.kx_log: KQ.log_refresh = True
    if a.opt == 'kronqx' and a.kx_phase > 0:
        KQ.phase_t = int(a.kx_phase * a.steps); KQ.rows_late = a.kx_rows_late if a.kx_rows_late >= 0 else None; KQ.noise_late = a.kx_noise_late if a.kx_noise_late >= 0 else None
    if a.opt == 'kronqx' and a.kx_explore: KQ.log_explore = True
    if a.opt == 'kronqx': KQ.hyper_every = a.kx_hyper_every; KQ.log_sat = bool(a.kx_sat); KQ.hyper_trace = bool(a.kx_hyper_trace); KQ.log_gstar = bool(a.kx_gstar); KQ.log_uq = bool(a.kx_uq); KQ.total_steps = a.steps
    if a.opt == 'kronqx' and a.kx_gsnr: KQ.log_gsnr = True; KQ.gsnr_every = a.kx_gsnr
    if a.opt == 'kronqx': KQ.slow_hold = a.kx_slow_hold; KQ.decay_sel = a.kx_decay_sel; KQ.prenorm = bool(a.kx_prenorm); KQ.fixnorm = bool(a.kx_fixnorm); KQ.anchor_rho = a.kx_anchor if a.kx_anchor > 0 else None
    if a.opt == 'kronqx' and a.kx_decay_layers: KQ.decay_layers = {int(x) for x in a.kx_decay_layers.split(',')}
    if a.opt == 'kronqx' and a.kx_norm_sched:
        _f, _ls = a.kx_norm_sched.split(':'); _fl = [json.loads(l_)['value'] for l_ in open(os.path.expandvars(_f)) if '"full_log"' in l_][-1]
        for _l in (int(x) for x in _ls.split(',')):
            _pts = sorted((q['t'], q['wnorm']) for q in _fl if q['l'] == _l); KQ.norm_sched[_l] = ([p_[0] for p_ in _pts], [p_[1] for p_ in _pts])
    if a.opt == 'kronqx' and a.kx_angular_layers: KQ.angular_layers = {int(x) for x in a.kx_angular_layers.split(',')}
    if a.opt == 'kronqx' and a.kx_ckpt: os.makedirs(a.kx_ckpt, exist_ok=True); CKPT_AT = {max(1, int(f * a.steps)) for f in [i / 10 for i in range(1, 11)]}
    GVAL = torch.Generator(device='cpu'); GVAL.manual_seed(7000 + a.seed)
    if a.opt == 'kronqx' and a.kx_rough:                 # pre-training roughness (no training step taken)
        _gr = torch.Generator(device='cpu'); _gr.manual_seed(4242)
        _R = ((torch.randint(0, 2, (8, NOUT), generator=_gr).float() * 2 - 1) / NOUT ** 0.5).to(DEV)
        if a.problem == 'turb': _xr, _yr = XTR[:1024].to(DEV).float(), YTR[:1024].to(DEV).float()
        else: _g2 = torch.Generator(device=DEV); _g2.manual_seed(4343); _xr, _yr = draw(1024, _g2)
        _K, _ev, _V, _c2 = KQ.kernel(_xr, _yr, _R); _tot = float(_c2.sum()); _ev = _ev.clamp(min=1e-300)
        ROUGH = dict(R32=float(_c2[32:].sum()) / _tot, R128=float(_c2[128:].sum()) / _tot, loglam_w=float((_c2 * torch.log(_ev / _ev[0])).sum()) / _tot,
                     lam1=float(_ev[0]), erank=float(_ev.sum() ** 2 / (_ev ** 2).sum()))
        print('roughness at init:', {k: round(v, 4) for k, v in ROUGH.items()}, flush=True)
    if a.opt == 'kronqx' and a.kx_dswitch: _f, _w = a.kx_dswitch.split(','); KQ.dswitch = (max(1, int(float(_f) * a.steps)), float(_w))
    if a.opt == 'kronqx' and a.kx_full: _a_, _b_ = a.kx_full.split(','); KQ.log_full = (int(float(_a_) * a.steps), int(float(_b_) * a.steps))
    GHOLD = torch.Generator(device='cpu' if a.problem == 'turb' else DEV); GHOLD.manual_seed(5000 + a.seed)
    if a.opt == 'kronqx' and a.kx_kdrift:
        _g = torch.Generator(device='cpu'); _g.manual_seed(4242)
        KQ.kd_spec = bool(a.kx_kd_spec); KQ.kdrift_every = a.kx_kdrift; KQ.kd_x, KQ.kd_y = Xv[:a.kx_kd_m].float(), Yv[:a.kx_kd_m].float()
        if a.kx_kd_train and a.problem == 'turb': KQ.kd_x, KQ.kd_y = XTR[:a.kx_kd_m].to(DEV).float(), YTR[:a.kx_kd_m].to(DEV).float()
        KQ.kd_r = ((torch.randint(0, 2, (a.kx_kd_nr, NOUT), generator=_g).float() * 2 - 1) / NOUT ** 0.5).to(DEV)
    if a.opt == 'kronqx' and a.kx_switch: _f, _p = a.kx_switch.split(','); KQ.switch = (max(1, int(float(_f) * a.steps)), int(_p))
if a.opt == 'kronqf':
    import kronq_fast; kronq_fast.CHOLQR = bool(a.cholqr)
    from kronq_fast import KronQFast
    if a.orig:                                         # the refactor: weights in ordinary coordinates (kronq_orig.py)
        from kronq_orig import KronQOrig as KronQFast
    make_KQ = lambda lins_, a_: KronQFast(lins_, a_, DEV, NOUT, torch.nn.functional.gelu, lambda shape: torch.randint(0, 2, shape, device=DEV, generator=gtrain).float() * 2 - 1)
    KQ = make_KQ(lins, a)
def forward0(x):
    h = x
    for l, lin in enumerate(lins0):
        z = lin(h); h = torch.nn.functional.gelu(z) if l < L1 - 1 else z
    return h
def forward(x, keep=False):
    if KQ is not None:
        y = KQ.forward(x, keep)
        return y - forward0(x) if lins0 is not None else y
    h = x
    for l, lin in enumerate(lins):
        if keep: acts_cache[l] = h
        z = lin(h)
        if keep: z.retain_grad(); zs_cache[l] = z
        h = torch.nn.functional.gelu(z) if l < L1 - 1 else z
    return h - forward0(x) if lins0 is not None else h
def mse(out, y): return ((out - y) ** 2).mean()
@torch.no_grad()
def val_mse():
    return float(sum(mse(forward(Xv[i:i + 1024]), Yv[i:i + 1024]) * len(Xv[i:i + 1024]) for i in range(0, len(Xv), 1024)) / len(Xv))
def nbytes(x): return x.numel() * x.element_size()

# ------------------------------------------------------------------ blocked / one-sided eigenbasis helpers
class Side:
    """EMA'd factor on one side of a layer: full / blocked (batched full blocks + one remainder block) / diagonal (dim > max_dim)."""
    def __init__(self, dim):
        self.dim = dim; self.diag = dim > a.max_dim
        b = a.block if 0 < a.block < dim else dim
        self.b, self.nf = b, dim // b; self.rem = dim - self.nf * b
        self.F = None; self.Fr = None; self.U = None; self.Ur = None; self.e = None
    def update(self, Z, beta):           # Z: samples x dim; factor = E[Z^T Z] (or its diagonal)
        m = Z.shape[0]
        if self.diag:
            new = (Z * Z).mean(0)
            if self.F is None: self.F = new
            else: self.F.mul_(beta).add_(new, alpha=1 - beta)
            return
        nb = self.nf * self.b; Zf = Z[:, :nb].reshape(m, self.nf, self.b)
        newF = torch.einsum('mkb,mkc->kbc', Zf, Zf) / m
        newR = (Z[:, nb:].T @ Z[:, nb:] / m) if self.rem else None
        if self.F is None: self.F, self.Fr = newF, newR
        else:
            self.F.mul_(beta).add_(newF, alpha=1 - beta)
            if self.rem: self.Fr.mul_(beta).add_(newR, alpha=1 - beta)
    def eig(self, iters=0):
        if self.diag: self.U = None; self.e = self.F.clamp(min=0).clone(); return
        if self.U is None or iters <= 0:
            ev, V = torch.linalg.eigh(self.F); self.U = V; e = ev.clamp(min=0).reshape(-1)
            if self.rem: evr, Vr = torch.linalg.eigh(self.Fr); self.Ur = Vr; e = torch.cat([e, evr.clamp(min=0)])
        else:                            # warm-started subspace iteration from the previous basis
            V = self.U
            for _ in range(iters): V, _ = torch.linalg.qr(torch.bmm(self.F, V))
            self.U = V; e = torch.einsum('kbc,kbd,kdc->kc', V, self.F, V).clamp(min=0).reshape(-1)
            if self.rem:
                Vr = self.Ur
                for _ in range(iters): Vr, _ = torch.linalg.qr(self.Fr @ Vr)
                self.Ur = Vr; e = torch.cat([e, torch.diagonal(Vr.T @ self.Fr @ Vr).clamp(min=0)])
        self.e = e
    def basis(self): return None if self.U is None else (self.U, self.Ur)
    def overlap(self, Bold, signed=False):   # per-block overlaps (new^T old): squared for second moments, signed for first moments
        if self.U is None or Bold is None: return None
        O = torch.bmm(self.U.transpose(1, 2), Bold[0]); Or = (self.Ur.T @ Bold[1]) if self.rem else None
        return (O, Or) if signed else (O * O, (Or * Or) if self.rem else None)
    def _apply(self, M, side, Bf, Br, transpose):
        """block-diagonal (Bf, Br) applied to M: side 'L' -> B @ M (rows), 'R' -> M @ B^T (columns); transpose=True uses B^T in place of B."""
        nb = self.nf * self.b
        if side == 'L':
            n = M.shape[1]; Mf = M[:nb].reshape(self.nf, self.b, n)
            out = torch.bmm(Bf.transpose(1, 2) if transpose else Bf, Mf).reshape(nb, n)
            if self.rem: out = torch.cat([out, (Br.T if transpose else Br) @ M[nb:]], 0)
        else:
            n = M.shape[0]; Mf = M[:, :nb].reshape(n, self.nf, self.b)
            out = torch.einsum('nkb,kcb->nkc' if not transpose else 'nkb,kbc->nkc', Mf, Bf).reshape(n, nb)
            if self.rem: out = torch.cat([out, M[:, nb:] @ (Br if transpose else Br.T)], 1)
        return out
    def carry(self, T, O, side):
        if O is None: return T
        return self._apply(T, side, O[0], O[1], False)
    def rot(self, M, side, inv):             # inv=False: into the eigenbasis (U^T M rows / M U columns); inv=True: back
        if self.U is None: return M
        return self._apply(M, side, self.U, self.Ur, transpose=not inv)
    def state_bytes(self):
        if self.F is None: return 0
        if self.diag: return nbytes(self.F)
        tot = nbytes(self.F) + (nbytes(self.Fr) if self.rem else 0)
        if self.U is not None: tot += nbytes(self.U) + (nbytes(self.Ur) if self.rem else 0)
        return tot
def ns5(Gm, steps=5, eps=1e-7):
    aa, bb, cc = (3.4445, -4.7750, 2.0315); Xm = Gm / (Gm.norm() + eps); tr = Gm.shape[0] > Gm.shape[1]
    if tr: Xm = Xm.T
    for _ in range(steps):
        A_ = Xm @ Xm.T; B_ = bb * A_ + cc * (A_ @ A_); Xm = aa * Xm + B_ @ Xm
    return Xm.T if tr else Xm

# ------------------------------------------------------------------ optimizer state
mats = [lin.weight for lin in lins]; biases = [lin.bias for lin in lins]
if a.opt == 'adamw':
    opt = torch.optim.AdamW([{'params': mats, 'weight_decay': a.wd}, {'params': biases, 'weight_decay': 0.0}], lr=a.lr, betas=(0.9, a.b2))
elif a.opt == 'muon':
    hidden = mats[1:-1]; others = [mats[0], mats[-1]] + biases
    opt = torch.optim.AdamW([{'params': others, 'weight_decay': a.wd}], lr=a.lr_adam, betas=(0.9, a.b2))
    mbuf = [torch.zeros_like(w) for w in hidden]
else:
    # soap / kronq act on Wt = [W | b] per layer
    st = []
    for lin in lins:
        o, i = lin.weight.shape
        s_ = dict(L=Side(o), R=Side(i + 1), m=torch.zeros(o, i + 1, device=DEV, dtype=torch.bfloat16 if a.mom_bf16 else torch.float32))
        if a.opt == 'soap': s_['v'] = torch.zeros(o, i + 1, device=DEV)
        if a.opt == 'kronq' and a.hyper:
            dt = torch.bfloat16 if a.compress else torch.float32
            s_['u'] = torch.zeros(o, i + 1, device=DEV, dtype=dt); s_['Dprev'] = None
            s_['hv'] = (torch.zeros(o, device=DEV), torch.zeros(i + 1, device=DEV)) if a.compress else torch.zeros(o, i + 1, device=DEV)
        st.append(s_)
def opt_state_bytes():
    if a.opt in ('kronqf', 'kronq_main', 'kronm_main', 'kronqx'): return KQ.state_bytes()
    if a.opt == 'krylov': return KR.state_bytes()
    if a.opt == 'adamw':
        return sum(nbytes(t) for s in opt.state.values() for t in s.values() if torch.is_tensor(t) and t.numel() > 1)
    if a.opt == 'muon':
        return sum(nbytes(t) for t in mbuf) + sum(nbytes(t) for s in opt.state.values() for t in s.values() if torch.is_tensor(t) and t.numel() > 1)
    tot = 0
    for s_ in st:
        tot += s_['L'].state_bytes() + s_['R'].state_bytes() + nbytes(s_['m'])
        for k in ('v', 'u', 'Dprev'):
            if s_.get(k) is not None: tot += nbytes(s_[k])
        if 'hv' in s_: tot += sum(nbytes(t) for t in s_['hv']) if isinstance(s_['hv'], tuple) else nbytes(s_['hv'])
    return tot

rows = []
# the recorded argument string: the command line plus every value a preset supplied (so summaries and audits see the full configuration)
ARGS_STR = ' '.join(sys.argv[1:]) + (''.join(f' --{k} {getattr(a, k)}' for k in PRESETS[a.preset] if f'--{k}' not in sys.argv[1:]) if a.preset else '')
def emit(metric, value, step=None): rows.append(dict(git=GIT, args=ARGS_STR, opt=a.opt, width=a.width, depth=a.depth, p=a.p, P=P, step=step, metric=metric, value=value))
tm = dict(fb=0.0, stats=0.0, eig=0.0, upd=0.0)
def sync(): torch.cuda.synchronize() if DEV == 'cuda' else None
t_start = time.time(); emit('val', val_mse(), 0); emit('wall', 0.0, 0)
g_scale = 1.0          # two-sided controller state (--rem_ctrl): multiplier on the whole step
R_l = [None] * L1      # --sphere: per-layer Euclidean step length (initialised from the first step's own length)
def layer_jvp(l, dW, db, x):
    """(f(x), J_l [dW, db]): forward-mode derivative of the network output w.r.t. layer l's weight and bias along (dW, db)."""
    from torch.func import jvp
    def f_l(Wl, bl):
        h = x
        for k, lin in enumerate(lins):
            z = torch.nn.functional.linear(h, Wl, bl) if k == l else lin(h)
            h = torch.nn.functional.gelu(z) if k < L1 - 1 else z
        return h
    return jvp(f_l, (lins[l].weight.detach(), lins[l].bias.detach()), (dW, db))
def rel_remainder(l, dW, db, x, f0):
    """relative Taylor remainder r_f and leverage ||J d|| / ||d|| of the step (dW, db) in layer l, on inputs x (f0 = f(x) before the step)."""
    with torch.no_grad():
        f_lin, Jd = layer_jvp(l, dW, db, x)
        W0, b0 = lins[l].weight.clone(), lins[l].bias.clone()
        lins[l].weight.add_(dW); lins[l].bias.add_(db); f1 = forward(x); lins[l].weight.copy_(W0); lins[l].bias.copy_(b0)
        rf = float((f1 - f0 - Jd).norm() / (Jd.norm() + 1e-30)); lev = float(Jd.norm() / (torch.sqrt(dW.pow(2).sum() + db.pow(2).sum()) + 1e-30))
    return rf, lev
def solve_gamma(Cabs, lam, target2, iters=40):
    """gamma such that sum (Cabs / (lam + gamma))^2 = target2 (decreasing in gamma); bisection in log gamma."""
    lo, hi = -30.0, 30.0
    for _ in range(iters):
        g = 0.5 * (lo + hi); v = float((Cabs / (lam + math.exp(g))).pow(2).sum())
        if v > target2: lo = g
        else: hi = g
    return math.exp(0.5 * (lo + hi))
if a.opt == 'kronqf' and a.preflight:
    from preflight import preflight
    xb0, yb0 = draw(a.batch, gtrain)
    PF = preflight(a, lins, make_KQ, None, draw, gtrain, xb0, yb0, mse, DEV, emit)
    a.block, a.S_mode = PF['block'], PF['S_mode']        # the budget is trajectory-dependent (c falls from 0.2-0.7 at init to ~0.1): left to --rem / --rem_val_track
    print(f"preflight: regime {PF['regime']} (fastfrac {PF['fastfrac']:.3f}), fidelities {PF['fidelities']}, block {a.block}, S {a.S_mode}, held-out cos {PF['c']:.3f} -> rem {a.rem:.3f}", flush=True)
    KQ = make_KQ(lins, a); KQ.xv_fresh = None
SA = None
if a.opt == 'kronqf' and a.slow_adapt:
    from slow_adapt import SlowAdapt
    SA = SlowAdapt(torch.nn.functional.gelu, L1, DEV, a, KQ)
KD = None
if a.kappa_diag:
    from mechanism import KappaDiag
    KD = KappaDiag(torch.nn.functional.gelu, L1, DEV); KD_start, KD_len = [int(x) for x in a.kappa_diag.split(',')]
MECH = None
if a.mech:
    from mechanism import Mechanism
    MECH = Mechanism(torch.nn.functional.gelu, L1, DEV)
def params_orig_any():
    if KQ is not None: return KQ.params_orig()
    return [t.detach().clone() for lin in lins for t in (lin.weight, lin.bias)]
START = 1
if a.opt == 'kronqx' and a.kx_resume:                 # restart from saved weights at their point in the schedule
    _f, _s = a.kx_resume.split(','); _W = torch.load(os.path.expandvars(_f))
    for W, w in zip(KQ.Wt, _W): W.data.copy_(w.to(W.device))
    START = int(_s) + 1; KQ.t = int(_s); print(f'resumed from {_f} at step {_s}', flush=True)
for step in range(START, a.steps + 1):
    mech_now = MECH is not None and (step % a.mech_every == 0 or step == 1)
    kd_now = KD is not None and KD_start <= step < KD_start + KD_len
    sa_now = SA is not None and SA.active(step)
    if mech_now or kd_now or sa_now: p_before = params_orig_any()
    if kd_now and step == KD_start: KD.start(p_before, *draw(a.batch, gtrain))
    if sa_now and SA.window_start(step): SA.start(p_before, *draw(a.batch, gtrain))
    fac = min(1.0, step / a.warmup) if a.warmup else 1.0
    decay = 1 - (step - 1) / a.steps
    if a.decay == 'cosine': decay = 0.5 * (1 + math.cos(math.pi * (step - 1) / a.steps))
    elif a.decay == 'none': decay = 1.0
    if not a.rem_ctrl and not a.sphere: fac *= decay
    lr = a.lr * fac
    xb, yb = draw(a.batch, gtrain); fold_cur = FOLD['last']
    sync(); t0 = time.time()
    need_stats = a.opt in ('soap', 'kronq') and (step - 1) % a.refresh == 0
    for q in lins.parameters(): q.grad = None
    if KQ is not None:
        for W in KQ.Wt: W.grad = None
    keep_now = (a.opt == 'kronq' and (need_stats or a.bcurv or a.gnls)) or a.opt in ('kronqf', 'kronq_main', 'kronm_main', 'kronqx')
    if a.opt == 'krylov':
        t0 = time.time(); KR.step(step, (decay if a.kr_decay else 1.0), xb, yb, emit if a.diag else None, step % a.eval_every == 0 or step == a.steps); sync(); tm['upd'] += time.time() - t0
        out = None
    elif a.opt == 'kronqx' and a.kx_mode == 'fused':          # one hand-written backward for the loss and the probe (kronqx.py)
        out = forward(xb, keep=True); loss = mse(out, yb); KQ.fused_backward(out, yb)
    else:
        out = forward(xb, keep=keep_now); loss = mse(out, yb); loss.backward(retain_graph=keep_now)
    bc = None; gz_b = None
    if a.opt == 'kronq' and (a.bcurv or a.gnls):   # per-sample backprop signal of a random output combination (unbiased GN probe)
        with torch.enable_grad():
            eps_b = torch.randint(0, 2, out.shape, device=DEV, generator=gtrain).float() * 2 - 1
            gz_b = torch.autograd.grad((out * eps_b).sum(), [zs_cache[l] for l in range(L1)], retain_graph=need_stats)
    if a.opt == 'kronq' and a.bcurv:        # current-batch Kronecker curvature per mode: diag(U_S^T S_b U_S) x diag(U_A^T A_b U_A)
        bc = []
        for l, s_ in enumerate(st):
            if s_['L'].U is None: bc.append(None); continue
            at_b = torch.cat([acts_cache[l], torch.ones(acts_cache[l].shape[0], 1, device=DEV)], 1)
            dA = (s_['R'].rot(at_b, 'R', False) ** 2).mean(0); dS = (s_['L'].rot(gz_b[l].T, 'L', False) ** 2).mean(1)
            bc.append((dS[:, None] * dA[None, :]) * (2.0 / NOUT))
    sync(); tm['fb'] += time.time() - t0
    if a.opt in ('kronq_main', 'kronm_main', 'kronqx'):
        if a.opt == 'kronqx': KQ.last_loss = float(loss.detach())
        if a.opt == 'kronqx' and a.kx_gsnr and a.kx_gsnr_val and step % a.kx_gsnr == 0:   # held-out gradient, scoring the estimate only
            _iv = torch.randint(0, Xv.shape[0], (a.batch,), generator=GVAL).to(Xv.device)
            KQ._gv = torch.autograd.grad(mse(KQ.forward(Xv[_iv]), Yv[_iv]), KQ.Wt)
        t0 = time.time(); KQ.step(lr, out); sync(); tm['upd'] += time.time() - t0
        if a.opt == 'kronqx' and a.kx_ckpt and step in CKPT_AT:
            torch.save([W.detach().cpu() for W in KQ.Wt], f'{a.kx_ckpt}/W_{step}.pt')
            torch.save([{s: dict(U=(B.U.cpu() if B.U is not None else None), Ur=(B.Ur.cpu() if B.Ur is not None else None), e=(B.e.cpu() if B.e is not None else None), nf=B.nf, b=B.b, rem=B.rem) for s, B in (('S', KQ.S[l]), ('A', KQ.A[l]))} for l in range(KQ.L)], f'{a.kx_ckpt}/basis_{step}.pt')
        if a.opt == 'kronqx' and a.kx_decay == 'hyper' and a.kx_hyper_src == 'holdout' and step % a.kx_hyper_every == 0:   # held-out gradient for the online decay
            if a.problem == 'turb': _ih = torch.randint(0, XH.shape[0], (a.batch,), generator=GHOLD).to(DEV); xh, yh = XH[_ih], YH[_ih]
            else: xh, yh = draw(a.batch, GHOLD)
            KQ.decay_hyper(torch.autograd.grad(mse(KQ.forward(xh), yh), KQ.Wt))
    if a.opt == 'kronqf':
        if a.rem_val > 0 or a.ls_val or a.rem_val_track > 0: KQ.xv_fresh = draw(a.batch, gtrain)
        if a.spike_diag: KQ.sd_x = (Xv[:512], Yv[:512])
        if a.xfold: KQ.fold = fold_cur; KQ.xv_diag = (Xv, Yv)
        KQ.step(step, lr, out, xb, yb, mse, tm, time.time, emit if a.diag else None)
        if a.spike_diag and step >= a.spike_diag:
            with torch.no_grad():
                pl = float(mse(KQ.forward(Xv[:512]), Yv[:512])); rec = dict(getattr(KQ, 'sd_last', {})); KQ.sd_last = {}   # refresh records only on refresh steps
                rec.update(probe=pl, rho_raw=float(getattr(KQ, 'last_rho', float('nan')) or float('nan')), rho_real=float(getattr(KQ, 'last_rho_real', float('nan'))),
                           umax=max(float(u.float().abs().max()) for u in KQ.u) if KQ.u is not None else float('nan'),
                           umean=float(sum(float(u.float().sum()) for u in KQ.u) / sum(u.numel() for u in KQ.u)) if KQ.u is not None else float('nan'),
                           uhi=float(sum(float((u.float() > 4.0).sum()) for u in KQ.u) / sum(u.numel() for u in KQ.u)) if KQ.u is not None else float('nan'),
                           kept=float(getattr(KQ, 'kept_prev', 1.0)), qr_fallbacks=float(__import__('kronq_fast').QR_FALLBACKS[0]), wnorm=float(sum(float(W.norm()) ** 2 for W in KQ.Wt) ** 0.5))
                for k_, v_ in rec.items(): emit(f'sd_{k_}', v_, step)
                KQ.last_rho_real = float('nan')
                SDH.append((step, rec)); SDH[:] = SDH[-3:]
                if step == a.spike_diag: SDMIN[0] = pl
                if pl > 3 * SDMIN[0] and step - SDMIN[1] > 20:
                    SDMIN[1] = step
                    for st_, r_ in SDH: print(f"SPIKE? step {st_}: " + ' '.join(f"{k_} {v_:.3g}" for k_, v_ in r_.items()), flush=True)
                SDMIN[0] = min(SDMIN[0], pl)
    with torch.no_grad():
        if a.opt in ('kronqf', 'kronq_main', 'kronm_main', 'kronqx', 'krylov'): pass
        elif a.opt == 'adamw':
            for g_ in opt.param_groups: g_['lr'] = lr
            t0 = time.time(); opt.step(); sync(); tm['upd'] += time.time() - t0
        elif a.opt == 'muon':
            t0 = time.time()
            for g_ in opt.param_groups: g_['lr'] = a.lr_adam * fac
            opt.step()
            for w, mb in zip(mats[1:-1], mbuf):
                mb.mul_(0.95).add_(w.grad); gn = w.grad + 0.95 * mb
                w.sub_(lr * ns5(gn) * max(1.0, w.shape[0] / w.shape[1]) ** 0.5)
            sync(); tm['upd'] += time.time() - t0
        else:
            Gs = [torch.cat([lin.weight.grad, lin.bias.grad[:, None]], 1) for lin in lins]
            if need_stats:
                t0 = time.time()
                if a.opt == 'soap':
                    for s_, Gw in zip(st, Gs): s_['L'].update(Gw.T, a.beta_stats); s_['R'].update(Gw, a.beta_stats)   # E[G G^T], E[G^T G]
                else:
                    with torch.enable_grad():
                        eps_ = torch.randint(0, 2, out.shape, device=DEV, generator=gtrain).float() * 2 - 1
                        gz = torch.autograd.grad((out * eps_).sum(), [zs_cache[l] for l in range(L1)])
                    for l, s_ in enumerate(st):
                        at = torch.cat([acts_cache[l], torch.ones(acts_cache[l].shape[0], 1, device=DEV)], 1)
                        s_['R'].update(at, a.beta_stats); s_['L'].update(gz[l], a.beta_stats)
                sync(); tm['stats'] += time.time() - t0; t0 = time.time()
                for s_ in st:
                    oldL, oldR = s_['L'].basis(), s_['R'].basis()
                    s_['L'].eig(); s_['R'].eig()
                    if a.opt == 'kronq' and a.hyper:
                        OL, OR = s_['L'].overlap(oldL), s_['R'].overlap(oldR)
                        s_['u'] = s_['R'].carry(s_['L'].carry(s_['u'].float(), OL, 'L'), OR, 'R').to(s_['u'].dtype)
                        if a.compress: s_['hv'] = (s_['L'].carry(s_['hv'][0][:, None], OL, 'L')[:, 0], s_['R'].carry(s_['hv'][1][None, :], OR, 'R')[0])
                        else: s_['hv'] = s_['R'].carry(s_['L'].carry(s_['hv'], OL, 'L'), OR, 'R')
                        s_['Dprev'] = None    # the pairing of the last step with the next gradient restarts in the new basis
                sync(); tm['eig'] += time.time() - t0
            t0 = time.time()
            for l, (s_, lin, Gw) in enumerate(zip(st, lins, Gs)):
                m = s_['m']; m.mul_(0.9).add_(Gw.to(m.dtype), alpha=0.1)
                C = s_['R'].rot(s_['L'].rot(m.float(), 'L', False), 'R', False)
                Gr = s_['R'].rot(s_['L'].rot(Gw, 'L', False), 'R', False)
                if a.opt == 'soap':
                    s_['v'].mul_(a.b2).add_(Gr * Gr, alpha=1 - a.b2)
                    bc1 = 1 - 0.9 ** step; bc2 = 1 - a.b2 ** step
                    Dr = (C / bc1) / ((s_['v'] / bc2).sqrt() + 1e-8)
                else:
                    lam = s_['L'].e[:, None] * s_['R'].e[None, :] * (2.0 / NOUT); lmax = float(lam.max()); live = lam > a.reltol * lmax   # GN eigenvalue of the mean-squared loss
                    if a.alloc:
                        # derived T-step allocation (frozen-kernel, isotropic budget): per-step length x_k / T_rem with x_k = C_k / (lam_k + gamma),
                        # gamma from sum x_k^2 = (T_rem R)^2, R = lr sqrt(#modes) (the sign push's per-step length); the controller scales R.
                        T_rem = max(10, a.steps - step + 1); R = lr * math.sqrt(lam.numel())
                        if a.sphere and R_l[l] is not None: R = R_l[l] * decay          # the sphere's radius is the budget
                        gam = solve_gamma(C.abs(), lam, (T_rem * R) ** 2)
                        Dr = C / (lam + gam) / T_rem / max(lr, 1e-30)          # in units of lr, like the sign push (the step is -lr * Dw)
                        if a.diag and (step % a.eval_every == 0 or step == a.steps):
                            emit(f'alloc_gamma_l{l}', gam, step); emit(f'alloc_gamma_over_lmax_l{l}', gam / lmax, step)
                            emit(f'alloc_fitfrac_l{l}', float((lam > gam).float().mean()), step)
                        if a.diag and (step % a.eval_every == 0 or step == a.steps):
                            ld = (Dr.abs() / (Dr.pow(2).mean().sqrt() + 1e-30) + 1e-30).log().flatten(); lf = lam.flatten()
                            order = lf.argsort(); nb = 10; n_ = lf.numel()
                            for b_ in range(nb):
                                idx = order[b_ * n_ // nb:(b_ + 1) * n_ // nb]
                                emit(f'ld_bin{b_}_l{l}', float(ld[idx].mean()), step); emit(f'lam_bin{b_}_l{l}', float(lf[idx].mean()), step)
                        if a.hyper: s_['Dprev'] = None
                        Dw = s_['L'].rot(s_['R'].rot(Dr, 'R', True), 'L', True)
                        if a.sphere:
                            if R_l[l] is None: R_l[l] = float(lr * Dw.norm())
                            Dw = Dw * (R_l[l] * decay / (lr * float(Dw.norm()) + 1e-30))
                        lin.weight.sub_(lr * Dw[:, :-1]); lin.bias.sub_(lr * Dw[:, -1])
                        if a.wd: lin.weight.mul_(1 - lr * a.wd)
                        if a.rem > 0 or a.rem_ctrl > 0 or a.sphere: s_['Dw_last'] = Dw
                        continue
                    if bc is not None and bc[l] is not None:
                        lam = bc[l]; lmax = float(lam.max()); live = lam > a.reltol * lmax
                    if a.gmask > 0:
                        gl = Gr.abs() > a.gmask * Gr.pow(2).mean().sqrt()
                        if a.diag and (step % a.eval_every == 0 or step == a.steps):
                            emit(f'glive_l{l}', float(gl.float().mean()), step); emit(f'glive_and_live_l{l}', float((gl & live).float().mean()), step)
                        live = live & gl
                    w = torch.ones_like(lam)
                    if a.hyper:
                        if s_['Dprev'] is not None:
                            hg = -lr * Gr * s_['Dprev'].float()
                            if a.compress:
                                r_, c_ = s_['hv']; r_.mul_(0.99).add_((hg * hg).mean(1), alpha=0.01); c_.mul_(0.99).add_((hg * hg).mean(0), alpha=0.01)
                                den = (r_[:, None] * c_[None, :] / (r_.mean() + 1e-30)).sqrt()
                            else:
                                s_['hv'].mul_(0.99).add_(hg * hg, alpha=0.01); den = s_['hv'].sqrt()
                            s_['u'].copy_((s_['u'].float() - a.beta_u * hg / (den + 1e-30)).clamp(-a.u_clamp, a.u_clamp))
                        w = torch.exp(s_['u'].float())
                    Dr = torch.where(live, w * torch.sign(C), torch.zeros_like(C))
                    capv = Gr.abs() / (lam.clamp(min=1e-30) * max(lr, 1e-30) * L1)
                    Dr = torch.sign(Dr) * torch.minimum(Dr.abs(), capv)
                    if a.diag and (step % a.eval_every == 0 or step == a.steps):
                        E2 = Dr * Dr; tot = float(E2.sum()) + 1e-30; lf = lam.flatten()
                        thr = float(lf.kthvalue(max(1, int(0.1 * lf.numel())))[0])
                        # per-mode weight profile against the eigenvalue: mean log(|D| / rms|D|) per lambda decile (tests the peaked-profile prediction)
                        ld = (Dr.abs() / (Dr.pow(2).mean().sqrt() + 1e-30) + 1e-30).log().flatten(); order = lf.argsort(); nb = 10; n_ = lf.numel()
                        for b_ in range(nb):
                            idx = order[b_ * n_ // nb:(b_ + 1) * n_ // nb]
                            emit(f'ld_bin{b_}_l{l}', float(ld[idx].mean()), step); emit(f'lam_bin{b_}_l{l}', float(lf[idx].mean()), step)
                            if a.hyper: emit(f'u_bin{b_}_l{l}', float(s_['u'].float().flatten()[idx].mean()), step)
                        emit(f'e_lowdec_l{l}', float(E2[lam <= thr].sum()) / tot, step)          # step energy on the lowest decile of modes
                        emit(f'capfrac_l{l}', float((w > capv).float().mean()), step)            # fraction of modes where the GN cap binds
                        emit(f'livefrac_l{l}', float(live.float().mean()), step)
                        emit(f'wmean_l{l}', float(w.mean()), step); emit(f'wmax_l{l}', float(w.max()), step)
                        if a.hyper:
                            uf = s_['u'].float().flatten(); sub = uf[torch.randperm(uf.numel(), device=DEV)[:200000]]
                            for qn, qv in zip(('10', '50', '90'), torch.quantile(sub, torch.tensor([0.1, 0.5, 0.9], device=DEV)).tolist()): emit(f'u_q{qn}_l{l}', qv, step)
                            emit(f'u_clampfrac_l{l}', float((uf.abs() >= a.u_clamp - 1e-3).float().mean()), step)
                    if a.hyper: s_['Dprev'] = Dr.to(s_['u'].dtype)
                Dw = s_['L'].rot(s_['R'].rot(Dr, 'R', True), 'L', True)
                if a.opt == 'kronq' and a.gnls:   # exact-GN line search along the step: alpha = min(1, g.D / (lr q)), q from the per-sample probe
                    at_b = torch.cat([acts_cache[l], torch.ones(acts_cache[l].shape[0], 1, device=DEV)], 1)
                    sx = (gz_b[l] * (at_b @ Dw.T)).sum(1)                       # gz(x)^T dW a(x) per sample
                    q = float((sx * sx).mean()) * (2.0 / NOUT); gD = float((Gw * Dw).sum())
                    alpha = min(1.0, gD / (lr * q + 1e-30)) if gD > 0 else 1.0
                    Dw = alpha * Dw
                    if a.diag and (step % a.eval_every == 0 or step == a.steps):
                        emit(f'gnls_alpha_l{l}', alpha, step)
                        qk = float((lam * Dr * Dr).sum()) if a.opt == 'kronq' else float('nan')     # the Kronecker model's curvature along the same step
                        emit(f'gnls_qratio_l{l}', q / (qk + 1e-30), step)
                if a.rem_ctrl > 0: Dw = g_scale * Dw          # two-sided controller: running multiplier on the whole step
                if a.sphere and a.opt == 'kronq':             # Euclidean step: scale the direction to the layer's radius (decayed)
                    if R_l[l] is None: R_l[l] = float(lr * Dw.norm())
                    Dw = Dw * (R_l[l] * decay / (lr * float(Dw.norm()) + 1e-30))
                lin.weight.sub_(lr * Dw[:, :-1]); lin.bias.sub_(lr * Dw[:, -1])
                if a.wd: lin.weight.mul_(1 - lr * a.wd)
                if a.rem > 0 or a.rem_ctrl > 0 or a.sphere: s_['Dw_last'] = Dw
            if a.opt == 'kronq' and (a.rem > 0 or a.rem_ctrl > 0):   # measured output change of the step on the batch, relative to the residual
                if a.alloc and a.rem_ctrl > 0 and g_scale != 1.0:      # alloc applied its step unscaled above; apply the controller's extra factor now
                    for s_, lin in zip(st, lins):
                        lin.weight.sub_((g_scale - 1.0) * lr * s_['Dw_last'][:, :-1]); lin.bias.sub_((g_scale - 1.0) * lr * s_['Dw_last'][:, -1]); s_['Dw_last'] = g_scale * s_['Dw_last']
                df = (forward(xb) - out).norm(); En = (out - yb).norm(); rho = float(df / (En + 1e-30))
                # one-sided budget (--rem): undo the fraction of the step beyond the budget (exact semantics of the fix runs);
                # controller (--rem_ctrl): safety undo beyond twice the target only. NOTE: between 2026-10-12 20:27 and this
                # edit, --rem undid only down to 2 x rem when rho > 2 rem (REPORT 61 item 8); runs with git a36fd54/6e29d3a are affected.
                lim = a.rem if a.rem > 0 else 2.0 * a.rem_ctrl
                if rho > lim:
                    sc = 1.0 - lim / rho
                    for s_, lin in zip(st, lins): lin.weight.add_(sc * lr * s_['Dw_last'][:, :-1]); lin.bias.add_(sc * lr * s_['Dw_last'][:, -1])
                if a.rem_ctrl > 0:                           # damped multiplicative update of the running factor toward the target
                    g_scale *= min(2.0, max(0.5, (a.rem_ctrl / max(rho, 1e-12)) ** 0.5))
                if a.diag and (step % a.eval_every == 0 or step == a.steps): emit('rem_rho', rho, step); emit('g_scale', g_scale, step)
            if a.opt == 'kronq' and a.sphere and step % a.sphere_every == 0:
                # radius controller: measure the relative Taylor remainder of ONE layer's step (round-robin) and move its radius toward the target
                l = (step // a.sphere_every) % L1; s_ = st[l]
                if s_.get('Dw_last') is not None:
                    dW, db = -lr * s_['Dw_last'][:, :-1], -lr * s_['Dw_last'][:, -1]
                    with torch.no_grad():
                        lins[l].weight.sub_(dW); lins[l].bias.sub_(db)              # evaluate the remainder at the pre-step point
                        f0 = forward(xb); rf, lev = rel_remainder(l, dW, db, xb, f0)
                        lins[l].weight.add_(dW); lins[l].bias.add_(db)
                    target = a.sphere * max(decay, 0.05)
                    R_l[l] *= min(2.0, max(0.5, (target / max(rf, 1e-12)) ** 0.5))
                    if a.diag and (step % a.eval_every < a.sphere_every or step == a.steps):
                        emit(f'rf_step_l{l}', rf, step); emit(f'lev_step_l{l}', lev, step); emit(f'R_l{l}', R_l[l], step)
            if a.opt == 'kronq' and a.diag and (step % a.eval_every == 0 or step == a.steps):
                # shape of the Taylor radius in the square layer: relative remainder and leverage along three unit directions at the current step length
                l = 1 if L1 > 2 else 0; s_ = st[l]
                if s_.get('Dw_last') is not None:
                    with torch.no_grad():
                        Dl = s_['Dw_last']; nrm = float(lr * Dl.norm()); f0 = forward(xb)
                        Gd = torch.cat([lins[l].weight.grad, lins[l].bias.grad[:, None]], 1); Rd = torch.randn_like(Dl)
                        for name, Dir in (('step', Dl), ('grad', Gd), ('rand', Rd)):
                            Dn = Dir * (nrm / (float(Dir.norm()) + 1e-30))
                            rf, lev = rel_remainder(l, -Dn[:, :-1], -Dn[:, -1], xb, f0)
                            emit(f'shape_rf_{name}_l{l}', rf, step); emit(f'shape_lev_{name}_l{l}', lev, step)
            sync(); tm['upd'] += time.time() - t0
    if kd_now or sa_now: p_after = params_orig_any()
    if kd_now: KD.run(p_before, p_after, emit, step)
    if sa_now: SA.run(p_before, p_after, emit, step)
    if mech_now:
        t0 = time.time(); MECH.run(p_before, params_orig_any(), xb, yb, mse, emit, step, rotate=(KQ.rotate_grads if KQ is not None else None), xv=Xv[:1024], yv=Yv[:1024]); sync(); tm['stats'] += time.time() - t0
    if step % a.eval_every == 0 or step == a.steps:
        v = val_mse(); emit('val', v, step); emit('wall', time.time() - t_start, step)
        if out is not None: emit('train_batch_loss', float(loss.detach()), step)                      # training batch loss at eval steps (generalisation gap)
        if a.xfold and KQ is not None:
            xs = KQ.xf_emit(emit, step)
            if xs: print(f'step {step} ' + xs, flush=True)
        print(f"step {step} val {v:.5g}" + (f" train_batch {float(loss.detach()):.5g}" if out is not None else '') + f" wall {time.time() - t_start:.0f}s", flush=True)
        if a.diag:
            with torch.no_grad():
                if KQ is not None:                                   # fast path: the trained weights are KQ.Wt (rotated), lins is untouched
                    for l in range(len(lins)): emit(f'wnorm_l{l}', float(KQ.Wt[l].norm()), step)
                    zs = KQ.preacts(Xv[:1024])
                else:
                    for l, lin in enumerate(lins): emit(f'wnorm_l{l}', float(lin.weight.norm()), step)
                    h = Xv[:1024]; zs = []
                    for l, lin in enumerate(lins[:-1]): z = lin(h); zs.append(z); h = torch.nn.functional.gelu(z)
                for l, z in enumerate(zs): emit(f'sat_l{l}', float((z.abs() > 3).float().mean()), step); emit(f'zrms_l{l}', float(z.pow(2).mean().sqrt()), step)
        if not math.isfinite(v): emit('diverged', 1, step); break
peak = torch.cuda.max_memory_allocated() if DEV == 'cuda' else 0
sb = opt_state_bytes()
VAL_FINAL = [r_['value'] for r_ in rows if r_['metric'] == 'val'][-1]; VAL_BEST = min(r_['value'] for r_ in rows if r_['metric'] == 'val' and math.isfinite(r_['value']))
if a.problem == 'turb' and a.rollout > 0:          # forward prediction: the trained emulator iterated from validation frames
    with torch.no_grad():
        span = TLEAD * a.rollout; st0 = torch.linspace(0, XVA.shape[0] - 1 - span, a.rollout_starts, device=XVA.device).long()
        xr = XVA[st0].clone(); var0 = float(XVA.var()); tr0 = time.time()
        for k_ in range(1, a.rollout + 1):
            fo = forward(xr) * YSC; xr = xr + fo if a.turb_target == 'delta' else fo
            xt = XVA[st0 + TLEAD * k_]
            emit('roll_nmse', float(((xr - xt) ** 2).mean()) / var0, k_)
            emit('roll_acc', float(((xr * xt).sum(1) / (xr.norm(dim=1) * xt.norm(dim=1) + 1e-30)).mean()), k_)
        print('rollout nmse ' + ' '.join(f"h{r_['step']}:{r_['value']:.3g}" for r_ in rows if r_['metric'] == 'roll_nmse' and r_['step'] in (1, 2, 5, 10, 20, 50, 100, 200)) + f' ({time.time() - tr0:.1f}s)', flush=True)
if a.opt == 'kronqx' and a.kx_log: emit('refresh_log', KQ.rlog, a.steps)
if a.opt == 'kronqx' and a.kx_explore: emit('explore_log', KQ.elog, a.steps)
if a.opt == 'kronqx': emit('decay_log', KQ.dlog, a.steps)
if a.opt == 'kronqx' and a.kx_sat: emit('sat_log', KQ.slog, a.steps)
if a.opt == 'kronqx' and a.kx_gstar: emit('gstar_log', KQ.glog, a.steps)
if a.opt == 'kronqx' and a.kx_decay in ('clamp', 'clampg', 'uq'): emit('clamp_log', KQ.clog, a.steps)
if a.opt == 'kronqx' and a.kx_uq: emit('uq_log', KQ.qlog, a.steps)
if a.opt == 'kronqx' and a.kx_full: emit('full_log', KQ.flog, a.steps)
if a.opt == 'kronqx' and a.kx_gsnr: emit('gsnr_log', KQ.nlog, a.steps)
if a.opt == 'kronqx' and a.kx_rough: emit('rough_init', ROUGH, 0)
if a.opt == 'kronqx' and a.kx_ckpt:                    # the final basis: block eigenvectors and eigenvalues of every layer's two factors
    torch.save([{s: dict(U=B.U.cpu(), Ur=(B.Ur.cpu() if B.Ur is not None else None), e=B.e.cpu(), nf=B.nf, b=B.b, rem=B.rem) for s, B in (('S', KQ.S[l]), ('A', KQ.A[l]))} for l in range(KQ.L)], f'{a.kx_ckpt}/basis_final.pt')
if a.opt == 'kronqx' and a.kx_kdrift: emit('kdrift_log', KQ.kdlog, a.steps)
if a.opt == 'kronqx' and a.kx_kd_spec: emit('kspec_log', KQ.kslog, a.steps)
if a.problem == 'turb' and a.turb_h5: emit('h5_stream', dict(chunks=H5STAT['chunks'], passes=H5STAT['chunks'] * _CH / NTR, wait_s=round(H5STAT['wait'], 1)), a.steps)
elif a.problem == 'turb' and a.turb_onepass: emit('turb_passes', PERM['passes'] + PERM['i'] / NTR, a.steps)
for k_, v_ in (('val_final', VAL_FINAL), ('val_best', VAL_BEST), ('state_bytes', sb), ('state_per_param', sb / (4 * P)),
               ('peak_mem_bytes', peak), ('t_fb', tm['fb']), ('t_stats', tm['stats']), ('t_eig', tm['eig']), ('t_upd', tm['upd']), ('wall_total', time.time() - t_start)):
    emit(k_, v_, a.steps)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
with open(a.out, 'a') as fh:
    for rw in rows: fh.write(json.dumps(rw) + '\n')
print(f"{a.opt} w={a.width} d={a.depth} p={a.p} lr={a.lr} block={a.block} max_dim={a.max_dim} hyper={a.hyper} compress={a.compress} mom_bf16={a.mom_bf16}: "
      f"val={VAL_FINAL:.5g} state/P={sb / (4 * P):.2f} peak={peak / 2**30:.2f}GiB time fb/stats/eig/upd = "
      f"{tm['fb']:.1f}/{tm['stats']:.1f}/{tm['eig']:.1f}/{tm['upd']:.1f}s wall={time.time() - t_start:.0f}s", flush=True)
