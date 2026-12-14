import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
R = os.environ["SWARM_REPO"]
REAL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # bs_optimizer/node
shutil.copy(os.path.join(REAL, "commit_own.sh"), os.path.join(R, "bs_optimizer/node/commit_own.sh"))
import common as C, jobq as Q, forms as F, runrec as RR, sources as S, swdebt as SD, tasks as K
T = _env.Tally("runrec")
C.ensure_dirs()
for rel, txt in (("bs_optimizer/runs/r1_out.txt", "loss 0.5\nheld 0.25\nmore\n"), ("bs_optimizer/theory/THEORY.md", "# theory\nstatement A\nstatement B\n"),
                 ("bs_optimizer/knowledge/facts/DF1.md", "fact DF1\n")):
    os.makedirs(os.path.dirname(os.path.join(R, rel)), exist_ok=True); open(os.path.join(R, rel), "w").write(txt)
_env.commit("fixtures")
SRC = "bs_optimizer/runs/r1_out.txt:2"


def blk(o):
    return "prose\n```record\n%s\n```\n" % json.dumps(o)


sj = Q.make("theory", "score_judgement", task="TK", source="after_run:r1@x", fields={"labels": "r1", "run": "r1"},
            write=["bs_optimizer/active/gates/notes/TK_theory.md"])
T.ok(not Q.check(sj), "score job with the record template passes the job check (%s)" % Q.check(sj))
hit = {"id": "p1", "quantity": "held", "predicted": 0.25, "measured": 0.25, "source": SRC, "hit": True}
miss_t = {"id": "p2", "quantity": "loss", "predicted": 0.3, "measured": 0.5, "source": SRC, "hit": False,
          "miss": {"action": "task", "kind": "experiment", "cause": "readout", "question": "is the loss readout at TF32 off?"}}
miss_n = {"id": "p3", "quantity": "x", "predicted": 1, "measured": 2, "source": SRC, "hit": False,
          "miss": {"action": "no_task", "reason": "prediction used the wrong seed; superseded by p2"}}
contra = {"statement": "bs_optimizer/theory/THEORY.md:2", "result": "loss 0.5", "question": "does statement A hold at this state?"}
good = {"run": "r1", "predictions": [hit, miss_t, miss_n], "contradicts": [contra]}

# parse
T.ok(RR.validate(sj, "no block") == ["the reply needs exactly one ```record block (found 0)"], "no record block is refused")
T.ok("exactly one" in RR.validate(sj, blk(good) + blk(good))[0], "two record blocks are refused")
T.ok("not JSON" in RR.validate(sj, "```record\n{bad\n```")[0], "bad JSON is refused")
T.ok(RR.validate(sj, blk(good)) == [], "valid score record passes (%s)" % RR.validate(sj, blk(good)))
T.ok(F.validate(dict(sj, output="score"), blk(good), R) == [], "forms.validate uses the record for score jobs")


def bad(mod, want, what):
    rec = json.loads(json.dumps(good)); mod(rec)
    pr = RR.validate(sj, blk(rec))
    T.ok(any(want in x for x in pr), "%s (%s)" % (what, pr))


bad(lambda r: r.update(run="r2"), "not the job's run", "record for another run is refused")
bad(lambda r: r["predictions"][1].pop("miss"), "a miss needs miss.action", "a miss with no follow-up is refused")
bad(lambda r: r["predictions"][1]["miss"].pop("question"), "miss.question", "a miss task with no question is refused")
bad(lambda r: r["predictions"][1]["miss"].update(kind="vibes"), "miss.kind", "miss kind must be theory or experiment")
bad(lambda r: r["predictions"][1]["miss"].update(cause="path"), "per-step causes", "cause path before the per-step causes is refused")
bad(lambda r: r["predictions"][2]["miss"].pop("reason"), "needs a reason", "no_task without a reason is refused")
bad(lambda r: r["predictions"][0].update(hit="yes"), "hit must be true or false", "hit must be a boolean")
bad(lambda r: r["predictions"][0].update(source="bs_optimizer/runs/nope.txt:1"), "does not exist", "a source file that does not exist is refused")
bad(lambda r: r["predictions"][0].update(source=SRC[:-1] + "9"), "has 3 lines", "a source line past the end is refused")
bad(lambda r: r["predictions"][0].update(miss=miss_n["miss"]), "a hit has no miss", "a hit with a miss entry is refused")
bad(lambda r: r["contradicts"][0].pop("question"), "question is required", "a contradiction with no question is refused")
bad(lambda r: r.update(predictions=[]), "needs predictions", "an empty score record is refused")
bad(lambda r: r.update(not_scorable="smoke"), "not_scorable", "not_scorable with predictions is refused")
okp = dict(good, predictions=[dict(miss_t, miss=dict(miss_t["miss"], cause="path", per_step_ruled_out=["code", "readout", "estimator", "target"]))])
T.ok(RR.validate(sj, blk(okp)) == [], "cause path after all four per-step causes passes")
T.ok(RR.validate(sj, blk({"run": "r1", "not_scorable": "smoke run, no prediction", "predictions": []})) == [], "not_scorable alone passes")

# apply: record written, tasks opened, first jobs queued, committed
paths = RR.apply(sj, blk(good))
RR.commit(paths, "records: test")
rec = C.read_json(os.path.join(R, "bs_optimizer/records/scores/r1.json"))
T.ok(rec and rec["job"] == sj["id"] and rec["task"] == "TK", "score record written with job and task")
tasks = sorted(os.listdir(C.p("tasks")))
T.ok(tasks == ["TK.c1.json", "TK.m1.json"], "one task per miss-with-task and per contradiction, none for no_task (%s)" % tasks)
tm = K.load("TK.m1")
T.ok(tm["kind"] == "experiment" and tm["state"] == "PROPOSED" and tm["origin"]["cause"] == "readout" and tm["reviewed"] is None, "miss task fields")
T.ok(rec["predictions"][1]["miss"]["task"] == "TK.m1" and rec["contradicts"][0]["task"] == "TK.c1", "record points at the tasks it opened")
dj = [j for j in Q.jobs(None, "pending") if j["source"].startswith("records:task:")]
T.ok(sorted((j["role"], j["kind"], j["task"]) for j in dj) == [("active", "draft", "TK.m1"), ("theory", "draft", "TK.c1")], "experiment task -> active draft, theory task -> theory draft (%s)" % [(j["role"], j["task"]) for j in dj])
T.ok(all(not Q.check(j) for j in dj), "the draft jobs pass the job check")
log = subprocess.check_output(["git", "-C", R, "log", "-1", "--name-only", "--format=%s"]).decode()
T.ok("records/scores/r1.json" in log, "score record committed; tasks live in the task store, not the repo")
T.ok(RR.apply(sj, blk(good)) and bool(K.load("TK.m2")), "a second miss task gets the next id")
os.remove(K.path("TK.m2")); os.remove(K.path("TK.c2"))
for j in Q.jobs(None, "pending"):
    if j["task"] in ("TK.m2", "TK.c2"):
        Q.move(j, "pending", "failed", "test", result={"state": "superseded"})

# debt from fields
def rows():
    o = []; RR.rows(o); return o


r = rows()
T.ok([x[1] for x in r] == ["REC-fact-r1"], "tasks with jobs owe nothing; a scored run with no fact record or job owes knowledge (%s)" % [x[1] for x in r])
fj = RR.job_for_debt("REC-fact-r1")
T.ok(fj["kind"] == "fact" and fj["fields"]["item"] == "r1" and fj["role"] == "knowledge" and not Q.check(fj), "REC-fact becomes a fact job")
Q.enqueue(fj)
T.ok(not rows(), "a fact job for the run clears REC-fact")
mj = [j for j in Q.jobs(None, "pending") if j["task"] == "TK.m1"][0]
Q.move(mj, "pending", "failed", "test", result={"state": "bad_form"})
T.ok(not rows(), "a failed draft job is the owner's (D26): no new debt, no new job")
os.remove(Q.path("active", "failed", mj["id"]))
T.ok([x[1] for x in rows()] == ["REC-task-TK.m1"], "a record task with no job at all owes its role")
tj = RR.job_for_debt("REC-task-TK.m1")
T.ok(tj["role"] == "active" and tj["kind"] == "draft" and tj["source"] == "records:task:TK.m1", "REC-task becomes the task's draft job")

# the dispatcher path: swdebt writes the line, sources turns it into the record's own job
SD.write()
T.ok("REC-task-TK.m1" in open(C.p("debt", "DEBT_active.txt")).read(), "swdebt writes the REC line to the role's debt file")
S.cycle()
T.ok(any(j["source"] == "records:task:TK.m1" for j in Q.jobs("active", "pending")), "sources makes the draft job from the REC line")
T.ok(not any(j["source"].startswith("debt:REC") for st in Q.STATES for j in Q.jobs(None, st)), "no free-text followup is made for a REC line")
SD.write(); S.cycle()
T.ok(len([j for j in Q.jobs("active", "pending") if j["source"] == "records:task:TK.m1"]) == 1, "no duplicate next cycle")

# a record task's draft ending ok moves it to drafted
dj = [j for j in Q.jobs("active", "pending") if j["source"] == "records:task:TK.m1"][0]
S.on_end(dj, "ok")
T.ok(K.load("TK.m1")["state"] == "PROPOSED", "a draft job's end alone moves nothing: its record does (pipeline.py)")
os.makedirs(os.path.dirname(os.path.join(R, dj["write"][0])), exist_ok=True); open(os.path.join(R, dj["write"][0]), "w").write("contract\n")
DEC = {"decision": {"next": "which X", "precision": "5%", "effort": "small", "effort_why": "one run", "at": 1},
       "needed": {"theory": {"answer": "not_answered", "at": 1}, "knowledge": {"answer": "not_measured", "at": 1},
                  "closed": {"answer": "not_tried", "at": 1}}}
RR.apply(dj, blk({"task": "TK.m1", "contract": dj["write"][0], **DEC, "needs_code": False, "runs": []}))
T.ok(K.load("TK.m1")["state"] == "DRAFTED" and K.load("TK.m1")["contract"] == dj["write"][0], "the draft record moves the task to DRAFTED with its contract path")

# fact records
fk = Q.make("knowledge", "fact", task="TK", source="after_run:r1@x", fields={"item": "r1", "target": "bs_optimizer/knowledge/", "note": "-"},
            write=["bs_optimizer/knowledge/"])
T.ok(not Q.check(fk), "fact job with the record template passes the job check")
tk = K.new("TK"); tk["state"] = "DRAFTED"; K.save(tk)
fgood = {"item": "r1", "outcome": "fact", "facts": [{"id": "DF1", "values": [{"name": "held", "value": 0.25, "source": SRC}]}],
         "differences": [{"question": "why is held below the batch value?", "cover": "partial", "task": "TK", "uncovered": "the CE case"},
                         {"question": "why does seed 7 differ?", "cover": "none", "task": None, "uncovered": "all of it"},
                         {"question": "known", "cover": "full", "task": "TK"}],
         "bears_on_closed": ["C11"]}
T.ok(RR.validate(fk, blk(fgood)) == [], "valid fact record passes (%s)" % RR.validate(fk, blk(fgood)))


def fbad(mod, want, what):
    r_ = json.loads(json.dumps(fgood)); mod(r_)
    pr = RR.validate(fk, blk(r_))
    T.ok(any(want in x for x in pr), "%s (%s)" % (what, pr))


fbad(lambda r_: r_["facts"][0].update(id="DF9"), "not written", "a fact whose file is missing is refused")
fbad(lambda r_: r_["facts"][0]["values"][0].pop("source"), "source must be", "a fact value without a source is refused")
fbad(lambda r_: r_["differences"][0].update(task="NOPE"), "has no record", "a cover naming a task with no record is refused")
fbad(lambda r_: r_["differences"][0].pop("uncovered"), "what is left", "a partial cover must say what is left")
fbad(lambda r_: r_["differences"][1].update(cover="maybe"), "cover", "cover must be full, partial or none")
fbad(lambda r_: r_.update(outcome="not_new", facts=[]), "needs a reason", "not_new needs a reason")
fbad(lambda r_: r_.update(outcome="not_new", reason="held", existing="DF7"), "existing", "not_new must name an existing fact")
T.ok(RR.validate(fk, blk({"item": "r1", "outcome": "not_a_result", "reason": "smoke"})) == [], "not_a_result with a reason passes")
RR.commit(RR.apply(fk, blk(fgood)), "records: fact")
T.ok(os.path.exists(os.path.join(R, "bs_optimizer/records/facts/r1.json")), "fact record written")
us = sorted(n for n in os.listdir(C.p("tasks")) if ".u" in n)
T.ok(us == ["TK.u1.json", "TK.u2.json"], "the partial and the uncovered difference each open a task, the full cover none (%s)" % us)
T.ok(K.load("TK.u1")["question"] == "the CE case", "a partial cover's task asks what is left")
cj = [j for j in Q.jobs("closed", "pending") if j["source"] == "records:closed:r1:C11"]
T.ok(len(cj) == 1 and not Q.check(cj[0]), "a closed item named goes to the closed role")
T.ok(not [x for x in rows() if x[1].startswith("REC-closed")], "the closed job clears REC-closed")

# jobs never write records
bad_j = Q.make("knowledge", "followup", task="TK", source="debt:x", fields={"item": "i", "why": "w", "target": "bs_optimizer/records/tasks/TK.json"},
               write=["bs_optimizer/records/tasks/TK.json"])
T.ok("dispatcher only" in (Q.check(bad_j) or ""), "a job writing records/ is refused")

# ---- closed: a result naming a closed item -> closed_review record; reopen opens a task
cj = [j for j in Q.jobs("closed", "pending") if j["source"] == "records:closed:r1:C11"][0]
T.ok(cj["kind"] == "closed_review" and not Q.check(cj), "closed item -> closed_review job")
T.ok(RR.validate(cj, blk({"item": "r1:C11", "decision": "reopen", "reason": "new evidence"})) != [], "a reopen without kind and question is refused")
T.ok(RR.validate(cj, blk({"item": "r1:C11", "decision": "keep_closed"})) != [], "keep_closed without a reason is refused")
reo = {"item": "r1:C11", "decision": "reopen", "reason": "r1 shows the two codes differ at refresh", "kind": "experiment", "question": "does re-sorting v explain the gap?"}
T.ok(RR.validate(cj, blk(reo)) == [], "valid reopen passes")
RR.apply(cj, blk(reo))
T.ok(K.load("C11.r1") and K.load("C11.r1")["state"] == "PROPOSED", "a reopen opens a task")
T.ok(any(j["source"] == "records:task:C11.r1" for j in Q.jobs("active", "pending")), "the reopened task gets its draft job")

# ---- active: every PROPOSED task without a blocker has a job; blocked ones do not
for tid, blk_on in (("PA", []), ("PB", ["owner ruling"])):
    x = K.new(tid); x.update(question="q " + tid, kind="experiment", blocked_on=blk_on, reviewed={"date": "d"}); x["history"].append({"to": "PROPOSED", "time": C.now()}); K.save(x)
ids = [x[1] for x in rows()]
T.ok("REC-task-PA" in ids and "REC-task-PB" not in ids, "an unblocked PROPOSED task with no job owes active; a blocked one does not (%s)" % ids)
pj = RR.job_for_debt("REC-task-PA")
T.ok(pj["role"] == "active" and pj["kind"] == "draft" and not Q.check(pj), "its job is the draft")
old = Q.make("active", "followup", task="PA", source="debt:old", fields={"item": "i", "why": "w", "target": "-"}); old["created"] = C.now() - 99999; Q.enqueue(old)
T.ok("REC-task-PA" in [x[1] for x in rows()], "a job older than the task's last change does not count")
Q.enqueue(pj)
T.ok("REC-task-PA" not in [x[1] for x in rows()], "the draft job clears it")

# ---- closed: a DONE task with an open question sent nowhere is improperly closed
x = K.new("DQ"); x.update(state="DONE", open_questions=[{"q": "why seed 7?", "sent_to": None}, {"q": "ok", "sent_to": "BGPRIOR"}]); K.save(x)
ids = [x_[1] for x_ in rows()]
T.ok("REC-closed-DQ-q1" in ids and "REC-closed-DQ-q2" not in ids, "an open question sent nowhere on a DONE task owes closed (%s)" % ids)
qj = RR.job_for_debt("REC-closed-DQ-q1")
T.ok(qj["kind"] == "closed_review" and qj["source"] == "records:closed:DQ:q1" and "why seed 7?" in qj["fields"]["quote"] and not Q.check(qj), "it becomes a closed_review job")
Q.enqueue(qj)
T.ok("REC-closed-DQ-q1" not in [x_[1] for x_ in rows()], "the closed_review job clears it")

# ---- code: every change to the bench code is reviewed
b0 = subprocess.check_output(["git", "-C", R, "rev-parse", "HEAD"]).decode().strip()
C.write_json(C.p("bench_reviewed.json"), {"head": b0})
T.ok(not [x_ for x_ in rows() if x_[1].startswith("REC-bench")], "no bench change, no bench debt")
os.makedirs(os.path.join(R, "bs_optimizer/bench"), exist_ok=True)
open(os.path.join(R, "bs_optimizer/bench/run.py"), "w").write("print(1)\n"); _env.commit("bench change")
open(os.path.join(R, "bs_optimizer/other.md"), "w").write("x\n"); _env.commit("other change")
bl = [x_ for x_ in rows() if x_[1].startswith("REC-bench")]
T.ok(len(bl) == 1 and bl[0][0] == "code", "a commit touching bench/ owes code a review (%s)" % bl)
bj = RR.job_for_debt(bl[0][1])
T.ok(bj["kind"] == "bench_review" and not Q.check(bj), "it becomes a bench_review job (%s)" % Q.check(bj))
Q.enqueue(bj)
T.ok(not [x_ for x_ in rows() if x_[1].startswith("REC-bench")], "the review job clears it")
open(os.path.join(R, "bs_optimizer/bench/run.py"), "w").write("print(2)\n"); _env.commit("bench change 2")
T.ok(not [x_ for x_ in rows() if x_[1].startswith("REC-bench")], "a further change waits for the review in flight")
T.ok(RR.validate(bj, blk({"range": bj["fields"]["item"], "verdict": "fail", "findings": []})) != [], "a fail with no must finding is refused")
fail = {"range": bj["fields"]["item"], "verdict": "fail", "findings": [{"source": "bs_optimizer/bench/run.py:1", "problem": "prints before the refusal", "must": True}]}
T.ok(RR.validate(bj, blk(fail)) == [], "valid fail passes (%s)" % RR.validate(bj, blk(fail)))
RR.apply(bj, blk(fail))
T.ok(K.load("BENCH.f1") and K.load("BENCH.f1")["kind"] == "code", "a fail opens a code-fix task")
T.ok(any(j["source"] == "records:task:BENCH.f1" and j["role"] == "code" for j in Q.jobs("code", "pending")), "the code-fix task's first job is the code role's")
T.ok((C.read_json(C.p("bench_reviewed.json")) or {}).get("head") == bj["fields"]["item"].split("..")[1], "the review moves the reviewed head")
T.ok([x_[1] for x_ in rows() if x_[1].startswith("REC-bench")] != [], "the change made after the reviewed range now owes its own review")

# ---- banned experts are never forked
import swarmd as D
C.write_json(C.p("experts_banned.json"), {"sessions": ["11111111-1111-1111-1111-111111111111"]})
rp = os.path.join(R, "bs_optimizer/active/gates/ROSTER.json"); os.makedirs(os.path.dirname(rp), exist_ok=True)
json.dump({"roles": {"theory": {"expert_session": "11111111-1111-1111-1111-111111111111", "expert_status": "PASS"},
                     "knowledge": {"expert_session": "22222222-2222-2222-2222-222222222222", "expert_status": "PASS"}}}, open(rp, "w"))
T.ok(D.expert_of("theory")[0] is None and D.expert_of("knowledge")[0] == "22222222-2222-2222-2222-222222222222", "a banned expert is never returned for forking; others are")
os.makedirs(os.path.join(C.held(), "ZZ/code_r01"), exist_ok=True)
open(os.path.join(C.held(), "ZZ/code_r01/a.py"), "w").write("x\ny\n")
T.ok(RR._source("held/ZZ/code_r01/a.py:2", "f") == [] and RR._source("held/ZZ/code_r01/a.py:3", "f"), "source: held/ paths resolve in the held dir")
sys.exit(T.done())
