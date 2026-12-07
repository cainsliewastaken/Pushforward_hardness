import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
import common as C, jobq as Q, swarmd as D, swarm_run as SR
T = _env.Tally("swarm_run")
C.ensure_dirs(); D.load_scripts()
os.makedirs(C.p("runs"), exist_ok=True)
nv = os.path.join(t, "nvsmi.sh"); open(nv, "w").write('#!/bin/bash\ncase $1 in login12) echo 30000; echo 12000;; login20) echo 2000;; *) exit 255;; esac\n'); os.chmod(nv, 0o755)
ssh = os.path.join(t, "ssh.sh"); open(ssh, "w").write('#!/bin/bash\nwhile [[ $1 == -o ]]; do shift 2; done\necho "$1" >> %s/ssh_nodes; shift; bash -c "$*"\n' % t); os.chmod(ssh, 0o755)
lr = os.path.join(t, "login_run.sh"); open(lr, "w").write('#!/bin/bash\necho "$@ $CUDA_VISIBLE_DEVICES" >> %s/launched\n' % t); os.chmod(lr, 0o755)
os.environ.update(SWARM_NVSMI=nv, SWARM_SSH=ssh, SWARM_LOGIN_RUN=lr)


def job(label, minutes, mem, where="gpu"):
    j = Q.make("coordinator", "run_launch", task="D4", source="tasks:D4", fields={"item": label, "gate": "D4", "label": label, "lane": "1",
               "minutes": str(minutes), "mem_mib": str(mem), "where": where}, write=[])
    assert Q.enqueue(j)[0]
    return j


def run(j):
    D.run_script(Q.find(j["id"])[2])
    return Q.find(j["id"])


def launched():
    p = os.path.join(t, "launched")
    time.sleep(0.5)
    return open(p).read() if os.path.exists(p) else ""


def items(kind):
    return [i for i in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if i["kind"] == kind]


# no GPU node set -> wait + owner item
j = job("r_nonode", 10, 1000); r = run(j)
T.ok(r[1] == "pending" and r[2]["not_before"] > C.now() and items("gpu_node_unset"), "GPU node unset: waits, owner item")
open(C.p("gpu_node"), "w").write("login05\n"); Q.move(r[2], "pending", "failed", "t", result={"state": "x"})
j = job("r_l05", 10, 1000); r = run(j)
T.ok(r[1] == "pending" and not launched(), "login05 as GPU node refused")
Q.move(r[2], "pending", "failed", "t", result={"state": "x"})
# fits on the GPU node -> notice then launch there with timeout 1.5x
open(C.p("gpu_node"), "w").write("login12\n")
j = job("r_fit", 20, 25000); r = run(j)
T.ok(r[1] == "done" and "D4 r_fit 1" in launched() and "login12" in open(os.path.join(t, "ssh_nodes")).read(), "fits: launched on the GPU node via login_run.sh")
T.ok(any("NOTICED r_fit login12 20 min" in i["text"] for i in items("noticed")), "notice before launch")
T.ok(C.read_json(C.p("runs", "r_fit.json"))["class"] == "a", "run record written")
T.ok("timeout 1800" in " ".join(SR.launch_cmd({"minutes": "20", "gate": "D4", "label": "x", "lane": "1"}, "login12")), "timeout = 1.5 x stated time")
T.ok(not os.path.exists(C.p("notify.log.jsonl")), "notification off by default (no SW/notify.json)")
nt = os.path.join(t, "notify.sh"); open(nt, "w").write('#!/bin/bash\necho "$@" >> %s/notified\n' % t); os.chmod(nt, 0o755)
C.write_json(C.p("notify.json"), {"enabled": True, "command": [nt]})
j = job("r_fit2", 10, 1000); r = run(j)
T.ok(r[1] == "done" and "swarm GPU run r_fit2 on login12" in open(os.path.join(t, "notified")).read(), "notification sent before a GPU run when enabled")
C.write_json(C.p("notify.json"), {"enabled": True, "command": ["/nonexistent/notify"]})
j = job("r_fit3", 10, 1000); r = run(j)
T.ok(r[1] == "done" and "notification failed" in open(C.p("alarms.log")).read(), "a failed notification alarms and does not block the run")
os.unlink(C.p("notify.json"))
# does not fit -> waits; after 30 min GPU NODE FULL; never moves the node
j = job("r_big", 30, 40000); r = run(j)
T.ok(r[1] == "pending" and "r_big" not in launched(), "does not fit: waits")
os.environ["SWARM_NOW"] = str(time.time() + 31 * 60); Q.move(r[2], "pending", "pending", "x") if False else None
r = run(j); os.environ.pop("SWARM_NOW")
T.ok(any("GPU NODE FULL login12 30000 MiB" in i["text"] for i in items("gpu_full")), "GPU NODE FULL after 30 min")
T.ok(open(C.p("gpu_node")).read().strip() == "login12", "code never moves the node")
Q.move(Q.find(j["id"])[2], "pending", "failed", "t", result={"state": "x"})
# unreachable node -> skipped, logged, waits
open(C.p("gpu_node"), "w").write("login99\n")
j = job("r_unr", 5, 100); r = run(j)
T.ok(r[1] == "pending" and "unreachable" in open(C.p("runs", "nodes.log.jsonl")).read(), "unreachable node: logged, waits")
Q.move(r[2], "pending", "failed", "t", result={"state": "x"}); open(C.p("gpu_node"), "w").write("login12\n")
# class (b): > 60 min needs a bound yes
j = job("r_long", 90, 100); r = run(j)
T.ok(r[1] == "pending" and any("YES NEEDED run r_long" in i["text"] for i in items("yes_needed")) and "r_long" not in launched(), "class (b) without a yes waits")
C.append_jsonl(C.p("owner", "yes.jsonl"), {"item": 1, "ref": "run:r_long", "prompt": 3, "text": "yes"})
r = run(j)
T.ok(r[1] == "done" and "r_long" in launched(), "class (b) with a recorded (bound) yes launches")
# slurm: never submitted by code
C.append_jsonl(C.p("owner", "yes.jsonl"), {"item": 2, "ref": "run:r_slurm", "prompt": 4, "text": "yes"})
j = job("r_slurm", 30, 100, "slurm"); r = run(j)
T.ok(r[1] in ("pending", "failed") and "r_slurm" not in launched(), "Slurm is never submitted by code")
# CPU run: notice only, local
j = job("r_cpu", 3, 0, "cpu"); r = run(j)
T.ok(r[1] == "done" and "r_cpu" in launched() and any("NOTICED r_cpu cpu-local" in i["text"] for i in items("noticed")), "CPU run: notice, launched locally")
# missing stated time -> error
j = Q.make("coordinator", "run_launch", task="D4", source="tasks:D4", fields={"item": "r_x", "gate": "D4", "label": "r_x", "lane": "1"}, write=[]); Q.enqueue(j)
D.run_script(Q.find(j["id"])[2]); T.ok(Q.find(j["id"])[2]["attempts"] == 1, "run_launch without stated time/memory is an error")
# PAUSE: no run launches
for jj in Q.jobs(None, "pending"):
    Q.move(jj, "pending", "failed", "t", result={"state": "x"})
C.write_json(C.p("PAUSE"), {"time": 1}); j = job("r_paused", 5, 100)
T.ok(not [x for x, _ in D.runnable(Q.jobs(None, "pending")) if x["id"] == j["id"]], "PAUSE: no run launch")
sys.exit(T.done())
