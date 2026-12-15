#!/usr/bin/env python3
"""Job sources that are code (SPEC_r2 §2d = r1 §2d table + 2d.1-2d.5; r3 §2d.6 propose_next).  Called every dispatcher cycle.

  after_run      new lines of $NODE/done.txt (any exit, DID NOT RUN too) -> runs_rows (scripted), score_judgement (theory),
                 fact (knowledge, after the score), and the task's ran event
  debt           each new 'DEBT <role>: <id> | ...' line in $NODE/debt/DEBT_<role>.txt -> one followup job of that role
                 (BACKLOG count lines are not itemised here; their items stay in the backlog files)
  inbox          a <role>/inbox/*.md file not named in that role's INDEX.md -> one index_row job (batchable)
  rule files     handled by swarmd.ensure_updates (one update job per stale expert)
  owner queue    OWNER QUESTION holds (tasks in HOLD_OWNER) -> owner item; an open owner item older than
                 OWNER_QUESTION_AGE_H (24 h) without ASKED/ANSWERED -> a debt line
  TRIGGER        'TRIGGER: <machine form>' lines in committed notes and HELD tasks: when true -> followup job (once);
                 a TRIGGER line not in a machine form -> a weekly closed-role followup job
  diagnosed errors  a new FL<n> heading in a committed FAILURES*.md -> calib_case job (coordinator) + a recalibration
                 item for each role the entry names (SW/calib_pending/<role>)
  unregistered chats (D28b)  a session transcript modified in the last day whose tool_use paths touch SW/ or
                 bs_optimizer/, not registered (SW/sessions.json, ROSTER experts, job sessions) -> D28b line + owner item
  propose_next   (r3 §2d.6) a role with nothing queued, running, waiting or owed and no propose_next outstanding gets
                 one; NOTHING re-arms only after a qualifying change; never while SW/PAUSE exists
State: SW/sources_state.json.  Usage: sources.py --help | --once | --selftest
"""
import glob
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402

INBOX_ROLE = {"theory": "theory", "knowledge": "knowledge", "closed": "closed", "active": "active"}
PROPOSE_DIR = {"theory": "theory/inbox", "knowledge": "knowledge/inbox", "closed": "closed/inbox", "active": "active/inbox",
               "code": "active/inbox", "coordinator": "active/inbox"}
DEBT_RE = re.compile(r"^DEBT (\w+): (\S+) \| (.*?) \| (\S.*)$")
TRIG_RE = re.compile(r"^TRIGGER: (.*)$")
MACHINE_TRIG = re.compile(r"^(label (\S+) exists|file (\S+) exists|task (\S+) state (\S+)|date (\d{4}-\d{2}-\d{2})|fact (F\S+) exists)\s*$")


def node():
    return os.environ.get("DEBT_NODE") or os.path.join(C.SCRATCH, "hn_logs/node")


def state():
    return C.read_json(C.p("sources_state.json"), {}) or {}


def save_state(s):
    C.write_json(C.p("sources_state.json"), s)


def open_sources():
    """source strings of every job not yet ended (pending/running/held), plus done ones for once-only sources."""
    out = {}
    for st in ("pending", "running", "held", "done", "failed"):
        for j in Q.jobs(None, st):
            if (j.get("result") or {}).get("state") == "superseded":
                continue        # a superseded job does not count as the source's job (as runrec._job_index)
            out.setdefault(j["source"], []).append((st, j))
    return out


def _enq(job):
    ok, why = Q.enqueue(job)
    if not ok:
        C.alarm("sources", "job refused: %s" % why)
    return ok


def task_of_label(label):
    """The task whose signed plan names the label (a field; 2026-12-13, no git grep for RUN lines)."""
    import pipeline
    return pipeline.task_of_label(label)


# ---------------- after_run ----------------
def src_after_run(s, seen):
    f = os.path.join(node(), "done.txt")
    try:
        sz = os.path.getsize(f)
    except OSError:
        return
    off = s.get("done_off")
    if off is None or off > sz:
        s["done_off"] = sz           # first sight: start at the end (older runs belong to the debt backlog)
        return
    with open(f, encoding="utf-8", errors="replace") as fh:
        fh.seek(off)
        new = fh.read()
    s["done_off"] = off + len(new.encode("utf-8"))
    for line in new.split("\n"):
        m = re.match(r"^(\S+) (exit=\S+|DID NOT RUN\S*)", line)
        if not m:
            continue
        label = m.group(1)
        if " via=runq" in line:      # runq.sh's inner line; the outer runner (login_run / run_task) writes its own
            continue                 # (2026-12-14: tb_smoke_mse got two job sets, one per line)
        src = "after_run:%s@%s" % (label, line.split()[2] if len(line.split()) > 2 else "")
        if src in seen:
            continue
        task = task_of_label(label)
        g = re.search(r" gate=([A-Za-z0-9][A-Za-z0-9._+-]*)", line)
        if task == "NONE" and g:     # a legacy task has no plan field; its runner names the gate (2026-12-14: the
            task = g.group(1)        # score job for tb_smoke_mse had no write target, so no SCORED line was possible)
        if m.group(2) == "exit=77":  # the gate refused it: no run happened, nothing to score (2026-12-14: E6S's refused
            try:                     # e6s_ce got score and fact jobs and blocked its label); the run goes back to unrun
                import run_task
                run_task.unstart(task, label, "gate refusal (exit=77): " + line[:200])
            except Exception as e:  # noqa: BLE001
                C.alarm("sources", "unstart of refused %s: %r" % (label, e))
            continue
        rr = Q.make("knowledge", "runs_rows", task=task, source=src, fields={"item": label}, write=[])
        ok = smoke_passed(task, label, m.group(2))
        if ok:                       # 2026-12-14: 34 score and 33 fact forks on smoke runs cost about $425
            sm = Q.make("theory", "smoke_record", task=task, source=src, fields={"item": label, "line": ok},
                        write=["bs_optimizer/active/gates/notes/%s_theory.md" % task], deps=[rr["id"]])
            for j in (rr, sm):
                _enq(j)
            _ran(task, label, m.group(2), src)
            continue
        sj = Q.make("theory", "score_judgement", task=task, source=src, fields={"labels": label, "run": label},
                    write=["bs_optimizer/active/gates/notes/%s_theory.md" % task] if task != "NONE" else [], deps=[rr["id"]])
        kn = "bs_optimizer/active/gates/notes/%s_knowledge.md" % task if task != "NONE" else "-"
        fj = Q.make("knowledge", "fact", task=task, source=src,
                    fields={"item": label, "target": "bs_optimizer/knowledge/", "note": kn},
                    write=[kn] if kn != "-" else [], deps=[sj["id"]])
        for j in (rr, sj, fj):
            _enq(j)
        _ran(task, label, m.group(2), src)


def _ran(task, label, ex, src):
    try:
        import tasks as K
        t = K.load(task)
        if t:                    # the exit, read by the plan rule (a non-zero exit stops the plan; request c074)
            t.setdefault("exits", {})[label] = ex[5:] if ex.startswith("exit=") else "DID_NOT_RUN"
            K.save(t)
        if t and t["runs"].get(label) == "RUNNING":
            K.apply(t, {"ev": "ran", "label": label, "src": src})
            K.save(t)
    except Exception as e:  # noqa: BLE001 - a task event failure is loud, never silent
        C.alarm("sources", "after_run task event for %s: %r" % (label, e))


SMOKE_OK = re.compile(r"\bSMOKE OK\b")


def smoke_passed(task, label, ex):
    """The log line that shows a declared smoke passed, or None (then the run gets score and fact forks as before):
    the signed run spec says smoke: true, the run exited 0, its log has a SMOKE OK line, and the task's theory note
    exists (the SCORED line goes there; code cannot write a note's QUOTE line)."""
    if ex != "exit=0" or task == "NONE":
        return None
    try:
        import tasks as K
        t = K.load(task)
    except Exception:  # noqa: BLE001
        return None
    spec = ((t or {}).get("run_specs") or {}).get(label) or {}
    if spec.get("smoke") is not True:
        return None
    if not os.path.exists(os.path.join(C.bso(), "active/gates/notes/%s_theory.md" % task)):
        return None
    lp = os.path.join(node(), label + ".log")
    try:
        lines = open(lp, encoding="utf-8", errors="replace").read().split("\n")
    except OSError:
        return None
    hits = [(i + 1, l.strip()) for i, l in enumerate(lines) if SMOKE_OK.search(l)]
    return ("%s L%d: %s" % (lp.replace(C.SCRATCH, "$SCRATCH"), hits[-1][0], hits[-1][1][:200])) if hits else None


# ---------------- debt lines ----------------
# D19 (CODE PASS not installed): no install script exists (jobq kind 'install' has none registered), so no job can
# clear it; it is the owner's until one does (2026-12-13).
OWNER_ONLY_DEBT = re.compile(r"^(D19|D26|D27|D29|MACH|GUARD|PIPE-contract)-")     # never forked (a failing job must not breed jobs): owner queue


def debt_files(role):
    """debt_extra.py's items, debt_check.py's own items (DEBT_<role>.check.txt), and the swarm's own debt."""
    # 2026-12-13 (owner: "get rid of this now", after "why is it reading all this?"): the dispatcher cycle reads only its queue, task, owner and run records.  Checks that scanned text or held/ (D16 STATUS.json, D18 all of held/ ~49 s a cycle, D21 SUMMARY text, D23 every job output, D24 note text, D30 node debt files) were removed, and node/debt_check.py lines no longer become jobs.
    return [C.p("debt", "DEBT_%s.txt" % role)]


def debt_ledger(role):
    return "bs_optimizer/PROGRESS.md" if role == "coordinator" else "bs_optimizer/%s/DEBT_FOLLOWUPS.md" % role


def owns(role, path):
    """FORMAT_DEBT 4: the files in which a role's FOLLOW-UP lines count."""
    B, N = "bs_optimizer/", "bs_optimizer/active/gates/notes/"
    if path.startswith(N):
        return path.endswith("_%s.md" % role)
    if role == "coordinator":
        return path == B + "PROGRESS.md"
    return path.startswith(B + role + "/")


def debt_source(did, seen):
    """debt:<id>, then once more debt:<id>#2 after the first job ended with the line still there, then the coordinator
    (debt:<id>#coord).  None while a job for the line is open or all three were made."""
    for s in ("debt:%s" % did, "debt:%s#2" % did, "debt:%s#coord" % did):
        prior = seen.get(s) if isinstance(seen, dict) else (s in seen and [("done", None)])
        if not prior:
            return s
        if any(st in ("pending", "running", "held") for st, _ in prior):
            return None
    return None


def src_debt(s, seen):
    live, all_ok = set(), True
    for role in C.ROLES:
        lines, read_ok = [], os.path.exists(C.p("debt", "DEBT_%s.txt" % role))
        for f in debt_files(role):
            try:
                lines += open(f, encoding="utf-8", errors="replace").read().split("\n")
            except FileNotFoundError:
                pass
            except OSError:
                read_ok = False
        current = set()
        for l in lines:
            m = DEBT_RE.match(l)
            if m and m.group(1) == role:
                current.add(m.group(2))
        live |= current
        all_ok = all_ok and read_ok
        # A pending debt job whose line is gone is closed unforked (2026-12-13: 133 D24 jobs from prose matches stayed
        # queued after D24 stopped reporting them).  Only when this cycle's swarm debt file for the role exists.
        if read_ok:
            for j in Q.jobs(role, "pending"):
                src = j.get("source") or ""
                if j["kind"] == "followup" and src.startswith("debt:") and src[5:].split("#")[0] not in current:
                    Q.move(j, "pending", "done", "debt line cleared", result={"state": "cleared"})
        for l in lines:
            m = DEBT_RE.match(l)
            if not m or m.group(2) == "BACKLOG" or m.group(1) != role:
                continue
            did = m.group(2)
            if did.startswith("REC-") or (did.startswith("PIPE-") and not OWNER_ONLY_DEBT.match(did)):
                import runrec
                rj = runrec.job_for_debt(did)
                if rj is not None and rj["source"] not in seen:
                    _enq(rj)
                continue
            if OWNER_ONLY_DEBT.match(did):
                C.owner_item("debt", "DEBT %s: %s | %s" % (role, did, m.group(3)[:200]), "debt:" + did)
                continue
            src = debt_source(did, seen)
            if src is None:
                continue
            where = m.group(4).strip()
            tgt = "bs_optimizer/" + where if re.match(r"^[\w./+-]+$", where) and not where.startswith(("held/", "/")) else "-"
            tm = re.search(r"notes/([A-Za-z0-9.+-]+)_", where)
            if src.endswith("#coord"):        # two jobs ended and the line remains: the coordinator chat's
                role_j, write, target = "coordinator", [], tgt
            else:                             # the FOLLOW-UP goes in the role's own ledger (FORMAT_DEBT 4); the line's
                ledger = debt_ledger(role)    # file is writable only if the role owns it (2026-12-14, request 2e00)
                own = tgt != "-" and owns(role, tgt)
                role_j, write, target = role, [ledger] + ([tgt] if own else []), tgt if own else ledger
            j = Q.make(role_j, "followup", task=tm.group(1) if tm else "NONE", source=src,
                       fields={"item": did, "why": "%s (debt line at %s; FOLLOW-UP lines count in %s)"
                               % (m.group(3)[:300], where, debt_ledger(role)), "target": target}, write=write)
            _enq(j)
    if all_ok:     # 2026-12-14: a debt item closes when its line is gone (3029 stayed open, none ever closed)
        C.close_items(lambda it: it.get("kind") == "debt" and it.get("key", "").startswith("debt|debt:")
                      and it["key"][len("debt|debt:"):] not in live, "cleared: the debt line is gone (code)")


# ---------------- inbox ----------------
def src_inbox(s, seen):
    for d, role in INBOX_ROLE.items():
        ib = os.path.join(C.bso(), d, "inbox")
        idx = os.path.join(ib, "INDEX.md")
        try:
            names = sorted(n for n in os.listdir(ib) if n.endswith(".md") and n != "INDEX.md")
        except OSError:
            continue
        # 2026-12-13 (owner: "no more string searches"): indexed = a key of SW/inbox_indexed.json (written by
        # records.write_index when it adds a row), never a search of INDEX.md's text.
        indexed = C.read_json(C.p("inbox_indexed.json"), {}) or {}
        tracked = set(C.git("ls-files", "--", "bs_optimizer/%s/inbox/" % d, check=False).split("\n"))
        for n in names:
            if "bs_optimizer/%s/inbox/%s" % (d, n) in indexed or "bs_optimizer/%s/inbox/%s" % (d, n) not in tracked:
                continue            # indexed, or not committed (another chat's draft)
            src = "inbox:%s/%s" % (d, n)
            if src in seen:
                continue
            _enq(Q.make(role, "index_row", source=src, fields={"item": "bs_optimizer/%s/inbox/%s" % (d, n)}, write=[]))


# ---------------- owner queue ----------------
def src_owner(s, seen):
    try:
        import tasks as K
    except ImportError:
        return
    for f in glob.glob(C.p("tasks", "*.json")):
        t = C.read_json(f, {}) or {}
        if t.get("state") == "HOLD_OWNER":
            C.owner_item("owner_question", "task %s holds on an OWNER QUESTION (%s)" % (t["id"], (t["history"] or [{}])[-1].get("why", "")),
                         "hold:" + t["id"])
    age = C.limits()["OWNER_QUESTION_AGE_H"] * 3600
    for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")):
        if it.get("kind") == "owner_question" and not it.get("closed") and not it.get("asked") and C.now() - it["time"] > age:
            key = "owner_age:%s" % it["n"]
            if key not in s.setdefault("owner_age", []):
                s["owner_age"].append(key)
                with open(C.p("debt_owner.txt"), "a") as fh:
                    fh.write("DEBT coordinator: OWNERQ-%s | owner question open %.0f h without ASKED/ANSWERED | SW/owner/QUEUE.jsonl\n"
                             % (it["n"], (C.now() - it["time"]) / 3600))


# ---------------- TRIGGER ----------------
def trig_true(form):
    m = MACHINE_TRIG.match(form)
    if not m:
        return None
    if m.group(2):
        lab = m.group(2)
        try:
            if re.search(r"^%s exit=" % re.escape(lab), open(os.path.join(node(), "done.txt")).read(), re.M):
                return True
        except OSError:
            pass
        return subprocess.run(["git", "grep", "-q", "-F", lab, "HEAD", "--", "bs_optimizer/knowledge/RUNS.md"], cwd=C.repo(),
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    if m.group(3):
        p = m.group(3)
        return os.path.exists(p if p.startswith("/") else os.path.join(C.repo(), p))
    if m.group(4):
        try:
            import tasks as K
            t = K.load(m.group(4))
            return bool(t and t["state"] == m.group(5))
        except ImportError:
            return False
    if m.group(6):
        return time.strftime("%Y-%m-%d", time.localtime(C.now())) >= m.group(6)
    if m.group(7):
        return subprocess.run(["git", "grep", "-q", "-E", "^(#+ *)?%s\\b" % re.escape(m.group(7)), "HEAD", "--", "bs_optimizer/knowledge"],
                              cwd=C.repo()).returncode == 0
    return None


def src_triggers(s, seen):
    """A HELD task revives when its trigger field is true (2026-12-13, owner: "no more string reading, use variables and
    booleans"; replaces the git grep for 'TRIGGER:' lines in notes).  t["hold"] = {"trigger": {"task": X, "state": S}}
    (true once task X reaches S; DONE also counts CLOSED) or {"owner": "<condition>"} (the owner checks it; never fires
    by code).  A fired trigger moves the task to PROPOSED with no blocker, so active's debt row gives it a draft job."""
    import tasks as K
    import runrec
    for t in runrec.all_tasks():
        if t.get("state") != "HELD":
            continue
        trig = (t.get("hold") or {}).get("trigger") if isinstance(t.get("hold"), dict) else None
        if not isinstance(trig, dict) or not trig.get("task"):
            continue
        other = K.load(trig["task"])
        want = trig.get("state", "DONE")
        if not other or not (other.get("state") == want or (want == "DONE" and other.get("state") == "CLOSED")):
            continue
        why = "trigger fired: task %s reached %s" % (trig["task"], other["state"])
        K._to(t, "PROPOSED", {"ev": "trigger_fired", "time": C.now()}, why)
        t.update(blocked_on=[], next="revive: %s; draft what is left of: %s" % (why, t.get("question")))
        K.save(t)
        C.append_jsonl(C.p("triggers_fired.jsonl"), {"time": C.now(), "task": t["id"], "trigger": trig})


# ---------------- diagnosed errors -> calib_case ----------------
def src_failures(s, seen):
    out = C.git("grep", "-n", "-E", "^#+ *FL[0-9]+", "HEAD", "--", "bs_optimizer/**FAILURES*.md", "bs_optimizer/*FAILURES*.md", check=False)
    done = s.setdefault("fl_done", [])
    for l in out.split("\n"):
        m = re.match(r"^HEAD:([^:]+):(\d+):#+ *(FL\d+)\b(.*)$", l)
        if not m or m.group(3) in done:
            continue
        fl, rest = m.group(3), m.group(4)
        done.append(fl)
        if s.get("fl_baseline_set") is None:
            continue                      # FL entries present at the first scan are history, not new diagnoses
        src = "calib:%s" % fl
        if src in seen:
            continue
        _enq(Q.make("coordinator", "calib_case", task="NONE", source=src,
                    fields={"item": fl, "target": "bs_optimizer/audit_calibration/cases/%s.md" % fl},
                    read=["bs_optimizer/audit_calibration/**", m.group(1)],
                    write=["bs_optimizer/audit_calibration/cases/%s.md" % fl, "held/calib_keys/%s.key" % fl]))
        roles = sorted(set(r for r in C.ROLES if re.search(r"\b%s\b" % r, rest, re.I)))
        os.makedirs(C.p("calib_pending"), exist_ok=True)
        for r in roles:
            with open(C.p("calib_pending", r), "a") as fh:
                fh.write("%s\n" % fl)
            C.owner_item("recalib", "role %s: recalibration owed for %s" % (r, fl), "recalib:%s:%s" % (r, fl))
    s["fl_baseline_set"] = True


# ---------------- unregistered owner chats (D28b) ----------------
def registered_sessions():
    reg = set((C.read_json(C.p("sessions.json"), {}) or {}).get("sessions", []))
    try:
        import swarmd
        for r in C.ROLES:
            sid = swarmd.expert_of(r)[0]
            if sid:
                reg.add(sid)
    except Exception:  # noqa: BLE001
        pass
    for e in C.read_jsonl(C.p("jobs.jsonl")):
        if e.get("session_id"):
            reg.add(e["session_id"])
    try:                    # owner-start sessions and coordinator chats (SW/owner/coordinators.txt) are registered
        import owner
        reg |= owner.owner_sessions()
    except Exception:  # noqa: BLE001
        pass
    return reg


NULL_REDIR = re.compile(r"(\d*|&)>>?\s*(/dev/null\b|&\d+|&-)")   # as guard.py: 2>/dev/null, 2>&1, &>/dev/null write nothing


def _swarm_path(v):
    """A tool call's file path (a field) resolves inside the repo's bs_optimizer/ or the swarm directory."""
    if not isinstance(v, str) or not v.startswith("/"):
        return False
    rp = os.path.realpath(v)
    return any(rp == b or rp.startswith(b + "/") for b in (os.path.realpath(C.bso()), os.path.realpath(C.sw())))


def src_unregistered(s, seen):
    """Changes to swarm paths by chats the swarm does not know (2026-12-13, owner: "no more string searches"; the Bash
    command parser flagged read-only commands such as 'env | grep swarm' and 'swarm status').  Two field checks:
    (1) a Write/Edit/NotebookEdit tool call (tool name field) whose file_path resolves under bs_optimizer/ or SW, in a
        transcript of an unregistered session;
    (2) a commit touching bs_optimizer/ (git's changed-path list) with none of the trailers Swarm-Job, Swarm-Role, or
        Swarm-Chat naming a registered session (git's trailer fields).  Shell commands are not parsed: a shell write by
        an unregistered chat is seen only when it is committed."""
    reg = registered_sessions()
    flagged = s.setdefault("d28b", [])
    cut = C.now() - 86400
    for f in glob.glob(os.path.join(C.projects(), "*", "*.jsonl")):
        sid = os.path.basename(f)[:-6]
        if sid in reg or sid in flagged:
            continue
        try:
            if os.path.getmtime(f) < cut:
                continue
        except OSError:
            continue
        hit = None
        for e in C.read_jsonl(f):
            msg = e.get("message") if isinstance(e, dict) else None
            cont = msg.get("content") if isinstance(msg, dict) else None
            for c in cont if isinstance(cont, list) else []:
                if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") in ("Write", "Edit", "NotebookEdit"):
                    inp = c.get("input") or {}
                    v = inp.get("file_path") or inp.get("notebook_path")
                    if _swarm_path(v):
                        hit = "%s %s" % (c["name"], v)
            if hit:
                break
        if hit:
            flagged.append(sid)
            C.owner_item("d28b", "unregistered chat %s wrote a swarm path: %s" % (sid[:8], hit[:160]), sid)
    head = C.git("rev-parse", "HEAD", check=False).strip()
    base = s.get("d28b_head")
    if not base:
        s["d28b_head"] = head            # first run: history before it is not checked
        return
    if not head or head == base:
        return
    fmt = "%H%x1f%(trailers:key=Swarm-Job,valueonly,separator=%x2C)%x1f%(trailers:key=Swarm-Role,valueonly,separator=%x2C)" \
          "%x1f%(trailers:key=Swarm-Chat,valueonly,separator=%x2C)%x1f%s"
    for l in C.git("log", "--format=" + fmt, "%s..%s" % (base, head), "--", "bs_optimizer", check=False).split("\n"):
        parts = l.split("\x1f")
        if len(parts) != 5:
            continue
        h, job, role, chat, subj = parts
        chats = [x.strip() for x in chat.split(",") if x.strip()]
        if job.strip() or role.strip() or any(c in reg for c in chats):
            continue
        C.owner_item("d28b", "commit %s changed bs_optimizer/ with no swarm trailer (Swarm-Job, Swarm-Role or a registered "
                     "Swarm-Chat): %s" % (h[:10], subj[:120]), "commit:" + h)
    s["d28b_head"] = head


# ---------------- propose_next (r3 §2d.6) ----------------
def role_has_work(role, seen_all):
    for st in ("pending", "running"):
        if Q.jobs(role, st):
            return True
    for f in debt_files(role):
        try:
            for l in open(f, encoding="utf-8", errors="replace"):
                m = DEBT_RE.match(l.strip())
                if m and not OWNER_ONLY_DEBT.match(m.group(2)):
                    return True
        except OSError:
            pass
    return False


def role_inputs(role):
    """What a role's propose_next reads: its expert's files, its own and its proposal directory, and the knowledge
    index (a new result is indexed there)."""
    sd = os.path.basename(C.bso())
    out = ["%s/%s/" % (sd, role), "%s/%s/" % (sd, PROPOSE_DIR.get(role, role)), "%s/knowledge/INDEX.md" % sd,
           C.DESIGN_FILE]
    try:
        import experts
        out += experts.role_files(role)
    except Exception:  # noqa: BLE001
        pass
    return out


def changed_since(t0, role=None):
    """A qualifying change since t0: a commit other than generated records to what the role reads (role_inputs; any
    bs_optimizer/ file when no role is given), a new owner prompt, a fired TRIGGER.  2026-12-14: with any bs_optimizer/
    commit counting, the code role answered NOTHING 28 times (the swarm commits every few minutes)."""
    scope = role_inputs(role) if role else ["bs_optimizer"]
    log = C.git("log", "--since=@%d" % int(t0), "--name-only", "--format=@@%ct", "--", *scope, check=False)
    for blk in log.split("@@")[1:]:
        ls = blk.split("\n")
        files = [x for x in ls[1:] if x.strip()]
        if int(ls[0].strip() or 0) > t0 and any(f not in Q.GENERATED for f in files):
            return True
    if any(e.get("time", 0) > t0 for e in C.read_jsonl(C.p("owner", "OWNER_LOG.jsonl"))):
        return True
    if any(e.get("time", 0) > t0 for e in C.read_jsonl(C.p("triggers_fired.jsonl"))):
        return True
    return False


def open_items(role):
    st = C.read_json(os.path.join(C.bso(), "STATUS.json"), {}) or {}
    ids = []
    for e in st.get("directions", []) if isinstance(st.get("directions"), list) else []:
        if not isinstance(e, dict) or e.get("status") in ("closed", "done"):
            continue
        if role in str(e.get("next", "")).lower() or (role == "active" and e.get("status") in ("on_hold_inconclusive", "proposed")):
            ids.append(e.get("id"))
    return ", ".join(x for x in ids if x)[:600] or "none"


def src_propose(s, seen):
    if os.path.exists(C.p("PAUSE")):
        return
    ps = s.setdefault("propose", {})
    for role in C.ROLES:
        if role == "coordinator":       # the coordinator chat proposes in conversation (owner 2026-12-13)
            continue
        if any(j["kind"] == "propose_next" for st in ("pending", "running") for j in Q.jobs(role, st)):
            continue
        if role_has_work(role, seen):
            continue
        last = ps.get(role)
        if last and last.get("nothing") and not changed_since(last["start"], role):
            continue
        fn = "bs_optimizer/%s/%s_propose-next_%s.md" % (PROPOSE_DIR[role], time.strftime("%Y-%m-%d_%H%M", time.localtime(C.now())), role)
        j = Q.make(role, "propose_next", source="propose_next:%s:%d" % (role, int(C.now())),
                   fields={"items": open_items(role)}, write=[fn])
        if _enq(j):
            ps[role] = {"job": j["id"], "start": C.now(), "nothing": False}


def add_design_row(change, tid, fpath, job):
    """A 'DS-new' proposal: code appends a candidate row to the design ledger and commits it (owner 2026-12-14)."""
    fp = os.path.join(C.repo(), C.DESIGN_FILE)
    try:
        txt = open(fp, encoding="utf-8").read()
    except OSError:
        C.alarm("sources", "DS-new from %s but %s is missing" % (job["id"], C.DESIGN_FILE))
        return None
    n = max([int(x[3:]) for x in C.design_ids()] or [0]) + 1
    row = "| DS-%d | %s | candidate | %s | %s (%s) |\n" % (n, change.replace("|", "/")[:300], tid, fpath, job["id"])
    with open(fp, "a", encoding="utf-8") as f:
        f.write(("" if txt.endswith("\n") else "\n") + row)
    import runrec
    r = runrec.commit([C.DESIGN_FILE], "design ledger: DS-%d candidate from %s" % (n, job["id"]))
    if r is not True:
        C.alarm("sources", "design ledger commit failed for DS-%d: %s" % (n, r))
    return "DS-%d" % n


def on_end(job, text):
    """Called by the dispatcher after a job ended ok (propose_next outcome; index_row description; a record task's draft)."""
    if job["kind"] == "propose_next":
        s = state()
        ps = s.setdefault("propose", {})
        lines = [l for l in (text or "").strip().split("\n") if l.strip()]
        rec = ps.get(job["role"]) or {"start": job["created"]}
        if len(lines) == 1 and lines[0].startswith("NOTHING:"):
            rec.update({"nothing": True, "job": job["id"]})
        else:
            rec.update({"nothing": False, "job": job["id"]})
            import forms as F
            for l in lines:
                m = F.PROPOSE_RE.match(l)
                if not m:
                    continue
                kind, tid, what, fpath = m.groups()
                if tid == "new":
                    tid = "P%s%s" % (time.strftime("%m%d%H%M", time.localtime(C.now())), job["role"][:2])
                ds = re.match(r"^(DS-\d+|DS-new):\s*(.*)$", what)
                if ds and ds.group(1) == "DS-new":
                    ds_id = add_design_row(ds.group(2), tid, fpath, job)
                else:
                    ds_id = ds.group(1) if ds else None
                try:
                    import tasks as K
                    if kind in ("task", "contract"):
                        t = K.load(tid) or K.new(tid)
                        if ds_id and not t.get("design"):
                            t["design"], t["design_depth"] = ds_id, 0
                        K.save(t)
                except ImportError:
                    pass
                nk = "draft" if kind in ("task", "contract") else "followup"
                f = {"target": fpath, "quote": what[:500]} if nk == "draft" else {"item": tid, "why": "proposed: " + what[:200], "target": fpath}
                _enq(Q.make(job["role"], nk, task=tid, source="propose_next:%s" % job["id"], fields=f, write=[fpath]))
        ps[job["role"]] = rec
        save_state(s)
    elif job["kind"] == "index_row":
        C.append_jsonl(C.p("index_rows.jsonl"), {"time": C.now(), "role": job["role"], "file": job["fields"]["item"],
                                                  "desc": (text or "").strip().split("\n")[0][:200], "job": job["id"]})


SOURCES = [src_after_run, src_debt, src_inbox, src_owner, src_triggers, src_failures, src_unregistered, src_propose]


def cycle():
    C.ensure_dirs()
    s = state()
    seen = open_sources()
    for fn in SOURCES:
        try:
            fn(s, seen)
        except Exception as e:  # noqa: BLE001
            C.alarm("sources", "%s: %r" % (fn.__name__, e))
        seen = open_sources()
    save_state(s)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "--once":
        cycle()
        sys.exit(0)
    if a[0] == "--selftest":
        sys.exit(subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_sources.py")]))
    print("sources.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
