#!/bin/bash
# smoke_d4mse.sh -- D4MSE CPU smoke (contract bs_optimizer/active/inbox/2026-12-14_D4MSE.md md5 a49ddb9326dabfade86f373b081deca4,
# RUN PLAN 1, d4mse_smoke_cpu).  A shared git clone of ~/Pushforward_hardness at HEAD; d4_onestep.py, run_d4mse.sh and this
# script (the installed ones when run from bs_optimizer/bench) are copied into it and committed there if they differ.  CPU only
# (CUDA hidden, YDEV=cpu, 4 threads), tiny model, squared error; outputs only under $SCRATCH/hn_logs/held/D4MSE/smoke/.
#  (1) repro stage through the wrapper (pool md5s recorded); (2) YD4POOLREF: the recorded md5s assert OK, altered ones print
#  POOL MD5 MISMATCH and stop; (3) onestep, dense checks (Grams against dense G with H = I, n by MINRES, h against dense G and
#  Pi, jackknife against dense, Phi_1 by a direct G-product, exact A3 <= A2), the two terms of D_A3 - D_A2, the saved gain
#  arrays; (4) onestep at the contract's 1000 MINRES iterations; (5) forced stop: the exempt first state is flagged and goes on,
#  the second stops; (6) wrapper refusals; (7) per-sequence loss against yardstick_seq.loss_fn (bso's), uGu and the Gauss-Newton
#  product against an explicit Jacobian (H = I); (8) no CE-only string, the gate's stop markers.
# Usage: ./smoke_d4mse.sh      (foreground, minutes, no GPU).  Pass line: SMOKE OK.
set -u
STAGE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
REPO=$HOME/Pushforward_hardness
OUT=$SCRATCH/hn_logs/held/D4MSE/smoke/run_$(date +%Y%m%d_%H%M%S)_$$
CL=$OUT/clone
mkdir -p "$OUT" || exit 2
echo "host $(hostname) pid $$ start $(date -Is) repo HEAD $(git -C $REPO rev-parse --short HEAD) out $OUT" | tee "$OUT/provenance.txt"
git clone -q --shared "$REPO" "$CL" || exit 2
F3="bs_optimizer/bench/d4_onestep.py bs_optimizer/bench/run_d4mse.sh bs_optimizer/bench/smoke_d4mse.sh"
cp -p "$STAGE/d4_onestep.py" "$STAGE/run_d4mse.sh" "$STAGE/smoke_d4mse.sh" "$CL/bs_optimizer/bench/" || exit 2
if [ -n "$(git -C "$CL" status --porcelain -- $F3)" ]; then
  git -C "$CL" add -- $F3 && git -C "$CL" -c user.name=smoke -c user.email=smoke@localhost commit -q -m "smoke: D4MSE files" -- $F3 || exit 2
  echo "the D4MSE files differ from HEAD: committed in the clone only" | tee -a "$OUT/provenance.txt"
else echo "the D4MSE files are HEAD's" | tee -a "$OUT/provenance.txt"; fi
B=$CL/bs_optimizer/bench
{ echo "clone $CL HEAD $(git -C $CL rev-parse --short HEAD)"
  md5sum "$STAGE/d4_onestep.py" "$STAGE/run_d4mse.sh" "$B/wrap_common.sh" "$0"
  (cd $B && md5sum yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py gate_check.py); } | tee -a "$OUT/provenance.txt"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
unset GATE RUNQ_LOCK REPRO_LOG YD4POOLREF
TINY="YV=16 YD=8 YT=8 YNB=1 YB=4 YHO=16 YO=16"
SM="YD4SMOKE=1 YD4STATES=10,20 YD4NB=4 YD4BSZ=4 YD4ND=16 YD4NA=16 YD4NRHO=8"
CM=a49ddb9326dabfade86f373b081deca4
WS="env D4MSE_WRAP_SMOKE=1 YDEV=cpu YLOSS=mse $TINY $SM YCONMD5=$CM"
IMG=nersc/pytorch:26.01.01
F='grep -v -i -e pynvml -e FutureWarning'
rc=0
need() { if eval "$2"; then echo "  ok: $1"; else echo "  NOT MET: $1"; rc=1; fi; }
gone() { [ ! -e "$1" ] && [ ! -e "$1.log" ]; }

echo "== (1) repro stage through the wrapper (tiny model states, squared error)"
$WS YD4STAGE=repro YOUT=$OUT/repro bash $B/run_d4mse.sh > $OUT/w_repro.out 2>&1; r=$?
grep -e 'D4 replay' -e 'POOL MD5' -e 'REPLAY SMOKE' -e 'exit' -e 'PROVENANCE' -e 'wrapper complete' $OUT/w_repro.out | $F | cut -c1-200
need "repro wrapper exit 0 and 'D4MSE repro wrapper complete'" "[ $r = 0 ] && grep -qxF 'D4MSE repro wrapper complete ($OUT/repro.log)' $OUT/repro/provenance.txt"
need "the replay ran MSE at rate 0.015 and recorded the pool md5s" "grep -q 'MSE, rate 0.015' $OUT/w_repro.out && grep -q 'POOL MD5 recorded' $OUT/w_repro.out && grep -q '\"pool_md5\": {' $OUT/repro/results.json"

echo "== (2) pool identity"
$WS YD4POOLREF=$OUT/repro/results.json YD4STAGE=repro YOUT=$OUT/repro_again bash $B/run_d4mse.sh > $OUT/w_pool_ok.out 2>&1; r=$?
need "a second replay asserts the recorded md5s: exit 0, 'POOL MD5 OK'" "[ $r = 0 ] && grep -q 'POOL MD5 OK' $OUT/w_pool_ok.out"
echo '{"pool_md5": {"x": "0", "y": "0"}}' > $OUT/badpool.json
$WS YD4POOLREF=$OUT/badpool.json YD4STAGE=repro YOUT=$OUT/repro_bad bash $B/run_d4mse.sh > $OUT/w_pool_bad.out 2>&1; r=$?
need "altered md5s: wrapper exit 6, column-0 'POOL MD5 MISMATCH ... INVESTIGATE', no states saved" \
  "[ $r = 6 ] && grep -q '^POOL MD5 MISMATCH: got tokens .* INVESTIGATE\$' $OUT/w_pool_bad.out && [ ! -e $OUT/repro_bad/results.json ] && [ -z \"\$(ls -A $OUT/repro_bad/states 2>/dev/null)\" ]"

echo "== (3) onestep, dense checks, A3 coupled, MINRES 2500, YD4DUMP=1"
$WS YD4DENSE=1 YD4LSIT=2500 YD4DUMP=1 YD4STAGE=onestep YD4IN=$OUT/repro YOUT=$OUT/os_dense YD4A3=coupled bash $B/run_d4mse.sh > $OUT/w_dense.out 2>&1; r=$?
grep -e 'REPLAY INPUT OK' -e 'THRESHOLD' -e 'TERMS of' -e 'H TERM' -e 'DENSE CHECK' -e 'Phi_1 check' -e 'PHI1 DIRECT' -e 'RULE OUTCOME' -e '^INVESTIGATE' -e 'D4 OK' -e 'exit' $OUT/w_dense.out | $F | cut -c1-330
need "onestep wrapper exit 0, 'D4 ONESTEP DONE' and 'D4 OK' as whole lines" "[ $r = 0 ] && grep -qx 'D4 ONESTEP DONE' $OUT/w_dense.out && grep -qx 'D4 OK' $OUT/w_dense.out"
timeout 300 shifter --image=$IMG python -u - $OUT/os_dense > $OUT/dense_checks.txt 2>&1 <<'EOF'
import hashlib, json, os, sys, torch
out = sys.argv[1]
R = json.load(open(os.path.join(out, "results.json")))
ok = R["complete"] and R["d4mse"]["pool_md5"] is not None and R["rule"]["h"]["reading"] != ""
md5 = lambda p: hashlib.md5(open(p, "rb").read()).hexdigest()
for k, s in R["states"].items():
    d, jk, zc, t = s["dense_check"], s["jk"], s["e12"]["zprime_c"], s["h_terms"]
    D = jk["Delta"]
    v = torch.tensor(D["loo"], dtype=torch.float64)
    bias = 7 * (float(v.mean()) - D["full"]); var = 7 / 8 * float(((v - v.mean()) ** 2).sum())
    npd = s["targets"]["M_min_eigenvalue"] <= 0
    checks = {"Grams_dense_G_H_is_I": d["worst_rel"] < 1e-10, "n_minres": d["n_rel"] < 0.02, "Pi_e": d["Pi_e_max"] < 1e-6,
              "QC": d["QC"] < 1e-10, "n_corr": d["n_corr"] < 1e-6, "jk_A2_loo0": d["jk_A2_g_loo0"] < 1e-10,
              "jk_A3_loo0": d["jk_A3_g_loo0"] < 1e-5, "jk_coupled_full": d["jk_coupled_full"] < 1e-5,
              "jk_coupled_loo": d["jk_coupled_loo"] < 1e-5, "jk_coupled_bias": d["jk_coupled_bias"] < 1e-4,
              "jk_coupled_var": d["jk_coupled_var"] < 1e-4, "h_dense_G": d["h_dense_G"] < 1e-8,
              "h_e_dense_G": d["h_e_dense_G"] < 1e-6, "h_dense_Pi": d["h_dense_Pi"] < 0.02, "r_direct": d["r_direct"] < 1e-8,
              "phi1_direct": s["phi1_direct_rel_max"] < 1e-8,
              "A3_le_A2": npd or s["summary"]["phi1_check_A3_le_A2"] is True,
              "jackknife_arith": abs(bias - D["bias"]) <= 1e-12 * max(1, abs(bias)) and abs(var - D["var"]) <= 1e-12 * max(1e-30, var),
              "zprime_c": abs(zc["mean"] - (s["e12"]["zprime"]["mean"] - bias)) <= 1e-12 * max(1, abs(zc["mean"])),
              "terms_weighting_identity": t["identity_rel_weighting"] < 1e-8, "terms_h_identity": t["identity_rel_h"] < 1e-8,
              "terms_sum": abs(t["weighting_term"] + t["h_term"] - t["D_diff_with_h"]) <= 1e-8 * max(abs(t["weighting_term"]), abs(t["h_term"]), abs(t["D_diff_with_h"])),
              "h_decides_reading": (t["h_decides"] is None) == npd and (npd or t["h_decides"] == (abs(t["h_term"]) >= t["weighting_term"])),
              "sign_record": isinstance(t["sign_with_h_matches_real"], bool),
              "M_saved": abs(float(torch.linalg.eigvalsh(torch.tensor(s["targets"]["M"], dtype=torch.float64)).min())
                             - s["targets"]["M_min_eigenvalue"]) <= 1e-8 * max(1e-30, abs(s["targets"]["M_min_eigenvalue"])),
              "gain_dump": md5(s["gain_dump"]["path"]) == s["gain_dump"]["md5"],
              "x_groups": md5(s["x_groups_file"]["path"]) == s["x_groups_file"]["md5"]}
    print("k=%s" % k, "npd", npd, {kk: vv for kk, vv in checks.items() if not vv} or "all %d checks met" % len(checks))
    print("k=%s" % k, {kk: "%.2g" % d[kk] for kk in ("worst_rel", "n_rel", "Pi_e_max", "h_dense_Pi", "jk_coupled_var")},
          "terms rel %.2g %.2g" % (t["identity_rel_weighting"], t["identity_rel_h"]))
    ok = ok and all(checks.values())
print("DENSEMSE", "yes" if ok else "no")
EOF
cat $OUT/dense_checks.txt | $F | cut -c1-600
need "dense checks on squared error (Grams with H = I, n, h, jackknife, Phi_1 direct, A3 <= A2), the two terms, the saved arrays" "grep -q '^DENSEMSE yes' $OUT/dense_checks.txt"
need "one TERMS line and one sign line per state, one H TERM line" "[ \$(grep -c 'TERMS of D_A3 - D_A2' $OUT/w_dense.out) = 2 ] && [ \$(grep -c 'sign of D_A3 - D_A2 with h' $OUT/w_dense.out) = 2 ] && [ \$(grep -c 'H TERM (late states)' $OUT/w_dense.out) = 1 ]"

need "M's smallest eigenvalue, tr Q_C and tr Q_Sigma printed at both states" "[ \$(grep -Ec 'smallest eigenvalue [^,]+, tr Q_C [^,]+, tr Q_Sigma [^;]+;' $OUT/w_dense.out) = 2 ]"

echo "== (4) onestep, the contract's 1000 MINRES iterations"
$WS YD4STAGE=onestep YD4IN=$OUT/repro YOUT=$OUT/os_1000 YD4A3=coupled bash $B/run_d4mse.sh > $OUT/w_1000.out 2>&1; r=$?
grep -e 'MINRES on' -e '^D4 OK' $OUT/w_1000.out | $F | cut -c1-260
need "MINRES 1000: exit 0, 'D4 OK', residuals printed at 64, 128, 250 and 1000" "[ $r = 0 ] && grep -qx 'D4 OK' $OUT/w_1000.out && grep -q 'x~ solve 1000 its, recursion residual {64: .*128: .*250: .*1000: ' $OUT/w_1000.out"

echo "== (5) forced stop (YD4FORCE=1): the first state (exempt, as k = 150) is flagged and goes on; the second stops"
$WS YD4FORCE=1 YD4STAGE=onestep YD4IN=$OUT/repro YOUT=$OUT/os_force bash $B/run_d4mse.sh > $OUT/w_force.out 2>&1; r=$?
grep -e 'THRESHOLD FLAG' -e '^INVESTIGATE' $OUT/w_force.out | cut -c1-200
need "forced: 'THRESHOLD FLAG' for k=10, wrapper exit 6 with 'INVESTIGATE: k=20', no 'D4 OK'" \
  "[ $r = 6 ] && grep -q 'THRESHOLD FLAG (outside the rule; not a stop, D4MSE Method 5): k=10 ' $OUT/w_force.out && ! grep -q '^INVESTIGATE: k=10 ' $OUT/w_force.out && grep -q '^INVESTIGATE: k=20 ' $OUT/w_force.out && ! grep -q '^D4 OK' $OUT/w_force.out"

echo "== (6) wrapper refusals: each exits before any write"
G=$SCRATCH/hn_logs/bso_D4/smoke_mse_refusal_$$                       # a gated YOUT that must never appear
w6() { local tag=$1 want=$2 code=$3 yout=$4; shift 4; local o r; o=$(env -u D4MSE_WRAP_SMOKE "$@" YOUT=$yout bash $B/run_d4mse.sh 2>&1); r=$?
  need "refused: $tag (exit $code), nothing written" "[ $r = $code ] && echo \"\$o\" | grep -q \"$want\" && gone $yout"; }
GW="env YDEV=cuda YLOSS=mse YCONMD5=$CM YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_mse_r1 YD4A3=coupled YD4DUMP=1"
w6 "gated: wrong contract md5" "is not the signed contract md5" 3 $G $GW YCONMD5=abc
w6 "gated: a smoke-only variable (YD4NB)" "YD4NB is a smoke/size variable" 3 $G $GW YD4NB=4
w6 "gated: a hand-set pool reference" "YD4POOLREF is a smoke/size variable" 3 $G $GW YD4POOLREF=$OUT/badpool.json
w6 "gated: YDEV=cpu" "a gated run needs YDEV=cuda" 3 $G $GW YDEV=cpu
w6 "gated: YLOSS=ce" "YLOSS must be mse" 3 $G $GW YLOSS=ce
w6 "gated: A3 decoupled" "needs YD4A3=coupled" 3 $G $GW YD4A3=decoupled
w6 "gated: onestep without the gain dump" "needs YD4DUMP=1" 3 $G $GW YD4DUMP=0
w6 "gated: a bad stage" "YD4STAGE must be repro or onestep" 2 $G $GW YD4STAGE=train
w6 "gated: YOUT outside bso_D4" "YOUT must be under" 3 $OUT/gated_elsewhere $GW
w6 "smoke switch with GATE set" "is refused when GATE is set" 3 $OUT/r_gate env GATE=D4MSE D4MSE_WRAP_SMOKE=1 YDEV=cpu YCONMD5=$CM YD4STAGE=onestep YD4IN=$OUT/repro
w6 "smoke: YD4IN outside the root" "YD4IN must be under" 3 $OUT/r_in $WS YD4STAGE=onestep YD4IN=/tmp/x
w6 "smoke: a replay directory without the wrapper's line" "replay" 3 $OUT/r_fake $WS YD4STAGE=onestep YD4IN=$OUT/repro_bad

echo "== (7) per-sequence loss against yardstick_seq.loss_fn (bso's); uGu and G v against an explicit Jacobian (H = I)"
env YDEV=cpu YLOSS=mse $TINY $SM timeout 300 shifter --image=$IMG python -u - $B > $OUT/units.txt 2>&1 <<'EOF'
import sys, torch
sys.path.insert(0, sys.argv[1])
import d4_onestep as d4, yardstick_seq as ys, bso, stepgap as sg
from torch.func import jacfwd
th = d4.to64(ys.init(5)); names = list(th)
X, Y = ys.draw(6, torch.Generator().manual_seed(2))
per = d4.seq_ce(th, X, Y)
with torch.no_grad():
    z = ys.fwd(th, X)
    want = torch.stack([ys.loss_fn(z[i:i + 1], Y[i:i + 1].double()) for i in range(6)])
    a = float((per - want).abs().max() / want.abs().max())
    b = abs(float(per.mean()) - float(ys.loss_fn(z, Y.double()))) / float(per.mean())
g = torch.Generator().manual_seed(3)
v = {n: torch.randn(t.shape, generator=g, dtype=torch.float64) for n, t in th.items()}
J = jacfwd(lambda w: ys.fwd(d4.unflat(w, th, names), X).reshape(-1))(d4.flat(th, names))
N = X.shape[0] * ys.T
Jv = J @ d4.flat(v, names)
Gv_want = J.T @ Jv / N
c = float((d4.flat(sg.Gv(th, X, v), names) - Gv_want).norm() / Gv_want.norm())
u_want = float(Jv @ Jv) / N
d = abs(d4.uGu_on(th, X, v) - u_want) / u_want
t_ = lambda v: {"h_decides": v}
r = lambda na, nn, vs: d4.h_reading(na, nn, [t_(v) for v in vs])
h_ok = (r(2, 0, [True] * 3)["reading"].startswith("stage-2 case") and r(2, 0, [True] * 3)["h_decides"]
        and r(0, 2, [True, True, False])["reading"].startswith("h decides")
        and r(0, 0, [True, True, None])["reading"].startswith("h decides")
        and r(0, 2, [True, False, None])["reading"].startswith("h decides")
        and "1 late state(s) not read" in r(0, 2, [True, False, None])["reading"] and r(0, 2, [True, False, None])["h_decides"]
        and r(0, 2, [True, False, False])["reading"].startswith("h does not decide, 5W ~ pooled")
        and r(0, 2, [None, False, False])["reading"].startswith("h does not decide, 5W ~ pooled")
        and r(0, 0, [None] * 3)["h_decides"] and "not read" not in r(0, 2, [True, False, False])["reading"]
        and r(1, 1, [False] * 3)["reading"].startswith("h does not decide, undecided")
        and r(0, 0, [None] * 3)["n_not_applicable"] == 3)
m = [d4.held_mse(2.0, 2.0), d4.held_mse(2.0, 2.0 * (1 + 5e-5)), d4.held_mse(2.0, 2.0 * (1 + 2e-4)), d4.held_mse(None, 2.0)]
m_ok = [x[1] for x in m] == [True, True, False, False] and m[1][2].startswith("not bitwise") and m[2][2] == "DIFFERS"
print("READINGS h %s held %s" % (h_ok, m_ok))
print("UNITS per-row %.2g mean %.2g Gv %.2g uGu %.2g ; bso.ys is yardstick_seq %s" % (a, b, c, d, bso.ys is ys))
print("UNITSMSE", "yes" if h_ok and m_ok and max(a, b, c, d) < 1e-10 and d4.MSE and d4.LR == 0.015 and d4.CON["lsit"] == 1000 and not d4.OH1V4 and not d4.PINS else "no")
EOF
cat $OUT/units.txt | $F | cut -c1-300
need "per-sequence loss, G v and uGu equal the direct forms with H = I; the MSE constants; the h readings and the held-out rule" "grep -q '^UNITSMSE yes' $OUT/units.txt"
env YDEV=cpu YLOSS=mse timeout 300 shifter --image=$IMG python -u - $B > $OUT/full.txt 2>&1 <<'EOF'
import sys
sys.path.insert(0, sys.argv[1])
import d4_onestep as d4, yardstick_seq as ys
f = d4.f1c_held(d4.F1C[0], d4.F1C[1], d4.LR)
print("FULL", d4.SMOKE, d4.CFG, d4.NOSTOP, d4.LR, ys.O, "F1c", {k: f[k] for k in d4.STATES})
ok = (not d4.SMOKE and d4.CFG["lsit"] == 1000 and d4.STATES == [150, 300, 500, 550] and d4.NOSTOP == (150,) and d4.LR == 0.015
      and ys.O == 256 and d4.F1C[0].endswith("mse_s5.json") and all(f[k] > 0 for k in d4.STATES))
print("FULLMSE", "yes" if ok else "no")
EOF
grep -e '^FULL' $OUT/full.txt | cut -c1-400
need "full (gated) mode on squared error passes its constant checks and F1c's arm at rate 0.015 holds the four states" "grep -q '^FULLMSE yes' $OUT/full.txt"

echo "== (8) no CE-only string; the gate's stop markers"
need "no CE-only string (OH1v4, F5 range, contract step size, CE)" "! grep -Eq 'OH1 ?v4|F5 range|MSEgap|\(contract [0-9]|, CE,|CE only' $OUT/w_repro.out $OUT/w_dense.out $OUT/w_1000.out"
timeout 120 shifter --image=$IMG python -u - $B/gate_check.py $OUT > $OUT/markers.txt 2>&1 <<'EOF'
import os, re, sys
src = open(sys.argv[1]).read()
pats = [re.compile(eval(m.group(1)), re.I if ", re.I)" in m.group(0) else 0)
        for m in re.finditer(r"^STOPMARK(?:_I)? = re\.compile\((r\"[^\n]*?\")(?:, re\.I)?\)", src, re.M)]
print("patterns", len(pats))
for f in ("w_repro.out", "w_pool_ok.out", "w_dense.out", "w_1000.out", "w_force.out", "w_pool_bad.out"):
    t = open(os.path.join(sys.argv[2], f), errors="replace").read()
    m2 = re.compile(r"^INVESTIGATE k=\d+: M with P\^_c not positive definite \(.*\); state indeterminate$")
    rest = "\n".join(l for l in t.splitlines() if not m2.match(l))
    print("MARKERS", f, sorted(set(m.group(0) for p in pats for m in p.finditer(rest))) or "none")
EOF
cat $OUT/markers.txt
need "two patterns; no stop marker in the passing logs besides an M2 line; a marker in the forced and mismatch logs" \
  "grep -qx 'patterns 2' $OUT/markers.txt && [ \$(grep -Ec '^MARKERS w_(repro|pool_ok|dense|1000).out none\$' $OUT/markers.txt) = 4 ] && grep -q \"^MARKERS w_force.out \[.*INVESTIGATE\" $OUT/markers.txt && grep -q \"^MARKERS w_pool_bad.out \[.*INVESTIGATE\" $OUT/markers.txt"

echo "== cleanup: the clone"
rm -rf "$CL"
echo "end $(date -Is) rc=$rc" | tee -a "$OUT/provenance.txt"
[ $rc = 0 ] && echo "SMOKE OK ($OUT)" || echo "SMOKE NOT MET ($OUT)"
exit $rc
