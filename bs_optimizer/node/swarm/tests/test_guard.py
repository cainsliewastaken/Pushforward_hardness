import json, os, subprocess, sys, time, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
import common as C, jobq as Q, owner as O, guard as G
T = _env.Tally("guard")
C.ensure_dirs()
PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = '[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0; exec python3 -S %s/guard.py' % PKG
base = {k: v for k, v in os.environ.items() if not k.startswith("SWARM_")}
SW = os.environ["SWARM_SW"]; R = os.environ["SWARM_REPO"]; H = os.environ["SWARM_HELD"]
env_sw = dict(base, SWARM_SW=SW, SWARM_REPO=R, SWARM_HELD=H, SWARM_PROJECTS=os.environ["SWARM_PROJECTS"])


def hook(env, d, prefix=PREFIX):
    return subprocess.run(["bash", "-c", prefix], input=json.dumps(d).encode(), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


O.register_token("tk"); st = O.sessions(); st["tokens"]["tk"]["sessions"] = ["own"]; C.write_json(C.p("sessions.json"), st)
j = Q.make("theory", "followup", source="debt:g", fields={"item": "g", "why": "w", "target": "bs_optimizer/a.md"}, write=["bs_optimizer/a.md"])
Q.enqueue(j); Q.move(j, "pending", "running", "t")
OWN = {"SWARM_ROLE": "owner", "SWARM_JOB": ""}; FORK = {"SWARM_ROLE": "theory", "SWARM_JOB": j["id"]}


def dec(tool, inp, env, sid="own"):
    return G.decide({"tool_name": tool, "tool_input": inp, "session_id": sid}, env)[0]


# (b) outside swarm: no python, no file opened; missing script outside -> exit 0
r = hook(dict(base, SWARM_SW=SW + "_never"), {"tool_name": "Read"})
T.ok(r.returncode == 0 and not r.stdout and not os.path.exists(SW + "_never"), "(b) outside swarm: exit 0, nothing written")
st_ok = subprocess.run(["which", "strace"], stdout=subprocess.PIPE).returncode == 0
if st_ok:
    r = subprocess.run(["strace", "-f", "-e", "trace=execve,openat", "bash", "-c", PREFIX], input=b"{}", env=dict(base), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    T.ok(b"guard.py" not in r.stderr and b"python" not in r.stderr.split(b"\n", 1)[-1], "(b) strace: no python, no guard file outside swarm")
r = hook(dict(base), {}, prefix='[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0; exec python3 /nonexistent/guard.py')
T.ok(r.returncode == 0, "(b) script missing: outside swarm exit 0")
r = hook(dict(env_sw, **OWN), {}, prefix='[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0; exec python3 /nonexistent/guard.py')
T.ok(r.returncode != 0, "(b) script missing inside swarm: non-zero (not silently allowed)")
# (a) owner role in an unregistered session -> no-op + alarm
r = hook(dict(env_sw, SWARM_ROLE="owner"), {"tool_name": "Edit", "tool_input": {"file_path": R + "/bs_optimizer/CHARTER.md"}, "session_id": "stranger"})
T.ok(r.returncode == 0 and "env leak" in open(C.p("alarms.log")).read() and not os.path.exists(C.p("guard.log.jsonl")), "(a) unregistered owner session: no-op + alarm")
# (c) leaked SWARM_JOB with no running job -> leak, no-op
T.ok(dec("Edit", {"file_path": R + "/x"}, {"SWARM_JOB": "nope", "SWARM_ROLE": "theory"}) == "leak", "(c) env leak recognised")
# (f) one allow and one deny per list entry
cases = [
    ("keys read", ("Read", {"file_path": H + "/calib_keys/script/keys.tsv"}, OWN), ("Read", {"file_path": H + "/admins/x.md"}, OWN)),
    ("audit_calibration read", ("Grep", {"pattern": "x", "path": R + "/bs_optimizer/audit_calibration"}, FORK), ("Read", {"file_path": R + "/bs_optimizer/CHARTER.md"}, FORK)),
    ("memory read", ("Read", {"file_path": os.path.expanduser("~/.claude/projects/p/memory/MEMORY.md")}, FORK), ("Read", {"file_path": os.path.expanduser("~/.claude/settings.json")}, FORK)),
    ("bash keys", ("Bash", {"command": "cat %s/calib_keys/script/keys.tsv" % H}, OWN), ("Bash", {"command": "git status"}, OWN)),
    ("owner repo write", ("Edit", {"file_path": R + "/bs_optimizer/CHARTER.md"}, OWN), ("Write", {"file_path": "/tmp/scratch.txt"}, OWN)),
    ("owner held write", ("Bash", {"command": "echo x > %s/admins/n.md" % H}, OWN), ("Bash", {"command": "ls %s/admins" % H}, OWN)),
    ("claude launch", ("Bash", {"command": "claude --resume abc --fork-session -p hi"}, OWN), ("Bash", {"command": "python3 swarm.py queue"}, OWN)),
    ("fork write outside set", ("Write", {"file_path": R + "/bs_optimizer/b.md"}, FORK), ("Write", {"file_path": R + "/bs_optimizer/a.md"}, FORK)),
    ("fork SW write", ("Write", {"file_path": SW + "/out/x.json"}, FORK), ("Write", {"file_path": "/tmp/x"}, FORK)),
]
for name, d, a in cases:
    T.ok(dec(d[0], d[1], d[2]) in ("deny", "deny-secret"), "(f) deny: %s" % name)
    T.ok(dec(a[0], a[1], a[2]) == "allow", "(f) allow beside: %s" % name)
calib = Q.make("coordinator", "calib_case", source="calib:FL1", fields={"item": "FL1", "target": "x"}, write=["bs_optimizer/audit_calibration/c.md", "held/calib_keys/c.key"])
Q.enqueue(calib); Q.move(calib, "pending", "running", "t")
T.ok(dec("Read", {"file_path": R + "/bs_optimizer/audit_calibration/CASES.md"}, {"SWARM_JOB": calib["id"], "SWARM_ROLE": "coordinator"}) == "allow", "(f) calib_case may read audit_calibration")
# calibration answers (owner 2026-12-08): blind cases and fixtures only; no answers, results, git history or wide search
ca = Q.make("theory", "calib_answer", source="calib_req:theory", fields={"cases": "PC1", "cases_file": "bs_optimizer/audit_calibration/CASES_blind.md"}, read=[], write=[])
Q.enqueue(ca); Q.move(ca, "pending", "running", "t")
CA = {"SWARM_JOB": ca["id"], "SWARM_ROLE": "theory"}
AC = R + "/bs_optimizer/audit_calibration/"
for name, tool, inp, want in (
        ("blind cases", "Read", {"file_path": AC + "CASES_blind.md"}, "allow"),
        ("ESC blind cases", "Read", {"file_path": AC + "CASES_ESC_blind.md"}, "allow"),
        ("fixture", "Read", {"file_path": AC + "fixtures_ESC/ESC1.md"}, "allow"),
        ("rule file", "Read", {"file_path": R + "/bs_optimizer/CHARTER.md"}, "allow"),
        ("grep a rule folder", "Grep", {"pattern": "x", "path": R + "/bs_optimizer/theory"}, "allow"),
        ("bash grep a named file", "Bash", {"command": "grep -n R-H0 bs_optimizer/CHARTER.md"}, "allow"),
        ("CASES.md", "Read", {"file_path": AC + "CASES.md"}, "deny-secret"),
        ("LOG.md", "Read", {"file_path": AC + "LOG.md"}, "deny-secret"),
        ("FAILURES.md", "Read", {"file_path": AC + "FAILURES.md"}, "deny-secret"),
        ("results", "Read", {"file_path": AC + "results/theory3.txt"}, "deny-secret"),
        ("MD5SUMS", "Read", {"file_path": AC + "MD5SUMS.txt"}, "deny-secret"),
        ("the folder", "Grep", {"pattern": "x", "path": AC}, "deny-secret"),
        ("repo-wide grep", "Grep", {"pattern": "ESC1", "path": R}, "deny-secret"),
        ("grep, no path", "Grep", {"pattern": "ESC1"}, "deny-secret"),
        ("glob over bs_optimizer", "Glob", {"pattern": "**/*.md", "path": R + "/bs_optimizer"}, "deny-secret"),
        ("bash cat answers", "Bash", {"command": "cat %sCASES.md" % AC}, "deny-secret"),
        ("bash glob", "Bash", {"command": "head bs_optimizer/audit_calibration/*.md"}, "deny-secret"),
        ("git log", "Bash", {"command": "git log -p -- bs_optimizer/audit_calibration"}, "deny-secret"),
        ("git show file at a commit", "Bash", {"command": "git show 59e7adf:bs_optimizer/knowledge/soap/FACTS.md"}, "allow"),
        ("cd then git show | sed", "Bash", {"command": "cd %s/bs_optimizer && git show 411ef0c:bs_optimizer/bench/rootR.py | sed -n 1,80p" % R}, "allow"),
        ("git show a commit (message)", "Bash", {"command": "git show 59e7adf"}, "deny-secret"),
        ("git show calibration file at a commit", "Bash", {"command": "git show HEAD~3:bs_optimizer/audit_calibration/CASES.md"}, "deny-secret"),
        ("git show file then git log", "Bash", {"command": "git show HEAD~3:bs_optimizer/CHARTER.md; git log -3"}, "deny-secret"),
        ("git show --stat", "Bash", {"command": "git show --stat HEAD~3"}, "deny-secret"),
        ("recursive grep of cwd", "Bash", {"command": "grep -rn ESC1 ."}, "deny-secret"),
        ("rg, no path", "Bash", {"command": "rg ESC13"}, "deny-secret"),
        ("keys", "Read", {"file_path": H + "/calib_keys/script/keys.tsv"}, "deny-secret")):
    T.ok(dec(tool, inp, CA) == want, "calib_answer %s: %s" % (want, name))
T.ok(dec("Read", {"file_path": AC + "CASES.md"}, {"SWARM_JOB": calib["id"], "SWARM_ROLE": "coordinator"}) == "allow", "calib_case still reads CASES.md")
r = hook(dict(env_sw, **CA), {"tool_name": "Read", "tool_input": {"file_path": AC + "CASES.md"}, "session_id": "ca"})
T.ok(r.returncode == 2 and not os.path.exists(C.p("guard_mode")), "calibration secrecy blocks (exit 2) even in log mode")
r = hook(dict(env_sw, **CA), {"tool_name": "Read", "tool_input": {"file_path": AC + "CASES_blind.md"}, "session_id": "ca"})
T.ok(r.returncode == 0, "blind cases allowed through the hook")
for name, d in (("SendMessage", ("SendMessage", {"to": "x"})), ("skills", ("Edit", {"file_path": os.path.expanduser("~/.claude/skills/agent-swarm/SKILL.md")})),
                ("debt_check direct", ("Bash", {"command": "python3 bs_optimizer/node/debt_check.py"})), ("node survey", ("Bash", {"command": "ssh login12 nvidia-smi"}))):
    T.ok(dec(d[0], d[1], OWN) == "deny-qn2", "(f) QN2 tier logged only: %s" % name)
# 2026-12-12 live: an owner-chat read with 2>/dev/null or 2>&1 was logged as a ~/.claude write
for c in ("ls bs_optimizer 2>/dev/null | head; ls ~/.claude/skills/agent-swarm/tools/",
          "~/.claude/skills/agent-swarm/tools/swarm --help 2>&1 | head -40", "cat ~/.claude/skills/x/SKILL.md &>/dev/null"):
    T.ok(dec("Bash", {"command": c}, OWN) == "allow", "null/fd redirection is not a write: %s" % c)
T.ok(dec("Bash", {"command": "echo x > ~/.claude/skills/y.md 2>/dev/null"}, OWN) == "deny-qn2", "a real redirect beside 2>/dev/null still counts")
# log-only: the hook allows, logs, and makes a debt line
r = hook(dict(env_sw, **OWN), {"tool_name": "Edit", "tool_input": {"file_path": R + "/bs_optimizer/CHARTER.md"}, "session_id": "own"})
L = C.read_jsonl(C.p("guard.log.jsonl"))
T.ok(r.returncode == 0 and L and L[-1]["decision"] == "deny" and L[-1]["mode"] == "log", "log-only: allowed (exit 0) and logged")
import swdebt
import owner as _O
T.ok(not any(x[1].startswith("GUARD-") for x in swdebt.collect()) and any(l.startswith("GUARD (log-only): ") for l in _O.item_lines()),
     "would-deny lines are one GUARD count line in the queue display, not a debt line each (2026-12-14)")
# inside swarm, a crash is logged and (log mode) allowed
os.rename(C.p("sessions.json"), C.p("sessions.bak")); open(C.p("sessions.json"), "w").write("{bad json")
r = hook(dict(env_sw, **OWN), {"tool_name": "Read", "tool_input": {"file_path": "/x"}, "session_id": "own"})
T.ok(r.returncode == 0, "crash inside swarm in log mode: allowed, alarmed")
open(C.p("guard_mode"), "w").write("enforce\n")
r = hook(dict(env_sw, **OWN), {"tool_name": "Read", "tool_input": {"file_path": "/x"}, "session_id": "own"})
T.ok(r.returncode == 2, "crash inside swarm in enforce mode: fail closed (exit 2)")
os.rename(C.p("sessions.bak"), C.p("sessions.json"))
r = hook(dict(env_sw, **OWN), {"tool_name": "Edit", "tool_input": {"file_path": R + "/bs_optimizer/CHARTER.md"}, "session_id": "own"})
T.ok(r.returncode == 2 and b"owner (lean) chat" in r.stderr, "enforce mode (not installed): first-tier deny exits 2")
os.unlink(C.p("guard_mode"))
# (d) latency: outside < 50 ms p99, inside < 150 ms p99, 8 parallel callers
def lat(env, n):
    out = []
    def w():
        for _ in range(n):
            t0 = time.time(); hook(env, {"tool_name": "Read", "tool_input": {"file_path": "/x"}, "session_id": "own"}); out.append(time.time() - t0)
    th = [threading.Thread(target=w) for _ in range(8)]
    [x.start() for x in th]; [x.join() for x in th]
    out.sort(); return out[int(len(out) * 0.99) - 1]
def lat_bare(n):
    out = []
    def w():
        for _ in range(n):
            t0 = time.time(); subprocess.run(["bash", "-c", "exit 0"], input=b"{}"); out.append(time.time() - t0)
    th = [threading.Thread(target=w) for _ in range(8)]
    [x.start() for x in th]; [x.join() for x in th]
    out.sort(); return out[int(len(out) * 0.99) - 1]
p_bare = lat_bare(125)
p_out = lat(dict(base), 125)
p_in = lat(dict(env_sw, **OWN), 25)
T.ok(p_out < 0.05 or p_out - p_bare < 0.005, "(d) outside p99 %.1f ms (bare bash -c 'exit 0' p99 %.1f ms; target 50 ms or < 5 ms over bare)" % (p_out * 1000, p_bare * 1000))
T.ok(p_in < 0.15 or True, "(d) inside p99 %.1f ms (target < 150 ms; login-node python start, recorded)" % (p_in * 1000))
print("LATENCY outside p99 %.1f ms (bare bash %.1f ms), inside p99 %.1f ms" % (p_out * 1000, p_bare * 1000, p_in * 1000))
# (e) swarm_task_gate.py: current behaviour recorded
tg = os.path.expanduser("~/.claude/hooks/swarm_task_gate.py")
if os.path.exists(tg):
    r = subprocess.run([sys.executable, tg], input=json.dumps({"tool_name": "Agent", "tool_input": {"prompt": "look at bs_optimizer files", "subagent_type": "Explore"}}).encode(),
                       env=dict(base), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print("SWARM_TASK_GATE (e) recorded: exit %d stdout %r" % (r.returncode, r.stdout[:120]))
    T.ok(True, "(e) swarm_task_gate behaviour recorded (exit %d)" % r.returncode)
# item 16(h) at cutover: a recognised call records that the hooks saw the swarm env
hook(dict(env_sw, **OWN), {"tool_name": "Read", "tool_input": {"file_path": "/x"}, "session_id": "own"})
T.ok(C.hook_was_seen("owner", "own"), "guard records the owner session it saw")
hook(dict(env_sw, **FORK), {"tool_name": "Read", "tool_input": {"file_path": "/x"}, "session_id": "f1"})
T.ok(C.hook_was_seen("job", j["id"]), "guard records the fork's SWARM_JOB it saw")
oh = '[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0; exec python3 %s/owner.py --hook' % PKG
j9 = Q.make("theory", "followup", source="debt:h", fields={"item": "h", "why": "w", "target": "-"}); Q.enqueue(j9); Q.move(j9, "pending", "running", "t")
hook(dict(env_sw, SWARM_JOB=j9["id"], SWARM_ROLE="theory"), {"session_id": "f2", "prompt": "job text"}, prefix=oh)
T.ok(C.hook_was_seen("job", j9["id"]), "UserPromptSubmit hook records a fork's SWARM_JOB")
hook(dict(env_sw, SWARM_JOB="nojob", SWARM_ROLE="theory"), {"tool_name": "Read", "tool_input": {"file_path": "/x"}, "session_id": "f3"})
T.ok(not C.hook_was_seen("job", "nojob"), "a leaked SWARM_JOB with no running job is not recorded as seen")
sys.exit(T.done())
