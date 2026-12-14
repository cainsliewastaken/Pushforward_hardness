#!/usr/bin/env python3
"""`swarm` CLI for the owner chat (SPEC_r2 §2d.1, §2f; r3 §2d.7, §2g).  Every state-changing command needs
--prompt <n> bound to a real owner prompt (owner.bind: verbatim substring, newer than the item, same registered
session, used once).  A refused command changes nothing, alarms and exits 3.

  swarm owner-start [claude args...]          register a token and start the owner chat's claude (SWARM_ROLE=owner)
  swarm queue [--all] | status                read-only: owner queue / dispatcher and queue counts
  swarm done <n>[,n] "<what was done>"         close items of the coordinator list (not OWNER items)
  swarm pause  --prompt n "<owner words>"     SW/PAUSE (no new work; in-flight jobs finish)
  swarm resume --prompt n "<owner words>"
  swarm answer --prompt n <item>=<text> ...   close owner-queue items with the owner's verbatim words; an answer to a
                                              CHARTER item queues an owner_reply_record job; HOLD_OWNER tasks resume;
                                              a 'close' item records closure condition (5); a YES item allows a class (b) run
  swarm fork --role R --kind K [--task T] [--write P ...] --prompt n "<owner words>"
  swarm priority --prompt n T1,T2,...         SW/PRIORITY (the list must be in the prompt verbatim)
  swarm refusal-ack <r> --prompt n "<line>"
  swarm gpu-node <node> --prompt n            set SW/gpu_node (any login node)
  swarm stop --prompt n                       stop the dispatcher (Ctrl-C to tmux swarmd)
  swarm dispatcher-start --prompt n           start swarmd in tmux `swarmd` on login05
  swarm restart --prompt n                    stop, wait for swarmd to exit, start (one prompt)
  swarm cutover M4|M5 --prompt n              M4: live for scripted jobs only; M5: all jobs, lean files removed
  swarm start --prompt n [role=reuse|new ...] the whole start from one owner prompt containing "start the swarm"
                                              (owner 2026-12-13): dispatcher up if it is not, existing experts kept
                                              (owner 2026-12-13; new only where a role has none), M4, and M5 by itself
                                              once one job has run end to end
Every call also runs the watchdog (prints DISPATCHER STALE <age> when the heartbeat is old).
"""
import os
import re
import secrets
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import jobq as Q  # noqa: E402
import owner as O  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def arg(a, k, default=None):
    if k in a:
        i = a.index(k)
        v = a[i + 1] if i + 1 < len(a) else None
        del a[i:i + 2]
        return v
    return default


def args_all(a, k):
    out = []
    while k in a:
        out.append(arg(a, k))
    return out


def refuse(msg):
    C.alarm("swarm_cli", msg)
    print("REFUSED: " + msg, file=sys.stderr)
    return 3


CONTROL = ("pause", "resume", "priority", "refusal-ack", "gpu-node", "retire", "release", "route", "revise", "restart", "stop", "dispatcher-start")


def main(argv):
    a = list(argv)
    try:
        import swarmd
        st = swarmd.stale_line()
        if st and a and a[0] not in ("-h", "--help"):
            print(st)
    except Exception:  # noqa: BLE001
        pass
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = a.pop(0)
    C.ensure_dirs()
    if cmd == "queue":
        print("\n".join(O.queue_lines("--all" in a)) or "QUEUE EMPTY")
        return 0
    if cmd == "done":
        # 2026-12-14: the coordinator closes items of its own list (never an OWNER item: those take the owner's answer)
        if len(a) != 2 or not re.match(r"^\d+(,\d+)*$", a[0]):
            return refuse('done <n>[,<n>...] "<what was done>"')
        ns = set(int(x) for x in a[0].split(","))
        q = {it["n"]: it for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))}
        bad = [k for k in ns if k not in q or q[k].get("closed") or q[k]["kind"] in C.OWNER_KINDS]
        if bad:
            return refuse("done: %s not open coordinator items (OWNER items take 'swarm answer')" % sorted(bad))
        C.close_items(lambda it: it.get("n") in ns, a[1], None, "coordinator")
        import jobq as _Q
        for k in ns:
            if q[k]["kind"] == "loop":
                _Q.loop_clear(q[k]["key"].split("|loop:", 1)[-1])
        print("DONE %s" % sorted(ns))
        return 0
    if cmd == "status":
        import swarmd
        return swarmd.main(["--status"])
    if cmd == "owner-start":
        tok = secrets.token_hex(16)
        O.register_token(tok)
        env = dict(os.environ, SWARM_ROLE="owner", SWARM_OWNER_TOKEN=tok)
        env.pop("SWARM_JOB", None)
        print("OWNER CHAT token registered; starting claude with SWARM_ROLE=owner")
        # exec, not subprocess.call: call() kills claude on Ctrl-C, and a Remote Control server must get the Ctrl-C itself
        # to close its session cleanly (nersc-remote swarm stop)
        sys.stdout.flush()
        os.execvpe(C.claude_bin(), [C.claude_bin()] + a, env)
    if cmd == "coord-done":
        # the coordinator chat closes its own job (owner 2026-12-13: "you are the coordinator"); owner chat only
        import jobq as _Q
        if len(a) < 2:
            return refuse('coord-done <job id> "<what was done>"')
        role, st, j = _Q.find(a[0])
        if role != "coordinator" or st not in ("pending", "held"):
            return refuse("coord-done: %s is not a waiting coordinator job (%s %s)" % (a[0], role, st))
        _Q.move(j, st, "done", "done by the coordinator chat: %s" % a[1], result={"state": "ok", "by": "coordinator chat", "what": a[1]})
        print("COORD-DONE %s" % a[0])
        return 0
    n = arg(a, "--prompt")
    if n is None and cmd in CONTROL:     # a control: the chat's latest owner prompt (owner 2026-12-14)
        n = str(O.next_n() - 1)
    if n is None:
        return refuse("%s needs --prompt <n> (an owner prompt from OWNER_LOG)" % cmd)
    try:
        if cmd in ("pause", "resume"):
            words = " ".join(a).strip()
            e = O.bind(n, [words], what=cmd, control=True)
            if cmd == "pause":
                C.write_json(C.p("PAUSE"), {"time": C.now(), "words": words, "prompt": int(n)})
            else:
                for f in ("PAUSE", "usage_pause.json"):     # a usage-limit pause also ends only here (owner 2026-12-14)
                    if os.path.exists(C.p(f)):
                        os.unlink(C.p(f))
            Q.log({"ev": "owner_" + cmd, "prompt": int(n), "words": words})
            print("%s (owner prompt %s)" % (cmd.upper() + "D", e["n"]))
            return 0
        if cmd == "answer":
            pairs = []
            for x in a:
                if "=" not in x:
                    return refuse("answer wants <item>=<text>, got %r" % x)
                k, v = x.split("=", 1)
                pairs.append((int(k), v))
            q = {it["n"]: it for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl"))}
            for k, v in pairs:
                if k not in q or q[k].get("closed"):
                    return refuse("owner item %s is not open" % k)
            after = max(q[k]["time"] for k, _ in pairs)
            O.bind(n, [v for _, v in pairs], after=after, what="answer %s" % [k for k, _ in pairs])
            for k, v in pairs:
                it = O.close_item(k, v, int(n))
                act_on_answer(it, v, int(n))
            print("ANSWERED %s (owner prompt %s)" % ([k for k, _ in pairs], n))
            return 0
        if cmd == "yes":
            # an owner yes given before its YES NEEDED item exists: yes <task:ID|run:LABEL> "<the owner's words>" (bound,
            # single use; the words must be in the prompt verbatim)
            refs = a[0].split(",") if a else []
            if len(a) != 2 or not refs or not all(re.match(r"^(task|run):\S+$", r) for r in refs):
                return refuse('yes <task:ID|run:LABEL>[,...] "<owner words>"')
            O.bind(n, [a[1]], what="yes %s" % a[0])
            for r in refs:
                C.append_jsonl(C.p("owner", "yes.jsonl"), {"time": C.now(), "ref": r, "prompt": int(n), "words": a[1]})
            print("YES %s recorded (owner prompt %s)" % (", ".join(refs), n))
            return 0
        if cmd == "fork":
            role, kind, task = arg(a, "--role"), arg(a, "--kind"), arg(a, "--task", "NONE")
            writes = args_all(a, "--write")
            words = " ".join(a).strip()
            if role not in C.ROLES or kind not in Q.FORK_KINDS:
                return refuse("fork needs --role in %s and a forked --kind" % (C.ROLES,))
            j = Q.make(role, kind, task=task, source="owner:%s" % n, fields={"quote": words, "item": "owner-%s" % n,
                       "target": writes[0] if writes else "-", "why": "owner request", "md5": "-", "note": "-",
                       "items": "-", "labels": "-", "run": "-", "block": "-", "notes": "-", "contract": "-"},
                       write=writes)
            bad = Q.check(j)
            if bad:
                return refuse("fork job refused: %s" % bad)
            O.bind(n, [words], what="fork %s" % j["id"])
            Q.enqueue(j)
            print("QUEUED %s" % j["id"])
            return 0
        if cmd == "priority":
            lst = " ".join(a).strip()
            O.bind(n, [lst], what="priority", control=True)
            C.write_json(C.p("PRIORITY"), [x.strip() for x in lst.split(",") if x.strip()])
            print("PRIORITY %s" % lst)
            return 0
        if cmd == "refusal-ack":
            r = int(a.pop(0))
            line = " ".join(a).strip()
            rs = C.read_jsonl(C.p("refusals.jsonl"))
            hit = [x for x in rs if x.get("n") == r]
            if not hit:
                return refuse("no refusal %d" % r)
            O.bind(n, [line], after=hit[0].get("time", 0), what="refusal-ack %d" % r, control=True)
            C.append_jsonl(C.p("refusals.jsonl"), {"n": r, "acked": True, "time": C.now(), "line": line, "prompt": int(n)})
            print("ACKED refusal %d" % r)
            return 0
        if cmd == "gpu-node":
            node = a.pop(0) if a else ""
            if not node.startswith("login"):
                return refuse("gpu-node must be a login node")
            O.bind(n, [node], what="gpu-node %s" % node, control=True)
            open(C.p("gpu_node"), "w").write(node + "\n")
            C.append_jsonl(C.p("gpu_node.log"), {"time": C.now(), "node": node, "by": "owner prompt %s" % n})
            print("GPU NODE %s" % node)
            return 0
        if cmd == "make-expert":
            # several roles may share one owner prompt (2026-12-13, owner: "Do all 3 things ... runnable in the next 30
            # mins"); the prompt must contain every role name verbatim.
            model = arg(a, "--model")
            roles = [x for x in a if not x.startswith("--")]
            words = roles
            if roles == ["all"]:            # owner 2026-12-13 "Make the experts": every role, bound to the word "experts"
                roles, words = [r for r in C.ROLES if r != "coordinator"], []   # owner 2026-12-13: "Why are you constantly stoping to ask obvious questions": any fresh prompt binds "all"
            if not roles or any(r not in C.ROLES for r in roles):
                return refuse("make-expert wants 'all' or one or more roles in %s" % (C.ROLES,))
            O.bind(n, words, what="make-expert %s" % " ".join(roles))
            import experts
            bad = 0
            for role in roles:
                sid = experts.make(role, model, source="owner:%s" % n)
                if not sid:
                    print("MAKE-EXPERT %s: nothing queued (see the owner queue)" % role)
                    bad += 1
                    continue
                print("MAKE-EXPERT %s queued: candidate %s (model %s)" % (role, sid, model or "the role's ROSTER model or the default"))
            return 1 if bad else 0
        if cmd == "route":
            # the coordinator hands its requests to a role (a control; owner 2026-12-14 "the controls for the swarm is
            # your job"): route <coord job id>[,<id>...] --role R --write p1,p2 [--task T] "<instruction>"
            import jobq as _Q
            role, wr, task = arg(a, "--role"), arg(a, "--write"), arg(a, "--task") or "NONE"
            rest = [x for x in a if not x.startswith("--") and x not in (role, wr, task)]
            if len(rest) != 2 or role not in C.ROLES or role == "coordinator" or not wr:
                return refuse('route <coord job id>[,<id>...] --role <role> --write <p1,p2> [--task T] "<instruction>"')
            ids, text = [i for i in rest[0].split(",") if i != "-"], rest[1]
            src = []
            for i in ids:
                r_, st, j = _Q.find(i)
                if r_ != "coordinator" or st not in ("pending", "held"):
                    return refuse("route: %s is not a waiting coordinator job (%s %s)" % (i, r_, st))
                src.append((st, j))
            O.bind(n, [], what="route %s -> %s" % (rest[0], role), control=True)
            quotes = " | ".join(str((j.get("fields") or {}).get("quote") or (j.get("fields") or {}).get("why") or "")[:900] for _, j in src)
            ws = [w for w in wr.split(",") if w]
            nj = _Q.make(role, "followup", task=task, source="outbound:route-%s" % (ids[0] if ids else "coord-%d" % int(C.now())),
                         fields={"item": ",".join(ids) or task, "why": text + (" Requests: " + quotes if ids else ""),
                         "target": ws[0]}, write=ws)
            ok, why = _Q.enqueue(nj)
            if not ok:
                return refuse("route: job refused: %s" % why)
            for st, j in src:
                _Q.move(j, st, "done", "routed to %s as %s" % (role, nj["id"]), result={"state": "ok", "routed": nj["id"]})
            print("ROUTE %s -> %s %s" % (rest[0], role, nj["id"]))
            return 0
        if cmd == "revise":
            # the author's revision of a task's current contract, in any state (a control; 2026-12-14: E6S, Tb.u2,
            # BGKSTEP and D1 needed contract changes in states where the pipeline makes no revise job):
            # revise <task> [<coord job id>[,<id>...]] "<what must change>"
            import jobq as _Q
            import tasks as _K
            import pipeline as _P
            rest = [x for x in a if not x.startswith("--")]
            if len(rest) not in (2, 3):
                return refuse('revise <task> [<coord job id>,...] "<what must change>"')
            t = _K.load(rest[0])
            if not t or not t.get("contract") or not t.get("md5") or _P.file_md5(t["contract"]) != t["md5"]:
                return refuse("revise: task %s has no current contract with a matching md5" % rest[0])
            ids = [i for i in rest[1].split(",") if i] if len(rest) == 3 else []
            src = []
            for i in ids:
                r_, st, j = _Q.find(i)
                if r_ != "coordinator" or st not in ("pending", "held"):
                    return refuse("revise: %s is not a waiting coordinator job (%s %s)" % (i, r_, st))
                src.append((st, j))
            O.bind(n, [], what="revise %s" % rest[0], control=True)
            k = 1 + sum(1 for h in t.get("history", []) if h.get("ev") == "coordinator_revise")
            nj = _Q.make(_P.author(t), "revise", task=t["id"], source="records:revise:%s:%s#coord%d" % (t["id"], t["md5"], k),
                         fields={"target": t["contract"], "md5": t["md5"], "block": rest[-1][:3000], "musts": "[]"},
                         write=[t["contract"]])
            ok, why = _Q.enqueue(nj)
            if not ok:
                return refuse("revise: job refused: %s" % why)
            t.setdefault("history", []).append({"ev": "coordinator_revise", "time": C.now(), "job": nj["id"], "why": rest[-1][:300]})
            _K.save(t)
            for st, j in src:
                _Q.move(j, st, "done", "revise queued as %s" % nj["id"], result={"state": "ok", "routed": nj["id"]})
            print("REVISE %s -> %s %s" % (t["id"], nj["role"], nj["id"]))
            return 0
        if cmd == "release":
            # held -> pending for named jobs (a control; owner 2026-12-14), e.g. a job held for a write it did not make
            import jobq as _Q
            ids = [x for x in a if not x.startswith("--")]
            if not ids:
                return refuse("release <job id> ...")
            O.bind(n, [], what="release %s" % " ".join(ids), control=True)
            bad = 0
            for i in ids:
                role, st, j = _Q.find(i)
                if st != "held":
                    print("RELEASE %s: not held (%s)" % (i, st)); bad += 1
                    continue
                last = str((j.get("result") or {}).get("reason") or "")
                if last:            # the retry must see the latest refusal, not the first one (2026-12-14)
                    j.setdefault("fields", {})["retry"] = last[:1500]
                _Q.move(j, "held", "pending", "released by the coordinator chat", update={"fields": j.get("fields") or {}})
                print("RELEASE %s: pending" % i)
            return 1 if bad else 0
        if cmd == "retire":
            # owner 2026-12-14 "restart and retire them": every pending or held job created before the owner banned the
            # old experts is retired (moved to failed, kept); then every dirty bs_optimizer/ file no running job writes is
            # copied to SW/quarantine/orphan-retire-<n>/ and restored to HEAD (untracked: removed).
            import jobq as _Q, swarmd as _D
            ids = [x for x in a if not x.startswith("--")]
            if ids:                         # retire named jobs (superseded audits and the like)
                O.bind(n, [], what="retire %s" % " ".join(ids), control=True)
                for i in ids:
                    role, st, j = _Q.find(i)
                    ok = st in ("pending", "held") and _Q.move(j, st, "failed", "retired by the coordinator chat", result={"state": "retired"})
                    print("RETIRE %s: %s" % (i, "retired" if ok else "not pending or held (%s)" % st))
                return 0
            O.bind(n, ["retire"], what="retire pre-ban jobs", control=True)
            ban = (C.read_json(C.p("experts_banned.json"), {}) or {}).get("time") or 0
            k = 0
            for st in ("pending", "held"):
                for j in _Q.jobs(None, st):
                    if j.get("created", 0) <= ban:
                        k += bool(_Q.move(j, st, "failed", "retired by the owner (prompt %s): made before the old experts were banned" % n,
                                          result={"state": "retired", "prompt": int(n)}))
            running = [w for r in _Q.jobs(None, "running") for w in r.get("write", [])]
            cleaned = _D.clean_orphans({"id": "retire-%s" % n, "write": ["bs_optimizer/"]}, running)
            print("RETIRE: %d pre-ban jobs retired; %d orphan files quarantined in %s" % (k, len(cleaned), C.p("quarantine", "orphan-retire-%s" % n)))
            for f in cleaned:
                print("  " + f)
            return 0
        if cmd in ("expert-accept", "recalibrate"):
            # 2026-12-13 (owner: "Fix calibration first"): expert-accept promotes a candidate whose misses the owner
            # reviewed; recalibrate re-asks the latest candidates under the field grader.  Role names verbatim ('all' =
            # the word 'experts').
            roles = [x for x in a if not x.startswith("--")]
            words = roles
            if roles == ["all"]:
                roles, words = [r for r in C.ROLES if r != "coordinator"], []
                if cmd == "recalibrate":    # only roles with no working expert (a banned one counts as none)
                    import experts as _X
                    _r = C.read_json(_X.roster_path(), {}) or {}
                    roles = [r for r in roles if (_X.entry_sid(r, _X.role_entry(_r, r)) or "") in ("",) + tuple(C.banned_experts())]   # owner 2026-12-13: "Why are you constantly stoping to ask obvious questions": any fresh prompt binds "all"
            if not roles or any(r not in C.ROLES for r in roles):
                return refuse("%s wants 'all' or roles in %s" % (cmd, C.ROLES))
            O.bind(n, words, what="%s %s" % (cmd, " ".join(roles)))
            import experts
            bad = 0
            for role in roles:
                sid = experts.accept(role, n) if cmd == "expert-accept" else experts.recalibrate(role, "calib_req")
                print("%s %s: %s" % (cmd.upper(), role, sid or "nothing to do (no candidate)"))
                bad += not sid
            return 1 if bad else 0
        if cmd == "experts":
            import experts
            pairs = []
            for x in a:
                m = __import__("re").match(r"^(\w+)=(reuse|new)$", x)
                if not m or (m.group(1) != "rest" and m.group(1) not in C.ROLES):
                    return refuse("experts wants <role>=reuse|new or rest=new, got %r" % x)
                if m.group(1) == "rest" and m.group(2) != "new":
                    return refuse("rest takes only new")
                pairs.append((m.group(1), m.group(2)))
            if not pairs:
                return refuse("experts wants at least one <role>=reuse|new")
            q = C.read_json(C.p("experts_question.json"), None)
            O.bind(n, [x for x in a], after=(q or {}).get("time", 0), what="experts %s" % " ".join(a))
            why = experts.answer(pairs, int(n))
            if why:
                return refuse(why)
            print("EXPERTS answered; still pending: %s" % (sorted(experts.pending_roles()) or "none"))
            return 0
        if cmd == "start":
            # owner 2026-12-13: "If I say, 'you are the swarm coordinator, start the swarm' I shouldn't have to also then
            # send a message to start each expert."
            import experts
            import swarmd
            choices = []
            for x in a:
                m = __import__("re").match(r"^(\w+)=(reuse|new)$", x)
                if not m or m.group(1) not in C.ROLES:
                    return refuse("start takes only <role>=reuse|new, got %r" % x)
                choices.append((m.group(1), m.group(2)))
            O.bind(n, ["start the swarm"] + list(a), what="start %s" % " ".join(a))
            out = []
            if swarmd.stale_line():
                rc = dispatch_ssh("dispatcher-start")
                if rc != 0:
                    return refuse("start: %s unreachable or tmux failed (%s); prompt %s is used, run again with a new prompt"
                                  % (os.environ.get("SWARM_DISPATCH_HOST", "login05"), rc, n))
                res = experts.startup_check(int(n))
                out.append("DISPATCHER started")
                if res["made"]:
                    out.append("EXPERTS: no expert yet, fresh build queued: %s" % ", ".join(res["made"]))
                if res.get("building"):
                    out.append("EXPERTS: fresh build already in flight, not asked again: %s" % ", ".join(res["building"]))
                if res.get("kept"):
                    out.append("EXPERTS: existing expert kept: %s" % ", ".join(res["kept"]))
            else:
                out.append("DISPATCHER already running")
            q = C.read_json(experts.qpath(), None)
            if q and set(q.get("roles", [])) - set(q.get("answered", {})):
                why = experts.answer(choices + [("rest", "reuse")], int(n))   # owner 2026-12-13: keep experts
                if why:
                    return refuse("start: experts: %s" % why)
                ans = sorted((C.read_json(experts.qpath(), {}) or {}).get("answered", {}).items())
                new = [r for r, v in ans if v["choice"] == "new"]
                reuse = [r for r, v in ans if v["choice"] == "reuse"]
                if new:
                    out.append("EXPERTS: old expert replaced, fresh build queued: %s" % ", ".join(new))
                if reuse:
                    out.append("EXPERTS: old expert reused: %s" % ", ".join(reuse))
            if swarmd.mode() != "M5":
                if not C.hook_was_seen("owner", O.caller_session()):
                    return refuse("start: hooks did not see this coordinator chat; nothing past the experts changed")
                out.append(cutover("M4", int(n)))
                C.write_json(C.p("auto_m5.json"), {"prompt": int(n), "time": C.now()})
                out.append("M5 follows by itself once one job has run end to end")
            print("\n".join(out))
            return 0
        if cmd == "cutover":
            m = a.pop(0) if a else ""
            if m not in ("M4", "M5"):
                return refuse("cutover wants M4 or M5")
            # item 16(h), verified at cutover (owner 2026-12-07): the hooks must have seen the swarm environment
            if m == "M4" and not C.hook_was_seen("owner", O.caller_session()):
                C.owner_item("hooks_blind", "hooks did not see the swarm env: no guard/owner-hook record for this owner chat (%s); cutover M4 stopped" % O.caller_session(), "hooks_blind:M4")
                return refuse("cutover M4 stopped: hooks did not see the swarm env (no record for owner session %s; are the hooks in ~/Pushforward_hardness/.claude/settings.local.json and the chat started with swarm owner-start?)" % O.caller_session())
            if m == "M5":
                okj = [e for e in C.read_jsonl(C.p("jobs.jsonl")) if e.get("ev") == "end" and e.get("state") == "ok"]
                if not okj:
                    return refuse("M5 needs one job run end to end through the live dispatcher first (M4)")
                if not (C.read_json(C.p("hooks_verified.json"), {}) or {}).get("M4"):
                    return refuse("M5 needs the M4 hook check (hooks_verified.json M4) first")
            O.bind(n, [m], what="cutover %s" % m)
            msg = cutover(m, int(n))
            print(msg)
            return 0
        if cmd == "restart":
            # one owner prompt for stop + start (owner 2026-12-13, "fix", after a restart needed two prompts)
            host = os.environ.get("SWARM_DISPATCH_HOST", "login05")
            O.bind(n, [], what=cmd, control=True)
            rc = dispatch_ssh("stop")
            if rc != 0:
                return refuse("restart: stop on %s failed (%s); prompt %s is used" % (host, rc, n))
            import time as _t
            for _ in range(60):
                if dispatch_ssh("alive") != 0:
                    break
                _t.sleep(2)
            else:
                return refuse("restart: swarmd on %s did not stop within 120 s; nothing started; prompt %s is used" % (host, n))
            rc = dispatch_ssh("dispatcher-start")
            if rc != 0:
                return refuse("restart: start on %s failed (%s); the dispatcher is DOWN; prompt %s is used" % (host, rc, n))
            print("RESTART done on %s" % host)
            import experts
            res = experts.startup_check(int(n))
            for k, label in (("made", "no expert yet, fresh build queued"), ("kept", "existing expert kept"),
                             ("banned", "banned by the owner, never forked; a fresh one needs `swarm make-expert` (costs money)")):
                if res.get(k):
                    print("EXPERTS: %s: %s" % (label, ", ".join(res[k])))
            return 0
        if cmd in ("stop", "dispatcher-start"):
            host = os.environ.get("SWARM_DISPATCH_HOST", "login05")
            O.bind(n, [], what=cmd, control=True)
            rc = dispatch_ssh(cmd)
            if rc != 0:
                return refuse("%s: %s unreachable or tmux failed (%s); nothing changed; prompt %s is used, run again with a new prompt"
                              % (cmd, host, rc, n))
            print("%s done on %s" % (cmd.upper(), host))
            if cmd == "dispatcher-start":           # only once the dispatcher really started
                import experts
                res = experts.startup_check(int(n))
                if res["made"]:
                    print("EXPERTS: no expert yet, fresh build queued: %s" % ", ".join(res["made"]))
                if res["asked"]:
                    print("EXPERTS: old expert found, reuse or new asked in the owner queue: %s" % ", ".join(res["asked"]))
                if res.get("building"):
                    print("EXPERTS: fresh build already in flight, not asked again: %s" % ", ".join(res["building"]))
                if res.get("kept"):
                    print("EXPERTS: existing expert kept: %s" % ", ".join(res["kept"]))
                if res.get("banned"):
                    print("EXPERTS: banned by the owner, never forked; a fresh one needs `swarm make-expert` (costs money): %s" % ", ".join(res["banned"]))
            return 0
    except O.BindError as e:
        return refuse("%s: %s" % (cmd, e))
    return refuse("unknown command %s" % cmd)


LEAN_FILES = ["bs_optimizer/lean/ADMIN_START.md", "bs_optimizer/node/start_lean_admin.sh"]
ROSTER_LEAN_FIELDS = ("socket", "pid", "tmux", "session_name", "lean", "session_id", "signer", "started")


def dispatch_ssh(cmd):
    host = os.environ.get("SWARM_DISPATCH_HOST", "login05")
    sh = "tmux send-keys -t swarmd C-c" if cmd == "stop" else "tmux has-session -t swarmd" if cmd == "alive" else \
        "tmux new-session -d -s swarmd 'python3 %s --loop'" % os.path.join(HERE, "swarmd.py")
    try:
        return subprocess.call([os.environ.get("SWARM_SSH", "ssh"), "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", host, sh],
                               timeout=60)
    except (subprocess.TimeoutExpired, OSError) as e:
        return "%r" % e


def cutover(m, n):
    """M4: SW/MODE=M4.  M5: SW/MODE=M5, SW/cutover.json (D28 trailer check on), the lean administrators' briefs and
    scripts removed (git rm), DISPATCH_<role>.txt moved to held/admins/experts/retired_<date>/, ROSTER socket fields
    dropped; one commit with Swarm-Job: cutover-M5."""
    open(C.p("MODE"), "w").write(m + "\n")
    Q.log({"ev": "cutover", "mode": m, "prompt": n})
    if m == "M4":
        hv = C.read_json(C.p("hooks_verified.json"), {}) or {}
        hv["M4"] = {"owner_session": O.caller_session(), "time": C.now()}
        C.write_json(C.p("hooks_verified.json"), hv)
        return "MODE M4: dispatcher live for scripted jobs only"
    import glob
    import json
    import shutil
    R = C.repo()
    gone = [f for f in LEAN_FILES if os.path.exists(os.path.join(R, f))]
    for f in gone:
        os.remove(os.path.join(R, f))          # commit_own's `git add` stages the deletion
    rp = os.path.join(R, "bs_optimizer/active/gates/ROSTER.json")
    r = C.read_json(rp, {}) or {}
    for e in (r.get("roles") or {}).values():
        for k in ROSTER_LEAN_FIELDS:
            e.pop(k, None)
    r["_rules_cutover"] = "M5 (owner prompt %d): roles are experts + dispatcher queues; lean administrator fields removed" % n
    with open(rp, "w") as f:
        f.write(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
    ret = os.path.join(C.held(), "admins/experts/retired_%s" % C.iso()[:10])
    for f in glob.glob(os.path.join(C.held(), "admins/experts/DISPATCH_*.txt")):
        os.makedirs(ret, exist_ok=True)
        shutil.move(f, ret)
    paths = gone + ["bs_optimizer/active/gates/ROSTER.json"]
    env = dict(os.environ, COMMIT_OWN_REPO=R, COMMIT_OWN_TRAILERS="Swarm-Job: cutover-M5\nSwarm-Role: coordinator")
    rc = subprocess.run(["bash", os.path.join(C.bso(), "node/commit_own.sh"),
                         "bs_optimizer: cutover M5 (owner prompt %d): lean administrator briefs/scripts and ROSTER socket fields removed" % n] + paths,
                        env=env, cwd=R, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if rc.returncode:
        C.alarm("swarm_cli", "cutover commit failed: %s" % rc.stdout.decode(errors="replace")[-200:])
    C.write_json(C.p("cutover.json"), {"commit": C.head(), "time": C.now(), "prompt": n})
    return "MODE M5: all jobs through the dispatcher; cutover commit %s; D28 trailer check on" % C.head()


def act_on_answer(it, text, n):
    """What an answered item does (all code): a CHARTER item -> owner_reply_record job; a HOLD_OWNER task resumes;
    a close item records condition (5); a YES item lets a class (b) run go."""
    if not it:
        return
    kind = it.get("kind")
    if kind in ("owner_question", "charter"):
        j = Q.make("coordinator", "owner_reply_record", source="owner:%d" % n,
                   fields={"item": str(it["n"]), "quote": text, "context": it["text"][:300]}, write=["bs_optimizer/CHARTER.md"])
        Q.enqueue(j)
    ref = (it.get("key") or "").split("|", 1)[-1]
    if ref.startswith("hold:"):
        try:
            import tasks as K
            t = K.load(ref[5:])
            if t and t["state"] == "HOLD_OWNER":
                K.apply(t, {"ev": "owner_answer", "prompt": n})
                K.save(t)
        except ImportError:
            pass
    if kind == "close":
        C.append_jsonl(C.p("owner", "closures.jsonl"), {"task": ref, "prompt": n, "text": text, "time": C.now()})
    if kind == "yes_needed":
        C.append_jsonl(C.p("owner", "yes.jsonl"), {"item": it["n"], "ref": ref, "prompt": n, "text": text, "time": C.now()})


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
