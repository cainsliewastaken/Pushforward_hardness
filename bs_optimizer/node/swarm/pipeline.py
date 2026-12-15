#!/usr/bin/env python3
"""The task pipeline by fields: draft -> audits -> revise or consolidate -> signed -> code -> code review.

Owner 2026-12-13: "no more string reading, use variables and booleans"; "so convert this" (the audit pipeline, which
decided pass or block from verdict lines in prose and had no code that queued audits at all).

Every fork in the pipeline ends its reply with one fenced ```record block holding JSON (runrec.parse).  The dispatcher
checks it field by field, writes it under bs_optimizer/records/pipeline/<task>/, applies the matching tasks.py event,
and the next job comes from a debt row (rows()), so a step with no job is debt the same cycle.

  draft / revise (author role):
    {"task": <id>, "contract": "<path written>", "needs_code": true|false, "runs": ["<label>", ...],
     revise only: "answers": [{"finding": "<role>.<n>", "fixed": "<path>:<line>" | "disputed": "<reason>"}],
                  "wording_only": true|false}
    The contract md5 is computed by code from the committed file.  A wording_only revision carries the roles that
    passed the previous text; any other revision is audited again by every audit role.
  audit (each audit role):
    {"task", "contract_md5": <32 hex>, "verdict": "pass"|"block"|"owner_question",
     "findings": [{"source": "<path>:<line>", "problem", "must": true|false}], "question": <owner_question only>}
    block needs a must finding, pass has none.  owner_question holds the whole task for the owner (HOLD_OWNER).
  code (code role): writes held/<task>/code_r<n>/ with an MD5SUMS file; record {"task", "dir": "held/<task>/code_r<n>/"}.
    The diff md5 is the md5 of that MD5SUMS file, computed by code.
  code_review (code role, another fork): {"task", "diff_md5", "verdict": "pass"|"fail", "findings": [...]}.

Consolidation and signing are code: when every audit role passed the current md5, the task goes CONSOLIDATED and
SIGNED in the same step.  Audit roles = the task's needed roles minus its author role and minus code.

Debt rows (each a field condition; the job it becomes is job_for_debt):
  PIPE-audit-<task>-<role>     DRAFTED/AUDITING, the role has no verdict on the current md5, no audit job for it
  PIPE-revise-<task>           AUDITED with a block on the current md5, no revise job for it
  PIPE-code-<task>             SIGNED (or CODE after a failed review) with needs_code, no code job for that round
  PIPE-review-<task>           CODE with a diff md5, no review of it
  PIPE-contract-<task>         DRAFTED.. with no contract path (a migrated task): the owner's, never a job
"""
import glob
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402
import tasks as K  # noqa: E402

KINDS = ("draft", "revise", "audit", "code", "code_review")
VERDICTS = {"pass": "PASS", "block": "BLOCK", "owner_question": "OWNER QUESTION"}
LABEL = re.compile(r"^[A-Za-z0-9_.+-]+$")
MD5 = re.compile(r"^[0-9a-f]{32}$")
REC_DIR = "bs_optimizer/records/pipeline"
PIPE_STATES = ("DRAFTED", "AUDITING", "AUDITED", "CONSOLIDATED", "SIGNED", "CODE", "CODE_PASS")


def author(t):
    return {"theory": "theory", "code": "code"}.get(t.get("kind"), "active")


def audit_roles(t):
    a = author(t)
    return [r for r in t.get("needed", []) if r not in (a, "code")]


def file_md5(rel):
    """md5 of a committed file's bytes, or None.  held/... paths resolve under the held directory."""
    fp = os.path.join(C.held(), rel[len("held/"):]) if rel.startswith("held/") else os.path.join(C.repo(), rel)
    try:
        with open(fp, "rb") as f:
            return hashlib.md5(f.read()).hexdigest()
    except OSError:
        return None


def _s(x):
    return isinstance(x, str) and bool(x.strip())


def _findings(rec, w="finding"):
    import runrec
    p, fs = [], rec.get("findings", [])
    if not isinstance(fs, list):
        return ["findings must be a list"]
    for i, f in enumerate(fs):
        if not isinstance(f, dict) or not _s(f.get("problem")) or not isinstance(f.get("must"), bool):
            p.append("%s %d: problem and must (true/false) are required" % (w, i + 1))
            continue
        p += runrec._source(f.get("source"), "%s %d" % (w, i + 1))
    return p


def _musts(rec):
    return [f for f in rec.get("findings", []) if isinstance(f, dict) and f.get("must")]


# ---------------- validation (forms) ----------------
LOOKUPS = re.compile(r"^#{1,4}[ \t]*Lookups\b", re.M)


def _read(rel):
    try:
        return open(os.path.join(C.repo(), rel), encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


def validate(job, rec):
    k, p = job["kind"], []
    if rec.get("task") != job["task"]:
        p.append("record task %r is not the job's task %r" % (rec.get("task"), job["task"]))
    if k in ("draft", "revise"):
        c = rec.get("contract")
        if c not in job["write"]:
            p.append("contract %r is not the job's write target %s" % (c, job["write"]))
        elif file_md5(c) is None:
            p.append("contract %s was not written" % c)
        if not isinstance(rec.get("needs_code"), bool):
            p.append("needs_code must be true or false")
        if file_md5(c or "") is not None and not LOOKUPS.search(_read(c)):
            # 2026-12-14 (hindsight check): 19 audit blocks were only "no '## Lookups' section" (R-H5, WORKER_GUIDE
            # section 4), each by up to three roles; its presence is checked here, its accuracy stays the audits'
            p.append("the contract has no '## Lookups' section (WORKER_GUIDE section 4: theory relied on, facts used, "
                     "tried before, movement history); audits would FAIL it (R-H5)")
        p += check_runs(rec.get("runs"))
        if file_md5(c or "") is not None:
            p += check_decision(rec, c, (C.read_json(C.p("out", job["id"] + ".snapidx"), {}) or {}).get("head"))
        tk = K.load(job["task"]) or {}
        if tk.get("kind", "experiment") == "experiment" and isinstance(rec.get("runs"), list) and not rec["runs"]:
            nr = rec.get("no_run")      # 2026-12-14 (CAPEST): a question answered by saved output needs no run
            nrp = os.path.expandvars(nr.replace("$SCRATCH", C.SCRATCH)) if isinstance(nr, str) and nr.strip() else ""
            if not nrp:
                p.append("an experiment contract lists at least one run spec, or names in no_run the saved output that answers it")
            elif not os.path.exists(nrp if os.path.isabs(nrp) else os.path.join(C.repo(), nrp)):
                p.append("no_run output %s does not exist" % nr)
            elif rec.get("needs_code"):
                p.append("no_run with needs_code true: code for a run that is not made")
        if k == "revise":
            if not isinstance(rec.get("wording_only"), bool):
                p.append("wording_only must be true or false")
            want = set(json.loads(job["fields"].get("musts") or "[]"))
            ans = rec.get("answers")
            if not isinstance(ans, list):
                p.append("answers must be a list")
                ans = []
            got = set()
            for i, a in enumerate(ans):
                if not isinstance(a, dict) or a.get("finding") not in want:
                    p.append("answer %d names no must finding of this revision (%s)" % (i + 1, sorted(want)))
                    continue
                if not (_s(a.get("fixed")) or _s(a.get("disputed"))):
                    p.append("answer %d: fixed (<path>:<line>) or disputed (<reason>)" % (i + 1))
                got.add(a["finding"])
            if want - got:
                p.append("must findings with no answer: %s" % sorted(want - got))
    elif k == "audit":
        if rec.get("contract_md5") != job["fields"].get("md5"):
            p.append("contract_md5 %r is not the job's %s" % (rec.get("contract_md5"), job["fields"].get("md5")))
        if rec.get("verdict") not in VERDICTS:
            p.append("verdict must be pass, block or owner_question")
        p += _findings(rec)
        if rec.get("verdict") == "block" and not _musts(rec):
            p.append("a block names at least one must finding")
        if rec.get("verdict") == "pass" and _musts(rec):
            p.append("a pass has no must finding")
        if rec.get("verdict") == "owner_question" and not _s(rec.get("question")):
            p.append("owner_question needs the question, with its context")
    elif k == "code":
        d = rec.get("dir")
        if d not in job["write"] or file_md5(str(d).rstrip("/") + "/MD5SUMS") is None:
            p.append("dir %r is not the job's code directory or has no MD5SUMS" % d)
        else:
            p += check_install(rec.get("install"), md5sums(d))
    elif k == "code_review":
        if rec.get("diff_md5") != job["fields"].get("md5"):
            p.append("diff_md5 %r is not the job's %s" % (rec.get("diff_md5"), job["fields"].get("md5")))
        if rec.get("verdict") not in ("pass", "fail"):
            p.append("verdict must be pass or fail")
        p += _findings(rec)
        if rec.get("verdict") == "fail" and not _musts(rec):
            p.append("a fail names at least one must finding")
        if rec.get("verdict") == "pass" and _musts(rec):
            p.append("a pass has no must finding")
    return p


# ---------------- applying records ----------------
def _rel(t, name):
    return "%s/%s/%s.json" % (REC_DIR, re.sub(r"[^A-Za-z0-9.+-]", "-", t["id"]), name)


def _ev(e, **kw):
    kw.update(ev=e, time=C.now())
    return kw


def _contract(t, rec, job):
    """A new contract text: md5 by code, then the contract event (voids audits not carried)."""
    md5 = file_md5(rec["contract"])
    prev = t.get("md5")
    busy = [l for l, s in (t.get("runs") or {}).items() if s in K.RUN_STATES[1:6]]
    if md5 != prev and busy and t.get("state") == "RUNNING":
        # 2026-12-14 (D1): a new text that lands while a run is not yet recorded waits for it, instead of a STUCK task;
        # rows() applies it once every run is FOLLOWED or back to unrun
        t["contract_pending"] = {"rec": {k: rec.get(k) for k in ("contract", "runs", "needs_code", "no_run", "wording_only")},
                                 "job": {"id": job["id"], "kind": job["kind"]}, "md5": md5, "waits_for": busy}
        t["next"] = "new contract %s (md5 %s) waits for runs %s to be recorded" % (rec["contract"], md5[:8], ", ".join(busy))
        return
    if md5 != prev:     # holds placed until the next text (coordinator, 2026-12-14) end with it
        t["blocked_on"] = [b for b in t.get("blocked_on") or [] if not str(b).startswith("until revise:")]
        t.pop("stopped", None)       # a new text answers the stop
        t["run_requires"] = [r for r in t.get("run_requires") or [] if not r.get("hold")]
    t.update(contract=rec["contract"], plan=[r["label"] for r in rec["runs"]], run_specs={r["label"]: r for r in rec["runs"]},
             no_run=(rec.get("no_run") or None) if not rec["runs"] else None)
    if not rec["needs_code"] and t.get("code") and (not t.get("installed") or t["no_run"]):
        # 2026-12-14 (BENCH.f1): a later text with no code clears a draft's code flag; (A1, request 3f2a) so does a
        # no_run text on a task whose code is installed: no run is made, so no code round is due
        t["code"] = False
        t["needed"] = [r for r in t.get("needed") or [] if r != "code"]
    if rec["needs_code"] and not t.get("code"):
        t["code"] = True
        if "code" not in t["needed"]:
            t["needed"].append("code")
    carried = []
    if job["kind"] == "revise" and rec.get("wording_only") and prev:
        carried = [r for r in audit_roles(t) if t["passed"].get(r) == prev]
        t.setdefault("carry_pending", {})[md5] = carried
    K.apply(t, _ev("contract", md5=md5, src=job["id"]))
    t["next"] = "audits of %s (md5 %s)%s" % (rec["contract"], md5[:8], "; carried %s" % carried if carried else "")
    _consolidate(t, job)


def _consolidate(t, job):
    """Consolidation and signing by code: every audit role passed the current md5 and none blocks."""
    if t["state"] not in ("DRAFTED", "AUDITING", "AUDITED") or not t.get("md5"):
        return
    roles = audit_roles(t)
    if not all(t["passed"].get(r) == t["md5"] for r in roles) or t.get("block"):
        return
    if t["state"] == "DRAFTED":
        K._to(t, "AUDITING", _ev("carried", src=job["id"]), "every audit role carried")
    t["passed"]["active"] = t["md5"]
    for r in ("active",):
        t["verdicts"].setdefault(r, "PASS")
    K._to(t, "CONSOLIDATED", _ev("consolidate", src=job["id"]), "every audit role (%s) passed %s" % (",".join(roles), t["md5"][:8]))
    K.apply(t, _ev("signed", src=job["id"]))
    t["next"] = "code round" if t.get("code") else "runs %s" % (t.get("plan") or "(none named)")


def apply(job, rec):
    """Apply a valid pipeline record to its task.  Returns the repo paths written."""
    t = K.load(job["task"])
    if not t:
        C.alarm("pipeline", "record of job %s names task %s, which is not in the store" % (job["id"], job["task"]))
        return []
    k = job["kind"]
    try:
        if k in ("draft", "revise"):
            if t["state"] == "PROPOSED":
                K._to(t, "DRAFTED", _ev("drafted", src=job["id"]), "draft job %s" % job["id"])
            _contract(t, rec, job)
            name = "%s_%s" % (k, t["md5"][:8])
        elif k == "audit":
            role = job["role"]
            K.apply(t, _ev("audit", role=role, verdict=VERDICTS[rec["verdict"]], md5=rec["contract_md5"], src=job["id"]))
            t.setdefault("findings", {})[role] = [dict(f, id="%s.%d" % (role, i + 1)) for i, f in enumerate(rec.get("findings", []))]
            if rec["verdict"] == "owner_question":
                t["owner_question"] = {"role": role, "question": rec["question"], "md5": rec["contract_md5"]}
            roles = audit_roles(t)
            if t["state"] == "AUDITING" and all(r in t["verdicts"] for r in roles) and t.get("block"):
                K._to(t, "AUDITED", _ev("audits_in", src=job["id"]), "BLOCK: revise job owed")
            _consolidate(t, job)
            name = "audit_%s_%s" % (role, rec["contract_md5"][:8])
        elif k == "code":
            dm = file_md5(rec["dir"].rstrip("/") + "/MD5SUMS")
            t["code_dir"] = rec["dir"]
            t["install_map"] = rec["install"]
            # 2026-12-14: BGPRIOR.u2 ran 21 code rounds that each restaged the refused code unchanged (diff ff6d5986);
            # every round met 'code_failed == diff_md5' and queued the next.  Restages are counted; see rows()
            same = dm == t.get("code_failed")
            t["code_restaged"] = (t.get("code_restaged", 0) if t.get("restaged_md5") == t["md5"] else 0) + 1 if same else 0
            t["restaged_md5"] = t["md5"]
            K.apply(t, _ev("code", diff_md5=dm, src=job["id"]))
            t["next"] = "code review of %s (%s)" % (rec["dir"], dm[:8])
            name = "code_%s" % dm[:8]
        elif k == "code_review":
            if rec["verdict"] == "pass":
                K.apply(t, _ev("code_pass", diff_md5=rec["diff_md5"], src=job["id"]))
                t["next"] = "install of %s" % t.get("code_dir")
            else:
                t["code_findings"] = [dict(f, id="code.%d" % (i + 1)) for i, f in enumerate(rec.get("findings", []))]
                t["code_failed"] = rec["diff_md5"]
                t["next"] = "code round answering the review of %s" % rec["diff_md5"][:8]
            name = "review_%s" % rec["diff_md5"][:8]
        else:
            return []
    except K.Illegal as e:
        K.save(t)
        C.alarm("pipeline", "task %s: %s record refused by the state machine: %s" % (t["id"], k, e))
        return []
    K.save(t)
    import runrec
    return [runrec._write(_rel(t, name), dict(rec, job=job["id"], role=job["role"], time=C.iso()))]


# ---------------- jobs ----------------
def _note(t, role):
    return "bs_optimizer/active/gates/notes/%s_%s.md" % (t["id"], role)


def audit_job(t, role):
    return Q.make(role, "audit", task=t["id"], source="records:audit:%s:%s:%s" % (t["id"], role, t["md5"]),
                  fields={"target": t["contract"], "md5": t["md5"], "note": _note(t, role)}, write=[_note(t, role)])


def revise_job(t):
    musts = [f for r in audit_roles(t) for f in (t.get("findings") or {}).get(r, []) if f.get("must")]
    block = "; ".join("%s %s: %s" % (f["id"], f["source"], f["problem"]) for f in musts)
    return Q.make(author(t), "revise", task=t["id"], source="records:revise:%s:%s" % (t["id"], t["md5"]),
                  fields={"target": t["contract"], "md5": t["md5"], "block": block[:3000],
                          "musts": json.dumps(sorted(f["id"] for f in musts))}, write=[t["contract"]])


def stopped_job(t):
    lab = t["stopped"]
    why = ("run %s exited %s (done.txt; its log $SCRATCH/hn_logs/node/%s.log), so the plan stops there (SWARM_SETUP L20): "
           "find the cause in the log, then either revise the contract (fix it; the rerun takes a new label, and later "
           "labels keep their order) or end the task with a no_run naming the saved output that answers it"
           % (lab, (t.get("exits") or {}).get(lab), lab))
    return Q.make(author(t), "revise", task=t["id"], source="records:stopped:%s:%s" % (t["id"], lab),
                  fields={"target": t["contract"], "md5": t["md5"], "block": why, "musts": "[]"}, write=[t["contract"]])


def runs_job(t):
    """Revise job for a contract with no run specs: the author adds them (no must findings to answer)."""
    why = ("the contract has no run specs in the record: add each run's label, the exact command run in "
           "bs_optimizer/bench/, stated minutes, GPU memory in MiB, gpu or cpu, and lane, in run order; change nothing else "
           "unless the command needs it")
    return Q.make(author(t), "revise", task=t["id"], source="records:revise:%s:%s" % (t["id"], t["md5"]),
                  fields={"target": t["contract"], "md5": t["md5"], "block": why, "musts": "[]"}, write=[t["contract"]])


def code_round(t):
    return 1 + sum(1 for h in t.get("history", []) if h.get("ev") == "code")


RESTAGE_MAX = 2      # code rounds that restage the refused code unchanged before the contract's author is asked


def code_job(t):
    n = code_round(t)
    d = "held/%s/code_r%02d/" % (t["id"], n)
    fix = "; ".join("%s %s: %s" % (f["id"], f["source"], f["problem"]) for f in t.get("code_findings", []) if f.get("must")) \
        if t.get("code_failed") else ""
    if fix and t.get("code_restaged"):
        fix = ("The last round staged the refused code unchanged (md5 %s). Change the code to answer each finding; if a "
               "finding cannot be met under the signed contract, say which and why in your reply. " % t["code_failed"][:8]) + fix
    return Q.make("code", "code", task=t["id"], source="records:code:%s:%s:r%d" % (t["id"], t["md5"], n),
                  fields={"target": d, "dir_abs": os.path.join(C.held(), d[len("held/"):]), "contract": t["contract"],
                          "fix": fix[:3000] or "-"}, write=[d])


def restaged_job(t):
    """The code author restaged the refused code RESTAGE_MAX times: the review's findings go to the contract's author."""
    fs = "; ".join("%s %s: %s" % (f["id"], f["source"], f["problem"]) for f in t.get("code_findings", []) if f.get("must"))
    why = ("the code review refused code %s and the code author staged it unchanged %d times, so the findings are not met "
           "under this contract: revise the contract so that the code can meet them (or so that they no longer apply, "
           "with the reason). Findings: %s" % (t["code_failed"][:8], t.get("code_restaged", 0), fs or "-"))
    return Q.make(author(t), "revise", task=t["id"], source="records:restaged:%s:%s:%s" % (t["id"], t["code_failed"], t["md5"]),
                  fields={"target": t["contract"], "md5": t["md5"], "block": why[:3500], "musts": "[]"}, write=[t["contract"]])


def review_job(t):
    return Q.make("code", "code_review", task=t["id"], source="records:review:%s:%s" % (t["id"], t["diff_md5"]),
                  fields={"target": t["code_dir"], "md5": t["diff_md5"], "note": _note(t, "code")}, write=[_note(t, "code")])


def rows(out, by_src):
    run_rows(out, by_src)
    for t in _tasks():
        st, tid = t.get("state"), t["id"]
        cp = t.get("contract_pending")
        if cp and not [l for l, s in (t.get("runs") or {}).items() if s in K.RUN_STATES[1:6]]:
            t.pop("contract_pending")
            if file_md5(cp["rec"]["contract"]) == cp["md5"]:
                _contract(t, cp["rec"], cp["job"])
            K.save(t)
            st = t.get("state")
        if st == "DONE" and t.get("merge_pending") and "records:merge:%s:%s" % (tid, t["merge_pending"]) not in by_src:
            out.append(("theory", "PIPE-merge-%s" % tid, "task %s: signed derivation %s not merged into THEORY.md" % (tid, t["contract"]),
                        t.get("contract") or "-"))
        if st == "RUNNING" and t.get("stopped") and "records:stopped:%s:%s" % (tid, t["stopped"]) not in by_src:
            out.append((author(t), "PIPE-stopped-%s" % tid, "task %s: plan stopped at %s (exit %s)" % (
                tid, t["stopped"], (t.get("exits") or {}).get(t["stopped"])), t["contract"]))
        if t.get("installed_files") and st not in ("DONE", "CLOSED") and resign_apply(t):
            K.save(t)
        rw = t.get("release_when")
        if rw and t.get("blocked_on"):
            # 2026-12-14 (D6, request b5dd): a hold that ends when another task reaches a state is released by code:
            # release_when = {"task", "state", "prefix"} drops the blocked_on entries starting with prefix
            o = K.load(rw["task"])
            if o and o.get("state") in K.ORDER and K.ORDER.index(o["state"]) >= K.ORDER.index(rw.get("state", "DONE")):
                t["blocked_on"] = [b for b in t["blocked_on"] if not str(b).startswith(rw.get("prefix", ""))]
                t.pop("release_when")
                t.setdefault("history", []).append({"ev": "released", "time": C.now(), "why": "%s reached %s" % (rw["task"], o["state"])})
                K.save(t)
        if st not in PIPE_STATES or t.get("blocked_on"):
            continue
        if not t.get("contract") or not t.get("md5"):
            if st in ("DRAFTED", "AUDITING", "AUDITED"):
                out.append(("coordinator", "PIPE-contract-%s" % tid, "task %s is %s with no contract path or md5 in its "
                            "record: name the contract file" % (tid, st), "SW/tasks/%s.json" % tid))
            continue
        if st == "DRAFTED" and t.get("kind", "experiment") == "experiment" and not t.get("run_specs") and not t.get("no_run"):
            # a contract from before the record format names no runs: its author adds them before any audit
            if "records:revise:%s:%s" % (tid, t["md5"]) not in by_src:
                out.append((author(t), "PIPE-runs-%s" % tid, "task %s: experiment contract with no run specs" % tid, t["contract"]))
            continue
        if st in ("DRAFTED", "AUDITING"):
            for r in audit_roles(t):
                if t["passed"].get(r) != t["md5"] and r not in t["verdicts"] and \
                        "records:audit:%s:%s:%s" % (tid, r, t["md5"]) not in by_src:
                    out.append((r, "PIPE-audit-%s-%s" % (tid, r), "task %s: no %s audit of md5 %s" % (tid, r, t["md5"][:8]),
                                t["contract"]))
        if st == "AUDITED" and t.get("block") and "records:revise:%s:%s" % (tid, t["md5"]) not in by_src:
            out.append((author(t), "PIPE-revise-%s" % tid, "task %s: blocked audits of %s and no revise job" % (tid, t["md5"][:8]),
                        t["contract"]))
        if st == "CODE" and t.get("code_failed") and t.get("code_failed") == t.get("diff_md5") and \
                t.get("code_restaged", 0) >= RESTAGE_MAX and "records:restaged:%s:%s:%s" % (tid, t["code_failed"], t["md5"]) not in by_src:
            out.append((author(t), "PIPE-restaged-%s" % tid, "task %s: code %s refused and restaged unchanged %d times" %
                        (tid, t["code_failed"][:8], t["code_restaged"]), t["contract"]))
        if t.get("code") and (st == "SIGNED" or (st == "CODE" and t.get("code_failed") == t.get("diff_md5")
                                                  and t.get("code_restaged", 0) < RESTAGE_MAX)) and \
                "records:code:%s:%s:r%d" % (tid, t["md5"], code_round(t)) not in by_src:
            out.append(("code", "PIPE-code-%s" % tid, "task %s: %s and no code job" %
                        (tid, "signed" if st == "SIGNED" else "code review failed"), t["contract"]))
        if st == "CODE" and t.get("diff_md5") and t.get("code_dir") and t.get("code_failed") != t["diff_md5"] and \
                "records:review:%s:%s" % (tid, t["diff_md5"]) not in by_src:
            out.append(("code", "PIPE-review-%s" % tid, "task %s: code %s has no review" % (tid, t["diff_md5"][:8]), t["code_dir"]))


def job_for_debt(did):
    if did.startswith("PIPE-merge-"):
        t = K.load(did[len("PIPE-merge-"):])
        return merge_job(t) if t and t.get("merge_pending") else None
    if did.startswith("PIPE-install-"):
        t = K.load(did[len("PIPE-install-"):])
        return install_job(t) if t else None
    if did.startswith("PIPE-run-"):
        for t in _tasks():
            for label in t.get("plan") or []:
                if did == "PIPE-run-%s-%s" % (t["id"], label) and not run_gate(t, label) and t["runs"].get(label) is None:
                    K.apply(t, _ev("notice", label=label))
                    K.save(t)
                    return run_job(t, label)
        return None
    if did.startswith("PIPE-stopped-"):
        t = K.load(did[len("PIPE-stopped-"):])
        return stopped_job(t) if t and t.get("stopped") else None
    if did.startswith("PIPE-restaged-"):
        t = K.load(did[len("PIPE-restaged-"):])
        return restaged_job(t) if t and t.get("code_restaged", 0) >= RESTAGE_MAX else None
    if did.startswith("PIPE-runs-"):
        t = K.load(did[len("PIPE-runs-"):])
        return runs_job(t) if t and t.get("md5") else None
    m = re.match(r"^PIPE-(audit|revise|code|review)-(.+)$", did)
    if not m:
        return None
    k, rest = m.groups()
    if k == "audit":
        tid, _, role = rest.rpartition("-")
        t = K.load(tid)
        return audit_job(t, role) if t and t.get("md5") else None
    t = K.load(rest)
    if not t:
        return None
    return {"revise": revise_job, "code": code_job, "review": review_job}[k](t)


def _tasks():
    import runrec
    return runrec.all_tasks()


# ---------------- run specs, install, run gate (2026-12-13, owner: "Do all 3 things ... runnable in the next 30 mins") ----
WHERE = ("gpu", "cpu")
BENCH = "bs_optimizer/bench/"
PROTECTED = {"bs_optimizer/bench/runq.sh", "bs_optimizer/bench/check_repro.sh", "bs_optimizer/bench/gate_check.py"}


EFFORT = ("small", "medium", "large")
NEEDED = {"theory": ("not_answered", "partly", "answered"),        # R-H0a: answerable by the theory?
          "knowledge": ("not_measured", "partly", "measured"),     # R-H0b: already measured, made or planned?
          "closed": ("not_tried", "tried")}                        # R-H0c: already tried?


def _line_ok(rel, n):
    """True if <rel> (repo path; held/... under held) has a non-blank line n."""
    fp = os.path.join(C.held(), rel[len("held/"):]) if rel.startswith("held/") else os.path.join(C.repo(), rel)
    try:
        ls = open(fp, encoding="utf-8", errors="replace").read().split("\n")
    except OSError:
        return False
    return isinstance(n, int) and 1 <= n <= len(ls) and bool(ls[n - 1].strip())


def check_decision(rec, contract, launch_head=None):
    """R-H00 and R-H0 as fields (owner 2026-12-13: a missing decision, effort or Needed? block is refused by code,
    before any auditor).  decision: {next, precision, effort: small|medium|large, effort_why, at};
    needed: {theory|knowledge|closed: {answer, at, cites: ["<path>:<line>", ...]}}.  'at' is the contract line where
    the item is written; every cite must be an existing non-blank line; any answer but the first ('not ...') cites."""
    p = []
    d = rec.get("decision")
    if not isinstance(d, dict):
        return ["decision is required: {next, precision, effort, effort_why, at} (R-H00)"]
    for f in ("next", "precision", "effort_why"):
        if not _s(d.get(f)):
            p.append("decision.%s is required (R-H00)" % f)
    if d.get("effort") not in EFFORT:
        p.append("decision.effort must be small, medium or large (R-H00)")
    # owner 2026-12-14: the decision is a choice in our step, a row of the design ledger (bench fixes exempt)
    if not str(rec.get("task", "")).startswith("BENCH") and str(d.get("design", "")) not in C.design_ids():
        p.append("decision.design must be the row of %s whose choice this result changes (got %r; R-H00, owner "
                 "2026-12-14)" % (C.DESIGN_FILE, d.get("design")))
    if not _line_ok(contract, d.get("at")):
        p.append("decision.at must be the contract line of the Decision block (%s)" % d.get("at"))
    nd = rec.get("needed")
    if not isinstance(nd, dict):
        return p + ["needed is required: the Needed? block's three answers (R-H0a-c)"]
    for role, opts in NEEDED.items():
        a = nd.get(role)
        if not isinstance(a, dict) or a.get("answer") not in opts:
            p.append("needed.%s.answer must be one of %s" % (role, list(opts)))
            continue
        if not _line_ok(contract, a.get("at")):
            p.append("needed.%s.at must be the contract line where it is answered (%s)" % (role, a.get("at")))
        cites = a.get("cites") or []
        if not isinstance(cites, list):
            p.append("needed.%s.cites must be a list" % role)
            continue
        if a["answer"] != opts[0] and not cites:
            p.append("needed.%s: '%s' cites the fact, note or closed entry (<path>:<line>)" % (role, a["answer"]))
        for ct in cites:
            path, _, ln = str(ct).rpartition(":")
            if not ln.isdigit() or not _cite_ok(path, int(ln), launch_head):
                p.append("needed.%s: cite %r is not an existing non-blank line (now or at the job's start, %s)" % (role, ct, launch_head or "-"))
    return p


BSO_REL = "bs_optimizer"


def _cite_ok(path, n, head=None):
    """2026-12-14: 38 drafts were refused on cites. Half named paths from bs_optimizer/ (theory/THEORY.md:152), the
    rest lines of THEORY.md that moved while the fork worked (it was committed 5 times in 45 min). A cite is good if
    the line is non-blank now, or was in the file at the commit the job started from; a path may omit bs_optimizer/."""
    cands = [path] + ([BSO_REL + "/" + path] if not path.startswith((BSO_REL + "/", "held/", "/")) else [])
    for rel in cands:
        if _line_ok(rel, n):
            return True
        if head and not rel.startswith(("held/", "/")):
            old = C.git("show", "%s:%s" % (head, rel), check=False)
            ls = old.split("\n") if old else []
            if 1 <= n <= len(ls) and ls[n - 1].strip():
                return True
    return False


def check_runs(runs):
    """runs: [{"label", "command", "minutes", "mem_mib", "where": gpu|cpu, "lane"}], in run order."""
    if not isinstance(runs, list):
        return ["runs must be a list of run specs"]
    p, seen = [], set()
    for i, r in enumerate(runs):
        w = "run %d" % (i + 1)
        if not isinstance(r, dict):
            p.append("%s: a run spec is an object {label, command, minutes, mem_mib, where, lane}" % w)
            continue
        if not isinstance(r.get("label"), str) or not LABEL.match(r["label"]) or r["label"] in seen:
            p.append("%s: label must be unique, [A-Za-z0-9_.+-]" % w)
        seen.add(r.get("label"))
        if not _s(r.get("command")) or "\n" in r["command"]:
            p.append("%s: command is one non-empty line, run in bs_optimizer/bench/" % w)
        else:
            import shlex
            try:
                tk = shlex.split(r["command"])
            except ValueError:
                tk = []
            iq = [k for k, x in enumerate(tk) if x == "runq.sh" or x.endswith("/runq.sh")]
            pre = [x for x in tk[:iq[0]] if not re.match(r"^(GATE|RUNQ_LOCK)=[A-Za-z0-9._/-]*$", x)] if iq else []
            if pre:     # BENCH.f3 (b), 2026-12-14: runq.sh starts its child under env -i (E6S, Tb.u2 lost YDEV/YLOSS/YSEED)
                p.append("%s: %r before runq.sh is lost (runq.sh clears the environment): only GATE=... or RUNQ_LOCK=... may "
                         "come first; put the variables after it, e.g. './runq.sh <label> env YDEV=cuda ./run.sh'" % (w, pre))
        if not isinstance(r.get("minutes"), (int, float)) or not 0 < r["minutes"] <= 24 * 60:
            p.append("%s: minutes is the stated run time (number > 0)" % w)
        if not isinstance(r.get("mem_mib"), int) or r["mem_mib"] < 0:
            p.append("%s: mem_mib is the stated GPU memory in MiB (integer, 0 for CPU)" % w)
        if r.get("where") not in WHERE:
            p.append("%s: where is gpu or cpu (Slurm runs are the owner's)" % w)
        if not isinstance(r.get("lane", 0), int) or not 0 <= r.get("lane", 0) <= 99:
            p.append("%s: lane is an integer 0-99" % w)
        if not isinstance(r.get("smoke", False), bool):
            p.append("%s: smoke is true or false" % w)
    return p


def md5sums(d):
    """{name: md5} from <dir>/MD5SUMS ('<md5>  <name>' per line, md5sum's own format)."""
    fp = os.path.join(C.held(), d[len("held/"):].rstrip("/"), "MD5SUMS") if d.startswith("held/") else None
    out = {}
    try:
        for l in open(fp, encoding="utf-8"):
            parts = l.split()
            if len(parts) == 2 and MD5.match(parts[0]):
                out[parts[1].lstrip("*")] = parts[0]
    except (OSError, TypeError):
        pass
    return out


def check_install(inst, sums):
    if not isinstance(inst, list) or not inst:
        return ["install must list {file, to} for every file to install (to under %s)" % BENCH]
    p = []
    for i, e in enumerate(inst):
        w = "install %d" % (i + 1)
        if not isinstance(e, dict) or e.get("file") not in sums:
            p.append("%s: file must be a name listed in MD5SUMS" % w)
            continue
        to = e.get("to")
        if not isinstance(to, str) or not to.startswith(BENCH) or ".." in to.split("/") or to in PROTECTED:
            p.append("%s: to must be a path under %s (not the gate machinery)" % (w, BENCH))
    return p


def merge_job(t):
    return Q.make("theory", "followup", task=t["id"], source="records:merge:%s:%s" % (t["id"], t["merge_pending"]),
                  fields={"item": "merge of %s" % t["id"], "target": "bs_optimizer/theory/THEORY.md",
                          "why": "signed derivation %s (md5 %s): put its statement into THEORY.md where it belongs, with "
                                 "the task id, and submit its fact to bs_optimizer/knowledge/inbox/" % (t["contract"], t["merge_pending"][:8])},
                  write=["bs_optimizer/theory/THEORY.md", "bs_optimizer/knowledge/inbox/"])


def install_job(t):
    return Q.make("code", "install", task=t["id"], source="records:install:%s:%s" % (t["id"], t["code_pass"]),
                  fields={"item": t["id"], "md5": t["code_pass"]}, write=[])


def runs_in_command():
    """Runs whose command is going: a runq lane lock held (legacy runs and wrappers) or a pipeline run whose log is newer
    than its launch with no done line.  2026-12-14: the install of D4.m1.u1 at 03:14 changed bench/ during tb_ce, whose
    provenance guard (whole bench/) then ended it with exit 5 after its work was done."""
    nd = os.environ.get("SWARM_NODE_DIR") or os.path.join(C.SCRATCH, "hn_logs", "node")   # as run_task.py
    hl = os.path.dirname(os.path.abspath(nd))
    out = [os.path.basename(p) for p in glob.glob(os.path.join(hl, "bso_runlock*")) if os.path.isdir(p)]
    try:
        done = open(os.path.join(nd, "done.txt"), errors="replace").read()
    except OSError:
        done = ""
    for f in glob.glob(C.p("runs", "*.json")):
        lab = os.path.basename(f)[:-5]
        r = C.read_json(f, {}) or {}
        lg = os.path.join(nd, lab + ".log")
        if r.get("launched") and os.path.exists(lg) and os.path.getmtime(lg) >= r["launched"] \
                and not re.search(r"^%s exit=" % re.escape(lab), done, re.M):
            out.append(lab)
    return out


def install(job):
    """Scripted install: staged files whose md5s match the reviewed MD5SUMS are copied to their bench paths, committed,
    and the task moves to INSTALLED.  Returns (state, message)."""
    import shutil
    import runrec
    t = K.load(job["task"])
    if not t or t.get("state") != "CODE_PASS":
        return "error", "task %s is not CODE_PASS" % job["task"]
    busy = runs_in_command()
    first = job.get("wait_since") or C.now()
    if busy:
        # 2026-12-14 (request 3f8c): while an install waits no run starts its command (drain_add; run_task waits), so
        # the runs in flight end and the install gets a window; it never forces under a live run
        job["wait_since"] = first
        drain_add(t["id"])
        if C.now() - first > 2 * 3600 and not job.get("wait_alarm"):
            job["wait_alarm"] = True
            C.alarm("pipeline", "install of %s has waited 2 h for runs %s" % (t["id"], busy[:4]))
        return "wait", "runs in progress (%s): an install now would change bench/ under them" % ", ".join(busy[:4])
    try:
        return _install(job, t)
    finally:
        drain_del(t["id"])


DRAIN = "install_drain.json"


def drain_add(tid):
    d = C.read_json(C.p(DRAIN), {}) or {}
    d.setdefault(tid, C.now())
    C.write_json(C.p(DRAIN), d)


def drain_del(tid):
    d = C.read_json(C.p(DRAIN), {}) or {}
    d.pop(tid, None)
    d = {k: v for k, v in d.items() if (K.load(k) or {}).get("state") == "CODE_PASS"}   # installs that ended elsewhere
    if d:
        C.write_json(C.p(DRAIN), d)
    elif os.path.exists(C.p(DRAIN)):
        os.remove(C.p(DRAIN))


def draining():
    """Installs waiting for runs to end (task -> since); empty when none."""
    d = C.read_json(C.p(DRAIN), {}) or {}
    return {k: v for k, v in d.items() if (K.load(k) or {}).get("state") == "CODE_PASS"}


def _install(job, t):
    import shutil
    import runrec
    d = t["code_dir"]
    if file_md5(d.rstrip("/") + "/MD5SUMS") != t["code_pass"]:
        return "error", "MD5SUMS of %s is not the reviewed %s" % (d, t["code_pass"][:8])
    sums, base = md5sums(d), os.path.join(C.held(), d[len("held/"):])
    probs = check_install(t.get("install_map"), sums)
    for e in t.get("install_map") or []:
        if not probs and file_md5(d.rstrip("/") + "/" + e["file"]) != sums[e["file"]]:
            probs.append("staged %s differs from MD5SUMS" % e["file"])
    if probs:
        return "error", "; ".join(probs)
    head0 = C.git("rev-parse", "HEAD", check=False).strip()
    done = {}
    for e in t["install_map"]:
        dst = os.path.join(C.repo(), e["to"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(base, e["file"]), dst)
        done[e["to"]] = sums[e["file"]]
    c = runrec.commit(sorted(done), "install: task %s code %s (reviewed %s)" % (t["id"], d, t["code_pass"][:8]))
    if c is not True:
        return "error", "install commit failed: %s" % c
    br = C.read_json(C.p("bench_reviewed.json"), {}) or {}
    if br.get("head") and head0.startswith(br["head"]):      # the install of reviewed code is not a new bench change
        br.update(head=C.git("rev-parse", "HEAD", check=False).strip(), time=C.iso(), job=job["id"], verdict="install of reviewed code")
        C.write_json(C.p("bench_reviewed.json"), br)
    t["installed_files"] = done
    K.apply(t, _ev("install", diff_md5=t["code_pass"], src=job["id"]))
    t["next"] = "runs %s" % t.get("plan")
    K.save(t)
    resign_others(t, done)
    return "ok", "installed %d files for %s" % (len(done), t["id"])


def resign_others(t, done):
    """An install that changes a file another live task installed stales that task's code signature (its runs are then
    refused).  Queue one code review per such task against the new file (2026-12-14: D4MSE's install of
    bench/d4_onestep.py refused D4.m1's runs, found only by the refusal)."""
    for o in _tasks():
        if o["id"] == t["id"] or o.get("state") in ("DONE", "CLOSED") or not o.get("installed_files"):
            continue
        hit = sorted(f for f, m in o["installed_files"].items() if f in done and done[f] != m)
        if not hit:
            continue
        src = "records:resign:%s:%s" % (o["id"], ",".join(done[f][:8] for f in hit))
        note = "bs_optimizer/active/gates/notes/%s_code.md" % o["id"]
        why = ("the install of task %s changed %s, which task %s installed (%s); review %s against the new file%s: does every path "
               "its signed runs take behave as before? Append a section ending in one line RESIGN: PASS <new md5s> or RESIGN: FAIL "
               "<finding>" % (t["id"], ", ".join(hit), o["id"], ", ".join(o["installed_files"][f][:8] for f in hit), o["id"],
                              "s" if len(hit) > 1 else ""))
        j = Q.make("code", "followup", task=o["id"], source=src, fields={"item": "re-sign of %s" % o["id"], "target": note, "why": why},
                   write=[note])
        if not Q.find(j["id"])[0] and src not in {x["source"] for st in Q.STATES for x in Q.jobs("code", st)}:
            Q.enqueue(j)


_RESIGN = re.compile(r"^RESIGN:\s*(PASS|FAIL)\b(.*)$", re.M)


def resign_apply(t):
    """2026-12-14 (E9R.u1, request c561): read the last RESIGN line of the task's code note. PASS rebinds each installed
    file whose current md5 is listed on it (an md5 that is no longer current changes nothing) and drops run_requires
    holds marked until_resign once no installed file differs; FAIL records the finding as a block a new text clears.
    Returns True if the record changed."""
    stale = {f: m for f, m in (t.get("installed_files") or {}).items() if file_md5(f) != m}
    if not stale:
        return _drop_resign_holds(t)
    note = os.path.join(C.repo(), "bs_optimizer/active/gates/notes/%s_code.md" % t["id"])
    if not os.path.isfile(note):
        return False
    ms = list(_RESIGN.finditer(open(note, errors="replace").read()))
    if not ms:
        return False
    verdict, rest = ms[-1].group(1), ms[-1].group(2)
    if verdict == "FAIL":
        b = "until revise: re-sign FAIL: %s" % rest.strip()[:200]
        if b not in (t.get("blocked_on") or []):
            t["blocked_on"] = (t.get("blocked_on") or []) + [b]
            return True
        return False
    listed = set(re.findall(r"\b[0-9a-f]{32}\b", rest))
    ch = False
    for f in stale:
        cur = file_md5(f)
        if cur and cur in listed:
            t["installed_files"][f] = cur
            t.setdefault("history", []).append({"ev": "resigned", "time": C.now(), "why": "%s rebound to %s by RESIGN: PASS" % (f, cur[:8])})
            ch = True
    return _drop_resign_holds(t) or ch


def _drop_resign_holds(t):
    if any(file_md5(f) != m for f, m in (t.get("installed_files") or {}).items()):
        return False
    rr = t.get("run_requires") or []
    keep = [r for r in rr if not r.get("until_resign")]
    if len(keep) == len(rr):
        return False
    t["run_requires"] = keep
    return True


def owner_yes(ref):
    return any(y.get("ref") == ref for y in C.read_jsonl(C.p("owner", "yes.jsonl")))


def run_gate(t, label):
    """Every reason the run may not start, from fields only ([] = open).  Checked when the launch job is made and
    again by run_task.py right before the command runs."""
    p = []
    if t.get("state") not in ("SIGNED", "INSTALLED", "RUNNING"):
        p.append("task %s is %s (needs SIGNED, or INSTALLED for code)" % (t["id"], t.get("state")))
    if not t.get("md5") or file_md5(t.get("contract") or "") != t["md5"]:
        p.append("contract %s changed since it was signed" % t.get("contract"))
    roles = audit_roles(t)
    if any(t["passed"].get(r) != t.get("md5") for r in roles):
        p.append("not every audit role (%s) passed md5 %s" % (",".join(roles), (t.get("md5") or "-")[:8]))
    if t.get("code"):
        if not t.get("installed") or t["installed"] != t.get("code_pass"):
            p.append("code is not installed as reviewed")
        for f, m in (t.get("installed_files") or {}).items():
            if file_md5(f) != m:
                p.append("installed file %s changed since install" % f)
    plan, spec = t.get("plan") or [], (t.get("run_specs") or {}).get(label)
    if label not in plan or not spec:
        p.append("run %s is not in the signed plan" % label)
        return p
    for prev in plan[:plan.index(label)]:
        st = t["runs"].get(prev)
        if st is None or K.RUN_STATES.index(st) < K.RUN_STATES.index("FACT"):
            p.append("earlier run %s has no fact yet (%s)" % (prev, st))
        elif str((t.get("exits") or {}).get(prev, "0")) != "0":
            p.append("earlier run %s exited %s: the plan stops there (revise or close)" % (prev, t["exits"][prev]))
    for rq in t.get("run_requires") or []:
        if rq.get("labels") and label not in rq["labels"]:
            continue                    # a hold of named labels only (2026-12-14, D1: d1_ehat_r27 alone)
        if rq.get("hold"):
            p.append("run %s is held: %s" % (label, rq["hold"]))
        if rq.get("task"):
            o, want = K.load(rq["task"]), rq.get("state", "DONE")
            ok = bool(o) and o.get("state") in K.ORDER and K.ORDER.index(o["state"]) >= K.ORDER.index(want) \
                and o.get("state") not in ("HELD",)
            if not ok:
                p.append("needs task %s at %s (now %s)" % (rq["task"], want, o.get("state") if o else "missing"))
        if rq.get("owner") and not owner_yes("task:%s" % t["id"]):
            p.append("needs the owner's yes: %s (swarm answer)" % rq["owner"])
    return p


def run_job(t, label):
    s = t["run_specs"][label]
    return Q.make("code", "run_launch", task=t["id"], source="records:run:%s:%s:%s" % (t["id"], label, t["md5"]),
                  fields={"gate": t["id"], "label": label, "lane": str(s.get("lane", 0)), "minutes": str(s["minutes"]),
                          "mem_mib": str(s["mem_mib"]), "where": s["where"], "item": label}, write=[])


def task_of_label(label):
    for t in _tasks():
        if label in (t.get("plan") or []):
            return t["id"]
    return "NONE"


def run_rows(out, by_src):
    if draining():
        return                     # an install is waiting for the runs in flight: no new launch until it is in
    for t in _tasks():
        if t.get("blocked_on"):
            continue
        if t.get("state") == "CODE_PASS" and t.get("install_map") and \
                "records:install:%s:%s" % (t["id"], t["code_pass"]) not in by_src:
            out.append(("code", "PIPE-install-%s" % t["id"], "task %s: reviewed code %s not installed" % (t["id"], (t["code_pass"] or "")[:8]),
                        t.get("code_dir") or "-"))
        if t.get("state") not in ("SIGNED", "INSTALLED", "RUNNING") or (t.get("code") and t.get("state") == "SIGNED"):
            continue
        for label in t.get("plan") or []:
            if t["runs"].get(label) is None and "records:run:%s:%s:%s" % (t["id"], label, t["md5"]) not in by_src \
                    and not run_gate(t, label):
                out.append(("code", "PIPE-run-%s-%s" % (t["id"], label), "task %s: run %s passes the gate and is not launched" % (t["id"], label),
                            t["contract"]))
                break                      # one run at a time per task, in plan order


def register(d):
    d.SCRIPTS["install"] = install
