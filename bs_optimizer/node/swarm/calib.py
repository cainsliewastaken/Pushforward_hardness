#!/usr/bin/env python3
"""Calibration in code (SPEC_r2 §2j = r1 L185-189 + r2; r3 M3).  No model decides a grade.

  request(role, cases, cases_file)  the role's expert is marked uncalibrated (its jobs wait: swarmd.expert_of) and
                    the cases are shuffled into batches of about BATCH (owner 2026-12-08, "middle option"); each batch
                    is its own calib_answer job, so a fresh fork of the expert answers it (it reads only the blind
                    cases and fixtures: jobq CALIB_ANSWER_DENY, guard 'deny-secret' in every mode; never keys), then a
                    scripted calib_grade job that depends on all of them.
  calib_grade       (scripted, never forked) joins the batches' relays and runs held/calib_keys/script/grade_calib.py:
                    exit 0 PASS -> roster_state calib True, the role's calib_pending cleared;
                    exit 1 FAIL / 2 REVIEW -> owner-queue item with the grader's output path; the role stays waiting.
                    grade_calib.py refuses keys marked UNCHECKED (the owner's check, D38 in debt_extra).
  CTX_LIMIT         (limits.json, QN4; unset = off) an expert whose recorded context size exceeds it gets a
                    recalibration item.
Keys stay outside the repo; this file only calls the grader.  Test hook: SWARM_GRADER.
Usage: calib.py --help | request <role> <cases> <cases_file> | --selftest
"""
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402


def grader():
    # 2026-12-13 (owner: "Fix calibration first"): the field grader; the keys stay in held/calib_keys
    return os.environ.get("SWARM_GRADER") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "calib_grade.py")


BATCH = 5     # about 5 cases per fresh fork (owner 2026-12-08)


def batches(cases, size=BATCH, rng=random):
    """Comma list -> shuffled batches of near-equal size, about `size` each."""
    cl = [c for c in cases.split(",") if c]
    rng.shuffle(cl)
    n = max(1, -(-len(cl) // size))
    return [cl[i::n] for i in range(n)]


def relay_of(ids):
    """The joined answers of the calib_answer jobs `ids` (space-separated), or (None, the id with no answer)."""
    parts = []
    for aid in ids.split():
        res = C.read_json(C.p("out", aid + ".json"), {}) or {}
        txt = res.get("result", "")
        if not txt.strip():
            return None, aid
        parts.append(txt.strip("\n"))
    return "\n".join(parts) + "\n", None


def request(role, cases, cases_file):
    import swarmd
    sid = swarmd.expert_of(role)[0]
    if not sid:
        C.alarm("calib", "no expert for role %s" % role)
        return None
    swarmd.set_rstate(sid, calib=False)
    ans = [Q.make(role, "calib_answer", source="calib_req:%s" % role, fields={"cases": ",".join(b), "cases_file": cases_file},
                  read=cases_file.split(), write=[]) for b in batches(cases)]
    ids = [a["id"] for a in ans]
    g = Q.make(role, "calib_grade", source="calib_req:%s" % role, fields={"item": " ".join(ids), "cases": cases, "expert": sid},
               write=[], deps=ids)
    for j in ans + [g]:
        ok, why = Q.enqueue(j)
        if not ok:
            C.alarm("calib", "calib job refused: %s" % why)
            return None
    C.owner_item("calib", "role %s recalibration started on cases %s in %d batches (its jobs wait until PASS)" % (role, cases, len(ids)),
                 "calib:%s:%s" % (role, ids[0]))
    return " ".join(ids), g["id"]


def grade_job(job):
    import swarmd
    ids = job["fields"]["item"]
    aid = ids.split()[0]
    relay, missing = relay_of(ids)
    if relay is None:
        return "error", "no relay text from %s" % missing
    os.makedirs(C.p("calib"), exist_ok=True)
    rp = C.p("calib", aid + ".relay")
    open(rp, "w").write(relay)
    gr = grader()
    r = subprocess.run(([sys.executable, "-I", gr] if gr.endswith(".py") else [gr]) + [rp, "--role", job["role"], "--cases", job["fields"]["cases"]],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    outp = C.p("calib", aid + ".grade.txt")
    open(outp, "w").write(r.stdout.decode(errors="replace"))
    verdict = {0: "PASS", 1: "FAIL", 2: "REVIEW"}.get(r.returncode, "ERROR")
    C.append_jsonl(C.p("calib", "results.jsonl"), {"time": C.now(), "role": job["role"], "expert": job["fields"]["expert"],
                                                    "answer_job": ids, "cases": job["fields"]["cases"], "verdict": verdict, "out": outp})
    if verdict == "PASS":
        swarmd.set_rstate(job["fields"]["expert"], calib=True, calib_time=C.now(), calib_cases=job["fields"]["cases"])
        try:
            os.unlink(C.p("calib_pending", job["role"]))
        except OSError:
            pass
        return "ok", "PASS"
    C.owner_item("calib_" + verdict.lower(), "CALIB %s role %s (cases %s): %s" % (verdict, job["role"], job["fields"]["cases"], outp),
                 "calibres:%s" % aid)
    return ("ok", verdict) if verdict in ("FAIL", "REVIEW") else ("error", "grader exit %s" % r.returncode)


def ctx_check():
    lim = C.limits().get("CTX_LIMIT")
    if not lim:
        return []
    out = []
    last = {}
    for e in C.read_jsonl(C.p("expert_size.jsonl")):
        last[e.get("role")] = e
    for role, e in last.items():
        if (e.get("tokens") or 0) > lim:
            C.owner_item("recalib", "expert %s (%s) context %s tokens > CTX_LIMIT %s: recalibration owed" % (role, (e.get("expert") or "")[:8], e["tokens"], lim),
                         "ctx:%s:%s" % (role, e.get("head")))
            out.append(role)
    return out


def register(d):
    d.SCRIPTS["calib_grade"] = grade_job


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "request" and len(a) == 4:
        print(request(a[1], a[2], a[3]))
        sys.exit(0)
    if a[0] == "--selftest":
        sys.exit(subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_calib.py")]))
    print("calib.py: bad arguments (see --help)", file=sys.stderr)
    sys.exit(2)
