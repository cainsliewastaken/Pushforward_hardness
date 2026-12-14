import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
t = _env.fresh()
import common as C, jobq as Q, swarmd as D, swarm_run as SR
T = _env.Tally("swarm_run")
C.ensure_dirs(); D.load_scripts()
os.makedirs(C.p("runs"), exist_ok=True)
nv = os.path.join(t, "nvsmi.sh"); open(nv, "w").write('#!/bin/bash\ncase $1 in login12) echo 30000; echo 12000;; login20) echo 2000;; login21) echo 50000, 40;; login22) echo 45000;; login05) echo 99999;; login23) echo 50000, 5;; *) exit 255;; esac\n'); os.chmod(nv, 0o755)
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
Q.move(r[2], "pending", "failed", "t", result={"state": "x"})
# fits on the GPU node -> notice then launch there with timeout 1.5x
open(C.p("gpu_node"), "w").write("login12\n")
j = job("r_fit", 20, 25000); r = run(j)
T.ok(r[1] == "done" and "D4 r_fit 1" in launched() and "login12" in open(os.path.join(t, "ssh_nodes")).read(), "fits: launched on the GPU node via login_run.sh")
T.ok(any("NOTICED r_fit login12 20 min" in i["text"] for i in items("noticed")), "notice before launch")
T.ok(C.read_json(C.p("runs", "r_fit.json"))["class"] == "a", "run record written")
T.ok("timeout 1800" in " ".join(SR.launch_cmd({"minutes": "20", "gate": "D4", "label": "x", "lane": "1"}, "login12")), "timeout = 1.5 x stated time")
_lr = os.environ.pop("SWARM_LOGIN_RUN", None)
_c = " ".join(SR.launch_cmd({"minutes": "20", "gate": "D4", "label": "x", "lane": "1"}, "login12"))
T.ok(_c.lstrip().split(" -c ", 1)[-1].lstrip("'\"").startswith("setsid nohup") or "setsid nohup" in _c, "launch: the run gets its own session (a dispatcher restart cannot hang it up)")
T.ok("SWARM_RUN_LIMIT_S=1800" in _c and "timeout 1800" not in _c, "run_task path: limit passed to run_task, no outer timeout over the lock wait")
if _lr is not None:
    os.environ["SWARM_LOGIN_RUN"] = _lr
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
T.ok(open(C.p("gpu_node")).read().strip() == "login12", "no candidate fits (default candidates unreachable): node stays")
Q.move(Q.find(j["id"])[2], "pending", "failed", "t", result={"state": "x"})
# QN8 (b): a big run that does not fit moves the node, but only when no swarm run is live on the old node
os.environ["DEBT_NODE"] = os.path.join(t, "node"); os.makedirs(os.environ["DEBT_NODE"], exist_ok=True)
C.write_json(C.p("gpu_candidates"), ["login20", "login21", "login22"])
jm = job("r_move", 30, 40000); r = run(jm)
T.ok(r[1] == "pending" and open(C.p("gpu_node")).read().split()[0] == "login12" and not [i for i in items("gpu_moved")], "no move while r_fit is still live on login12")
with open(os.path.join(os.environ["DEBT_NODE"], "done.txt"), "w") as fh:
    for lab in ("r_fit", "r_fit2", "r_fit3"):
        fh.write("%s exit=0 a b host=login12\n" % lab)
js = job("r_short", 3, 40000); r = run(js)
T.ok(r[1] == "done" and open(C.p("gpu_node")).read().split()[0] == "login12", "a short run never moves the node (it runs elsewhere, QN8 a)")
r = run(jm)
gn = open(C.p("gpu_node")).read()
T.ok(r[1] == "done" and gn.split()[0] == "login21" and "moved from login12" in gn, "big run that does not fit: node moved to the candidate with most free memory (%s)" % gn.split()[0])
T.ok(SR.emptiest(40000)[0] == "login21", "emptiest = most free GPU memory")
C.write_json(C.p("gpu_candidates"), ["login20", "login21", "login22", "login23"])
T.ok(SR.emptiest(40000)[0] == "login23", "equal free memory: lower utilisation wins (login23 5% over login21 40%)")
C.write_json(C.p("gpu_candidates"), ["login05", "login20", "login21", "login22"])
T.ok(SR.emptiest(40000)[0] == "login05", "picks the emptiest node, login05 included when it is the emptiest")
C.write_json(C.p("gpu_candidates"), ["login20", "login21", "login22"])
mv = items("gpu_moved")
T.ok(len(mv) == 1 and mv[0]["text"].startswith("GPU NODE MOVED login12 -> login21: 50000 MiB"), "one owner line for the move")
T.ok(C.read_jsonl(C.p("gpu_node.log"))[-1]["to"] == "login21", "move recorded in gpu_node.log")
T.ok(SR.gpu_node() == "login21", "gpu_node() reads the first token")
# QN8 (a): short runs stay on the GPU node when they fit; when it is full they run elsewhere, gpu_node unchanged
open(C.p("gpu_node"), "w").write("login12\n")
j1 = job("r_sfit", 3, 20000); r = run(j1)
T.ok(r[1] == "done" and C.read_json(C.p("runs", "r_sfit.json"))["node"] == "login12" and not [i for i in items("short_elsewhere") if "r_sfit" in i["text"]], "short run that fits stays on the GPU node")
j2 = job("r_sfull", 3, 40000); r = run(j2)
rec = C.read_json(C.p("runs", "r_sfull.json"))
T.ok(r[1] == "done" and rec["node"] == "login21" and rec["placed"] == "short_elsewhere" and open(C.p("gpu_node")).read().split()[0] == "login12", "GPU node full: short run on login21, gpu_node unchanged (%s)" % rec["node"])
sl = [i for i in items("short_elsewhere") if "r_sfull" in i["text"]]
T.ok(len(sl) == 1 and sl[0]["text"].startswith("SHORT RUN ON login21: GPU node login12 full"), "one owner line for the short run")
T.ok(rec["node"] == SR.emptiest(40000, exclude=("login12",))[0], "short run goes to the emptiest node where it fits")
os.unlink(C.p("gpu_candidates"))
open(C.p("gpu_node"), "w").write("login12\n")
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
