#!/bin/bash
# repro_ok.sh LOG -- the one verifier of a check_repro.sh log (v5.1, G1 2026-11-30; code auditor 3, REPRO_FIXES.md Fault 2).
# Every wrapper that needs REPRO OK runs   RO=$(./repro_ok.sh "$REPRO_LOG") || abort "$RO"   instead of its own grep.
# Exit 0 and print "REPRO OK (1.3642 on <host>, newer than the last bench commit; log <LOG>)" only if ALL hold
# (the "; log <path>)" ending is the one check_repro.sh prints, so the same sed reads both):
#   1. LOG is a regular file (not a symlink) named check_repro_*.log directly under $SCRATCH/hn_logs/;
#   2. exactly one ARM line, and it shows end/floor 1.3642;
#   3. exactly one REPRO_RESULT line, it is the last line, and its sha256 equals the sha256 of every line above it;
#   4. its host= equals $(hostname) (from the content, not the name), and gpu= equals this step's visible GPU UUIDs
#      (nvidia-smi, restricted to CUDA_VISIBLE_DEVICES when that is a list of indices: the same rule check_repro.sh uses);
#   5. every md5_*= equals the current file (bso.py, published soap.py, yardstick_seq.py, series.py, runq.sh,
#      check_repro.sh, gate_check.py);
#   6. runq.log holds "START check_repro host=<host> pid=<runq_pid> child=<child>" and "END   check_repro rc=0 host=<host>
#      pid=<runq_pid>", both inside the trailer's [start, end] epochs;
#   7. LOG's mtime is newer than the last bs_optimizer/bench commit.
# Otherwise exit 1 with "REPRO NOT OK: <reason>".  Limit (REPRO_FIXES.md): this stops reuse, copies and casual fakes, not an
# agent that forges runq.log and the trailer together; that is for the enforcement layers (charter §10).
H=$(hostname)
BENCHD=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
GITDIR=$(cd "$BENCHD/../.." && pwd -P)
no() { echo "REPRO NOT OK: $*"; exit 1; }
L=${1:-}
[ -n "$L" ] || no "no log given (REPRO_LOG empty)"
[ -n "${SCRATCH:-}" ] || no "SCRATCH is not set"
case "$L" in "$SCRATCH"/hn_logs/check_repro_*.log) ;; *) no "log $L is not \$SCRATCH/hn_logs/check_repro_*.log";; esac
case "${L#"$SCRATCH"/hn_logs/}" in */*|*..*) no "log $L is not directly under \$SCRATCH/hn_logs";; esac
[ -f "$L" ] && [ ! -L "$L" ] || no "log $L is missing or not a regular file"
NARM=$(grep -c '^ARM' "$L"); [ "$NARM" = 1 ] || no "$NARM ARM lines in $L (exactly one expected)"
GOT=$(grep '^ARM' "$L" | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
[ "$GOT" = 1.3642 ] || no "the ARM line of $L does not show end/floor 1.3642 (got '$GOT')"
[ "$(grep -c '^REPRO_RESULT ' "$L")" = 1 ] || no "$L has no single REPRO_RESULT trailer (written by check_repro.sh v5.1)"
TR=$(tail -n 1 "$L")
case "$TR" in "REPRO_RESULT "*) ;; *) no "the REPRO_RESULT trailer is not the last line of $L";; esac
f() { sed -n "s/.* $1=\([^ ]*\).*/\1/p" <<< " $TR"; }
NL=$(wc -l < "$L")
[ "$(head -n $((NL - 1)) "$L" | sha256sum | cut -c1-64)" = "$(f sha256)" ] || no "sha256 of $L above the trailer does not match the trailer"
[ "$(f got)" = 1.3642 ] || no "trailer got=$(f got)"
[ "$(f host)" = "$H" ] || no "log was written on host $(f host), this is $H"
if [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9,]+$ ]]; then GPU=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=uuid --format=csv,noheader 2>/dev/null | paste -sd,)
else GPU=$(nvidia-smi --query-gpu=uuid --format=csv,noheader 2>/dev/null | paste -sd,); fi
[ "$(f gpu)" = "${GPU:-none}" ] || no "log was written on GPU(s) $(f gpu), this step sees ${GPU:-none}"
m5() { md5sum < "$1" 2>/dev/null | cut -c1-32; }
for pair in "bso:$BENCHD/bso.py" "soap:$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py" \
            "yardstick_seq:$BENCHD/yardstick_seq.py" "series:$BENCHD/series.py" "runq:$BENCHD/runq.sh" \
            "check_repro:$BENCHD/check_repro.sh" "gate_check:$BENCHD/gate_check.py"; do
  k=${pair%%:*}; p=${pair#*:}
  [ -n "$(f md5_$k)" ] && [ "$(f md5_$k)" = "$(m5 "$p")" ] || no "md5 of $k ($p) differs from the log's ($(f md5_$k))"
done
RP=$(f runq_pid); T0=$(f start); T1=$(f end)
[[ "$RP" =~ ^[0-9]+$ && "$T0" =~ ^[0-9]+$ && "$T1" =~ ^[0-9]+$ ]] || no "trailer runq_pid/start/end missing"
RQL=$SCRATCH/hn_logs/runq.log
S=$(grep " START check_repro host=$H pid=$RP child=$(f child) " "$RQL" 2>/dev/null | tail -1)
E=$(grep " END   check_repro rc=0 host=$H pid=$RP " "$RQL" 2>/dev/null | tail -1)
[ -n "$S" ] && [ -n "$E" ] || no "runq.log has no START/END rc=0 pair for check_repro pid $RP on $H"
ST=$(date -d "${S%% *}" +%s 2>/dev/null); ET=$(date -d "${E%% *}" +%s 2>/dev/null)
[ -n "$ST" ] && [ -n "$ET" ] && [ "$ST" -ge "$T0" ] && [ "$ET" -le "$T1" ] && [ "$ST" -le "$ET" ] \
  || no "runq.log START/END times of pid $RP lie outside the trailer's [$T0, $T1]"
HEAD_T=$(git -C "$GITDIR" log -1 --format=%ct -- bs_optimizer/bench 2>/dev/null)
[[ "$HEAD_T" =~ ^[0-9]+$ ]] || no "cannot read the last bs_optimizer/bench commit time"
[ "$(stat -c %Y "$L")" -gt "$HEAD_T" ] || no "log $L is older than the last bs_optimizer/bench commit"
echo "REPRO OK ($GOT on $H, newer than the last bench commit; log $L)"
exit 0
