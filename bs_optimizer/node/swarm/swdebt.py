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
  D30 a debt id still listed 3 cycles after its job ended ok (re-raised with the job id)       (its role)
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


def d16(out):
    st = C.read_json(os.path.join(C.bso(), "STATUS.json"), {}) or {}
    cut = C.now() - 3600
    for e in st.get("directions", []) if isinstance(st.get("directions"), list) else []:
        if not isinstance(e, dict) or e.get("status") != "running":
            continue
        tid = e.get("id")
        note = C.git("show", "HEAD:bs_optimizer/active/gates/notes/%s_active.md" % tid, check=False)
        labels = re.findall(r"^RUN: (\S+) \|", note, re.M)
        live = any((C.read_json(C.p("runs", l + ".json"), {}) or {}).get("launched", 0) > cut for l in labels)
        live |= any(os.path.exists(os.path.join(_node(), l + ".log")) and os.path.getmtime(os.path.join(_node(), l + ".log")) > cut for l in labels)
        if not live:
            out.append(("coordinator", "D16-%s" % tid, "STATUS says running with no run launched and no log in the last hour", "STATUS.json"))


def d17(out):
    for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")):
        if it.get("kind") != "noticed":
            continue
        lab = it["key"].split("notice:", 1)[-1]
        rec = C.read_json(C.p("runs", lab + ".json"), {}) or {}
        if not rec.get("launched") and C.now() - it["time"] > 600:
            out.append(("coordinator", "D17-%s" % lab, "NOTICED %s not launched within 10 min" % lab, "SW/runs/%s.json" % lab))


def d18(out):
    cut = C.now() - 7 * 86400
    for f in glob.glob(os.path.join(C.held(), "**", "*.md"), recursive=True):
        try:
            if os.path.getmtime(f) < cut or "calib_keys" in f:
                continue
            lines = [l.strip() for l in open(f, encoding="utf-8", errors="replace") if l.startswith("FOLLOW-UP:")]
        except OSError:
            continue
        for l in lines:
            if C.git("grep", "-l", "-F", "-e", l, "HEAD", "--", "bs_optimizer", check=False).strip():
                continue
            m = re.search(r"/(theory|knowledge|closed|active|code)[^/]*/", f)
            fid = re.match(r"FOLLOW-UP: (\S+)", l)
            out.append((m.group(1) if m else "coordinator", "D18-%s" % (fid.group(1) if fid else C.md5_file(f)[:8]),
                        "follow-up only in held (no committed copy): %s" % l[:120], f))


def d19(out):
    pend = set((j["task"], j["kind"]) for st in ("pending", "running") for j in Q.jobs(None, st))
    for f in glob.glob(C.p("tasks", "*.json")):
        t = C.read_json(f, {}) or {}
        if t.get("state") == "CODE_PASS" and (t["id"], "install") not in pend:
            since = (t.get("history") or [{}])[-1].get("time", C.now())
            if C.now() - since > C.limits()["CYCLE_S"]:
                out.append(("code", "D19-%s" % t["id"], "CODE PASS not installed and no install job", "SW/tasks/%s.json" % t["id"]))


def d21(out):
    summ = ""
    for s in glob.glob(os.path.join(C.bso(), "*", "SUMMARY.md")):
        summ += open(s, encoding="utf-8", errors="replace").read()
    files = C.git("ls-files", "--", "bs_optimizer/*/inbox/*", check=False).split("\n")
    for f in files:
        m = re.search(r"[_-](R\d+)[_.-]", os.path.basename(f))
        if not m:
            continue
        rid = m.group(1)
        # the id may stand before or after the marker on the bullet line ('... REQUESTED: <file> (R17)')
        if not re.search(r"^\s*[-*].*(\b%s\b.*\b(COVERED|REQUESTED)\b|\b(COVERED|REQUESTED)\b.*\b%s\b)" % (rid, rid), summ, re.M):
            out.append(("knowledge", "D21-%s" % rid, "request %s has no SUMMARY bullet COVERED/REQUESTED" % rid, f))


def d23(out):
    names = " ".join(C.git("ls-files", "--", "bs_optimizer/*/inbox/*", check=False).split("\n"))
    for f in glob.glob(C.p("out", "*.json")):
        res = C.read_json(f, {}) or {}
        for rid in set(re.findall(r"\bREQUEST (R\d+)\b", str(res.get("result", "")))):
            if not re.search(r"[_-]%s[_.-]" % rid, names):
                out.append(("coordinator", "D23-%s" % rid, "request %s in a job output has no inbox file" % rid, f))


def d24(out):
    # A hold is the column-0 HOLD: key, nothing else.  2026-12-13: matching the prose "on hold" / "not needed now"
    # (no word boundary: it hit "revisi-on hold-ing") made ~300 follow-up jobs, most about lines holding nothing
    # (owner: "the dispatcher should be checking a set of variables, like HOLD == True ... why is it doing a search
    # over a bunch of text?").
    g = C.git("grep", "-n", "-E", "^HOLD:", "HEAD", "--", "bs_optimizer/active/gates/notes", check=False)
    for l in g.split("\n"):
        m = re.match(r"^HEAD:([^:]+):(\d+):(.*)$", l)
        if not m:
            continue
        f, ln = m.group(1), int(m.group(2))
        body = C.git("show", "HEAD:" + f, check=False).split("\n")
        win = body[ln - 1:ln + 3]
        if not any(x.startswith("TRIGGER: ") for x in win):
            r = re.search(r"_(\w+)\.md$", f)
            role = r.group(1) if r and r.group(1) in C.ROLES else "coordinator"
            out.append((role, "D24-%s-L%d" % (os.path.basename(f)[:-3], ln), "hold without a TRIGGER line", "%s:%d" % (f, ln)))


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


def d30(out):
    cyc = C.limits()["CYCLE_S"]
    listed = {}
    for f in glob.glob(os.path.join(_node(), "debt", "DEBT_*.txt")):
        for l in open(f, encoding="utf-8", errors="replace"):
            m = DEBT_RE.match(l.strip())
            if m:
                listed[m.group(2)] = m.group(1)
    for j in Q.jobs(None, "done"):
        if not j["source"].startswith("debt:"):
            continue
        did = j["source"][5:]
        end = (j.get("result") or {}).get("end", C.now())
        if did in listed and C.now() - end > 3 * cyc:
            out.append((listed[did], "D30-%s" % did, "debt %s still open 3 cycles after job %s ended" % (did, j["id"]),
                        "SW/queue/%s/done/%s.json" % (j["role"], j["id"])))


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


ROWS = [dcompact, dguard, d16, d17, d18, d19, d21, d23, d24, d26, d27, d29, d30]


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
