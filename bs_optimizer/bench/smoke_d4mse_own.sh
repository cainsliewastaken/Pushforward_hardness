#!/bin/bash
# smoke_d4mse_own.sh -- D4MSE.m1 CPU smoke (contract bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md, RUN PLAN 1,
# d4mse_own_smoke_cpu).  A shared git clone of ~/Pushforward_hardness at HEAD; d4_ownscale.py, run_d4mse_own.sh and this script
# (the installed ones when run from bs_optimizer/bench) are copied into it and committed there if they differ.  CPU only (CUDA
# hidden, YDEV=cpu, 4 threads), tiny model, squared error; outputs only under $SCRATCH/hn_logs/held/D4MSE.m1/smoke/.
#  (1) a tiny replay and one-step through the installed d4_onestep.py; (2) d4_ownscale.py on them through the wrapper: check 4
#  passes, 'D4OWN OK'; (3) one saved `dec` altered: stops, nothing read; altered set md5: stops; (4) s_b two ways (records; x.d
#  and d^T G d of a dense G) agrees, Phi_1 at s_b below Phi_1 at c*, the rule's readings on made-up losses; (5) wrapper
#  refusals; (6) the gate's stop markers.
# Usage: ./smoke_d4mse_own.sh      (foreground, minutes, no GPU).  Pass line: SMOKE OK.
set -u
STAGE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
REPO=$HOME/Pushforward_hardness
ROOT=$SCRATCH/hn_logs/held/D4MSE.m1
OUT=$ROOT/smoke/run_$(date +%Y%m%d_%H%M%S)_$$
CL=$OUT/clone
mkdir -p "$OUT" || exit 2
echo "host $(hostname) pid $$ start $(date -Is) repo HEAD $(git -C $REPO rev-parse --short HEAD) out $OUT" | tee "$OUT/provenance.txt"
git clone -q --shared "$REPO" "$CL" || exit 2
F3="bs_optimizer/bench/d4_ownscale.py bs_optimizer/bench/run_d4mse_own.sh bs_optimizer/bench/smoke_d4mse_own.sh"
cp -p "$STAGE/d4_ownscale.py" "$STAGE/run_d4mse_own.sh" "$STAGE/smoke_d4mse_own.sh" "$CL/bs_optimizer/bench/" || exit 2
if [ -n "$(git -C "$CL" status --porcelain -- $F3)" ]; then
  git -C "$CL" add -- $F3 && git -C "$CL" -c user.name=smoke -c user.email=smoke@localhost commit -q -m "smoke: D4MSE.m1 files" -- $F3 || exit 2
  echo "the D4MSE.m1 files differ from HEAD: committed in the clone only" | tee -a "$OUT/provenance.txt"
else echo "the D4MSE.m1 files are HEAD's" | tee -a "$OUT/provenance.txt"; fi
B=$CL/bs_optimizer/bench
{ echo "clone $CL HEAD $(git -C $CL rev-parse --short HEAD)"
  md5sum "$STAGE/d4_ownscale.py" "$STAGE/run_d4mse_own.sh" "$0" "$B/wrap_common.sh"
  (cd $B && md5sum d4_onestep.py yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py gate_check.py); } | tee -a "$OUT/provenance.txt"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
unset GATE RUNQ_LOCK REPRO_LOG YD4POOLREF
TINY="YV=16 YD=8 YT=8 YNB=1 YB=4 YHO=16 YO=16"
SM="YD4SMOKE=1 YD4STATES=10,20 YD4NB=4 YD4BSZ=4 YD4ND=16 YD4NA=16 YD4NRHO=8"
CM=$(md5sum < "$B/../active/inbox/2026-12-14_D4MSE.m1.md" | cut -c1-32)
E0="env YDEV=cpu YLOSS=mse YSEED=5 $TINY $SM"
IMG=nersc/pytorch:26.01.01
F='grep -v -i -e pynvml -e FutureWarning'
rc=0
need() { if eval "$2"; then echo "  ok: $1"; else echo "  NOT MET: $1"; rc=1; fi; }
gone() { [ ! -e "$1" ] && [ ! -e "$1.log" ]; }

echo "== (1) tiny replay and one-step through the installed d4_onestep.py"
(cd $B && $E0 timeout 600 shifter --image=$IMG python -u d4_onestep.py replay $OUT/repro) > $OUT/repro.out 2>&1; r=$?
need "tiny replay exit 0" "[ $r = 0 ] && grep -q 'D4 REPLAY SMOKE DONE' $OUT/repro.out"
(cd $B && $E0 timeout 600 shifter --image=$IMG python -u d4_onestep.py onestep $OUT/repro $OUT/os) > $OUT/os.out 2>&1; r=$?
need "tiny one-step exit 0, 'D4 ONESTEP DONE'" "[ $r = 0 ] && grep -qx 'D4 ONESTEP DONE' $OUT/os.out"

echo "== (2) d4_ownscale.py through the wrapper"
W="env D4OWN_WRAP_SMOKE=1 YDEV=cpu YLOSS=mse $TINY $SM YCONMD5=$CM"
$W YOWNREP=$OUT/repro YOWNOS=$OUT/os YOUT=$OUT/own bash $B/run_d4mse_own.sh > $OUT/w_own.out 2>&1; r=$?
grep -e 'SETS OK' -e 'CHECK1' -e 'SCALE k' -e '_DEC k' -e '_MINUS_' -e 'RULE' -e 'K500' -e 'exit' -e 'PROVENANCE' -e '^D4OWN' $OUT/w_own.out | $F | cut -c1-260
need "wrapper exit 0, 'D4OWN OK' as a whole line" "[ $r = 0 ] && grep -qx 'D4OWN OK' $OUT/w_own.out"
need "check 4 at both states, then 2 RULE lines, 1 outcome, 1 K500 line" "[ \$(grep -c 'CHECK1 k=.*-> ok' $OUT/w_own.out) = 2 ] && [ \$(grep -c 'RULE k=' $OUT/w_own.out) = 2 ] && [ \$(grep -c 'RULE OUTCOME' $OUT/w_own.out) = 1 ] && [ \$(grep -c 'K500:' $OUT/w_own.out) = 1 ]"

echo "== (3) negative tests: one saved dec altered; one set md5 altered"
env YDEV=cpu timeout 120 shifter --image=$IMG python -u - $OUT <<'EOF'
import json, os, sys
o = sys.argv[1]
for tag in ("os_dec", "os_md5"):
    R = json.load(open(os.path.join(o, "os", "results.json")))
    if tag == "os_dec":
        row = R["states"]["20"]["arms"]["A3"][1]
        row["dec"] += max(1e-5, 1e-3 * abs(row["dec"]))
    else:
        R["sets"]["A"]["x_md5"] = "0" * 32
    os.makedirs(os.path.join(o, tag))
    json.dump(R, open(os.path.join(o, tag, "results.json"), "w"))
EOF
$W YOWNREP=$OUT/repro YOWNOS=$OUT/os_dec YOUT=$OUT/own_dec bash $B/run_d4mse_own.sh > $OUT/w_dec.out 2>&1; r=$?
need "altered dec: exit 2, column-0 INVESTIGATE at k=20, no reading, no 'D4OWN OK'" \
  "[ $r = 2 ] && grep -q '^INVESTIGATE: k=20 1 of 8 per-batch decreases' $OUT/w_dec.out && ! grep -Eq '_DEC k=|RULE k=|^D4OWN' $OUT/w_dec.out"
$W YOWNREP=$OUT/repro YOWNOS=$OUT/os_md5 YOUT=$OUT/own_md5 bash $B/run_d4mse_own.sh > $OUT/w_md5.out 2>&1; r=$?
need "altered set md5: exit 2, 'POOL MD5 MISMATCH', no state read" \
  "[ $r = 2 ] && grep -q '^POOL MD5 MISMATCH: .* INVESTIGATE\$' $OUT/w_md5.out && ! grep -q 'CHECK1' $OUT/w_md5.out"

echo "== (4) s_b two ways (records; dense G with H = I), Phi_1 at s_b below Phi_1 at c*, the rule's readings"
(cd $B && $E0 timeout 600 shifter --image=$IMG python -u - $B $OUT) > $OUT/units.txt 2>&1 <<'EOF'
import json, os, sys, torch
sys.path.insert(0, sys.argv[1])
import d4_ownscale as own
from torch.func import jacfwd
d4, ys, sg = own.d4, own.ys, own.sg
o = sys.argv[2]
RJ = json.load(open(os.path.join(o, "os", "results.json")))
sets, info = own.build_sets()
with d4.tf32_off():
    xD, yD = ys.draw(d4.ND, torch.Generator(device=own.DEV).manual_seed(d4.SEED_D))
ok = not own.set_mismatch(info, RJ["sets"]) and d4.md5t(xD) == RJ["sets"]["D"]["x_md5"]
for k in d4.STATES:
    rec = RJ["states"][str(k)]
    cst = rec["cstar"]["cstar"]
    names, th, Aop, m = own.state_parts(torch.load(os.path.join(o, "repro", "states", "state_k%d.pt" % k), map_location=own.DEV))
    J = jacfwd(lambda w: ys.fwd(d4.unflat(w, th, names), xD).reshape(-1))(d4.flat(th, names))
    G = J.T @ J / (xD.shape[0] * ys.T)
    x = d4.flat(sg.big_grad(th, xD, yD), names)
    Am = Aop(m)
    ARs = [Aop(sg.grad_on(th, *sets["B"][b])) for b in range(d4.NB)]
    for X in ("A2", "A3"):
        sc = own.own_scale(rec["arms"][X], cst)
        d = [d4.flat(own.step(names, cst, rec["arms"][X][b]["g"], Am, ARs[b]), names) for b in range(d4.NB)]
        xd = sum(float(x @ v) for v in d) / d4.NB
        dGd = sum(float(v @ G @ v) for v in d) / d4.NB
        r_dense = -xd / dGd
        r = r_dense
        phi = lambda t: t * xd + 0.5 * t * t * dGd
        rel = abs(r_dense / sc["r"] - 1)
        print("k=%d %s s_b/c* records %.10g dense %.10g rel %.3g ; Phi_1 at s_b %.6g, at c* %.6g" % (k, X, sc["r"], r_dense, rel, phi(r), phi(1.0)))
        ok = ok and rel < 1e-6 and sc["phi1_s_b"] <= sc["phi1_cstar"] + 1e-12 * abs(sc["phi1_cstar"]) and abs(sc["phi1_s_b"] / phi(r) - 1) < 1e-6
# the rule on made-up per-sequence losses (arms A2, A3, A2s, A3s; L0 = 1)
g = torch.Generator().manual_seed(1)
L0 = torch.ones(16, dtype=torch.float64)
def mk(a2s, a3s, noise=1e-6):
    L = torch.stack([torch.full((4, 16), 1.0 - v, dtype=torch.float64) for v in (0.1, 0.1, a2s, a3s)])
    return L + noise * torch.randn(L.shape, generator=g, dtype=torch.float64)
v = lambda L, vj=0.0, me=1.0: own.state_verdict(L0, L, vj, me)["state_outcome"]
cases = {"ahead": v(mk(0.1, 0.2)), "not": v(mk(0.1, 0.1)), "proxy": v(mk(0.1, 0.2), vj=100.0), "npd": v(mk(0.1, 0.2), me=-1.0),
         "unresolved": v(mk(0.0, 0.1))}
print("cases", cases)
ok = ok and cases["ahead"] == "5W ahead" and cases["not"] == "not ahead" and cases["proxy"] == "indeterminate" \
    and cases["npd"] == d4.NPD_SIDE and cases["unresolved"].startswith("indeterminate (A2's decrease not resolved")
S = lambda a, b, c: {"1": {"state_outcome": a}, "2": {"state_outcome": b}, "3": {"state_outcome": c}}
oc = lambda s: own.outcome_of(s, [1, 2, 3])["outcome"]
ok = ok and oc(S("5W ahead", "5W ahead", "not ahead")).startswith("5W ahead") and oc(S("not ahead", "not ahead", "x")).startswith("not ahead") \
    and oc(S("5W ahead", "not ahead", "x")).startswith("undecided")
print("UNITSOWN", "yes" if ok else "no")
EOF
cat $OUT/units.txt | $F | cut -c1-300
need "s_b from records = s_b from a dense G; Phi_1(s_b) <= Phi_1(c*); the rule's and outcome's readings" "grep -q '^UNITSOWN yes' $OUT/units.txt"

echo "== (5) wrapper refusals: each exits before any write"
G=$SCRATCH/hn_logs/bso_D4/smoke_own_refusal_$$                        # a gated YOUT that must never appear
w6() { local tag=$1 want=$2 code=$3 yout=$4; shift 4; local o r; o=$(env -u D4OWN_WRAP_SMOKE "$@" YOUT=$yout bash $B/run_d4mse_own.sh 2>&1); r=$?
  need "refused: $tag (exit $code), nothing written" "[ $r = $code ] && echo \"\$o\" | grep -q \"$want\" && gone $yout"; }
GW="env YDEV=cuda YLOSS=mse YCONMD5=$CM"
w6 "gated: wrong contract md5" "is not the signed contract md5" 3 $G $GW YCONMD5=abc
w6 "gated: a smoke-only variable (YD4NB)" "YD4NB is a smoke/size variable" 3 $G $GW YD4NB=4
w6 "gated: hand-set inputs" "YOWNOS is a smoke/size variable" 3 $G $GW YOWNOS=$OUT/os
w6 "gated: YDEV=cpu" "a gated run needs YDEV=cuda" 3 $G $GW YDEV=cpu
w6 "gated: YLOSS=ce" "YLOSS must be mse" 3 $G $GW YLOSS=ce
w6 "gated: YOUT outside bso_D4" "YOUT must be under" 3 $OUT/gated_elsewhere $GW
w6 "smoke switch with GATE set" "is refused when GATE is set" 3 $OUT/r_gate env GATE=D4MSE.m1 D4OWN_WRAP_SMOKE=1 YDEV=cpu YCONMD5=$CM
w6 "smoke: inputs outside the root" "YOWNOS must be under" 3 $OUT/r_in $W YOWNREP=$OUT/repro YOWNOS=/tmp/x

echo "== (6) the gate's stop markers"
timeout 120 shifter --image=$IMG python -u - $B/gate_check.py $OUT > $OUT/markers.txt 2>&1 <<'EOF'
import os, re, sys
src = open(sys.argv[1]).read()
pats = [re.compile(eval(m.group(1)), re.I if ", re.I)" in m.group(0) else 0)
        for m in re.finditer(r"^STOPMARK(?:_I)? = re\.compile\((r\"[^\n]*?\")(?:, re\.I)?\)", src, re.M)]
print("patterns", len(pats))
for f in ("w_own.out", "w_dec.out", "w_md5.out"):
    t = open(os.path.join(sys.argv[2], f), errors="replace").read()
    print("MARKERS", f, sorted(set(m.group(0) for p in pats for m in p.finditer(t))) or "none")
EOF
cat $OUT/markers.txt
need "two patterns; no stop marker in the passing log; one in each stopped log" \
  "grep -qx 'patterns 2' $OUT/markers.txt && grep -qx 'MARKERS w_own.out none' $OUT/markers.txt && grep -q '^MARKERS w_dec.out \[.*INVESTIGATE' $OUT/markers.txt && grep -q '^MARKERS w_md5.out \[.*INVESTIGATE' $OUT/markers.txt"

echo "== cleanup: the clone"
rm -rf "$CL"
echo "end $(date -Is) rc=$rc" | tee -a "$OUT/provenance.txt"
[ $rc = 0 ] && echo "SMOKE OK ($OUT)" || echo "SMOKE NOT MET ($OUT)"
exit $rc
