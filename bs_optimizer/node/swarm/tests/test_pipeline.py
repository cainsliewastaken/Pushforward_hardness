import json, os, shutil, sys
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


w(CT, "contract v1\nline 2\nline 3\n"); w("bs_optimizer/theory/THEORY.md", "a\nb\nc\n")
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
dr = {"task": "PX", "contract": CT, "needs_code": True, "runs": ["px_a", "px_b"]}
T.ok(F.validate(dj, blk(dr), R) == [], "valid draft record passes the form (%s)" % F.validate(dj, blk(dr), R))
T.ok(any("needs_code" in x for x in RR.validate(dj, blk(dict(dr, needs_code="yes")))), "needs_code must be a boolean")
T.ok(any("run labels" in x for x in RR.validate(dj, blk(dict(dr, runs=["bad label"])))), "run labels are checked")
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
w(CT, "contract v1\nline 2\nline 3 derived\n"); _env.commit("rev")
rv = {"task": "PX", "contract": CT, "needs_code": True, "runs": ["px_a", "px_b"], "wording_only": False,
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
d = os.path.join(C.held(), "PX/code_r01"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "MD5SUMS"), "w").write("abc  run.py\n")
T.ok(any("MD5SUMS" in x for x in RR.validate(cj, blk({"task": "PX", "dir": "held/PX/code_r09/"}))), "a code record without its MD5SUMS is refused")
RR.apply(cj, blk({"task": "PX", "dir": "held/PX/code_r01/"})); done(cj)
t = K.load("PX"); dm = P.file_md5("held/PX/code_r01/MD5SUMS")
T.ok(t["state"] == "CODE" and t["diff_md5"] == dm, "code record: CODE, diff md5 = md5 of MD5SUMS")
debt_to_jobs()
vj = pend("records:review:PX:")
T.ok(len(vj) == 1 and vj[0]["fields"]["md5"] == dm, "code without a review: one review job")
vj = vj[0]
RR.apply(vj, blk({"task": "PX", "diff_md5": dm, "verdict": "fail", "findings": [{"source": CT + ":1", "problem": "NaN rewritten", "must": True}]})); done(vj)
t = K.load("PX")
T.ok(t["state"] == "CODE" and t["code_failed"] == dm, "failed review: stays CODE, failure recorded")
debt_to_jobs()
cj2 = pend("records:code:PX:")
T.ok(len(cj2) == 1 and cj2[0]["fields"]["target"] == "held/PX/code_r02/" and "NaN rewritten" in cj2[0]["fields"]["fix"], "failed review: a second code round with the must findings")
T.ok(not pend("records:review:PX:"), "no review of the failed diff again")
cj2 = cj2[0]
d = os.path.join(C.held(), "PX/code_r02"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "MD5SUMS"), "w").write("def  run.py\n")
RR.apply(cj2, blk({"task": "PX", "dir": "held/PX/code_r02/"})); done(cj2)
dm2 = P.file_md5("held/PX/code_r02/MD5SUMS")
debt_to_jobs()
vj2 = pend("records:review:PX:")
T.ok(len(vj2) == 1 and vj2[0]["fields"]["md5"] == dm2, "new diff: one new review job")
RR.apply(vj2[0], blk({"task": "PX", "diff_md5": dm2, "verdict": "pass", "findings": []})); done(vj2[0])
T.ok(K.load("PX")["state"] == "CODE_PASS", "passed review: CODE_PASS")

# wording-only revision carries the roles that passed
c2 = "bs_optimizer/active/inbox/2026-12-13_PW.md"; w(c2, "text one\n"); _env.commit("pw")
pw = K.new("PW"); pw.update(kind="experiment", blocked_on=[]); K.save(pw)
dj = RR.first_job(pw); dj["write"] = [c2]
RR.apply(dj, blk({"task": "PW", "contract": c2, "needs_code": False, "runs": ["pw_a"]}))
m1 = K.load("PW")["md5"]
for r in ("closed", "knowledge"):
    RR.apply(P.audit_job(K.load("PW"), r), blk({"task": "PW", "contract_md5": m1, "verdict": "pass", "findings": []}))
RR.apply(P.audit_job(K.load("PW"), "theory"), blk({"task": "PW", "contract_md5": m1, "verdict": "block", "findings": [{"source": c2 + ":1", "problem": "typo", "must": True}]}))
w(c2, "text one, fixed\n"); _env.commit("pw2")
RR.apply(P.revise_job(K.load("PW")), blk({"task": "PW", "contract": c2, "needs_code": False, "runs": ["pw_a"], "wording_only": True,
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
T.done()
