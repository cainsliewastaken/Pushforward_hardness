#!/bin/bash
# smoke_d4m1.sh -- D4.m1 CPU smoke (contract Run and cost 1, d4m1_smoke_cpu).  A shared git clone of ~/Pushforward_hardness at
# HEAD with the D4.m1 files beside this script copied in (and committed there if they differ); tiny model, CPU only (CUDA
# hidden, YDEV=cpu, 4 threads); the real inputs read only; outputs under $SCRATCH/hn_logs/held/D4.m1/smoke/ and
# held/D4/d4m1_smoke/ (run_d4.sh's smoke root); the clone is deleted at the end.
#  (1) tiny states by run_d4.sh's repro stage; (2) baseline onestep by run_d4.sh (YD4M1 off); (3) run_d4m1.sh on the same
#  states with the dense checks and check (i) against (2); A0-A3 equal to (2); checks (i)-(iii); the new arms' D(phi) by direct
#  G-products; contrasts, scales, outcome and PREDICT keys; (3b) the same with a larger D (M positive definite: check (iii)); (4) check (i) negative (a perturbed reference stops the run);
#  (5) wrapper and python refusals; (6) units of the reading rule.
# Usage: ./smoke_d4m1.sh   (foreground, minutes, no GPU).  Pass line: SMOKE OK.
set -u
STAGE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
REPO=$HOME/Pushforward_hardness
ID=run_$(date +%Y%m%d_%H%M%S)_$$
OUT=$SCRATCH/hn_logs/held/D4.m1/smoke/$ID
D4OUT=$SCRATCH/hn_logs/held/D4/d4m1_smoke/$ID
CL=$OUT/clone
mkdir -p "$OUT" "$D4OUT" || exit 2
echo "host $(hostname) pid $$ start $(date -Is) repo HEAD $(git -C $REPO rev-parse --short HEAD) out $OUT" | tee "$OUT/provenance.txt"
git clone -q --shared "$REPO" "$CL" || exit 2
FILES="d4_onestep.py d4_m1.py run_d4m1.sh smoke_d4m1.sh"
P=""
for f in $FILES; do cp -p "$STAGE/$f" "$CL/bs_optimizer/bench/" || exit 2; P="$P bs_optimizer/bench/$f"; done
if [ -n "$(git -C "$CL" status --porcelain -- $P)" ]; then
  git -C "$CL" add -- $P && git -C "$CL" -c user.name=smoke -c user.email=smoke@localhost commit -q -m "smoke: D4.m1 files" -- $P || exit 2
  echo "the D4.m1 files differ from HEAD: committed in the clone only" | tee -a "$OUT/provenance.txt"
else echo "the D4.m1 files are HEAD's" | tee -a "$OUT/provenance.txt"; fi
B=$CL/bs_optimizer/bench
(cd $B && md5sum $FILES run_d4.sh wrap_common.sh) | tee -a "$OUT/provenance.txt"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
unset GATE RUNQ_LOCK REPRO_LOG YD4M1 YD4M1REF
TINY="YV=16 YD=8 YT=8 YNB=1 YB=4 YHO=16"
SM="YD4SMOKE=1 YD4STATES=10,20 YD4NB=4 YD4BSZ=4 YD4ND=16 YD4NA=16 YD4NRHO=8"
CM4=c1c77993d0fbb6e14c9ea96851dbfaef
CM=c6c495a22dec0d24545bc8d2bfc0839c
IMG=nersc/pytorch:26.01.01
W4="env D4_WRAP_SMOKE=1 YDEV=cpu $TINY $SM YCONMD5=$CM4"
WM="env D4M1_WRAP_SMOKE=1 YDEV=cpu $TINY $SM YCONMD5=$CM"
F='grep -v -i -e pynvml -e FutureWarning'
rc=0
need() { if eval "$2"; then echo "  ok: $1"; else echo "  NOT MET: $1"; rc=1; fi; }
gone() { [ ! -e "$1" ] && [ ! -e "$1.log" ]; }

echo "== (1) tiny-model states (run_d4.sh repro stage)"
$W4 YD4STAGE=repro YOUT=$D4OUT/repro bash $B/run_d4.sh > $OUT/w_repro.out 2>&1; r=$?
need "repro wrapper exit 0 and 'D4 repro wrapper complete'" "[ $r = 0 ] && grep -qxF 'D4 repro wrapper complete ($D4OUT/repro.log)' $D4OUT/repro/provenance.txt"

echo "== (2) baseline onestep, YD4M1 off (run_d4.sh, dense, MINRES 2500)"
$W4 YD4DENSE=1 YD4LSIT=2500 YD4STAGE=onestep YD4IN=$D4OUT/repro YOUT=$D4OUT/base YD4A3=coupled bash $B/run_d4.sh > $OUT/w_base.out 2>&1; r=$?
need "baseline exit 0, 'D4 OK', no D4.m1 line" "[ $r = 0 ] && grep -qx 'D4 OK' $OUT/w_base.out && ! grep -q -e 'D4.m1 CHECK' -e '^d42s_k' -e '/d4_m1.py' $OUT/w_base.out"

echo "== (3) run_d4m1.sh, dense checks, check (i) against (2)"
$WM YD4DENSE=1 YD4LSIT=2500 YD4M1REF=$D4OUT/base/results.json YD4STAGE=onestep YD4IN=$D4OUT/repro YOUT=$OUT/m1 YD4A3=coupled bash $B/run_d4m1.sh > $OUT/w_m1.out 2>&1; r=$?
grep -e 'D4.m1' -e '^d4[256]s_k' -e '^alpha_k' -e '^D4M1 OK' -e '^INVESTIGATE' -e 'Error' -e 'exit' $OUT/w_m1.out | $F | cut -c1-260
need "run_d4m1.sh exit 0, 'D4 ONESTEP DONE' and 'D4M1 OK'" "[ $r = 0 ] && grep -qx 'D4 ONESTEP DONE' $OUT/w_m1.out && grep -qx 'D4M1 OK' $OUT/w_m1.out"
need "checks (i), (ii), (iii) printed per state, none failed" "[ \$(grep -c 'D4.m1 CHECK (i) A0-A3' $OUT/w_m1.out) = 2 ] && [ \$(grep -c 'D4.m1 CHECK (ii)' $OUT/w_m1.out) = 2 ] && [ \$(grep -c 'D4.m1 CHECK (iii)' $OUT/w_m1.out) = 2 ] && ! grep -q 'check (i*) failed' $OUT/w_m1.out"
need "one outcome line" "[ \$(grep -Ec 'D4.m1 OUTCOME (A:|B:|C:|indeterminate:)' $OUT/w_m1.out) = 1 ]"
for k in 10 20; do for key in d42s d52s d46s alpha; do
  need "PREDICT key ${key}_k$k printed once, number last" "[ \$(grep -c '${key}_k$k' $OUT/w_m1.out) = 1 ] && grep -Eq '^${key}_k$k = -?[0-9.]+(e-?[0-9]+)?$' $OUT/w_m1.out"
done; done
need "import subset check passed with d4_m1.py imported" "grep -q 'import md5 .*d4_m1.py' $OUT/m1.log && grep -qx 'import subset check exit 0' $OUT/m1/provenance.txt"
timeout 300 shifter --image=$IMG python -u - $OUT/m1 $D4OUT/base > $OUT/checks.txt 2>&1 <<'EOF'
import json, os, sys, torch
m1, base = (json.load(open(os.path.join(p, "results.json"))) for p in sys.argv[1:3])
ok = m1["complete"]
for k, s in m1["states"].items():
    m, b = s["m1"], base["states"][k]
    same = all(s["summary"][a]["dec_mean"] == b["summary"][a]["dec_mean"] or
               abs(s["summary"][a]["dec_mean"] - b["summary"][a]["dec_mean"]) <= 1e-9 * abs(b["summary"][a]["dec_mean"])
               for a in ("A0", "A1", "A2", "A3"))
    sm, D, con = m["summary"], m["D"], m["contrasts"]
    arith = all(abs(con["%s-%s" % p]["mean"] - (sm[p[0]]["dec_mean"] - sm[p[1]]["dec_mean"])) <= 1e-9 for p in
                (("A4", "A6s"), ("A5", "A6s"), ("A4", "A6"), ("A6", "A6s"), ("A4", "A5"), ("A4", "A2s"), ("A5", "A2s"), ("A3s", "A2s")))
    g = m["gains_full"]
    T = lambda v: torch.tensor(v, dtype=torch.float64)
    cst = m["scales"]["cstar"]
    shapes = (T(g["A5"]["alpha"]).sub(T(g["A5"]["gamma"])).abs().max() < 1e-12
              and T(g["A6"]["alpha"]).sub(cst).abs().max() < 1e-12
              and T(g["A6s"]["alpha"]).sub(m["scales"]["A6s"]).abs().max() < 1e-12
              and T(g["A2s"]["alpha"]).sub(m["scales"]["A2s"]).abs().max() < 1e-12)
    # A2s / A3s: the batch line scale zeroes d/ds of the batch-mean Phi_1 at the recorded arms
    line = True
    for a, src in (("A2s", "A2"), ("A3s", "A3")):
        rs, rn = s["arms"][src], m["arms"][a]
        lam = m["scales"][a] / cst
        for r0, r1 in zip(rs, rn):
            xd = r0["phi1"] - 0.5 * r0["dGd"]
            line = line and abs(r1["phi1"] - (lam * xd + 0.5 * lam * lam * r0["dGd"])) <= 1e-8 * max(abs(r1["phi1"]), abs(xd * lam), 1e-300)
    dense = m["dense"]["D_rel_max"] < 1e-6 and m["dense"]["phi1_direct_rel_max"] < 1e-8
    checks = {"A0-A3 equal the baseline": same, "contrast arithmetic": arith, "gain shapes": bool(shapes),
              "line-scaled Phi_1": line, "direct G-product D and Phi_1": dense, "perseq saved": os.path.exists(m["perseq_file"]["path"])}
    print("k=%s" % k, checks, "D_rel_max %.3g phi1 %.3g (iii) %s M min eig %.3g" % (m["dense"]["D_rel_max"],
          m["dense"]["phi1_direct_rel_max"], m["check_iii"], m["M_min_eig_full"]))
    ok = ok and all(checks.values())
print("M1SMOKE", "yes" if ok else "no")
EOF
cat $OUT/checks.txt | $F | cut -c1-400
need "A0-A3 unchanged, contrasts, gain shapes, line scales, direct checks" "grep -q '^M1SMOKE yes' $OUT/checks.txt"

echo "== (3b) a positive-definite M (|D| = 256, 16 batches): check (iii) runs, direct checks"
$WM YD4ND=256 YD4NB=16 YD4DENSE=1 YD4LSIT=2500 YD4STAGE=onestep YD4IN=$D4OUT/repro YOUT=$OUT/pd YD4A3=coupled bash $B/run_d4m1.sh > $OUT/w_pd.out 2>&1; r=$?
grep -e 'D4.m1 CHECK (iii)' -e 'smallest eigenvalue full-data' -e 'DENSE CHECK D4.m1' -e '^D4M1 OK' $OUT/w_pd.out | cut -c1-260
need "positive-definite case: exit 0, 'D4M1 OK', check (iii) 'yes' at both states, no D4.m1 INVESTIGATE" "[ $r = 0 ] && grep -qx 'D4M1 OK' $OUT/w_pd.out && [ \$(grep -c 'D4.m1 CHECK (iii).*: yes$' $OUT/w_pd.out) = 2 ] && ! grep -q '^INVESTIGATE.*D4.m1' $OUT/w_pd.out"
need "positive-definite case: direct G-product checks" "[ \$(grep -Ec 'DENSE CHECK D4.m1.*max rel [0-9.]+e-(0[7-9]|1[0-9]);.*max rel [0-9.]+e-(0[89]|1[0-9])' $OUT/w_pd.out) = 2 ]"

echo "== (4) check (i) negative: a perturbed reference stops the run"
timeout 120 shifter --image=$IMG python -u -c "import json,sys; R=json.load(open(sys.argv[1])); R['states']['10']['summary']['A2']['dec_mean']*=1.01; json.dump(R,open(sys.argv[2],'w'))" $D4OUT/base/results.json $OUT/badref.json
$WM YD4LSIT=2500 YD4M1REF=$OUT/badref.json YD4STAGE=onestep YD4IN=$D4OUT/repro YOUT=$OUT/neg YD4A3=coupled bash $B/run_d4m1.sh > $OUT/w_neg.out 2>&1; r=$?
need "perturbed reference: wrapper exit 6, 'INVESTIGATE: k=10 D4.m1 check (i) failed', no 'D4M1 OK', no PREDICT key" "[ $r = 6 ] && grep -q '^INVESTIGATE: k=10 D4.m1 check (i) failed' $OUT/w_neg.out && ! grep -q '^D4M1 OK' $OUT/w_neg.out && ! grep -q '^d42s_k' $OUT/w_neg.out"

echo "== (5) refusals: each exits before any write"
G=$SCRATCH/hn_logs/bso_D4/d4m1_refusal_$$                        # a gated YOUT that must never appear
w8() { local tag=$1 want=$2 code=$3 yout=$4; shift 4; local o r; o=$(env -u D4M1_WRAP_SMOKE "$@" YOUT=$yout bash $B/run_d4m1.sh 2>&1); r=$?
  need "refused: $tag (exit $code), nothing written" "[ $r = $code ] && echo \"\$o\" | grep -q \"$want\" && gone $yout"; }
GW="env YDEV=cuda YCONMD5=$CM YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YD4A3=coupled"
w8 "gated: wrong contract md5" "is not the signed contract md5" 3 $G $GW YCONMD5=abc
w8 "gated: a smoke-only variable (YD4NB)" "YD4NB is a smoke/size variable" 3 $G $GW YD4NB=4
w8 "gated: the reference override" "YD4M1REF is a smoke/size variable" 3 $G $GW YD4M1REF=/tmp/x
w8 "gated: YDEV=cpu" "a gated run needs YDEV=cuda" 3 $G $GW YDEV=cpu
w8 "gated: the repro stage" "YD4STAGE must be onestep" 2 $G $GW YD4STAGE=repro
w8 "gated: A3 decoupled" "needs YD4A3=coupled" 3 $G $GW YD4A3=decoupled
w8 "gated: YOUT outside bso_D4" "YOUT must be under" 3 $OUT/gated_elsewhere $GW
w8 "smoke: YD4IN outside held/" "YD4IN must be under" 3 $OUT/r_in $WM YD4STAGE=onestep YD4IN=/tmp/x
o=$(env YDEV=cpu YLOSS=ce $TINY $SM YD4M1=1 YD4A3=oneblock timeout 300 shifter --image=$IMG python -u $B/d4_onestep.py onestep $D4OUT/repro $OUT/r_a3 2>&1 | $F | tail -2)
need "refused (python): YD4M1=1 with YD4A3=oneblock" "echo \"\$o\" | grep -q 'needs YD4A3=coupled'"

echo "== (6) units: the reading rule"
env YDEV=cpu timeout 300 shifter --image=$IMG python -u - $B > $OUT/units.txt 2>&1 <<'EOF'
import sys
sys.path.insert(0, sys.argv[1])
import d4_m1 as m
row = lambda k, c46, c54, in4=64, in6=64, pd=True: {"k": k, "c46": (c46, 1.0), "c54": (c54, 1.0), "in4": in4, "in6s": in6, "pd": pd}
R = lambda *rs: m.reading(list(rs), 64)
u = []
a = R(row(300, 3, 0), row(500, 3, -1.9), row(550, 0, -9))
u.append(a["outcome"] == "A" and a["equal_to_gains"] is True)
a = R(row(300, 3, 0), row(500, 3, -2.1), row(550, 0, 0))
u.append(a["outcome"] == "A" and a["equal_to_gains"] is False)
u.append(R(row(300, 3, 0), row(500, 1, 0), row(550, -3, 0))["outcome"] == "B")
u.append(R(row(300, 3, 0, 32), row(500, 3, 0), row(550, 1, 0))["outcome"] == "B")    # 32/64 is not 'most'
u.append(R(row(300, 3, 0, 10), row(500, 3, 0, 64, 10), row(550, 3, 0))["outcome"] == "C")
u.append(R(row(300, 3, 0, pd=False), row(500, 3, 0, pd=False), row(550, 3, 0))["outcome"] == "N")
u.append(R(row(300, 3, 0, pd=False), row(500, 3, 0), row(550, 1, 0))["outcome"] == "B")
# check (ii)'s identity with d4_onestep's own h_term: Pi x~ arbitrary (a large solve error), Pi m- = x - Pi x~ as the run forms it
import torch, d4_onestep as d
torch.manual_seed(0)
names = ["a", "b", "c"]
V = lambda: {n: torch.randn(50, dtype=torch.float64) for n in names}
x, Axt, Pxt = V(), V(), V()
Gmx, ncorr, cst = torch.randn(3, 3, dtype=torch.float64), torch.randn(3, dtype=torch.float64), 0.0161
tp = lambda a, b: torch.tensor([float((a[n] * b[n]).sum()) for n in names], dtype=torch.float64)
h = d.h_term(Axt, {n: x[n] - Pxt[n] for n in names}, Gmx, cst)
t3, direct = tp(Pxt, Axt) - ncorr + h + cst * Gmx.sum(0), tp(x, Axt) - ncorr
rel = float((t3 - direct).abs().max() / direct.abs().max())
print("T3ID rel %.3g" % rel, "yes" if rel <= 1e-12 else "no")
print("UNITS", u, "yes" if all(u) else "no")
EOF
cat $OUT/units.txt | $F
need "reading rule A / B / C / not positive definite" "grep -q '^UNITS .* yes$' $OUT/units.txt"
need "T3's r_g equals the direct r_g whatever Pi x~ is (d4_onestep's h_term)" "grep -q '^T3ID .* yes$' $OUT/units.txt"

echo "== cleanup: the clone"
rm -rf "$CL"
echo "end $(date -Is) rc=$rc" | tee -a "$OUT/provenance.txt"
[ $rc = 0 ] && echo "SMOKE OK ($OUT)" || echo "SMOKE NOT MET ($OUT)"
exit $rc
