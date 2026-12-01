# wrap_common.sh -- shared library for the bs_optimizer task wrappers (MACHINERY: wrap_common, v1, 2026-11-30).
# Sourced, never executed:   . "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
# Purpose: end the "refusals after mkdir" defect class (cam: D3_code.md, D6_code.md, P7i2_code.md 2383f80). Every refusal
# runs BEFORE any directory is created or any file is written, so a refused gated run leaves nothing behind and the same
# signed RUN line can be retried on the same path. Until wc_begin, messages go to stdout and are buffered; wc_begin creates
# the write paths, writes the provenance START block and copies the buffered check lines into it.
# Exit codes (kept from the existing wrappers): 2 usage, 3 refusal/abort, 5 provenance changed, 6 GPU busy (wc_check_gpu_mem)
#   -- callers keep their own 6 (script exit != 0) and 8 (INVESTIGATE) after wc_begin; wc_end returns 5 on PROVENANCE CHANGED.
# Order a wrapper follows:
#   wc_init <TASK>                       repo from the caller's own location; YDEV required; smoke switch <TASK>_WRAP_SMOKE=1
#                                        honoured only with GATE unset, YDEV=cpu and CUDA_VISIBLE_DEVICES empty (else exit 3)
#   wc_refuse_on_gate VAR...             smoke/size variables a gated run may not carry (exit 3 if set and not smoke)
#   WC_SCOPE / WC_FILES / WC_INPUTS / WC_CONTRACT set by the caller (provenance contents; paths relative to the bench)
#   wc_check_absent PATH...              must not exist (never overwritten)
#   wc_check_absent_or_empty DIR...      must not exist, or be an empty directory
#   wc_check_runq                        runq lock owner is this host and this pid (stubbed with a printed line in smoke)
#   wc_check_clean                       git status of WC_SCOPE is empty
#   wc_check_repro                       ./repro_ok.sh on REPRO_LOG (stubbed with a printed line in smoke)
#   wc_check_contract <PATH> <MD5>       committed, equal to HEAD, md5
#   wc_check_pin <FILE> <MD5> [label]    file md5
#   wc_check_grep <FILE> <ERE> <reason>  a line matching ERE exists in FILE (chained steps: earlier provenance, smoke dir)
#   wc_check_gpu_mem <MiB>               free memory of the lane's GPU (first CUDA_VISIBLE_DEVICES index); skipped on CPU; exit 6
#   wc_begin <PROVFILE> [DIR...]         mkdir -p every DIR and the provenance file's parent; START block; buffered lines
#   wc_log MSG / wc_abort MSG            after wc_begin: tee to provenance / abort with exit 3
#   wc_end                               END block; PROVENANCE UNCHANGED or exit-5 status (return 5)
set -u
WC_PRE=()
wc_say() { echo "$*"; WC_PRE+=("$*"); }
wc_refuse() { echo "ABORT: $*"; exit 3; }          # before wc_begin: stdout only, nothing written
wc_init() {
  WC_TASK=${1:?wc_init TASK}
  WC_HERE=$(cd "$(dirname "${BASH_SOURCE[1]}")" && pwd -P)       # the calling wrapper's directory (the bench once installed)
  WC_GITDIR=$(git -C "$WC_HERE" rev-parse --show-toplevel 2>/dev/null) || { echo "ABORT: $WC_HERE is not in a git work tree"; exit 3; }
  cd "$WC_HERE" || exit 3
  [ -n "${YDEV:-}" ] || { echo "ABORT: YDEV must be set (cpu or cuda)"; exit 3; }
  case "$YDEV" in cpu|cuda) ;; *) echo "ABORT: YDEV must be cpu or cuda"; exit 3;; esac
  local sv="${WC_TASK}_WRAP_SMOKE"; WC_SMOKE=0
  if [ "${!sv:-0}" = 1 ]; then
    [ -z "${GATE:-}" ] || { echo "ABORT: $sv=1 is refused when GATE is set"; exit 3; }
    [ "$YDEV" = cpu ] || { echo "ABORT: $sv=1 needs YDEV=cpu"; exit 3; }
    [ -z "${CUDA_VISIBLE_DEVICES-x}" ] || { echo "ABORT: $sv=1 needs CUDA_VISIBLE_DEVICES= (empty)"; exit 3; }
    WC_SMOKE=1; wc_say "WRAPPER SMOKE ($sv=1: GATE unset, YDEV=cpu; runq and repro_ok are stubbed with printed lines)"
  fi
  WC_SCOPE=${WC_SCOPE:-bs_optimizer/bench}; WC_FILES=${WC_FILES:-}; WC_INPUTS=${WC_INPUTS:-}; WC_CONTRACT=${WC_CONTRACT:-}
  WC_P=""
}
wc_refuse_on_gate() { [ "$WC_SMOKE" = 1 ] && return 0; local v; for v in "$@"; do [ -z "${!v+x}" ] || wc_refuse "$v is a smoke/size variable and may not be set on a gated run"; done; }
wc_check_absent() { local p; for p in "$@"; do [ ! -e "$p" ] || wc_refuse "$p exists (never overwritten)"; done; }
wc_check_absent_or_empty() { local p; for p in "$@"; do if [ -e "$p" ]; then [ -d "$p" ] && [ -z "$(ls -A "$p" 2>/dev/null)" ] || wc_refuse "$p exists and is not an empty directory"; fi; done; }
wc_check_runq() {
  if [ "$WC_SMOKE" = 1 ]; then wc_say "RUNQ STUBBED (smoke: runq lanes are GPU lanes)"; return 0; fi
  local own="" h c i lk=${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}
  for i in 1 2 3 4 5 6 7 8 9 10; do own=$(cat "$lk/owner" 2>/dev/null)
    read -r h _ _ _ c <<< "$own"; [ "${h:-}" = "$(hostname)" ] && [ "${c:-}" = "$$" ] && break; own=""; sleep 1; done
  [ -n "$own" ] || wc_refuse "not launched by runq.sh on this node (lock owner: $(cat "$lk/owner" 2>/dev/null))"
  wc_say "RUNQ OK ($own)"
}
wc_check_clean() { [ -z "$(git -C "$WC_GITDIR" status --porcelain -- $WC_SCOPE)" ] || wc_refuse "bs_optimizer/bench or a pinned file has uncommitted changes"; wc_say "TREE CLEAN"; }
wc_check_repro() {
  if [ "$WC_SMOKE" = 1 ]; then wc_say "REPRO STUBBED (smoke: check_repro.sh is a GPU run)"; return 0; fi
  REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
  local ro; ro=$("$WC_HERE/repro_ok.sh" "${REPRO_LOG:-}") || wc_refuse "${ro#REPRO NOT OK: }"
  wc_say "$ro"
}
wc_check_contract() {
  local c=${1:?} m=${2:?}
  git -C "$WC_GITDIR" ls-files --error-unmatch "$c" >/dev/null 2>&1 || wc_refuse "$c not committed"
  git -C "$WC_GITDIR" diff --quiet HEAD -- "$c" || wc_refuse "$c differs from HEAD"
  [ "$(md5sum < "$WC_GITDIR/$c" | cut -c1-32)" = "$m" ] || wc_refuse "contract md5 is not $m"
  WC_CONTRACT=$c; wc_say "CONTRACT OK ($m)"
}
wc_check_pin() { local f=${1:?} m=${2:?}; [ -f "$f" ] || wc_refuse "${3:-$f} is missing"; [ "$(md5sum < "$f" | cut -c1-32)" = "$m" ] || wc_refuse "${3:-$f} md5 is not $m"; }
wc_check_grep() { grep -Eq "$2" "$1" 2>/dev/null || wc_refuse "$3"; }
wc_check_gpu_mem() {
  local need=${1:?} idx free
  if [ "$YDEV" = cpu ]; then wc_say "GPU MEMORY CHECK skipped (YDEV=cpu)"; return 0; fi
  idx=${CUDA_VISIBLE_DEVICES:-0}; idx=${idx%%,*}
  free=$(nvidia-smi -i "$idx" --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -dc 0-9)
  [ -n "$free" ] || { echo "ABORT: cannot read free memory of GPU $idx"; exit 6; }
  [ "$free" -ge "$need" ] || { echo "ABORT: GPU $idx has $free MiB free, need $need (busy; retry the same RUN line later)"; exit 6; }
  wc_say "GPU MEMORY OK (GPU $idx: $free MiB free >= $need)"
}
wc_prov() {
  echo "git $(git -C "$WC_GITDIR" rev-parse HEAD) branch $(git -C "$WC_GITDIR" branch --show-current)"
  echo "git status of the scope (must be empty):"; git -C "$WC_GITDIR" status --porcelain -- $WC_SCOPE
  [ -n "$WC_FILES" ] && (cd "$WC_HERE" && md5sum $WC_FILES 2>&1)
  echo "pinned / inputs (not in bench):"; [ -n "$WC_CONTRACT$WC_INPUTS" ] && md5sum ${WC_CONTRACT:+"$WC_GITDIR/$WC_CONTRACT"} $WC_INPUTS 2>&1
  return 0
}
wc_begin() {
  local p=${1:?wc_begin PROVFILE} d; shift
  [ ! -e "$p" ] || wc_refuse "$p exists"
  for d in "$@" "$(dirname "$p")"; do mkdir -p "$d" || wc_refuse "cannot create $d"; done
  WC_P=$p; WC_START=$(wc_prov)
  { echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES-unset} GATE=${GATE:-unset} task $WC_TASK smoke $WC_SMOKE"
    echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
    echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
    echo "wrap_common.sh md5 $(md5sum < "${BASH_SOURCE[0]}" | cut -c1-32)"
    echo "== START"; echo "$WC_START"
    echo "== CHECKS (run before any write)"; printf '%s\n' "${WC_PRE[@]}"; } > "$WC_P"
}
wc_log() { echo "$*" | tee -a "$WC_P"; }
wc_abort() { echo "ABORT: $*" | tee -a "$WC_P"; exit 3; }
wc_end() {
  local end sh eh sb eb n
  end=$(wc_prov); { echo "== END $(date -Is)"; echo "$end"; } >> "$WC_P"
  read -r _ sh _ sb <<< "$(echo "$WC_START" | head -1)"; read -r _ eh _ eb <<< "$(echo "$end" | head -1)"
  n=$(git -C "$WC_GITDIR" rev-list --count $sh..$eh -- $WC_SCOPE 2>/dev/null || echo ERR)
  wc_log "HEAD start $sh end $eh; branch start $sb end $eb"
  if [ "${WC_START#*$'\n'}" != "${end#*$'\n'}" ] || [ "$sb" != "$eb" ] || [ "$n" != 0 ] || ! git -C "$WC_GITDIR" diff --quiet $sh $eh -- $WC_SCOPE; then
    wc_log "PROVENANCE CHANGED (scope commits since start: $n)"; return 5; fi
  if [ "$sh" = "$eh" ]; then wc_log "PROVENANCE UNCHANGED"
  else wc_log "PROVENANCE UNCHANGED (doc-only commits since start: $(git -C "$WC_GITDIR" rev-list --count $sh..$eh))"; fi
}
