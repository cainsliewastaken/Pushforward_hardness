#!/usr/bin/env python3
"""Dispatcher-side debt rows (SPEC_r1 §2h table D16-D29 as changed by r2 §2h; D30 r2).  The repo-side rows (D1-D15,
D31-D38) are node/debt_check.py + debt_extra.py.  Written each dispatcher cycle to SW/debt/DEBT_<role>.txt (same line
form 'DEBT <role>: <id> | <owed> | <where>'), which sources.py turns into jobs like the node debt files.
  D16 STATUS 'running' with no run launched in the last hour and no log newer than 1 h     (coordinator)
  D17 NOTICED run not launched within 10 min                                               (coordinator)
  D18 a FOLLOW-UP line in held/** (last 7 days) with no committed copy                     (owner role of the file, else coordinator)
  D19 task at CODE_PASS for more than one cycle with no install job                         (code)
  D21 an R-id request in an inbox file name with no SUMMARY bullet naming it COVERED/REQUESTED (knowledge)
  D23 a 'REQUEST R<n>' in a job output with no inbox file naming R<n>                       (coordinator)
  D24 'not needed now' / hold line in a committed gate note without a TRIGGER line           (role of the note)
  D26 job in failed/ or held/ (not refused/superseded/cleanup); task STUCK                   (coordinator)
  D27 unacknowledged refusal                                                                 (coordinator)
  D29 update job pending past one cycle while its expert has queued jobs                     (coordinator)
  REC (runrec.rows, 2026-12-13): a task opened from a run record with no job; a scored run with no fact record;
      a result naming a closed item with no closed job.  Fields only; each line clears when its field changes.
Usage: swdebt.py --help | --write | --print
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402

DEBT_RE = re.compile(r"^DEBT (\w+): (\S+) \| (.*?) \| (\S.*)$")


def _node():
    return os.environ.get("DEBT_NODE") or os.path.join(C.SCRATCH, "hn_logs/node")


def _still_noticed(lab):
    """2026-12-14: a run put back to unrun (run_task.unstart: lane wait killed, install drain, gate closed) or dropped by
    a revised plan leaves its 'noticed' owner item; it is debt only while the task still records the run as NOTICED
    (11 stale D17 coordinator jobs between 04:55 and 05:35)."""
    try:
        import pipeline
        import tasks as K
        tid = pipeline.task_of_label(lab)
        t = K.load(tid) if tid and tid != "NONE" else None
    except Exception:  # noqa: BLE001  unknown: keep the line (loud)
        return True
    return bool(t) and t.get("runs", {}).get(lab) == "NOTICED"


def d17(out):
    for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")):
        if it.get("kind") != "noticed":
            continue
        lab = it["key"].split("notice:", 1)[-1]
        rec = C.read_json(C.p("runs", lab + ".json"), {}) or {}
        if not rec.get("launched") and C.now() - it["time"] > 600 and _still_noticed(lab):
            out.append(("coordinator", "D17-%s" % lab, "NOTICED %s not launched within 10 min" % lab, "SW/runs/%s.json" % lab))


def d19(out):
    pend = set((j["task"], j["kind"]) for st in ("pending", "running") for j in Q.jobs(None, st))
    for f in glob.glob(C.p("tasks", "*.json")):
        t = C.read_json(f, {}) or {}
        if t.get("state") == "CODE_PASS" and (t["id"], "install") not in pend and not t.get("blocked_on") and not t.get("install_map"):
            since = (t.get("history") or [{}])[-1].get("time", C.now())
            if C.now() - since > C.limits()["CYCLE_S"]:
                out.append(("code", "D19-%s" % t["id"], "CODE PASS not installed and no install job", "SW/tasks/%s.json" % t["id"]))


def d26(out):
    for st in ("failed", "held"):
        for j in Q.jobs(None, st):
            r = (j.get("result") or {})
            if r.get("state") in ("refused", "superseded", "x") or "cleanup" in str(r.get("reason", "")):
                continue
            out.append(("coordinator", "D26-%s" % j["id"], "job %s in %s: %s" % (j["kind"], st, str(r.get("reason", ""))[:100]),
                        "SW/queue/%s/%s/%s.json" % (j["role"], st, j["id"])))
    for f in glob.glob(C.p("tasks", "*.json")):
        t = C.read_json(f, {}) or {}
        if t.get("state") == "STUCK":
            out.append(("coordinator", "D26-task-%s" % t["id"], "task STUCK: %s" % (t["history"][-1]["why"] if t.get("history") else ""), f))


def d27(out):
    acked = set(r.get("n") for r in C.read_jsonl(C.p("refusals.jsonl")) if r.get("acked"))
    for r in C.read_jsonl(C.p("refusals.jsonl")):
        if not r.get("acked") and r.get("n") not in acked:
            out.append(("coordinator", "D27-%s" % r.get("n"), "unacknowledged refusal: %s" % str(r.get("what"))[:100], "SW/refusals.jsonl"))


def d29(out):
    cyc = C.limits()["CYCLE_S"]
    for role in C.ROLES:
        pend = Q.jobs(role, "pending")
        ups = [j for j in pend if j["kind"] == "update"]
        if ups and any(j["kind"] != "update" for j in pend) and C.now() - ups[0]["created"] > cyc:
            out.append(("coordinator", "D29-%s" % ups[0]["id"], "update job pending past one cycle while %s has queued jobs" % role,
                        "SW/queue/%s/pending" % role))


def dguard(out):
    for i, e in enumerate(C.read_jsonl(C.p("guard.log.jsonl"))):
        if str(e.get("decision", "")).startswith("deny"):
            out.append(("coordinator", "GUARD-%d" % (i + 1), "guard (%s) would %s: %s" % (e.get("mode"), e.get("decision"), str(e.get("reason"))[:120]),
                        "SW/guard.log.jsonl"))


def dcompact(out):
    """The experts' compact rule files must be rebuilt when their full file changes (FROM md5)."""
    import hashlib
    for n in ("CHARTER", "SWARM_SETUP", "AUDIT_RUBRIC", "WORKER_GUIDE"):
        cp = os.path.join(C.bso(), "compact", n + ".compact.md")
        if not os.path.exists(cp):
            continue
        m = re.search(r"^FROM: %s\.md md5 ([0-9a-f]{32})" % n, open(cp, encoding="utf-8").read(), re.M)
        full = os.path.join(C.bso(), n + ".md")
        if not m or not os.path.exists(full) or hashlib.md5(open(full, "rb").read()).hexdigest() != m.group(1):
            out.append(("coordinator", "COMPACT-stale-%s" % n, "%s.compact.md is not built from the current %s.md: rebuild it and pass node/swarm/compact_check.py" % (n, n),
                        "bs_optimizer/compact/%s.compact.md" % n))


# 2026-12-13 (owner: "get rid of this now", after "why is it reading all this?"): the dispatcher cycle reads only its queue, task, owner and run records.  Checks that scanned text or held/ (D16 STATUS.json, D18 all of held/ ~49 s a cycle, D21 SUMMARY text, D23 every job output, D24 note text, D30 node debt files) were removed, and node/debt_check.py lines no longer become jobs.
def drec(out):
    import runrec
    runrec.rows(out)


ROWS = [dcompact, dguard, d17, d19, d26, d27, d29, drec]


def collect():
    out = []
    for fn in ROWS:
        try:
            fn(out)
        except Exception as e:  # noqa: BLE001
            out.append(("coordinator", "MACH-swdebt-%s" % fn.__name__, "check %s crashed: %r" % (fn.__name__, e), "swdebt.py"))
    return out


def write():
    out = collect()
    os.makedirs(C.p("debt"), exist_ok=True)
    per = dict((r, []) for r in C.ROLES)
    for role, did, what, where in out:
        per.setdefault(role, []).append("DEBT %s: %s | %s | %s" % (role, did, what, where))
    for r, ls in per.items():
        tmp = C.p("debt", ".DEBT_%s.tmp" % r)
        with open(tmp, "w") as f:
            f.write("# swdebt %s\n" % C.iso() + "".join(l + "\n" for l in sorted(set(ls))) + ("DEBT NONE\n" if not ls else ""))
        os.replace(tmp, C.p("debt", "DEBT_%s.txt" % r))
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] in ("--write", "--print"):
        o = write() if a[0] == "--write" else collect()
        for x in o:
            print("DEBT %s: %s | %s | %s" % x)
        print("SWDEBT %d lines" % len(o))
        sys.exit(0)
    print("swdebt.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
