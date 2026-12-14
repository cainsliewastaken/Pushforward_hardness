#!/usr/bin/env python3
"""Fake `claude` for dispatcher tests.  Plan: $FAKE_PLAN json list of {match, write, result, exit, stderr, raw, sleep,
reads, envdump, cost}.  The first rule whose `match` is a substring of the prompt applies."""
import json, os, sys, time
a = sys.argv[1:]
prompt = a[-1]
sid = a[a.index("--resume") + 1] if "--resume" in a else (a[a.index("--session-id") + 1] if "--session-id" in a else None)
plan = json.load(open(os.environ["FAKE_PLAN"]))
rule = next((r for r in plan if r.get("match", "") in prompt), {})
with open(os.environ["FAKE_PLAN"] + ".calls", "a") as f:
    f.write(json.dumps({"argv": a, "job": os.environ.get("SWARM_JOB"), "nocompact": os.environ.get("DISABLE_AUTO_COMPACT")}) + "\n")
if rule.get("hook") and os.environ.get("SWARM_JOB"):      # simulate a hook that saw the swarm env
    d = os.path.join(os.environ["SWARM_SW"], "guard_seen"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "job_" + os.environ["SWARM_JOB"]), "w").write("fake\n")
if rule.get("envdump"):
    json.dump({k: os.environ.get(k) for k in ("SWARM_JOB", "SWARM_ROLE", "CUDA_VISIBLE_DEVICES", "YDEV")}, open(rule["envdump"], "w"))
time.sleep(rule.get("sleep", 0))
for p, c in (rule.get("write") or {}).items():
    fp = p if p.startswith("/") else os.path.join(os.getcwd(), p)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(c)
if rule.get("reads") is not None and sid:
    d = os.path.join(os.environ["SWARM_PROJECTS"], "-repo")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, sid + ".jsonl"), "a") as f:
        f.write(json.dumps({"type": "user", "message": {"content": prompt}}) + "\n")
        f.write(json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read", "input": {"file_path": "/x/" + r}} for r in rule["reads"]],
                                                             "usage": {"input_tokens": 10, "cache_read_input_tokens": 50000}}}) + "\n")
if rule.get("stderr"):
    sys.stderr.write(rule["stderr"])
if "raw" in rule:
    sys.stdout.write(rule["raw"])
else:
    sys.stdout.write(json.dumps({"type": "result", "is_error": False, "result": rule.get("result", "ok"),
                                 "total_cost_usd": rule.get("cost", 0.5), "usage": {"input_tokens": 100, "output_tokens": 20}}))
sys.exit(rule.get("exit", 0))
