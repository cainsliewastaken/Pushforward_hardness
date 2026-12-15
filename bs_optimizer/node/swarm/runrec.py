#!/usr/bin/env python3
"""Run records: theory's score record and knowledge's fact record, the tasks they open, and the debt read from them.

Owner 2026-12-13: "if the scoring is off, finding out why (more theory or more experiments) needs to be a new task.
thats the WHOLE POINT of the theory secondary job"; "we can have a variable based debt check ... Do not let the swarm run
without something to make sure debt is being removed. Just use variables."

A score_judgement or fact fork ends its reply with one fenced block, ```record ... ```, holding JSON.  The dispatcher
checks it field by field (validate_*), writes it to bs_optimizer/records/{scores,facts}/<run>.json, opens one task
record per miss / contradicted statement / uncovered difference in the task store (tasks.py, SW/tasks/<id>.json), and queues that
task's first job.  No prose is searched: every decision below reads a JSON field or a file's existence.

Score record (theory):
  {"run": <label>,
   "not_scorable": <reason>                       # only for a run that measured nothing; then no predictions
   "predictions": [{"id", "quantity", "predicted", "measured", "source": "<path>:<line>", "hit": true|false,
                    "miss": {"action": "task", "kind": "theory"|"experiment", "cause": CAUSES, "question",
                             "per_step_ruled_out": [...]}      # cause "path" needs all four per-step causes here
                          | {"action": "no_task", "reason"}}],  # required when hit is false
   "contradicts": [{"statement": "<path>:<line>", "result", "question"}]}
Fact record (knowledge):
  {"item": <label>, "outcome": "fact"|"not_new"|"not_a_result",
   "facts": [{"id": "DF56", "values": [{"name", "value", "source": "<path>:<line>"}]}],   # outcome fact
   "existing": "<fact id>",                                                              # outcome not_new
   "reason": "...",                                                                      # not_new / not_a_result
   "differences": [{"question", "cover": "full"|"partial"|"none", "task": <task id>|null, "uncovered": "..."}],
   "bears_on_closed": ["C11", ...]}

Debt (rows(), read each cycle by swdebt.py; every line is a field condition, cleared when the field changes):
  REC-task-<id>   task opened from a record, state PROPOSED, with no job                          (its role)
  REC-fact-<run>  score record with no fact record and no live fact job                          (knowledge)
  REC-closed-<run>-<C>  fact record names a closed item with no closed_audit job for it          (closed)
Usage: runrec.py --help | --rows
"""
import hashlib
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402
import tasks as K  # noqa: E402   # the one task store: SW/tasks/<id>.json (owner 2026-12-13: "dont we have a task directory?")

RECORD_RE = re.compile(r"```record\s*\n(.*?)\n```", re.S)
CAUSES = ("target", "estimator", "readout", "code", "path")
PER_STEP = ("target", "estimator", "readout", "code")
KINDS = ("theory", "experiment")
TASK_KINDS = ("theory", "experiment", "code")
RECORD_KINDS = ("score_judgement", "fact", "closed_review", "bench_review", "draft", "revise", "audit", "code", "code_review")
PIPELINE_KINDS = ("draft", "revise", "audit", "code", "code_review")   # pipeline.py
LIVE_OR_DONE = ("pending", "running", "done", "failed", "held")
NEEDS_WORK = ("PROPOSED",)        # states whose next job code can name today (later states: audit records, not built yet)
BENCH = "bs_optimizer/bench/"
COVERS = ("full", "partial", "none")
# owner 2026-12-14: an unexplained difference becomes a task only when its answer would change a named design choice
# (a DS-<n> row of the design ledger); otherwise it is recorded as PARKED in the fact record and gets no task.
OUTCOMES = ("fact", "not_new", "not_a_result")
FACT_ID = re.compile(r"^[A-Z]+\d+[A-Za-z]?$")
TASK_ID = re.compile(r"^[A-Za-z0-9.+-]+$")
REC_DIR = "bs_optimizer/records"


def rdir(*p):
    return os.path.join(C.repo(), REC_DIR, *p)


def parse(text):
    """The fenced record block of a reply: (record, problem)."""
    blocks = RECORD_RE.findall(text or "")
    if len(blocks) != 1:
        return None, "the reply needs exactly one ```record block (found %d)" % len(blocks)
    try:
        rec = json.loads(blocks[0])
    except ValueError as e:
        return None, "record block is not JSON: %s" % e
    if not isinstance(rec, dict):
        return None, "record block must be a JSON object"
    return rec, None


def _s(x):
    return isinstance(x, str) and x.strip() != ""


def _source(src, where):
    """'<path>:<line>': the file exists (repo-relative or absolute) and has that line."""
    if not _s(src) or ":" not in src:
        return ["%s: source must be '<path>:<line>', got %r" % (where, src)]
    path, _, ln = src.rpartition(":")
    if not ln.isdigit() or int(ln) < 1:
        return ["%s: source line must be a positive number (%r)" % (where, src)]
    fp = path if os.path.isabs(path) else os.path.join(C.repo(), path)
    if not os.path.isfile(fp) and path.startswith("held/"):
        fp = os.path.join(C.held(), path[len("held/"):])    # staged code lives in the held dir (code_dir 'held/...')
    if not os.path.isfile(fp):
        return ["%s: source file %s does not exist" % (where, path)]
    with open(fp, "rb") as f:
        n = sum(1 for _ in f)
    if int(ln) > n:
        return ["%s: %s has %d lines, source names line %s" % (where, path, n, ln)]
    return []


def task_exists(tid):
    if not _s(tid):
        return False
    if K.load(tid):
        return True
    st = C.read_json(os.path.join(C.bso(), "STATUS.json"), {}) or {}
    return any(e.get("id") == tid for e in st.get("directions", []))


def validate_score(rec, job):
    p = []
    run = job["fields"].get("run")
    if rec.get("run") != run:
        p.append("record run %r is not the job's run %r" % (rec.get("run"), run))
    preds = rec.get("predictions", [])
    ns = rec.get("not_scorable")
    if not isinstance(preds, list):
        return p + ["predictions must be a list"]
    if ns is not None and (not _s(ns) or preds):
        p.append("not_scorable is a non-empty reason and comes with no predictions")
    if ns is None and not preds:
        p.append("a score record needs predictions, or not_scorable with the reason the run measured nothing")
    ids = set()
    for i, e in enumerate(preds):
        w = "prediction %d" % (i + 1)
        if not isinstance(e, dict):
            p.append("%s is not an object" % w)
            continue
        for k in ("id", "quantity"):
            if not _s(e.get(k)):
                p.append("%s: %s is required" % (w, k))
        if e.get("id") in ids:
            p.append("%s: id %r repeated" % (w, e.get("id")))
        ids.add(e.get("id"))
        for k in ("predicted", "measured"):
            if not isinstance(e.get(k), (int, float, str, list)) or isinstance(e.get(k), bool) or e.get(k) in ("", []):
                p.append("%s: %s must be a number, range or value" % (w, k))
        p += _source(e.get("source"), w)
        if not isinstance(e.get("hit"), bool):
            p.append("%s: hit must be true or false" % w)
            continue
        m = e.get("miss")
        if e["hit"]:
            if m is not None:
                p.append("%s: a hit has no miss entry" % w)
            continue
        if not isinstance(m, dict) or m.get("action") not in ("task", "no_task"):
            p.append("%s: a miss needs miss.action 'task' (find out why) or 'no_task' (with a reason)" % w)
            continue
        if m["action"] == "no_task":
            if not _s(m.get("reason")):
                p.append("%s: miss 'no_task' needs a reason" % w)
            continue
        if m.get("kind") not in KINDS:
            p.append("%s: miss.kind must be one of %s" % (w, KINDS))
        if m.get("cause") not in CAUSES:
            p.append("%s: miss.cause must be one of %s" % (w, CAUSES))
        if m.get("cause") == "path" and sorted(m.get("per_step_ruled_out") or []) != sorted(PER_STEP):
            p.append("%s: cause 'path' only after the per-step causes %s are ruled out (per_step_ruled_out)" % (w, PER_STEP))
        if not _s(m.get("question")):
            p.append("%s: miss.question (what the new task finds out) is required" % w)
    cs = rec.get("contradicts", [])
    if not isinstance(cs, list):
        p.append("contradicts must be a list")
        cs = []
    for i, e in enumerate(cs):
        w = "contradicts %d" % (i + 1)
        if not isinstance(e, dict):
            p.append("%s is not an object" % w)
            continue
        p += _source(e.get("statement"), w)
        for k in ("result", "question"):
            if not _s(e.get(k)):
                p.append("%s: %s is required" % (w, k))
    return p


def validate_fact(rec, job):
    p = []
    item = job["fields"].get("item")
    if rec.get("item") != item:
        p.append("record item %r is not the job's item %r" % (rec.get("item"), item))
    oc = rec.get("outcome")
    if oc not in OUTCOMES:
        return p + ["outcome must be one of %s" % (OUTCOMES,)]
    fd = os.path.join(C.bso(), "knowledge", "facts")
    nd = job["fields"].get("newdir") or "-"
    if oc == "fact":
        fs = rec.get("facts")
        if not isinstance(fs, list) or not fs:
            p.append("outcome 'fact' needs a non-empty facts list")
            fs = []
        for i, f in enumerate(fs):
            w = "fact %d" % (i + 1)
            if nd == "-":        # a job made before 2026-12-14's parallel facts: the old form
                if not isinstance(f, dict) or not FACT_ID.match(str(f.get("id", ""))):
                    p.append("%s: id like DF56 is required" % w)
                    continue
                if not os.path.exists(os.path.join(fd, f["id"] + ".md")):
                    p.append("%s: knowledge/facts/%s.md not written" % (w, f["id"]))
            else:
                if not isinstance(f, dict) or not NEW_ID.match(str(f.get("id", ""))):
                    p.append("%s: id must be NEW1, NEW2, ... (code gives the real id)" % w)
                    continue
                if not os.path.exists(os.path.join(C.repo(), nd, f["id"] + ".md")):
                    p.append("%s: %s%s.md not written" % (w, nd, f["id"]))
                if f.get("area") not in AREA_PREFIX:
                    p.append("%s: area must be one of %s" % (w, sorted(AREA_PREFIX)))
                ix = f.get("index")
                if not isinstance(ix, dict) or not all(_s(ix.get(k)) for k in ("outcome", "labels", "status", "run")):
                    p.append("%s: index {outcome, labels, status, run} (its INDEX.md cells; '—' for none) is required" % w)
            vs = f.get("values")
            if not isinstance(vs, list) or not vs:
                p.append("%s: values (each with name, value, source) are required" % w)
                continue
            for j, v in enumerate(vs):
                wv = "%s value %d" % (w, j + 1)
                if not isinstance(v, dict) or not _s(v.get("name")) or v.get("value") in (None, ""):
                    p.append("%s: name and value are required" % wv)
                    continue
                p += _source(v.get("source"), wv)
    else:
        if not _s(rec.get("reason")):
            p.append("outcome %s needs a reason" % oc)
        if oc == "not_new" and not (FACT_ID.match(str(rec.get("existing", ""))) and os.path.exists(os.path.join(fd, rec["existing"] + ".md"))):
            p.append("outcome not_new needs existing: the id of the fact that already holds it")
    ds = rec.get("differences", [])
    if not isinstance(ds, list):
        p.append("differences must be a list")
        ds = []
    for i, d in enumerate(ds):
        w = "difference %d" % (i + 1)
        if not isinstance(d, dict) or not _s(d.get("question")) or d.get("cover") not in COVERS:
            p.append("%s: question and cover (%s) are required" % (w, "/".join(COVERS)))
            continue
        if d["cover"] in ("full", "partial") and not task_exists(d.get("task")):
            p.append("%s: cover %s names task %r, which has no record" % (w, d["cover"], d.get("task")))
        if d["cover"] in ("partial", "none") and not _s(d.get("uncovered")):
            p.append("%s: cover %s needs uncovered: what is left to find out" % (w, d["cover"]))
        if d["cover"] in ("partial", "none"):
            ds_ = str(d.get("design", ""))
            if ds_ != "none" and ds_ not in C.design_ids():
                p.append("%s: design must be a DS-<n> row of %s whose choice the answer would change, or \"none\" (got %r)"
                         % (w, C.DESIGN_FILE, d.get("design")))
            elif ds_ == "none" and not _s(d.get("parked")):
                p.append("%s: design none needs parked: why no design choice depends on the answer" % w)
    bc = rec.get("bears_on_closed", [])
    if not isinstance(bc, list) or any(not _s(x) for x in bc):
        p.append("bears_on_closed must be a list of closed item ids")
    if nd != "-":
        news = {f.get("id") for f in rec.get("facts") or [] if isinstance(f, dict)}
        for k, a in enumerate(rec.get("assets") or []):
            if not isinstance(a, dict) or not all(_s(a.get(x)) for x in ("path", "what", "setting", "run")):
                p.append("asset %d: path, what, setting, run are required" % (k + 1))
            elif len(news) > 1 and a.get("fact") not in news:
                p.append("asset %d: fact (NEW<n>) is required when the record has several facts" % (k + 1))
        if not isinstance(rec.get("summary", []), list) or any(not _s(x) for x in rec.get("summary") or []):
            p.append("summary must be a list of changes (text) for SUMMARY.md")
    return p


def validate_closed(rec, job):
    """closed_review: {"item", "decision": "reopen"|"keep_closed", "reason", reopen: "kind", "question"}."""
    p = []
    if rec.get("item") != job["fields"].get("item"):
        p.append("record item %r is not the job's item %r" % (rec.get("item"), job["fields"].get("item")))
    if rec.get("decision") not in ("reopen", "keep_closed"):
        p.append("decision must be reopen or keep_closed")
    if not _s(rec.get("reason")):
        p.append("reason is required")
    if rec.get("decision") == "reopen":
        if rec.get("kind") not in KINDS:
            p.append("a reopen needs kind theory or experiment")
        if not _s(rec.get("question")):
            p.append("a reopen needs the question the reopened task answers")
        if str(rec.get("design", "")) not in C.design_ids():
            p.append("a reopen needs design: the row of %s whose choice the reopened task changes (owner 2026-12-14)" % C.DESIGN_FILE)
    return p


def validate_bench(rec, job):
    """bench_review: {"range", "verdict": "pass"|"fail", "findings": [{"source": "<path>:<line>", "problem", "must"}]}."""
    p = []
    if rec.get("range") != job["fields"].get("item"):
        p.append("record range %r is not the job's range %r" % (rec.get("range"), job["fields"].get("item")))
    if rec.get("verdict") not in ("pass", "fail"):
        p.append("verdict must be pass or fail")
    fs = rec.get("findings", [])
    if not isinstance(fs, list):
        return p + ["findings must be a list"]
    for i, f in enumerate(fs):
        w = "finding %d" % (i + 1)
        if not isinstance(f, dict) or not _s(f.get("problem")) or not isinstance(f.get("must"), bool):
            p.append("%s: problem and must (true/false) are required" % w)
            continue
        p += _source(f.get("source"), w)
    if rec.get("verdict") == "fail" and not any(isinstance(f, dict) and f.get("must") for f in fs):
        p.append("a fail names at least one must finding")
    if rec.get("verdict") == "pass" and any(isinstance(f, dict) and f.get("must") for f in fs):
        p.append("a pass has no must finding")
    return p


VALIDATE = {"score_judgement": validate_score, "fact": validate_fact, "closed_review": validate_closed, "bench_review": validate_bench}


def validate(job, text):
    """Form check for record-returning kinds; [] for other kinds."""
    if job["kind"] not in RECORD_KINDS:
        return []
    rec, bad = parse(text)
    if bad:
        return [bad]
    if job["kind"] in PIPELINE_KINDS:
        import pipeline
        return pipeline.validate(job, rec)
    return VALIDATE[job["kind"]](rec, job)


# ---------------- writing records, opening tasks ----------------
def _new_id(parent, tag):
    base = re.sub(r"[^A-Za-z0-9.+-]", "-", parent if parent and parent != "NONE" else "RUN")
    n = 1
    while K.load("%s.%s%d" % (base, tag, n)):
        n += 1
    return "%s.%s%d" % (base, tag, n)


def _write(rel, obj):
    fp = os.path.join(C.repo(), rel)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    tmp = fp + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1)
        f.write("\n")
    os.replace(tmp, fp)
    return rel


def commit(paths, msg):
    """Commit dispatcher-written record files (node/commit_own.sh, as commit_job).  Returns True or the error."""
    import subprocess
    if not paths:
        return True
    env = dict(os.environ, COMMIT_OWN_REPO=C.repo(), COMMIT_OWN_TRIES=os.environ.get("COMMIT_OWN_TRIES", "3"),
               COMMIT_OWN_TRAILERS="Swarm-Role: dispatcher")
    r = subprocess.run(["bash", os.path.join(C.bso(), "node/commit_own.sh"), msg] + list(paths), env=env, cwd=C.repo(),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode:
        C.alarm("runrec", "record commit failed (%s): %s" % (msg, r.stdout.decode(errors="replace")[-200:]))
        return r.stdout.decode(errors="replace")[-200:]
    return True


def open_task(parent, tag, kind, question, origin, design=None):
    """A new task in the task store (tasks.py), state PROPOSED, with the question it answers and where it came from.
    Owner 2026-12-14: it inherits its parent's design item (or takes the one named), one level deeper; a task with no
    design item, or more than C.DEPTH_MAX levels below its design task, is created PARKED and gets no job (bench fixes,
    tag f, are exempt: the code must work)."""
    tid = _new_id(parent, tag)
    t = K.new(tid)
    t.update(question=question, kind=kind, parent=parent, origin=origin, blocked_on=[], open_questions=[],
             next="draft the %s" % ("derivation plan" if kind == "theory" else "contract"), created=C.iso(), reviewed=None)
    t["history"].append({"from": None, "to": "PROPOSED", "ev": "opened", "why": "from %s %s" % (origin.get("record"), origin.get("entry")),
                         "time": C.now()})
    pt = K.load(parent) if parent and parent != "NONE" else None
    if design:
        t["design"], t["design_depth"] = design, 1 if pt else 0
    elif pt and pt.get("design"):
        t["design"], t["design_depth"] = pt["design"], int(pt.get("design_depth") or 0) + 1
    why = None
    if tag != "f":
        if not t.get("design"):
            why = "no design item: its parent %s names none (owner 2026-12-14: a gap is a task only if a design choice depends on it)" % parent
        elif t["design_depth"] > C.DEPTH_MAX:
            why = "%d levels below its design task for %s (limit %d, owner 2026-12-14)" % (t["design_depth"], t["design"], C.DEPTH_MAX)
    if why:
        K.apply(t, {"ev": "park", "why": why})
    K.save(t)
    return None, t


def role_of(t):
    return {"theory": "theory", "code": "code"}.get(t.get("kind"), "active")


def first_job(t):
    """The job that starts a PROPOSED task: theory drafts a theory task, code a code-fix plan, active an experiment contract."""
    role = role_of(t)
    tgt = ("bs_optimizer/theory/inbox/%s.md" % t["id"]) if role == "theory" else \
          ("bs_optimizer/active/inbox/%s_%s.md" % (time.strftime("%Y-%m-%d"), t["id"]))
    o = t.get("origin") or {}
    q = ("Opened by %s from %s: %s" % (o.get("record"), o.get("entry"), t.get("question"))) if o else \
        ("Task %s (%s): %s" % (t["id"], "owner-reviewed" if t.get("reviewed") else "proposed", t.get("question")))
    return Q.make(role, "draft", task=t["id"], source="records:task:%s" % t["id"], fields={"target": tgt, "quote": q[:2000]},
                  write=[tgt])


def apply(job, text):
    """After a valid score/fact job: write its record, open its tasks.  Returns the repo paths written."""
    rec, _ = parse(text)
    rec = dict(rec, job=job["id"], head=job["fields"].get("head"), time=C.iso(), task=job["task"])
    written, opened = [], []
    if job["kind"] in PIPELINE_KINDS:
        import pipeline
        return pipeline.apply(job, rec)
    if job["kind"] == "closed_review":
        return apply_closed(job, rec)
    if job["kind"] == "bench_review":
        return apply_bench(job, rec)
    if job["kind"] == "score_judgement":
        run = rec["run"]
        rel = "%s/scores/%s.json" % (REC_DIR, run)
        for e in rec.get("predictions", []):
            m = e.get("miss") or {}
            if not e.get("hit") and m.get("action") == "task":
                _, t = open_task(job["task"], "m", m["kind"], m["question"],
                                 {"record": rel, "entry": "prediction %s" % e["id"], "run": run, "cause": m["cause"]})
                m["task"] = t["id"]
                opened.append(t)
        for i, e in enumerate(rec.get("contradicts", [])):
            _, t = open_task(job["task"], "c", "theory", e["question"],
                             {"record": rel, "entry": "contradicts %d (%s)" % (i + 1, e["statement"]), "run": run})
            e["task"] = t["id"]
            opened.append(t)
    else:
        run = rec["item"]
        if job["kind"] == "fact" and rec.get("outcome") == "fact" and (job["fields"].get("newdir") or "-") != "-":
            w2, _ = place_facts(job, rec)
            written += w2
        rel = "%s/facts/%s.json" % (REC_DIR, run)
        for i, d in enumerate(rec.get("differences", [])):
            if d["cover"] in ("partial", "none"):
                q = d["uncovered"] if d["cover"] == "partial" else d["question"]
                if str(d.get("design", "")) == "none":
                    d["opened"] = None          # PARKED in the record: no design choice depends on the answer
                    continue
                _, t = open_task(d.get("task") or job["task"], "u", "theory", q,
                                 {"record": rel, "entry": "difference %d" % (i + 1), "run": run, "cover": d["cover"]},
                                 design=d.get("design"))
                d["opened"] = t["id"]
                opened.append(t)
    if job["kind"] == "fact" and (job["fields"].get("newdir") or "-") != "-":
        queue_summary(job, rec)
    written.insert(0, _write(rel, rec))
    _run_events(job["task"], run, ("scored",) if job["kind"] == "score_judgement" else ("recorded", "fact", "followed"))
    for t in opened:
        if t.get("state") != "PARKED":
            Q.enqueue(first_job(t))
    if job["kind"] == "fact":
        for cid in rec.get("bears_on_closed", []):
            Q.enqueue(closed_job(run, cid, rel))
    return written


def _run_events(tid, label, evs):
    """Advance the run's state in its task (scored after a score record; recorded, fact, followed after a fact record,
    whose differences and closed items were opened as tasks or jobs in the same step).  Loud on an illegal step."""
    t = K.load(tid) if tid not in (None, "NONE") else None
    if not t or label not in t.get("runs", {}):
        return
    try:
        for e in evs:
            want = K.RUN_STATES[K.RUN_STATES_EV.index(e)]
            if K.RUN_STATES.index(t["runs"][label]) < K.RUN_STATES.index(want):
                K.apply(t, {"ev": e, "label": label, "time": C.now()})
    except K.Illegal as x:
        C.alarm("runrec", "run %s of %s: %s" % (label, tid, x))
    K.save(t)


def _safe(x):
    return re.sub(r"[^A-Za-z0-9.+-]", "-", str(x))


def closed_job(run, cid, rel, why=None):
    """closed_review of closed item cid in the light of a result (or of a task closed with an open question)."""
    tgt = "bs_optimizer/closed/inbox/%s_%s.md" % (_safe(run), _safe(cid))
    return Q.make("closed", "closed_review", task="NONE", source="records:closed:%s:%s" % (run, cid),
                  fields={"item": "%s:%s" % (run, cid), "target": tgt,
                          "quote": (why or "Result %s (%s) bears on closed item %s." % (run, rel, cid))[:2000]}, write=[tgt])


def apply_closed(job, rec):
    rel = "%s/closed/%s.json" % (REC_DIR, _safe(rec["item"]))
    if rec["decision"] == "reopen":
        run, _, cid = rec["item"].rpartition(":")
        _, t = open_task(cid, "r", rec["kind"], rec["question"], {"record": rel, "entry": "reopened by closed", "run": run},
                         design=rec.get("design"))
        rec["opened"] = t["id"]
        if t.get("state") != "PARKED":
            Q.enqueue(first_job(t))
    return [_write(rel, rec)]


def bench_job(base, head):
    rng = "%s..%s" % (base[:12], head[:12])
    note = "bs_optimizer/active/gates/notes/BENCH_code.md"
    import hashlib
    diff = C.git("diff", base, head, "--", BENCH, check=False)
    return Q.make("code", "bench_review", task="NONE", source="records:bench:%s" % rng,
                  fields={"item": rng, "target": BENCH, "md5": hashlib.md5(diff.encode()).hexdigest(), "note": note},
                  write=[note])


def apply_bench(job, rec):
    rel = "%s/bench/%s.json" % (REC_DIR, _safe(rec["range"]))
    st = C.read_json(C.p("bench_reviewed.json"), {}) or {}
    st.update(head=rec["range"].split("..")[1], time=C.iso(), job=job["id"], verdict=rec["verdict"])
    C.write_json(C.p("bench_reviewed.json"), st)
    if rec["verdict"] == "fail":
        q = "; ".join("%s: %s" % (f["source"], f["problem"]) for f in rec["findings"] if f.get("must"))
        _, t = open_task("BENCH", "f", "code", "fix the must findings of bench review %s: %s" % (rec["range"], q),
                         {"record": rel, "entry": "bench review %s" % rec["range"]})
        rec["opened"] = t["id"]
        Q.enqueue(first_job(t))
    return [_write(rel, rec)]


def fact_job(run, task):
    kn = "bs_optimizer/active/gates/notes/%s_knowledge.md" % task if task not in (None, "NONE") else "-"
    return Q.make("knowledge", "fact", task=task or "NONE", source="records:fact:%s" % run,
                  fields={"item": run, "target": "bs_optimizer/knowledge/", "note": kn},
                  write=[kn] if kn != "-" else [])


# ---------------- facts in parallel (owner 2026-12-14: speed) ----------------
# Every fact job locked the whole knowledge/ folder (it edited the shared INDEX.md, ASSETS.md and SUMMARY.md), so the
# 111 fact jobs of 2026-12-14 ran one at a time: median queue wait 19 min, 90th percentile 3.4 h, and the run gate waits
# for each run's fact. Now a fact job writes only its own folder knowledge/facts/new/<job id>/ (NEW1.md, NEW2.md, ...);
# at its end code gives each fact the next id of its area, moves it into facts/, appends its INDEX.md line and ASSETS.md
# rows, and queues its SUMMARY.md changes for one batched merge job (the prose summary is not code's to write).
NEW_DIR = "bs_optimizer/knowledge/facts/new"
AREA_PREFIX = {"designs": "DF", "soap": "F", "adam": "AF", "muon": "MF", "setup": "KG"}
AREA_TITLE = {"designs": "Our designs", "soap": "SOAP", "adam": "Adam", "muon": "Muon", "setup": "Set-up"}
SUMMARY_FILES = ["bs_optimizer/knowledge/SUMMARY.md"] + ["bs_optimizer/knowledge/%s/SUMMARY.md" % a for a in AREA_PREFIX]
NEW_ID = re.compile(r"^NEW\d+$")


def next_fact_id(prefix):
    fd = os.path.join(C.bso(), "knowledge", "facts")
    nums = [int(m.group(1)) for f in (os.listdir(fd) if os.path.isdir(fd) else [])
            for m in [re.match(r"^%s(\d+)[a-z]?\.md$" % re.escape(prefix), f)] if m]
    try:
        idx = open(os.path.join(C.bso(), "knowledge", "INDEX.md"), errors="replace").read()
    except OSError:
        idx = ""
    nums += [int(n) for n in re.findall(r"^\| %s(\d+)[a-z]? \|" % re.escape(prefix), idx, re.M)]
    return "%s%d" % (prefix, max(nums or [0]) + 1)


def _cell(x):
    return str(x).replace("\n", " ").replace("|", "/").strip()


def place_facts(job, rec):
    """Move a valid fact record's NEW<n> files to their ids; append INDEX.md and ASSETS.md; queue SUMMARY changes.
    Returns (repo paths written, {NEWn: id}); rec is rewritten in place to name the real ids and paths."""
    nd = job["fields"]["newdir"]
    ids, written = {}, []
    for f in rec.get("facts", []):
        ids[f["id"]] = next_fact_id(AREA_PREFIX[f["area"]])
        while ids[f["id"]] in ids.values() and list(ids.values()).count(ids[f["id"]]) > 1:   # two of one area
            ids[f["id"]] = "%s%d" % (AREA_PREFIX[f["area"]], int(re.sub(r"\D", "", ids[f["id"]])) + 1)
    def fix(s):
        s = s.replace(nd, "bs_optimizer/knowledge/facts/")
        for old, new in ids.items():
            s = re.sub(r"\b%s\.md\b" % old, new + ".md", s)
            s = re.sub(r"\b%s\b" % old, new, s)
        return s
    date = C.iso()[:10]
    idx = os.path.join(C.bso(), "knowledge", "INDEX.md")
    ast = os.path.join(C.bso(), "knowledge", "ASSETS.md")
    for f in rec.get("facts", []):
        new = ids[f["id"]]
        src = os.path.join(C.repo(), nd, f["id"] + ".md")
        dst = os.path.join(C.bso(), "knowledge", "facts", new + ".md")
        open(dst, "w").write(fix(open(src, errors="replace").read()))
        os.unlink(src)
        written += ["%s%s.md" % (nd, f["id"]), "bs_optimizer/knowledge/facts/%s.md" % new]
        i = f["index"]
        body = open(idx, errors="replace").read()
        line = "| %s | %s | %s | %s | %s | %s |\n" % (new, f["area"], _cell(fix(i["outcome"])), _cell(i["labels"]), _cell(i["status"]), _cell(fix(i["run"])))
        open(idx, "w").write(body + ("" if body.endswith("\n") else "\n") + line)
        rows = [a for a in rec.get("assets", []) if a.get("fact", f["id"]) == f["id"]]
        if rows:
            body = open(ast, errors="replace").read()
            sec = "\n## %s, fact %s (made %s)\n\n| path | what it holds | loss, seed, rate, step(s) | run id | fact id |\n|---|---|---|---|---|\n" % (
                AREA_TITLE[f["area"]], new, date)
            sec += "".join("| %s | %s | %s | %s | %s |\n" % (_cell(fix(a["path"])), _cell(fix(a["what"])), _cell(a["setting"]), _cell(a["run"]), new) for a in rows)
            open(ast, "w").write(body + ("" if body.endswith("\n") else "\n") + sec)
        f["id"] = new
    try:
        os.rmdir(os.path.join(C.repo(), nd))
    except OSError:
        pass
    if rec.get("facts"):
        written += ["bs_optimizer/knowledge/INDEX.md"] + (["bs_optimizer/knowledge/ASSETS.md"] if rec.get("assets") else [])
    for v in [x for f in rec.get("facts", []) for x in f.get("values", [])]:
        v["source"] = fix(str(v.get("source", "")))
    rec["summary"] = [fix(str(s)) for s in rec.get("summary", []) or []]
    return written, ids


def queue_summary(job, rec):
    """After the record's differences opened their tasks: queue its SUMMARY.md changes with those task ids."""
    tids = [d["opened"] for d in rec.get("differences", []) if d.get("opened")]
    for s in rec.get("summary", []) or []:
        C.append_jsonl(C.p("summary_pending.jsonl"), {"time": C.now(), "job": job["id"], "item": rec.get("item"),
                                                       "facts": sorted(f["id"] for f in rec.get("facts", []) if isinstance(f, dict)),
                                                       "tasks": tids, "text": str(s)})
    summary_job()


def summary_job():
    """One knowledge job at a time merges the queued SUMMARY.md changes of finished facts (batched)."""
    pend = C.read_jsonl(C.p("summary_pending.jsonl"))
    done = set(x for e in C.read_jsonl(C.p("summary_assigned.jsonl")) for x in e.get("keys", []))
    todo = [e for e in pend if "%s|%s" % (e["job"], e["text"][:80]) not in done]
    if not todo:
        return None
    if any(j["kind"] == "housekeeping" and j["source"].startswith("records:summary:") for st in ("pending", "running")
           for j in Q.jobs("knowledge", st)):
        return None
    keys = ["%s|%s" % (e["job"], e["text"][:80]) for e in todo]
    text = "\n".join("- [%s, %s%s] %s" % (", ".join(e["facts"]) or "no new fact", e["item"],
                                          "; tasks opened for its differences: " + ", ".join(e["tasks"]) if e.get("tasks") else "",
                                          e["text"]) for e in todo)
    item = ("merge %d queued change(s) into the 'Unexplained differences' section of knowledge/SUMMARY.md (and an area's "
            "SUMMARY.md where one belongs), as INDEX.md's 'Then compare' rule says: each bullet ends 'COVERED: <task id>', "
            "'REQUESTED: active/inbox/<file>' or, for a difference no row of bs_optimizer/DESIGN_LEDGER.md depends on, "
            "'PARKED: <reason>'; a bullet a new fact explains is removed or rewritten to cite it. Edit only "
            "those files; the changes are listed below" % len(todo))
    j = Q.make("knowledge", "housekeeping", task="NONE", source="records:summary:%s" % hashlib.md5("".join(keys).encode()).hexdigest()[:12],
               fields={"item": item, "target": "bs_optimizer/knowledge/SUMMARY.md", "quote": text[:6000]}, write=list(SUMMARY_FILES))
    ok = Q.enqueue(j)[0]
    if ok:
        C.append_jsonl(C.p("summary_assigned.jsonl"), {"time": C.now(), "job": j["id"], "keys": keys})
    return j if ok else None


# ---------------- debt, from fields ----------------
def _job_index():
    """Every job ever queued, by source and by (kind, item).  A job in failed/ or held/ also counts: it is the
    owner's (D26), so a failing job never breeds new jobs."""
    by_src, by_item = set(), set()
    LAST_JOB.clear()
    for st in Q.STATES:
        for j in Q.jobs(None, st):
            if (j.get("result") or {}).get("state") in ("superseded",):
                continue
            by_src.add(j["source"])
            by_item.add((j["kind"], j["fields"].get("item")))
            LAST_JOB[j["task"]] = max(LAST_JOB.get(j["task"], 0), j.get("created", 0))
    return by_src, by_item


LAST_JOB = {}


def _since(t):
    """Time of the task's last state change (or owner review): jobs older than that do not count as its job."""
    h = [x.get("time") for x in (t.get("history") or []) if isinstance(x.get("time"), (int, float))]
    return max(h) if h else 0


def all_tasks(parked=False):
    """Every task record; PARKED tasks only with parked=True (they get no jobs and no debt)."""
    out = []
    d = C.p("tasks")
    if os.path.isdir(d):
        for n in sorted(os.listdir(d)):
            if n.endswith(".json"):
                t = C.read_json(os.path.join(d, n), None)
                if isinstance(t, dict) and t.get("id") and (parked or t.get("state") != "PARKED"):
                    out.append(t)
    return out


def _load_dir(sub):
    d = rdir(sub)
    out = []
    if os.path.isdir(d):
        for n in sorted(os.listdir(d)):
            if n.endswith(".json"):
                r = C.read_json(os.path.join(d, n), None)
                if isinstance(r, dict):
                    out.append(r)
    return out


def rows(out):
    by_src, by_item = _job_index()
    for t in all_tasks():
        # active's secondary job (owner 2026-12-13): every task in a needs-work state has a job, unless it is blocked
        if t.get("state") in NEEDS_WORK and not t.get("blocked_on") and LAST_JOB.get(t["id"], 0) <= _since(t) \
                and "records:task:%s" % t["id"] not in by_src:
            out.append((role_of(t), "REC-task-%s" % t["id"], "task %s (%s) has no job: %s" % (t["id"], t["state"], str(t.get("question", ""))[:120]),
                        "SW/tasks/%s.json" % t["id"]))
        # closed's secondary job: a task closed or done with an open question that was sent nowhere is improperly closed
        if t.get("state") in ("DONE", "CLOSED"):
            for i, oq in enumerate(t.get("open_questions") or []):
                if isinstance(oq, dict) and not oq.get("sent_to") and "records:closed:%s:q%d" % (t["id"], i + 1) not in by_src:
                    out.append(("closed", "REC-closed-%s-q%d" % (t["id"], i + 1), "task %s is %s with open question %d sent nowhere: %s" % (t["id"], t["state"], i + 1, str(oq.get("q"))[:100]),
                                "SW/tasks/%s.json" % t["id"]))
    # code's secondary job: every change to the bench code is reviewed (changed paths since the last reviewed commit)
    b = (C.read_json(C.p("bench_reviewed.json"), {}) or {}).get("head")
    if b:
        hd = C.git("rev-parse", "HEAD", check=False).strip()
        if hd and not hd.startswith(b) and C.git("diff", "--name-only", b, hd, "--", BENCH, check=False).strip():
            rng = "%s..%s" % (b[:12], hd[:12])
            if not any(s.startswith("records:bench:%s.." % b[:12]) for s in by_src):
                out.append(("code", "REC-bench-%s" % rng, "bench code changed since %s with no review" % b[:12], BENCH))
    facts = set(r.get("item") for r in _load_dir("facts"))
    for sc in _load_dir("scores"):
        run = sc.get("run")
        if run in facts or ("fact", run) in by_item:
            continue
        out.append(("knowledge", "REC-fact-%s" % run, "run %s is scored but has no fact record and no fact job" % run, "%s/scores/%s.json" % (REC_DIR, run)))
    for f in _load_dir("facts"):
        for cid in f.get("bears_on_closed", []):
            if "records:closed:%s:%s" % (f.get("item"), cid) not in by_src:
                out.append(("closed", "REC-closed-%s-%s" % (f.get("item"), cid), "result %s bears on closed item %s" % (f.get("item"), cid),
                            "%s/facts/%s.json" % (REC_DIR, f.get("item"))))
    import pipeline
    pipeline.rows(out, by_src)


def job_for_debt(did):
    """The job a REC- or PIPE- debt line becomes: the record's own next job, never a free-text followup.  None for other ids."""
    if did.startswith("PIPE-"):
        import pipeline
        return pipeline.job_for_debt(did)
    if did.startswith("REC-task-"):
        t = K.load(did[len("REC-task-"):])
        return first_job(t) if t else None
    if did.startswith("REC-fact-"):
        run = did[len("REC-fact-"):]
        sc = C.read_json(rdir("scores", run + ".json"), None)
        return fact_job(run, sc.get("task")) if sc else None
    if did.startswith("REC-bench-"):
        b, _, h = did[len("REC-bench-"):].partition("..")
        return bench_job(b, h)
    if did.startswith("REC-closed-") and re.search(r"-q\d+$", did):
        tid, _, qn = did[len("REC-closed-"):].rpartition("-")
        t = K.load(tid)
        if t:
            oq = (t.get("open_questions") or [])[int(qn[1:]) - 1]
            return closed_job(tid, qn, "SW/tasks/%s.json" % tid,
                              "Task %s is %s, but its open question %s was sent nowhere: %s. Reopen it (a task that answers "
                              "it) or keep it closed with the reason." % (tid, t["state"], qn[1:], oq.get("q")))
    if did.startswith("REC-closed-"):
        for f in _load_dir("facts"):
            for c in f.get("bears_on_closed", []):
                if did == "REC-closed-%s-%s" % (f.get("item"), c):
                    return closed_job(f["item"], c, "%s/facts/%s.json" % (REC_DIR, f["item"]))
    return None


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "--rows":
        o = []
        rows(o)
        for x in o:
            print("DEBT %s: %s | %s | %s" % x)
        print("REC %d lines" % len(o))
        sys.exit(0)
    print("runrec.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
