import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
NODE = os.path.join(t, "node"); os.makedirs(os.path.join(NODE, "debt")); os.environ["DEBT_NODE"] = NODE
import common as C, jobq as Q, sources as S, forms as F, tasks as K
T = _env.Tally("sources")
C.ensure_dirs()
R = os.environ["SWARM_REPO"]


def jobs_by(src_prefix):
    return [j for st in Q.STATES for j in Q.jobs(None, st) if j["source"].startswith(src_prefix)]


def clear():
    for st in ("pending", "running", "held"):
        for j in Q.jobs(None, st):
            Q.move(j, st, "done", "test", result={"state": "ok"})


open(os.path.join(NODE, "done.txt"), "w").write("old_run exit=0 a b\n")
_env.commit("note", bs_optimizer__active__gates__notes__TK_active_md="RUN: tk_run1 | ./x.sh\n")
os.rename(os.path.join(R, "bs_optimizer/active/gates/notes/TK_active_md"), os.path.join(R, "bs_optimizer/active/gates/notes/TK_active.md")); _env.commit("n2")
S.cycle()
T.ok(not jobs_by("after_run"), "after_run: lines present at first sight are not replayed")
open(os.path.join(NODE, "done.txt"), "a").write("tk_run1 exit=0 2026-12-04T10:00 2026-12-04T10:05 lane=1\n")
S.cycle()
ar = jobs_by("after_run")
T.ok(sorted(j["kind"] for j in ar) == ["fact", "runs_rows", "score_judgement"] and all(j["task"] == "TK" for j in ar), "after_run: runs_rows+score+fact for task TK (%s)" % [(j["kind"], j["task"]) for j in ar])
sj = [j for j in ar if j["kind"] == "score_judgement"][0]; fj = [j for j in ar if j["kind"] == "fact"][0]
T.ok(fj["deps"] == [sj["id"]], "fact waits on the score")
S.cycle(); T.ok(len(jobs_by("after_run")) == 3, "after_run: no duplicate on the next cycle")
# debt lines
open(os.path.join(NODE, "debt", "DEBT_theory.txt"), "w").write("# stamp\nDEBT theory: FU-1 | follow-up owed | active/gates/notes/X_theory.md\nDEBT theory: BACKLOG C1 190 | items | list\n")
S.cycle()
dj = jobs_by("debt:")
T.ok(len(dj) == 1 and dj[0]["role"] == "theory" and dj[0]["write"] == ["bs_optimizer/active/gates/notes/X_theory.md"] and dj[0]["task"] == "X", "debt: one theory followup job per new id, BACKLOG not itemised")
S.cycle(); T.ok(len(jobs_by("debt:")) == 1, "debt: no duplicate")
os.makedirs(C.p("debt"), exist_ok=True); open(C.p("debt", "DEBT_theory.txt"), "w").write("# stamp\n")
open(os.path.join(NODE, "debt", "DEBT_theory.txt"), "w").write("# stamp\n")
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["source"].startswith("debt:")] and any(j["source"] == "debt:FU-1" for j in Q.jobs("theory", "done")),
                "debt: a pending job whose debt line is gone is closed unforked")
open(os.path.join(NODE, "debt", "DEBT_theory.txt"), "w").write("# stamp\nDEBT theory: FU-1 | follow-up owed | active/gates/notes/X_theory.md\n")
open(os.path.join(NODE, "debt", "DEBT_closed.check.txt"), "w").write("# stamp\nDEBT closed: DC-0123abcd | STATUS.json OH9 is on_hold but the closed index (closed/INDEX) has no line for it | closed/\n")
S.cycle(); cj = [j for j in jobs_by("debt:") if j["role"] == "closed"]
T.ok(len(cj) == 1 and cj[0]["write"] == ["bs_optimizer/closed/"], "debt_check items (DEBT_<role>.check.txt) become swarm tasks")
# inbox
_env.commit("ib", bs_optimizer__closed__inbox__INDEX_md="| a.md | x |\n")
os.rename(os.path.join(R, "bs_optimizer/closed/inbox/INDEX_md"), os.path.join(R, "bs_optimizer/closed/inbox/INDEX.md"))
open(os.path.join(R, "bs_optimizer/closed/inbox/a.md"), "w").write("a"); open(os.path.join(R, "bs_optimizer/closed/inbox/b.md"), "w").write("b")
_env.commit("ib2")
open(os.path.join(R, "bs_optimizer/closed/inbox/c.md"), "w").write("uncommitted")
S.cycle()
ij = jobs_by("inbox:")
T.ok(len(ij) == 1 and ij[0]["kind"] == "index_row" and ij[0]["fields"]["item"].endswith("b.md") and ij[0]["batchable"], "inbox: one index_row for the unlisted committed file")
# owner queue: HOLD_OWNER task -> owner item; age -> debt line
tk = K.new("HQ"); K.apply(tk, {"ev": "contract", "md5": "a" * 32}); K.apply(tk, {"ev": "audit", "role": "closed", "verdict": "OWNER QUESTION", "md5": "a" * 32}); K.save(tk)
S.cycle()
q = C.read_jsonl(C.p("owner", "QUEUE.jsonl"))
T.ok(any("HQ" in i["text"] for i in q), "owner queue: HOLD_OWNER task listed")
os.environ["SWARM_NOW"] = str(time.time() + 25 * 3600); S.cycle(); os.environ.pop("SWARM_NOW")
T.ok(os.path.exists(C.p("debt_owner.txt")) and "OWNERQ-" in open(C.p("debt_owner.txt")).read(), "owner question > 24 h is debt")
# TRIGGER: machine form true -> followup once; prose -> weekly closed job
_env.commit("tr", bs_optimizer__active__gates__notes__TG_theory_md="TRIGGER: file bs_optimizer/flag.txt exists\nTRIGGER: when the theory is done\n")
os.rename(os.path.join(R, "bs_optimizer/active/gates/notes/TG_theory_md"), os.path.join(R, "bs_optimizer/active/gates/notes/TG_theory.md")); _env.commit("tr2")
S.cycle()
T.ok(not [j for j in jobs_by("trigger:") if "TRIGGER true" in j["fields"]["why"]], "TRIGGER false: no job")
T.ok(len([j for j in jobs_by("trigger:weekly") if j["role"] == "closed"]) == 1, "prose TRIGGER: weekly closed followup")
S.cycle(); T.ok(len(jobs_by("trigger:weekly")) == 1, "weekly job not repeated in the same week")
open(os.path.join(R, "bs_optimizer/flag.txt"), "w").write("x")
S.cycle(); S.cycle()
tj = [j for j in jobs_by("trigger:") if "TRIGGER true" in j["fields"]["why"]]
T.ok(len(tj) == 1 and tj[0]["role"] == "theory" and tj[0]["task"] == "TG", "TRIGGER true: one followup job")
T.ok(S.trig_true("date 2000-01-01") and not S.trig_true("date 2999-01-01") and S.trig_true("task HQ state HOLD_OWNER"), "date and task-state triggers")
# FAILURES -> calib_case + recalibration item (entries at first scan are history)
_env.commit("fl", bs_optimizer__FAILURES_md="## FL1 old entry (theory)\n")
os.rename(os.path.join(R, "bs_optimizer/FAILURES_md"), os.path.join(R, "bs_optimizer/FAILURES.md")); _env.commit("fl2")
st = S.state(); st.pop("fl_baseline_set", None); st["fl_done"] = []; S.save_state(st)
S.cycle()
T.ok(not jobs_by("calib:FL1"), "FL at first scan is history")
open(os.path.join(R, "bs_optimizer/FAILURES.md"), "a").write("## FL2 knowledge expert misread a fact\nCases: x\n"); _env.commit("fl3")
S.cycle()
cj = jobs_by("calib:FL2")
T.ok(len(cj) == 1 and cj[0]["kind"] == "calib_case" and cj[0]["role"] == "coordinator" and Q.check(cj[0], "pending") is None, "new FL -> calib_case job")
T.ok(open(C.p("calib_pending", "knowledge")).read().strip() == "FL2", "recalibration item for the named role")
# D28b unregistered chat
pd = os.path.join(os.environ["SWARM_PROJECTS"], "-repo"); os.makedirs(pd, exist_ok=True)
def tx(sid, name, inp):
    open(os.path.join(pd, sid + ".jsonl"), "w").write(json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": inp}]}}) + "\n")
tx("11111111-aaaa-bbbb-cccc-000000000001", "Edit", {"file_path": R + "/bs_optimizer/CHARTER.md"})
tx("11111111-aaaa-bbbb-cccc-000000000002", "Read", {"file_path": R + "/bs_optimizer/CHARTER.md"})
tx("11111111-aaaa-bbbb-cccc-000000000003", "Edit", {"file_path": "/home/x/other_project/a.py"})
tx("11111111-aaaa-bbbb-cccc-000000000004", "Edit", {"file_path": R + "/bs_optimizer/x.md"})
C.write_json(C.p("sessions.json"), {"sessions": ["11111111-aaaa-bbbb-cccc-000000000004"]})
# 2026-12-13: a coordinator chat (owner/coordinators.txt) is registered; '2>&1' / '2>/dev/null' before a path is a read
tx("22222222-aaaa-bbbb-cccc-000000000005", "Edit", {"file_path": R + "/bs_optimizer/x.md"})
os.makedirs(C.p("owner"), exist_ok=True)
open(C.p("owner", "coordinators.txt"), "w").write("22222222-aaaa-bbbb-cccc-000000000005\n")
tx("33333333-aaaa-bbbb-cccc-000000000006", "Bash", {"command": "cd %s && x status 2>&1 | head; cat a 2>/dev/null; python3 bs_optimizer/node/swarm/swarm.py queue" % R})
tx("44444444-aaaa-bbbb-cccc-000000000007", "Bash", {"command": "cd %s 2>/dev/null; echo hi > bs_optimizer/x.md" % R})
S.cycle()
d = open(C.p("debt_d28b.txt")).read()
T.ok("D28b-11111111" in d and d.count("D28b-11111111") == 1, "D28b: the unregistered writer is flagged once")
T.ok("D28b-22222222" not in d, "D28b: a coordinator chat is registered")
T.ok("D28b-33333333" not in d, "D28b: 2>&1 and 2>/dev/null before a swarm path are not writes")
T.ok("D28b-44444444" in d, "D28b: a real redirect into bs_optimizer/ after a null redirect is still a write")
# propose_next (r3 §2d.6)
clear()
for r in C.ROLES:
    open(os.path.join(NODE, "debt", "DEBT_%s.txt" % r), "w").write("# stamp\nDEBT NONE\n")
    open(os.path.join(NODE, "debt", "DEBT_%s.check.txt" % r), "w").write("# stamp\nDEBT NONE\n")
time.sleep(1.1)
S.cycle()
pj = [j for j in Q.jobs(None, "pending") if j["kind"] == "propose_next"]
T.ok(len(pj) == 6 and len(set(j["role"] for j in pj)) == 6, "empty queues -> one propose_next per role (%d)" % len(pj))
S.cycle(); T.ok(len([j for j in Q.jobs(None, "pending") if j["kind"] == "propose_next"]) == 6, "second cycle -> none more")
th = [j for j in pj if j["role"] == "theory"][0]
T.ok(F.validate(th, "I think we should do X.", R) and not F.validate(th, "NOTHING: no open theory item", R), "propose_next form: prose bad, NOTHING ok")
Q.move(th, "pending", "running", "t"); S.on_end(th, "NOTHING: no open theory item"); Q.move(th, "running", "done", "t", result={"state": "ok"})
time.sleep(1.1)
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"], "NOTHING -> no requeue without a change")
open(os.path.join(R, "bs_optimizer/STATUS.json"), "w").write('{"directions": [1]}\n'); _env.commit("generated only")
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"], "a generated-record commit does not re-arm")
_env.commit("real", bs_optimizer__theory__new_md="x\n")
S.cycle(); T.ok(len([j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"]) == 1, "a qualifying commit re-arms")
ac = [j for j in Q.jobs("active", "pending") if j["kind"] == "propose_next"][0]
fp = ac["write"][0]; open(os.path.join(R, fp), "w").write("draft\n")
txt = "PROPOSE: task | new | test the new step | %s" % fp
T.ok(not F.validate(ac, txt, R), "PROPOSE line naming a written file in the write set is valid")
T.ok(F.validate(ac, "PROPOSE: task | new | x | bs_optimizer/elsewhere.md", R), "PROPOSE naming a file outside the write set is bad")
Q.move(ac, "pending", "running", "t"); S.on_end(ac, txt)
T.ok(any(j["kind"] == "draft" and j["source"] == "propose_next:%s" % ac["id"] for j in Q.jobs("active", "pending")), "PROPOSE -> PROPOSED task + draft job")
T.ok(any(f.startswith(C.p("tasks", "P")) for f in __import__("glob").glob(C.p("tasks", "*.json"))), "PROPOSED task record made")
clear(); C.write_json(C.p("PAUSE"), {"time": 1})
for r in C.ROLES:
    S.state()
st = S.state(); st["propose"] = {}; S.save_state(st)
S.cycle(); T.ok(not [j for j in Q.jobs(None, "pending") if j["kind"] == "propose_next"], "PAUSE -> no propose_next")
# debt write targets (MACHINERY dispatcher-3fix part 5, tests for part 4; 2026-12-13).  (a) and (b) fail until part 4
# (sources.py) is installed; (c) is the non-hit control.
# (a) a coordinator debt row whose where-cell is the bare 'ROSTER.json' (no such repo file) -> PROGRESS.md
T.ok(S._debt_write("coordinator", "D36-x", "ROSTER.json") == ["bs_optimizer/PROGRESS.md"],
     "debt target: coordinator where='ROSTER.json' -> bs_optimizer/PROGRESS.md (%s)" % S._debt_write("coordinator", "D36-x", "ROSTER.json"))
# (b) a where-cell that is a done-job JSON record path -> the role's default counting file
for wh in (os.path.join(C.p("queue"), "active", "done", "20261213-000000_NONE_followup_zzzz.json"),
           "$SCRATCH/hn_logs/swarm/queue/active/done/20261213-000000_NONE_followup_zzzz.json"):
    got = S._debt_write("active", "FU-x", wh)
    T.ok(got == [S.ROLE_RECORD["active"]], "debt target: done-job record %s -> %s (%s)" % (wh, S.ROLE_RECORD["active"], got))
# (c) control: a theory row naming an existing *_theory.md note keeps that note
_env.commit("tgt", bs_optimizer__active__gates__notes__TT_theory_md="SCORED: x | a | b | held | r\n")
os.rename(os.path.join(R, "bs_optimizer/active/gates/notes/TT_theory_md"), os.path.join(R, "bs_optimizer/active/gates/notes/TT_theory.md")); _env.commit("tgt2")
got = S._debt_write("theory", "FU-y", "active/gates/notes/TT_theory.md")
T.ok(got == ["bs_optimizer/active/gates/notes/TT_theory.md"], "debt target: existing theory note kept (%s)" % got)
sys.exit(T.done())
