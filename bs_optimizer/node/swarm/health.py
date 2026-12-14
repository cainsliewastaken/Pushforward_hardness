#!/usr/bin/env python3
"""swarm health: what is stuck, for the coordinator chat's periodic sweep (owner 2026-12-14: "I don't want to have to keep
prompting you to fix/notice these sort of issues").  Read-only.  Prints one section per kind of problem, then
'HEALTH OK' or 'HEALTH: <n> problems'.  Fields only (job/task records, file times), no prose parsing."""
import glob
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

NOW = time.time()
OPEN_TASK = {"PROPOSED", "DRAFTED", "AUDITING", "AUDITED", "CONSOLIDATED", "SIGNED", "CODE", "CODE_PASS", "INSTALLED",
             "RUNNING"}


def jobs(state):
    out = []
    for f in glob.glob(C.p("queue", "*", state, "*.json")):
        try:
            out.append(json.load(open(f)))
        except (OSError, ValueError):
            pass
    return out


def main():
    probs = []
    hb = C.p("heartbeat")
    age = NOW - os.path.getmtime(hb) if os.path.exists(hb) else 1e9
    if age > 300:
        probs.append("DISPATCHER heartbeat %.0f s old" % age)
    if os.path.exists(C.p("PAUSE")):
        probs.append("PAUSED: %s" % open(C.p("PAUSE")).read().strip()[:200])
    held = jobs("held")
    for j in sorted(held, key=lambda j: j["id"]):
        r = j.get("result") or {}
        probs.append("HELD %s %s %s: %s | %s" % (j["role"], j.get("task"), j["id"], str(r.get("reason"))[:160],
                                                 "; ".join(str(p)[:160] for p in (r.get("problems") or [])[:2])))
    for j in jobs("failed"):
        end = (j.get("result") or {}).get("end") or 0
        if NOW - end < 3 * 3600 and (j.get("result") or {}).get("state") not in ("retired", "cleared", "x"):
            probs.append("FAILED %s %s %s: %s" % (j["role"], j.get("task"), j["id"], str((j.get("result") or {}).get("reason"))[:200]))
    active = {}
    for st in ("pending", "running", "held"):
        for j in jobs(st):
            active.setdefault(j.get("task"), []).append(st)
    waiting = []
    drain = C.read_json(C.p("install_drain.json"), {}) or {}
    if drain:   # 2026-12-14: while an install drains, run launches wait by design; say so once instead of IDLE per task
        probs.append("DRAIN install of %s waits %.0f min for runs in command; launches resume after it" % (
            ", ".join(sorted(drain)), (NOW - min(drain.values())) / 60))
    for f in glob.glob(C.p("tasks", "*.json")):
        try:
            t = json.load(open(f))
        except ValueError:
            continue
        if drain and t.get("state") in ("INSTALLED", "RUNNING") and any((t.get("runs") or {}).get(l) is None for l in t.get("plan") or []):
            continue      # an unrun plan label waits for the drain (its next text can be stale)
        runs_open = [l for l, st_ in (t.get("runs") or {}).items() if st_ in ("NOTICED", "RUNNING")]
        if runs_open and all(os.path.exists(C.p("runs", l + ".json")) for l in runs_open):
            continue        # its runs are launched (queued for a lane or in their command): not idle (2026-12-14)
        if t.get("state") in OPEN_TASK and not active.get(t["id"]) and t.get("blocked_on"):
            waiting.append(t["id"])   # 2026-12-14: held on purpose by a recorded block; listed once, not as IDLE
            continue
        if t.get("state") in OPEN_TASK and not active.get(t["id"]):
            upd = max([h.get("time", 0) for h in t.get("history") or []] or [0])
            if NOW - upd > 1800:
                probs.append("IDLE task %s %s (no job for %.0f min): blocked_on=%s next=%s" % (
                    t["id"], t["state"], (NOW - upd) / 60, str(t.get("blocked_on"))[:160], str(t.get("next"))[:120]))
    if waiting:
        probs.append("WAITING (blocked_on, no action): %s" % ", ".join(sorted(waiting)))
    for j in jobs("pending"):
        if j["role"] == "coordinator":
            probs.append("COORDINATOR JOB %s: %s" % (j["id"], str((j.get("fields") or {}).get("quote") or (j.get("fields") or {}).get("why"))[:200]))
    try:
        donetxt = open(os.path.join(os.environ.get("SCRATCH", ""), "hn_logs/node/done.txt")).read()
    except OSError:
        donetxt = ""
    for f in glob.glob(C.p("runs", "*.json")):
        if "\n%s exit=" % os.path.basename(f)[:-5] in "\n" + donetxt:
            continue                     # finished: after_run wrote its done.txt line
        try:
            r = json.load(open(f))
        except ValueError:
            continue
        lab = os.path.basename(f)[:-5]
        if not r.get("launched") or r.get("ended"):
            continue
        nd = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs/node")
        st = [os.path.getmtime(p) for p in (os.path.join(nd, lab + "_repro.log"), os.path.join(nd, lab + ".log")) if os.path.exists(p)]
        if not st:      # run_task has not got its lane lock yet: queued, not overdue (2026-12-14)
            if NOW - r["launched"] > 3 * 3600:
                probs.append("RUN %s queued for its lane %.0f min (no log yet)" % (lab, (NOW - r["launched"]) / 60))
            continue
        t0 = min(st) if os.path.exists(os.path.join(nd, lab + ".log")) else max(st)
        if NOW - t0 > float(r.get("minutes") or 60) * 60 * 2:
            probs.append("RUN %s started %.0f min ago (limit %s min), no end recorded" % (lab, (NOW - t0) / 60, r.get("minutes")))
    for d in glob.glob(C.p("drivers", "*.log")):
        if not os.path.exists(d + ".done"):
            last = open(d).read().strip().split("\n")[-1:]
            probs.append("DRIVER %s running; last: %s" % (os.path.basename(d), (last[0] if last else "")[:200]))
    for p in probs:
        print(p)
    print("HEALTH OK" if not probs else "HEALTH: %d items" % len(probs))


if __name__ == "__main__":
    main()
