import json, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
T = _env.Tally("swarmd")
HERE = os.path.dirname(os.path.abspath(__file__)); NODE = os.path.dirname(os.path.dirname(HERE))
EXP = {r: "%08d-0000-0000-0000-000000000000" % i for i, r in enumerate(["coordinator", "theory", "knowledge", "closed", "active", "code"])}


def setup():
    t = _env.fresh()
    r = os.environ["SWARM_REPO"]
    shutil.copy(os.path.join(NODE, "commit_own.sh"), os.path.join(r, "bs_optimizer/node/"))
    open(os.path.join(r, "bs_optimizer/node/debt_run.sh"), "w").write("#!/bin/bash\nexit 0\n"); os.chmod(os.path.join(r, "bs_optimizer/node/debt_run.sh"), 0o755)
    roster = {"coordinator_expert": {"session": EXP["coordinator"], "status": "PASS"}, "roles": {}}
    for k, v in EXP.items():
        if k != "coordinator":
            roster["roles"][k] = {"expert_session": v, "expert_status": "PASS", "rules_at": None}
    os.makedirs(os.path.join(r, "bs_optimizer/active/gates"), exist_ok=True)
    json.dump(roster, open(os.path.join(r, "bs_optimizer/active/gates/ROSTER.json"), "w"))
    _env.commit("roster")
    hd = subprocess.check_output(["git", "-C", r, "rev-parse", "--short", "HEAD"]).decode().strip()
    for k, v in EXP.items():   # all experts acked at HEAD
        roster_state[v] = {"ack": hd}
    os.makedirs(os.environ["SWARM_SW"], exist_ok=True)
    json.dump(roster_state, open(os.path.join(os.environ["SWARM_SW"], "roster_state.json"), "w"))
    open(os.path.join(os.environ["SWARM_SW"], "MODE"), "w").write("M5\n")   # post-cutover dispatcher
    json.dump({"M4": {"t": 1}, "M5": {"t": 1}}, open(os.path.join(os.environ["SWARM_SW"], "hooks_verified.json"), "w"))
    os.environ["SWARM_CLAUDE"] = os.path.join(HERE, "fake_claude.py")
    os.environ["SWARM_STARTED_S"] = "0.2"
    os.environ["DEBT_RUN_NODE"] = os.path.join(t, "node")
    os.environ["FAKE_PLAN"] = os.path.join(t, "plan.json")
    return t


roster_state = {}
t = setup()
os.environ["DEBT_NODE"] = os.path.join(t, "node")
import common as C, jobq as Q, swarmd as D, sources
sources.SOURCES = []          # sources have their own test; here the dispatcher alone


def plan(rules):
    json.dump(rules, open(os.environ["FAKE_PLAN"], "w"))


def run_until_idle(maxc=40):
    for i in range(maxc):
        D.cycle(i)
        if not Q.jobs(None, "running"):
            pend = [j for j in Q.jobs(None, "pending") if j["not_before"] <= C.now()]
            if not pend:
                return
        time.sleep(0.15)


def reap_only():
    rn = D.runnable; D.runnable = lambda c: []
    try:
        D.cycle(1)
    finally:
        D.runnable = rn


def reset():
    for _ in range(30):
        if not Q.jobs(None, "running"):
            break
        D.cycle(99); time.sleep(0.3)
    for s_ in ("pending", "running", "held"):
        for j in Q.jobs(None, s_):
            Q.move(j, s_, "failed", "cleanup", result={"state": "x"})
    for v in EXP.values():
        D.set_rstate(v, ack=C.head())
    for f in ("usage_pause.json", "PAUSE"):
        if os.path.exists(C.p(f)):
            os.unlink(C.p(f))


def mk(role, kind, write, task="T1", **f):
    base = {"item": "x", "target": write[0] if write else "-", "why": "w", "md5": "-", "note": "n"}
    base.update(f)
    j = Q.make(role, kind, task=task, source="tasks:T1", fields=base, write=write)
    assert Q.enqueue(j)[0], Q.check(j)
    return j


R = os.environ["SWARM_REPO"]
# 1. ok: housekeeping writes its file, committed with trailers, cost recorded, env only for the child
plan([{"match": "Housekeeping a1", "write": {"bs_optimizer/knowledge/a1.md": "hello\n"}, "result": "done", "envdump": os.path.join(t, "env.json"), "cost": 1.25}])
j1 = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/a1.md"], item="a1")
run_until_idle()
_, st, jj = Q.find(j1["id"])
T.ok(st == "done", "ok job done (%s %s)" % (st, jj.get("result")))
log = subprocess.check_output(["git", "-C", R, "log", "-1", "--format=%B"]).decode()
T.ok("Swarm-Job: %s" % j1["id"] in log and "Swarm-Role: knowledge" in log, "commit carries Swarm-Job/Swarm-Role trailers")
tr = subprocess.check_output(["git", "-C", R, "log", "-1", "--format=%(trailers:key=Swarm-Job,valueonly)"]).decode().strip()
T.ok(tr == j1["id"], "Swarm-Job parses as a git trailer (%r)" % tr)
env = json.load(open(os.path.join(t, "env.json")))
T.ok(env["CUDA_VISIBLE_DEVICES"] == "" and env["YDEV"] == "cpu" and env["SWARM_JOB"] == j1["id"], "child env set")
T.ok("SWARM_JOB" not in os.environ, "dispatcher env not exported")
ends = [e for e in C.read_jsonl(C.p("jobs.jsonl")) if e.get("ev") == "end" and e["id"] == j1["id"]]
T.ok(ends and ends[0].get("cost_usd") == 1.25 and ends[0].get("input_tokens") == 100, "cost in jobs.jsonl")
calls = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls")]
a = calls[-1]["argv"]
T.ok(a[:2] == ["--resume", EXP["knowledge"]] and "--fork-session" in a and "-p" in a and "json" in a, "fork command line")
# 2. usage limit: requeued with not_before, account paused, nothing failed
plan([{"match": "Housekeeping u1", "raw": "", "stderr": "You are out of usage credits", "exit": 1}])
j2 = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/u1.md"], item="u1")
D.cycle(0); time.sleep(0.4); D.cycle(1)
_, st, jj = Q.find(j2["id"])
T.ok(st == "pending" and jj["attempts"] == 0, "usage_limit: job requeued, nothing failed (%s)" % st)
T.ok(D.usage_paused() and os.path.exists(C.p("PAUSE")), "usage limit pauses forks and the swarm")
os.environ["SWARM_NOW"] = str(time.time() + 30 * 86400)
T.ok(D.usage_paused() and D.runnable([jj]) == [], "still paused a month later: no timer ends it, the job is not launched")
os.environ.pop("SWARM_NOW")
T.ok(any(it.get("kind") == "usage_limit" for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "owner told to resume")
os.unlink(C.p("usage_pause.json")); os.unlink(C.p("PAUSE")); Q.move(jj, "pending", "failed", "test cleanup", result={"state": "x"})
# 2b. 2026-12-14 parallel facts: fact jobs run side by side, never beside a job that edits INDEX.md / ASSETS.md
_fa = Q.make("knowledge", "fact", task="TA", source="records:fact:ra", fields={"item": "ra", "target": "bs_optimizer/knowledge/", "note": "-"})
_fb = Q.make("knowledge", "fact", task="TB", source="records:fact:rb", fields={"item": "rb", "target": "bs_optimizer/knowledge/", "note": "-"})
_fu = Q.make("knowledge", "followup", task="TC", source="debt:x", fields={"item": "i", "why": "w", "target": "bs_optimizer/knowledge/"}, write=["bs_optimizer/knowledge/"])
for _k, _j in enumerate((_fa, _fb, _fu)):
    _j["created"] = 1000 + _k; Q.enqueue(_j)
_ids = lambda r: sorted(j["id"] for j, _ in r)
T.ok(_ids(D.runnable([_fa, _fb, _fu])) == sorted([_fa["id"], _fb["id"]]), "two fact jobs launch together; the knowledge/ follow-up waits")
_fu["created"] = 1
T.ok(_ids(D.runnable([_fa, _fb, _fu])) == [_fu["id"]], "an older knowledge/ follow-up goes first and the facts wait")
_fu["created"] = 1002
Q.move(_fa, "pending", "running", "test")
T.ok(_ids(D.runnable([_fb, _fu])) == [_fb["id"]], "a fact runs: another fact may start, the follow-up may not")
_fu["created"] = 1
T.ok(D.runnable([_fb, _fu]) == [], "a follow-up waiting on running facts holds new facts back, so it is not starved")
for _j in (_fa,):
    Q.move(_j, "running", "failed", "test cleanup", result={"state": "x"})
for _j in (_fb, _fu):
    Q.move(_j, "pending", "failed", "test cleanup", result={"state": "x"})
# 2a. 2026-12-13: a resumed fork reports its parent session's total; the job's own cost is its share by token weight
fk = {"type": "result", "subtype": "success", "total_cost_usd": 13.05,
      "usage": {"input_tokens": 2, "cache_read_input_tokens": 159628, "output_tokens": 890, "cache_creation": {"ephemeral_1h_input_tokens": 2070}},
      "modelUsage": {"m": {"inputTokens": 7007, "outputTokens": 61868, "cacheReadInputTokens": 10445086,
                           "cacheCreationEphemeral5mInputTokens": 315430, "cacheCreationEphemeral1hInputTokens": 1014461}}}
c = D.cost_of(fk)
T.ok(0.05 < c["cost_usd"] < 0.15 and c["session_cost_usd"] == 13.05, "fork cost: this run's share, not the session total (%s)" % c)
T.ok(D.cost_of({"total_cost_usd": 1.25, "usage": {"input_tokens": 100}})["cost_usd"] == 1.25, "no modelUsage: the reported total")
calls_f = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls")]
T.ok(any("--fork-session" in x["argv"] and x["argv"][-1].startswith("You are a dispatcher fork of the knowledge expert") for x in calls_f),
     "a fork is told it is a fork, not the frozen expert")
import forms as F
T.ok(not F.holds("FOLLOW-UP: D24-x -> answered: a.md\n1. No closed-role hold here; it quotes the active role's hold."),
     "a FOLLOW-UP '-> answered' that mentions the word hold is not a hold")
T.ok(F.holds("FOLLOW-UP: D24-x -> trigger: task Tb state done"), "a FOLLOW-UP '-> trigger' is a hold")
T.ok(not F.holds("The task stays on hold until Tb finishes."), "prose is not searched for holds: only the FOLLOW-UP kind field counts")
# 2b. 2026-12-13: a successful result whose JSON carries 'credential_expires_at' / 'fallback_credit' is not a usage limit
okres = {"type": "result", "subtype": "success", "is_error": False, "result": "done", "fallback_credit": None,
         "credential_expires_at": "2026-12-29T09:23:45Z"}
T.ok(not D.job_usage_limited(0, json.dumps(okres), "", okres), "success JSON with 'credit' key names is not a usage limit")
bad = {"type": "result", "subtype": "error", "is_error": True, "result": "Claude AI usage limit reached"}
T.ok(D.job_usage_limited(1, json.dumps(bad), "", bad), "an error result naming a usage limit is one")
T.ok(D.job_usage_limited(1, "", "You are out of usage credits", None), "stderr naming a usage limit with no JSON is one")
# 2c. a retry never inherits the last attempt's .rc (it would be reaped as done while still running)
plan([{"match": "Housekeeping r1", "result": "new attempt", "sleep": 1.2}])
j2c = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/r1.md"], item="r1")
o2c = C.p("out", j2c["id"]); os.makedirs(os.path.dirname(o2c), exist_ok=True)
open(o2c + ".rc", "w").write("1\n"); open(o2c + ".json", "w").write('{"type": "result", "is_error": true, "result": "old"}')
D.cycle(0); time.sleep(0.5); D.cycle(1)
_, st, _ = Q.find(j2c["id"])
T.ok(st == "running" and os.path.exists(o2c + ".prev.rc"), "retry: the old .rc moved aside, the new attempt not reaped early (%s)" % st)
reset()
# 2d. an expert_init whose last output is a complete success of its own session is reaped, not rerun
cand = "12345678-aaaa-bbbb-cccc-1234567890ab"
j2d = Q.make("theory", "expert_init", source="owner:1", fields={"files": "bs_optimizer/x.md", "candidate": cand, "model": ""}, read=[], write=[])
T.ok(Q.enqueue(j2d)[0], "expert_init enqueued")
o2d = C.p("out", j2d["id"])
open(o2d + ".rc", "w").write("0\n")
open(o2d + ".json", "w").write(json.dumps({"type": "result", "subtype": "success", "is_error": False, "session_id": cand,
                                          "result": "RESTATEMENT: theory | x", "total_cost_usd": 0.6, "fallback_credit": None}))
ncalls = len(open(os.environ["FAKE_PLAN"] + ".calls").read().splitlines())
_, _, jj = Q.find(j2d["id"])
T.ok(D.start_job(jj, {"expert": None}) is True and os.path.exists(o2d + ".reused"), "expert_init with a prior success: not relaunched")
T.ok(len(open(os.environ["FAKE_PLAN"] + ".calls").read().splitlines()) == ncalls, "no claude call for the reused run")
T.ok(any(e.get("ev") == "REUSED_PRIOR" and e["id"] == j2d["id"] for e in C.read_jsonl(C.p("jobs.jsonl"))), "REUSED_PRIOR logged")
reap_only()
ends = [e for e in C.read_jsonl(C.p("jobs.jsonl")) if e.get("ev") == "end" and e["id"] == j2d["id"]]
T.ok(ends and ends[-1].get("reused_prior_run") and not ends[-1].get("cost_usd"), "reused run: no second cost (%s)" % (ends[-1] if ends else None))
reset()
# 3. crash: 2 retries then failed + owner item + debt line
plan([{"match": "Housekeeping c1", "raw": "", "stderr": "Traceback boom", "exit": 1}])
j3 = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/c1.md"], item="c1")
run_until_idle()
_, st, jj = Q.find(j3["id"])
T.ok(st == "failed" and jj["attempts"] == 2, "crash: 2 retries then failed (%s, %s)" % (st, jj.get("attempts")))
T.ok("RETRY (fix this): error" in jj["text"], "retry text carries the error tail")
T.ok(any(j3["id"] in it["text"] for it in C.read_jsonl(C.p("owner/QUEUE.jsonl"))), "owner item for terminal failure")
T.ok(j3["id"] in open(C.p("debt_jobs.txt")).read(), "debt line for terminal failure")
# 4. bad form: propose_next with prose -> 1 retry then held
plan([{"match": "Propose the next", "result": "I think we should do more work."}])
j4 = Q.make("theory", "propose_next", source="propose_next:empty", fields={"items": "none"}, write=["bs_optimizer/theory/inbox/p.md"])
Q.enqueue(j4)
run_until_idle()
_, st, jj = Q.find(j4["id"])
T.ok(st == "held" and jj["attempts"] == 1, "bad_form: 1 retry then held (%s)" % st)
# 5. write outside the write set: reverted (tracked restored, untracked quarantined), bad_form
_env.commit("t", bs_optimizer__knowledge__keep_md="orig\n")
plan([{"match": "Housekeeping o1", "write": {"bs_optimizer/knowledge/o1.md": "mine\n", "bs_optimizer/knowledge/keep_md": "CLOBBER\n", "bs_optimizer/stray.md": "x"}}])
j5 = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/o1.md"], item="o1")
D.cycle(0); time.sleep(0.5); reap_only()
_, st, jj = Q.find(j5["id"])
T.ok(open(os.path.join(R, "bs_optimizer/knowledge/keep_md")).read() == "orig\n", "tracked file outside set restored")
T.ok(not os.path.exists(os.path.join(R, "bs_optimizer/stray.md")) and os.listdir(C.p("quarantine", j5["id"])), "untracked file quarantined")
T.ok(st == "pending" and "outside" in json.dumps(C.read_jsonl(C.p("jobs.jsonl"))[-1]), "job bad_form on outside write (%s)" % st)
for s in ("pending",):
    for j in Q.jobs(None, s):
        Q.move(j, s, "failed", "cleanup", result={"state": "x"})
subprocess.call(["git", "-C", R, "checkout", "-q", "--", "."]); subprocess.call(["git", "-C", R, "clean", "-qfd", "bs_optimizer/knowledge"])
# 6. another chat's earlier uncommitted edit is not reverted
open(os.path.join(R, "bs_optimizer/knowledge/keep_md"), "w").write("other chat edit\n")
plan([{"match": "Housekeeping k2", "write": {"bs_optimizer/knowledge/k2.md": "ok\n"}}])
j6 = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/k2.md"], item="k2")
run_until_idle()
T.ok(open(os.path.join(R, "bs_optimizer/knowledge/keep_md")).read() == "other chat edit\n" and Q.find(j6["id"])[1] == "done", "pre-job edits of other chats untouched")
subprocess.call(["git", "-C", R, "checkout", "-q", "--", "."])
# 7. overlapping writes: second job waits for the lock
plan([{"match": "Housekeeping L", "write": {"bs_optimizer/knowledge/L.md": "1\n"}, "sleep": 1.0}])
ja = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/L.md"], item="La"); time.sleep(1.1)
jb = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/L.md"], item="Lb")
D.cycle(0)
T.ok(Q.find(ja["id"])[1] == "running" and Q.find(jb["id"])[1] == "pending", "overlapping write waits")
run_until_idle()
T.ok(Q.find(jb["id"])[1] in ("done", "held", "pending", "failed") and Q.find(ja["id"])[1] == "done", "first done; second ran after")
for j in Q.jobs(None, "pending"):
    Q.move(j, "pending", "failed", "cleanup", result={"state": "x"})
# 8. stale expert -> update job; no fork launches; update names no FAILURES.md while a calib case is pending
os.makedirs(C.p("calib_pending"), exist_ok=True); open(C.p("calib_pending", "theory"), "w").write("case\n")
_env.commit("rules", bs_optimizer__CHARTER_md="# CHARTER\nrule 2\n", bs_optimizer__SWARM_SETUP_md="x\n")
os.makedirs(os.path.join(R, "bs_optimizer/compact"), exist_ok=True); os.rename(os.path.join(R, "bs_optimizer/CHARTER_md"), os.path.join(R, "bs_optimizer/compact/CHARTER.compact.md")); os.rename(os.path.join(R, "bs_optimizer/SWARM_SETUP_md"), os.path.join(R, "bs_optimizer/compact/SWARM_SETUP.compact.md"))
os.makedirs(os.path.join(R, "bs_optimizer/theory"), exist_ok=True)
open(os.path.join(R, "bs_optimizer/theory/FAILURES.md"), "w").write("fl\n")
h1 = _env.commit("rules2")
_env.commit("rules3", bs_optimizer__AUDIT_RUBRIC_md="r\n"); os.rename(os.path.join(R, "bs_optimizer/AUDIT_RUBRIC_md"), os.path.join(R, "bs_optimizer/compact/AUDIT_RUBRIC.compact.md")); h2 = _env.commit("rules3b")
plan([{"match": "Housekeeping s1", "write": {"bs_optimizer/active/s1.md": "x\n"}},
      {"match": "UPDATE to", "result": "UPDATED %s bs_optimizer/compact/CHARTER.compact.md bs_optimizer/compact/SWARM_SETUP.compact.md bs_optimizer/compact/AUDIT_RUBRIC.compact.md" % h2,
       "reads": ["bs_optimizer/compact/CHARTER.compact.md", "bs_optimizer/compact/SWARM_SETUP.compact.md", "bs_optimizer/compact/AUDIT_RUBRIC.compact.md"]}])
js = mk("theory", "housekeeping", ["bs_optimizer/active/s1.md"], item="s1")
D.ensure_updates()
ups = [j for j in Q.jobs("theory", "pending") if j["kind"] == "update"]
T.ok(len(ups) == 1, "two rule commits -> one update job (%d)" % len(ups))
T.ok(ups and "FAILURES" not in ups[0]["fields"]["files"] and "CHARTER" in ups[0]["fields"]["files"], "update list drops FAILURES while a calib case is pending")
D.cycle(0)
T.ok(Q.find(js["id"])[1] == "pending", "no fork of a stale expert")
calls_before = len(open(os.environ["FAKE_PLAN"] + ".calls").read().split("\n"))
run_until_idle()
up = Q.find(ups[0]["id"])
T.ok(up[1] == "done", "update acked (%s %s)" % (up[1], (up[2] or {}).get("result")))
ln = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls") if l.strip()]
uc = [c for c in ln if c["job"] == ups[0]["id"]]
T.ok(uc and "--fork-session" not in uc[0]["argv"], "update resumes the expert itself (no fork)")
T.ok(D.rstate()[EXP["theory"]].get("context_tokens") == 50010, "expert context size recorded at UPDATE")
T.ok(Q.find(js["id"])[1] == "done", "fork launched after the update")
# lazy updates (2026-12-14): a stale expert with no pending fork gets no update yet
_env.commit("r3c", bs_optimizer__compact__CHARTER_compact_md="c2\n")
os.replace(os.path.join(R, "bs_optimizer/compact/CHARTER_compact_md"), os.path.join(R, "bs_optimizer/compact/CHARTER.compact.md")); _env.commit("r3d")
D.ensure_updates()
T.ok(not [j for j in Q.jobs("theory", "pending") if j["kind"] == "update"], "lazy update: no pending theory fork, no update job")
D.set_rstate(D.expert_of("theory")[0], ack=C.head())    # the tests below start from an up-to-date expert
D.UPDATE_LAZY = False                                   # and assume an update is made at once
# 9. update ack without the Reads: bad_form
_env.commit("r4", bs_optimizer__WORKER_GUIDE_md="w\n"); os.rename(os.path.join(R, "bs_optimizer/WORKER_GUIDE_md"), os.path.join(R, "bs_optimizer/compact/WORKER_GUIDE.compact.md")); h3 = _env.commit("r4b")
plan([{"match": "UPDATE to", "result": "UPDATED %s bs_optimizer/compact/WORKER_GUIDE.compact.md" % h3, "reads": []}])
D.ensure_updates(); u2 = [j for j in Q.jobs("theory", "pending") if j["kind"] == "update"][0]
D.cycle(0); time.sleep(0.4); reap_only()
T.ok(Q.find(u2["id"])[1] == "pending" and Q.find(u2["id"])[2]["attempts"] == 1, "UPDATED without Reads is bad_form")
# 10. fork requested during update waits; update requested while a fork runs waits
plan([{"match": "UPDATE to", "result": "UPDATED %s bs_optimizer/compact/WORKER_GUIDE.compact.md" % h3, "reads": ["bs_optimizer/compact/WORKER_GUIDE.compact.md"], "sleep": 4.0},
      {"match": "Housekeeping w", "write": {"bs_optimizer/active/w.md": "x\n"}, "sleep": 1.0}])
D.cycle(0)
jw = mk("theory", "housekeeping", ["bs_optimizer/active/w.md"], item="w1")
D.cycle(1)
T.ok(Q.find(u2["id"])[1] == "running" and Q.find(jw["id"])[1] == "pending", "fork waits during update")
run_until_idle()
T.ok(Q.find(jw["id"])[1] == "done", "fork ran after update")
jw2 = mk("theory", "housekeeping", ["bs_optimizer/active/w2.md"], item="w2")
plan([{"match": "Housekeeping w2", "write": {"bs_optimizer/active/w2.md": "x\n"}, "sleep": 4.0},
      {"match": "UPDATE to", "result": "UPDATED HEAD", "reads": []}])
D.cycle(0)
_env.commit("r5", bs_optimizer__node__FORMAT_md="f\n"); os.rename(os.path.join(R, "bs_optimizer/node/FORMAT_md"), os.path.join(R, "bs_optimizer/node/FORMAT.md")); _env.commit("r5b")
D.cycle(1)
u3 = [j for j in Q.jobs("theory", "pending") if j["kind"] == "update"]
T.ok(Q.find(jw2["id"])[1] == "running" and len(u3) == 1, "update waits while a fork runs")
run_until_idle(10)
for s in ("pending", "held"):
    for j in Q.jobs(None, s):
        Q.move(j, s, "failed", "cleanup", result={"state": "x"})
reset()
# 10b. a file the expert already holds is sent as a diff (no Read); a new file is Read (2026-12-14)
_ack = D.expert_of("theory")[2]
_held = os.path.join(R, "bs_optimizer/compact/WORKER_GUIDE.compact.md")
open(_held, "a").write("added line for the diff\n")
_env.commit("r6", bs_optimizer__compact__NEWRULE_md="n\n"); os.rename(os.path.join(R, "bs_optimizer/compact/NEWRULE_md"), os.path.join(R, "bs_optimizer/compact/NEWRULE.compact.md"))
_h = _env.commit("r6b")
_frac0 = D.UPDATE_DIFF_FRAC; D.UPDATE_DIFF_FRAC = 100.0          # the test files are a few bytes long
_b, _r = D.update_body(_ack, ["bs_optimizer/compact/WORKER_GUIDE.compact.md", "bs_optimizer/compact/NEWRULE.compact.md"])
T.ok("+added line for the diff" in _b and _r == ["bs_optimizer/compact/NEWRULE.compact.md"],
     "update body: held file as a diff, new file as a Read (%s)" % _r)
D.ensure_updates(); u4 = [j for j in Q.jobs("theory", "pending") if j["kind"] == "update"]
T.ok(len(u4) == 1 and "added line for the diff" in u4[0]["text"] and "WORKER_GUIDE" not in u4[0]["fields"]["reads"],
     "update job carries the diff in its prompt; the held file needs no Read (%s)" % (u4[0]["fields"].get("reads") if u4 else None))
plan([{"match": "UPDATE to", "result": "UPDATED %s %s" % (_h, u4[0]["fields"]["files"] if u4 else ""), "reads": (u4[0]["fields"]["reads"].split() if u4 else [])}])
run_until_idle(10)
T.ok(u4 and Q.find(u4[0]["id"])[1] == "done", "diff update acked with Reads of the new files only (%s)" % (Q.find(u4[0]["id"])[2] or {}).get("result") if u4 else "")
D.UPDATE_DIFF_FRAC = _frac0
_b2, _r2 = D.update_body(_ack, ["bs_optimizer/compact/WORKER_GUIDE.compact.md"])
T.ok(_r2 == ["bs_optimizer/compact/WORKER_GUIDE.compact.md"], "a diff over half the file's size is Read in full")
_old = Q.make("theory", "update", source="t", fields={"head": "x", "files": "a b", "expert": "e"})
T.ok("Read these files (one Read each): a b" in _old["text"], "an update job without a body field renders the old Read wording")
# 10c. expert rebuild (2026-12-14): a compacted or oversized expert gets one automatic make-expert; the update and
# expert_init sessions never auto-compact
_sid = D.expert_of("theory")[0]
D.set_rstate(_sid, compactions=0, context_tokens=10)
T.ok(D.rebuild_reason("theory", _sid) is None, "rebuild: a small uncompacted expert is kept")
D.set_rstate(_sid, context_tokens=D.REBUILD_ABS + 1)
T.ok("over the limit" in (D.rebuild_reason("theory", _sid) or ""), "rebuild: an expert over the size limit")
D.set_rstate(_sid, compactions=2, context_tokens=10)
T.ok("auto-compacted 2" in (D.rebuild_reason("theory", _sid) or ""), "rebuild: a compacted expert")
_made = []
import experts as _E
_mk0 = _E.make
_E.make = lambda role, model=None, source="": (_made.append((role, source)), "cand-1")[1]
D.expert_rebuild(); D.expert_rebuild()
_E.make = _mk0
T.ok([m[0] for m in _made].count("theory") == 1 and any(it["kind"] == "expert_rebuild" for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))),
     "rebuild: one make-expert per role per REBUILD_GAP, an INFO item (%s)" % _made)
D.set_rstate(_sid, compactions=0, context_tokens=10)
_ln = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls") if l.strip()]
_uc = [c for c in _ln if "UPDATE to" in " ".join(c["argv"])]
_fc = [c for c in _ln if "--fork-session" in c["argv"]]
T.ok(_uc and all(c.get("nocompact") == "1" for c in _uc) and _fc and not any(c.get("nocompact") for c in _fc),
     "updates run with DISABLE_AUTO_COMPACT=1, forks without")
# 10d. STATUS.json: one records job when a task changed, at most every STATUS_GAP (2026-12-14)
C.write_json(C.p("tasks", "ST1.json"), {"id": "ST1", "state": "DRAFTED", "history": []})
D.status_job(); D.status_job()
_sj = [j for j in Q.jobs("coordinator", "pending") if j["kind"] == "records" and j["source"].startswith("dispatcher:status:")]
T.ok(len(_sj) == 1 and _sj[0]["fields"]["item"] == "status" and _sj[0]["write"] == ["bs_optimizer/STATUS.json"], "status job: one STATUS-only records job")
Q.move(_sj[0], "pending", "done", "t", result={"state": "ok"})
D.status_job()
T.ok(not [j for j in Q.jobs("coordinator", "pending") if j["kind"] == "records" and j["source"].startswith("dispatcher:status:")], "status job: not again within STATUS_GAP")
# 11. scripted kinds never forked
jr = Q.make("coordinator", "records", source="dispatcher:t", fields={"item": "STATUS"}, write=["bs_optimizer/STATUS.json"])
Q.enqueue(jr)
n0 = len(open(os.environ["FAKE_PLAN"] + ".calls").read().split("\n"))
D.cycle(0)
T.ok(len(open(os.environ["FAKE_PLAN"] + ".calls").read().split("\n")) == n0, "scripted kind not forked")
T.ok(not D.fork_allowed(jr), "fork_allowed refuses a scripted kind")
Q.move(Q.jobs("coordinator", "pending")[0], "pending", "failed", "cleanup", result={"state": "x"}) if Q.jobs("coordinator", "pending") else None
# a non-active note write waits while the task's active note is being written
_wr = [{"id": "r1", "role": "active", "write": ["bs_optimizer/active/gates/notes/TX_active.md"]}]
T.ok(D.waits_for_active_note({"id": "c1", "role": "closed", "write": ["bs_optimizer/active/gates/notes/TX_closed.md"]}, _wr)
     and not D.waits_for_active_note({"id": "c2", "role": "closed", "write": ["bs_optimizer/active/gates/notes/TY_closed.md"]}, _wr)
     and not D.waits_for_active_note({"id": "a1", "role": "active", "write": ["bs_optimizer/active/gates/notes/TX_active.md"]}, _wr),
     "audits wait for their task's active note in progress, others and active itself do not")
T.ok(D.waits_for_active_note({"id": "c3", "role": "theory", "write": ["bs_optimizer/active/gates/notes/TX_theory.md"]},
                             [{"id": "p1", "role": "active", "write": ["bs_optimizer/active/gates/notes/TX_active.md"]}]),
     "a pending active job on the task also makes the audit wait (the caller passes running + pending active jobs)")
# 12. routing: outbound request -> job for the named role; owner_question -> owner queue
ob = '```outbound\n[{"kind": "request", "role": "code", "item": "R1", "target": "bs_optimizer/active/inbox/r1.md", "text": "check X"}, {"kind": "owner_question", "text": "may we?"}, {"kind": "owed", "role": "theory", "item": "O1", "target": "bs_optimizer/theory/o1.md", "text": "owed Y"}]\n```'
plan([{"match": "Housekeeping ro", "write": {"bs_optimizer/knowledge/ro.md": "x\n"}, "result": "done\n" + ob}])
jro = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/ro.md"], item="ro")
run_until_idle(6)
cj = [j for s in ("pending", "running", "done", "failed", "held") for j in Q.jobs("code", s) if j["source"] == "outbound:%s" % jro["id"]]
T.ok(len(cj) == 1 and cj[0]["kind"] == "followup" and cj[0]["fields"]["quote"] == "check X", "outbound request routed as a code job")
T.ok(any("may we?" in it["text"] for it in C.read_jsonl(C.p("owner/QUEUE.jsonl"))), "owner_question routed to the owner queue")
tj = [j for s_ in ("pending", "running", "done", "failed", "held") for j in Q.jobs("theory", s_) if j["source"] == "outbound:%s" % jro["id"]]
T.ok(len(tj) == 1 and tj[0]["kind"] == "followup" and tj[0]["fields"].get("quote") == "owed Y", "owed item for a non-knowledge role: a follow-up with its text (%s)" % [(j["kind"], j["fields"].get("quote")) for j in tj])
# 13. request-like prose without outbound: no longer a keyword rejection
plan([{"match": "Housekeeping rq", "write": {"bs_optimizer/knowledge/rq.md": "x\n"}, "result": "Please run the check."}])
jrq = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/rq.md"], item="rq")
D.cycle(0); time.sleep(0.4); reap_only()
T.ok(Q.find(jrq["id"])[1] == "done", "request words in prose are not searched for (owner 2026-12-13): the job is accepted")
for s in ("pending", "running"):
    for j in Q.jobs(None, s):
        Q.move(j, s, "failed", "cleanup", result={"state": "x"})
# 14. timeout kills the process group
lim = {"TIMEOUT_S": {"default": 1}}
json.dump(lim, open(C.p("limits.json"), "w"))
plan([{"match": "Housekeeping slow", "sleep": 30}])
jt = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/slow.md"], item="slow")
D.cycle(0); pid = C.read_json(C.p("out", jt["id"] + ".pid"))["pid"]; time.sleep(1.3); D.cycle(1)
time.sleep(0.2)
T.ok(Q.find(jt["id"])[2]["attempts"] == 1 and not os.path.exists("/proc/%d" % pid) or open("/proc/%d/stat" % pid).read().split()[2] == "Z", "timeout killed the process group")
os.unlink(C.p("limits.json"))
for s in ("pending", "running"):
    for j in Q.jobs(None, s):
        Q.move(j, s, "failed", "cleanup", result={"state": "x"})
# 15. identity: second dispatcher exits loud; stale heartbeat line; adoption refused for a reused pid; dead pid w/ complete output
p1 = subprocess.Popen([sys.executable, os.path.join(os.path.dirname(HERE), "swarmd.py"), "--loop"], env=dict(os.environ))
time.sleep(1.5)
r2 = subprocess.run([sys.executable, os.path.join(os.path.dirname(HERE), "swarmd.py"), "--once"], env=dict(os.environ), stderr=subprocess.PIPE)
T.ok(r2.returncode == 3 and b"second dispatcher" in r2.stderr, "second dispatcher exits loud")
p1.terminate(); p1.wait()
C.write_json(C.p("heartbeat"), {"time": C.now() - 1000, "cycle": 1})
T.ok((D.stale_line() or "").startswith("DISPATCHER STALE"), "stale heartbeat reported")
jx = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/x.md"], item="x"); Q.move(jx, "pending", "running", "t")
C.write_json(C.p("out", jx["id"] + ".pid"), {"host": "testhost", "pid": os.getpid(), "start_time": C.proc_start(os.getpid()), "job": jx["id"], "t0": C.now()})
D.adopt()
T.ok(Q.find(jx["id"])[1] == "pending", "reused pid (cmdline lacks job id) not adopted: job ended error and retried")
Q.move(Q.find(jx["id"])[2], "pending", "running", "t")
C.write_json(C.p("out", jx["id"] + ".pid"), {"host": "testhost", "pid": 999999, "start_time": 1, "job": jx["id"], "t0": C.now()})
open(C.p("out", jx["id"] + ".json"), "w").write(json.dumps({"result": "done", "is_error": False}))
D.adopt(); D.cycle(0)
T.ok(Q.find(jx["id"])[1] == "done", "dead pid with complete output is validated, not discarded")
# 16. PAUSE: nothing new starts
C.write_json(C.p("PAUSE"), {"time": C.now(), "words": "pause"})
jp = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/p.md"], item="p")
D.cycle(0)
T.ok(Q.find(jp["id"])[1] == "pending", "PAUSE: no new launch")
os.unlink(C.p("PAUSE"))
# 2026-12-13: dirty leftovers. (a) a write path no running job writes is an orphan: copied to quarantine, restored, launched
import shutil as _sh, time as _tm
_g = lambda *a: subprocess.check_output(["git", "-C", R] + list(a)).decode()
os.makedirs(os.path.join(R, "bs_optimizer/knowledge"), exist_ok=True)
open(os.path.join(R, "bs_optimizer/knowledge/orph.md"), "w").write("committed\n"); _g("add", "-A"); _g("commit", "-qm", "orph base")
open(os.path.join(R, "bs_optimizer/knowledge/orph.md"), "w").write("leftover of a refused job\n")
open(os.path.join(R, "bs_optimizer/knowledge/new_orph.md"), "w").write("untracked leftover\n")
jo = mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/orph.md", "bs_optimizer/knowledge/new_orph.md"], item="o")
cleaned = D.clean_orphans(jo, [])
T.ok(sorted(cleaned) == ["bs_optimizer/knowledge/new_orph.md", "bs_optimizer/knowledge/orph.md"] and D.write_paths_clean(jo), "orphans cleaned (%s)" % cleaned)
qd = C.p("quarantine", "orphan-" + jo["id"])
T.ok(open(os.path.join(qd, "bs_optimizer__knowledge__orph.md")).read() == "leftover of a refused job\n" and
     os.path.exists(os.path.join(qd, "bs_optimizer__knowledge__new_orph.md")), "orphans kept in quarantine")
open(os.path.join(R, "bs_optimizer/knowledge/orph.md"), "w").write("being written\n")
T.ok(D.clean_orphans(jo, ["bs_optimizer/knowledge/"]) == [] and not D.write_paths_clean(jo), "a path a running job writes is not touched")
_g("checkout", "--", "bs_optimizer/knowledge/orph.md")
Q.move(jo, "pending", "failed", "test cleanup", result={"state": "x"})
# (b) a revert never restores a job-start copy over a file committed since the job started
f2 = "bs_optimizer/knowledge/race.md"
open(os.path.join(R, f2), "w").write("dirty at start\n")
jr = mk("theory", "housekeeping", ["bs_optimizer/theory/x.md"], item="r")
_snap = D.dirty_snapshot(jr)
T.ok(f2 in _snap, "race.md is in the job-start snapshot")
C.write_json(C.p("out", jr["id"] + ".snapidx"), {"snap": _snap, "t0": _tm.time() - 5})
open(os.path.join(R, f2), "w").write("final\n"); _g("add", f2); _g("commit", "-qm", "another job commits race.md")
D.post_job_diff(jr, [])
T.ok(_g("status", "--porcelain", "--", f2).strip() == "", "committed-since file left at HEAD, not restored to the job-start copy")
Q.move(jr, "pending", "failed", "test cleanup", result={"state": "x"})
# (c) a file code cleans while a job runs is neither the job's write nor put back at its end
f3 = "bs_optimizer/knowledge/left3.md"
open(os.path.join(R, f3), "w").write("base\n"); _g("add", f3); _g("commit", "-qm", "left3 base")
open(os.path.join(R, f3), "w").write("leftover\n")
jc = mk("theory", "housekeeping", ["bs_optimizer/theory/y.md"], item="c")
_snap3 = D.dirty_snapshot(jc)
_tm.sleep(1.1)
C.write_json(C.p("out", jc["id"] + ".snapidx"), {"snap": _snap3, "t0": _tm.time()})   # job starts after the base commit
_tm.sleep(1.1)
D.clean_orphans({"id": "retire-t", "write": ["bs_optimizer/"]}, [])
T.ok(_g("status", "--porcelain", "--", f3).strip() == "", "cleanup reset left3.md")
_v = D.post_job_diff(jc, [])
T.ok(f3 not in _v and _g("status", "--porcelain", "--", f3).strip() == "", "job end: cleaned file not counted, not restored (%s)" % _v)
Q.move(jc, "pending", "failed", "test cleanup", result={"state": "x"})
# (d) a job that ended during this one (and left its file in the tree, e.g. held) is not this job's write
ja = mk("closed", "housekeeping", ["bs_optimizer/closed/a.md"], item="da")
_tm.sleep(1.1)
C.write_json(C.p("out", ja["id"] + ".snapidx"), {"snap": D.dirty_snapshot(ja), "t0": _tm.time()})
_tm.sleep(1.1)
jb = mk("theory", "housekeeping", ["bs_optimizer/theory/b4.md"], item="db")
open(os.path.join(R, "bs_optimizer/theory/b4.md"), "w").write("theory's note\n")
D.note_ended(jb)
_v = D.post_job_diff(ja, [])
T.ok("bs_optimizer/theory/b4.md" not in _v and os.path.exists(os.path.join(R, "bs_optimizer/theory/b4.md")),
     "a job that ended meanwhile owns its write (%s)" % _v)
for _j in (ja, jb):
    Q.move(_j, "pending", "failed", "test", result={"state": "x"})
os.unlink(os.path.join(R, "bs_optimizer/theory/b4.md"))
# (f) a stray write reverted at one job's end is not restored or blamed at a later job's end (q1.r1.u3.md, 2026-12-14)
_f = "bs_optimizer/theory/inbox/zz.md"; os.makedirs(os.path.join(R, "bs_optimizer/theory/inbox"), exist_ok=True)
open(os.path.join(R, _f), "w").write("base\n"); _g("add", _f); _g("commit", "-qm", "zz base")
jx = mk("theory", "housekeeping", ["bs_optimizer/theory/x5.md"], item="fx")
_tm.sleep(1.1); C.write_json(C.p("out", jx["id"] + ".snapidx"), {"snap": D.dirty_snapshot(jx), "t0": _tm.time()}); _tm.sleep(1.1)
open(os.path.join(R, _f), "a").write("stray\n")
jy = mk("closed", "housekeeping", ["bs_optimizer/closed/y5.md"], item="fy")
C.write_json(C.p("out", jy["id"] + ".snapidx"), {"snap": D.dirty_snapshot(jy), "t0": _tm.time()}); _tm.sleep(1.1)
_vx = D.post_job_diff(jx, [])
_vy = D.post_job_diff(jy, [])
T.ok(_f in _vx and _f not in _vy and _g("status", "--porcelain", "--", _f).strip() == "",
     "stray write reverted once, then neither restored nor blamed (%s / %s)" % (_vx, _vy))
# transcript attribution: the tree diff blames a job only for paths its own fork wrote
os.makedirs(os.path.join(os.environ["SWARM_PROJECTS"], "pj"), exist_ok=True)
import datetime as _dt
_ts = _tm.strftime("%Y-%m-%dT%H:%M:%S.000Z", _tm.gmtime())
with open(os.path.join(os.environ["SWARM_PROJECTS"], "pj", "sid-w.jsonl"), "w") as _h:
    _h.write(json.dumps({"type": "assistant", "timestamp": "2020-01-01T00:00:00Z", "message": {"content": [{"type": "tool_use", "name": "Edit", "input": {"file_path": R + "/bs_optimizer/closed/old.md"}}]}}) + "\n")
    _h.write(json.dumps({"type": "assistant", "timestamp": _ts, "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": "cd %s/bs_optimizer && cat >> theory/inbox/zz.md <<'EOF'\nx\nEOF\npython3 -c 'print(1 > 0)'" % R}}]}}) + "\n")
with open(os.path.join(os.environ["SWARM_PROJECTS"], "pj", "sid-n.jsonl"), "w") as _h:
    _h.write(json.dumps({"type": "assistant", "timestamp": _ts, "message": {"content": [{"type": "tool_use", "name": "Read", "input": {"file_path": R + "/" + _f}}]}}) + "\n")
_own, _str = D.own_violations(jy, {"session_id": "sid-n"}, [_f], _tm.time() - 60)
T.ok(_own == [] and _str == [_f], "a job whose transcript did not write the path is not blamed (%s %s)" % (_own, _str))
_own, _str = D.own_violations(jx, {"session_id": "sid-w"}, [], _tm.time() - 60)
T.ok(_own == [_f] and _str == [], "the writer is blamed from its transcript even after the tree was reverted (%s)" % _own)
_own, _str = D.own_violations(jx, {"session_id": "no-such"}, [_f], _tm.time() - 60)
T.ok(_own == [_f], "no transcript: the tree diff decides")
for _j in (jx, jy):
    Q.move(_j, "pending", "failed", "test", result={"state": "x"})
# (e) a fork that rewrote a whole gate note: committed lines restored, its content appended
_n = "bs_optimizer/active/gates/notes/Q_knowledge.md"
open(os.path.join(R, _n), "w").write("# old audit\nCONTRACT: c1\nverdict old\n"); _g("add", _n); _g("commit", "-qm", "q note")
open(os.path.join(R, _n), "w").write("# new audit\nCONTRACT: c2\nverdict new\n")
D.keep_notes_appended({"id": "t-e", "write": [_n]})
_c = open(os.path.join(R, _n)).read()
T.ok(_c.startswith("# old audit\nCONTRACT: c1\nverdict old\n") and "# new audit\nCONTRACT: c2\nverdict new" in _c, "rewritten note: history kept, new section appended (%r)" % _c)
open(os.path.join(R, _n), "w").write("# old audit\nCONTRACT: c1\nverdict old\n\n## second\nmore\n")
D.keep_notes_appended({"id": "t-e2", "write": [_n]})
T.ok(open(os.path.join(R, _n)).read() == "# old audit\nCONTRACT: c1\nverdict old\n\n## second\nmore\n", "an appended note is left alone")
_g("checkout", "--", _n)
# launches do not block the cycle (owner 2026-12-14: a 5 s wait per launch stalled cycles 2.5 min)
os.environ["SWARM_STARTED_S"] = "5"
plan([{"match": "Housekeeping nb", "write": {}, "sleep": 0.5}])
_nb = [mk("knowledge", "housekeeping", ["bs_optimizer/knowledge/nb%d.md" % i], item="nb%d" % i) for i in range(3)]
_t = time.time(); D.cycle(0); _dt = time.time() - _t
T.ok(_dt < 3 and all(Q.find(j["id"])[1] == "running" for j in _nb), "three launches in one cycle without the 5 s wait each (%.1fs)" % _dt)
os.environ["SWARM_STARTED_S"] = "0.2"
run_until_idle()
_ev = [(e["ev"], e["id"]) for e in C.read_jsonl(C.p("jobs.jsonl")) if e.get("id") in {j["id"] for j in _nb} and e["ev"] in ("STARTED", "FAILED_START", "end")]
T.ok(all(_ev.index(("STARTED", j["id"])) < _ev.index(("end", j["id"])) for j in _nb if ("end", j["id"]) in _ev) and
     sum(1 for e in _ev if e[0] == "STARTED") == 3, "each launch still logs STARTED, before its end (%s)" % _ev)
sys.exit(T.done())
