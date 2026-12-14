#!/usr/bin/env python3
"""Run launcher (SPEC_r3 §2g; r2 §2g; r1 §2g).  Only the dispatcher calls it (scripted kind run_launch).

The gate path is unchanged: node/login_run.sh (gate_check.py --cmdstr on the committed RUN line, the lane's
check_repro, runq with its lane lock, after_run.sh at any exit).  This file adds only the node choice, the class, the
notice and the record.
  GPU node   SW/gpu_node names the swarm's ONE login GPU node (any login node; owner 2026-12-07: "I dont actually want you
             to never use login05, I just want you to pick a close to empty (or empty) node").  Every GPU run goes there (QN8 default:
             short runs too).  A run launches beside other jobs when the node's free GPU memory >= the contract's
             stated memory (nvidia-smi over ssh, 20 s timeout; unreachable -> skipped, logged, waits).  It waits when
             it does not fit.  QN8 (b), owner 2026-12-07 ("if the current login gpu is too busy you have the freedom
             to switch to an empty one"; CHARTER appendix 2026-11-29 "if the current login node gets too full, you can
             change to an emptier one. Just don't have code running on multiple login nodes"): when a BIG run (stated
             time > 5 min) does not fit, the node moves to the candidate with the most free GPU memory where it fits
             (SW/gpu_candidates, default login01-06; no node excluded by name; never a sweep of all login nodes), but
             only when no swarm run launched on the old node is still live (no done.txt line yet), so one GPU node is in
             use at a time.  The move is written to SW/gpu_node ('<node> # moved from <old> ...') and SW/gpu_node.log,
             with an owner-queue line 'GPU NODE MOVED <old> -> <new>: <free MiB> ...'.  Otherwise the run waits and,
             after GPU_FULL_WAIT_MIN (30), 'GPU NODE FULL <node> <free MiB>' is posted.  Short runs (<= 5 min) never move
             the node; QN8 (a), owner 2026-12-07: a short run that does not fit on the GPU node runs on the candidate
             where it fits (the emptiest), SW/gpu_node unchanged, owner line 'SHORT RUN
             ON <node>: GPU node <x> full'.  The owner may also set it: `swarm gpu-node <node> --prompt n`.
  classes    (a) a signed login-GPU run of <= 60 min, or a CPU run: notice only, under timeout 1.5 x stated time.
             (b) Slurm, an allocation, or > 60 min: owner-queue 'YES NEEDED'; waits for a bound `swarm answer` yes.
  notice     owner queue 'NOTICED <label> <node> <est>' before launch, plus common.notify() for GPU runs (QN3 default:
             queue line + notification; the notification needs SW/notify.json enabled, off by default: no push channel).
  record     SW/runs/<label>.json.
Choosing a node (a move, or a short run off a full GPU node): the emptiest candidate where the run fits: most free
GPU memory, lower GPU utilisation as the tie-break.
Job fields: gate, label, lane, minutes, mem_mib, where (gpu|cpu|slurm).
Test hooks: SWARM_NVSMI (command printing free MiB; gets the node as $1), SWARM_SSH (replaces ssh), SWARM_LOGIN_RUN.
Usage: swarm_run.py --help | --selftest
"""
import os
import re
import shlex
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402


def gpu_node():
    try:
        w = open(C.p("gpu_node")).read().split()
    except OSError:
        return None
    return w[0] if w else None


DEFAULT_CANDIDATES = ["login01", "login02", "login03", "login04", "login05", "login06"]


def candidates():
    c = C.read_json(C.p("gpu_candidates"), None)
    return [x for x in (c if isinstance(c, list) else DEFAULT_CANDIDATES) if x.startswith("login")]


def live_runs_on(node):
    """Labels launched by the swarm on `node` with no done.txt line yet (still running)."""
    done = ""
    try:
        done = open(os.path.join(os.environ.get("DEBT_NODE") or os.path.join(C.SCRATCH, "hn_logs/node"), "done.txt")).read()
    except OSError:
        pass
    out = []
    for fn in os.listdir(C.p("runs")) if os.path.isdir(C.p("runs")) else []:
        if not fn.endswith(".json") or fn.startswith("nodes"):
            continue
        r = C.read_json(C.p("runs", fn), {}) or {}
        lab = fn[:-5]
        if r.get("launched") and r.get("node") == node and not re.search(r"^%s exit=" % re.escape(lab), done, re.M):
            out.append(lab)
    return out


def move_node(old, need, label):
    """Move to the emptiest candidate where `need` MiB fits; only if the old node is idle."""
    if live_runs_on(old):
        return None, "old node %s still runs %s" % (old, ",".join(live_runs_on(old)))
    best = emptiest(need, exclude=(old,))
    if not best:
        return None, "no candidate node fits %d MiB" % need
    n, fm, _util = best
    why = "run %s needs %d MiB, %s too full" % (label, need, old)
    with open(C.p("gpu_node"), "w") as f:
        f.write("%s # moved from %s at %s: %s\n" % (n, old, C.iso(), why))
    C.append_jsonl(C.p("gpu_node.log"), {"time": C.now(), "from": old, "to": n, "free_mib": fm, "why": why, "by": "swarm_run (QN8 b)"})
    C.owner_item("gpu_moved", "GPU NODE MOVED %s -> %s: %d MiB free (%s)" % (old, n, fm, why), "moved:%s:%s:%s" % (old, n, label))
    return n, why


def node_state(node):
    """(free MiB, GPU utilisation %) of the node's emptiest GPU, or None if unreachable."""
    cmd = os.environ.get("SWARM_NVSMI")
    argv = [cmd, node] if cmd else [os.environ.get("SWARM_SSH", "ssh"), "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", node,
                                    "nvidia-smi --query-gpu=memory.free,utilization.gpu --format=csv,noheader,nounits"]
    try:
        r = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
    except (subprocess.TimeoutExpired, OSError):
        return None
    if r.returncode:
        return None
    best = None
    for line in r.stdout.decode().split("\n"):
        f = [x.strip() for x in line.split(",") if x.strip()]
        if not f or not f[0].isdigit():
            continue
        st = (int(f[0]), int(f[1]) if len(f) > 1 and f[1].isdigit() else 0)
        if best is None or (st[0], -st[1]) > (best[0], -best[1]):
            best = st
    return best


def free_mib(node):
    st = node_state(node)
    return st[0] if st else None


def emptiest(need, exclude=()):
    """The candidate where `need` MiB fits with the most free GPU memory, lower utilisation breaking ties."""
    best = None
    for n in candidates():
        if n in exclude:
            continue
        st = node_state(n)
        if st and st[0] >= need and (best is None or (st[0], -st[1]) > (best[1], -best[2])):
            best = (n, st[0], st[1])
    return best


def has_yes(label):
    return any(y.get("ref") == "run:%s" % label for y in C.read_jsonl(C.p("owner", "yes.jsonl")))


def launch_cmd(f, node):
    # 2026-12-13: swarm tasks run through run_task.py (the gate by task fields); login_run.sh read the note's RUN line
    lr = os.environ.get("SWARM_LOGIN_RUN")
    tmo = int(float(f["minutes"]) * 60 * 1.5)
    if lr:
        inner = "timeout %d bash %s %s %s %s" % (tmo, shlex.quote(lr), shlex.quote(f["gate"]), shlex.quote(f["label"]), shlex.quote(str(f["lane"])))
    else:   # the limit covers the command only, not the wait for the lane lock (2026-12-14: d4u2_split killed while queued)
        inner = "SWARM_RUN_LIMIT_S=%d python3 %s %s %s" % (tmo, shlex.quote(os.path.join(C.bso(), "node/swarm/run_task.py")), shlex.quote(f["gate"]), shlex.quote(f["label"]))
    wrapped = "setsid nohup bash -lc %s > /dev/null 2>&1 < /dev/null & echo $!" % shlex.quote(inner)   # own session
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
        if not node or not node.startswith("login"):
            C.owner_item("gpu_node_unset", "GPU NODE UNSET or invalid (%r): set it with swarm gpu-node <node> --prompt n" % node, "gpu_node")
            return "wait", "no valid SW/gpu_node"
        fm = free_mib(node)
        if fm is None:
            C.append_jsonl(C.p("runs", "nodes.log.jsonl"), {"time": C.now(), "node": node, "state": "unreachable"})
            return "wait", "GPU node %s unreachable (skipped, logged)" % node
        if fm < int(f["mem_mib"]) and mins > C.limits()["BIG_RUN_MIN"]:
            moved, why = move_node(node, int(f["mem_mib"]), label)
            if moved:
                node, fm = moved, free_mib(moved) or 0
        if fm < int(f["mem_mib"]) and mins <= C.limits()["BIG_RUN_MIN"]:
            # QN8 (a), owner 2026-12-07: "yes, it can use another node, but only if the currently login node gpu is
            # full."  A short run that does not fit on the GPU node runs on the candidate with the most free GPU memory
            # where it fits (the emptiest); SW/gpu_node does not change.
            other = emptiest(int(f["mem_mib"]), exclude=(node,))
            other = other[:2] if other else None
            if other:
                C.owner_item("short_elsewhere", "SHORT RUN ON %s: GPU node %s full (%d MiB free, run %s needs %s MiB, %.0f min)"
                             % (other[0], node, fm, label, f["mem_mib"], mins), "short:%s" % label)
                rec["placed"] = "short_elsewhere"
                rec["gpu_node_at_launch"] = node
                node, fm = other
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
