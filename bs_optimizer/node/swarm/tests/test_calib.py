import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
import test_swarmd_setup as TS
T = _env.Tally("calib")
C, Q, D = TS.C, TS.Q, TS.D
import calib as CB
D.load_scripts()
g = os.path.join(os.path.dirname(os.environ["SWARM_SW"]), "grader.sh")
open(g, "w").write('#!/bin/bash\n# fake grader: PASS if the relay mentions PC1 BLOCK\ngrep -q "PC1 BLOCK" "$1" && { echo PASS; exit 0; }; echo "FAIL PC1 MISS"; exit 1\n'); os.chmod(g, 0o755)
os.environ["SWARM_GRADER"] = g
# keys are never readable by a fork job
bad = Q.make("knowledge", "calib_answer", source="calib_req:knowledge", fields={"cases": "PC1", "cases_file": "x"}, read=["held/calib_keys/script/keys.tsv"])
T.ok("calib_keys" in (Q.check(bad) or ""), "calib_answer may not read keys")
T.ok(Q.check(Q.make("knowledge", "fact", source="debt:x", fields={"item": "i", "target": "t"}, read=["bs_optimizer/audit_calibration/CASES.md"])), "other kinds may not read audit_calibration")
# request: knowledge waits until PASS
TS.plan([{"match": "calibration. Answer", "result": "PC1 BLOCK L8 R-H0p\nPC2 PASS"}, {"match": "Housekeeping k1", "write": {"bs_optimizer/knowledge/k1.md": "x\n"}}])
a, gid = CB.request("knowledge", "PC1,PC2", "bs_optimizer/audit_calibration/CASES_blind.md")
T.ok(D.expert_of("knowledge")[1] is False, "expert marked uncalibrated")
k1 = Q.make("knowledge", "housekeeping", source="tasks:x", fields={"item": "k1", "target": "bs_optimizer/knowledge/k1.md"}, write=["bs_optimizer/knowledge/k1.md"]); Q.enqueue(k1)
D.cycle(0)
T.ok(Q.find(k1["id"])[1] == "pending" and Q.find(a)[1] in ("running", "done"), "role's jobs wait; calib_answer runs")
TS.run_until_idle()
T.ok(Q.find(gid)[1] == "done" and D.expert_of("knowledge")[1] is True, "grade PASS -> calibrated")
T.ok(C.read_jsonl(C.p("calib", "results.jsonl"))[-1]["verdict"] == "PASS", "result recorded")
TS.run_until_idle()
T.ok(Q.find(k1["id"])[1] == "done", "role's jobs run after PASS")
calls = [json.loads(l) for l in open(os.environ["FAKE_PLAN"] + ".calls")]
T.ok(not any("grade" in " ".join(c["argv"]) for c in calls), "grading is never forked")
# FAIL: owner item, role keeps waiting
TS.plan([{"match": "calibration. Answer", "result": "PC1 PASS"}])
a2, g2 = CB.request("knowledge", "PC1", "bs_optimizer/audit_calibration/CASES_blind.md")
TS.run_until_idle()
T.ok(D.expert_of("knowledge")[1] is False and any("CALIB FAIL role knowledge" in i["text"] for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))), "FAIL -> owner item, still uncalibrated")
# CTX_LIMIT
json.dump({"CTX_LIMIT": 1000}, open(C.p("limits.json"), "w"))
C.append_jsonl(C.p("expert_size.jsonl"), {"role": "theory", "expert": "e", "tokens": 5000, "head": "h"})
T.ok(CB.ctx_check() == ["theory"], "context over CTX_LIMIT -> recalibration item")
os.unlink(C.p("limits.json"))
# the real grader is callable (keys outside the repo); UNCHECKED keys are its own refusal
real = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs/held/calib_keys/script/grade_calib.py")
if os.path.exists(real):
    rp = os.path.join(os.path.dirname(os.environ["SWARM_SW"]), "r.relay"); open(rp, "w").write("PC1 PASS\n")
    r = subprocess.run([sys.executable, "-I", real, rp, "--role", "theory", "--cases", "PC1"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    T.ok(r.returncode in (0, 1, 2) and r.stdout, "real grade_calib.py runs (exit %d)" % r.returncode)
sys.exit(T.done())
