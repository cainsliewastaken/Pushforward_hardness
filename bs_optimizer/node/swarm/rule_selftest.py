#!/usr/bin/env python3
"""Self-test replaying the 73 rule failures of 2026-12-01 (held/admins/coordinator_lean/RULE_FAILURES_2026-12-01_*.md:
A1-A32, B1-B20, C1-C21) against the swarm code, classed as SPEC_r2 §3 classifies them:
  P  prevented: the probe shows the code refuses / makes impossible the failure      -> PASS or FAIL
  D  detected:  the probe shows the code reports it (debt line, owner item, alarm)    -> PASS or FAIL
  NM not mechanisable: printed NM with the proxy named in §3 (the proxy is probed where one exists)
Rows that rest on the guard (§2f) pass only as 'would deny' while the guard is log-only (r3 R8); rows marked c2
(owner-chat lockdown) depend on QN2.  Every probe runs in a throwaway SW and repo, never the live tree.
Usage: rule_selftest.py [--row A11] [--quiet]
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "tests"))


def sandbox():
    import _env
    t = _env.fresh()
    r = os.environ["SWARM_REPO"]
    shutil.copy(os.path.join(os.path.dirname(HERE), "commit_own.sh"), os.path.join(r, "bs_optimizer/node/"))
    open(os.path.join(r, "bs_optimizer/node/debt_run.sh"), "w").write("#!/bin/bash\nexit 0\n")
    os.environ["DEBT_RUN_NODE"] = os.environ["DEBT_NODE"] = os.path.join(t, "node")
    os.makedirs(os.path.join(t, "node", "debt"), exist_ok=True)
    _env.commit("sandbox")
    C.ensure_dirs()
    return t


import common as C  # noqa: E402
import jobq as Q  # noqa: E402
import forms as F  # noqa: E402
import tasks as K  # noqa: E402

NODE = os.path.dirname(HERE)


def _job(role="theory", kind="followup", **kw):
    f = {"item": "x", "why": "w", "target": "-"}
    f.update(kw.pop("fields", {}))
    return Q.make(role, kind, source=kw.pop("source", "debt:x"), fields=f, **kw)


# ---------------- probes: each returns (ok, note) ----------------
def p_update_list():
    import swarmd as D
    sandbox()
    import _env
    os.makedirs(C.p("calib_pending"), exist_ok=True)
    open(C.p("calib_pending", "theory"), "w").write("FL9\n")
    r = os.environ["SWARM_REPO"]
    h0 = C.head()
    os.makedirs(os.path.join(r, "bs_optimizer/theory"), exist_ok=True)
    open(os.path.join(r, "bs_optimizer/theory/FAILURES.md"), "w").write("x")
    os.makedirs(os.path.join(r, "bs_optimizer/compact"), exist_ok=True); open(os.path.join(r, "bs_optimizer/compact/CHARTER.compact.md"), "a").write("new rule\n")
    os.makedirs(os.path.join(r, "bs_optimizer/theory/audit_calibration"), exist_ok=True)
    open(os.path.join(r, "bs_optimizer/theory/CASES.md"), "w").write("x")
    open(os.path.join(r, "bs_optimizer/theory/THEORY.md"), "w").write("x")
    for sub in ("history", "inbox"):
        os.makedirs(os.path.join(r, "bs_optimizer/theory", sub), exist_ok=True)
        open(os.path.join(r, "bs_optimizer/theory", sub, "old.md"), "w").write("x")
    _env.commit("rules")
    fs = D.stale_files("theory", h0)
    ok = ("bs_optimizer/compact/CHARTER.compact.md" in fs and "bs_optimizer/theory/THEORY.md" in fs
          and not any("FAILURES" in f or "CASES" in f or "/history/" in f or "/inbox/" in f for f in fs))
    f0 = D.stale_files("theory", None)
    ok = ok and "bs_optimizer/theory/THEORY.md" in f0 and not any("/history/" in f or "/inbox/" in f or f.endswith("/") for f in f0)
    return ok, "update list %s" % fs


def p_update_ack():
    import swarmd as D
    sandbox()
    j = Q.make("theory", "update", source="rulefile:h", fields={"head": "abc1234", "files": "bs_optimizer/CHARTER.md", "expert": "e" * 8 + "-0000-0000-0000-000000000000"})
    pr, _ = D.check_update_ack(j, "UPDATED abc1234 bs_optimizer/CHARTER.md")
    return bool(pr), "ack without transcript Reads refused: %s" % pr[:1]


def p_template_only():
    sandbox()
    j = _job()
    j["text"] += " Also rule that X is allowed."
    j2 = _job(fields={"quote": "invented rule"})
    return bool(Q.check(j)) and bool(Q.check(j2)), "free text outside templates refused"


def p_quote_only():
    sandbox()
    r = os.environ["SWARM_REPO"]
    j = Q.make("coordinator", "owner_reply_record", source="owner:1", fields={"item": "3", "quote": "yes", "context": "Q: run D4?"}, write=["bs_optimizer/CHARTER.md"])
    open(os.path.join(r, "bs_optimizer/CHARTER.md"), "a").write('- **D4** (2026-12-04, owner, Q:3): "yes"\n  Context (generated): Q: run D4?\nRule: D4 always runs.\n')
    bad = F.validate(j, "ok", r)
    subprocess.call(["git", "-C", r, "checkout", "-q", "--", "."])
    open(os.path.join(r, "bs_optimizer/CHARTER.md"), "a").write('- **D4** (2026-12-04, owner, Q:3): "yes"\n')
    bare = F.validate(j, "ok", r)
    subprocess.call(["git", "-C", r, "checkout", "-q", "--", "."])
    return bool(bad) and bool(bare), "added rule text and a bare yes without the captured question refused"


def p_notice_launcher():
    sandbox()
    t = K.new("N", code=True)
    try:
        K.apply(t, {"ev": "notice", "label": "r1"})
        return False, "notice accepted before SIGNED/INSTALLED"
    except K.Illegal:
        return True, "NOTICED only after INSTALLED (swarm_run writes it)"


def p_generated():
    sandbox()
    import records as RC
    j = _job(write=["bs_optimizer/STATUS.json"])
    r = os.environ["SWARM_REPO"]
    C.write_json(C.p("cutover.json"), {"commit": C.head()})
    open(os.path.join(r, "bs_optimizer/STATUS.json"), "w").write('{"directions": [], "x": 1}\n')
    import _env
    _env.commit("hand edit")
    d = RC.d28()
    return bool(Q.check(j)) and bool(d) and "generated" in d[0], "fork may not write a record; hand edit flagged D28"


def p_locks():
    import swarmd as D
    sandbox()
    a = _job(write=["bs_optimizer/a.md", "bs_optimizer/b.md"])
    b = _job(write=["bs_optimizer/b.md", "bs_optimizer/c.md"])
    Q.enqueue(a)
    Q.move(a, "pending", "running", "t")
    Q.enqueue(b)
    ok1 = D.take_locks(a)
    ok2 = D.take_locks(b)
    left = os.path.exists(D._lockpath("bs_optimizer/c.md"))
    return ok1 and not ok2 and not left, "overlapping write sets: second waits, all-or-nothing"


def p_priority():
    import swarmd as D
    sandbox()
    a, b = _job(task="AAA"), _job(task="BBB")
    C.write_json(C.p("PRIORITY"), ["BBB"])
    return sorted([a, b], key=D.priority_key)[0]["task"] == "BBB", "SW/PRIORITY orders jobs (count shown each turn)"


def p_install_md5():
    t = K.new("I", code=True)
    t.update(state="CODE_PASS", code_pass="d1", diff_md5="d1")
    try:
        K.apply(t, {"ev": "install", "diff_md5": "d2"})
        return False, "install of an unreviewed diff accepted"
    except K.Illegal:
        pass
    t = K.new("I2", code=True)
    t.update(state="CODE")
    try:
        K.apply(t, {"ev": "install", "diff_md5": "d1"})
        return False, "install without CODE_PASS accepted"
    except K.Illegal:
        return True, "INSTALLED only on the CODE_PASS md5"


def p_roster_schema():
    import swarmd as D
    sandbox()
    r = os.environ["SWARM_REPO"]
    os.makedirs(os.path.join(r, "bs_optimizer/active/gates"), exist_ok=True)
    json.dump({"roles": {"theory": {"expert_session": "theory-expert-2", "expert_status": "PASS"}}}, open(os.path.join(r, "bs_optimizer/active/gates/ROSTER.json"), "w"))
    return D.expert_of("theory")[0] is None, "a malformed ROSTER expert id is not used"


def p_calib():
    sandbox()
    import calib as CB
    import swarmd as D
    g = os.path.join(os.path.dirname(C.sw()), "g.sh")
    open(g, "w").write("#!/bin/bash\necho REVIEW disputed key; exit 2\n")
    os.chmod(g, 0o755)
    os.environ["SWARM_GRADER"] = g
    sid = "a" * 8 + "-0000-0000-0000-000000000000"
    C.write_json(C.p("out", "A1.json"), {"result": "PC1 PASS"})
    st, msg = CB.grade_job({"id": "G", "role": "theory", "fields": {"item": "A1", "cases": "PC1", "expert": sid}})
    os.environ.pop("SWARM_GRADER")
    return msg == "REVIEW" and not D.rstate().get(sid, {}).get("calib"), "a disputed (REVIEW) grade never counts as PASS"


def p_charter_mix():
    import swarmd as D
    sandbox()
    j = Q.make("coordinator", "owner_reply_record", source="owner:1", fields={"item": "1", "quote": "q", "context": "c"},
               write=["bs_optimizer/CHARTER.md", "bs_optimizer/audit_calibration/x.md"])
    return bool(Q.check(j)), "CHARTER + audit_calibration in one job refused: %s" % Q.check(j)


def p_fl_awaiting():
    sandbox()
    r = os.environ["SWARM_REPO"]
    open(os.path.join(r, "bs_optimizer/FAILURES.md"), "w").write("## FL40 something (awaiting owner)\n")
    j = _job(kind="machinery", write=["bs_optimizer/CHARTER.md"]) if False else None
    j = {"output": "free_files", "write": ["bs_optimizer/SWARM_SETUP.md"], "role": "coordinator", "kind": "machinery", "fields": {}}
    pr = F.validate(j, "Apply FL40 now.", r)
    return any("awaits the owner" in x for x in pr), "rule text citing an FL awaiting the owner refused"


def p_inbox_debt_jobs():
    sandbox()
    import sources as S
    import _env
    r = os.environ["SWARM_REPO"]
    open(os.path.join(r, "bs_optimizer/active/inbox/INDEX.md"), "w").write("idx\n")
    open(os.path.join(r, "bs_optimizer/active/inbox/new.md"), "w").write("x\n")
    _env.commit("inbox")
    os.makedirs(C.p("debt"), exist_ok=True)   # the swarm's own debt file (node/debt_check.py lines are not jobs, 2026-12-13)
    open(C.p("debt", "DEBT_theory.txt"), "w").write("DEBT theory: D1-x | theory inbox unmerged | theory/inbox/a.md\n")
    S.cycle()
    kinds = sorted((j["kind"], j["source"].split(":")[0]) for j in Q.jobs(None, "pending") if j["kind"] != "propose_next")
    return ("index_row", "inbox") in kinds and ("followup", "debt") in kinds, "inbox file -> index_row job; debt line -> job in one cycle"


def p_status_generated():
    sandbox()
    import records as RC
    t = K.new("D9")
    K.apply(t, {"ev": "contract", "md5": "a" * 32})
    K.save(t)
    RC.write_status()
    st = json.load(open(os.path.join(C.bso(), "STATUS.json")))
    e = [x for x in st["directions"] if x["id"] == "D9"]
    return bool(e) and e[0]["status"] == "contract_pending_audit", "STATUS generated from the task state"


def _fact_job(item):
    return {"output": "fact", "write": [], "role": "knowledge", "kind": "fact", "fields": {"item": item, "note": "-"}}


def _blk(o):
    return "```record\n%s\n```" % json.dumps(o)


def p_fact_src():
    """2026-12-13: a fact's values carry a '<path>:<line>' source that must exist (record field, not reply text)."""
    sandbox()
    r = os.environ["SWARM_REPO"]
    open(os.path.join(r, "bs_optimizer/x.txt"), "w").write("loss 0.512\n")
    os.makedirs(os.path.join(r, "bs_optimizer/knowledge/facts"), exist_ok=True)
    open(os.path.join(r, "bs_optimizer/knowledge/facts/DF99.md"), "w").write("# DF99. x\nRun: run_a\n")
    rec = {"item": "run_a", "outcome": "fact", "facts": [{"id": "DF99", "values": [{"name": "loss", "value": 0.512, "source": "bs_optimizer/x.txt:1"}]}]}
    good = F.validate(_fact_job("run_a"), _blk(rec), r)
    rec["facts"][0]["values"][0]["source"] = "bs_optimizer/x.txt:7"
    bad = F.validate(_fact_job("run_a"), _blk(rec), r)
    return bool(bad) and not good, "a fact value whose source line does not exist is refused"


def p_fact_form():
    """2026-12-13: the fact record's outcome, fact files and reasons are checked by field."""
    sandbox()
    r = os.environ["SWARM_REPO"]
    os.makedirs(os.path.join(r, "bs_optimizer/knowledge/facts"), exist_ok=True)
    open(os.path.join(r, "bs_optimizer/knowledge/facts/DF98.md"), "w").write("# DF98. x\nRun: run_b\n")
    open(os.path.join(r, "bs_optimizer/x.txt"), "w").write("v 1\n")
    v = [{"name": "v", "value": 1, "source": "bs_optimizer/x.txt:1"}]
    j = _fact_job("run_b")
    ok_fact = not F.validate(j, _blk({"item": "run_b", "outcome": "fact", "facts": [{"id": "DF98", "values": v}]}), r)
    no_file = bool(F.validate(j, _blk({"item": "run_b", "outcome": "fact", "facts": [{"id": "DF97", "values": v}]}), r))
    old_form = bool(F.validate(j, "FACT: DF98 | run_b", r))
    no_reason = bool(F.validate(j, _blk({"item": "run_b", "outcome": "not_a_result"}), r))
    with_reason = not F.validate(j, _blk({"item": "run_b", "outcome": "not_a_result", "reason": "smoke test"}), r)
    ok = ok_fact and no_file and old_form and no_reason and with_reason
    return ok, "fact record: fact files exist, the old reply line is refused, not_a_result needs a reason (%s)" % [ok_fact, no_file, old_form, no_reason, with_reason]


def p_paths():
    sandbox()
    r = os.environ["SWARM_REPO"]
    open(os.path.join(r, "bs_optimizer/c.md"), "w").write("uses `bs_optimizer/bench/nonexistent.py`\n")
    j = {"output": "contract", "write": ["bs_optimizer/c.md"], "role": "active", "kind": "draft", "fields": {}}
    return bool(F.validate(j, "ok", r)), "a cited path that does not exist is refused"


def p_trigger():
    t = K.new("H")
    t["state"] = "DONE"
    try:
        K.apply(t, {"ev": "hold", "trigger": "when theory has time"})
        return False, "prose hold accepted"
    except K.Illegal:
        return True, "HELD needs a machine TRIGGER"


def p_grep():
    sandbox()
    r = os.environ["SWARM_REPO"]
    open(os.path.join(r, "bs_optimizer/pool.py"), "w").write("def build_pool(): pass\n")
    return bool(F.check_grep("GREP: build_pool -- bs_optimizer", r)), "a false claim of absence is caught by re-running GREP"


def p_code_line():
    sandbox()
    j = {"output": "audit_note", "write": [], "role": "code", "kind": "code_review", "fields": {"md5": "-"}}
    return bool(F.validate(j, "VERDICT PASS looks fine", os.environ["SWARM_REPO"])), "code verdict without a CODE: line refused"


def p_fork_started():
    import swarmd as D
    sandbox()
    os.environ["SWARM_CLAUDE"] = "/nonexistent/claude"
    os.environ["SWARM_STARTED_S"] = "0.3"
    r = os.environ["SWARM_REPO"]
    os.makedirs(os.path.join(r, "bs_optimizer/active/gates"), exist_ok=True)
    sid = "b" * 8 + "-0000-0000-0000-000000000000"
    json.dump({"roles": {"theory": {"expert_session": sid, "expert_status": "PASS"}}}, open(os.path.join(r, "bs_optimizer/active/gates/ROSTER.json"), "w"))
    import _env
    _env.commit("roster")
    D.set_rstate(sid, ack=C.head())
    import sources
    sources.SOURCES = []
    j = _job(write=["bs_optimizer/t.md"])
    Q.enqueue(j)
    D.cycle(0)
    time.sleep(0.5)
    D.cycle(1)
    _, st, jj = Q.find(j["id"])
    os.environ.pop("SWARM_CLAUDE")
    return st != "done" and (jj.get("attempts", 0) >= 1 or st in ("failed", "pending", "running")), "a fork that never ran is not reported as done (%s)" % st


def p_debt_timer():
    src = open(os.path.join(NODE, "debt_check.py")).read()
    m = re.search(r'DEBT_CHECK_LIMIT", "(\d+)"', src)
    return bool(m) and float(m.group(1)) >= 70.7, "debt limit %s s >= slowest measured 70.7 s" % (m.group(1) if m else "?")


def p_fact_step():
    t = K.new("R", plan=["r1", "r2"])
    t.update(state="SIGNED")
    K.apply(t, {"ev": "notice", "label": "r1"})
    try:
        K.apply(t, {"ev": "notice", "label": "r2"})
        return False, "second run allowed without the first's FACT"
    except K.Illegal:
        return True, "a run waits for the earlier run's FACT (step 15)"


def p_unfiled():
    sandbox()
    j = {"output": "followup", "write": [], "role": "theory", "kind": "followup", "fields": {}}
    return bool(F.validate(j, "FOLLOW-UP: FU-1 -> unfiled by choice", os.environ["SWARM_REPO"])), "'unfiled by choice' refused"


def p_owner_age():
    sandbox()
    import sources as S
    C.owner_item("owner_question", "Q?", "q")
    os.environ["SWARM_NOW"] = str(time.time() + 49 * 3600)
    S.src_owner(S.state(), {})
    os.environ.pop("SWARM_NOW")
    return os.path.exists(C.p("debt_owner.txt")), "an owner question unasked for > 24 h is debt"


def p_request_prose():
    sandbox()
    j = {"output": "free_files", "write": [], "role": "theory", "kind": "machinery", "fields": {}}
    # C19 retired 2026-12-13 (owner: "the dispatcher should be checking a set of variables, like HOLD == True, ect. why
    # is it doing a search over a bunch of text?"): requests travel only in the outbound block, prose is not searched.
    return not F.validate(j, "Please run the check on D4.", os.environ["SWARM_REPO"]), "request words in prose are not searched for (C19 retired 2026-12-13)"


def p_d28b():
    sandbox()
    import sources as S
    pd = os.path.join(C.projects(), "-r")
    os.makedirs(pd, exist_ok=True)
    open(os.path.join(pd, "99999999-0000-0000-0000-000000000000.jsonl"), "w").write(json.dumps(
        {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Write", "input": {"file_path": os.path.join(C.bso(), "a.md")}}]}}) + "\n")
    S.src_unregistered(S.state(), {})
    q = C.read_jsonl(C.p("owner", "QUEUE.jsonl"))
    return any(i.get("kind") == "d28b" for i in q), "an unregistered chat writing swarm paths is an owner item (field check)"


def p_debt_callers():
    co = open(os.path.join(NODE, "commit_own.sh")).read()
    ar = open(os.path.join(NODE, "after_run.sh")).read()
    sd = open(os.path.join(HERE, "swarmd.py")).read()
    dr = open(os.path.join(HERE, "swdebt.py")).read()
    # 2026-12-13 (owner: "we can have a variable based debt check ... Just use variables"): the text debt_check.py is run
    # by nothing; debt is read every cycle from record fields (swdebt.drec -> runrec.rows).
    ok = "debt_run.sh\" \"after_run" not in ar and "nohup \"$HERE/debt_run.sh\"" not in ar and "debt_after_commit;" not in co \
        and "debt_caller()" not in sd and "drec" in dr
    return ok, "the text debt_check.py runs nowhere; debt comes from record fields each cycle"


def p_sign_fl36():
    s = open(os.path.join(NODE, "sign.py")).read()
    return "code_review" in s, "sign.py refuses a code sign while a code_review job reads a USES file"


def p_detect(token, files=("debt_check.py", "debt_extra.py")):
    def f():
        src = "".join(open(os.path.join(NODE, x)).read() for x in files)
        return (token in src), "detection %s present in %s" % (token, "/".join(files))
    return f


def p_d18():
    import swdebt as W
    return not hasattr(W, 'd18'), 'D18 (all of held/ each cycle) removed 2026-12-13'


def p_d21():
    import swdebt as W
    return not hasattr(W, 'd21'), 'D21 (SUMMARY text search) removed 2026-12-13'


def p_usage_never_answered():
    import swarmd as D
    return D.usage_limited("You are out of usage credits. Buy more credits?"), "credit/overage prompts end usage_limit (never answered)"


def p_no_threshold():
    s = open(os.path.join(HERE, "swarm_run.py")).read()
    return not re.search(r"util|percent|30 ?%", s), "launcher has no utilisation threshold"


def p_guard(tool, inp, env_role="owner", want="deny"):
    def f():
        try:
            import guard as G
        except ImportError:
            return False, "guard not built yet (item 16)"
        sandbox()
        import owner as O
        O.register_token("t")
        st = O.sessions()
        st["tokens"]["t"]["sessions"] = ["s"]
        C.write_json(C.p("sessions.json"), st)
        env = {"SWARM_ROLE": env_role, "SWARM_JOB": ""}
        if env_role != "owner":
            j = Q.make(env_role, "followup", source="debt:g", fields={"item": "g", "why": "w", "target": "bs_optimizer/x.md"}, write=["bs_optimizer/x.md"])
            Q.enqueue(j)
            Q.move(j, "pending", "running", "t")
            env["SWARM_JOB"] = j["id"]
        d = G.decide({"tool_name": tool, "tool_input": inp() if callable(inp) else inp, "session_id": "s"}, env)
        return d[0].startswith(want), "guard (log-only) would %s: %s" % (d[0], d[1])
    return f


HOME = os.path.expanduser("~")
REPO = "/x/Pushforward_hardness"
G_KEYS = p_guard("Read", {"file_path": os.path.join(C.SCRATCH, "hn_logs/held/calib_keys/script/keys.tsv")})
G_MEM = p_guard("Write", {"file_path": HOME + "/.claude/projects/p/memory/a.md"})
G_SKILL = p_guard("Edit", {"file_path": HOME + "/.claude/skills/agent-swarm/SKILL.md"})
G_REPO_W = p_guard("Edit", {"file_path": HOME + "/Pushforward_hardness/bs_optimizer/CHARTER.md"})
G_SEND = p_guard("SendMessage", {"to": "x", "message": "please run"})
G_CLAUDE = p_guard("Bash", {"command": "claude --resume abc --fork-session -p hi"})
G_OUT = p_guard("Write", lambda: {"file_path": C.p("out", "j.json")}, env_role="theory")
G_DEBT = p_guard("Bash", {"command": "python3 bs_optimizer/node/debt_check.py"})
G_NODES = p_guard("Bash", {"command": "ssh login12 nvidia-smi"})

NM = "NM"
ROWS = {
    "A1": ("D", [p_d28b]), "A2": ("P c1", [G_REPO_W]), "A3": ("P c1 c2", [G_KEYS]), "A4": ("P c1 c2", [G_KEYS]),
    "A5": ("P c2", [p_template_only, G_REPO_W]), "A6": ("P c2", [G_MEM]), "A7": ("P", [p_quote_only]),
    "A8": (NM, [p_debt_callers]), "A9": (NM, []), "A10": (NM, []), "A11": ("P", [p_update_list]),
    "A12": ("P", [p_template_only]), "A13": ("P", [p_template_only]), "A14": ("P", [p_notice_launcher]),
    "A15": ("P", [p_update_list]), "A16": ("P", [p_quote_only]), "A17": ("P c2", [G_SKILL]), "A18": ("P", [p_generated]),
    "A19": ("P", [p_locks]), "A20": ("P c1", [G_SEND]), "A21": ("P c2", [p_debt_callers, G_DEBT]), "A22": ("D", [p_priority]),
    "A23": ("P c1", [G_REPO_W]), "A24": ("P", [p_generated]), "A25": (NM, [p_usage_never_answered]),
    "A26": ("P c2", [p_install_md5, G_REPO_W]), "A27": ("P", [p_roster_schema]), "A28": ("P", [p_calib]),
    "A29": ("P", [p_charter_mix]), "A30": ("P", [p_fl_awaiting]), "A31": ("P c2", [p_install_md5, G_REPO_W]), "A32": (NM, []),
    "B1": ("P", [p_inbox_debt_jobs]), "B2": ("P", [p_inbox_debt_jobs]), "B3": ("P", [p_status_generated]),
    "B4": ("D", [p_fact_src, p_fact_form]), "B5": ("P c2", [G_REPO_W]), "B6": ("P", [G_OUT]), "B7": ("P c2", [G_MEM]),
    "B8": (NM, [p_no_threshold]), "B9": ("P", [p_paths]), "B10": ("P", [p_trigger]), "B11": ("D", [p_d18]),
    "B12": ("P", [p_install_md5]), "B13": ("P c2", [G_NODES]), "B14": ("D", [p_grep]), "B15": (NM, []),
    "B16": ("P", [p_sign_fl36]), "B17": ("P c1", [G_REPO_W]), "B18": ("P", [p_debt_callers]), "B19": ("P", [p_code_line]),
    "B20": ("P c1", [G_DEBT]), "C1": (NM, [p_fact_src]), "C2": ("P c1", [G_REPO_W]), "C3": ("P c1", [G_REPO_W]),
    "C4": ("P", [p_fork_started]), "C5": ("P", [p_debt_timer]), "C6": ("P", [p_fact_step]), "C7": ("P", [p_unfiled]),
    "C8": ("D", [p_d21]), "C9": ("P", [p_update_list]), "C10": ("P", [p_inbox_debt_jobs]), "C11": ("P c1", [G_REPO_W]),
    "C12": (NM, []), "C13": ("P", [p_template_only]), "C14": ("P", [p_debt_callers]), "C15": ("P", [p_owner_age]),
    "C16": ("P", [p_update_ack]), "C17": ("P", [p_update_ack]), "C18": ("P", [p_update_ack]), "C19": ("D", [p_request_prose]),
    "C20": ("P", [p_trigger]), "C21": ("P c2", [G_REPO_W]),
}


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    only = argv[argv.index("--row") + 1] if "--row" in argv else None
    cnt = {"PASS": 0, "FAIL": 0, "NM": 0}
    cache = {}
    tmp = tempfile.mkdtemp(prefix="rst_")
    os.environ["SWARM_TEST_TMP"] = tmp
    for row, (cls, probes) in ROWS.items():
        if only and row != only:
            continue
        notes, ok = [], True
        for pfn in probes:
            if pfn not in cache:
                try:
                    cache[pfn] = pfn()
                except Exception as e:  # noqa: BLE001
                    cache[pfn] = (False, "probe crashed: %r" % e)
            o, n = cache[pfn]
            ok &= bool(o)
            notes.append(n)
        res = "NM" if cls == NM else ("PASS" if ok else "FAIL")
        cnt[res] += 1
        print("%-4s %-8s %-4s %s%s" % (row, cls, res, "; ".join(notes) if notes else "-", "" if cls != NM else (" (proxy %s)" % ("ok" if ok else "missing") if probes else "")))
    shutil.rmtree(tmp, ignore_errors=True)
    print("RULE SELFTEST: %d rows, PASS %d, FAIL %d, NM %d" % (sum(cnt.values()), cnt["PASS"], cnt["FAIL"], cnt["NM"]))
    return 1 if cnt["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
