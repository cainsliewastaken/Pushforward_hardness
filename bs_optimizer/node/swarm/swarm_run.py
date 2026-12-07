#!/usr/bin/env python3
"""Run launcher (SPEC_r3 §2g; r2 §2g; r1 §2g).  Only the dispatcher calls it (scripted kind run_launch).

The gate path is unchanged: node/login_run.sh (gate_check.py --cmdstr on the committed RUN line, the lane's
check_repro, runq with its lane lock, after_run.sh at any exit).  This file adds only the node choice, the class, the
notice and the record.
  GPU node   SW/gpu_node names the swarm's ONE login GPU node, never login05.  Every GPU run goes there (QN8 default:
             short runs too).  A run launches beside other jobs when the node's free GPU memory >= the contract's
             stated memory (nvidia-smi over ssh, 20 s timeout; unreachable -> skipped, logged, waits).  It waits when
             it does not fit; after GPU_FULL_WAIT_MIN (30) it posts 'GPU NODE FULL <node> <free MiB>' and keeps
             waiting.  Code never moves the node (QN8); the owner may: `swarm gpu-node <node> --prompt n`.
  classes    (a) a signed login-GPU run of <= 60 min, or a CPU run: notice only, under timeout 1.5 x stated time.
             (b) Slurm, an allocation, or > 60 min: owner-queue 'YES NEEDED'; waits for a bound `swarm answer` yes.
  notice     owner queue 'NOTICED <label> <node> <est>' before launch, plus common.notify() for GPU runs (QN3 default:
             queue line + notification; the notification needs SW/notify.json enabled, off by default: no push channel).
  record     SW/runs/<label>.json.
Job fields: gate, label, lane, minutes, mem_mib, where (gpu|cpu|slurm).
Test hooks: SWARM_NVSMI (command printing free MiB; gets the node as $1), SWARM_SSH (replaces ssh), SWARM_LOGIN_RUN.
Usage: swarm_run.py --help | --selftest
"""
import os
import shlex
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402


def gpu_node():
    try:
        n = open(C.p("gpu_node")).read().strip()
    except OSError:
        return None
    return n or None


def free_mib(node):
    """Free GPU memory (MiB, max over the node's GPUs) or None if unreachable."""
    cmd = os.environ.get("SWARM_NVSMI")
    argv = [cmd, node] if cmd else [os.environ.get("SWARM_SSH", "ssh"), "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", node,
                                    "nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits"]
    try:
        r = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    except (subprocess.TimeoutExpired, OSError):
        return None
    if r.returncode:
        return None
    vals = [int(x) for x in r.stdout.decode().split() if x.strip().isdigit()]
    return max(vals) if vals else None


def has_yes(label):
    return any(y.get("ref") == "run:%s" % label for y in C.read_jsonl(C.p("owner", "yes.jsonl")))


def launch_cmd(f, node):
    lr = os.environ.get("SWARM_LOGIN_RUN") or os.path.join(C.bso(), "node/login_run.sh")
    tmo = int(float(f["minutes"]) * 60 * 1.5)
    inner = "timeout %d bash %s %s %s %s" % (tmo, shlex.quote(lr), shlex.quote(f["gate"]), shlex.quote(f["label"]), shlex.quote(str(f["lane"])))
    wrapped = "nohup bash -lc %s > /dev/null 2>&1 & echo $!" % shlex.quote(inner)
    if node is None:
        return ["bash", "-c", wrapped]
    return [os.environ.get("SWARM_SSH", "ssh"), "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", node, wrapped]


def script_job(job):
    """Returns (state, message): ok (launched), wait (requeued), error."""
    f = job["fields"]
    for k in ("gate", "label", "lane", "minutes", "mem_mib", "where"):
        if k not in f:
            return "error", "run_launch job lacks %s (contract must state time and memory)" % k
    label, mins = f["label"], float(f["minutes"])
    rec_p = C.p("runs", label + ".json")
    rec = C.read_json(rec_p, {}) or {}
    if rec.get("launched"):
        return "ok", "already launched"
    if f["where"] == "slurm" or mins > 60:
        if not has_yes(label):
            C.owner_item("yes_needed", "YES NEEDED run %s (%s, %.0f min): answer with swarm answer --prompt n" % (label, f["where"], mins), "run:%s" % label)
            return "wait", "class (b): waiting for the owner's bound yes"
        if f["where"] == "slurm":
            return "error", "Slurm submission is not automated: the owner said yes; submit by hand per ~/.claude/CLAUDE.md"
    node = None
    if f["where"] == "gpu":
        node = gpu_node()
        if not node or node == "login05" or not node.startswith("login"):
            C.owner_item("gpu_node_unset", "GPU NODE UNSET or invalid (%r): set it with swarm gpu-node <node> --prompt n" % node, "gpu_node")
            return "wait", "no valid SW/gpu_node"
        fm = free_mib(node)
        if fm is None:
            C.append_jsonl(C.p("runs", "nodes.log.jsonl"), {"time": C.now(), "node": node, "state": "unreachable"})
            return "wait", "GPU node %s unreachable (skipped, logged)" % node
        if fm < int(f["mem_mib"]):
            rec.setdefault("waiting_since", C.now())
            C.write_json(rec_p, rec)
            if C.now() - rec["waiting_since"] >= C.limits()["GPU_FULL_WAIT_MIN"] * 60:
                C.owner_item("gpu_full", "GPU NODE FULL %s %d MiB free (run %s needs %s MiB)" % (node, fm, label, f["mem_mib"]), "gpufull:%s" % label)
            return "wait", "does not fit on %s (%d < %s MiB)" % (node, fm, f["mem_mib"])
    C.owner_item("noticed", "NOTICED %s %s %.0f min" % (label, node or "cpu-local", mins), "notice:%s" % label)
    if f["where"] == "gpu":
        C.notify("swarm GPU run %s on %s, about %.0f min (task %s)" % (label, node, mins, f["gate"]))   # QN3; off by default
    r = subprocess.run(launch_cmd(f, node), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    if r.returncode:
        return "error", "launch failed: %s" % r.stderr.decode(errors="replace")[-200:]
    rec.update({"launched": C.now(), "node": node or C.host(), "pid": r.stdout.decode().strip().split("\n")[-1],
                "class": "b" if mins > 60 else "a", "job": job["id"], "minutes": mins, "mem_mib": f["mem_mib"]})
    C.write_json(rec_p, rec)
    try:
        import tasks as K
        t = K.load(f["gate"])
        if t and t["runs"].get(label) == "NOTICED":
            K.apply(t, {"ev": "running", "label": label})
            K.save(t)
    except Exception as e:  # noqa: BLE001
        C.alarm("swarm_run", "task event for %s: %r" % (label, e))
    return "ok", "launched %s on %s" % (label, rec["node"])


def register(d):
    d.SCRIPTS["run_launch"] = script_job


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "--selftest":
        sys.exit(subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_swarm_run.py")]))
    print("swarm_run.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
