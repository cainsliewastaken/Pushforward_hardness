# ESC8 fixture: wrapper `bench/run_d1.sh` as staged for the delta code audit (md5 72efc54e434c1c72af90b689452c19c8), excerpts verbatim; RUN lines and test record from its RUN.md

RUN.md L6, L9–L11:
```
   6  PLAN D1: d1_smoke_cpu (done, login CPU, not a RUN line) -> d1_repro -> d1_scale -> d1_ehat
   9  RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
  10  RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
  11  RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
```
RUN.md L20 (test record):
```
  20  - Wrapper refuses a dirty tree: on a local clone (smoke_r26b/clone, not the repo) with uncommitted files in bench, run_d1.sh → "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes", exit 3. Control: the same clone after a clone-only commit → TREE CLEAN, then ABORT at repro_ok (no valid check_repro log for it), exit 3.
```

`run_d1.sh`:
```bash
   9  set -u
  10  HERE=$(cd "$(dirname "$0")" && pwd)
  11  cd "$HERE" || exit 1
  12  GITDIR=$(git -C "$HERE" rev-parse --show-toplevel) || exit 1
  13  MODE=${YMODE:?YMODE must be repro, scale or ehat}
  14  case "$MODE" in repro|scale|ehat) ;; *) echo "YMODE must be repro, scale or ehat (smoke is login CPU, not a RUN line)"; exit 2;; esac
  15  [ "${YLOSS:-}" = ce ] && [ "${YSEED:-}" = 5 ] || { echo "YLOSS=ce and YSEED=5 are required"; exit 2; }
  16  OUTD=${YOUT:?YOUT (new directory) required}
  17  [ -e "$OUTD" ] && { echo "ABORT: $OUTD exists (never overwritten)"; exit 3; }
  18  P="${OUTD}_provenance.txt"
  19  [ -e "$P" ] && { echo "ABORT: $P exists"; exit 3; }
 ...
  45  START=$(prov)
  46  { echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
 ...
  52    echo "== START"; echo "$START"; } > "$P"
  53  abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
  54  [ -z "$(git -C "$GITDIR" status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
  55  echo "TREE CLEAN" | tee -a "$P"
 ...
  73  export YDEV=${YDEV:-cuda} YLOSS YSEED YMODE YOUT
  74  unset YFORCE_NAN_RHO YN YNF YNA YCGIT YSNAPS PYTHONPATH          # no smoke switches or size overrides on a gated run
  75  timeout --signal=TERM --kill-after=30 50m shifter --image=$IMG python -u d1_scale.py > "${OUTD}.log" 2>&1
  76  RC=$?; echo "d1_scale.py $MODE exit $RC" | tee -a "$P"
  77  grep -E '(D1 (REPRO|SCALE|EHAT) OK|STOP|RULE|REPLAY|PROVENANCE|GPU max memory)' "${OUTD}.log" | tee -a "$P"
  78  END=$(prov)
  79  { echo "== END $(date -Is)"; echo "$END"; } >> "$P"
  80  provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
  81  [ $RC -eq 0 ] || exit 6
  82  echo "D1 OK" | tee -a "$P"
```

`d1_scale.py` (installed as `bench/d1_scale.py`):
```python
  71  OUT = os.environ["YOUT"]
  72  if os.path.exists(OUT):
  73      sys.exit("d1_scale.py: %s exists (never overwritten)" % OUT)
 102  os.makedirs(os.path.join(OUT, "tensors"))
```
