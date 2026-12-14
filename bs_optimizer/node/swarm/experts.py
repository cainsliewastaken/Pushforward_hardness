#!/usr/bin/env python3
"""Making experts and the start-up expert check (owner 2026-12-07: "every new setup of the swarm should default to
using new experts, but it should first check to see if there are old experts and then ask if they should be used").

make(role, model, prompt_n)   `swarm make-expert <role> [--model M] --prompt n`.  Three jobs, all code-checked:
  expert_init   a FRESH session (`claude -p --session-id <new> [--model M]`, not a fork) reads the role's rule files
                (the compact forms where they exist; UPDATE jobs re-send these when one changes; never calibration
                material or keys) plus the top-level .md files of the role's own directory (knowledge and closed: only
                their index files, ROLE_DIR_ONLY; theory and active: theory/THEORY.md), and replies 'RESTATEMENT: <role> | ...' and
                'READ: <files>'; code checks the form and that the transcript shows a Read of every listed file.
  calib_answer  forks of the NEW session (same model) answer the role's existing calibration cases (keys.tsv rows
                naming the role, ACTIVE only; the grader skips UNCHECKED/DISPUTED/UNSCORED as now), shuffled into
                batches of about 5, one fresh fork per batch (owner 2026-12-08; calib.batches).
  expert_grade  (scripted) grade_calib.py grades the batches' joined answers.  Threshold, owner: "Match current, strict": where the current
                expert has a recorded result on the same cases, the new one must score at least as well and miss no
                case the current one matched; where none exists, it must PASS.  PASS: ROSTER points at the new
                session (model, date, rule-file md5s, context size, calibration score); the old session id moves to
                retired_experts and its session file is kept.  FAIL: ROSTER unchanged, owner-queue line.
startup_check()  called by `swarm dispatcher-start`: no experts at all -> make a fresh one per role, no question; old
                experts -> ONE owner-queue item listing each (age, model, context size, rule-file md5 match,
                calibration) asking reuse or new per role; roles with no expert get a fresh one.  The dispatcher
                launches no fork for an unanswered role.  Answers: `swarm experts --prompt n theory=new closed=reuse`
                and `rest=new` for every unanswered role.  Since 2026-12-13 (owner: "the experts have nothing to do
                with startup") the question is off: existing experts are kept, only missing ones are made;
                SWARM_EXPERTS_ASK=1 restores it.  With it on, the question is posted at every start; never skipped,
                except for a role whose fresh build (MAKE_KINDS jobs) is still pending or running: that role was
                already answered 'new', and asking again would queue a second build (owner 2026-12-13: "Yes, do that"
                to keeping the earlier answer across a dispatcher restart).
Default model: the role's 'model' in ROSTER, else the default (no --model).
Usage: experts.py --help | status
"""
import os
import re
import subprocess
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402

MAKE_KINDS = ("expert_init", "calib_answer", "expert_grade")


def roster_rel():
    return getattr(C, "ROSTER", "active/gates/ROSTER.json")


def roster_path():
    return os.path.join(C.bso(), roster_rel())


def keys_path():
    return os.environ.get("SWARM_KEYS") or os.path.join(C.held(), "calib_keys/script/keys.tsv")


def role_entry(r, role):
    if role == "coordinator":
        e = r.get("coordinator_expert")
        return e if isinstance(e, dict) else {}
    return (r.get("roles") or {}).get(role) or {}


def entry_sid(role, e):
    return e.get("session") if role == "coordinator" else e.get("expert_session")


# Index-first roles (owner 2026-12-07, Anthropic's index-first pattern): the expert reads its role's indexes whole and
# opens records only where an index line points, so only these files of its directory are in its reading list.
ROLE_DIR_ONLY = {"knowledge": ("INDEX.md", "ASSETS.md", "CONVENTIONS.md", "SUMMARY.md"),
                 "closed": ("INDEX.md", "SUMMARY.md")}


def role_files(role):
    """Rule files (compact where they exist; the UPDATE-job list) + the role's own directory's top-level .md files
    (for the index-first roles in ROLE_DIR_ONLY, only their index files)."""
    import swarmd
    out = []
    for f in swarmd.rulefiles(role):
        fp = os.path.join(C.repo(), f)
        if f.endswith("/") and os.path.isdir(fp):
            out += sorted(os.path.join(f, n) for n in os.listdir(fp) if n.endswith(".md"))
        elif os.path.isfile(fp):
            out.append(f)
    sd = os.path.basename(C.bso())
    rd = os.path.join(C.bso(), role)
    if os.path.isdir(rd):
        names = [n for n in os.listdir(rd) if n.endswith(".md")]
        if role in ROLE_DIR_ONLY:
            names = [n for n in ROLE_DIR_ONLY[role] if n in names]
        out += sorted("%s/%s/%s" % (sd, role, n) for n in names)
    seen, res = set(), []
    for f in out:
        if f not in seen and not swarmd.UPDATE_DENY.search(f) and "audit_calibration" not in f and "calib_keys" not in f:
            seen.add(f)
            res.append(f)
    return res


def calib_set(role):
    """(cases, cases files) for a role from keys.tsv: rows naming the role, ACTIVE only."""
    cases = []
    try:
        lines = [l.rstrip("\n").split("\t") for l in open(keys_path(), encoding="utf-8") if l.strip() and not l.startswith("#")]
    except OSError:
        return "", ""
    hdr = lines[0]
    for row in lines[1:]:
        if len(row) < len(hdr):
            continue
        d = dict(zip(hdr, row))
        if role in d.get("roles", "").split(",") and d.get("status") == "ACTIVE" and d["case"] not in cases:
            cases.append(d["case"])
    sd = os.path.basename(C.bso())
    ac = os.path.join(C.bso(), "audit_calibration")
    files = sorted("%s/audit_calibration/%s" % (sd, n) for n in os.listdir(ac) if "blind" in n.lower() and n.endswith(".md")) if os.path.isdir(ac) else []
    return ",".join(cases), " ".join(files)


def transcript(sid):
    for d in os.listdir(C.projects()) if os.path.isdir(C.projects()) else []:
        p = os.path.join(C.projects(), d, sid + ".jsonl")
        if os.path.exists(p):
            return p
    return None


def session_info(sid):
    """(model, context tokens, first timestamp) read from the session file; read-only."""
    tp = transcript(sid) if sid else None
    model, size, first = None, None, None
    for e in C.read_jsonl(tp) if tp else []:
        first = first or e.get("timestamp")
        msg = e.get("message") if isinstance(e.get("message"), dict) else {}
        if msg.get("model"):
            model = msg["model"]
        u = msg.get("usage")
        if u:
            size = sum(u.get(k, 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    return model, size, first


def rule_md5s(role):
    return dict((f, C.md5_file(os.path.join(C.repo(), f))) for f in role_files(role) if os.path.isfile(os.path.join(C.repo(), f)))


def make(role, model=None, source="owner:0"):
    """Queue the three jobs that make and calibrate a fresh expert for `role`.  Returns the candidate session id."""
    r = C.read_json(roster_path(), {}) or {}
    model = model if model is not None else (role_entry(r, role).get("model") or "")
    files = role_files(role)
    if not files:
        C.owner_item("expert_nofiles", "make-expert %s: no rule files found to read; nothing made" % role, "nofiles:%s" % role)
        return None
    cases, cfiles = calib_set(role)
    if not cases:
        C.owner_item("expert_nocases", "make-expert %s: no ACTIVE calibration cases for the role in keys.tsv; nothing made" % role, "nocases:%s" % role)
        return None
    import calib
    sid = str(uuid.uuid4())
    f0 = {"files": " ".join(files), "candidate": sid, "model": model}
    a = Q.make(role, "expert_init", source=source, fields=f0, read=files, write=[])
    bs = [Q.make(role, "calib_answer", source="calib_req:%s" % role, fields={"cases": ",".join(bt), "cases_file": cfiles,
                 "candidate": sid, "model": model}, read=cfiles.split(), write=[], deps=[a["id"]]) for bt in calib.batches(cases)]
    ids = [b["id"] for b in bs]
    c = Q.make(role, "expert_grade", source="calib_req:%s" % role, fields={"item": " ".join(ids), "candidate": sid, "model": model,
               "cases": cases, "init": a["id"]}, write=[], deps=ids)
    for j in [a] + bs + [c]:
        ok, why = Q.enqueue(j)
        if not ok:
            C.alarm("experts", "make-expert %s: job refused: %s" % (role, why))
            return None
    C.append_jsonl(C.p("experts.log"), {"time": C.now(), "role": role, "candidate": sid, "model": model or "default", "jobs": [a["id"]] + ids + [c["id"]]})
    return sid


def grade_lines(text):
    return dict(re.findall(r"^(\S+)\s+(MATCH|MISS|UNPARSED|REVIEW|OFF-ROLE)\b", text, re.M))


def current_result(role, sid, cases):
    """The current expert's latest recorded grade on the same cases: {case: outcome} or None."""
    best = None
    for e in C.read_jsonl(C.p("calib", "results.jsonl")):
        if e.get("expert") == sid and e.get("role") == role and e.get("cases") == cases and e.get("out") and os.path.exists(e["out"]):
            best = e
    return grade_lines(open(best["out"]).read()) if best else None


def grade_job(job):
    """expert_grade: grade the candidate; point ROSTER at it only on a PASS under "Match current, strict"."""
    import calib
    import swarmd
    f = job["fields"]
    role, cand, cases = job["role"], f["candidate"], f["cases"]
    aid = f["item"].split()[0]
    relay, missing = calib.relay_of(f["item"])
    if relay is None:
        return "error", "no calibration answers from %s" % missing
    os.makedirs(C.p("calib"), exist_ok=True)
    rp = C.p("calib", aid + ".relay")
    open(rp, "w").write(relay)
    gr = calib.grader()
    p = subprocess.run(([sys.executable, "-I", gr] if gr.endswith(".py") else [gr]) + [rp, "--role", role, "--cases", cases],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
    out = p.stdout.decode(errors="replace")
    outp = C.p("calib", aid + ".grade.txt")
    open(outp, "w").write(out)
    verdict = {0: "PASS", 1: "FAIL", 2: "REVIEW"}.get(p.returncode, "ERROR")
    new = grade_lines(out)
    r = C.read_json(roster_path(), {}) or {}
    old_sid = entry_sid(role, role_entry(r, role))
    # a banned expert's result is no bar (it was graded by the keyword grader)
    cur = current_result(role, old_sid, cases) if old_sid and old_sid not in C.banned_experts() else None
    nm = sum(1 for v in new.values() if v == "MATCH")
    if cur is not None:
        lost = sorted(k for k, v in cur.items() if v == "MATCH" and new.get(k) != "MATCH")
        ok = nm >= sum(1 for v in cur.values() if v == "MATCH") and not lost
        why = "score %d vs current %d; cases the current expert matched and the new one did not: %s" % (
            nm, sum(1 for v in cur.values() if v == "MATCH"), lost or "none")
    else:
        ok = verdict == "PASS"
        why = "no recorded result of a current expert on these cases: the grader's decision %s" % verdict
    score = "%d/%d" % (nm, len(new))
    if not ok and cur is None and verdict in ("REVIEW", "FAIL") and nm > 0:
        # 2026-12-13 (owner: "Fix calibration first"): misses go to the owner, who accepts or rejects the candidate
        miss = sorted(k for k, v in new.items() if v != "MATCH")
        C.append_jsonl(C.p("calib", "results.jsonl"), {"time": C.now(), "role": role, "expert": cand, "answer_job": f["item"],
                                                        "cases": cases, "verdict": verdict, "out": outp, "candidate": True,
                                                        "decision": "REVIEW_OWNER", "why": "misses: %s" % miss, "model": f.get("model")})
        C.owner_item("expert_review", "CALIBRATION REVIEW %s candidate %s: %d/%d matched; misses %s (grade %s). Accept with "
                     "'swarm expert-accept %s --prompt n' or rebuild" % (role, cand[:8], nm, len(new), miss, outp, role), "exprev:%s" % cand)
        return "ok", "REVIEW: %d misses for the owner" % len(miss)
    C.append_jsonl(C.p("calib", "results.jsonl"), {"time": C.now(), "role": role, "expert": cand, "answer_job": f["item"],
                                                    "cases": cases, "verdict": verdict, "out": outp, "candidate": True,
                                                    "decision": "PASS" if ok else "FAIL", "why": why})
    if not ok:
        C.owner_item("expert_fail", "MAKE-EXPERT %s FAILED (%s): ROSTER unchanged, the current expert stays. %s" % (role, score, why), "expfail:%s" % cand)
        return "ok", "FAIL: " + why
    return promote(job, role, cand, score, why, f.get("model"), cases)


def promote(job, role, cand, score, why, model_f=None, cases=None):
    """Point ROSTER at a candidate that passed; the old session is kept as retired."""
    import swarmd
    r = C.read_json(roster_path(), {}) or {}
    old_sid = entry_sid(role, role_entry(r, role))
    model, size, _ = session_info(cand)
    e = role_entry(r, role)
    if old_sid:
        r.setdefault("retired_experts", []).append({"role": role, "session": old_sid, "retired": C.iso(), "replaced_by": cand})
    new_e = dict(e)
    new_e.update({"model": model_f or model or "default", "made": C.iso(), "rule_md5s": rule_md5s(role),
                  "context_tokens": size, "calib_score": score, "expert_status": "PASS %s (make-expert, %s)" % (score, C.iso()[:10])})
    if role == "coordinator":
        new_e["session"] = cand
        r["coordinator_expert"] = new_e
    else:
        new_e["expert_session"] = cand
        r.setdefault("roles", {})[role] = new_e
    C.write_json(roster_path(), r)
    swarmd.set_rstate(cand, calib=True, ack=C.head(), calib_time=C.now(), calib_cases=cases)
    import records
    c = records.commit([os.path.join(os.path.basename(C.bso()), roster_rel())], job)
    C.owner_item("expert_made", "EXPERT MADE %s: %s (model %s, %s, context %s tokens); old %s kept as retired" % (
        role, cand[:8], new_e["model"], score, size, (old_sid or "none")[:8]), "expmade:%s" % cand)
    return ("ok", "PASS: " + why) if c is True else ("error", "ROSTER commit refused: %s" % c)


# 2026-12-13 (owner: "we need to fix the calibration ... something you can solve without asking me"): the old experts
# passed "with review" -- a reviewer accepted findings present in substance -- but a candidate with no recorded result
# of the current expert was failed by the pattern grader alone.  When every counted non-MATCH item is of the form
# 'verdict right; <finding> absent / not named', one review fork of the coordinator expert decides them; a wrong
# verdict, an over-block or an unparsed answer still fails at once.
REVIEWABLE = re.compile(r"^(\S+)\s+MISS\s+relay line \d+: verdict right;", re.M)
COUNTED_BAD = re.compile(r"^(\S+)\s+(?:MISS|UNPARSED|REVIEW)\s+(?!OFF-ROLE)", re.M)


def reviewable(out):
    """The items to review, or [] when any counted miss is not of the 'verdict right' kind."""
    bad = [m.group(1) for m in COUNTED_BAD.finditer(out)]
    rev = [m.group(1) for m in REVIEWABLE.finditer(out)]
    return rev if bad and sorted(bad) == sorted(rev) else []


def queue_review(job, role, cand, cases, outp, rp, items, nm, total):
    j = Q.make("coordinator", "calib_review", source="calib_req:review-%s" % cand,
               fields={"tested": role, "candidate": cand, "items": " ".join(items), "grade": outp, "relay": rp,
                       "keys": keys_path(), "cases": cases, "matched": nm, "total": total, "grade_job": job["id"],
                       "model": job["fields"].get("model", "")}, read=[], write=[])
    ok, why = Q.enqueue(j)
    if not ok:
        C.alarm("experts", "calibration review for %s %s refused: %s" % (role, cand[:8], why))
        return "error", "review job refused: %s" % why
    C.append_jsonl(C.p("calib", "results.jsonl"), {"time": C.now(), "role": role, "expert": cand, "cases": cases,
                                                    "out": outp, "candidate": True, "decision": "REVIEW",
                                                    "why": "%d items to review" % len(items)})
    return "ok", "REVIEW: %d items queued for the coordinator expert (%s)" % (len(items), j["id"])


def review_done(job, text):
    """The review's ACCEPT/REJECT lines decide: all accepted -> promote; any rejected -> FAIL, ROSTER unchanged."""
    f = job["fields"]
    role, cand, items = f["tested"], f["candidate"], f["items"].split()
    dec = dict((m.group(2), m.group(1)) for m in re.finditer(r"^(ACCEPT|REJECT) (\S+) \|", text, re.M))
    rej = [i for i in items if dec.get(i) != "ACCEPT"]
    score = "%d/%d" % (int(f["matched"]) + len(items) - len(rej), int(f["total"]))
    why = "reviewed %d pattern misses: %d accepted%s" % (len(items), len(items) - len(rej), ", rejected %s" % rej if rej else "")
    C.append_jsonl(C.p("calib", "results.jsonl"), {"time": C.now(), "role": role, "expert": cand, "cases": f["cases"],
                                                    "out": f["grade"], "candidate": True, "decision": "FAIL" if rej else "PASS",
                                                    "why": why, "review_job": job["id"]})
    if rej:
        C.owner_item("expert_fail", "MAKE-EXPERT %s FAILED (%s after review): ROSTER unchanged, the current expert stays. %s"
                     % (role, score, why), "expfail:%s" % cand)
        return "ok", "FAIL: " + why
    return promote(job, role, cand, score + " after review", why, f.get("model"), f["cases"])


def check_init(job):
    """expert_init: the new session's transcript must show a Read of every listed file."""
    files = job["fields"]["files"].split()
    tp = transcript(job["fields"]["candidate"])
    if not tp:
        return ["new expert's transcript %s.jsonl not found" % job["fields"]["candidate"]]
    reads = set()
    for e in C.read_jsonl(tp):
        cont = (e.get("message") or {}).get("content") if isinstance(e.get("message"), dict) else None
        if e.get("type") == "assistant" and isinstance(cont, list):
            for c in cont:
                if isinstance(c, dict) and c.get("type") == "tool_use" and c.get("name") == "Read":
                    fp = (c.get("input") or {}).get("file_path", "")
                    reads |= set(f for f in files if fp.endswith(f))
    miss = [f for f in files if f not in reads]
    return ["no Read of %s in the new expert's transcript" % miss] if miss else []


# ---------------- start-up check ----------------
def qpath():
    return C.p("experts_question.json")


def pending_roles():
    q = C.read_json(qpath(), None)
    if not q:
        return set()
    return set(q.get("roles", [])) - set((q.get("answered") or {}).keys())


def startup_check(prompt_n=0):
    """At every dispatcher start: fresh experts where none exist; one question for roles that have an old one."""
    r = C.read_json(roster_path(), {}) or {}
    building = building_roles()
    old, missing, banned = [], [], []
    for role in [r for r in C.ROLES if r != "coordinator"]:   # the coordinator is the owner's chat (2026-12-13)
        if role in building:
            continue                      # a fresh build is in flight: the earlier answer stands, nothing re-queued
        sid = entry_sid(role, role_entry(r, role))
        if sid and sid in C.banned_experts():
            banned.append(role)           # never forked; a fresh build costs money, so it waits for the owner's make-expert
            continue
        (old if sid else missing).append(role)
    made = []
    for role in missing:
        if make(role, source="owner:%d" % prompt_n):
            made.append(role)
    if old and os.environ.get("SWARM_EXPERTS_ASK") != "1":
        # owner 2026-12-13: "why do the experts need to change? we changed the startup rules. the experts have nothing
        # to do with startup" -- a start keeps every existing expert and asks nothing (replaces the 2026-12-07 default
        # of new experts plus a question; SWARM_EXPERTS_ASK=1 brings the question back).  Replacing an expert is
        # `swarm make-expert <role>`.
        if os.path.exists(qpath()):
            os.unlink(qpath())
        return {"made": made, "asked": [], "kept": old, "banned": banned, "building": sorted(building)}
    if not old:
        q = C.read_json(qpath(), None)
        if q and not (set(q.get("roles", [])) - set(q.get("answered", {}))):
            pass                          # keep an answered question (its 'new' builds are the ones in flight)
        elif os.path.exists(qpath()):
            os.unlink(qpath())
        return {"made": made, "asked": [], "banned": banned, "building": sorted(building)}
    lines = []
    for role in old:
        e = role_entry(r, role)
        sid = entry_sid(role, e)
        model, size, first = session_info(sid)
        cur = rule_md5s(role)
        rec = e.get("rule_md5s")
        md5s = "no md5s recorded (made before they were)" if not rec else ("matches the current rule files" if rec == cur else "predates the current rule files")
        st = (C.read_json(C.p("roster_state.json"), {}) or {}).get(sid, {})
        cal = "PASS" if st.get("calib") or str(e.get("expert_status", e.get("status", ""))).startswith("PASS") else "no PASS"
        lines.append("%s: %s, made %s, model %s, context %s tokens, %s, calibration %s" % (
            role, sid[:8], e.get("made") or first or "?", e.get("model") or model or "?", size if size is not None else "?", md5s, cal))
    it = C.owner_item("experts", "EXPERTS: reuse or make new? Answer with swarm experts --prompt <n> <role>=reuse|new ... (rest=new for "
                      "every unanswered role). No fork runs for a role until it is answered. " + " | ".join(lines),
                      "experts:%d" % int(C.now()))
    C.write_json(qpath(), {"time": C.now(), "roles": old, "answered": {}, "item": it["n"]})
    return {"made": made, "asked": old, "building": sorted(building)}


def building_roles():
    """Roles with an expert build (expert_init / calib_answer / expert_grade) pending or running."""
    return set(j["role"] for st in ("pending", "running") for j in Q.jobs(None, st) if j.get("kind") in MAKE_KINDS)


def answer(pairs, prompt_n):
    """pairs: [(role|'rest', 'reuse'|'new')].  Applied to the open question."""
    q = C.read_json(qpath(), None)
    if not q:
        return "no expert question is open"
    ans = q.setdefault("answered", {})
    for role, choice in pairs:
        targets = sorted(set(q["roles"]) - set(ans)) if role == "rest" else [role]
        for t in targets:
            if t not in q["roles"]:
                return "role %s is not in the open question" % t
            ans[t] = {"choice": choice, "prompt": prompt_n, "time": C.now()}
            if choice == "new":
                make(t, source="owner:%d" % prompt_n)
    C.write_json(qpath(), q)
    if not pending_roles():
        for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")):
            if it.get("n") == q.get("item") and not it.get("closed"):
                import owner as O
                O.close_item(it["n"], "answered", prompt_n)
    return None


def register(d):
    d.SCRIPTS["expert_grade"] = grade_job


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "status":
        print("pending roles:", sorted(pending_roles()))
        sys.exit(0)
    print("experts.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)


def latest_candidate(role, decisions=("REVIEW_OWNER", "FAIL")):
    """The latest graded candidate of a role (results.jsonl), or None."""
    last = None
    for e in C.read_jsonl(C.p("calib", "results.jsonl")):
        if e.get("role") == role and e.get("candidate") and e.get("decision") in decisions:
            last = e
    return last


def accept(role, prompt_n):
    """Owner ruling: promote the role's latest candidate under review.  Returns the session or None."""
    e = latest_candidate(role, ("REVIEW_OWNER",))
    if not e:
        return None
    job = {"id": "owner-accept-%s-%s" % (role, prompt_n), "fields": {}, "role": "coordinator", "kind": "expert_grade", "task": "NONE"}
    nm = sum(1 for v in grade_lines(open(e["out"]).read()).values() if v == "MATCH")
    total = len(grade_lines(open(e["out"]).read()))
    promote(job, role, e["expert"], "%d/%d" % (nm, total), "owner accepted after review (prompt %s): %s" % (prompt_n, e.get("why")),
            e.get("model"), e.get("cases"))
    C.append_jsonl(C.p("calib", "results.jsonl"), dict(e, time=C.now(), decision="PASS", why="owner accepted (prompt %s)" % prompt_n))
    return e["expert"]


def recalibrate(role, source):
    """Re-ask the role's latest candidate (its setup already done) with the current cases and grader; no new session."""
    import calib
    e = latest_candidate(role)
    if not e:
        return None
    cand, model = e["expert"], e.get("model") or ""
    cases, cfiles = calib_set(role)
    bs = [Q.make(role, "calib_answer", source="%s:%s" % (source, role), fields={"cases": ",".join(bt), "cases_file": cfiles,
                 "candidate": cand, "model": model}, read=cfiles.split(), write=[]) for bt in calib.batches(cases)]
    ids = [b["id"] for b in bs]
    c = Q.make(role, "expert_grade", source="%s:%s" % (source, role), fields={"item": " ".join(ids), "candidate": cand,
               "model": model, "cases": cases, "init": "-"}, write=[], deps=ids)
    for j in bs + [c]:
        ok, why = Q.enqueue(j)
        if not ok:
            C.alarm("experts", "recalibrate %s: job refused: %s" % (role, why))
            return None
    return cand
