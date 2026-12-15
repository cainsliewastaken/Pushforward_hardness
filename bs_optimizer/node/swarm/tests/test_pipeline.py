import json, os, re, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
_env.fresh()
R = os.environ["SWARM_REPO"]
REAL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # bs_optimizer/node
shutil.copy(os.path.join(REAL, "commit_own.sh"), os.path.join(R, "bs_optimizer/node/commit_own.sh"))
import common as C, jobq as Q, forms as F, runrec as RR, pipeline as P, sources as S, swdebt as SD, tasks as K
T = _env.Tally("pipeline")
C.ensure_dirs()
CT = "bs_optimizer/active/inbox/2026-12-13_PX.md"


def w(rel, txt):
    fp = os.path.join(R, rel); os.makedirs(os.path.dirname(fp), exist_ok=True); open(fp, "w").write(txt)


w(CT, "contract v1\nline 2\nline 3\n## Lookups\n- theory relied on: none\n"); w("bs_optimizer/theory/THEORY.md", "a\nb\nc\n")
_env.commit("fixtures")


def blk(o):
    return "reasoning\n```record\n%s\n```\n" % json.dumps(o)


def pend(src_prefix, role=None):
    return [j for j in Q.jobs(role, "pending") if j["source"].startswith(src_prefix)]


def cycle_jobs():
    o = []
    SD.drec(o)
    return o


def debt_to_jobs():
    """swdebt rows -> sources.src_debt, as the dispatcher cycle does."""
    SD.write()
    S.src_debt(S.state(), S.open_sources())


def done(j):
    Q.move(j, "pending", "done", "t", result={"state": "ok", "end": C.now()})


# a proposed task gets its draft job (runrec row), and the draft returns a record
t = K.new("PX"); t.update(question="does X hold?", kind="experiment", blocked_on=[], open_questions=[]); K.save(t)
debt_to_jobs()
dj = pend("records:task:PX")
T.ok(len(dj) == 1 and dj[0]["kind"] == "draft" and dj[0]["output"] == "record", "PROPOSED task: one draft job with the record form")
dj = dj[0]
dj["write"] = [CT]
DEC = {"decision": {"design": "DS-1", "next": "which X", "precision": "5%", "effort": "small", "effort_why": "one run", "at": 1},
       "needed": {"theory": {"answer": "not_answered", "at": 1}, "knowledge": {"answer": "not_measured", "at": 1},
                  "closed": {"answer": "not_tried", "at": 1}}}
RA = {"label": "px_a", "command": "python3 -c 'print(1)'", "minutes": 2, "mem_mib": 0, "where": "cpu", "lane": 0}
RB = dict(RA, label="px_b")
dr = {"task": "PX", "contract": CT, **DEC, "needs_code": True, "runs": [RA, RB]}
T.ok(F.validate(dj, blk(dr), R) == [], "valid draft record passes the form (%s)" % F.validate(dj, blk(dr), R))
_dd = json.loads(json.dumps(dr)); _dd["decision"].pop("design")
T.ok(any("decision.design" in x for x in F.validate(dj, blk(_dd), R)), "a decision naming no design ledger row is refused (owner 2026-12-14)")
_dd["decision"]["design"] = "DS-7"
T.ok(any("decision.design" in x for x in F.validate(dj, blk(_dd), R)), "a row not in the ledger is refused")
T.ok(any("needs_code" in x for x in RR.validate(dj, blk(dict(dr, needs_code="yes")))), "needs_code must be a boolean")
# 2026-12-14: a contract with no '## Lookups' section is refused before any audit
_ct0 = open(os.path.join(R, CT)).read(); open(os.path.join(R, CT), "w").write(_ct0.replace("## Lookups", "## Other"))
T.ok(any("no '## Lookups' section" in x for x in RR.validate(dj, blk(dr))), "a contract without a Lookups section is refused by code")
open(os.path.join(R, CT), "w").write(_ct0)
# R-H00 / R-H0 as fields (owner 2026-12-13): a missing Decision or Needed? item is refused by code
_nod = {k: v for k, v in dr.items() if k != "decision"}
T.ok(any("decision is required" in x for x in RR.validate(dj, blk(_nod))), "no decision: refused")
T.ok(any("decision.effort" in x for x in RR.validate(dj, blk(dict(dr, decision=dict(DEC["decision"], effort=""))))), "no effort: refused (PS5)")
T.ok(any("needed is required" in x for x in RR.validate(dj, blk({k: v for k, v in dr.items() if k != "needed"}))), "no Needed? block: refused (CAL12)")
_nd = json.loads(json.dumps(DEC["needed"])); _nd["knowledge"] = {"answer": "measured", "at": 1}
T.ok(any("cites the fact" in x for x in RR.validate(dj, blk(dict(dr, needed=_nd)))), "'measured' without a cite: refused")
_nd["knowledge"]["cites"] = ["bs_optimizer/nowhere.md:3"]
T.ok(any("not an existing non-blank line" in x for x in RR.validate(dj, blk(dict(dr, needed=_nd)))), "a cite to a missing line: refused")
# 2026-12-14: a path from bs_optimizer/ is accepted; a line that moved after the job started is checked at its start commit
_th = os.path.join(R, "bs_optimizer/theory/THM.md"); os.makedirs(os.path.dirname(_th), exist_ok=True)
open(_th, "w").write("# t\n\nstatement A\nstatement B\n"); _env.commit("thm")
C.write_json(C.p("out", dj["id"] + ".snapidx"), {"snap": {}, "t0": C.now(), "head": C.head()})
_nd["knowledge"]["cites"] = ["theory/THM.md:3"]
T.ok(not [x for x in RR.validate(dj, blk(dict(dr, needed=_nd))) if "cite" in x], "a cite with a path from bs_optimizer/ passes")
open(_th, "w").write("# t\n\n\n\nstatement A\n"); _env.commit("thm moved")
_nd["knowledge"]["cites"] = ["bs_optimizer/theory/THM.md:4"]
T.ok(not [x for x in RR.validate(dj, blk(dict(dr, needed=_nd))) if "cite" in x], "a line blank now but good at the job's start passes")
_nd["knowledge"]["cites"] = ["bs_optimizer/theory/THM.md:2"]
T.ok(any("non-blank" in x for x in RR.validate(dj, blk(dict(dr, needed=_nd)))), "a line blank then and now is refused")
os.unlink(C.p("out", dj["id"] + ".snapidx"))
T.ok(any("decision.at" in x for x in RR.validate(dj, blk(dict(dr, decision=dict(DEC["decision"], at=999))))), "decision.at must be a contract line")
T.ok(any("label must be" in x for x in RR.validate(dj, blk(dict(dr, runs=[dict(RA, label="bad label")])))), "run labels are checked")
T.ok(any("minutes" in x for x in RR.validate(dj, blk(dict(dr, runs=[dict(RA, minutes="soon")])))), "a run states its minutes")
T.ok(any("where is gpu or cpu" in x for x in RR.validate(dj, blk(dict(dr, runs=[dict(RA, where="slurm")])))), "Slurm runs are not automated")
T.ok(any("write target" in x for x in RR.validate(dj, blk(dict(dr, contract="bs_optimizer/other.md")))), "the contract must be the job's target")
RR.apply(dj, blk(dr)); done(dj)
t = K.load("PX")
md5 = P.file_md5(CT)
T.ok(t["state"] == "DRAFTED" and t["md5"] == md5 and t["contract"] == CT and t["plan"] == ["px_a", "px_b"] and t["code"],
     "draft record: DRAFTED, md5 by code, plan and needs_code from fields")
T.ok("code" in t["needed"] and P.audit_roles(t) == ["closed", "theory", "knowledge"], "audit roles: needed minus author (active) and code")

# audits are debt until each audit role has a job
debt_to_jobs()
aj = {j["role"]: j for j in pend("records:audit:PX:")}
T.ok(sorted(aj) == ["closed", "knowledge", "theory"] and all(j["fields"]["md5"] == md5 for j in aj.values()), "one audit job per audit role on the md5")
debt_to_jobs()
T.ok(len(pend("records:audit:PX:")) == 3, "audit jobs are not duplicated")
ok_a = {"task": "PX", "contract_md5": md5, "verdict": "pass", "findings": [{"source": CT + ":2", "problem": "wording", "must": False}]}
blk_a = {"task": "PX", "contract_md5": md5, "verdict": "block", "findings": [{"source": CT + ":3", "problem": "the threshold is not derived", "must": True}]}
T.ok(RR.validate(aj["closed"], blk(ok_a)) == [], "valid pass audit")
T.ok(any("must finding" in x for x in RR.validate(aj["closed"], blk(dict(blk_a, findings=[])))), "a block with no must finding is refused")
T.ok(any("a pass has no must" in x for x in RR.validate(aj["closed"], blk(dict(ok_a, findings=blk_a["findings"])))), "a pass with a must finding is refused")
T.ok(any("contract_md5" in x for x in RR.validate(aj["closed"], blk(dict(ok_a, contract_md5="0" * 32)))), "an audit of another md5 is refused")
T.ok(any("does not exist" in x for x in RR.validate(aj["closed"], blk(dict(ok_a, findings=[{"source": "bs_optimizer/nope.md:1", "problem": "p", "must": False}])))),
     "a finding's source must exist")
for r, rec in (("closed", ok_a), ("knowledge", ok_a)):
    RR.apply(aj[r], blk(rec)); done(aj[r])
T.ok(K.load("PX")["state"] == "AUDITING", "two of three audits in: AUDITING")
RR.apply(aj["theory"], blk(blk_a)); done(aj["theory"])
t = K.load("PX")
T.ok(t["state"] == "AUDITED" and t["block"], "all audits in with a block: AUDITED, block")

# a block becomes a revise job for the author naming the must findings
debt_to_jobs()
rj = pend("records:revise:PX:")
T.ok(len(rj) == 1 and rj[0]["role"] == "active" and json.loads(rj[0]["fields"]["musts"]) == ["theory.1"], "blocked: one revise job for active, naming theory.1")
rj = rj[0]
w(CT, "contract v1\nline 2\nline 3 derived\n## Lookups\n- theory relied on: none\n"); _env.commit("rev")
rv = {"task": "PX", "contract": CT, **DEC, "needs_code": True, "runs": [RA, RB], "wording_only": False,
      "answers": [{"finding": "theory.1", "fixed": CT + ":3"}]}
T.ok(RR.validate(rj, blk(rv)) == [], "valid revise record (%s)" % RR.validate(rj, blk(rv)))
T.ok(any("no answer" in x for x in RR.validate(rj, blk(dict(rv, answers=[])))), "every must finding needs an answer")
RR.apply(rj, blk(rv)); done(rj)
t = K.load("PX"); md5b = P.file_md5(CT)
T.ok(t["state"] == "DRAFTED" and t["md5"] == md5b and not t["passed"], "structural revision: DRAFTED on the new md5, no audit carried")
debt_to_jobs()
aj = {j["role"]: j for j in pend("records:audit:PX:%s" % "") if j["fields"]["md5"] == md5b}
T.ok(sorted(aj) == ["closed", "knowledge", "theory"], "new md5: three new audit jobs")
for r in ("closed", "knowledge", "theory"):
    RR.apply(aj[r], blk(dict(ok_a, contract_md5=md5b))); done(aj[r])
t = K.load("PX")
T.ok(t["state"] == "SIGNED" and t["passed"].get("active") == md5b, "all audit roles pass: consolidated and signed by code")
T.ok(not P.validate(aj["theory"], dict(ok_a, contract_md5=md5b)), "audit records are read only by field")

# owner question holds the task
q = K.new("PQ"); q.update(state="AUDITING", md5=md5b, contract=CT, kind="experiment", blocked_on=[]); K.save(q)
qj = P.audit_job(q, "closed")
RR.apply(qj, blk({"task": "PQ", "contract_md5": md5b, "verdict": "owner_question", "findings": [], "question": "is the budget ok? (2 h GPU)"}))
T.ok(K.load("PQ")["state"] == "HOLD_OWNER" and K.load("PQ")["owner_question"]["role"] == "closed", "owner_question: HOLD_OWNER with the question")

# signed with needs_code: a code job; its record sets the diff md5 by code; then a review job
debt_to_jobs()
cj = pend("records:code:PX:")
T.ok(len(cj) == 1 and cj[0]["fields"]["target"] == "held/PX/code_r01/" and cj[0]["fields"]["dir_abs"].startswith(C.held()), "signed + needs_code: one code job into held/PX/code_r01/")
cj = cj[0]
d = os.path.join(C.held(), "PX/code_r01"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "run.py"), "w").write("print(1)\n")
import hashlib
open(os.path.join(d, "MD5SUMS"), "w").write("%s  run.py\n" % hashlib.md5(b"print(1)\n").hexdigest())
T.ok(any("MD5SUMS" in x for x in RR.validate(cj, blk({"task": "PX", "dir": "held/PX/code_r09/"}))), "a code record without its MD5SUMS is refused")
T.ok(any("install must list" in x for x in RR.validate(cj, blk({"task": "PX", "dir": "held/PX/code_r01/"}))), "a code record names its install map")
T.ok(any("not the gate machinery" in x for x in RR.validate(cj, blk({"task": "PX", "dir": "held/PX/code_r01/", "install": [{"file": "run.py", "to": "bs_optimizer/bench/runq.sh"}]}))), "the gate machinery is never an install target")
RR.apply(cj, blk({"task": "PX", "dir": "held/PX/code_r01/", "install": [{"file": "run.py", "to": "bs_optimizer/bench/px_run.py"}]})); done(cj)
t = K.load("PX"); dm = P.file_md5("held/PX/code_r01/MD5SUMS")
T.ok(t["state"] == "CODE" and t["diff_md5"] == dm, "code record: CODE, diff md5 = md5 of MD5SUMS")
debt_to_jobs()
vj = pend("records:review:PX:")
T.ok(len(vj) == 1 and vj[0]["fields"]["md5"] == dm, "code without a review: one review job")
vj = vj[0]
RR.apply(vj, blk({"task": "PX", "diff_md5": dm, "verdict": "fail", "findings": [{"source": CT + ":1", "problem": "NaN rewritten", "must": True}]})); done(vj)
t = K.load("PX")
T.ok(t["state"] == "CODE" and t["code_failed"] == dm, "failed review: stays CODE, failure recorded")
_snap = json.loads(json.dumps(t))
debt_to_jobs()
cj2 = pend("records:code:PX:")
T.ok(len(cj2) == 1 and cj2[0]["fields"]["target"] == "held/PX/code_r02/" and "NaN rewritten" in cj2[0]["fields"]["fix"], "failed review: a second code round with the must findings")
T.ok(not pend("records:review:PX:"), "no review of the failed diff again")
cj2 = cj2[0]
d = os.path.join(C.held(), "PX/code_r02"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "run.py"), "w").write("print(2)\n")
open(os.path.join(d, "MD5SUMS"), "w").write("%s  run.py\n" % hashlib.md5(b"print(2)\n").hexdigest())
RR.apply(cj2, blk({"task": "PX", "dir": "held/PX/code_r02/", "install": [{"file": "run.py", "to": "bs_optimizer/bench/px_run.py"}]})); done(cj2)
dm2 = P.file_md5("held/PX/code_r02/MD5SUMS")
debt_to_jobs()
vj2 = pend("records:review:PX:")
T.ok(len(vj2) == 1 and vj2[0]["fields"]["md5"] == dm2, "new diff: one new review job")
RR.apply(vj2[0], blk({"task": "PX", "diff_md5": dm2, "verdict": "pass", "findings": []})); done(vj2[0])
T.ok(K.load("PX")["state"] == "CODE_PASS", "passed review: CODE_PASS")

# install by script, then the run gate by fields
import swarmd as D
P.register(D)
T.ok("PIPE-install-PX" in [x[1] for x in cycle_jobs()], "CODE_PASS with an install map: install row")
T.ok(not any(x[1] == "D19-PX" for x in (lambda o: (SD.d19(o), o)[1])([])), "D19 skips a task with an install map")
T.ok(P.run_gate(K.load("PX"), "px_a") and any("not installed" in x for x in P.run_gate(K.load("PX"), "px_a")), "gate: code not installed refuses")
debt_to_jobs()
ij = pend("records:install:PX:")
T.ok(len(ij) == 1 and ij[0]["kind"] == "install", "one install job (scripted)")
os.environ["SWARM_NODE_DIR"] = os.path.join(C.p("ins_test"), "node"); os.makedirs(os.environ["SWARM_NODE_DIR"])
_rl = os.path.join(C.p("ins_test"), "bso_runlock_lane7"); os.makedirs(_rl)
_w = P.install(dict(ij[0]))
T.ok(_w[0] == "wait" and "bso_runlock_lane7" in _w[1], "install waits while a runq lane lock is held (%s)" % (_w,))
_x = []; P.run_rows(_x, set())
T.ok(P.draining() and _x == [], "a waiting install drains: no new launch row while it waits (%s)" % P.draining())
import run_task as _RT
T.ok(_RT.drained(), "run_task sees the drain (its command waits)")
os.rmdir(_rl)
_ot = K.new("POTH"); _ot.update(state="INSTALLED", installed_files={"bs_optimizer/bench/px_run.py": "0" * 32}); K.save(_ot)
st, msg = P.install(ij[0]); done(ij[0])
T.ok(not os.path.exists(C.p(P.DRAIN)) and not _RT.drained(), "the install that ran removed the drain")
_rs = [j for st_ in Q.STATES for j in Q.jobs("code", st_) if j["source"].startswith("records:resign:POTH:")]
T.ok(len(_rs) == 1 and _rs[0]["write"] == ["bs_optimizer/active/gates/notes/POTH_code.md"] and "px_run.py" in _rs[0]["fields"]["why"],
     "install: a live task whose installed file changed gets one re-sign review (%s)" % [j["source"] for j in _rs])
_ot = K.load("POTH"); _ot["state"] = "DONE"; K.save(_ot)
t = K.load("PX")
T.ok(st == "ok" and t["state"] == "INSTALLED" and open(os.path.join(R, "bs_optimizer/bench/px_run.py")).read() == "print(2)\n", "install: reviewed file copied, INSTALLED (%s)" % msg)
T.ok(_env.git("log", "-1", "--format=%s").startswith("install: task PX"), "install committed")
T.ok(P.run_gate(t, "px_a") == [], "gate open for the first run (%s)" % P.run_gate(t, "px_a"))
T.ok(any("no fact yet" in x for x in P.run_gate(t, "px_b")), "gate: the second run waits for the first run's fact")
T.ok(any("not in the signed plan" in x for x in P.run_gate(t, "px_zz")), "gate: a label outside the plan refuses")
open(os.path.join(R, "bs_optimizer/bench/px_run.py"), "w").write("print(3)\n")
T.ok(any("changed since install" in x for x in P.run_gate(t, "px_a")), "gate: an installed file edited afterwards refuses")
open(os.path.join(R, "bs_optimizer/bench/px_run.py"), "w").write("print(2)\n")
t["run_requires"] = [{"task": "PW", "state": "DONE"}, {"owner": "yes for 1 h GPU"}]; K.save(t)
g = P.run_gate(t, "px_a")
T.ok(any("needs task PW" in x for x in g) and any("owner's yes" in x for x in g), "gate: run_requires (task state, owner yes) by field")
t["run_requires"] = [{"labels": ["px_b"], "hold": "until revise: E9R"}]; K.save(t)
T.ok(P.run_gate(t, "px_a") == [] and any("is held" in x for x in P.run_gate(t, "px_b")), "gate: a hold of named labels refuses only them")
t["run_requires"] = []; K.save(t)
debt_to_jobs()
lj = pend("records:run:PX:")
T.ok(len(lj) == 1 and lj[0]["kind"] == "run_launch" and lj[0]["fields"]["label"] == "px_a" and K.load("PX")["runs"].get("px_a") == "NOTICED",
     "gate open: one run_launch job for px_a, run NOTICED")
T.ok(S.task_of_label("px_a") == "PX", "task_of_label reads the plan field")
# the runner: gate again, command, done line
nd = C.p("node_test"); os.environ["SWARM_NODE_DIR"] = nd; os.environ["SWARM_SKIP_REPRO"] = "1"
os.makedirs(os.path.join(R, "bs_optimizer/bench"), exist_ok=True)
import run_task
t = K.load("PX"); K.apply(t, {"ev": "running", "label": "px_a"}); K.save(t)
rc = run_task.main("PX", "px_a")
T.ok(rc == 0 and "px_a exit=0" in open(os.path.join(nd, "done.txt")).read() and "1" in open(os.path.join(nd, "px_a.log")).read(), "run_task runs the signed command and writes the done line")
T.ok(run_task.main("PX", "px_b") == 77 and "refused" in open(os.path.join(nd, "done.txt")).read(), "run_task refuses a run the gate refuses")
import signal as _sg, subprocess as _sp
t = K.load("PX"); _cmd0 = t["run_specs"]["px_a"]["command"]; t["run_specs"]["px_a"]["command"] = "sleep 8"; K.save(t)
_pr = _sp.Popen([sys.executable, "-c", "import sys,os,signal,time;sys.path.insert(0,%r);import run_task;"
                 "signal.signal(signal.SIGHUP, signal.SIG_DFL);os.environ['SWARM_RUN_LIMIT_S']='30';"
                 "sys.exit(run_task.main('PX','px_a'))" % os.getcwd()], env=dict(os.environ))
_t0h = time.time(); time.sleep(4); _pr.send_signal(_sg.SIGHUP)
T.ok(_pr.wait(timeout=60) == 0 and time.time() - _t0h >= 8, "run_task ignores a hang-up during its command and finishes its run")
t = K.load("PX"); t["run_specs"]["px_a"]["command"] = _cmd0; K.save(t)
# a GPU run holds runq's lane directory lock while it runs, and waits for a live one
t = K.load("PX"); t["run_specs"]["px_a"]["where"] = "gpu"; t["run_specs"]["px_a"]["command"] = "test -d ../../bso_runlock_lane0 || test -d %s/bso_runlock_lane0" % os.path.dirname(os.path.abspath(nd)); K.save(t)
T.ok(run_task.main("PX", "px_a") == 0 and not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(nd)), "bso_runlock_lane0")),
     "run_task: a GPU run holds the runq lane lock during its command and removes it after")
_rq = os.path.join(os.path.dirname(os.path.abspath(nd)), "bso_runlock_lane0"); os.makedirs(_rq)
open(os.path.join(_rq, "owner"), "w").write("%s 999999 1 old\n" % __import__("socket").gethostname())
T.ok(run_task.main("PX", "px_a") == 0 and not os.path.exists(_rq), "run_task: a runq lock of a dead owner is removed, then the run goes")
t = K.load("PX"); t["run_specs"]["px_a"]["where"] = "cpu"; t["run_specs"]["px_a"]["command"] = _cmd0; K.save(t)
# a CPU run does not wait for a held GPU lane lock (its own cpu lock)
import fcntl as _fc
_gl = open(os.path.join(os.path.dirname(os.path.abspath(nd)), "bso_runlock_lane0.flock"), "w"); _fc.flock(_gl, _fc.LOCK_EX)
os.environ["SWARM_RUN_LIMIT_S"] = "30"; _t0 = time.time()
T.ok(run_task.main("PX", "px_a") == 0 and time.time() - _t0 < 20, "run_task: a CPU run runs while the GPU lane lock is held")
_fc.flock(_gl, _fc.LOCK_UN); _gl.close(); del os.environ["SWARM_RUN_LIMIT_S"]
# the limit covers the command only; a run over it is killed and recorded as exit=124
t = K.load("PX"); _cmd = t["run_specs"]["px_a"]["command"]; t["run_specs"]["px_a"]["command"] = "sleep 20"; K.save(t)
os.environ["SWARM_RUN_LIMIT_S"] = "1"; _t0 = time.time()
rc = run_task.main("PX", "px_a")
T.ok(rc == 124 and time.time() - _t0 < 10 and "killed at the limit" in open(os.path.join(nd, "px_a.log")).read()
     and re.search(r"^px_a exit=124 ", open(os.path.join(nd, "done.txt")).read(), re.M), "run_task: over the limit -> killed, exit=124 recorded")
del os.environ["SWARM_RUN_LIMIT_S"]; t = K.load("PX"); t["run_specs"]["px_a"]["command"] = _cmd; K.save(t)
# a run killed before its command started is put back: no launch record, no run state, launch job superseded
_lj = Q.make("code", "run_launch", task="PX", source="records:run:PX:px_b:test", fields={"gate": "PX", "label": "px_b", "lane": "0", "minutes": "1", "mem_mib": "1", "where": "cpu", "item": "px_b"}, write=[])
Q.enqueue(_lj)
C.write_json(C.p("runs", "px_b.json"), {"launched": 1, "job": _lj["id"]})
t = K.load("PX"); t["runs"]["px_b"] = "RUNNING"; K.save(t)
run_task.unstart("PX", "px_b", "test")
T.ok(not os.path.exists(C.p("runs", "px_b.json")) and "px_b" not in K.load("PX")["runs"]
     and Q.find(_lj["id"])[2]["result"]["state"] == "superseded", "unstart: record cleared, run state removed, launch job superseded")
t = K.load("PX"); K.apply(t, {"ev": "ran", "label": "px_a"}); K.save(t)
RR._run_events("PX", "px_a", ("scored",)); RR._run_events("PX", "px_a", ("recorded", "fact", "followed"))
T.ok(K.load("PX")["runs"]["px_a"] == "FOLLOWED" and P.run_gate(K.load("PX"), "px_b") == [], "score and fact records advance the run; the next run's gate opens")

# wording-only revision carries the roles that passed
c2 = "bs_optimizer/active/inbox/2026-12-13_PW.md"; w(c2, "text one\n"); _env.commit("pw")
pw = K.new("PW"); pw.update(kind="experiment", blocked_on=[]); K.save(pw)
dj = RR.first_job(pw); dj["write"] = [c2]
RR.apply(dj, blk({"task": "PW", "contract": c2, **DEC, "needs_code": False, "runs": [dict(RA, label="pw_a")]}))
m1 = K.load("PW")["md5"]
for r in ("closed", "knowledge"):
    RR.apply(P.audit_job(K.load("PW"), r), blk({"task": "PW", "contract_md5": m1, "verdict": "pass", "findings": []}))
RR.apply(P.audit_job(K.load("PW"), "theory"), blk({"task": "PW", "contract_md5": m1, "verdict": "block", "findings": [{"source": c2 + ":1", "problem": "typo", "must": True}]}))
w(c2, "text one, fixed\n"); _env.commit("pw2")
RR.apply(P.revise_job(K.load("PW")), blk({"task": "PW", "contract": c2, **DEC, "needs_code": False, "runs": [dict(RA, label="pw_a")], "wording_only": True,
                                           "answers": [{"finding": "theory.1", "fixed": c2 + ":1"}]}))
pw = K.load("PW")
T.ok(sorted(r for r, m in pw["passed"].items() if m == pw["md5"]) == ["closed", "knowledge"], "wording-only revision carries closed and knowledge")
o = []; P.rows(o, set())
T.ok([x[1] for x in o if "PW" in x[1]] == ["PIPE-audit-PW-theory"], "only the blocking role re-audits")

# a migrated task with no contract path goes to the owner, never a job
mg = K.new("PM"); mg.update(state="DRAFTED", blocked_on=[]); K.save(mg)
debt_to_jobs()
T.ok(not [j for j in Q.jobs(None, "pending") if j["task"] == "PM"] and any("PIPE-contract-PM" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))),
     "DRAFTED with no contract: owner item, no job")
# a superseded job does not count: its row makes the job again (template change, 2026-12-13)
sp = K.new("PS"); sp.update(kind="experiment", blocked_on=[]); K.save(sp)
debt_to_jobs()
j0 = pend("records:task:PS")[0]
Q.move(j0, "pending", "done", "superseded", result={"state": "superseded"})
debt_to_jobs()
T.ok(len(pend("records:task:PS")) == 1, "a superseded job is made again by its row")
# a migrated experiment contract with no run specs: its author adds them before any audit
mr = "bs_optimizer/active/inbox/2026-12-13_PR.md"; w(mr, "old contract\n"); _env.commit("pr")
pr = K.new("PR"); pr.update(state="DRAFTED", kind="experiment", contract=mr, md5=P.file_md5(mr), blocked_on=[]); K.save(pr)
debt_to_jobs()
T.ok(not [j for j in pend("records:audit:PR:")] and len(pend("records:revise:PR:")) == 1, "no run specs: one revise job, no audits")
rj = pend("records:revise:PR:")[0]
T.ok(any("at least one run spec" in x for x in RR.validate(rj, blk({"task": "PR", "contract": mr, **DEC, "needs_code": False, "runs": [], "wording_only": False, "answers": []}))),
     "an experiment record with no runs is refused")
_nr = dict(task="PR", contract=mr, needs_code=False, runs=[], wording_only=False, answers=[], **DEC)
T.ok(any("does not exist" in x for x in RR.validate(rj, blk(dict(_nr, no_run="bs_optimizer/nope.log")))), "no_run naming a missing output is refused")
w("bs_optimizer/saved_out.log", "x\n"); _env.commit("saved")
T.ok(not any("run spec" in x or "no_run" in x for x in RR.validate(rj, blk(dict(_nr, no_run="bs_optimizer/saved_out.log")))), "no_run naming an existing output is accepted")
T.ok(any("needs_code" in x for x in RR.validate(rj, blk(dict(_nr, no_run="bs_optimizer/saved_out.log", needs_code=True)))), "no_run with needs_code is refused")
_nt = K.new("PNR"); _nt.update(state="CONSOLIDATED", kind="experiment", plan=[], no_run="bs_optimizer/saved_out.log", code=False); K.apply(_nt, {"ev": "signed", "src": "t", "time": 1})
T.ok(_nt["state"] == "DONE", "a signed no-run experiment closes DONE (%s)" % _nt["state"])
_nt = K.new("PNR2"); _nt.update(state="CONSOLIDATED", kind="experiment", plan=["a"]); K.apply(_nt, {"ev": "signed", "src": "t", "time": 1})
T.ok(_nt["state"] == "SIGNED", "a signed experiment with runs stays SIGNED")
_nt = K.new("PNC"); _nt.update(state="CONSOLIDATED", kind="code", plan=[], code=False); K.apply(_nt, {"ev": "signed", "src": "t", "time": 1})
T.ok(_nt["state"] == "DONE", "a signed code task with no code and no run closes DONE")
_th = K.new("PTH"); _th.update(state="CONSOLIDATED", kind="theory", plan=[], code=False, md5="a" * 32, contract="bs_optimizer/theory/inbox/PTH.md", blocked_on=[])
K.apply(_th, {"ev": "signed", "src": "t", "time": 1}); K.save(_th)
T.ok(_th["state"] == "DONE" and _th["merge_pending"] == "a" * 32, "a signed theory derivation with no run closes DONE, merge pending")
debt_to_jobs()
_mj = pend("records:merge:PTH:")
T.ok(len(_mj) == 1 and _mj[0]["role"] == "theory" and "bs_optimizer/theory/THEORY.md" in _mj[0]["write"], "one theory merge job for it (%s)" % [(j["role"], j["write"]) for j in _mj])
debt_to_jobs(); T.ok(len(pend("records:merge:PTH:")) == 1, "the merge job is not made twice")
_ct = K.new("PCF"); _ct.update(code=True, needed=list(_ct["needed"]) + ["code"], blocked_on=["until revise: x", "other"], run_requires=[{"hold": "h"}, {"task": "Z"}]); K.save(_ct)
P._contract(_ct, {"contract": mr, "runs": [dict(RA, label="pcf_a")], "needs_code": False}, {"id": "t-pcf", "kind": "draft"})
T.ok(_ct["code"] is False and "code" not in _ct["needed"], "a text with needs_code false clears an earlier code flag (%s %s)" % (_ct["code"], _ct["needed"]))
T.ok(_ct["blocked_on"] == ["other"] and _ct["run_requires"] == [{"task": "Z"}], "a new text ends until-revise blockers and holds")
# an experiment answered by a saved output (no_run, no specs) is audited, not sent back for run specs (CAPEST 12-14)
_nr = K.new("NRX"); _nr.update(state="DRAFTED", kind="experiment", contract="bs_optimizer/active/inbox/PCP.md", md5="f" * 32, run_specs={},
                               no_run="$SCRATCH/x/summary.log", blocked_on=[]); K.save(_nr)
_o = []; P.rows(_o, set())
T.ok(any(r[1].startswith("PIPE-audit-NRX-") for r in _o) and not any(r[1] == "PIPE-runs-NRX" for r in _o), "no_run contract goes to audit (%s)" % [r[1] for r in _o if "NRX" in r[1]])
K.load("NRX"); _nr["state"] = "CLOSED"; K.save(_nr)
# a stopped plan: run_gate refuses the next label and the author gets one revise job (request c074)
_sp = K.new("SPX"); _sp.update(state="RUNNING", kind="experiment", contract="bs_optimizer/active/inbox/PCP.md", md5=P.file_md5("bs_optimizer/active/inbox/PCP.md"),
                               run_specs={"spa": dict(RA, label="spa"), "spb": dict(RA, label="spb")}, plan=["spa", "spb"],
                               runs={"spa": "FOLLOWED"}, exits={"spa": "3"}, stopped="spa", blocked_on=[]); K.save(_sp)
_o = []; P.rows(_o, set())
_sj = P.job_for_debt("PIPE-stopped-SPX")
T.ok(any("exited 3" in x for x in P.run_gate(K.load("SPX"), "spb")) and any(r[1] == "PIPE-stopped-SPX" for r in _o)
     and _sj and _sj["kind"] == "revise" and _sj["source"] == "records:stopped:SPX:spa", "stopped plan: gate refuses spb, one revise job")
_sp = K.load("SPX"); _sp["state"] = "CLOSED"; K.save(_sp)
# a no_run text on a task with installed code clears the code flag (A1, 3f2a)
w("bs_optimizer/active/inbox/NRI.md", "no run\n"); _env.commit("nri")
_ia = K.new("NRI"); _ia.update(state="CODE", kind="experiment", code=True, installed="x" * 32, needed=["closed", "theory", "knowledge", "active", "code"],
                               contract="bs_optimizer/active/inbox/NRI.md", md5="e" * 32, runs={}, plan=[], blocked_on=[]); K.save(_ia)
P._contract(_ia, {"contract": "bs_optimizer/active/inbox/NRI.md", "runs": [], "needs_code": False, "no_run": "$SCRATCH/x.log"}, {"id": "t-nri", "kind": "revise"})
T.ok(_ia.get("code") is False and "code" not in _ia["needed"] and _ia.get("no_run"), "no_run on an installed task: code flag cleared (%s %s)" % (_ia.get("code"), _ia["needed"]))
_ia["state"] = "CLOSED"; K.save(_ia)
# release_when: a hold ends by code when another task reaches its state (D6 after S5COMMON DONE)
_rb = K.new("RWB"); _rb.update(state="SIGNED"); K.save(_rb)
_rw = K.new("RWA"); _rw.update(state="CODE_PASS", blocked_on=["install after RWB DONE", "other"], release_when={"task": "RWB", "state": "DONE", "prefix": "install after RWB"}); K.save(_rw)
P.rows([], set())
T.ok(K.load("RWA")["blocked_on"] == ["install after RWB DONE", "other"], "release_when: hold kept while RWB is SIGNED")
_rb["state"] = "DONE"; K.save(_rb); P.rows([], set())
T.ok(K.load("RWA")["blocked_on"] == ["other"] and not K.load("RWA").get("release_when"), "release_when: hold dropped once RWB is DONE (%s)" % K.load("RWA")["blocked_on"])
for _x in ("RWA", "RWB"):
    _y = K.load(_x); _y["state"] = "CLOSED"; _y["blocked_on"] = []; K.save(_y)
# RESIGN: PASS rebinds an installed file changed by another install; a stale md5 changes nothing (E9R.u1, c561)
import hashlib as _hl
w("bs_optimizer/bench/rs.py", "v2\n"); _env.commit("rs v2")
_v1, _v2 = _hl.md5(b"v1\n").hexdigest(), _hl.md5(b"v2\n").hexdigest()
_rs = K.new("RSG"); _rs.update(state="INSTALLED", installed_files={"bs_optimizer/bench/rs.py": _v1},
                               run_requires=[{"hold": "until re-sign", "labels": ["x"], "until_resign": True}]); K.save(_rs)
w("bs_optimizer/active/gates/notes/RSG_code.md", "RESIGN: PASS %s\n" % ("0" * 32)); _env.commit("stale resign")
P.rows([], set())
T.ok(K.load("RSG")["installed_files"]["bs_optimizer/bench/rs.py"] == _v1 and K.load("RSG")["run_requires"], "RESIGN PASS for another md5 changes nothing")
w("bs_optimizer/active/gates/notes/RSG_code.md", "RESIGN: PASS %s\nlater\nRESIGN: PASS %s\n" % ("0" * 32, _v2)); _env.commit("resign")
P.rows([], set())
T.ok(K.load("RSG")["installed_files"]["bs_optimizer/bench/rs.py"] == _v2 and not K.load("RSG")["run_requires"], "RESIGN PASS current md5: rebound, until_resign hold dropped")
_rs = K.load("RSG"); _rs["state"] = "CLOSED"; K.save(_rs)
# BENCH.f3 (b): only GATE= / RUNQ_LOCK= before runq.sh
_ok = dict(RA, label="rq_a", command="GATE=X ./runq.sh rq_a env YDEV=cuda ./run.sh")
_bad = dict(RA, label="rq_b", command="YDEV=cuda GATE=X ./runq.sh rq_b ./run.sh")
T.ok(not [x for x in P.check_runs([_ok]) if "before runq.sh" in x] and [x for x in P.check_runs([_bad]) if "before runq.sh" in x],
     "a variable before runq.sh is refused, GATE= and env after runq are allowed (%s)" % P.check_runs([_bad]))
# a new text while a run is not yet recorded waits (no STUCK), then applies once the run is followed
w("bs_optimizer/active/inbox/PCP.md", "v1\n"); _env.commit("pcp1")
_cp = K.new("PCP"); _cp.update(state="RUNNING", kind="experiment", contract="bs_optimizer/active/inbox/PCP.md", md5=P.file_md5("bs_optimizer/active/inbox/PCP.md"),
                              runs={"pcp_a": "RAN"}, plan=["pcp_a"], blocked_on=[]); K.save(_cp)
w("bs_optimizer/active/inbox/PCP.md", "v2\n"); _env.commit("pcp2")
P._contract(_cp, {"contract": "bs_optimizer/active/inbox/PCP.md", "runs": [dict(RA, label="pcp_b")], "needs_code": False}, {"id": "t-pcp", "kind": "revise"}); K.save(_cp)
T.ok(_cp["state"] == "RUNNING" and _cp.get("contract_pending") and _cp["plan"] == ["pcp_a"], "new text during an unrecorded run: pending, state kept (%s)" % _cp["state"])
_cp = K.load("PCP"); _cp["runs"]["pcp_a"] = "FOLLOWED"; K.save(_cp)
debt_to_jobs()
_cp = K.load("PCP")
T.ok(not _cp.get("contract_pending") and _cp["md5"] == P.file_md5("bs_optimizer/active/inbox/PCP.md") and _cp["plan"] == ["pcp_b"] and _cp["state"] != "STUCK",
     "pending text applied once the run is followed (%s %s)" % (_cp["state"], _cp["plan"]))
w(mr, "old contract\nruns added\n"); _env.commit("pr2")
RR.apply(rj, blk({"task": "PR", "contract": mr, **DEC, "needs_code": False, "runs": [dict(RA, label="pr_a")], "wording_only": False, "answers": []})); done(rj)
debt_to_jobs()
T.ok(len(pend("records:audit:PR:")) == 3 and K.load("PR")["plan"] == ["pr_a"], "run specs added: audits on the new md5")
# 2026-12-14 loop: a code round that restages the refused code unchanged.  After one, the next round is told so; after
# RESTAGE_MAX, no more code rounds: the review findings go to the contract's author as a revise job
_py = dict(_snap, id="PY"); _py["history"] = [h for h in _py["history"]]; K.save(_py)
for _r in range(1, P.RESTAGE_MAX + 1):
    debt_to_jobs()
    _cj = pend("records:code:PY:")
    T.ok(len(_cj) == 1 and (_r == 1 or "staged the refused code unchanged" in _cj[0]["fields"]["fix"]),
         "restage %d: one code round%s" % (_r, "" if _r == 1 else ", told the last one restaged"))
    _d = os.path.join(C.held(), _cj[0]["fields"]["target"][len("held/"):]); os.makedirs(_d, exist_ok=True)
    open(os.path.join(_d, "run.py"), "w").write("print(1)\n")
    open(os.path.join(_d, "MD5SUMS"), "w").write("%s  run.py\n" % hashlib.md5(b"print(1)\n").hexdigest())
    RR.apply(_cj[0], blk({"task": "PY", "dir": _cj[0]["fields"]["target"], "install": [{"file": "run.py", "to": "bs_optimizer/bench/px_run.py"}]})); done(_cj[0])
    T.ok(K.load("PY")["code_restaged"] == _r, "restage %d counted (%s)" % (_r, K.load("PY").get("code_restaged")))
debt_to_jobs()
T.ok(not pend("records:code:PY:") and not pend("records:review:PY:"), "after RESTAGE_MAX restages: no code round, no review")
_rv = pend("records:restaged:PY:")
T.ok(len(_rv) == 1 and _rv[0]["kind"] == "revise" and "NaN rewritten" in _rv[0]["fields"]["block"], "the findings go to the author as one revise job")
done(_rv[0]); debt_to_jobs()
T.ok(not pend("records:restaged:PY:") and not pend("records:code:PY:"), "the revise job is made once per refused code and contract")
T.done()
