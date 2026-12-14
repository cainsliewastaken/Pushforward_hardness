#!/usr/bin/env python3
"""Run records: theory's score record and knowledge's fact record, the tasks they open, and the debt read from them.

Owner 2026-12-13: "if the scoring is off, finding out why (more theory or more experiments) needs to be a new task.
thats the WHOLE POINT of the theory secondary job"; "we can have a variable based debt check ... Do not let the swarm run
without something to make sure debt is being removed. Just use variables."

A score_judgement or fact fork ends its reply with one fenced block, ```record ... ```, holding JSON.  The dispatcher
checks it field by field (validate_*), writes it to bs_optimizer/records/{scores,facts}/<run>.json, opens one task
record per miss / contradicted statement / uncovered difference in bs_optimizer/records/tasks/<id>.json, and queues that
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
  REC-task-<id>   task opened from a record, state "proposed", with no live or finished job      (its role)
  REC-fact-<run>  score record with no fact record and no live fact job                          (knowledge)
  REC-closed-<run>-<C>  fact record names a closed item with no closed_audit job for it          (closed)
Usage: runrec.py --help | --rows
"""
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402

RECORD_RE = re.compile(r"```record\s*\n(.*?)\n```", re.S)
CAUSES = ("target", "estimator", "readout", "code", "path")
PER_STEP = ("target", "estimator", "readout", "code")
KINDS = ("theory", "experiment")
COVERS = ("full", "partial", "none")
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
    if os.path.exists(rdir("tasks", tid + ".json")):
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
    if oc == "fact":
        fs = rec.get("facts")
        if not isinstance(fs, list) or not fs:
            p.append("outcome 'fact' needs a non-empty facts list")
            fs = []
        for i, f in enumerate(fs):
            w = "fact %d" % (i + 1)
            if not isinstance(f, dict) or not FACT_ID.match(str(f.get("id", ""))):
                p.append("%s: id like DF56 is required" % w)
                continue
            if not os.path.exists(os.path.join(fd, f["id"] + ".md")):
                p.append("%s: knowledge/facts/%s.md not written" % (w, f["id"]))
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
    bc = rec.get("bears_on_closed", [])
    if not isinstance(bc, list) or any(not _s(x) for x in bc):
        p.append("bears_on_closed must be a list of closed item ids")
    return p


def validate(job, text):
    """Form check for score_judgement / fact replies; [] when the job kind has no record."""
    if job["kind"] not in ("score_judgement", "fact"):
        return []
    rec, bad = parse(text)
    if bad:
        return [bad]
    return validate_score(rec, job) if job["kind"] == "score_judgement" else validate_fact(rec, job)


# ---------------- writing records, opening tasks ----------------
def _new_id(parent, tag):
    base = re.sub(r"[^A-Za-z0-9.+-]", "-", parent if parent and parent != "NONE" else "RUN")
    n = 1
    while os.path.exists(rdir("tasks", "%s.%s%d.json" % (base, tag, n))):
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


def open_task(parent, tag, kind, question, origin):
    tid = _new_id(parent, tag)
    t = {"id": tid, "question": question, "kind": kind, "state": "proposed", "parent": parent, "origin": origin,
         "blocked_on": [], "open_questions": [], "next": "draft the %s" % ("derivation plan" if kind == "theory" else "contract"),
         "created": C.iso(), "reviewed": None}
    return _write("%s/tasks/%s.json" % (REC_DIR, tid), t), t


def first_job(t):
    """The job that starts a task opened from a record: theory drafts a theory task, active an experiment contract."""
    role = "theory" if t["kind"] == "theory" else "active"
    tgt = ("bs_optimizer/theory/inbox/%s.md" % t["id"]) if role == "theory" else \
          ("bs_optimizer/active/inbox/%s_%s.md" % (time.strftime("%Y-%m-%d"), t["id"]))
    q = "Opened by %s from %s: %s" % (t["origin"].get("record"), t["origin"].get("entry"), t["question"])
    return Q.make(role, "draft", task=t["id"], source="records:task:%s" % t["id"], fields={"target": tgt, "quote": q[:2000]},
                  write=[tgt])


def apply(job, text):
    """After a valid score/fact job: write its record, open its tasks.  Returns the repo paths written."""
    rec, _ = parse(text)
    rec = dict(rec, job=job["id"], head=job["fields"].get("head"), time=C.iso(), task=job["task"])
    written, opened = [], []
    if job["kind"] == "score_judgement":
        run = rec["run"]
        rel = "%s/scores/%s.json" % (REC_DIR, run)
        for e in rec.get("predictions", []):
            m = e.get("miss") or {}
            if not e.get("hit") and m.get("action") == "task":
                path, t = open_task(job["task"], "m", m["kind"], m["question"],
                                    {"record": rel, "entry": "prediction %s" % e["id"], "run": run, "cause": m["cause"]})
                m["task"] = t["id"]
                written.append(path)
                opened.append(t)
        for i, e in enumerate(rec.get("contradicts", [])):
            path, t = open_task(job["task"], "c", "theory", e["question"],
                                {"record": rel, "entry": "contradicts %d (%s)" % (i + 1, e["statement"]), "run": run})
            e["task"] = t["id"]
            written.append(path)
            opened.append(t)
    else:
        run = rec["item"]
        rel = "%s/facts/%s.json" % (REC_DIR, run)
        for i, d in enumerate(rec.get("differences", [])):
            if d["cover"] in ("partial", "none"):
                q = d["uncovered"] if d["cover"] == "partial" else d["question"]
                path, t = open_task(d.get("task") or job["task"], "u", "theory", q,
                                    {"record": rel, "entry": "difference %d" % (i + 1), "run": run, "cover": d["cover"]})
                d["opened"] = t["id"]
                written.append(path)
                opened.append(t)
    written.insert(0, _write(rel, rec))
    for t in opened:
        Q.enqueue(first_job(t))
    if job["kind"] == "fact":
        for cid in rec.get("bears_on_closed", []):
            Q.enqueue(closed_job(run, cid, rel))
    return written


def closed_job(run, cid, rel):
    tgt = "bs_optimizer/closed/inbox/%s_%s.md" % (re.sub(r"[^A-Za-z0-9.+-]", "-", run), re.sub(r"[^A-Za-z0-9.+-]", "-", cid))
    return Q.make("closed", "followup", task="NONE", source="records:closed:%s:%s" % (run, cid),
                  fields={"item": "%s:%s" % (run, cid), "why": "result %s (%s) bears on closed item %s: reopen it or keep it closed, with the reason" % (run, rel, cid),
                          "target": tgt}, write=[tgt])


def fact_job(run, task):
    kn = "bs_optimizer/active/gates/notes/%s_knowledge.md" % task if task not in (None, "NONE") else "-"
    return Q.make("knowledge", "fact", task=task or "NONE", source="records:fact:%s" % run,
                  fields={"item": run, "target": "bs_optimizer/knowledge/", "note": kn},
                  write=["bs_optimizer/knowledge/"] + ([kn] if kn != "-" else []))


# ---------------- debt, from fields ----------------
def _job_index():
    """Every job ever queued, by source and by (kind, item).  A job in failed/ or held/ also counts: it is the
    owner's (D26), so a failing job never breeds new jobs."""
    by_src, by_item = set(), set()
    for st in Q.STATES:
        for j in Q.jobs(None, st):
            if (j.get("result") or {}).get("state") in ("superseded",):
                continue
            by_src.add(j["source"])
            by_item.add((j["kind"], j["fields"].get("item")))
    return by_src, by_item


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
    for t in _load_dir("tasks"):
        if t.get("origin") and t.get("state") == "proposed" and "records:task:%s" % t["id"] not in by_src:
            role = "theory" if t.get("kind") == "theory" else "active"
            out.append((role, "REC-task-%s" % t["id"], "task %s opened from %s has no job: %s" % (t["id"], t["origin"].get("record"), t.get("question", "")[:120]),
                        "%s/tasks/%s.json" % (REC_DIR, t["id"])))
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


def job_for_debt(did):
    """The job a REC- debt line becomes: the record's own next job, never a free-text followup.  None for other ids."""
    if did.startswith("REC-task-"):
        t = C.read_json(rdir("tasks", did[len("REC-task-"):] + ".json"), None)
        return first_job(t) if t else None
    if did.startswith("REC-fact-"):
        run = did[len("REC-fact-"):]
        sc = C.read_json(rdir("scores", run + ".json"), None)
        return fact_job(run, sc.get("task")) if sc else None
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
