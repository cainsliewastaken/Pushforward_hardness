#!/usr/bin/env python3
"""Score the gated runs that produced no output at all (CHARTER appendix "Mechanical lines by script": SCORED missed +
MISS-ROUTED only for runs that produced no result; every line's last cell starts with "auto:").

  python3 -I bs_optimizer/node/score_aborted.py [--label L] [--apply]
  test options: --notes <dir> --done <done.txt> --node <dir>  (or MECH_* env)

Only a run whose LAST done.txt line ('exit=<digits>', != 0, != 77) shows no output in node/<label>.log (beyond gate and
wrapper lines) and no file newer than its start in the output folders its RUN line names (mech_common.outcome, code
audit fix 2), and only if no earlier run of the label is unscored (re-audit fix 1).  A run with any output is refused and left to the theory admin.  Appends to <ID>_theory.md:
  SCORED: <label> | none | none: <reason> (run <start>, done.txt Ln) | missed | auto: score_aborted.py; no prediction tested; rerun under the same RUN line
  MISS-ROUTED: <label> | auto: score_aborted.py; no task: <reason>
Exit 2 if done.txt or a needed theory note cannot be read.
"""
import os, sys
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("mech_common", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mech_common.py"))
M = _ilu.module_from_spec(_spec); _spec.loader.exec_module(M)   # N4: explicit path; run with python3 -I

args = sys.argv[1:]
apply_ = "--apply" in args
for k, attr in (("--notes", "NOTES"), ("--done", "DONE"), ("--node", "NODE")):
    if k in args:
        setattr(M, attr, args[args.index(k) + 1])
ONLY = args[args.index("--label") + 1] if "--label" in args else None
if ONLY is not None and not M.LABEL_OK.match(ONLY):
    M.die("bad label %r" % ONLY)
refused = []


def pending():
    out, cache = {}, {}
    del refused[:]
    for (label, gid), r in sorted(M.last_run_per_label().items(), key=lambda kv: kv[1][6]):
        if r[1] == "0" or (ONLY and label != ONLY):
            continue
        if gid not in cache:
            cache[gid] = M.scored(gid)
        if label in cache[gid]:
            continue
        if M.earlier_unscored(label, gid):
            refused.append("%s (%s): an earlier run of this label is unscored and may have produced results; left to the theory admin" % (label, gid))
            continue
        has, why = M.outcome(label, r[1], gid, r[2])
        if has:
            refused.append("%s (%s, exit=%s): has output (%s); left to the theory admin" % (label, gid, r[1], why))
            continue
        why = why.replace("|", "/")
        out.setdefault(gid, []).extend([
            "SCORED: %s | none | none: %s (run %s, done.txt L%d) | missed | check | auto: score_aborted.py; no prediction tested; rerun under the same RUN line" % (label, why, r[2], r[6]),
            "MISS-ROUTED: %s | auto: score_aborted.py; no task: %s" % (label, why)])
    return out


p = pending()
for l in refused:
    print("SCORE_ABORTED refused: " + l)
n = 0
for gid, lines in sorted(p.items()):
    for l in lines:
        print("%s_theory.md: %s" % (gid, l))
    n += len(lines) // 2
print("SCORE_ABORTED %d run(s) to score" % n)
if apply_:
    for gid in sorted(p):
        path = os.path.join(M.NOTES, gid + "_theory.md")
        n_ = M.locked_append(path, lambda _t, g=gid: pending().get(g, []))
        print("SCORE_ABORTED appended %d line(s) to %s" % (n_, path))
