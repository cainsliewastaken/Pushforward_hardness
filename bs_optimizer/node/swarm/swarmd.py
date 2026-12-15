#!/usr/bin/env python3
"""Dispatcher (SPEC_r2 §2b; r3 §1, §2d.6-2d.7, §2k).  No model in it.  One process (tmux `swarmd`, login05, CPU only).

Every cycle (CYCLE_S, default 30 s): heartbeat; reap ended jobs (end state, post-job diff + revert, validation, commit
with Swarm-Job/Swarm-Role trailers, routing of outbound items as jobs, cost into jobs.jsonl); job sources (sources.py
if present); expert freshness -> update jobs; select runnable jobs (deps, not_before, expert fresh + calibrated + not
updating, SW/PAUSE, SW/PRIORITY then age, all-or-nothing write locks, FIFO so an old job is not starved) and launch:
  forks:   SWARM_JOB=<id> SWARM_ROLE=<role> claude --resume <expert> --fork-session -p --permission-mode auto
           --output-format json "<text>"     (env for the child only; CUDA_VISIBLE_DEVICES= YDEV=cpu; setsid)
  updates: claude --resume <expert> -p --output-format json "<text>"   (expert lock exclusive: no fork of it runs)
  scripted kinds (jobq.SCRIPTED_KINDS) run as code and are never forked (r3 §2k.2).
Paid-credit / overage prompts are never answered: such a job ends usage_limit.

Usage: swarmd.py --help | --once | --loop | --selftest | --status
Env (tests): SWARM_SW, SWARM_REPO, SWARM_CLAUDE, SWARM_PROJECTS, SWARM_STARTED_S (default 5), SWARM_HOST.
"""
import fcntl
import hashlib
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402
import forms as F  # noqa: E402

# Experts read the compact forms (owner 2026-12-04, QN7); compact_check.py proves every full-text line is carried, and a
# compact file whose FROM md5 no longer matches its full file is debt (swdebt COMPACT-stale) until rebuilt.
RULEFILES_ALL = ["bs_optimizer/compact/CHARTER.compact.md", "bs_optimizer/compact/SWARM_SETUP.compact.md",
                 "bs_optimizer/compact/AUDIT_RUBRIC.compact.md", "bs_optimizer/node/FORMAT.md",
                 "bs_optimizer/node/FORMAT_DEBT.md", "bs_optimizer/compact/WORKER_GUIDE.compact.md",
                 "bs_optimizer/DESIGN_LEDGER.md"]     # owner 2026-12-14: every expert reads the design ledger
RULEFILES_EXTRA = {"theory": ["best_step/BEST_STEP.md", "bs_optimizer/theory/"],
                   "active": ["best_step/BEST_STEP.md", "bs_optimizer/theory/"]}
UPDATE_DENY = re.compile(r"(^|/)audit_calibration/|KEY|calib_keys|(^|/)CASES\.md$|(^|/)LOG\.md$|calib.*result", re.I)
# 2026-12-13: a pause runs no fork at all (revise and fact were forks allowed through a pause); scripted record kinds only
PAUSE_OK_KINDS = {"records", "auditlog_sync", "runs_rows", "smoke_record", "roster", "index_structure", "update_notice", "sign", "debt_run"}
ROUTE = {"request": ("followup", None), "followup": ("followup", None), "contradicts": ("followup", "theory"),
         "owed": ("fact", "knowledge"), "owner_question": (None, None)}
SCRIPTS = {}   # kind -> fn(job) -> (state, message); filled by records.py / calib.py / swarm_run.py when present
_children = {}


def rulefiles(role):
    """The compact form where it exists, else the full rule file."""
    out = []
    for f in RULEFILES_ALL:
        if f.endswith(".compact.md") and not os.path.exists(os.path.join(C.repo(), f)):
            f = f.replace("/compact/", "/").replace(".compact.md", ".md")
        out.append(f)
    return out + RULEFILES_EXTRA.get(role, [])


# ---------------- ROSTER (read) and dispatcher-owned roster state ----------------
def roster():
    return C.read_json(os.path.join(C.bso(), "active/gates/ROSTER.json"), {}) or {}


def rstate():
    return C.read_json(C.p("roster_state.json"), {}) or {}


def set_rstate(expert, **kv):
    s = rstate()
    s.setdefault(expert, {}).update(kv)
    C.write_json(C.p("roster_state.json"), s)


def expert_of(role):
    """(session id, calibrated?, ack commit) for a role, from ROSTER.json (schema-checked) + SW/roster_state.json."""
    r = roster()
    if role == "coordinator":           # the coordinator is the owner's chat: never forked (owner 2026-12-13)
        return None, False, None
    if role == "coordinator":
        e = r.get("coordinator_expert") or {}
        sid = e.get("session") if isinstance(e, dict) else e
        status = e.get("status", "") if isinstance(e, dict) else ""
        m = re.search(r"UPDATE \d+ at ([0-9a-f]{7,})", str(e.get("updates", ""))) if isinstance(e, dict) else None
        ack0 = m.group(1) if m else None
    else:
        e = (r.get("roles") or {}).get(role) or {}
        sid, status, ack0 = e.get("expert_session"), str(e.get("expert_status", "")), e.get("rules_at")
    if not sid or not re.match(r"^[0-9a-f-]{36}$", str(sid)):
        return None, False, None
    if sid in C.banned_experts():
        return None, False, None
    st = rstate().get(sid, {})
    calib = st.get("calib") if "calib" in st else status.startswith("PASS")   # QN5 default: old sign-offs accepted
    return sid, bool(calib), st.get("ack") or ack0


def _rule_scope(f, rfs):
    """A rule file entry ending in '/' covers only the .md files directly in that folder (theory/THEORY.md),
    never its subfolders (theory/history/, theory/inbox/): experts read the current files, not the archive."""
    for r in rfs:
        if r.endswith("/"):
            rest = f[len(r):] if f.startswith(r) else None
            if rest and "/" not in rest and rest.endswith(".md"):
                return True
        elif f == r:
            return True
    return False


def stale_files(role, ack):
    """Changed RULEFILES since ack, minus the deny list (and FAILURES*.md while a calib case for the role is pending).
    Folder entries count only their top-level .md files (see _rule_scope)."""
    rfs = rulefiles(role)
    if not ack:
        out = []
        for r in rfs:
            if r.endswith("/"):
                d = os.path.join(C.repo(), r)
                out += sorted(r + n for n in (os.listdir(d) if os.path.isdir(d) else []) if _rule_scope(r + n, rfs))
            elif os.path.exists(os.path.join(C.repo(), r)):
                out.append(r)
        return [f for f in out if not UPDATE_DENY.search(f)]
    out = C.git("log", "--name-only", "--format=", "%s..HEAD" % ack, "--", *rfs, check=False)
    fs = sorted(set(l.strip() for l in out.split("\n") if l.strip() and _rule_scope(l.strip(), rfs)))
    pend = os.path.exists(C.p("calib_pending", role))
    return [f for f in fs if not UPDATE_DENY.search(f) and not (pend and re.search(r"FAILURES[^/]*\.md$", f))
            and os.path.exists(os.path.join(C.repo(), f))]


# ---------------- locks ----------------
def _lockpath(path):
    return C.p("locks", hashlib.sha1(path.encode()).hexdigest())


def take_locks(job):
    """All-or-nothing: sorted write paths, O_EXCL; a lock is stale only if its job is no longer running."""
    got = []
    for w in sorted(set(job["write"])):
        lp = _lockpath(w)
        for _ in range(2):
            try:
                fd = os.open(lp, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                with os.fdopen(fd, "w") as f:
                    json.dump(dict(C.me(), job=job["id"], path=w), f)
                got.append(lp)
                break
            except FileExistsError:
                rec = C.read_json(lp, {}) or {}
                if rec.get("job") and Q.find(rec["job"])[1] != "running" and rec["job"] != job["id"]:
                    os.unlink(lp)          # stale: its job ended
                    continue
                for g in got:
                    os.unlink(g)
                return False
    return True


def release_locks(job):
    for w in set(job["write"]):
        lp = _lockpath(w)
        rec = C.read_json(lp, {}) or {}
        if rec.get("job") == job["id"]:
            os.unlink(lp)


# ---------------- identity ----------------
_lockfd = None


def acquire_identity():
    global _lockfd
    C.ensure_dirs()
    _lockfd = open(C.p("swarmd.lock"), "a")
    try:
        fcntl.flock(_lockfd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        C.alarm("swarmd", "second dispatcher refused: SW/swarmd.lock is held")
        return False
    hb = C.read_json(C.p("heartbeat"), {}) or {}
    # same host: the flock above already decides (a killed dispatcher releases it); another host: a fresh heartbeat
    # from there means a live dispatcher we cannot see, so refuse
    if hb and hb.get("host") and hb.get("host") != C.host() and C.now() - hb.get("time", 0) < 3 * C.limits()["CYCLE_S"]:
        C.alarm("swarmd", "second dispatcher refused: heartbeat %.0f s old from %s" % (C.now() - hb["time"], hb.get("host")))
        return False
    C.write_json(C.p("swarmd.pid"), C.me())
    return True


def heartbeat(n):
    C.write_json(C.p("heartbeat"), {"time": C.now(), "cycle": n, "host": C.host(), "pid": os.getpid()})


def stale_line():
    hb = C.read_json(C.p("heartbeat"), None)
    if not hb:
        return "DISPATCHER STALE never started"
    age = C.now() - hb.get("time", 0)
    return "DISPATCHER STALE %.0f s" % age if age > 3 * C.limits()["CYCLE_S"] else None


# ---------------- launch ----------------
def dirty_snapshot(job):
    """Porcelain state + bytes of dirty bs_optimizer files before a job (so a revert restores the pre-job state)."""
    por = C.git("status", "--porcelain", "-uall", "--", "bs_optimizer", check=False)
    snap = {}
    d = C.p("out", job["id"] + ".snap")
    for l in por.split("\n"):
        if len(l) > 3:
            f = l[3:].split(" -> ")[-1]
            fp = os.path.join(C.repo(), f)
            if os.path.isfile(fp):
                h = C.md5_file(fp)
                snap[f] = h
                dst = os.path.join(d, h)
                if not os.path.exists(dst):
                    os.makedirs(d, exist_ok=True)
                    shutil.copy2(fp, dst)
    return snap


def committed_since(f, t0):
    """True if a commit after t0 touched f (then HEAD, not a job-start copy, is its right state)."""
    ct = C.git("log", "-1", "--format=%ct", "--", f, check=False).strip()
    return ct.isdigit() and int(ct) > t0


def cleaned_by_code(f, t0):
    """True if code (clean_orphans / swarm retire) reset f after t0 and f is still in that state: a running job's
    end must neither count it as the job's write nor put the job-start copy back (2026-12-14)."""
    fp = os.path.join(C.repo(), f)
    cur = C.md5_file(fp) if os.path.isfile(fp) else None
    for e in reversed(C.read_jsonl(C.p("cleaned.jsonl"))):
        if e.get("path") == f and e.get("time", 0) > t0:
            return e.get("md5") == cur
    return False


def clean_orphans(job, running_write):
    """2026-12-13: a dirty write path that no running job writes is an orphan (a reverted or refused job's leftover,
    or an old session's): it is copied to SW/quarantine/orphan-<job>/ and restored to HEAD (an untracked file is
    removed), so the job can launch instead of being held for ever.  Returns the paths cleaned."""
    rp = [w for w in job["write"] if w.startswith("bs_optimizer/")]
    if not rp:
        return []
    por = C.git("status", "--porcelain", "-uall", "--", *rp, check=False)
    done = []
    for l in por.split("\n"):
        if len(l) <= 3:
            continue
        st, f = l[:2], l[3:].split(" -> ")[-1]
        if any(f == w or (w.endswith("/") and f.startswith(w)) for w in running_write):
            continue
        fp = os.path.join(C.repo(), f)
        q = C.p("quarantine", "orphan-" + job["id"])
        os.makedirs(q, exist_ok=True)
        if os.path.isfile(fp):
            shutil.copy2(fp, os.path.join(q, f.replace("/", "__")))
        if st == "??":
            os.unlink(fp)
        else:
            C.git("checkout", "--", f, check=False)
        C.append_jsonl(C.p("cleaned.jsonl"), {"time": C.now(), "path": f, "by": job["id"],
                                               "md5": C.md5_file(fp) if os.path.isfile(fp) else None})
        done.append(f)
    if done:
        C.alarm("swarmd", "orphan dirty paths of %s cleaned (copies in quarantine/orphan-%s): %s" % (job["id"], job["id"], done[:5]))
    return done


def waits_for_active_note(job, running):
    """A non-active job writing a gate note of task T waits while a running or pending job writes T's active note:
    note_lint reads the active note at HEAD, and 14 audits on 2026-12-14 were held for 'the task's active note is not
    committed'; two more (A1.u2, Tb.u1.u1) when active's audit was still pending at their launch and committed after
    they ended."""
    if job["role"] == "active":
        return False
    busy = set(w for r in running for w in r.get("write", []))
    for m in job.get("_members", [job]):
        for w in m.get("write", []):
            g = re.match(r"^(bs_optimizer/active/gates/notes/)(.+)_[a-z]+\.md$", w)
            if g and "%s%s_active.md" % (g.group(1), g.group(2)) in busy:
                return True
    return False


def release_held_dirty():
    """Held 'write path dirty' jobs go back to pending once no running job writes their dirty paths (the launch loop
    then cleans the orphans).  Jobs created before the owner banned the old experts are not released: they were made
    for those experts' work and wait for the owner (2026-12-13)."""
    ban = (C.read_json(C.p("experts_banned.json"), {}) or {}).get("time") or 0
    running = [w for r in Q.jobs(None, "running") for w in r.get("write", [])]
    for j in Q.jobs(None, "held"):
        if (j.get("result") or {}).get("reason") != "write path dirty" or j.get("created", 0) <= ban:
            continue
        rp = [w for w in j["write"] if w.startswith("bs_optimizer/")]
        if any(w == r or w.startswith(r) or r.startswith(w) for w in rp for r in running if r.endswith("/") or w.endswith("/")) or \
                any(w in running for w in rp):
            continue
        Q.move(j, "held", "pending", "released: its dirty paths have no running writer; cleaned at launch")


def write_paths_clean(job):
    rp = [w for w in job["write"] if w.startswith("bs_optimizer/")]
    if not rp:
        return True
    return C.git("status", "--porcelain", "--", *rp, check=False).strip() == ""


def launch(job, cmd, extra_env):
    out = C.p("out", job["id"])
    env = dict(os.environ)
    env.update(extra_env)
    env.update({"CUDA_VISIBLE_DEVICES": "", "YDEV": "cpu"})
    sh = 'exec_cmd() { "$@"; }; exec_cmd %s > %s.json 2> %s.err < /dev/null; echo $? > %s.rc' % (
        " ".join(_q(a) for a in cmd), _q(out), _q(out), _q(out))
    pr = subprocess.Popen(["bash", "-c", sh, "swarmjob-" + job["id"]], cwd=C.repo(), env=env, start_new_session=True,
                          stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _children[job["id"]] = pr
    rec = {"host": C.host(), "pid": pr.pid, "start_time": C.proc_start(pr.pid), "job": job["id"], "t0": C.now()}
    C.write_json(out + ".pid", rec)
    return rec


def _q(s):
    return "'" + str(s).replace("'", "'\\''") + "'"


def start_job(job, kind_cmd):
    """pending -> running; snapshot; launch. STARTED is logged by confirm_starts at a later cycle (no wait here)."""
    members = job.pop("_members", None) or [job]
    if not Q.move(job, "pending", "running", "launch"):
        return False
    try:
        os.unlink(C.p("out", job["id"] + ".pid"))   # a .pid only of this attempt: none at restart = never launched
    except OSError:
        pass
    batch = [m for m in members if m["id"] != job["id"] and Q.move(m, "pending", "running", "batch %s" % job["id"])]
    if batch:
        C.write_json(C.p("batches", job["id"] + ".json"), {"leader": job["id"], "members": [job["id"]] + [m["id"] for m in batch]})
        text = "BATCH of %d items of kind %s. Answer each item under its own line '### <item id>' exactly, in order.\n\n" % (
            len(batch) + 1, job["kind"]) + "\n\n".join("### %s\n%s" % (m["id"], m["text"]) for m in [job] + batch)
    else:
        text = job["text"]
    job["_snap"] = dirty_snapshot(job)
    C.write_json(C.p("out", job["id"] + ".snapidx"), {"snap": job["_snap"], "t0": C.now(), "head": C.head()})
    # make-expert: the new session; a calib_review names a candidate but forks the coordinator expert
    sid = (job["fields"].get("candidate") if job["kind"] in ("expert_init", "calib_answer") else None) or kind_cmd["expert"]
    out = C.p("out", job["id"])
    if job["kind"] == "expert_init" and prior_success(job, sid):
        # 2026-12-13: the first live start's expert_init runs succeeded but were requeued as usage_limit (the 'credit'
        # false match); a rerun cannot reuse --session-id <candidate>.  Its complete output is reaped as it stands.
        open(out + ".reused", "w").write(sid + "\n")
        Q.log({"ev": "REUSED_PRIOR", "id": job["id"], "role": job["role"], "expert": sid})
        return True
    for ext in (".json", ".err", ".rc", ".reused"):                  # a retry: the last attempt's files move aside, so
        if os.path.exists(out + ext):                                 # its .rc never marks the new attempt done
            os.replace(out + ext, out + ".prev" + ext)
    env = {"SWARM_JOB": job["id"], "SWARM_ROLE": job["role"]}
    if job["kind"] in ("expert_init", "update"):
        # 2026-12-14: the theory and active experts were auto-compacted 15 and 16 times (each near 390k tokens, after
        # full re-reads of THEORY.md), so every fork since started from a summary, not the calibrated expert.  The
        # expert's own session never compacts; one that grows too large is rebuilt (expert_rebuild).
        env["DISABLE_AUTO_COMPACT"] = "1"
    if job["kind"] == "expert_init":
        cmd = [C.claude_bin(), "-p", "--session-id", sid, "--permission-mode", "auto", "--output-format", "json", job["text"]]
    elif job["kind"] == "update":
        cmd = [C.claude_bin(), "--resume", sid, "-p", "--output-format", "json", job["text"]]
    else:
        # 2026-12-13: forks inherit the expert's "frozen expert: UPDATE jobs only" context; 4 of 171 follow-up forks
        # refused their job as that expert.  Each fork is told what it is.
        note = ("You are a dispatcher fork of the %s expert, started for job %s. You are not the frozen expert itself, "
                "so its 'UPDATE jobs only' rule does not apply to you: do this job.\n\n" % (job["role"], job["id"]))
        cmd = [C.claude_bin(), "--resume", sid, "--fork-session", "-p", "--permission-mode", "auto", "--output-format",
               "json", note + text]
    if job["kind"] in ("expert_init", "calib_answer") and job["fields"].get("candidate") and job["fields"].get("model"):
        cmd[1:1] = ["--model", job["fields"]["model"]]
    rec = launch(job, cmd, env)
    # 2026-12-14 (owner: speed): the start check no longer blocks the cycle. It slept SWARM_STARTED_S (5 s) after every
    # launch, so a cycle launching 30 jobs stalled 2.5 min (DISPATCHER STALE all day); confirm_starts() checks at the
    # next cycle, before any reap
    _starting[job["id"]] = {"t": C.now(), "role": job["role"], "pid": rec["pid"], "expert": sid}
    return True


_starting = {}


def confirm_starts(force=False):
    """STARTED / FAILED_START for launches at least SWARM_STARTED_S old (all of them with force: before a reap)."""
    wait = float(os.environ.get("SWARM_STARTED_S", "5"))
    for jid, s in list(_starting.items()):
        if not force and C.now() - s["t"] < wait:
            continue
        ch = _children.get(jid)
        ok = (ch is not None and ch.poll() is None) or os.path.exists(C.p("out", jid + ".rc"))
        Q.log({"ev": "STARTED" if ok else "FAILED_START", "id": jid, "role": s["role"], "pid": s["pid"], "expert": s["expert"]})
        if not ok:
            C.alarm("swarmd", "D26 failed start of %s" % jid)
        _starting.pop(jid)


# ---------------- end of a job ----------------
def usage_limited(txt):
    t = txt.lower()
    return any(pat in t for pat in C.limits()["USAGE_LIMIT_PATTERNS"])


def job_usage_limited(rc, raw, err, res):
    """A usage limit, judged only on a job that did not succeed.  A successful result's JSON always carries key names
    such as credential_expires_at and fallback_credit, so the raw JSON is never scanned when it parses: only stderr
    and the result text are (2026-12-13: every expert_init that succeeded was requeued as usage_limit on 'credit')."""
    if isinstance(res, dict):
        if rc == 0 and not res.get("is_error") and res.get("subtype") == "success":
            return False
        if res.get("api_error_status") == 429:
            return True
        return usage_limited(err + "\n" + str(res.get("subtype", "")) + " " + str(res.get("result", "")))
    return usage_limited(raw + "\n" + err)


def note_ended(job):
    """Record a finished job's write set: a job still running then does not own those files."""
    ws = list(job.get("write") or [])
    for m in batch_of(job) or []:
        ws += list(m.get("write") or [])
    C.append_jsonl(C.p("ended_writes.jsonl"), {"time": C.now(), "id": job["id"], "write": sorted(set(ws))})


def keep_notes_appended(job):
    """Gate notes are append-only (note_lint).  Forks rewrote a whole note with Write despite the prompt (2026-12-14:
    MCOS, BENCH.f1, LSORD audits held on 'earlier lines changed').  Restore the committed lines unchanged and append
    what the fork wrote after the longest common prefix, so the history stays and the new section is kept."""
    for w in job.get("write") or []:
        if "/gates/notes/" not in w or not w.endswith(".md"):
            continue
        fp = os.path.join(C.repo(), w)
        head = C.git("show", "HEAD:" + w, check=False)
        if not head or not os.path.isfile(fp):
            continue
        cur = io.open(fp, encoding="utf-8", errors="replace").read()
        if cur.startswith(head) or cur.startswith(head.rstrip("\n")):
            continue
        hl, cl = head.rstrip("\n").split("\n"), cur.split("\n")
        k = 0
        while k < min(len(hl), len(cl)) and hl[k] == cl[k]:
            k += 1
        tail = [l for l in cl[k:]]
        new = "\n".join(hl) + "\n\n" + "\n".join(tail).lstrip("\n")
        if not new.endswith("\n"):
            new += "\n"
        io.open(fp, "w", encoding="utf-8").write(new)
        C.append_jsonl(C.p("notes_reappended.jsonl"), {"time": C.now(), "job": job["id"], "note": w,
                                                       "head_lines": len(hl), "kept_from": k, "appended": len(tail)})


def _log_cleaned(job, f):
    """2026-12-14: a revert made at a job's end is code's reset: later-ending jobs that started before it must neither
    count it as their write nor put their job-start copy back. Unlogged, one stray write to theory/inbox/q1.r1.u3.md
    was reverted and restored in turn and held six jobs that never touched it."""
    fp = os.path.join(C.repo(), f)
    C.append_jsonl(C.p("cleaned.jsonl"), {"time": C.now(), "path": f, "by": job["id"],
                                           "md5": C.md5_file(fp) if os.path.isfile(fp) else None})


_REDIR = re.compile(r"(?:>>?|\btee(?:\s+-a)?|\bsed\s+-i\S*(?:\s+'[^']*'|\s+\"[^\"]*\"|\s+\S+)?)\s*([^\s;|&<>()]+)")


def transcript_writes(job, res, t0):
    """Repo paths the job's own fork wrote, from its transcript after t0 (Edit/Write/NotebookEdit file_path; Bash
    redirections, tee, sed -i). None when the transcript is not found (then the tree diff alone decides)."""
    sid = (res or {}).get("session_id") if isinstance(res, dict) else None
    tp = None
    for d in (os.listdir(C.projects()) if sid and os.path.isdir(C.projects()) else []):
        cand = os.path.join(C.projects(), d, sid + ".jsonl")
        if os.path.exists(cand):
            tp = cand
    if not tp:
        return None
    import calendar
    repo = C.repo().rstrip("/") + "/"
    out = set()

    def norm(p):
        p = p.strip("'\"")
        if "bs_optimizer/" in p:
            return "bs_optimizer/" + p.split("bs_optimizer/", 1)[1]
        if p.startswith(repo):
            return p[len(repo):]
        if not p.startswith("/") and not p.startswith("$"):
            return "bs_optimizer/" + p.lstrip("./")      # forks work from the repo's bs_optimizer/ directory
        return None
    for e in C.read_jsonl(tp):
        ts = e.get("timestamp")
        try:      # login nodes run python 3.6: no fromisoformat; claude writes UTC 'YYYY-MM-DDTHH:MM:SS.mmmZ'
            tt = calendar.timegm(time.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")) + 1 if ts and ts.endswith("Z") else None
        except ValueError:
            tt = None
        if tt is None or tt < t0:
            continue                                  # copied expert history and untimed lines are not this job's
        cont = (e.get("message") or {}).get("content")
        if e.get("type") != "assistant" or not isinstance(cont, list):
            continue
        for c in cont:
            if not isinstance(c, dict) or c.get("type") != "tool_use":
                continue
            inp = c.get("input") or {}
            if c.get("name") in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
                p = norm(inp.get("file_path") or inp.get("notebook_path") or "")
                if p:
                    out.add(p)
            elif c.get("name") == "Bash":
                for m in _REDIR.finditer(inp.get("command", "")):
                    p = norm(m.group(1))
                    if p and os.path.isfile(repo + p):       # heuristic: only existing files ('a > b' in code is not a path)
                        out.add(p)
    return out


def own_violations(job, res, viol, t0):
    """Split a tree diff's violations into the job's own and others' (2026-12-14). A path counts as the job's when its
    transcript wrote it, or when there is no transcript; a write outside the job's set that its transcript shows but the
    tree no longer does (reverted at another job's end) is also the job's."""
    tw = transcript_writes(job, res, t0)
    if tw is None:
        return list(viol), []
    allowed = set(job["write"])

    def ok_path(f):
        return any(f == w or (w.endswith("/") and f.startswith(w)) for w in allowed)
    own = [v for v in viol if v in tw or v.startswith("SW/")]
    own += sorted(p for p in tw if p.startswith("bs_optimizer/") and not ok_path(p) and p not in own)
    return own, [v for v in viol if v not in own]


def post_job_diff(job, others_write):
    """Changes outside the job's write set (and other running jobs' write sets) since the job started: reverted."""
    idx = C.read_json(C.p("out", job["id"] + ".snapidx"), {}) or {}
    pidrec = C.read_json(C.p("out", job["id"] + ".pid"), {}) or {}
    snap, t0 = idx.get("snap", {}), idx.get("t0") or pidrec.get("t0") or job["created"]
    # jobs that ended while this one ran: their writes may still be in the tree (a held job's), and are theirs, not
    # this job's (2026-12-14: closed audits held for a theory audit's note)
    ended = [w for e in C.read_jsonl(C.p("ended_writes.jsonl")) if e.get("time", 0) > t0 and e.get("id") != job["id"]
             for w in e.get("write", [])]
    allowed = set(job["write"]) | set(others_write) | set(ended)
    viol = []

    def ok_path(f):
        return any(f == w or (w.endswith("/") and f.startswith(w)) for w in allowed)
    por = C.git("status", "--porcelain", "-uall", "--", "bs_optimizer", check=False)
    for l in por.split("\n"):
        if len(l) <= 3:
            continue
        st, f = l[:2], l[3:].split(" -> ")[-1]
        fp = os.path.join(C.repo(), f)
        cur = C.md5_file(fp) if os.path.isfile(fp) else None
        if f in snap and snap[f] == cur:
            continue          # unchanged since the job started (another chat's earlier edit)
        if cleaned_by_code(f, t0):
            continue          # code reset it during the job (orphan cleanup, retire)
        if f not in snap and cur and os.path.getmtime(fp) <= t0:
            continue          # not touched since the job started
        if ok_path(f):
            continue
        viol.append(f)
        q = C.p("quarantine", job["id"])
        os.makedirs(q, exist_ok=True)
        if cur:
            shutil.copy2(fp, os.path.join(q, f.replace("/", "__")))
        if f in snap and not committed_since(f, t0):
            shutil.copy2(C.p("out", job["id"] + ".snap", snap[f]), fp)
        elif f in snap:
            C.git("checkout", "--", f, check=False)      # committed since the job started: HEAD is right
        elif st == "??":
            os.unlink(fp)
        else:
            C.git("checkout", "--", f, check=False)
        _log_cleaned(job, f)
    # tracked files that were dirty before and are now clean (job reverted another chat's edit): restore
    for f, h in snap.items():
        fp = os.path.join(C.repo(), f)
        if not ok_path(f) and (not os.path.isfile(fp) or C.md5_file(fp) != h) and f not in viol and not committed_since(f, t0) and not cleaned_by_code(f, t0):
            viol.append(f)
            shutil.copy2(C.p("out", job["id"] + ".snap", h), fp)
            _log_cleaned(job, f)
    # held/ is scratch outside the repo; it is no longer walked after each job (2026-12-13)
    od = C.p("owner")
    for n in os.listdir(od) if os.path.isdir(od) else []:
        if n not in ("QUEUE.jsonl",) and os.path.getmtime(os.path.join(od, n)) > t0 and n not in _owner_written_by_code():
            viol.append("SW/owner/" + n)
    return viol


def _owner_written_by_code():
    return {"QUEUE.jsonl", "OWNER_LOG.jsonl", "used.jsonl", "sessions.json", "yes.jsonl",   # yes.jsonl: swarm answer / yes
            "QUEUE.lock", "QUEUE.jsonl.tmp"}                                                 # the queue lock and rewrite (2026-12-14)


def read_result(job):
    out = C.p("out", job["id"])
    raw = io.open(out + ".json", encoding="utf-8", errors="replace").read() if os.path.exists(out + ".json") else ""
    err = io.open(out + ".err", encoding="utf-8", errors="replace").read() if os.path.exists(out + ".err") else ""
    rc = None
    if os.path.exists(out + ".rc"):
        try:
            rc = int(open(out + ".rc").read().strip() or "-1")
        except ValueError:
            rc = -1
    res = None
    try:
        res = json.loads(raw) if raw.strip() else None
    except ValueError:
        res = None
    return rc, raw, err, res


def prior_success(job, sid):
    """The job's last output is a complete, successful run of session sid."""
    rc, raw, err, res = read_result(job)
    return rc == 0 and isinstance(res, dict) and res.get("subtype") == "success" and not res.get("is_error") \
        and res.get("session_id") == sid


def run_cost(res):
    """This run's cost.  `claude -p --resume` reports total_cost_usd and modelUsage for the whole session, the parent
    expert's history included (2026-12-13: three one-call forks of one expert each reported $13.05; 227 jobs reported
    $2078 against about $117 of their own).  `usage` is this run's tokens, so the run's share of the session total is
    taken by token weight: input 1, cache read 0.1, 5-min cache write 1.25, 1-h cache write 2, output 5.  The price
    per token cancels."""
    tot = res.get("total_cost_usd")
    mus = list((res.get("modelUsage") or {}).values())
    u = res.get("usage") or {}
    if tot is None or len(mus) != 1:
        return tot
    cc = u.get("cache_creation") or {}
    m = mus[0]
    wj = (u.get("input_tokens", 0) + 0.1 * u.get("cache_read_input_tokens", 0) + 1.25 * cc.get("ephemeral_5m_input_tokens", 0)
          + 2 * cc.get("ephemeral_1h_input_tokens", 0) + 5 * u.get("output_tokens", 0))
    ws = (m.get("inputTokens", 0) + 0.1 * m.get("cacheReadInputTokens", 0) + 1.25 * m.get("cacheCreationEphemeral5mInputTokens", 0)
          + 2 * m.get("cacheCreationEphemeral1hInputTokens", 0) + 5 * m.get("outputTokens", 0))
    return round(tot * min(1.0, wj / ws), 6) if ws > 0 else tot


def cost_of(res):
    if not isinstance(res, dict):
        return {}
    u = res.get("usage") or {}
    c = {"cost_usd": run_cost(res), "session_cost_usd": res.get("total_cost_usd"), "session_id": res.get("session_id")}
    for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
        if k in u:
            c[k] = u[k]
    return {k: v for k, v in c.items() if v is not None}


def check_first_fork(job):
    """Item 16(h), verified at cutover (owner 2026-12-07): after the first fork under M5 a hook must have seen its
    SWARM_JOB.  If not, the cutover stops: MODE back to M4 (no forks), alarm, owner item."""
    if mode() != "M5" or job["kind"] in Q.SCRIPTED_KINDS:
        return True
    hv = C.read_json(C.p("hooks_verified.json"), {}) or {}
    if hv.get("M5"):
        return True
    if C.hook_was_seen("job", job["id"]):
        hv["M5"] = {"job": job["id"], "time": C.now()}
        C.write_json(C.p("hooks_verified.json"), hv)
        return True
    open(C.p("MODE"), "w").write("M4\n")
    C.alarm("swarmd", "hooks did not see the swarm env: no hook record for the first M5 fork %s; cutover stopped, MODE back to M4" % job["id"])
    C.owner_item("hooks_blind", "hooks did not see the swarm env (first M5 fork %s); MODE back to M4, forks stopped" % job["id"], "hooks_blind:M5")
    return False


def finish(job, state, reason, cost=None, problems=None):
    """Move a running job to its end state, with retries (r1 §2b.6) and loud terminal failures."""
    lim = C.limits()
    release_locks(job)
    res = {"state": state, "reason": reason[:500], "cost": cost or {}, "problems": (problems or [])[:20], "end": C.now()}
    ev_extra = dict(cost or {})
    if state == "ok":
        Q.move(job, "running", "done", reason, result=res)
    elif state == "usage_limit":
        # owner 2026-12-14: "make usage-limit pauses wait for my explicit resume". A usage limit pauses the swarm
        # (SW/PAUSE) and all forks (usage_pause.json with no end time) until `swarm resume`; nothing retries on a timer
        # (until then a timed one-hour pause re-launched every pending job each hour and resumed by itself at 10:21)
        first = not usage_paused()
        C.write_json(C.p("usage_pause.json"), {"until_resume": True, "time": C.now(), "job": job["id"], "reason": reason[:200]})
        if not os.path.exists(C.p("PAUSE")):
            C.write_json(C.p("PAUSE"), {"time": C.now(), "words": "usage limit (%s); waits for the owner's swarm resume" % reason[:120],
                                        "by": "swarmd", "job": job["id"]})
        Q.move(job, "running", "pending", "usage_limit")
        if first:
            C.owner_item("usage_limit", "usage limit hit by %s: the swarm is paused until you run swarm resume" % job["id"], "usage_limit")
            C.alarm("swarmd", "usage limit (%s): swarm paused until the owner's resume" % job["id"])
    elif state in ("error", "timeout", "bad_form"):
        n = job["attempts"] + 1
        cap = lim["RETRIES_BAD_FORM"] if state == "bad_form" else lim["RETRIES_ERROR"]
        _restore_writes(job)          # before a retry (or a terminal end) the write paths go back to HEAD
        if n <= cap:
            f = dict(job["fields"])
            f["retry"] = ("%s: %s" % (state, "; ".join(problems or [reason])))[:600]
            Q.move(job, "running", "pending", "retry %d %s" % (n, state),
                   update={"attempts": n, "fields": f, "text": Q.render(job["kind"], f)})
        else:
            dest = "held" if state == "bad_form" else "failed"
            Q.move(job, "running", dest, state, result=res)
            C.owner_item("job_" + dest, "JOB %s %s after %d attempts: %s" % (job["id"], state.upper(), n, reason[:160]), job["id"])
            with io.open(C.p("debt_jobs.txt"), "a", encoding="utf-8") as fh:
                fh.write("DEBT %s: JOB-%s | %s: %s | SW/queue/%s/%s/%s.json\n" % (job["role"], job["id"], state, reason[:200],
                                                                                job["role"], dest, job["id"]))
    Q.log(dict({"ev": "end", "id": job["id"], "role": job["role"], "kind": job["kind"], "task": job["task"],
                "state": state, "reason": reason[:300]}, **ev_extra))


def check_update_ack(job, res_text):
    """The reply counts only if the expert's transcript shows, after the update prompt, one Read per file it was told to
    Read (files sent as a diff need none; an old job without the 'reads' field Reads every file)."""
    sid = job["fields"]["expert"]
    files = (job["fields"]["reads"] if "reads" in job["fields"] else job["fields"]["files"]).split()
    tp = None
    for d in os.listdir(C.projects()) if os.path.isdir(C.projects()) else []:
        cand = os.path.join(C.projects(), d, sid + ".jsonl")
        if os.path.exists(cand):
            tp = cand
    if not tp:
        return ["expert transcript %s.jsonl not found" % sid], None
    seen_prompt, reads, size, compacted = False, set(), None, 0
    for e in C.read_jsonl(tp):
        if e.get("type") == "system" and e.get("subtype") == "compact_boundary":
            compacted += 1
        msg = e.get("message") or {}
        cont = msg.get("content")
        if e.get("type") == "user" and isinstance(cont, str) and cont.startswith("UPDATE to "):
            seen_prompt, reads = True, set()
        if e.get("type") == "user" and isinstance(cont, list):
            for c in cont:
                if isinstance(c, dict) and c.get("type") == "text" and c.get("text", "").startswith("UPDATE to "):
                    seen_prompt, reads = True, set()
        if seen_prompt and e.get("type") == "assistant" and isinstance(cont, list):
            for c in cont:
                if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "Read":
                    fp = (c.get("input") or {}).get("file_path", "")
                    for f in files:
                        if fp.endswith(f):
                            reads.add(f)
        u = msg.get("usage") if isinstance(msg, dict) else None
        if u:
            size = sum(u.get(k, 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    if not seen_prompt:
        return ["update prompt not in the expert transcript"], size
    if compacted:
        set_rstate(sid, compactions=compacted)
    miss = [f for f in files if f not in reads]
    return (["no Read of %s after the update prompt" % miss] if miss else []), size


def batch_of(job):
    b = C.read_json(C.p("batches", job["id"] + ".json"), None)
    if not b:
        return None
    return [Q.find(m)[2] for m in b["members"][1:] if Q.find(m)[1] == "running"]


def split_batch(text, ids):
    parts, cur = {}, None
    for line in (text or "").split("\n"):
        m = re.match(r"^### (\S+)\s*$", line)
        if m and m.group(1) in ids:
            cur = m.group(1)
            parts[cur] = []
            continue
        if cur:
            parts[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in parts.items()}


def reap(job, others_write):
    check_first_fork(job)
    note_ended(job)
    mem = batch_of(job)
    if mem:
        return reap_batch(job, mem, others_write)
    rc, raw, err, res = read_result(job)
    cost = cost_of(res)
    if os.path.exists(C.p("out", job["id"] + ".reused")):     # its cost was recorded at the first end
        cost = {"session_id": cost.get("session_id"), "reused_prior_run": True}
    text = res.get("result", "") if isinstance(res, dict) else ""
    if job_usage_limited(rc, raw, err, res):
        post_job_diff(job, others_write)
        return finish(job, "usage_limit", "usage limit: " + (err or text)[-200:], cost)
    viol = post_job_diff(job, others_write)
    if isinstance(res, dict):
        pidrec = C.read_json(C.p("out", job["id"] + ".pid"), {}) or {}
        idx = C.read_json(C.p("out", job["id"] + ".snapidx"), {}) or {}
        viol, stray = own_violations(job, res, viol, idx.get("t0") or pidrec.get("t0") or job["created"])
        if stray:
            C.alarm("swarmd", "job %s ended with writes its transcript does not show: %s (reverted, not held)" % (job["id"], stray[:5]))
    if rc is None:
        return finish(job, "error", "died with no exit code", cost)
    if rc != 0 or not isinstance(res, dict) or res.get("is_error"):
        if rc not in (0, None) and not raw.strip() and not err.strip():
            C.write_json(C.p("usage_pause.json"), {"until": C.now() + C.limits()["CYCLE_S"], "job": job["id"],
                                                    "reason": "unrecognised exit %s with empty output" % rc})
            C.alarm("swarmd", "job %s exit %s with empty output: account paused one cycle" % (job["id"], rc))
        return finish(job, "error", "exit %s: %s" % (rc, (err or raw)[-300:]), cost)
    if viol:
        C.alarm("swarmd", "job %s wrote outside its write set: %s (reverted)" % (job["id"], viol[:5]))
        return finish(job, "bad_form", "wrote outside its write set: %s" % viol[:5], cost, ["write outside set: %s" % v for v in viol])
    keep_notes_appended(job)
    probs = F.validate(job, text)
    size = None
    if job["kind"] == "expert_init" and not probs:
        import experts
        probs = experts.check_init(job)
    if job["kind"] == "update" and not probs:
        probs, size = check_update_ack(job, text)
    if probs:
        _restore_writes(job)
        return finish(job, "bad_form", "form: " + "; ".join(probs)[:300], cost, probs)
    if job["kind"] == "calib_review":
        import experts
        st, why = experts.review_done(job, text)
        return finish(job, st, why, cost)
    if job["kind"] == "update":
        set_rstate(job["fields"]["expert"], ack=job["fields"]["head"], ack_time=C.now(), context_tokens=size)
        C.append_jsonl(C.p("expert_size.jsonl"), {"time": C.now(), "expert": job["fields"]["expert"], "role": job["role"],
                                                  "tokens": size, "head": job["fields"]["head"]})
        return finish(job, "ok", "UPDATED", cost)
    c = commit_job(job)
    if c is not True:
        _restore_writes(job)
        return finish(job, "bad_form", "commit refused: " + c, cost, [c])
    route(job, text)
    import runrec
    if job["kind"] in runrec.RECORD_KINDS:
        # 2026-12-13 (owner: misses and unexplained differences become new tasks; debt read from variables): the
        # record block's fields are written as a record, and each miss / contradiction / uncovered difference opens a task.
        runrec.commit(runrec.apply(job, text), "records: %s %s (swarm job %s)" % (job["kind"], job["fields"].get("run") or job["fields"].get("item") or job.get("task"), job["id"]))
    try:
        import sources
        sources.on_end(job, text)
    except ImportError:
        pass
    return finish(job, "ok", "ok", cost)


def reap_batch(lead, mem, others_write):
    """A batch: one fork, one job per item for the state machine (r3 §2k.3)."""
    allj = [lead] + mem
    union = dict(lead, write=sorted(set(w for j in allj for w in j["write"])))
    rc, raw, err, res = read_result(lead)
    cost = cost_of(res)
    text = res.get("result", "") if isinstance(res, dict) else ""
    os.unlink(C.p("batches", lead["id"] + ".json"))
    if job_usage_limited(rc, raw, err, res):
        post_job_diff(union, others_write)
        for j in allj:
            finish(j, "usage_limit", "usage limit (batch %s)" % lead["id"], cost if j is lead else {"batch": lead["id"]})
        return
    viol = post_job_diff(union, others_write)
    if rc != 0 or not isinstance(res, dict) or res.get("is_error") or viol:
        why = "wrote outside its write set: %s" % viol[:5] if viol else "exit %s: %s" % (rc, (err or raw)[-200:])
        for j in allj:
            finish(j, "bad_form" if viol else "error", why + " (batch %s)" % lead["id"], cost if j is lead else {"batch": lead["id"]})
        return
    parts = split_batch(text, [j["id"] for j in allj])
    for j in allj:
        c = cost if j is lead else {"batch": lead["id"]}
        if j["id"] not in parts:
            _restore_writes(j)
            finish(j, "bad_form", "batch reply has no '### %s' section" % j["id"], c, ["missing batch section"])
            continue
        keep_notes_appended(j)
        probs = F.validate(j, parts[j["id"]])
        if probs:
            _restore_writes(j)
            finish(j, "bad_form", "form: " + "; ".join(probs)[:300], c, probs)
            continue
        ok = commit_job(j)
        if ok is not True:
            _restore_writes(j)
            finish(j, "bad_form", "commit refused: " + ok, c, [ok])
            continue
        route(j, parts[j["id"]])
        try:
            import sources
            sources.on_end(j, parts[j["id"]])
        except ImportError:
            pass
        finish(j, "ok", "ok (batch %s)" % lead["id"], c)


def _restore_writes(job):
    for w in job["write"]:
        if w.startswith("bs_optimizer/"):
            st = C.git("status", "--porcelain", "--", w, check=False)
            if st.startswith("??"):
                q = C.p("quarantine", job["id"])
                os.makedirs(q, exist_ok=True)
                fp = os.path.join(C.repo(), w)
                if os.path.isfile(fp) or (os.path.isdir(fp) and st.strip() == "?? " + w.rstrip("/") + "/"):
                    # a folder counts only when all of it is untracked (a fact job's own facts/new/<id>/, 2026-12-14)
                    shutil.move(fp.rstrip("/"), os.path.join(q, w.rstrip("/").replace("/", "__")))
            elif st.strip():
                C.git("checkout", "--", w, check=False)


def commit_job(job):
    paths = [w for w in job["write"] if w.startswith("bs_optimizer/")]
    changed = [w for w in paths if C.git("status", "--porcelain", "--", w, check=False).strip()]
    if not changed:
        return True
    if any(w.startswith("bs_optimizer/CHARTER.md") for w in changed) and any("audit_calibration/" in w for w in changed):
        return "CHARTER.md and audit_calibration/ in one commit (A29)"
    lock = os.path.join(C.repo(), ".git", "index.lock")
    if os.path.exists(lock) and C.now() - os.path.getmtime(lock) > 600:
        C.alarm("swarmd", "stale .git/index.lock (%.0f s old; a killed git?): commits wait until it is removed by hand" % (C.now() - os.path.getmtime(lock)))
    env = dict(os.environ, COMMIT_OWN_REPO=C.repo(), COMMIT_OWN_TRIES=os.environ.get("COMMIT_OWN_TRIES", "3"),
               COMMIT_OWN_TRAILERS="Swarm-Job: %s\nSwarm-Role: %s" % (job["id"], job["role"]))
    msg = "bs_optimizer: %s %s %s (swarm job %s)" % (job["role"], job["kind"], job["task"], job["id"])
    co = os.path.join(C.bso(), "node/commit_own.sh")
    r = subprocess.run(["bash", co, msg] + changed, env=env, cwd=C.repo(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode:
        return "commit_own exit %d: %s" % (r.returncode, r.stdout.decode(errors="replace")[-200:])
    Q.log({"ev": "commit", "id": job["id"], "commit": C.head(), "paths": changed})
    return True


def route(job, text):
    items, _ = F.outbound(text)
    for it in items:
        kind, default_role = ROUTE[it["kind"]]
        if kind is None:
            C.owner_item("owner_question", "%s (from %s): %s" % (it.get("task", job["task"]), job["id"], it["text"][:300]), job["id"] + it["text"][:40])
            continue
        role = it.get("role") or default_role or job["role"]
        if kind == "fact" and role != "knowledge":   # 2026-12-14: an 'owed' item for the coordinator became a knowledge
            kind = "followup"                         # fact template with its text dropped; it is a request to that role
        if role not in C.ROLES:
            C.alarm("swarmd", "outbound item with unknown role %r from %s" % (role, job["id"]))
            continue
        task = it.get("task") or job["task"]
        f = {"item": it.get("item", it["kind"]), "why": it["kind"], "target": it.get("target", "-"), "quote": it["text"][:2000]}
        if kind == "fact":
            f = {"item": it.get("item", it["kind"]), "target": it.get("target", "bs_optimizer/knowledge/"), "note": "-", "quote": it["text"][:2000]}
            Q.TEMPLATES  # fact template has no quote: keep text out (form needs SRC lines anyway)
            f.pop("quote")
        nj = Q.make(role, kind, task=task if re.match(r"^[A-Za-z0-9.+-]+$", task) else "NONE", source="outbound:%s" % job["id"],
                    fields=f, write=[it["target"]] if it.get("target", "-") not in ("-", None) else [], parent=job["id"])
        ok, why = Q.enqueue(nj)
        if not ok:
            C.alarm("swarmd", "routing of %s item from %s refused: %s" % (it["kind"], job["id"], why))


# ---------------- selection ----------------
def paused():
    return (C.read_json(C.p("PAUSE"), None) or {"time": None}) if os.path.exists(C.p("PAUSE")) else None


def usage_paused():
    u = C.read_json(C.p("usage_pause.json"), None)
    return bool(u and (u.get("until_resume") or C.now() < u.get("until", 0)))


def priority_key(job):
    pr = C.read_json(C.p("PRIORITY"), []) or []
    for i, x in enumerate(pr):
        if x in (job["task"], job["id"]):
            return (0, i, job["created"])
    return (1, 0, job["created"])


def deps_done(job):
    for d in job["deps"]:
        _, st, j = Q.find(d)
        if st != "done" or (j.get("result") or {}).get("state") != "ok":
            return False
    return True


UPDATE_DIFF_MAX = 40000      # bytes of diff per update prompt; a larger change is read in full
UPDATE_DIFF_FRAC = 0.5       # a file whose diff is over half its size is read in full


def update_body(ack, files):
    """2026-12-14 (hindsight check: ~220 updates re-read THEORY.md in full, 227 KB, for 385 added lines in 50 commits):
    a file the expert already holds (present at its ack commit) is sent as the git diff since the ack; a new file, or
    one whose diff is large, is Read in full.  Returns (body text, files to Read)."""
    reads, diffs, total = [], [], 0
    for f in files:
        held = bool(ack) and C.git("cat-file", "-t", "%s:%s" % (ack, f), check=False).strip() == "blob"
        d = C.git("diff", "--no-color", "-U3", ack, "HEAD", "--", f, check=False) if held else ""
        try:
            size = os.path.getsize(os.path.join(C.repo(), f))
        except OSError:
            size = 0
        if not held or not d.strip() or len(d) > UPDATE_DIFF_FRAC * max(size, 1) or total + len(d) > UPDATE_DIFF_MAX:
            reads.append(f)
        else:
            diffs.append(d.rstrip("\n"))
            total += len(d)
    body = ""
    if reads:
        body += "Read these files in full (one Read each): %s. " % " ".join(reads)
    if diffs:
        body += ("These files you already hold changed; apply this diff (from your last update %s to now) to what you "
                 "know of them, no Read needed:\n```diff\n%s\n```\n" % (ack[:8], "\n".join(diffs)))
    return body, reads


UPDATE_LAZY = True          # an update waits until a fork of the role is pending (ensure_updates)
REBUILD_GROWTH = 120000     # tokens an expert may grow past its size when made
REBUILD_ABS = 330000        # and never past this (auto-compaction fired at 367k-439k)
REBUILD_GAP = 6 * 3600      # at most one automatic rebuild per role in this time


def count_compactions(sid):
    n = 0
    for d in os.listdir(C.projects()) if os.path.isdir(C.projects()) else []:
        tp = os.path.join(C.projects(), d, sid + ".jsonl")
        if os.path.exists(tp):
            with io.open(tp, encoding="utf-8", errors="replace") as f:
                n += sum(1 for l in f if '"compact_boundary"' in l)
    return n


def rebuild_reason(role, sid):
    """Why the role's expert should be rebuilt, or None.  Owner 2026-12-14 ("sounds good" to rebuilding an expert from
    the current files once it passes a size limit): a fork re-reads the whole expert context as cache reads (about half
    a job's cost), and an expert that was auto-compacted is no longer the calibrated one."""
    st = rstate().get(sid, {})
    if "compactions" not in st:                    # scanned once per expert; later counts come from update transcripts
        st["compactions"] = count_compactions(sid)
        set_rstate(sid, compactions=st["compactions"])
    if st["compactions"]:
        return "its session was auto-compacted %d times" % st["compactions"]
    made = (roster().get("roles") or {}).get(role, {}).get("context_tokens") or 0
    cur = st.get("context_tokens") or 0
    lim = min(REBUILD_ABS, made + REBUILD_GROWTH) if made else REBUILD_ABS
    if cur > lim:
        return "context %d tokens, over the limit %d (made at %d)" % (cur, lim, made)
    return None


def expert_rebuild():
    """Queue make-expert for a role whose expert is compacted or too large: at most one build per role at a time and
    one automatic build per REBUILD_GAP; the old expert serves until the new one passes calibration."""
    import experts
    building = experts.building_roles()
    last = {}
    for e in C.read_jsonl(C.p("experts.log")):
        if e.get("auto"):
            last[e.get("role")] = e.get("time", 0)
    for role in C.ROLES:
        sid = expert_of(role)[0]
        if not sid or role in building or C.now() - last.get(role, 0) < REBUILD_GAP:
            continue
        why = rebuild_reason(role, sid)
        if not why:
            continue
        cand = experts.make(role, source="dispatcher:rebuild:%s" % sid[:8])
        C.append_jsonl(C.p("experts.log"), {"time": C.now(), "role": role, "auto": True, "old": sid, "candidate": cand, "why": why})
        C.owner_item("expert_rebuild", "EXPERT REBUILD %s: %s; candidate %s (the old expert serves until it passes)" % (role, why, cand), "rebuild:%s" % sid)


STATUS_GAP = 300


def status_job():
    """2026-12-14 (hindsight check): nothing queued the scripted 'records' job, so STATUS.json was last written on
    12-08 and propose_next read stale open items from it.  One STATUS-only records job when a task changed since the
    last one, at most every STATUS_GAP seconds."""
    if any(j["kind"] == "records" for st in ("pending", "running") for j in Q.jobs("coordinator", st)):
        return
    last = (C.read_json(C.p("status_job.json"), {}) or {}).get("time", 0)
    if C.now() - last < STATUS_GAP:
        return
    import glob
    newest = max([os.path.getmtime(f) for f in glob.glob(C.p("tasks", "*.json"))] or [0])
    if newest <= last:
        return
    j = Q.make("coordinator", "records", source="dispatcher:status:%d" % int(C.now()), fields={"item": "status"},
               write=["bs_optimizer/STATUS.json"])
    if Q.enqueue(j)[0]:
        C.write_json(C.p("status_job.json"), {"time": C.now(), "job": j["id"]})


def ensure_updates():
    """A stale expert gets one update job (union file list); no fork of it launches meanwhile."""
    for role in C.ROLES:
        sid, calib, ack = expert_of(role)
        if not sid:
            continue
        fs = stale_files(role, ack)
        if not fs:
            continue
        upd = [j for s in ("pending", "running") for j in Q.jobs(role, s) if j["kind"] == "update"]
        # 2026-12-14 (THEORY.md was committed 50 times, each a re-read by two experts): an update is made only when a
        # fork of the role waits, so the commits in between are folded into one diff
        if UPDATE_LAZY and not upd and not any(j["kind"] != "update" and j["kind"] not in Q.SCRIPTED_KINDS for j in Q.jobs(role, "pending")):
            continue
        hd = C.head()
        if upd:
            j = upd[0]
            if j in Q.jobs(role, "pending") and (j["fields"]["head"] != hd or j["fields"]["files"] != " ".join(fs)):
                if Q.move(j, "pending", "failed", "superseded by a newer update", result={"state": "superseded"}):
                    pass
                else:
                    continue
            else:
                continue
        body, reads = update_body(ack, fs)
        j = Q.make(role, "update", source="rulefile:%s" % hd, fields={"head": hd, "files": " ".join(fs), "expert": sid,
                                                                       "body": body, "reads": " ".join(reads)})
        Q.enqueue(j)


def mode():
    """SW/MODE: M4 = live for scripted (and housekeeping-by-code) jobs only, no forks; M5 = all jobs (r3 §4)."""
    try:
        return open(C.p("MODE")).read().strip() or "M4"
    except OSError:
        return "M4"


def runnable(cands):
    """Select jobs to launch this cycle (FIFO with reservation so an older blocked job is not starved)."""
    out, reserved, groups = [], set(), {}
    pz = paused()
    # 2026-12-14 (parallel facts): code appends INDEX.md / ASSETS.md when a fact job ends, so a fact job never runs
    # beside a job that edits those files (locks are exact paths and would not see knowledge/ vs facts/new/<id>/).
    # A shared-file job that waits for facts stops new facts launching, so it is not starved.
    rn = Q.jobs(None, "running")
    facts_on, shared_on, hold_facts = any(Q.new_fact(j) for j in rn), any(Q.edits_shared(j) for j in rn), False
    for job in sorted(cands, key=priority_key):
        sid, calib, ack = expert_of(job["role"])
        if job["not_before"] > C.now() or not deps_done(job):
            continue
        if Q.new_fact(job) and (shared_on or hold_facts):
            continue
        if Q.edits_shared(job) and facts_on:
            hold_facts = True
            continue
        if pz and job["kind"] not in PAUSE_OK_KINDS and job["kind"] != "update":
            continue
        if job["kind"] in Q.SCRIPTED_KINDS:
            if set(job["write"]) & reserved:
                continue
            out.append((job, None))
            shared_on |= Q.edits_shared(job)
            continue
        if job["kind"] in ("expert_init", "calib_answer") and job["fields"].get("candidate"):
            if usage_paused():
                continue
            out.append((job, job["fields"]["candidate"]))   # making an expert: allowed before the cutover too
            continue
        try:
            import experts as _X
            if job["role"] in _X.pending_roles():
                C.owner_item("experts_wait", "role %s: no fork until the expert question is answered (swarm experts)" % job["role"], "expwait:%s" % job["role"])
                continue
        except ImportError:
            pass
        if mode() != "M5":
            continue                      # M4: no forks until the cutover
        if usage_paused():
            continue
        if not sid:
            C.owner_item("no_expert", "role %s has no expert in ROSTER.json: its jobs wait" % job["role"], job["role"])
            continue
        if not calib and job["kind"] not in ("update", "calib_case", "calib_answer"):
            C.owner_item("no_calib", "role %s expert %s has no calibration PASS: its jobs wait" % (job["role"], sid[:8]), job["role"])
            continue
        running = Q.jobs(job["role"], "running")
        if job["kind"] == "update":
            if any(j["kind"] != "update" for j in running) or any(j["kind"] == "update" for j in running):
                continue        # update waits until no fork of the expert runs (exclusive)
        else:
            if any(j["kind"] == "update" for j in Q.jobs(job["role"], "pending") + running) or stale_files(job["role"], ack):
                continue        # no fork while an update is pending or running, or while the expert is stale
        if set(job["write"]) & reserved:
            continue
        if job["batchable"]:
            groups.setdefault((job["role"], job["kind"]), []).append((job, sid))
            continue
        reserved |= set(job["write"])
        out.append((job, sid))
        facts_on |= Q.new_fact(job)
        shared_on |= Q.edits_shared(job)
    lim = C.limits()
    for (role, kind), g in sorted(groups.items(), key=lambda kv: kv[1][0][0]["created"]):
        g = g[:lim["BATCH_MAX"]]
        waited = C.now() - min(j["created"] for j, _ in g)
        if len(g) >= lim["BATCH_MAX"] or waited >= lim["BATCH_WAIT_CYCLES"] * lim["CYCLE_S"]:
            ws = set(w for j, _ in g for w in j["write"])
            if ws & reserved or (facts_on and any(Q.edits_shared(j) for j, _ in g)):
                continue
            reserved |= ws
            lead = g[0][0]
            lead["_members"] = [j for j, _ in g]
            out.append((lead, g[0][1]))
    return out


def run_script(job):
    fn = SCRIPTS.get(job["kind"])
    if not Q.move(job, "pending", "running", "script"):
        return
    if fn is None:
        return finish(job, "error", "no script registered for scripted kind %s" % job["kind"])
    try:
        state, msg = fn(job)
    except Exception as e:  # loud
        C.alarm("swarmd", "script %s for %s: %r" % (job["kind"], job["id"], e))
        state, msg = "error", repr(e)
    if state == "wait":
        up = {"not_before": C.now() + C.limits()["CYCLE_S"]}
        if job.get("wait_since"):
            up["wait_since"] = job["wait_since"]
        Q.move(job, "running", "pending", "wait: %s" % msg[:200], update=up)
        return
    finish(job, state, msg)


def fork_allowed(job):
    if job["kind"] in Q.SCRIPTED_KINDS:
        C.alarm("swarmd", "refused to fork an expert for scripted kind %s (%s)" % (job["kind"], job["id"]))
        return False
    return True



def auto_cutover():
    """`swarm start` (owner 2026-12-13): M4 -> M5 by itself once one job ended ok and the M4 hook check holds, under the
    owner's start prompt; check_first_fork still sends MODE back to M4 if the first fork is not seen by a hook."""
    a = C.read_json(C.p("auto_m5.json"), None)
    if not a or mode() == "M5":
        return
    if not (C.read_json(C.p("hooks_verified.json"), {}) or {}).get("M4"):
        return
    if not any(e.get("ev") == "end" and e.get("state") == "ok" for e in C.read_jsonl(C.p("jobs.jsonl"))):
        return
    import swarm as S
    msg = S.cutover("M5", int(a["prompt"]))
    os.unlink(C.p("auto_m5.json"))
    Q.log({"ev": "auto_cutover", "prompt": a["prompt"], "msg": msg})


def cycle(n=0):
    C.ensure_dirs()
    heartbeat(n)
    try:
        auto_cutover()
    except Exception as e:  # noqa: BLE001
        C.alarm("swarmd", "auto cutover: %r" % e)
    lim = C.limits()
    confirm_starts()
    running = Q.jobs(None, "running")
    members = set()
    for b in os.listdir(C.p("batches")):
        bm = C.read_json(C.p("batches", b), {}) or {}
        members |= set(bm.get("members", [])[1:])
    for job in running:
        if job["id"] in members:
            continue                      # reaped with its batch leader
        out = C.p("out", job["id"])
        pidrec = C.read_json(out + ".pid", {}) or {}
        done = os.path.exists(out + ".rc")
        ch = _children.get(job["id"])
        dead = (ch is not None and ch.poll() is not None) or (ch is None and not C.alive(pidrec))
        t0 = pidrec.get("t0", job["created"])
        tmo = lim["TIMEOUT_S"].get(job["kind"], lim["TIMEOUT_S"]["default"])
        others = [w for j in running if j["id"] != job["id"] for w in j["write"]]
        if done or dead:
            if job["id"] in _starting:
                confirm_starts(force=True)    # its start line precedes its end line
            if not done and ch is None:
                rc, raw, err, res = read_result(job)
                if isinstance(res, dict) and "result" in res:
                    open(out + ".rc", "w").write("0\n")      # complete output from a dead pid: validated first (CS14)
            _children.pop(job["id"], None)
            reap(job, others)
        elif C.now() - t0 > tmo:
            try:
                os.killpg(pidrec["pid"], signal.SIGKILL)
            except (OSError, KeyError):
                pass
            _children.pop(job["id"], None)
            post_job_diff(job, others)
            finish(job, "timeout", "timeout after %d s" % tmo)
    try:
        import swdebt
        swdebt.write()
    except Exception as e:  # noqa: BLE001
        C.alarm("swarmd", "swdebt: %r" % e)
    try:
        import sources
        sources.cycle()
    except ImportError:
        pass
    try:
        import records
        records.d28()
    except Exception as e:  # noqa: BLE001
        C.alarm("swarmd", "d28 scan: %r" % e)
    try:
        import owner as _O
        _O.sweep_queue()               # owner-queue items whose cause is gone close (2026-12-14)
    except Exception as e:  # noqa: BLE001
        C.alarm("swarmd", "queue sweep: %r" % e)
    try:
        status_job()                   # STATUS.json from the task store (none was queued since 12-08)
    except Exception as e:  # noqa: BLE001
        C.alarm("swarmd", "status job: %r" % e)
    try:
        import runrec
        runrec.summary_job()          # queued SUMMARY.md changes of finished facts: one merge job at a time
    except Exception as e:  # noqa: BLE001
        C.alarm("swarmd", "summary merge job: %r" % e)
    ensure_updates()
    if mode() == "M5" and not paused():
        try:
            expert_rebuild()           # compacted or oversized experts are rebuilt from the current files (2026-12-14)
        except Exception as e:  # noqa: BLE001
            C.alarm("swarmd", "expert rebuild: %r" % e)
    release_held_dirty()
    for job, sid in runnable(Q.jobs(None, "pending")):
        if sid is None:
            run_script(job)
            continue
        if not fork_allowed(job):
            continue
        if not write_paths_clean(job):
            clean_orphans(job, [w for r in Q.jobs(None, "running") for w in r.get("write", [])])
        if not write_paths_clean(job):
            C.alarm("swarmd", "launch of %s refused: a write path differs from HEAD" % job["id"])
            Q.move(job, "pending", "held", "write path differs from HEAD", result={"state": "held", "reason": "write path dirty"})
            continue
        if waits_for_active_note(job, Q.jobs(None, "running") + [j for j in Q.jobs("active", "pending") if j["id"] != job["id"]]):
            continue
        lockjob = dict(job, write=sorted(set(w for m in job.get("_members", [job]) for w in m["write"])))
        if not take_locks(lockjob):
            continue
        start_job(job, {"expert": sid})


def adopt():
    """On restart: adopt a running job only if its pid lives with the same start time and cmdline names the job.
    A batch member is the leader's (2026-12-14: members were failed as 'not adoptable' at each restart, 8 index_row
    jobs that day); a job claimed but never launched goes back to pending, with its batch."""
    batches = {}
    for b in os.listdir(C.p("batches")):
        bm = C.read_json(C.p("batches", b), {}) or {}
        if bm.get("leader"):
            batches[bm["leader"]] = bm.get("members", [])[1:]
    members = set(m for ms in batches.values() for m in ms)
    for job in Q.jobs(None, "running"):
        if job["id"] in members:
            continue
        rec = C.read_json(C.p("out", job["id"] + ".pid"), {}) or {}
        ok = C.alive(rec)
        if ok and rec.get("host") == C.host():
            try:
                ok = job["id"] in open("/proc/%d/cmdline" % rec["pid"]).read()
            except OSError:
                ok = False
        if ok:
            Q.log({"ev": "adopted", "id": job["id"], "pid": rec.get("pid")})
            continue
        if not os.path.exists(C.p("out", job["id"] + ".pid")) and not os.path.exists(C.p("out", job["id"] + ".rc")) \
                and not os.path.exists(C.p("out", job["id"] + ".json")):
            # 2026-12-14: the dispatcher stopped between claiming the job and launching its fork; nothing ran
            Q.move(job, "running", "pending", "never launched: the dispatcher stopped before the fork started")
            for mid in batches.get(job["id"], []):
                _, st, mj = Q.find(mid)
                if st == "running":
                    Q.move(mj, "running", "pending", "never launched: batch %s" % job["id"])
            if job["id"] in batches:
                os.unlink(C.p("batches", job["id"] + ".json"))
            continue
        if not os.path.exists(C.p("out", job["id"] + ".rc")):
            rc, raw, err, res = read_result(job)
            if isinstance(res, dict) and "result" in res:
                open(C.p("out", job["id"] + ".rc"), "w").write("0\n")   # complete output: validated (CS14)
                continue
            finish(job, "error", "not adoptable after restart (pid gone, reused or no output)")


def load_scripts():
    """Register the scripted kinds' code (records.py, calib.py, swarm_run.py) on this module."""
    me = sys.modules[__name__]
    for name in ("records", "calib", "experts", "swarm_run", "pipeline"):
        try:
            mod = __import__(name)
        except ImportError:
            continue
        if hasattr(mod, "register"):
            mod.register(me)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--status":
        print(stale_line() or "DISPATCHER OK")
        for r in C.ROLES:
            print(r, {s: len(Q.jobs(r, s)) for s in Q.STATES})
        return 0
    if argv[0] == "--selftest":
        t = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_swarmd.py")
        return subprocess.call([sys.executable, t])
    if argv[0] in ("--once", "--loop"):
        if not acquire_identity():
            return 3
        load_scripts()
        adopt()
        n = 0
        while True:
            try:
                cycle(n)
            except Exception as e:
                C.alarm("swarmd", "cycle %d crashed: %r" % (n, e))
                return 4
            if argv[0] == "--once":
                return 0
            n += 1
            time.sleep(C.limits()["CYCLE_S"])
    print("swarmd.py: unknown argument %s (see --help)" % argv[0], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
