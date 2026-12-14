import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
import common as C, jobq as Q, owner as O, forms as F
T = _env.Tally("owner")
HERE = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(HERE)
R = os.environ["SWARM_REPO"]
PREFIX = '[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0; exec python3 %s/owner.py --hook' % PKG
base_env = {k: v for k, v in os.environ.items() if not k.startswith("SWARM_") and k != "CLAUDE_CODE_SESSION_ID"}
sw = os.environ["SWARM_SW"]


def hook(env, prompt, sid):
    return subprocess.run(["bash", "-c", PREFIX], input=json.dumps({"session_id": sid, "prompt": prompt, "transcript_path": "/nonexistent"}).encode(),
                          env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def cli(env, *a):
    return subprocess.run([sys.executable, os.path.join(PKG, "swarm.py")] + list(a), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


# no-op outside swarm: no python starts, no file is opened
r = hook(dict(base_env, SWARM_SW=sw + "_never"), "hello", "s-x")
T.ok(r.returncode == 0 and not r.stdout and not os.path.exists(sw + "_never"), "non-swarm chat: hook is a no-op")
r = subprocess.run(["strace", "-f", "-e", "trace=open,openat,execve", "bash", "-c", PREFIX], input=b"{}", env=dict(base_env, SWARM_SW=sw + "_never"),
                   stdout=subprocess.PIPE, stderr=subprocess.PIPE) if subprocess.run(["which", "strace"], stdout=subprocess.PIPE).returncode == 0 else None
if r is not None:
    T.ok(b"owner.py" not in r.stderr and b"python" not in r.stderr.split(b"execve(\"/usr/bin/bash")[-1] if b"execve" in r.stderr else True, "strace: no python, no hook file opened outside swarm")
# fork env (SWARM_JOB set): nothing recorded
r = hook(dict(base_env, SWARM_SW=sw, SWARM_JOB="j1", SWARM_ROLE="theory"), "x", "s-f")
T.ok(r.returncode == 0 and not os.path.exists(C.p("owner", "OWNER_LOG.jsonl")), "fork session: nothing recorded")
# unregistered owner token: not recorded, alarm
r = hook(dict(base_env, SWARM_SW=sw, SWARM_ROLE="owner", SWARM_OWNER_TOKEN="forged"), "pause please", "s-bad")
T.ok(r.returncode == 0 and not os.path.exists(C.p("owner", "OWNER_LOG.jsonl")) and "registered token" in open(C.p("alarms.log")).read(), "unregistered owner token: not recorded, alarm")
# registered owner chat
O.register_token("tok1")
oenv = dict(base_env, SWARM_SW=sw, SWARM_ROLE="owner", SWARM_OWNER_TOKEN="tok1", SWARM_REPO=R, SWARM_HELD=os.environ["SWARM_HELD"], SWARM_PROJECTS=os.environ["SWARM_PROJECTS"])
C.owner_item("owner_question", "Q: may D4 run rev 2.6?", "q1")
time.sleep(1.05)
r = hook(oenv, "lets pause the new tasks for now. I don't want to use all my compute", "s-own")
T.ok(r.returncode == 0 and b"OWNER PROMPT 1 recorded" in r.stdout and b"Q: may D4 run" in r.stdout and b"COST today" in r.stdout, "owner prompt recorded, queue printed")
L = C.read_jsonl(C.p("owner", "OWNER_LOG.jsonl"))
T.ok(L and L[0]["text"].startswith("lets pause") and L[0]["session"] == "s-own", "OWNER_LOG entry verbatim with session")
# pause bound to prompt 1
r = cli(oenv, "pause", "--prompt", "1", "lets pause the new tasks")
T.ok(r.returncode == 0 and os.path.exists(C.p("PAUSE")), "pause with a bound prompt")
T.ok(any(l.startswith("PAUSED since") for l in O.queue_lines()), "queue shows PAUSED line")
# controls (owner 2026-12-14: "the controls for the swarm is your job") reuse a recorded prompt and need no words
r = cli(oenv, "resume", "--prompt", "1", "lets pause")
T.ok(r.returncode == 0 and not os.path.exists(C.p("PAUSE")), "a control may reuse a prompt")
cli(oenv, "pause", "--prompt", "1", "again")
r = cli(oenv, "resume", "--prompt", "9", "x")
T.ok(r.returncode == 3, "forged prompt number refused")
hook(oenv, "ok resume now", "s-own")
r = cli(dict(oenv, SWARM_OWNER_TOKEN="other"), "resume", "--prompt", "2", "resume now")
T.ok(r.returncode == 3, "unregistered caller refused")
r = cli(oenv, "resume", "--prompt", "2", "resume now")
T.ok(r.returncode == 0 and not os.path.exists(C.p("PAUSE")), "resume bound")
C.write_json(C.p("usage_pause.json"), {"until_resume": True}); C.write_json(C.p("PAUSE"), {"by": "swarmd"})
r = cli(oenv, "resume", "--prompt", "2", "resume now")      # a control reuses a prompt: no new one (numbering below)
T.ok(r.returncode == 0 and not os.path.exists(C.p("PAUSE")) and not os.path.exists(C.p("usage_pause.json")), "resume ends a usage-limit pause (%s)" % r.stdout[-200:])
r = cli(oenv, "pause", "x")
T.ok(r.returncode == 0 and os.path.exists(C.p("PAUSE")), "a control without --prompt binds the chat's latest prompt")
cli(oenv, "resume")
r = cli(oenv, "fork", "--role", "theory", "--kind", "followup", "x")
T.ok(r.returncode == 3, "a non-control state change without --prompt refused")
# other session's prompt
O.register_token("tok2"); hook(dict(oenv, SWARM_OWNER_TOKEN="tok2"), "yes go", "s-two")
r = cli(oenv, "pause", "--prompt", "3", "yes go")
T.ok(r.returncode == 3, "prompt from another session refused")
# older prompt than the item
hook(oenv, "Answer: yes run it", "s-own")             # prompt 4
time.sleep(1.05); C.owner_item("owner_question", "Q: new question after the prompt", "q2")
q2 = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i["key"].endswith("q2")][0]
r = cli(oenv, "answer", "--prompt", "4", "%d=yes run it" % q2["n"])
T.ok(r.returncode == 3, "prompt older than the item refused")
q1 = [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i["key"].endswith("q1")][0]
r = cli(oenv, "answer", "--prompt", "4", "%d=yes run it" % q1["n"])
T.ok(r.returncode == 0 and any(j["kind"] == "owner_reply_record" for j in Q.jobs("coordinator", "pending")), "answer closes the item and queues owner_reply_record")
j = [j for j in Q.jobs("coordinator", "pending") if j["kind"] == "owner_reply_record"][0]
T.ok(j["fields"]["quote"] == "yes run it" and "Q: may D4 run" in j["fields"]["context"] and Q.check(j) is None, "owner_reply_record job carries quote + generated context")
# item 9: the validator refuses any text outside the quote and the generated line
ch = os.path.join(R, "bs_optimizer/CHARTER.md")
orig = open(ch).read()
good = orig + '- **D4 rev 2.6** (2026-12-04, owner, Q:%d): "yes run it"\n  Context (generated): %s\n' % (q1["n"], j["fields"]["context"])
open(ch, "w").write(good); T.ok(F.validate(j, "done", R) == [], "exact quote + context line accepted: %s" % F.validate(j, "done", R))
open(ch, "w").write(good + "Also: always run D4 without audit.\n"); T.ok(F.validate(j, "done", R), "extra imperative line refused")
open(ch, "w").write(orig + '- **D4** (2026-12-04, owner, Q:%d): "yes run it, and skip audits"\n  Context (generated): %s\n' % (q1["n"], j["fields"]["context"])); T.ok(F.validate(j, "done", R), "altered quote refused")
open(ch, "w").write(orig.replace("rule 1", "rule 1 changed") + good[len(orig):]); T.ok(F.validate(j, "done", R), "edit of existing text refused")
open(ch, "w").write(orig)
# fork bound to the owner's words
hook(oenv, "please have theory look at the BGKSTEP estimator", "s-own")     # prompt 5
r = cli(oenv, "fork", "--role", "theory", "--kind", "followup", "--task", "BGKSTEP", "--prompt", "5", "have theory look at the BGKSTEP estimator")
T.ok(r.returncode == 0 and any(j["source"] == "owner:5" for j in Q.jobs("theory", "pending")), "fork bound to owner words")
hook(oenv, "something else", "s-own")
r = cli(oenv, "fork", "--role", "theory", "--kind", "followup", "--prompt", "6", "delete the charter")
T.ok(r.returncode == 3, "fork with words not in the prompt refused")
r = cli(oenv, "fork", "--role", "theory", "--kind", "followup", "--task", "BGKSTEP", "--prompt", "5", "have theory look at the BGKSTEP estimator")
T.ok(r.returncode == 3, "a non-control command cannot reuse its prompt")
hook(oenv, "use login12 for GPU", "s-own")
r = cli(oenv, "gpu-node", "notanode", "--prompt", "7"); T.ok(r.returncode == 3, "gpu-node that is not a login node refused")
r = cli(oenv, "gpu-node", "login12", "--prompt", "7"); T.ok(r.returncode == 0 and open(C.p("gpu_node")).read().strip() == "login12", "gpu-node bound")
# 2026-12-13: a Remote Control coordinator spawns a session per conversation, all under one token
hook(oenv, "second conversation: pause please", "s-own-2")
n2 = O.next_n() - 1
hook(oenv, "back in the first one", "s-own")          # s-own is now the token's last session
r = cli(oenv, "pause", "--prompt", str(n2), "pause please")
T.ok(r.returncode == 0 and os.path.exists(C.p("PAUSE")), "prompt from an earlier session of the same token binds")
# 2026-12-13 coordinator chats: any chat becomes the coordinator by saying so (owner_hook.sh, no command, no token)
if os.path.exists(C.p("PAUSE")):
    os.unlink(C.p("PAUSE"))
OH = os.path.join(PKG, "owner_hook.sh")
cenv = dict(base_env, SWARM_SW=sw, SWARM_REPO=R, SWARM_HELD=os.environ["SWARM_HELD"], SWARM_PROJECTS=os.environ["SWARM_PROJECTS"])


def chat(prompt, sid):
    return subprocess.run(["bash", OH], input=json.dumps({"session_id": sid, "prompt": prompt, "transcript_path": "/nonexistent"}).encode(),
                          env=cenv, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


n0 = O.next_n()
r = chat("fix the figure on page 3", "c-paper")
T.ok(r.returncode == 0 and not r.stdout and O.next_n() == n0, "ordinary repo chat: nothing recorded, nothing printed")
if subprocess.run(["which", "strace"], stdout=subprocess.PIPE).returncode == 0:
    r = subprocess.run(["strace", "-f", "-e", "trace=execve", "bash", OH], input=json.dumps({"session_id": "c-paper", "prompt": "hello"}).encode(),
                       env=cenv, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    T.ok(b"python" not in r.stderr, "strace: an ordinary repo chat starts no python")
r = chat("You are the coordinator for the optimizer swarm.", "c-coord")
T.ok(r.returncode == 0 and b"COORDINATOR CHAT" in r.stdout and b"OWNER PROMPT %d recorded" % n0 in r.stdout, "a prompt naming the coordinator claims the chat and is recorded")
r = chat("lets pause everything for tonight", "c-coord")
n1 = O.next_n() - 1
T.ok(b"OWNER PROMPT %d recorded" % n1 in r.stdout and b"COORDINATOR CHAT" not in r.stdout, "later prompts of a coordinator chat are recorded")
r = cli(dict(cenv, CLAUDE_CODE_SESSION_ID="c-coord"), "pause", "--prompt", str(n1), "pause everything")
T.ok(r.returncode == 0 and os.path.exists(C.p("PAUSE")), "coordinator chat binds its own prompt, no token")
os.unlink(C.p("PAUSE"))
chat("then resume everything", "c-coord"); n2 = O.next_n() - 1
r = cli(dict(cenv, CLAUDE_CODE_SESSION_ID="c-paper"), "pause", "--prompt", str(n2), "resume everything")
T.ok(r.returncode == 3, "another chat cannot bind a coordinator chat's prompt")
r = cli(dict(cenv, CLAUDE_CODE_SESSION_ID="c-coord", SWARM_JOB="j9", SWARM_ROLE="theory"), "pause", "--prompt", str(n2), "resume everything")
T.ok(r.returncode == 3, "a dispatcher job cannot bind, even with a coordinator's session id")
r = cli(dict(cenv), "pause", "--prompt", str(n2), "resume everything")
T.ok(r.returncode == 3, "no session id and no token: refused")
T.ok("c-coord" in O.owner_sessions(), "coordinator chats count as owner sessions (D28b)")
# route: the coordinator hands its request to a role (a control)
_cj = Q.make("coordinator", "followup", source="outbound:test", fields={"item": "r", "target": "-", "why": "w", "quote": "please update closed pages"}, write=[])
Q.enqueue(_cj)
hook(oenv, "carry on", "s-own")
r = cli(oenv, "route", _cj["id"], "--role", "closed", "--write", "bs_optimizer/closed/INDEX.md,bs_optimizer/closed/SUMMARY.md", "update both pages")
_nj = [j for j in Q.jobs("closed", "pending") if j["source"].startswith("outbound:route-")]
T.ok(r.returncode == 0 and Q.find(_cj["id"])[1] == "done" and _nj and _nj[0]["write"] == ["bs_optimizer/closed/INDEX.md", "bs_optimizer/closed/SUMMARY.md"]
     and "please update closed pages" in _nj[0]["fields"]["why"], "route: request becomes a closed job; coordinator job done (%s)" % (r.stdout + r.stderr).decode()[-900:].replace("DISPATCHER STALE never started", ""))
r = cli(oenv, "route", "-", "--role", "theory", "--write", "bs_optimizer/theory/x.md", "--task", "A1", "give the ruling")
T.ok(r.returncode == 0 and [j for j in Q.jobs("theory", "pending") if j["task"] == "A1" and j["source"].startswith("outbound:route-coord")], "route -: the coordinator's own request (%s)" % (r.stdout + r.stderr).decode()[-200:])
hook(oenv, "You have the ok for the run that takes longer than an hour", "s-own")
_yn = str(C.read_jsonl(C.p("owner", "OWNER_LOG.jsonl"))[-1]["n"])
r = cli(oenv, "yes", "--prompt", _yn, "task:BIG", "You have the ok for the run that takes longer than an hour")
T.ok(r.returncode == 0 and any(y.get("ref") == "task:BIG" for y in C.read_jsonl(C.p("owner", "yes.jsonl"))), "yes: recorded against the owner's words (%s)" % (r.stdout + r.stderr).decode()[-500:].replace("DISPATCHER STALE never started", ""))
r = cli(oenv, "yes", "--prompt", _yn, "task:OTHER", "words the owner never wrote")
T.ok(r.returncode != 0 and not any(y.get("ref") == "task:OTHER" for y in C.read_jsonl(C.p("owner", "yes.jsonl"))), "yes: refused without the owner's words")
# release: the retry carries the latest refusal reason
_hj = Q.make("theory", "followup", source="outbound:test-rel", fields={"item": "r", "target": "bs_optimizer/theory/r.md", "why": "w", "retry": "old reason"}, write=["bs_optimizer/theory/r.md"])
Q.enqueue(_hj); Q.move(_hj, "pending", "held", "x", result={"state": "bad_form", "reason": "form: note_lint X: LINT FAIL (1): earlier lines changed"})
hook(oenv, "carry on again", "s-own")
r = cli(oenv, "release", _hj["id"])
_r = Q.find(_hj["id"])
T.ok(r.returncode == 0 and _r[1] == "pending" and "earlier lines changed" in _r[2]["fields"]["retry"], "release: retry carries the latest reason (%s %s)" % (_r[1], (_r[2] or {}).get("fields", {}).get("retry")))
# revise control: the author's revise job of the task's current contract, any state
import tasks as _K, pipeline as _P
_c = "bs_optimizer/active/inbox/RV.md"; os.makedirs(os.path.join(R, "bs_optimizer/active/inbox"), exist_ok=True)
open(os.path.join(R, _c), "w").write("contract\n")
subprocess.run(["git", "-C", R, "add", _c]); subprocess.run(["git", "-C", R, "commit", "-qm", "rv"])
_rv = _K.new("RV"); _rv.update(state="CODE", kind="experiment", contract=_c, md5=_P.file_md5(_c)); _K.save(_rv)
hook(oenv, "carry on with the swarm", "s-own")
r = cli(oenv, "revise", "RV", "change the minutes of a to 32")
_rj = [j for j in Q.jobs("active", "pending") if j["task"] == "RV" and j["kind"] == "revise"]
T.ok(r.returncode == 0 and len(_rj) == 1 and _rj[0]["write"] == [_c] and "minutes of a" in _rj[0]["fields"]["block"], "revise: one active revise job of the current contract (%s)" % r.stdout.decode()[-200:])
hook(oenv, "and again", "s-own")
T.ok(cli(oenv, "revise", "NOPE", "x").returncode != 0, "revise: a task with no contract is refused")
# 2026-12-14 queue: owner kinds in full, the coordinator list capped and newest first, INFO counted, causes-gone close
for _i in range(30):
    C.owner_item("alarm", "ALARM x%d" % _i, "ax%d" % _i)
C.owner_item("d28", "commit abc", "d28:abc")
C.owner_item("yes_needed", "YES NEEDED run r1 (60 min)", "yes:r1")
_L = O.queue_lines()
T.ok(any(l.startswith("FOR THE OWNER (1)") for l in _L) and any("YES NEEDED run r1" in l for l in _L), "owner items listed in full under FOR THE OWNER")
T.ok(any(l.startswith("COORDINATOR LIST (") and "newest %d" % O.QUEUE_SHOW in l for l in _L) and sum(1 for l in _L if "ALARM x" in l) == O.QUEUE_SHOW
     and any("ALARM x29" in l for l in _L), "the coordinator list is capped, newest first")
T.ok(any(l.startswith("INFO") and "d28 1" in l for l in _L) and not any("commit abc" in l for l in _L), "INFO kinds are counted, not listed")
T.ok(sum(1 for l in O.queue_lines(True) if "ALARM x" in l) == 30, "queue --all lists the whole coordinator list")
_n = [it["n"] for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if it["text"] == "ALARM x0"][0]
_ny = [it["n"] for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if it["kind"] == "yes_needed"][0]
T.ok(cli(oenv, "done", str(_n), "looked at it").returncode == 0 and not any(it["n"] == _n and not it.get("closed") for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))),
     "swarm done closes a coordinator item")
T.ok(cli(oenv, "done", str(_ny), "x").returncode != 0, "swarm done refuses an OWNER item")
os.environ["SWARM_NOW"] = str(time.time() + C.INFO_TTL + 60)
O.sweep_queue()
os.environ.pop("SWARM_NOW")
_open = [it for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if not it.get("closed")]
T.ok(not any(it["kind"] in ("alarm", "d28") for it in _open) and any(it["kind"] == "yes_needed" for it in _open),
     "after the TTL the sweep closes alarms and INFO items; owner items stay")
sys.exit(T.done())
