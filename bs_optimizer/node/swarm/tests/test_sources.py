import subprocess, json, os, shutil, sys, time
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
import tasks as K
_tk = K.new("TK"); _tk["plan"] = ["tk_run1"]; K.save(_tk)     # the label's task is read from the plan field (2026-12-13), not the RUN line
S.cycle()
T.ok(not jobs_by("after_run"), "after_run: lines present at first sight are not replayed")
open(os.path.join(NODE, "done.txt"), "a").write("tk_run1 exit=0 2026-12-04T10:00 2026-12-04T10:05 lane=1\n")
S.cycle()
ar = jobs_by("after_run")
T.ok(sorted(j["kind"] for j in ar) == ["fact", "runs_rows", "score_judgement"] and all(j["task"] == "TK" for j in ar), "after_run: runs_rows+score+fact for task TK (%s)" % [(j["kind"], j["task"]) for j in ar])
sj = [j for j in ar if j["kind"] == "score_judgement"][0]; fj = [j for j in ar if j["kind"] == "fact"][0]
T.ok(fj["deps"] == [sj["id"]], "fact waits on the score")
S.cycle(); T.ok(len(jobs_by("after_run")) == 3, "after_run: no duplicate on the next cycle")
# a legacy run: inner runq line skipped, task from the outer line's gate= (no plan field)
open(os.path.join(NODE, "done.txt"), "a").write("lg_run exit=0 2026-12-14T10:11:54+00:00 x gate=LG host=h pid=1 via=runq\n"
                                                "lg_run exit=0 2026-12-14T02:11:18-08:00 y host=h gate=LG via=login_run\n")
S.cycle()
lg = [j for j in jobs_by("after_run") if "lg_run" in j["source"]]
T.ok(len(lg) == 3 and all(j["task"] == "LG" for j in lg), "after_run: one job set for a legacy run, task from gate= (%s)" % [(j["kind"], j["task"], j["source"]) for j in lg])
T.ok([j for j in lg if j["kind"] == "score_judgement"][0]["write"] == ["bs_optimizer/active/gates/notes/LG_theory.md"], "after_run: the legacy score job may write the task's theory note")
# a gate refusal (exit=77) makes no score or fact job
open(os.path.join(NODE, "done.txt"), "a").write("tk_ref exit=77 2026-12-14T03:00 2026-12-14T03:00 host=h gate=TK via=run_task refused: gate refused: x\n")
S.cycle()
T.ok(not [j for j in jobs_by("after_run") if "tk_ref" in j["source"]], "after_run: a refused run (exit=77) makes no jobs")
# 2026-12-14: a declared smoke (run spec smoke: true) that exits 0 with a SMOKE OK line is recorded by code
_sm = K.new("SM"); _sm["plan"] = ["sm_smoke", "sm_run", "sm_bad"]
_sm["run_specs"] = {"sm_smoke": {"label": "sm_smoke", "where": "cpu", "smoke": True}, "sm_run": {"label": "sm_run", "where": "cpu"},
                    "sm_bad": {"label": "sm_bad", "where": "cpu", "smoke": True}}
K.save(_sm)
_env.commit("sm note", bs_optimizer__active__gates__notes__SM_theory_md="QUOTE: x | y\n")
os.rename(os.path.join(R, "bs_optimizer/active/gates/notes/SM_theory_md"), os.path.join(R, "bs_optimizer/active/gates/notes/SM_theory.md")); _env.commit("sm2")
open(os.path.join(NODE, "sm_smoke.log"), "w").write("start\nSM SMOKE OK (sm_smoke)\n")
open(os.path.join(NODE, "sm_run.log"), "w").write("SM SMOKE OK\n")
open(os.path.join(NODE, "sm_bad.log"), "w").write("no marker\n")
open(os.path.join(NODE, "done.txt"), "a").write("sm_smoke exit=0 a b gate=SM\nsm_run exit=0 a b gate=SM\nsm_bad exit=0 a b gate=SM\n")
S.cycle()
_k = lambda lab: sorted(j["kind"] for j in jobs_by("after_run:%s@" % lab))  # noqa: E731
T.ok(_k("sm_smoke") == ["runs_rows", "smoke_record"], "a passed declared smoke: runs_rows + smoke_record, no forks (%s)" % _k("sm_smoke"))
_sr = [j for j in jobs_by("after_run:sm_smoke@") if j["kind"] == "smoke_record"][0]
T.ok("SM SMOKE OK (sm_smoke)" in _sr["fields"]["line"] and " L2: " in _sr["fields"]["line"], "the record cites the SMOKE OK log line")
T.ok(_k("sm_run") == ["fact", "runs_rows", "score_judgement"], "a run not declared smoke keeps its score and fact forks")
T.ok(_k("sm_bad") == ["fact", "runs_rows", "score_judgement"], "a declared smoke without SMOKE OK keeps its forks")
_sm = K.load("SM"); _sm["runs"]["sm_smoke"] = "RAN"; K.save(_sm)
shutil.copy(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "commit_own.sh"), os.path.join(R, "bs_optimizer/node/"))
open(os.path.join(R, "bs_optimizer/node/note_lint.py"), "w").write("print('LINT OK')\n")   # the real lint needs the gate files
import records as RC
_st, _msg = RC.smoke_record_job(_sr)
_note = open(os.path.join(R, "bs_optimizer/active/gates/notes/SM_theory.md")).read()
T.ok(_st == "ok" and "SCORED: sm_smoke | " in _note and "| held | check |" in _note, "smoke_record: SCORED line with held and check (%s %s)" % (_st, _msg))
T.ok(json.load(open(os.path.join(R, "bs_optimizer/records/facts/sm_smoke.json")))["outcome"] == "not_a_result"
     and json.load(open(os.path.join(R, "bs_optimizer/records/scores/sm_smoke.json")))["not_scorable"], "smoke_record: score not_scorable, fact not_a_result")
T.ok(K.load("SM")["runs"]["sm_smoke"] == "FOLLOWED", "smoke_record: the run reaches FOLLOWED (%s)" % K.load("SM")["runs"]["sm_smoke"])
# debt lines (only the swarm's own debt files, SW/debt; node/debt_check.py lines are not jobs since 2026-12-13)
os.makedirs(C.p("debt"), exist_ok=True)
open(C.p("debt", "DEBT_theory.txt"), "w").write("# stamp\nDEBT theory: FU-1 | follow-up owed | active/gates/notes/X_theory.md\nDEBT theory: BACKLOG C1 190 | items | list\n")
S.cycle()
dj = jobs_by("debt:")
T.ok(len(dj) == 1 and dj[0]["role"] == "theory" and dj[0]["write"] == ["bs_optimizer/theory/DEBT_FOLLOWUPS.md", "bs_optimizer/active/gates/notes/X_theory.md"] and dj[0]["task"] == "X", "debt: one theory followup job per new id (role ledger + own note), BACKLOG not itemised (%s)" % [j["write"] for j in dj])
S.cycle(); T.ok(len(jobs_by("debt:")) == 1, "debt: no duplicate")
# the line stays after its job ended: once more (#2), then the coordinator chat (#coord), then nothing
Q.move(dj[0], "pending", "done", "test", result={"state": "ok"})
S.cycle(); d2 = [j for j in jobs_by("debt:") if j["source"] == "debt:FU-1#2"]
T.ok(len(d2) == 1 and d2[0]["role"] == "theory", "debt: requeued once after its job ended with the line still there")
Q.move(d2[0], "pending", "failed", "test", result={"state": "error"})
S.cycle(); d3 = [j for j in jobs_by("debt:") if j["source"] == "debt:FU-1#coord"]
T.ok(len(d3) == 1 and d3[0]["role"] == "coordinator", "debt: after two ended jobs the line goes to the coordinator")
Q.move(d3[0], "pending", "done", "test", result={"state": "ok"})
S.cycle(); T.ok(len(jobs_by("debt:")) == 3, "debt: nothing after the coordinator job")
# a line in another role's file: only the role's ledger is writable
open(C.p("debt", "DEBT_closed.txt"), "w").write("# stamp\nDEBT closed: FU-9 | follow-up owed | active/gates/notes/X_theory.md\n")
S.cycle(); c9 = [j for j in jobs_by("debt:") if j["source"] == "debt:FU-9"]
T.ok(len(c9) == 1 and c9[0]["write"] == ["bs_optimizer/closed/DEBT_FOLLOWUPS.md"] and c9[0]["fields"]["target"] == "bs_optimizer/closed/DEBT_FOLLOWUPS.md",
     "debt: a line in another role's file -> the role's ledger only (%s)" % [j["write"] for j in c9])
Q.move(c9[0], "pending", "done", "test", result={"state": "ok"}); os.unlink(C.p("debt", "DEBT_closed.txt"))
# outbound items: unknown keys refused
import forms as _F
_it, _pr = _F.outbound("```outbound\n[{\"kind\": \"request\", \"text\": \"x\", \"to\": \"code\"}]\n```")
T.ok(_pr and "unknown keys ['to']" in _pr, "outbound: unknown key 'to' refused (%s)" % _pr)
os.makedirs(C.p("debt"), exist_ok=True); open(C.p("debt", "DEBT_theory.txt"), "w").write("# stamp\n")
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["source"].startswith("debt:")] and any(j["source"].startswith("debt:FU-1") for j in Q.jobs("theory", "done") + Q.jobs("theory", "failed")),
                "debt: a pending job whose debt line is gone is closed unforked")
open(os.path.join(NODE, "debt", "DEBT_closed.check.txt"), "w").write("# stamp\nDEBT closed: DC-0123abcd | STATUS.json OH9 is on_hold but the closed index (closed/INDEX) has no line for it | closed/\n")
S.cycle(); cj = [j for j in jobs_by("debt:") if j["source"].startswith("debt:DC-")]
T.ok(not cj, "node/debt_check.py items (DEBT_<role>.check.txt) are not jobs (owner 2026-12-13)")
# inbox
_env.commit("ib", bs_optimizer__closed__inbox__INDEX_md="| a.md | x |\n")
os.rename(os.path.join(R, "bs_optimizer/closed/inbox/INDEX_md"), os.path.join(R, "bs_optimizer/closed/inbox/INDEX.md"))
C.write_json(C.p("inbox_indexed.json"), {"bs_optimizer/closed/inbox/a.md": {"job": "seed"}})   # indexed by field, not INDEX.md text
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
# HELD task triggers are fields (2026-12-13): a note's TRIGGER line makes no job; task X reaching DONE revives the task
_env.commit("tr", bs_optimizer__active__gates__notes__TG_theory_md="TRIGGER: file bs_optimizer/flag.txt exists\n")
os.rename(os.path.join(R, "bs_optimizer/active/gates/notes/TG_theory_md"), os.path.join(R, "bs_optimizer/active/gates/notes/TG_theory.md")); _env.commit("tr2")
open(os.path.join(R, "bs_optimizer/flag.txt"), "w").write("x")
S.cycle()
T.ok(not jobs_by("trigger:"), "a TRIGGER line in a note is not read")
hx = K.new("HX"); hx.update(state="HELD", question="q", hold={"trigger": {"task": "HY", "state": "DONE"}}); K.save(hx)
ho = K.new("HO"); ho.update(state="HELD", question="q", hold={"owner": "the owner's condition"}); K.save(ho)
hy = K.new("HY"); hy["state"] = "DRAFTED"; K.save(hy)
S.cycle()
T.ok(K.load("HX")["state"] == "HELD", "trigger false: still HELD")
hy["state"] = "DONE"; K.save(hy); S.cycle()
T.ok(K.load("HX")["state"] == "PROPOSED" and not K.load("HX")["blocked_on"] and "revive" in K.load("HX")["next"], "trigger true: the held task is PROPOSED again, unblocked")
T.ok(K.load("HO")["state"] == "HELD", "an owner-condition hold never fires by code")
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
tx("33333333-aaaa-bbbb-cccc-000000000006", "Bash", {"command": "cd %s && echo hi > bs_optimizer/x.md; env | grep -i swarm" % R})
S.cycle()
q = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i.get("kind") == "d28b"]
T.ok(len([i for i in q if "11111111" in i["text"]]) == 1, "D28b: the unregistered Edit of a swarm path is one owner item")
T.ok(not [i for i in q if "22222222" in i["text"] or "11111111-aaaa-bbbb-cccc-000000000003" in i["text"]], "D28b: a coordinator chat and a non-swarm path are not flagged")
T.ok(not [i for i in q if "33333333" in i["text"]], "D28b: shell commands are not parsed")
# commits: a change to bs_optimizer/ needs a Swarm-Job, Swarm-Role or registered Swarm-Chat trailer
_env.commit("no trailer", bs_optimizer__u1_md="x\n")
subprocess.check_call(["git", "-C", R, "commit", "-q", "--allow-empty", "-m", "outside"])
open(os.path.join(R, "bs_optimizer/u2.md"), "w").write("y\n"); subprocess.check_call(["git", "-C", R, "add", "-A"])
subprocess.check_call(["git", "-C", R, "commit", "-qm", "chat\n\nSwarm-Chat: 22222222-aaaa-bbbb-cccc-000000000005"])
open(os.path.join(R, "bs_optimizer/u3.md"), "w").write("z\n"); subprocess.check_call(["git", "-C", R, "add", "-A"])
subprocess.check_call(["git", "-C", R, "commit", "-qm", "job\n\nSwarm-Job: j1\nSwarm-Role: theory"])
open(os.path.join(R, "bs_optimizer/u4.md"), "w").write("w\n"); subprocess.check_call(["git", "-C", R, "add", "-A"])
subprocess.check_call(["git", "-C", R, "commit", "-qm", "stranger\n\nSwarm-Chat: 99999999-0000"])
S.cycle()
q = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i.get("kind") == "d28b" and "commit" in i["text"]]
subs = [i["text"].rsplit(": ", 1)[1] for i in q]
T.ok("no trailer" in subs and "stranger" in subs and "chat" not in subs and "job" not in subs, "D28b: commits without a known trailer are owner items; Swarm-Job and a registered Swarm-Chat are not")
S.cycle()
T.ok(len([i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i.get("kind") == "d28b" and "commit" in i["text"]]) == len(q), "D28b: a commit is flagged once")
# propose_next (r3 §2d.6)
clear()
for r in C.ROLES:
    open(os.path.join(NODE, "debt", "DEBT_%s.txt" % r), "w").write("# stamp\nDEBT NONE\n")
    open(os.path.join(NODE, "debt", "DEBT_%s.check.txt" % r), "w").write("# stamp\nDEBT NONE\n")
time.sleep(1.1)
S.cycle()
pj = [j for j in Q.jobs(None, "pending") if j["kind"] == "propose_next"]
T.ok(len(pj) == 5 and "coordinator" not in set(j["role"] for j in pj), "empty queues -> one propose_next per role, none for the coordinator chat (%d)" % len(pj))
S.cycle(); T.ok(len([j for j in Q.jobs(None, "pending") if j["kind"] == "propose_next"]) == 5, "second cycle -> none more")
th = [j for j in pj if j["role"] == "theory"][0]
T.ok(F.validate(th, "I think we should do X.", R) and not F.validate(th, "NOTHING: no open theory item", R), "propose_next form: prose bad, NOTHING ok")
Q.move(th, "pending", "running", "t"); S.on_end(th, "NOTHING: no open theory item"); Q.move(th, "running", "done", "t", result={"state": "ok"})
time.sleep(1.1)
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"], "NOTHING -> no requeue without a change")
open(os.path.join(R, "bs_optimizer/STATUS.json"), "w").write('{"directions": [1]}\n'); _env.commit("generated only")
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"], "a generated-record commit does not re-arm")
_env.commit("other role", bs_optimizer__closed__other_md="x\n")
S.cycle(); T.ok(not [j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"], "a commit to another role's files does not re-arm (2026-12-14)")
_env.commit("real", bs_optimizer__theory__new_md="x\n")
S.cycle(); T.ok(len([j for j in Q.jobs("theory", "pending") if j["kind"] == "propose_next"]) == 1, "a qualifying commit re-arms")
ac = [j for j in Q.jobs("active", "pending") if j["kind"] == "propose_next"][0]
fp = ac["write"][0]; open(os.path.join(R, fp), "w").write("draft\n")
txt = "PROPOSE: task | new | DS-1: test the new step | %s" % fp
T.ok(not F.validate(ac, txt, R), "PROPOSE line naming a ledger row and a written file in the write set is valid (%s)" % F.validate(ac, txt, R))
T.ok(any("DS-<n>" in x for x in F.validate(ac, "PROPOSE: task | new | test the new step | %s" % fp, R)), "a proposal naming no ledger row is refused (owner 2026-12-14)")
T.ok(any("not a row" in x for x in F.validate(ac, "PROPOSE: task | new | DS-8: x | %s" % fp, R)), "a row not in the ledger is refused")
T.ok(not F.validate(ac, "PROPOSE: task | new | DS-new: a damped prior | %s" % fp, R), "DS-new proposes a new row")
T.ok(F.validate(ac, "PROPOSE: task | new | x | bs_optimizer/elsewhere.md", R), "PROPOSE naming a file outside the write set is bad")
Q.move(ac, "pending", "running", "t"); S.on_end(ac, txt)
T.ok(any(j["kind"] == "draft" and j["source"] == "propose_next:%s" % ac["id"] for j in Q.jobs("active", "pending")), "PROPOSE -> PROPOSED task + draft job")
_pt = [C.read_json(f) for f in __import__("glob").glob(C.p("tasks", "P*.json"))]
T.ok(_pt and _pt[0].get("design") == "DS-1", "PROPOSED task record made under the row it named")
_nw = S.add_design_row("a damped prior", "PNEW", fp, ac)
_lg = open(os.path.join(R, C.DESIGN_FILE)).read()
T.ok(_nw == "DS-3" and "| DS-3 | a damped prior | candidate | PNEW |" in _lg and "DS-3" in C.design_ids(), "DS-new: code appends the next row as a candidate")
clear(); C.write_json(C.p("PAUSE"), {"time": 1})
for r in C.ROLES:
    S.state()
st = S.state(); st["propose"] = {}; S.save_state(st)
S.cycle(); T.ok(not [j for j in Q.jobs(None, "pending") if j["kind"] == "propose_next"], "PAUSE -> no propose_next")
# 2026-12-14: an owner-only debt item closes once its debt line is gone (all roles' debt files read this cycle)
for _r in C.ROLES:
    open(C.p("debt", "DEBT_%s.txt" % _r), "w").write("# stamp\n" + ("DEBT coordinator: D26-jobx | job x in failed: y | SW/queue/x\n" if _r == "coordinator" else ""))
S.src_debt({}, {})
_it = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i.get("key") == "debt|debt:D26-jobx"]
T.ok(_it and not _it[0].get("closed"), "an owner-only debt line becomes a queue item")
open(C.p("debt", "DEBT_coordinator.txt"), "w").write("# stamp\n")
S.src_debt({}, {})
_it = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i.get("key") == "debt|debt:D26-jobx"]
T.ok(_it and _it[0].get("closed"), "the item closes when the debt line is gone")
sys.exit(T.done())
