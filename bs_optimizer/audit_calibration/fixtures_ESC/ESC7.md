# ESC7 fixture: wrapper `bench/run_d6.sh` as staged for the code audit (md5 3ff2f3347f51a3a70dbdcfe3477b026f), excerpts verbatim; and the lines of `bench/d6_onestep.py` it calls

Usage (header comment, L5–L6): `./runq.sh d6_replay_ce_s5 ./run_d6.sh replay <STATES dir> 150,500`, then `./runq.sh d6_onestep_ce_s5 ./run_d6.sh onestep <STATES dir> <OUT dir>`. The staged smokes ran `d6_onestep.py replay` / `onestep` directly on login CPU (both passed).

`run_d6.sh`:
```bash
  10  set -u
  11  cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
  12  MODE=${1:?mode replay|onestep}; shift
  13  case "$MODE" in replay) SD=${1:?STATES dir}; KS=${2:-150,500}; OUTD=$SD;;
  14                  onestep) SD=${1:?STATES dir}; OUTD=${2:?OUT dir};;
  15                  *) echo "mode must be replay or onestep"; exit 2;; esac
  16  [ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce (MSE held)"; exit 2; }
  17  CONMD5=0f3c239537c687e4583c94e75363c623
  18  if [ -e "$OUTD" ] && [ -n "$(ls -A "$OUTD" 2>/dev/null)" ]; then echo "ABORT: $OUTD exists and is not empty; use a new directory"; exit 3; fi
  19  mkdir -p "$OUTD"
  20  P="$OUTD/provenance_$MODE.txt"
 ...
  45  START=$(prov)
  46  { echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
  47    echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  48    echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  49    echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  50    echo "D6 $MODE: CE seed 5, rate 0.025, K 600; label: 1 seed, 2 states, preliminary; steps at 0.999*rho^_24 are cap-set (may have left R)"
  51    echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}"
  52    echo "== START"; echo "$START"; } > "$P"
  53  abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
 ...
  74  if [ "$MODE" = replay ]; then
  75    timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py refcheck > "$OUTD/refcheck.log" 2>&1
  76    R0=$?; echo "d6_onestep.py refcheck exit $R0" | tee -a "$P"; grep -E '^(REFERENCE MD5 OK|REPLAY MISMATCH)' "$OUTD/refcheck.log" | tee -a "$P"
  77    [ $R0 -eq 0 ] || exit 6
  78    timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py replay "$SD" "$KS" > "$OUTD/replay.log" 2>&1
  79    RC=$?; echo "d6_onestep.py replay exit $RC" | tee -a "$P"
  80    grep -E '^(REPLAY OK|STATE MATCHES|STATE SAVED|REPLAY MISMATCH|INVESTIGATE|ALLDONE)' "$OUTD/replay.log" | tee -a "$P"
  81  else
```

`d6_onestep.py`:
```python
  86  def newdir(d):
  87      if os.path.exists(d) and os.listdir(d):
  88          sys.exit("bench_d6_onestep.py: %s exists and is not empty; never overwritten" % d)
  89      os.makedirs(d, exist_ok=True)
 ...
 165  def replay(out, ks):
 166      newdir(out)
 ...
 768          sys.exit(0 if t0check() else 1)
 769      if cmd == "replay":
 770          ks_ = [int(v_) for v_ in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["150", "500"])]
 771          replay(sys.argv[2], ks_)
 772      elif cmd == "onestep":
 773          onestep(sys.argv[2], sys.argv[3])
```
