#!/bin/bash
# smoke_d4.sh -- D4 rev 2.8 CPU smoke, code_r26b (contract md5 c1c77993d0fbb6e14c9ea96851dbfaef RUN PLAN 1, d4_smoke_cpu_r26).
# A shared git clone of ~/Pushforward_hardness at HEAD; the D4 files beside this script (d4_onestep.py, run_d4.sh, smoke_d4.sh:
# the installed ones when run from bs_optimizer/bench) are copied into it and committed there if they differ; the real HOME and
# the real $SCRATCH inputs, read only; CPU only (CUDA hidden, YDEV=cpu, 4 threads); outputs only under
# $SCRATCH/hn_logs/held/D4/smoke_r26/run_<ts>_<pid>/ (the smoke root of run_d4.sh); the clone is deleted at the end.
# Runs run_d4.sh END TO END as the RUN spec calls it (D4_WRAP_SMOKE=1 stubs only repro_ok, the GPU-only check):
#  (1) repro stage (tiny model states, through the wrapper); (2) onestep, dense checks (MINRES 2500): the rev 2.2 closed forms,
#  Pi e_j = e_j, Q_C, n's correction, leave-group-0-out targets, the coupled D_X jackknife with linear term n + h, h against the
#  dense G and Pi, n + h against the direct Phi_1 derivative, the records without h and with h(-j), z'_c / SE_c, the TEST lines,
#  x_groups md5; the forced non-PD state (the tiny model's k=10 corrected M) and the PD k=20; the floor columns; pass 'D4 OK';
#  (3),(4) A3 decoupled / oneblock; (5) forced XNOISE-DOMINATED; (6) forced stop and (7) forced NaN rho^ (stop markers in the
#  smoke logs only); (8) wrapper refusals, gated and smoke paths, each leaving no YOUT and no log; (9) python refusals;
#  (10) per_tensor_grams without AEs unchanged, with AEs its GE, XE, ME blocks against direct Grams; (11) stop markers and the
#  PASSMARK; (12) units: state_reading, side counting, satterthwaite, the one-sided floor.
# Usage: ./smoke_d4.sh      (foreground, minutes, no GPU).  Pass line: SMOKE OK.
set -u
STAGE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)          # the bench (installed) or the staged folder
REPO=$HOME/Pushforward_hardness
OUT=$SCRATCH/hn_logs/held/D4/smoke_r26/run_$(date +%Y%m%d_%H%M%S)_$$
CL=$OUT/clone
mkdir -p "$OUT" || exit 2
echo "host $(hostname) pid $$ start $(date -Is) repo HEAD $(git -C $REPO rev-parse --short HEAD) out $OUT" | tee "$OUT/provenance.txt"
git clone -q --shared "$REPO" "$CL" || exit 2
D4F="bs_optimizer/bench/d4_onestep.py bs_optimizer/bench/run_d4.sh bs_optimizer/bench/smoke_d4.sh"
cp -p "$STAGE/d4_onestep.py" "$STAGE/run_d4.sh" "$STAGE/smoke_d4.sh" "$CL/bs_optimizer/bench/" || exit 2
if [ -n "$(git -C "$CL" status --porcelain -- $D4F)" ]; then
  git -C "$CL" add -- $D4F && git -C "$CL" -c user.name=smoke -c user.email=smoke@localhost commit -q -m "smoke: D4 code_r26b files" -- $D4F || exit 2
  echo "the D4 files differ from HEAD: committed in the clone only" | tee -a "$OUT/provenance.txt"
else echo "the D4 files are HEAD's" | tee -a "$OUT/provenance.txt"; fi
B=$CL/bs_optimizer/bench
{ echo "clone $CL HEAD $(git -C $CL rev-parse --short HEAD)"
  md5sum "$STAGE/d4_onestep.py" "$STAGE/run_d4.sh" "$B/d4_onestep.py" "$B/run_d4.sh" "$B/wrap_common.sh" "$0"
  (cd $B && md5sum yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py gate_check.py); } | tee -a "$OUT/provenance.txt"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
unset GATE RUNQ_LOCK REPRO_LOG
TINY="YV=16 YD=8 YT=8 YNB=1 YB=4 YHO=16"
SM="YD4SMOKE=1 YD4STATES=10,20 YD4NB=4 YD4BSZ=4 YD4ND=16 YD4NA=16 YD4NRHO=8"
CM=c1c77993d0fbb6e14c9ea96851dbfaef
SR=$SCRATCH/hn_logs/held/D4/smoke_r26/$(basename $OUT)          # smoke YOUT root (inside the smoke root of run_d4.sh)
WS="env D4_WRAP_SMOKE=1 YDEV=cpu $TINY $SM YCONMD5=$CM"
F='grep -v -i -e pynvml -e FutureWarning'
rc=0
need() { if eval "$2"; then echo "  ok: $1"; else echo "  NOT MET: $1"; rc=1; fi; }
gone() { [ ! -e "$1" ] && [ ! -e "$1.log" ]; }

echo "== (1) repro stage through the wrapper (tiny model states)"
$WS YD4STAGE=repro YOUT=$SR/repro bash $B/run_d4.sh > $OUT/w_repro.out 2>&1; r=$?
grep -e 'WRAPPER SMOKE' -e 'STUBBED' -e 'REPLAY SMOKE' -e 'exit' -e 'PROVENANCE' -e 'wrapper complete' $OUT/w_repro.out | $F | cut -c1-200
need "repro wrapper exit 0 and 'D4 repro wrapper complete'" "[ $r = 0 ] && grep -qxF 'D4 repro wrapper complete ($SR/repro.log)' $SR/repro/provenance.txt"

echo "== (2) onestep through the wrapper, dense checks, A3 coupled, MINRES 2500"
$WS YD4DENSE=1 YD4LSIT=2500 YD4STAGE=onestep YD4IN=$SR/repro YOUT=$SR/os_dense YD4A3=coupled bash $B/run_d4.sh > $OUT/w_dense.out 2>&1; r=$?
grep -e 'REPLAY INPUT OK' -e 'k=20: c ' -e 'TEST' -e 'JACKKNIFE' -e 'D_X with and without h' -e 'linear term of D_X' -e 'RESOLVABILITY' -e "z'_c" -e 'DENSE CHECK' -e 'Phi_1 check' -e 'RULE' -e 'D4 OK' -e 'exit' $OUT/w_dense.out | $F | cut -c1-330
need "onestep wrapper exit 0, 'D4 ONESTEP DONE' and the PASSMARK 'D4 OK' as whole lines" "[ $r = 0 ] && grep -qx 'D4 ONESTEP DONE' $OUT/w_dense.out && grep -qx 'D4 OK' $OUT/w_dense.out"
timeout 300 shifter --image=nersc/pytorch:26.01.01 python -u - $SR/os_dense > $OUT/dense_checks.txt 2>&1 <<'EOF'
import json, math, sys, os, hashlib, torch
out = sys.argv[1]
R = json.load(open(os.path.join(out, "results.json")))
ok = R["complete"]
def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()
for k, s in R["states"].items():
    d, jk, zc = s["dense_check"], s["jk"], s["e12"]["zprime_c"]
    D = jk["Delta"]
    v = torch.tensor(D["loo"], dtype=torch.float64)
    bias = 7 * (float(v.mean()) - D["full"]); var = 7 / 8 * float(((v - v.mean()) ** 2).sum())
    zc_ok = abs(zc["mean"] - (s["e12"]["zprime"]["mean"] - bias)) <= 1e-12 * max(1, abs(zc["mean"])) and \
        abs(zc["se"] ** 2 - (s["e12"]["zprime"]["se"] ** 2 + var)) <= 1e-12 * max(1e-30, zc["se"] ** 2)
    jk_ok = abs(bias - D["bias"]) <= 1e-12 * max(1, abs(bias)) and abs(var - D["var"]) <= 1e-12 * max(1e-30, var)
    xg = s["x_groups_file"]; xg_ok = md5(xg["path"]) == xg["md5"] and torch.load(xg["path"])["x_groups"][s["targets"]["names"][0]].shape[0] == 8
    nz = s["noise"]["sizes"]; test_ok = [z["dof"] for z in nz] == [7, 3, 1] and all(z["eff_dof"] is not None for z in nz)
    NPD = "indeterminate (M with P^_c not positive definite)"
    side_ok = s["e12"]["side"] in (None, "5W ahead", "not ahead", "indeterminate", NPD)
    mev = s["targets"]["M_min_eigenvalue"]; npd = mev <= 0
    trPc = [a - b for a, b in zip(s["targets"]["trP_raw"], s["targets"]["trC"])]
    row = [r_ for r_ in R["rule"]["rows"] if r_["k"] == int(k)][0]
    m2_ok = (s["e12"]["M_not_pd"] == npd) and ((s["e12"]["side"] == NPD and row["state_outcome"] == NPD and "investigate" in s)
                                               if npd else (s["e12"]["side"] != NPD and row["state_outcome"] != NPD and "investigate" not in s))
    zp = s["e12"]["zprime"]; vj = (zc["sd_jk_Delta"]) ** 2
    parts = [(zp["se_batch_part"] ** 2, zp["B"] - 1), (zp["se_seq_part"] ** 2, zp["F"] - 1), (vj, 7)]
    dof = sum(v for v, _ in parts) ** 2 / sum(v * v / dd for v, dd in parts)
    g7_ok = abs(zc["satterthwaite_dof_record"] - dof) <= 1e-9 * dof
    coup_ok = jk["Delta_form"].startswith("coupled") and "Delta_pertensor_record" in jk and abs(jk["A3"]["D"] - jk["A2"]["D"] - D["full"]) <= 1e-12 * max(1, abs(D["full"]))
    T = lambda v: torch.tensor(v, dtype=torch.float64)
    nn, hh, he, bb, aa = T(jk["n"]), T(jk["h"]), T(jk["h_e"]), T(jk["b"]), T(jk["a"])
    cs = float(s["cstar"]["cstar"])                                              # b = c* (n + h)
    g2, g3, G2, G3 = T(jk["A2"]["g"]), T(jk["A3"]["g"]), T(jk["A2"]["g_loo"]), T(jk["A3"]["g_loo"])
    sc = max(abs(D["full"]), float(v.abs().max()), 1e-300)
    b_ok = float((bb - cs * (nn + hh)).abs().max()) <= 1e-12 * float(bb.abs().max()) and float(hh.abs().max()) > 0
    ds = lambda g: float((bb * g - 0.5 * aa * g * g).sum())
    pt_ok = abs(jk["Delta_pertensor_record"]["full"] - (ds(g3) - ds(g2))) <= 1e-10 * max(abs(ds(g3)), abs(ds(g2)), 1e-300)
    n0_ok = abs(jk["Delta_noh_record"]["full"] - (D["full"] - cs * float((g3 - g2) @ hh))) <= 1e-9 * max(sc, abs(cs * float((g3 - g2) @ hh)))
    n0_ok = n0_ok and all(abs(jk["Delta_noh_record"]["loo"][j] - (D["loo"][j] - cs * float((G3[j] - G2[j]) @ hh))) <= 1e-9 * max(sc, abs(D["loo"][j])) for j in range(8))
    hl = jk["Delta_hloo_record"]
    hl_ok = abs(hl["full"] - D["full"]) <= 1e-12 * sc and all(
        abs(hl["loo"][j] - (D["loo"][j] - cs * float((G3[j] - G2[j]) @ he[j]) / 7)) <= 1e-9 * max(sc, abs(D["loo"][j])) for j in range(8))
    he_ok = float(he.sum(0).abs().max()) <= 1e-9 * max(float(he.abs().max()), 1e-300)   # sum_j e_j = 0
    floor_ok = row["resolvability_without_floor"] == s["e12"]["resolvability_without_floor"] and \
        row["floor_sensitive"] == (row["resolvability"] != row["resolvability_without_floor"])
    print("k=%s M min eig %.4g npd %s trP_c min %.4g side %r outcome %r sat_dof %.4g" % (k, mev, npd, min(trPc), s["e12"]["side"], row["state_outcome"], zc["satterthwaite_dof_record"]))
    checks = {"Grams": d["worst_rel"] < 1e-10, "n_minres": d["n_rel"] < 0.02, "Pi_e": d["Pi_e_max"] < 1e-6, "QC": d["QC"] < 1e-10,
              "n_corr": d["n_corr"] < 1e-6, "jk_A2_loo0": d["jk_A2_g_loo0"] < 1e-10, "jk_A3_loo0": d["jk_A3_g_loo0"] < 1e-5,
              "phi1_direct": s["phi1_direct_rel_max"] < 1e-8, "jackknife_arith": jk_ok, "zprime_c": zc_ok, "x_groups_saved": xg_ok,
              "TEST_dof": test_ok, "side": side_ok,
              "M1_coupled_full": d["jk_coupled_full"] < 1e-5, "M1_coupled_loo": d["jk_coupled_loo"] < 1e-5,
              "M1_coupled_bias": d["jk_coupled_bias"] < 1e-4, "M1_coupled_var": d["jk_coupled_var"] < 1e-4, "M1_rule_reads_coupled": coup_ok,
              "M2_reading": m2_ok, "G7_dof": g7_ok,
              "h_dense_G": d["h_dense_G"] < 1e-8, "h_e_dense_G": d["h_e_dense_G"] < 1e-6, "h_dense_Pi": d["h_dense_Pi"] < 0.02,
              "r_direct": d["r_direct"] < 1e-8, "b_is_n_plus_h": b_ok, "pertensor_record": pt_ok, "noh_record": n0_ok,
              "hloo_record": hl_ok, "h_e_sums_to_0": he_ok, "floor_columns": floor_ok}
    print("k=%s" % k, {kk: (vv, d.get({"Pi_e": "Pi_e_max", "jk_A2_loo0": "jk_A2_g_loo0", "jk_A3_loo0": "jk_A3_g_loo0", "Grams": "worst_rel",
                                         "n_minres": "n_rel", "M1_coupled_full": "jk_coupled_full", "M1_coupled_loo": "jk_coupled_loo",
                                         "M1_coupled_bias": "jk_coupled_bias", "M1_coupled_var": "jk_coupled_var"}.get(kk, kk))) for kk, vv in checks.items()})
    ok = ok and all(checks.values())
print("rule", R["rule"]["outcome"], [(r_["k"], r_["side"], r_["xnoise_dominated"]) for r_ in R["rule"]["rows"]])
st = R["states"]
npds = sorted(k for k, v in st.items() if v["targets"]["M_min_eigenvalue"] <= 0)
negtr_pd = sorted(k for k, v in st.items() if v["targets"]["M_min_eigenvalue"] > 0 and min(a - b for a, b in zip(v["targets"]["trP_raw"], v["targets"]["trC"])) < 0)
print("NPD states", npds, "PD states with a tensor tr P^_c < 0", negtr_pd)
ok = ok and npds == ["10"] and negtr_pd == ["20"]
print("DENSE25", "yes" if ok else "no")
EOF
cat $OUT/dense_checks.txt | $F | cut -c1-600
need "dense and rev 2.5 checks (Grams, MINRES n, Pi e_j = e_j, Q_C, n's correction, leave-group-0-out A2/A3, jackknife and z'_c arithmetic, x_groups md5, TEST dof 7/3/1) + code_r26: coupled jackknife vs dense (M1), M2 reading at the non-PD k=10 and not at the PD k=20 with tr P^_c < 0, Satterthwaite dof (G7)" "grep -q '^DENSE25 yes' $OUT/dense_checks.txt"
need "M2: exactly one column-0 INVESTIGATE line, for k=10 (non-PD M), none for k=20, and the run still exit 0 with D4 OK" "[ \$(grep -c '^INVESTIGATE' $OUT/w_dense.out) = 1 ] && grep -q '^INVESTIGATE k=10: M with P^_c not positive definite (min eig .*, tr Q_C .*, tr Q_Sigma .*); state indeterminate$' $OUT/w_dense.out && ! grep -q '^INVESTIGATE k=20' $OUT/w_dense.out && grep -qx 'D4 OK' $OUT/w_dense.out"
need "M2: the A3 <= A2 check still prints 'not applicable' at k=10" "grep -q 'k=10: Phi_1 check .*not applicable (M with P^_c not positive definite' $OUT/w_dense.out"
need "M1: the JACKKNIFE line names the coupled form and the per-tensor record" "[ \$(grep -c 'JACKKNIFE (coupled form, the rule.s; M1)' $OUT/w_dense.out) = 2 ] && grep -q 'block-diagonal record; the rule reads the coupled form' $OUT/w_dense.out"
need "rev 2.8/2.7 prints: per state one h line, three D_X with/without-h lines and one RESOLVABILITY line (floor [placeholder], with and without)" "[ \$(grep -c 'linear term of D_X is n + h' $OUT/w_dense.out) = 2 ] && [ \$(grep -c 'D_X with and without h' $OUT/w_dense.out) = 6 ] && [ \$(grep -c 'RESOLVABILITY k=.*floor 1e-4 \[placeholder\].*verdict with floor: .*verdict without floor: ' $OUT/w_dense.out) = 2 ]"
need "TEST lines: 3 sizes (1, 2, 4 groups; 2/4/8 rows of the tiny D) at each of 2 states, and the 'not estimated' line" "[ \$(grep -c 'TEST noise of a' $OUT/w_dense.out) = 6 ] && grep -q 'not estimated (no replicate inside D)' $OUT/w_dense.out"
need "RULE OUTCOME is one of the three (stage-2 case held / 5W ~ pooled / undecided)" "grep -Eq 'RULE OUTCOME.*: (stage-2 case|5W ~ pooled|undecided)' $OUT/w_dense.out"
need "provenance ends PROVENANCE UNCHANGED and D4 OK" "grep -q '^PROVENANCE UNCHANGED' $SR/os_dense/provenance.txt && grep -qx 'D4 OK' $SR/os_dense/provenance.txt"

for V in decoupled oneblock; do
  echo "== ($([ $V = decoupled ] && echo 3 || echo 4)) onestep, A3 $V, the contract's 250 iterations"
  $WS YD4STAGE=onestep YD4IN=$SR/repro YOUT=$SR/os_$V YD4A3=$V bash $B/run_d4.sh > $OUT/w_$V.out 2>&1; r=$?
  grep -e 'JACKKNIFE' -e 'RULE OUTCOME' -e '^D4 OK' $OUT/w_$V.out | $F | cut -c1-250
  need "A3 $V: exit 0 and 'D4 OK'" "[ $r = 0 ] && grep -qx 'D4 OK' $OUT/w_$V.out"
done

echo "== (5) forced XNOISE-DOMINATED (YD4FORCEXNOISE=1): the record string and the t_7 record print; the run still passes"
$WS YD4FORCEXNOISE=1 YD4STAGE=onestep YD4IN=$SR/repro YOUT=$SR/os_xnoise bash $B/run_d4.sh > $OUT/w_xnoise.out 2>&1; r=$?
grep -e 'XNOISE' $OUT/w_xnoise.out | $F | cut -c1-250
need "forced XNOISE-DOMINATED: exit 0, 'D4 OK', the record string and the t_7 reading on every state, indeterminate at 2 SE_c" \
  "[ $r = 0 ] && grep -qx 'D4 OK' $OUT/w_xnoise.out && [ \$(grep -c \"XNOISE-DOMINATED (SD_jk(Delta) > SE(z')): at t_7\" $OUT/w_xnoise.out) = 2 ] && [ \$(grep -c 'SE_c .* -> indeterminate at 2 SE_c' $OUT/w_xnoise.out) = 2 ]"

echo "== (6) forced stop (YD4FORCE=1): exit 6 from the wrapper, INVESTIGATE, no D4 OK"
$WS YD4FORCE=1 YD4STAGE=onestep YD4IN=$SR/repro YOUT=$SR/os_force bash $B/run_d4.sh > $OUT/w_force.out 2>&1; r=$?
need "forced stop: wrapper exit 6, 'INVESTIGATE: k=10', no 'D4 OK'" "[ $r = 6 ] && grep -q '^INVESTIGATE: k=10 ' $OUT/w_force.out && ! grep -q '^D4 OK' $OUT/w_force.out"
need "forced stop: x_groups_k10.pt saved before the stop" "[ -s $SR/os_force/x_groups_k10.pt ]"

echo "== (7) forced NaN rho^ (YD4FORCENANRHO=1): smoke log only (W-F1)"
$WS YD4FORCENANRHO=1 YD4STAGE=onestep YD4IN=$SR/repro YOUT=$SR/os_nanrho bash $B/run_d4.sh > $OUT/w_nanrho.out 2>&1; r=$?
need "forced NaN rho^: wrapper exit 6, \"INVESTIGATE: k=10 rho^_32 = nan (c*'s cap undefined)\", no 'D4 OK'" \
  "[ $r = 6 ] && grep -q \"^INVESTIGATE: k=10 rho^_32 = nan (c\*'s cap undefined)\" $OUT/w_nanrho.out && ! grep -q '^D4 OK' $OUT/w_nanrho.out"

echo "== (8) wrapper refusals: each exits before any write (no YOUT, no YOUT.log)"
G=$SCRATCH/hn_logs/bso_D4/smoke_r26_refusal_$$                     # a gated YOUT that must never appear
ls -la $SCRATCH/hn_logs/bso_D4 > $OUT/bso_D4_before.txt
w8() { local tag=$1 want=$2 code=$3 yout=$4; shift 4; local o r; o=$(env -u D4_WRAP_SMOKE "$@" YOUT=$yout bash $B/run_d4.sh 2>&1); r=$?
  need "refused: $tag (exit $code), nothing written" "[ $r = $code ] && echo \"\$o\" | grep -q \"$want\" && gone $yout"; }
GW="env YDEV=cuda YCONMD5=$CM YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YD4A3=coupled"
w8 "gated: wrong contract md5" "is not the signed contract md5" 3 $G $GW YCONMD5=abc
w8 "gated: a smoke-only variable (YD4NB)" "YD4NB is a smoke/size variable" 3 $G $GW YD4NB=4
w8 "gated: the forced-NaN variable" "YD4FORCENANRHO is a smoke/size variable" 3 $G $GW YD4FORCENANRHO=1
w8 "gated: the forced-XNOISE variable" "YD4FORCEXNOISE is a smoke/size variable" 3 $G $GW YD4FORCEXNOISE=1
w8 "gated: YDEV=cpu" "a gated run needs YDEV=cuda" 3 $G $GW YDEV=cpu
w8 "gated: a bad stage" "YD4STAGE must be repro or onestep" 2 $G $GW YD4STAGE=train
w8 "gated: onestep without YD4IN" "YD4IN" 2 $G env YDEV=cuda YCONMD5=$CM YD4STAGE=onestep
w8 "gated: YOUT outside bso_D4" "YOUT must be under" 3 $SR/gated_elsewhere $GW
w8 "gated: a REPRO_LOG that is not a check_repro log" "ABORT: log /nonexistent" 3 $G $GW REPRO_LOG=/nonexistent
o=$(env -u D4_WRAP_SMOKE $GW YOUT=$SCRATCH/hn_logs/bso_D4/repro_r22 bash $B/run_d4.sh 2>&1); r=$?
need "gated: an existing YOUT (repro_r22) refused, exit 3" "[ $r = 3 ] && echo \"\$o\" | grep -q 'exists (never overwritten)'"
ls -la $SCRATCH/hn_logs/bso_D4 > $OUT/bso_D4_after.txt
need "bso_D4/ unchanged by the gated refusal tests" "diff -q $OUT/bso_D4_before.txt $OUT/bso_D4_after.txt > /dev/null"
w8 "smoke switch with GATE set" "is refused when GATE is set" 3 $SR/r_gate env GATE=D4 D4_WRAP_SMOKE=1 YDEV=cpu YCONMD5=$CM YD4STAGE=onestep YD4IN=$SR/repro
w8 "smoke switch with YDEV=cuda" "needs YDEV=cpu" 3 $SR/r_cuda env D4_WRAP_SMOKE=1 YDEV=cuda YCONMD5=$CM YD4STAGE=onestep YD4IN=$SR/repro
mkdir -p $SR/fake_repro && echo 'D4 REPRO OK' > $SR/fake_repro.log && echo 'PROVENANCE UNCHANGED' > $SR/fake_repro/provenance.txt
w8 "smoke: a replay without 'D4 repro wrapper complete'" "has no 'D4 repro wrapper complete' line" 3 $SR/r_fake $WS YD4STAGE=onestep YD4IN=$SR/fake_repro
w8 "smoke: YD4IN outside the root" "YD4IN must be under" 3 $SR/r_in $WS YD4STAGE=onestep YD4IN=/tmp/x
touch $SR/r_log.log
o=$($WS YD4STAGE=onestep YD4IN=$SR/repro YOUT=$SR/r_log bash $B/run_d4.sh 2>&1); r=$?
need "smoke: YOUT whose log exists refused (exit 3), YOUT not created" "[ $r = 3 ] && echo \"\$o\" | grep -q 'r_log.log exists' && [ ! -e $SR/r_log ]"
touch $B/dirty_probe.txt
w8 "smoke: uncommitted change in bench" "uncommitted changes" 3 $SR/r_dirty $WS YD4STAGE=onestep YD4IN=$SR/repro
rm -f $B/dirty_probe.txt

echo "== (9) python refusals"
r9() { local tag=$1 want=$2; shift 2; local o; o=$("$@" 2>&1 | $F | tail -2); need "refused: $tag" "echo \"\$o\" | grep -q \"$want\""; }
PY="timeout 300 shifter --image=nersc/pytorch:26.01.01 python -u $B/d4_onestep.py"
r9 "|D| not a multiple of 8 groups" "a multiple of 8" env YDEV=cpu YLOSS=ce $TINY $SM YD4ND=12 $PY onestep $SR/repro $SR/r_nd
r9 "full mode with YD4FORCEXNOISE" "a full run needs the contract's constants" env YDEV=cpu YLOSS=ce YD4FORCEXNOISE=1 $PY replay $SR/r_full

echo "== (10) per_tensor_grams without AEs equals rev 2.2's 5 returns (s5c_readout.py's call) and the AEs blocks equal direct Grams"
env YDEV=cpu YLOSS=ce $TINY $SM timeout 300 shifter --image=nersc/pytorch:26.01.01 python -u - $B > $OUT/ptg.txt 2>&1 <<'EOF'
import sys, torch
sys.path.insert(0, sys.argv[1])
import d4_onestep as d4, yardstick_seq as ys
th = d4.to64(ys.init(5)); names = list(th)
g = torch.Generator().manual_seed(3)
rnd = lambda: {n: torch.randn(v.shape, generator=g, dtype=torch.float64) for n, v in th.items()}
xD = ys.draw(16, torch.Generator().manual_seed(1))[0]
Am, Axt, ARs, AEs = rnd(), rnd(), [rnd() for _ in range(d4.NB)], [rnd() for _ in range(d4.NGRP)]
a = d4.per_tensor_grams(th, names, xD, Am, Axt, ARs)
b = d4.per_tensor_grams(th, names, xD, Am, Axt, ARs, AEs=AEs)
same = len(a) == 5 and len(b) == 8 and all(torch.allclose(x, y, rtol=1e-12, atol=0) for x, y in zip(a, b[:5]))
c = d4.per_tensor_grams(th, names, xD, AEs[2], AEs[5], ARs)     # E_2 in the m slot, E_5 in the x~ slot: G0's blocks are Grams
nT = len(names)
GE25 = c[0][:nT, nT:]
ge_ok = torch.allclose(b[5][2, 5], GE25, rtol=1e-10, atol=1e-300)
d_ = d4.per_tensor_grams(th, names, xD, Axt, AEs[5], ARs)[0][:nT, nT:]                # Gram(J_x~, E_5)
xe_ok = torch.allclose(b[6][5], d_, rtol=1e-10, atol=1e-300)
m_ = d4.per_tensor_grams(th, names, xD, Am, AEs[5], ARs)[0][:nT, nT:]                  # rows m-, columns E_5
me_ok = torch.allclose(b[7][5], m_, rtol=1e-10, atol=1e-300)
print("PTG same5 %s GE %s XE %s ME %s" % (same, ge_ok, xe_ok, me_ok))
print("PTG25", "yes" if (same and ge_ok and xe_ok and me_ok) else "no")
EOF
cat $OUT/ptg.txt | $F
need "per_tensor_grams: rev 2.2 call unchanged; GE, XE and ME equal the Grams computed in the base slots" "grep -q '^PTG25 yes' $OUT/ptg.txt"

echo "== (11) stop markers (installed gate_check STOPMARK / STOPMARK_I) and the PASSMARK"
timeout 120 shifter --image=nersc/pytorch:26.01.01 python -u - $B/gate_check.py $OUT > $OUT/markers.txt 2>&1 <<'EOF'
import re, sys, os
src = open(sys.argv[1]).read()
pats = [re.compile(eval(m.group(1)), re.I if ", re.I)" in m.group(0) else 0)
        for m in re.finditer(r"^STOPMARK(?:_I)? = re\.compile\((r\"[^\n]*?\")(?:, re\.I)?\)", src, re.M)]
print("patterns", [p.pattern for p in pats])
out = sys.argv[2]
for f in ("w_repro.out", "w_dense.out", "w_decoupled.out", "w_oneblock.out", "w_xnoise.out", "w_force.out", "w_nanrho.out"):
    t = open(os.path.join(out, f), errors="replace").read()
    hits = sorted(set(m.group(0) for p in pats for m in p.finditer(t)))
    m2 = re.compile(r"^INVESTIGATE k=\d+: M with P\^_c not positive definite \(.*\); state indeterminate$")
    rest = "\n".join(l for l in t.splitlines() if not m2.match(l))
    hr = sorted(set(m.group(0) for p in pats for m in p.finditer(rest)))
    print("MARKERS", f, hits if hits else "none")
    print("MARKERS_EXCEPT_M2", f, hr if hr else "none", "M2 lines", sum(1 for l in t.splitlines() if m2.match(l)))
EOF
cat $OUT/markers.txt
need "two stop-marker patterns read from the installed gate_check.py" "[ \$(grep -o 're.compile' $B/gate_check.py | wc -l) -gt 0 ] && grep -q '^patterns \[.*INVESTIGATE.*nan' $OUT/markers.txt"
need "no stop marker in w_repro.out" "grep -q '^MARKERS w_repro.out none' $OUT/markers.txt"
for f in w_dense.out w_decoupled.out w_oneblock.out w_xnoise.out; do
  need "passing log $f: the gate's scan reads INVESTIGATE (the M2 line: the consequence stated), and no stop marker besides the one M2 line" "grep -q \"^MARKERS $f \\[.*INVESTIGATE\" $OUT/markers.txt && grep -q '^MARKERS_EXCEPT_M2 $f none M2 lines 1$' $OUT/markers.txt"; done
for f in w_force.out w_nanrho.out; do need "stop marker in $f (forced; smoke log only)" "grep -q \"^MARKERS $f \[.*INVESTIGATE\" $OUT/markers.txt"; done

echo "== (12) code_r26 units: state_reading and the side counting (M2); satterthwaite (G7)"
env YDEV=cpu YLOSS=ce $TINY $SM timeout 300 shifter --image=nersc/pytorch:26.01.01 python -u - $B > $OUT/units.txt 2>&1 <<'EOF'
import sys
sys.path.insert(0, sys.argv[1])
import d4_onestep as d4
N = d4.NPD_SIDE
c1 = d4.state_reading("resolved", N) == N and d4.state_reading("not resolved", N) == N and d4.state_reading("resolved negative", N) == N
c2 = d4.state_reading("resolved", "5W ahead") == "5W ahead" and d4.state_reading("not resolved", None) == "indeterminate (A2's decrease not resolved)"
sides = [N, "5W ahead", "5W ahead"]
nahead, nnot = sum(s_ == "5W ahead" for s_ in sides), sum(s_ == "not ahead" for s_ in sides)
c3 = (nahead, nnot) == (2, 0) and sum(s_ == "5W ahead" for s_ in [N, N, "5W ahead"]) == 1     # a non-PD state counts for no side
zp = {"se_batch_part": 0.1, "se_seq_part": 0.05, "B": 64, "F": 1024}
c4 = abs(d4.satterthwaite(zp, 0.0) - (0.0125 ** 2) / (0.01 ** 2 / 63 + 0.0025 ** 2 / 1023)) < 1e-9 and abs(d4.satterthwaite({**zp, "se_batch_part": 0.0, "se_seq_part": 0.0}, 0.04) - 7) < 1e-12
r = lambda m, se: (d4.e12_resolve({"mean": m, "se": se}), d4.e12_resolve({"mean": m, "se": se}, 0.0))
c5 = r(5e-5, 1e-6) == ("not resolved", "resolved") and r(2e-4, 1e-6) == ("resolved", "resolved") and \
    r(-5e-5, 1e-6) == ("resolved negative", "resolved negative") and r(5e-5, 4e-5) == ("not resolved", "not resolved") and \
    r(1e-4, 5e-5) == ("resolved", "resolved")
F_ = d4.FLOOR_SIDE
c6 = d4.state_reading("not resolved", None, "resolved") == F_ and d4.state_reading("not resolved", N, "resolved") == N and \
    d4.state_reading("resolved", "5W ahead", "resolved") == "5W ahead" and F_ not in ("5W ahead", "not ahead") and \
    d4.state_reading("not resolved", None, "not resolved") == "indeterminate (A2's decrease not resolved)"
print("UNITS", c1, c2, c3, c4, c5, c6)
print("UNITS26", "yes" if (c1 and c2 and c3 and c4 and c5 and c6) else "no")
EOF
cat $OUT/units.txt | $F
need "units: the floor on the resolved-positive side only, floor-sensitive reads indeterminate; a non-PD state reads NPD whatever A2's resolvability and counts for no side; other readings unchanged; Satterthwaite dof" "grep -q '^UNITS26 yes' $OUT/units.txt"

echo "== cleanup: the clone"
rm -rf "$CL"
echo "end $(date -Is) rc=$rc" | tee -a "$OUT/provenance.txt"
[ $rc = 0 ] && echo "SMOKE OK ($OUT)" || echo "SMOKE NOT MET ($OUT)"
exit $rc
