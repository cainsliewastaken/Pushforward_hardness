#!/usr/bin/env python3
"""Write the knowledge/RUNS.md row of every gated run that has none (CHARTER appendix "Mechanical lines by script";
SWARM_SETUP §2b; the gate's R-H2b0 row check).

  python3 -I bs_optimizer/node/runs_rows.py [--label L] [--apply]
  test options: --runs <RUNS.md> --done <done.txt> --node <dir>  (or MECH_* env)

A run = the LAST done.txt line 'LABEL exit=<digits>' (exit != 77) with a valid gate=<ID>.  Row (gate column-0 form):
| label | task | date | node log (done.txt Ln) | one-line result | task | host [GPU] | prediction tested | scored | numbers went to | auto: ... |
The last cell starts with "auto:"; the knowledge admin still reads the run's output (SWARM_SETUP §2b) and adds facts.
Exit 2 if done.txt or RUNS.md cannot be read.
"""
import hashlib, os, sys
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("mech_common", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mech_common.py"))
M = _ilu.module_from_spec(_spec); _spec.loader.exec_module(M)   # N4: explicit path; run with python3 -I

args = sys.argv[1:]
apply_ = "--apply" in args
for k, attr in (("--runs", "RUNSMD"), ("--done", "DONE"), ("--node", "NODE")):
    if k in args:
        setattr(M, attr, args[args.index(k) + 1])
ONLY = args[args.index("--label") + 1] if "--label" in args else None
if ONLY is not None and not M.LABEL_OK.match(ONLY):
    M.die("bad label %r" % ONLY)


def missing():
    have = M.runs_rows()
    out = []
    for (label, gid), r in sorted(M.last_run_per_label().items(), key=lambda kv: kv[1][6]):
        if (label, gid) in have or (ONLY and label != ONLY):
            continue
        ok, text = M.outcome(label, r[1], gid, r[2])
        gpu = M.gpu_of(label)
        host = (r[5] or "?") + (" GPU %s" % gpu if gpu and "gpu" not in r[5] else "")
        lp = M.run_log(label)
        log = (lp or "(no node log)").replace(M.SCRATCH, "$SCRATCH")
        if lp:   # M1 (B8, SPEC_r3 D34): the log's md5, so a later edit or overwrite of the log is visible
            log += "; md5 " + hashlib.md5(open(lp, "rb").read()).hexdigest()[:8]
        out.append("| %s | %s | %s | %s (done.txt L%d) | %s | %s | %s | %s | %s | %s | auto: runs_rows.py; knowledge admin reads the output and adds facts |" % (
            label, gid, (r[2] or r[3])[:10] or "?", log, r[6], ("exit=%s; " % r[1]) + text.replace("|", "/"), gid,
            host.replace("|", "/"), "see %s_theory.md" % gid if ok else "none", "pending" if ok else "n.a.", "—"))
    return out


rows = missing()
for r in rows:
    print(r)
print("RUNS_ROWS %d missing" % len(rows))
if apply_ and rows:
    n = M.locked_append(M.RUNSMD, lambda _t: missing(), blank=False)
    print("RUNS_ROWS appended %d to %s" % (n, M.RUNSMD))
