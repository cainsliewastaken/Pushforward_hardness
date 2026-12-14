import time
"""make-expert and the start-up expert check (fakes only: fake claude, fake grader; no real experts)."""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env


def rec(prose):
    """A fake calibration answer: the old prose (read by the fake grader) plus the record block the answer form needs."""
    import json as _j
    a = [{"case": "PC%d" % i, "part": "-", "verdict": "block", "findings": [{"source": "f.md:8", "problem": "p", "must": True}]} for i in range(1, 6)]
    return prose + "\n```record\n" + _j.dumps({"answers": a}) + "\n```\n"
import test_swarmd_setup as TS
T = _env.Tally("experts")
C, Q, D, O = TS.C, TS.Q, TS.D, TS.owner
import sources, experts as X
sources.SOURCES = []
D.load_scripts()
R = os.environ["SWARM_REPO"]; EXP = TS.EXP; SD = os.path.basename(C.bso()); PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp = os.path.dirname(C.sw())
keys = os.path.join(tmp, "keys.tsv")
open(keys, "w").write("# keys\ncase\tpart\troles\tseries\tstatus\nPC1\t-\ttheory,knowledge,closed\tPC\tACTIVE\nPC2\t-\tknowledge,closed\tPC\tACTIVE\nPC3\t-\tknowledge\tPC\tUNCHECKED\nPC4\t-\tcoordinator,active,code\tPC\tACTIVE\n")
os.environ["SWARM_KEYS"] = keys
g = os.path.join(tmp, "grader.sh")
open(g, "w").write('#!/bin/bash\nbad=0\nfor c in $(echo "$5" | tr , " "); do if grep -q "^$c OK" "$1"; then echo "$c        MATCH    ok"; elif grep -q "^$c RIGHT" "$1"; then echo "$c        MISS     relay line 2: verdict right; required finding absent: /x/"; bad=1; else echo "$c        MISS     no"; bad=1; fi; done\n[ $bad = 0 ] && { echo "DECISION: PASS"; exit 0; }; echo "DECISION: FAIL"; exit 1\n'); os.chmod(g, 0o755)
os.environ["SWARM_GRADER"] = g
os.makedirs(os.path.join(R, SD, "audit_calibration"), exist_ok=True); os.makedirs(os.path.join(R, SD, "knowledge"), exist_ok=True)
open(os.path.join(R, SD, "audit_calibration", "CASES_blind.md"), "w").write("PC1 x\nPC2 y\n")
open(os.path.join(R, SD, "knowledge", "SUMMARY.md"), "w").write("facts\n")
open(os.path.join(R, SD, "knowledge", "RUNS.md"), "w").write("run rows\n")      # a record, not an index: left out of the reading list
TS._env.commit("calib + knowledge")
for v in EXP.values():
    D.set_rstate(v, ack=C.head())
pd = os.path.join(os.environ["SWARM_PROJECTS"], "-repo"); os.makedirs(pd, exist_ok=True)
for v in EXP.values():                                   # old experts' session files (must be kept)
    open(os.path.join(pd, v + ".jsonl"), "w").write(json.dumps({"type": "assistant", "timestamp": "2026-12-01T12:00", "message": {"model": "big-model", "content": [], "usage": {"input_tokens": 400000}}}) + "\n")


def files_of(role):
    return X.role_files(role)


def init_rule(role, reads=None):
    fl = files_of(role)
    return {"match": "You are the %s expert" % role, "reads": fl if reads is None else reads,
            "result": "RESTATEMENT: %s | the goal is to test this swarm; the target is the rubric; my question is the role's.\nREAD: %s" % (role, " ".join(fl))}


def owner(n, text):
    C.append_jsonl(C.p("owner", "OWNER_LOG.jsonl"), {"n": n, "time": C.now() + 0.01 * n, "session": "s1", "text": text})


def cli(*a):
    return subprocess.run([sys.executable, os.path.join(PKG, "swarm.py")] + list(a), env=dict(os.environ, SWARM_OWNER_TOKEN="tk",
                          SWARM_SSH="/bin/true"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)


O.register_token("tk"); st = O.sessions(); st["tokens"]["tk"]["sessions"] = ["s1"]; C.write_json(C.p("sessions.json"), st)
# reading list: rule files + role dir, never calibration material or keys
fl = files_of("knowledge")
T.ok(fl and not any("audit_calibration" in f or "calib_keys" in f or "KEY" in f for f in fl) and "%s/knowledge/SUMMARY.md" % SD in fl, "reading list: rule files + role dir, no calibration paths (%d files)" % len(fl))
T.ok("%s/knowledge/RUNS.md" % SD not in fl, "index-first: knowledge reads its index files, not its records (RUNS.md left out)")
T.ok(X.calib_set("knowledge")[0] == "PC1,PC2", "role's cases from keys.tsv, ACTIVE only (UNCHECKED left out)")
# default since 2026-12-13: old experts are kept, no question, nothing built
owner(0, "start the dispatcher")
r = cli("dispatcher-start", "--prompt", "0")
T.ok(r.returncode == 0 and not X.pending_roles() and not Q.jobs(None, "pending") and b"existing expert kept" in r.stdout,
     "default start: existing experts kept, no question, no build (%s)" % r.stdout[-200:])
os.environ["SWARM_EXPERTS_ASK"] = "1"     # the question machinery below (owner 2026-12-07), switched on
# old experts -> one question, no forks for unanswered roles
owner(1, "start the dispatcher")
r = cli("dispatcher-start", "--prompt", "1")
items = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i["kind"] == "experts"]
T.ok(r.returncode == 0 and len(items) == 1 and "knowledge: " in items[0]["text"] and "big-model" in items[0]["text"] and "400000" in items[0]["text"], "old experts: ONE owner item listing each (model, context)")
NC = [r for r in C.ROLES if r != "coordinator"]   # the coordinator is the owner's chat (2026-12-13)
T.ok(X.pending_roles() == set(NC) and not Q.jobs(None, "pending"), "all roles pending; nothing made without an answer")
TS.plan([{"match": "Housekeeping hk", "write": {"%s/knowledge/hk.md" % SD: "x\n"}}])
hk = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": "hk", "target": "%s/knowledge/hk.md" % SD}, write=["%s/knowledge/hk.md" % SD]); Q.enqueue(hk)
n0 = TS.ncalls(); D.cycle(0); D.cycle(1)
T.ok(TS.ncalls() == n0 and Q.find(hk["id"])[1] == "pending", "no fork for a role until its expert question is answered")
# bound-prompt refusals
owner(2, "keep knowledge please")
T.ok(cli("experts", "--prompt", "2", "knowledge=reuse").returncode == 3, "answer words not in the prompt: refused")
owner(3, "knowledge=reuse")
T.ok(cli("experts", "--prompt", "3", "knowledge=maybe").returncode == 3, "bad choice refused")
T.ok(cli("experts", "--prompt", "3", "knowledge=reuse").returncode == 0 and "knowledge" not in X.pending_roles(), "knowledge=reuse bound to the prompt")
T.ok(cli("experts", "--prompt", "3", "knowledge=reuse").returncode == 3, "a prompt is used once")
TS.run_until_idle()
T.ok(Q.find(hk["id"])[1] == "done", "answered role's job runs")
# theory=new: fresh session, restatement + Read check, calibration fork of the NEW session, PASS -> ROSTER points at it
owner(4, "theory=new")
TS.plan([init_rule("theory"), {"match": "calibration. Answer", "result": rec("PC1 OK")}])
T.ok(cli("experts", "--prompt", "4", "theory=new").returncode == 0, "theory=new bound")
TS.run_until_idle(); TS.run_until_idle()
calls = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls")]
init = [c for c in calls if "--session-id" in c["argv"]]
T.ok(init and "--resume" not in init[-1]["argv"] and "--fork-session" not in init[-1]["argv"], "fresh session started with --session-id (not a fork)")
new_sid = init[-1]["argv"][init[-1]["argv"].index("--session-id") + 1]
cal = [c for c in calls if "calibration. Answer" in c["argv"][-1]]
T.ok(cal and cal[-1]["argv"][cal[-1]["argv"].index("--resume") + 1] == new_sid and "--fork-session" in cal[-1]["argv"], "calibration runs in a fork of the new session")
ro = json.load(open(X.roster_path()))
th = ro["roles"]["theory"]
T.ok(th["expert_session"] == new_sid and th["calib_score"] == "1/1" and th["rule_md5s"] and th["made"], "PASS: ROSTER points at the new expert (score, date, rule md5s)")
T.ok(any(x["session"] == EXP["theory"] for x in ro.get("retired_experts", [])) and os.path.exists(os.path.join(pd, EXP["theory"] + ".jsonl")), "old expert retired in ROSTER; its session file kept")
T.ok("Swarm-Job:" in subprocess.check_output(["git", "-C", R, "log", "-1", "--format=%B"]).decode(), "ROSTER change committed with a trailer")
# FAIL keeps the old expert (closed: cases PC1,PC2; answers only PC1)
owner(5, "closed=new")
TS.plan([init_rule("closed"), {"match": "calibration. Answer", "result": rec("PC1 OK\nPC2 wrong")}])
cli("experts", "--prompt", "5", "closed=new"); TS.run_until_idle(); TS.run_until_idle()
ro = json.load(open(X.roster_path()))
T.ok(ro["roles"]["closed"]["expert_session"] == EXP["closed"] and any("CALIBRATION REVIEW closed" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "misses: ROSTER unchanged, owner review line")
# strict: same score but a case the current expert matched is lost -> FAIL
C.append_jsonl(C.p("calib", "results.jsonl"), {"role": "knowledge", "expert": EXP["knowledge"], "cases": "PC1,PC2", "verdict": "FAIL", "out": os.path.join(tmp, "cur.txt")})
open(os.path.join(tmp, "cur.txt"), "w").write("PC1        MATCH    ok\nPC2        MISS     no\n")
sid = X.make("knowledge", source="owner:6")
TS.plan([init_rule("knowledge"), {"match": "calibration. Answer", "result": rec("PC2 OK")}])
TS.run_until_idle(); TS.run_until_idle()
ro = json.load(open(X.roster_path()))
T.ok(ro["roles"]["knowledge"]["expert_session"] == EXP["knowledge"], "strict: equal score but a lost case the current expert matched -> FAIL")
open(os.path.join(tmp, "cur.txt"), "w").write("PC1        MATCH    ok\nPC2        MISS     no\n")
sid2 = X.make("knowledge", source="owner:7")
TS.plan([init_rule("knowledge"), {"match": "calibration. Answer", "result": rec("PC1 OK\nPC2 OK")}])
TS.run_until_idle(); TS.run_until_idle()
T.ok(json.load(open(X.roster_path()))["roles"]["knowledge"]["expert_session"] == sid2, "strict: at least as good and nothing lost -> PASS, even though the current one never passed")
# transcript Read check: a session that did not read every file -> bad_form
T.ok(X.calib_set("code")[0] == "PC4", "each role gets its own cases")
sid3 = X.make("active", source="owner:8")
TS.plan([init_rule("active", reads=files_of("active")[:1])])
D.cycle(0); time.sleep(0.4); TS.reap_only()
j = [x for x in Q.jobs("active", "pending") + Q.jobs("active", "held") if x["kind"] == "expert_init"]
T.ok(j and j[0]["attempts"] == 1, "restatement without a Read of every listed file: bad_form")
for s_ in ("pending", "running", "held"):
    for x in Q.jobs(None, s_):
        Q.move(x, s_, "failed", "cleanup", result={"state": "x"})
# rest=new answers every unanswered role
owner(9, "rest=new")
TS.plan([])
T.ok(cli("experts", "--prompt", "9", "rest=new").returncode == 0 and not X.pending_roles(), "rest=new answers the remaining roles")
T.ok(len([x for x in Q.jobs(None, "pending") if x["kind"] == "expert_init"]) == len(set(NC) - {"knowledge", "theory", "closed"}), "rest=new queues a fresh expert for each unanswered role")
for s_ in ("pending", "running"):
    for x in Q.jobs(None, s_):
        Q.move(x, s_, "failed", "cleanup", result={"state": "x"})
# 2026-12-13 review step: only 'verdict right' pattern misses and no current result -> a coordinator-expert review decides
T.ok(X.reviewable("A        MISS     relay line 2: verdict right; required finding absent: /x/\n") == ["A"], "a 'verdict right' miss is reviewable")
T.ok(X.reviewable("A        MISS     relay line 2: verdict right; x\nB        MISS     relay line 3: verdict PASS (PASS); key expects BLOCK\n") == [],
     "a wrong verdict beside it: no review, the candidate fails")
T.ok(X.reviewable("A        UNPARSED relay line 2: no verdict word found\n") == [], "an unparsed answer: no review")
# 2026-12-13 (owner: "Fix calibration first"): a candidate with misses goes to the owner; expert-accept promotes it
sid_c = X.make("closed", source="owner:20")
TS.plan([init_rule("closed"), {"match": "calibration. Answer", "result": rec("PC1 OK\nPC2 RIGHT")}])
for _ in range(3):
    TS.run_until_idle()
calls = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls")]
T.ok(not [c for c in calls if "calibration review" in c["argv"][-1]], "no coordinator review fork: misses go to the owner")
T.ok(any("CALIBRATION REVIEW closed" in i["text"] and "PC2" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "owner item lists the misses")
ro = json.load(open(X.roster_path()))
T.ok(ro["roles"]["closed"].get("expert_session") != sid_c, "under review: ROSTER unchanged")
owner(30, "accept closed")
_r = cli("expert-accept", "closed", "--prompt", "30")
T.ok(_r.returncode == 0, "expert-accept bound to the role word (%s)" % (_r.stdout.decode() + _r.stderr.decode())[-400:])
ro = json.load(open(X.roster_path()))
T.ok(ro["roles"]["closed"]["expert_session"] == sid_c and ro["roles"]["closed"]["calib_score"] == "1/2", "accepted: ROSTER points at the candidate (%s)" % ro["roles"]["closed"].get("calib_score"))
owner(31, "recalibrate closed")
T.ok(cli("recalibrate", "closed", "--prompt", "31").returncode in (0, 1) and any(j["kind"] == "calib_answer" and j["fields"]["candidate"] == sid_c for j in Q.jobs("closed", "pending")),
     "recalibrate re-asks the latest candidate (no new session)")
for s_ in ("pending", "running", "held"):
    for x in Q.jobs(None, s_):
        Q.move(x, s_, "failed", "cleanup", result={"state": "x"})
# a role with no ACTIVE cases is not made (an expert that cannot be calibrated), and the owner is told
open(keys, "a").write("PC5\t-\tnobody\tPC\tACTIVE\n")
T.ok(X.make("theory", source="owner:0") is not None, "role with cases: made")
os.environ["SWARM_KEYS"] = os.path.join(tmp, "none.tsv"); open(os.environ["SWARM_KEYS"], "w").write("case\tpart\troles\tseries\tstatus\n")
T.ok(X.make("theory", source="owner:0") is None and any("no ACTIVE calibration cases" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "role without cases: nothing made, owner told")
os.environ["SWARM_KEYS"] = keys
for s_ in ("pending",):
    for x in Q.jobs(None, s_):
        Q.move(x, s_, "failed", "cleanup", result={"state": "x"})
# no experts at all -> fresh ones, no question
json.dump({"roles": {}}, open(X.roster_path(), "w")); os.unlink(C.p("experts_question.json")) if os.path.exists(C.p("experts_question.json")) else None
res = X.startup_check(10)
T.ok(sorted(res["made"]) == sorted(NC) and not res["asked"] and not os.path.exists(C.p("experts_question.json")), "no experts in ROSTER: a fresh one per role, no question")
# a restart while those builds are in flight (owner 2026-12-13: "Yes, do that"): nothing re-queued, nothing asked
n_init = len([x for x in Q.jobs(None, "pending") if x["kind"] == "expert_init"])
res = X.startup_check(10)
T.ok(not res["made"] and not res["asked"] and sorted(res["building"]) == sorted(NC), "restart with builds in flight: no second build, no question")
T.ok(len([x for x in Q.jobs(None, "pending") if x["kind"] == "expert_init"]) == n_init, "restart with builds in flight: expert_init count unchanged")
# old experts everywhere, a build in flight for theory only: theory is not asked, the rest are
for x in Q.jobs(None, "pending"):
    if x["role"] != "theory":
        Q.move(x, "pending", "failed", "cleanup", result={"state": "x"})
json.dump({"roles": {r: {"expert_session": "%08d-1111-2222-3333-444444444444" % i} for i, r in enumerate(C.ROLES) if r != "coordinator"},
           "coordinator_expert": {"session": "99999999-1111-2222-3333-444444444444"}}, open(X.roster_path(), "w"))
res = X.startup_check(10)
T.ok(res["building"] == ["theory"] and "theory" not in res["asked"] and sorted(res["asked"]) == sorted(r for r in NC if r != "theory"),
     "build in flight for one role: that role is not asked again (%s)" % res)
for x in Q.jobs(None, "pending"):
    Q.move(x, "pending", "failed", "cleanup", result={"state": "x"})
owner(11, "make-expert theory now")
T.ok(cli("make-expert", "theory", "--prompt", "11").returncode == 0 and cli("make-expert", "theory", "--prompt", "11").returncode == 3, "make-expert bound to a prompt, used once")
owner(12, "make-expert closed knowledge please")
T.ok(cli("make-expert", "closed", "code", "--prompt", "12").returncode == 3, "several roles: every role must be in the prompt")
owner(13, "make-expert closed knowledge please")
T.ok(cli("make-expert", "closed", "knowledge", "--prompt", "13").returncode == 0, "several roles named in one prompt: one command")

# retire (owner 2026-12-14 "restart and retire them"): pre-ban jobs retired, orphan dirty files quarantined
_ban0 = C.read_json(C.p("experts_banned.json"), None)
_old = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": "o", "target": "-"}, write=["%s/knowledge/o.md" % SD]); Q.enqueue(_old)
C.write_json(C.p("experts_banned.json"), {"sessions": [], "time": C.now() + 1})
time.sleep(1.2)
_new = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": "n", "target": "-"}, write=["%s/knowledge/n.md" % SD]); Q.enqueue(_new)
open(os.path.join(R, SD, "knowledge", "left.md"), "w").write("leftover\n")
owner(40, "restart and retire them")
_r = cli("retire", "--prompt", "40")
T.ok(_r.returncode == 0 and Q.find(_old["id"])[1] == "failed" and Q.find(_new["id"])[1] == "pending", "retire: pre-ban job retired, post-ban job kept (%s)" % _r.stdout.decode()[-300:])
T.ok(not os.path.exists(os.path.join(R, SD, "knowledge", "left.md")) and
     os.path.exists(os.path.join(C.p("quarantine", "orphan-retire-40"), "%s__knowledge__left.md" % SD)), "retire: orphan dirty file quarantined")
if _ban0 is None:
    os.unlink(C.p("experts_banned.json"))
else:
    C.write_json(C.p("experts_banned.json"), _ban0)

sys.exit(T.done())
