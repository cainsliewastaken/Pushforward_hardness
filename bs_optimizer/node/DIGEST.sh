#!/bin/bash -p
# DIGEST.sh [JOBID] [SINCE] -- owner digest of the GPU audit gate, v5 (signatures = the admins' own notes) (read-only; charter §10 layer 3d).
#   1. every GATE OK / REFUSED / EXEMPT line of runq.log, and every runq START with no gate decision from the same runq;
#   2. every commit since SINCE touching the admin/code notes (the signatures), AUDITORS.json, EXTERNAL.json, the gate code or CHARTER.md, each
#      FLAGGED by kind (a commit by someone other than that note's admin is a forged signature: owner judgement);
#      every OWNER: line in a committed active note (for the owner to confirm);
#   3. sacct steps of JOBID matched one-to-one to done.txt by step name AND start time (10 s), check_repro steps to runq.log
#      EXEMPT lines; anything else is UNMATCHED or NAME-MATCH-TIME-OFF;
#   5. note history: every note commit after the first (with its diff), FAIL->PASS flips, BENCH_TREE changes, bodies
#      copied across tasks (forgery-class signals the gate cannot refuse);
#   6. every done.txt run without a SCORED line in its task's theory note (rubric R-H2b0);
#   7. every done.txt run without a row in knowledge/RUNS.md (SWARM_SETUP 2b);
#   v5.1 (G1, 2026-11-30): done.txt lines carry gate=<ID> (task of a run); RUNS.md rows may have extra cells; SCORED lines
#      are read as gate_check.py reads them; runq.sh's own done.txt lines (via=runq) are not matched to srun steps;
#   8. (G1 code audit) every SCORED line or RUNS.md row first committed before its gate-tagged run ended (EARLY).
#   4. out-of-repo code on the run path: EXTERNAL.json pins, and mtimes of the login files and ~/.local/bin.
# SCRATCH and the repo are fixed (a caller cannot point the digest at other logs). Only sacct touches Slurm.
case $- in *p*) ;; *) echo "DIGEST: run as #!/bin/bash -p"; exit 2;; esac
export PATH=/usr/bin:/bin
SCRATCH=/pscratch/sd/c/cainslie   # GATE-SCRATCH-LINE
HOME=$(getent passwd "$(id -u)" | cut -d: -f6)
REPO=$HOME/Pushforward_hardness   # GATE-REPO-LINE
JOB=${1:-62254066}; SINCE=${2:-2026-11-29}
RQ=$SCRATCH/hn_logs/runq.log; D=$SCRATCH/hn_logs/node/done.txt
G() { /usr/bin/env -i PATH=/usr/bin:/bin HOME=$HOME /usr/bin/git --no-replace-objects -C "$REPO" "$@"; }
PY() { /usr/bin/env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 /usr/bin/python3 -I - "$@"; }
echo "=== GPU audit gate digest $(date -Is)  job=$JOB since=$SINCE  repo HEAD $(G rev-parse --short HEAD) ==="

echo; echo "--- 1. gate decisions in $RQ ---"
PY "$RQ" "$SINCE" <<'EOF'
import re, sys
rq, since = sys.argv[1], sys.argv[2]
try:
    lines = open(rq, encoding="utf-8", errors="replace").read().splitlines()
except OSError as e:
    print("cannot read %s: %s" % (rq, e)); sys.exit(0)
lines = [l for l in lines if l[:10] >= since]
n = {"OK": 0, "REFUSED": 0, "EXEMPT": 0}
last, nogate = {}, []
for l in lines:
    m = re.match(r"^(\S+) GATE (OK|REFUSED|EXEMPT) (.*)$", l)
    if m:
        n[m.group(2)] += 1
        if m.group(2) != "EXEMPT":
            print("%s %-8s %s" % (m.group(1), m.group(2), m.group(3)[:400]))
        h = re.search(r"host=(\S+) pid=(\d+)", l)
        lab = "check_repro" if m.group(2) == "EXEMPT" else ((re.search(r"label=(\S+)", l) or re.match(r"(\S+)", m.group(3))).group(1))
        if h:
            last[(h.group(1), h.group(2))] = (lab, m.group(2))
        continue
    m = re.match(r"^(\S+) START (\S+) host=(\S+) pid=(\d+)", l)
    if m:
        d = last.pop((m.group(3), m.group(4)), None)
        if not d or d[1] == "REFUSED" or d[0] != m.group(2):
            nogate.append("%s START %s host=%s pid=%s (no GATE OK/EXEMPT from the same runq: pre-v2 runq or a bypass)" % m.groups())
print("totals: GATE OK %(OK)d, GATE REFUSED %(REFUSED)d, check_repro EXEMPT %(EXEMPT)d" % n)
print("runq START lines without a gate decision: %d" % len(nogate))
for x in nogate[:40]:
    print("  " + x)
if len(nogate) > 40:
    print("  ... %d more" % (len(nogate) - 40))
EOF

echo; echo "--- 2. commits touching the gate (since $SINCE), FLAGGED by kind ---"
G --no-pager log --since="$SINCE 00:00:00" --date=iso --format='@@ %h %ad %an | %s' --name-only -- \
  bs_optimizer/active/gates bs_optimizer/bench/gate_check.py bs_optimizer/bench/runq.sh bs_optimizer/node/runner_v4.sh \
  bs_optimizer/CHARTER.md | awk '
  /^@@ /{c=substr($0,4); next}
  NF==0{next}
  { k="signature note (check who wrote it)"
    if ($0 ~ /AUDITORS\.json$/) k="FLAG AUDITORS.json (who may sign)"
    else if ($0 ~ /EXTERNAL\.json$/) k="FLAG EXTERNAL.json (pinned out-of-repo code)"
    else if ($0 ~ /(gate_check\.py|runq\.sh|runner_v4\.sh)$/) k="FLAG gate code"
    else if ($0 ~ /CHARTER\.md$/) k="FLAG CHARTER.md"
    printf "  %-46s %s  [%s]\n", k, $0, substr(c, 1, 120) }'
echo "  OWNER lines in committed active notes (owner: confirm each; they open nothing by themselves):"
G grep -n -E '^[[:space:]*#>-]*OWNER[[:space:]]*:' HEAD -- 'bs_optimizer/active/gates/notes/*_active.md' 2>/dev/null | sed 's/^/    /' | cut -c1-220 || true
echo "  gate record files (v4 has none; any here is not used by the gate):"
G ls-files -- 'bs_optimizer/active/gates/*.md' | grep -v '/notes/' | sed 's/^/    /' || true
echo "  gate machinery vs HEAD:"
for f in bs_optimizer/bench/gate_check.py bs_optimizer/bench/runq.sh bs_optimizer/node/runner_v4.sh \
         bs_optimizer/active/gates/AUDITORS.json bs_optimizer/active/gates/EXTERNAL.json; do
  h=$(G rev-parse --verify -q "HEAD:$f"); w=$(G hash-object --no-filters -- "$f" 2>/dev/null)
  if [ -z "$h" ]; then s="NOT COMMITTED"; elif [ "$h" = "$w" ]; then s="clean"; else s="DIFFERS FROM HEAD"; fi
  echo "    $f: $s"
done

echo; echo "--- 3. srun steps of job $JOB (sacct) vs $D (name AND start time) ---"
SA=$(mktemp); trap 'rm -f "$SA"' EXIT
/usr/bin/sacct -j "$JOB" -P -n --format=JobID,JobName,Start,End,State,ExitCode > "$SA" 2>&1
PY "$D" "$SA" "$RQ" <<'EOF'
import re, sys, time
def ep(s):
    try:
        return time.mktime(time.strptime(s[:19], "%Y-%m-%dT%H:%M:%S"))
    except ValueError:
        return None
done = []
try:
    for l in open(sys.argv[1], encoding="utf-8", errors="replace"):
        w = l.split()
        if len(w) >= 3 and w[1].startswith("exit=") and "via=runq" not in w:   # v5.1: runq.sh's own lines are not srun steps
            done.append([w[0], ep(w[2]), False, l.strip()])
except OSError as e:
    print("cannot read done.txt: %s" % e)
ex = []   # check_repro EXEMPT decisions on compute nodes
try:
    for l in open(sys.argv[3], encoding="utf-8", errors="replace"):
        m = re.match(r"^(\S+) GATE EXEMPT check_repro host=(nid\S+)", l)
        if m:
            ex.append([ep(m.group(1)), False])
except OSError:
    pass
steps, out, cls = 0, [], {"done.txt": 0, "check_repro": 0}
for l in open(sys.argv[2], encoding="utf-8", errors="replace"):
    f = l.rstrip("\n").split("|")
    if len(f) < 6 or not re.search(r"\.\d+$", f[0]):
        continue
    steps += 1
    jid, name, st = f[0], f[1], ep(f[2])
    hit = next((d for d in done if not d[2] and d[0] == name and st is not None and d[1] is not None and abs(st - d[1]) <= 10), None)
    if hit:
        hit[2] = True; cls["done.txt"] += 1; continue
    if re.match(r"check_repro_lane\d+\Z", name):
        x = next((x for x in ex if not x[1] and st is not None and x[0] is not None and 0 <= x[0] - st <= 60), None)
        if x:
            x[1] = True; cls["check_repro"] += 1; continue
    tag = "NAME-MATCH-TIME-OFF" if any(d[0] == name for d in done) else "UNMATCHED"
    out.append("  %s %s name=%s start=%s end=%s %s exit=%s" % (tag, jid, name, f[2], f[3], f[4], f[5]))
print("steps: %d; matched by name+start: done.txt %d, check_repro %d; not matched: %d (steps before runner_v4 are named 'bash' and land here)"
      % (steps, cls["done.txt"], cls["check_repro"], len(out)))
for x in out[:80]:
    print(x)
if len(out) > 80:
    print("  ... %d more" % (len(out) - 80))
print("note: done.txt and runq.log are written by agents too; a match shows consistency, not proof.")
EOF

echo; echo "--- 4. out-of-repo code on the run path ---"
PY "$REPO" "$SCRATCH" "$HOME" <<'EOF'
import hashlib, json, os, subprocess, sys, time
repo, scratch, home = sys.argv[1:4]
try:
    blob = subprocess.check_output(["/usr/bin/git", "-C", repo, "show", "HEAD:bs_optimizer/active/gates/EXTERNAL.json"], stderr=subprocess.DEVNULL)
    dirs = json.loads(blob.decode("utf-8"))["dirs"]
except Exception as e:
    dirs = None; print("  EXTERNAL.json not committed (%s): out-of-repo code is unpinned" % type(e).__name__)
for rel, spec in sorted((dirs or {}).items()):
    d = os.path.join(scratch, rel); bad = []
    for n, h in sorted(spec.get("files", {}).items()):
        try:
            if hashlib.md5(open(os.path.join(d, n), "rb").read()).hexdigest() != h:
                bad.append(n)
        except OSError:
            bad.append(n + "(missing)")
    try:
        extra = sorted(set(os.listdir(d)) - {"__pycache__"} - set(spec.get("files", {})) - set(spec.get("subdirs", [])))
    except OSError:
        extra = ["(dir missing)"]
    print("  %-60s %s" % (rel, "pins OK" if not bad and not extra else "DIFFERS: changed %s extra %s" % (bad[:5], extra[:5])))
lb = os.path.join(home, ".local/bin")
paths = [".bash_profile", ".bashrc", ".profile", ".bash_login"] + ([os.path.join(".local/bin", x) for x in sorted(os.listdir(lb))] if os.path.isdir(lb) else [])
for p in paths:
    f = os.path.join(home, p)
    if os.path.lexists(f):
        print("  mtime %s  ~/%s" % (time.strftime("%Y-%m-%d %H:%M", time.localtime(os.lstat(f).st_mtime)), p))
EOF
echo; echo "--- 5. note history (forgery-class changes after the first commit of each note) ---"
PY "$REPO" <<'EOF'
import re, subprocess, sys
repo = sys.argv[1]
def g(*a):
    return subprocess.run(["/usr/bin/git", "--no-replace-objects", "-C", repo] + list(a), stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL).stdout.decode("utf-8", "replace")
PASS = {"R-H0c": {"NOT_DONE_BEFORE"}, "R-H0a": {"NOT_ANSWERED", "PARTLY_ANSWERED"}, "R-H0b": {"NOT_MEASURED", "PARTLY_MEASURED"},
        "R-H00": {"PASS"}, "ROW": {"PASS"}, "CONSOLIDATED": {"ALL_FOUR_PASS"}, "CODE": {"PASS"}}
def last(text, key):
    v = None
    for l in text.splitlines():
        m = re.match(r"%s[ \t]*:[ \t]*(.*?)\s*$" % re.escape(key), l)
        if m:
            v = m.group(1)
    return v
def verdict(text, key):
    m = re.match(r"([A-Z][A-Z_]*)(?![a-z0-9_])", last(text, key) or "")
    return m.group(1) if m else None
def shingles(t):
    w = re.findall(r"[a-z0-9]+", t.lower())
    return set(tuple(w[i:i + 5]) for i in range(max(0, len(w) - 4)))
notes = [p for p in g("ls-files", "--", "bs_optimizer/active/gates/notes/").split("\n") if p.endswith(".md")]
later = flips = trees = 0
bodies = {}
for p in notes:
    cs = [c for c in g("log", "--format=%h", "--reverse", "--", p).split() if c]
    prev = None
    for k, c in enumerate(cs):
        cur = g("show", "%s:%s" % (c, p))
        if k > 0:
            later += 1
            print("  LATER COMMIT %s %s  [%s]" % (c, p, g("log", "-1", "--format=%ad %s", "--date=iso", c).strip()[:100]))
            d = [l for l in g("show", "--format=", c, "--", p).splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
            for l in d[:25]:
                print("      " + l[:160])
            if len(d) > 25:
                print("      ... %d more changed lines" % (len(d) - 25))
            for key, ok in PASS.items():
                a, b = verdict(prev, key), verdict(cur, key)
                if a is not None and a not in ok and b in ok:
                    flips += 1; print("    FLIP FAIL->PASS %s %s: %s -> %s in %s" % (p, key, a, b, c))
            ta, tb = last(prev, "BENCH_TREE"), last(cur, "BENCH_TREE")
            if ta != tb:
                trees += 1; print("    BENCH_TREE CHANGE %s: %s -> %s in %s" % (p, (ta or "-")[:12], (tb or "-")[:12], c))
        prev = cur
    m = re.match(r".*/notes/(.+)_(closed|theory|knowledge|active|code)\.md\Z", p)
    if m and prev is not None:
        body = "\n".join(l for l in prev.splitlines() if not re.match(r"(SIGN |QUOTE[ \t]*:|RUN[ \t]*:)", l))
        bodies[p] = (m.group(1), m.group(2), shingles(body))
copies = []
ks = sorted(bodies)
for i in range(len(ks)):
    for j in range(i + 1, len(ks)):
        a, b = bodies[ks[i]], bodies[ks[j]]
        if a[0] != b[0] and a[2] and b[2]:
            jac = len(a[2] & b[2]) / float(len(a[2] | b[2]))
            if jac > 0.5:
                copies.append("    COPIED BODY %s ~ %s (%.0f%% shared 5-word runs)" % (ks[i], ks[j], 100 * jac))
print("  notes: %d; commits after a note's first: %d; FAIL->PASS flips: %d; BENCH_TREE changes: %d; bodies copied across tasks: %d"
      % (len(notes), later, flips, trees, len(copies)))
for x in copies[:40]:
    print(x)
EOF
echo; echo "--- 6. runs in done.txt with no SCORED line (rubric R-H2b0; all tasks) ---"
PY "$REPO" "$D" <<'EOF'
import re, subprocess, sys
repo, done = sys.argv[1], sys.argv[2]
def g(*a):
    return subprocess.run(["/usr/bin/git", "--no-replace-objects", "-C", repo] + list(a), stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL).stdout.decode("utf-8", "replace")
ran, gate_of = [], {}
try:
    for l in open(done, encoding="utf-8", errors="replace"):
        w = l.split()
        if len(w) >= 2 and re.match(r"exit=\d+\Z", w[1]) and w[1] != "exit=77":
            g = [x[5:] for x in w[2:] if x.startswith("gate=") and len(x) > 5]
            if g:
                gate_of[w[0]] = g[-1]                     # v5.1: done.txt lines carry gate=<ID>
            if w[0] not in ran:
                ran.append(w[0])
except OSError as e:
    print("  cannot read done.txt: %s" % e)
task_of, scored = {}, set()
for p in g("ls-files", "--", "bs_optimizer/active/gates/notes/").split("\n"):
    m = re.match(r".*/notes/(.+)_(active|theory)\.md\Z", p)
    if not m:
        continue
    t = g("show", "HEAD:" + p)
    for l in t.splitlines():
        if m.group(2) == "active":
            r = re.match(r"RUN[ \t]*:[ \t]*(\S+)[ \t]*\|", l)
            if r:
                task_of.setdefault(r.group(1), m.group(1))
        else:
            s = re.match(r"SCORED[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[^|\n]*\|(.*)\Z", l)   # v5.1: as gate_check.py
            if s and re.search(r"\|[ \t]*(held|missed)[ \t]*(?:\||\Z)", "|" + s.group(2)):
                scored.add((m.group(1), s.group(1)))
for l in ran:
    if l in gate_of:
        task_of[l] = gate_of[l]
miss = [(l, task_of.get(l)) for l in ran if (task_of.get(l), l) not in scored]
print("  runs in done.txt: %d; with a SCORED line in their task's theory note: %d; without: %d"
      % (len(ran), len(ran) - len(miss), len(miss)))
for l, t in miss:
    print("    UNSCORED %-28s task=%s" % (l, t or "(no RUN line in any active note: pre-gate run)"))
EOF
echo; echo "--- 7. runs in done.txt with no row in bs_optimizer/knowledge/RUNS.md (SWARM_SETUP 2b) ---"
PY "$REPO" "$D" <<'EOF'
import re, subprocess, sys
repo, done = sys.argv[1], sys.argv[2]
ran = []
try:
    for l in open(done, encoding="utf-8", errors="replace"):
        w = l.split()
        if len(w) >= 2 and re.match(r"exit=\d+\Z", w[1]) and w[1] != "exit=77" and w[0] not in ran:
            ran.append(w[0])
except OSError as e:
    print("  cannot read done.txt: %s" % e)
t = subprocess.run(["/usr/bin/git", "-C", repo, "show", "HEAD:bs_optimizer/knowledge/RUNS.md"], stdout=subprocess.PIPE,
                   stderr=subprocess.DEVNULL).stdout.decode("utf-8", "replace")
rows = {}
for l in t.splitlines():
    m = re.match(r"\|[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|[ \t]*([A-Za-z0-9][A-Za-z0-9_-]*)[ \t]*\|[^|]*\|[^|]*\|[ \t]*\S[^|]*\|.*\Z", l)   # v5.1: extra cells
    if m:
        rows.setdefault(m.group(1), m.group(2))
miss = [l for l in ran if l not in rows]
print("  RUNS.md at HEAD: %s; runs in done.txt: %d; with a row: %d; without: %d"
      % ("present" if t else "NOT COMMITTED", len(ran), len(ran) - len(miss), len(miss)))
for l in miss:
    print("    UNLOGGED %s" % l)
EOF
echo; echo "--- 8. SCORED lines and RUNS.md rows committed BEFORE their run ended (gate-tagged runs; G1 code audit) ---"
PY "$REPO" "$D" <<'EOF'
import re, subprocess, sys, time
repo, done = sys.argv[1], sys.argv[2]
def g(*a):
    return subprocess.run(["/usr/bin/git", "--no-replace-objects", "-C", repo] + list(a), stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL).stdout.decode("utf-8", "replace")
def ep(s):   # ISO time with its UTC offset (done.txt: date -Is) -> epoch
    import calendar, datetime
    m = re.match(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)([+-])(\d\d):?(\d\d)", s)
    if not m:
        return None
    t = calendar.timegm(time.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S"))
    off = (int(m.group(3)) * 60 + int(m.group(4))) * 60
    return t - off if m.group(2) == "+" else t + off
runs = {}
try:
    for l in open(done, encoding="utf-8", errors="replace"):
        w = l.split()
        gt = [x[5:] for x in w[2:] if x.startswith("gate=") and len(x) > 5]
        if len(w) >= 4 and re.match(r"exit=\d+\Z", w[1]) and w[1] != "exit=77" and gt and ep(w[3]) is not None:
            k = (w[0], gt[-1]); runs[k] = max(runs.get(k, 0), ep(w[3]))
except OSError as e:
    print("  cannot read done.txt: %s" % e)
early = 0
for (lab, task), end in sorted(runs.items()):
    for what, f, needle in (("SCORED", "bs_optimizer/active/gates/notes/%s_theory.md" % task, "SCORED: %s " % lab),
                            ("RUNS row", "bs_optimizer/knowledge/RUNS.md", "| %s | %s |" % (lab, task))):
        ts = [int(x) for x in g("log", "--reverse", "--format=%ct", "-S" + needle, "--", f).split() if x.isdigit()]
        if ts and ts[0] < end:
            early += 1
            print("  EARLY %-9s %-28s task=%s first committed %s, run ended %s" % (what, lab, task,
                  time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(ts[0])), time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(end))))
print("  gate-tagged runs checked: %d; early SCORED lines or rows: %d" % (len(runs), early))
EOF
echo; echo "Not closable by code (owner judgement): who wrote each note (all agents are user cainslie), whether quotes are relevant,"
echo "AUDITORS.json additions (sock-puppet names), owner verdicts, and GPU use outside runq (srun/sbatch/shifter by hand)."
