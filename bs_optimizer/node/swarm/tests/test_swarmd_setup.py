import json, os, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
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


import owner
def ncalls():
    p = os.environ["FAKE_PLAN"] + ".calls"
    return len([l for l in open(p)]) if os.path.exists(p) else 0
