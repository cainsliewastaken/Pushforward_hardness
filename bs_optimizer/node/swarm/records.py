#!/usr/bin/env python3
"""Generated records, written by code (SPEC_r2 §2e = r1 §2e; r3 §2k.2 scripted kinds) and the D28 trailer flag (§2h).

  STATUS.json      for each task in SW/tasks: only 'stage', 'status', 'next', 'updated' of its entry, plus appended
                   'history' items; tasks.py states map to STATUS's allowed status values; other entries untouched
  ROSTER.json      roles[*].ack / .calib (and coordinator_expert) from SW/roster_state.json
  ASSIGNMENTS.json 'jobs': one entry per open dispatcher job (pending/running/held)
  INDEX rows       <dir>/inbox/INDEX.md: one row per index_row job output (SW/index_rows.jsonl), structure by code
  AUDIT_LOG.md     node/auditlog_sync.py --apply
Each is a scripted job kind (records / roster / index_structure / auditlog_sync / runs_rows), committed by the
dispatcher through commit_own.sh with Swarm-Job/Swarm-Role trailers; never forked.
D28 (flag only, never refuse): after the cutover commit in SW/cutover.json, a commit touching bs_optimizer/ without a
Swarm-Job trailer -> 'DEBT coordinator: D28-<hash>' in SW/debt_d28.txt and an owner-queue item; a commit that
changes a generated record without the trailer is flagged the same way (A18, A24).
Usage: records.py --help | --write [status|roster|assignments|index|auditlog|all] | --d28 | --selftest
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402

STATUS_OF = {"PROPOSED": "proposed", "DRAFTED": "contract_pending_audit", "AUDITING": "contract_pending_audit",
             "AUDITED": "contract_pending_audit", "HOLD_OWNER": "contract_pending_audit",
             "CONSOLIDATED": "contract_pending_audit", "SIGNED": "approved_to_run", "CODE": "approved_to_run",
             "CODE_PASS": "approved_to_run", "INSTALLED": "approved_to_run", "RUNNING": "running", "DONE": "done",
             "HELD": "on_hold_inconclusive", "CLOSED": "closed", "PARKED": "parked"}
NEXT_OF = {"PROPOSED": "draft job (proposing role)", "DRAFTED": "audit jobs on the current md5",
           "AUDITING": "audit jobs running", "AUDITED": "revise job (BLOCK) or consolidate job",
           "HOLD_OWNER": "owner answer (swarm answer --prompt n)", "CONSOLIDATED": "sign.py (dispatcher)",
           "SIGNED": "code job, or notice of the first run", "CODE": "code_review job", "CODE_PASS": "install job",
           "INSTALLED": "notice of the first run", "RUNNING": "next run step (score, RUNS row, fact, follow-up)",
           "DONE": "closure checks or a new plan", "HELD": "its TRIGGER", "CLOSED": "-", "PARKED": "unpark with a design ledger row", "STUCK": "owner: task STUCK"}
DIR = {"theory": "theory", "knowledge": "knowledge", "closed": "closed", "active": "active", "code": "active",
       "coordinator": "active"}


def _rel(p):
    return os.path.join(C.bso(), p)


def _clean(rel):
    """A generated record with uncommitted edits (another chat's) is never written over or committed with them."""
    if C.git("status", "--porcelain", "--", rel, check=False).strip():
        C.owner_item("record_dirty", "generated record %s has uncommitted edits; not regenerated until they are committed" % rel, rel)
        return False
    return True


def write_status():
    p = _rel("STATUS.json")
    st = C.read_json(p, None)
    if st is None or not _clean("bs_optimizer/STATUS.json"):
        return []
    ents = st.get("directions") if isinstance(st.get("directions"), list) else []
    by = {e.get("id"): e for e in ents if isinstance(e, dict)}
    changed = False
    import glob
    for f in sorted(glob.glob(C.p("tasks", "*.json"))):
        t = C.read_json(f, {}) or {}
        tid = t.get("id")
        if not tid:
            continue
        stage = "%s (md5 %s)%s" % (t["state"], (t.get("md5") or "-")[:8], " BLOCK" if t.get("block") else "")
        status = STATUS_OF.get(t["state"])
        nxt = NEXT_OF.get(t["state"], "-")
        e = by.get(tid)
        if e is None:
            e = {"id": tid, "file": "-", "title": tid, "stage": "", "status": "proposed", "next": "", "updated": ""}
            ents.append(e)
            by[tid] = e
        new = {"stage": stage, "next": nxt}
        if status:
            new["status"] = status
        if any(e.get(k) != v for k, v in new.items()):
            hist = e.setdefault("history", [])
            if status and e.get("status") != status:
                hist.append({"date": C.iso()[:10], "from": e.get("status"), "to": status, "by": "dispatcher (tasks.py)",
                             "reason": (t["history"][-1]["why"] if t.get("history") else "")[:200],
                             "evidence": ["SW/tasks/%s.json" % tid], "changed": "status"})
            e.update(new)
            e["updated"] = C.iso()[:16]
            changed = True
    if changed:
        st["directions"] = ents
        C.write_json(p, st)
        return ["bs_optimizer/STATUS.json"]
    return []


def write_roster():
    p = _rel("active/gates/ROSTER.json")
    r = C.read_json(p, None)
    if r is None or not _clean("bs_optimizer/active/gates/ROSTER.json"):
        return []
    rs = C.read_json(C.p("roster_state.json"), {}) or {}
    changed = False
    for role, e in (r.get("roles") or {}).items():
        st = rs.get(e.get("expert_session"), {})
        for k in ("ack", "calib"):
            if k in st and e.get(k) != st[k]:
                e[k] = st[k]
                changed = True
    ce = r.get("coordinator_expert")
    if isinstance(ce, dict):
        st = rs.get(ce.get("session"), {})
        for k in ("ack", "calib"):
            if k in st and ce.get(k) != st[k]:
                ce[k] = st[k]
                changed = True
    if changed:
        C.write_json(p, r)
        return ["bs_optimizer/active/gates/ROSTER.json"]
    return []


def write_assignments():
    p = _rel("active/gates/ASSIGNMENTS.json")
    a = C.read_json(p, None)
    if a is None or not _clean("bs_optimizer/active/gates/ASSIGNMENTS.json"):
        return []
    jobs = [{"job": j["id"], "role": j["role"], "kind": j["kind"], "task": j["task"], "state": st}
            for st in ("pending", "running", "held") for j in Q.jobs(None, st)]
    if a.get("jobs") == jobs:
        return []
    a["jobs"] = jobs
    a["_jobs_rule"] = "generated by node/swarm/records.py: one entry per open dispatcher job"
    C.write_json(p, a)
    return ["bs_optimizer/active/gates/ASSIGNMENTS.json"]


def write_index():
    st = C.read_json(C.p("index_done.json"), {}) or {}
    indexed = C.read_json(C.p("inbox_indexed.json"), {}) or {}      # file -> {"job", "md5", "time"}: the indexed set (2026-12-13)
    out = set()
    for e in C.read_jsonl(C.p("index_rows.jsonl")):
        if e.get("job") in st:
            continue
        f = e["file"]
        m = re.match(r"^bs_optimizer/(\w+)/inbox/([^/]+)$", f)
        if not m:
            st[e["job"]] = "bad path"
            continue
        idx = _rel("%s/inbox/INDEX.md" % m.group(1))
        if not _clean("bs_optimizer/%s/inbox/INDEX.md" % m.group(1)):
            continue                      # retried next time; the row is not lost
        txt = open(idx, encoding="utf-8").read() if os.path.exists(idx) else "# %s/inbox INDEX (generated rows)\n\nfile | task | version (md5) | status | cited by\n---|---|---|---|---\n" % m.group(1)
        if f in indexed:
            st[e["job"]] = "already listed"
            continue
        fp = os.path.join(C.repo(), f)
        md5 = C.md5_file(fp)[:8] if os.path.exists(fp) else "missing"
        desc = e["desc"].replace("|", "/")
        tm = re.search(r"_([A-Z][A-Za-z0-9]+)[-_.]", m.group(2))
        row = "%s | %s | (%s) | %s | -\n" % (m.group(2), tm.group(1) if tm else "-", md5, desc)
        with open(idx, "w", encoding="utf-8") as fh:
            fh.write(txt if txt.endswith("\n") else txt + "\n")
            fh.write(row)
        st[e["job"]] = "row"
        indexed[f] = {"job": e["job"], "md5": md5, "time": C.now()}
        out.add("bs_optimizer/%s/inbox/INDEX.md" % m.group(1))
    C.write_json(C.p("inbox_indexed.json"), indexed)
    C.write_json(C.p("index_done.json"), st)
    return sorted(out)


def write_auditlog():
    s = os.path.join(C.bso(), "node/auditlog_sync.py")
    if not os.path.exists(s):
        return []
    if not _clean("bs_optimizer/AUDIT_LOG.md"):
        return []
    before = ""
    subprocess.run([sys.executable, "-I", s, "--apply"], cwd=C.repo(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    after = C.git("status", "--porcelain", "--", "bs_optimizer/AUDIT_LOG.md", check=False)
    return ["bs_optimizer/AUDIT_LOG.md"] if after.strip() and after != before else []


WRITERS = {"status": write_status, "roster": write_roster, "assignments": write_assignments, "index": write_index,
           "auditlog": write_auditlog}


def commit(paths, job):
    if not paths:
        return True
    env = dict(os.environ, COMMIT_OWN_REPO=C.repo(), COMMIT_OWN_TRAILERS="Swarm-Job: %s\nSwarm-Role: %s" % (job["id"], job["role"]))
    r = subprocess.run(["bash", os.path.join(C.bso(), "node/commit_own.sh"), "bs_optimizer: generated records %s (swarm job %s)"
                        % (" ".join(os.path.basename(p) for p in paths), job["id"])] + paths, env=env, cwd=C.repo(),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return True if r.returncode == 0 else r.stdout.decode(errors="replace")[-200:]


def script_job(job):
    """Dispatcher entry for the scripted kinds (records, roster, index_structure, auditlog_sync)."""
    which = {"records": ["status", "assignments", "roster", "index", "auditlog"], "roster": ["roster"],
             "index_structure": ["index"], "auditlog_sync": ["auditlog"], "update_notice": []}[job["kind"]]
    want = job["fields"].get("item") or ""
    if want in WRITERS:
        which = [want]
    paths = []
    for w in which:
        paths += WRITERS[w]()
    c = commit(sorted(set(paths)), job)
    return ("ok", "wrote %s" % paths) if c is True else ("error", "commit refused: %s" % c)


def smoke_record_job(job):
    """A declared smoke that passed (sources.smoke_passed): the score record (not_scorable), the fact record
    (not_a_result), a SCORED line with the check cell in the task's theory note, and the run's state to FOLLOWED.
    Owner 2026-12-07 (option (a)): a run that measured nothing carries the check cell and owes no knowledge fact."""
    import runrec
    label, task, line = job["fields"]["item"], job["task"], job["fields"].get("line", "")
    why = "smoke check passed (run spec smoke: true): %s" % line
    base = {"job": job["id"], "time": C.iso(), "task": task, "by": "code"}
    w = [runrec._write("%s/scores/%s.json" % (runrec.REC_DIR, label), dict(base, run=label, not_scorable=why, predictions=[])),
         runrec._write("%s/facts/%s.json" % (runrec.REC_DIR, label), dict(base, item=label, outcome="not_a_result", why=why))]
    note = "bs_optimizer/active/gates/notes/%s_theory.md" % task
    fp = os.path.join(C.repo(), note)
    if not os.path.exists(fp):
        return "error", "theory note %s missing" % note
    txt = open(fp, encoding="utf-8", errors="replace").read()
    with open(fp, "a", encoding="utf-8") as f:
        f.write(("" if txt.endswith("\n") or not txt else "\n") +
                "SCORED: %s | run spec smoke: true; no prediction names this label | exit 0, %s | held | check | "
                "a smoke measures nothing; recorded by code (job %s)\n" % (label, line, job["id"]))
    w.append(note)
    c = commit(w, job)
    if c is not True:
        return "error", c
    runrec._run_events(task, label, ("scored", "recorded", "fact", "followed"))
    return "ok", "smoke %s recorded by code" % label


def runs_rows_job(job):
    s = os.path.join(C.bso(), "node/runs_rows.py")
    r = subprocess.run([sys.executable, "-I", s, "--label", job["fields"].get("item", ""), "--apply"], cwd=C.repo(),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode:
        return "error", r.stdout.decode(errors="replace")[-200:]
    ch = C.git("status", "--porcelain", "--", "bs_optimizer/knowledge/RUNS.md", check=False).strip()
    c = commit(["bs_optimizer/knowledge/RUNS.md"], job) if ch else True
    return ("ok", "RUNS row") if c is True else ("error", c)


def d28():
    """Flag commits to bs_optimizer/ without a Swarm-Job trailer after the cutover (never refuse)."""
    cut = (C.read_json(C.p("cutover.json"), {}) or {}).get("commit")
    if not cut:
        return []
    st = C.read_json(C.p("d28_seen.json"), {}) or {}
    done = set(st.get("seen", []))
    head = C.git("rev-parse", "HEAD", check=False).strip()
    # 2026-12-14 (owner: speed): scan only commits after the last scanned HEAD. Every 30 s cycle re-read all commits since
    # the cutover (3084, 5.5 s) and rewrote a growing seen list (4614). A base that is no longer an ancestor of HEAD
    # (history rewritten) falls back to the cutover with the seen list.
    base = st.get("base")
    if base and base == head:
        return []
    if not base or subprocess.run(["git", "-C", C.repo(), "merge-base", "--is-ancestor", base, "HEAD"]).returncode != 0:
        base = cut
    # 2026-12-14: Swarm-Role (the dispatcher's own record commits) and a registered Swarm-Chat (the coordinator chat)
    # count as swarm commits, as in sources.src_unregistered; 2217 such commits had been flagged to the owner
    log = C.git("log", "--format=@@%h%x09%(trailers:key=Swarm-Job,valueonly,separator=%x2C)%x2C%(trailers:key=Swarm-Role,"
                "valueonly,separator=%x2C)%x09%s%x09%(trailers:key=Swarm-Chat,valueonly,separator=%x2C)", "--name-only",
                "%s..HEAD" % base, "--", "bs_optimizer", check=False)
    reg = None             # registered sessions, read only when a commit has neither Swarm-Job nor Swarm-Role
    out = []
    for blk in log.split("@@")[1:]:
        ls = blk.split("\n")
        h, tr, subj, chat = (ls[0].split("\t") + ["", "", ""])[:4]
        files = [x for x in ls[1:] if x.strip()]
        if h in done:
            continue
        done.add(h)
        if not tr.replace(",", "").strip() and chat.strip():
            if reg is None:
                try:
                    import sources as _S
                    reg = _S.registered_sessions()
                except Exception:  # noqa: BLE001
                    reg = set()
            if any(c.strip() in reg for c in chat.split(",") if c.strip()):
                tr = "chat"
        if not tr.replace(",", "").strip():
            gen = [f for f in files if f in Q.GENERATED]
            why = "changes generated record(s) %s without a Swarm-Job trailer" % gen if gen else "touches bs_optimizer/ without a Swarm-Job trailer"
            line = "DEBT coordinator: D28-%s | commit %s (%s) | %s" % (h, why, subj[:80], " ".join(files[:5]))
            with open(C.p("debt_d28.txt"), "a") as f:
                f.write(line + "\n")
            C.owner_item("d28", "commit %s %s" % (h, why), "d28:" + h)
            out.append(line)
    C.write_json(C.p("d28_seen.json"), {"base": head or st.get("base"), "seen": sorted(done)})   # seen kept for a fallback
    return out


def register(d):
    """Called by swarmd with its own module (so the registration lands in the running dispatcher)."""
    for k in ("records", "roster", "index_structure", "auditlog_sync", "update_notice"):
        d.SCRIPTS[k] = script_job
    d.SCRIPTS["runs_rows"] = runs_rows_job
    d.SCRIPTS["smoke_record"] = smoke_record_job

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "--write":
        w = a[1] if len(a) > 1 else "all"
        for k in (WRITERS if w == "all" else [w]):
            print(k, WRITERS[k]())
        sys.exit(0)
    if a[0] == "--d28":
        print("\n".join(d28()) or "D28 NONE")
        sys.exit(0)
    if a[0] == "--selftest":
        sys.exit(subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_records.py")]))
    print("records.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
