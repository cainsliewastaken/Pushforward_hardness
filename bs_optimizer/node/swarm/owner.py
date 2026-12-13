#!/usr/bin/env python3
"""Owner chat: prompt log, prompt binding, owner queue display (SPEC_r2 §2d.1, §2f owner chat; r3 §2d.7, §2k.1).

Hook use (UserPromptSubmit; settings prefix `[ -n "$SWARM_JOB$SWARM_ROLE" ] || exit 0`, so a non-swarm chat starts no
Python): with SWARM_ROLE=owner and a registered SWARM_OWNER_TOKEN, append the owner's prompt verbatim to
SW/owner/OWNER_LOG.jsonl as {n, time, session, text, prev_assistant_question} and print the owner queue (open items,
PAUSED line, stale-dispatcher line, cost totals, expert sizes, unacked refusals).  It records and displays only: it
never runs a command, changes a task or blocks a prompt (always exit 0).

bind(n, ...) is the check every state-changing `swarm` command makes: entry n exists; its session is the caller's
registered owner session; n is newer than the item acted on; every stored text is a verbatim substring of entry n's
text; n was not used before (SW/owner/used.jsonl).  Failures are loud and change nothing.
Usage: owner.py --hook  (reads the hook JSON on stdin) | owner.py --queue | --help
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

LOG = lambda: C.p("owner", "OWNER_LOG.jsonl")      # noqa: E731
USED = lambda: C.p("owner", "used.jsonl")          # noqa: E731
SESS = lambda: C.p("sessions.json")                # noqa: E731


class BindError(Exception):
    pass


def sessions():
    return C.read_json(SESS(), {}) or {}


def register_token(token):
    s = sessions()
    s.setdefault("tokens", {})[token] = {"created": C.now(), "sessions": []}
    C.write_json(SESS(), s)


def caller_session():
    """The caller's registered owner session, from SWARM_OWNER_TOKEN (set by `swarm owner-start` for its claude)."""
    tok = os.environ.get("SWARM_OWNER_TOKEN")
    s = sessions()
    t = (s.get("tokens") or {}).get(tok) if tok else None
    if not t or not t.get("sessions"):
        return None
    return t["sessions"][-1]


def caller_sessions():
    """Every session of the caller's token.  A Remote Control coordinator spawns a new session per conversation, all
    with the same token (owner 2026-12-13: "a coordinator runs on nersc, and I remote into it")."""
    tok = os.environ.get("SWARM_OWNER_TOKEN")
    t = (sessions().get("tokens") or {}).get(tok) if tok else None
    return set(t.get("sessions", [])) if t else set()


def owner_sessions():
    s = sessions()
    return set(x for t in (s.get("tokens") or {}).values() for x in t.get("sessions", []))


def bind(n, texts=(), after=0.0, what=""):
    """Check prompt n backs a state-changing command; mark it used.  Raises BindError (caller alarms, exits non-zero)."""
    me = caller_session()
    if not me:
        raise BindError("caller is not a registered owner session (start it with `swarm owner-start`)")
    try:
        n = int(n)
    except (TypeError, ValueError):
        raise BindError("--prompt needs a number")
    ent = [e for e in C.read_jsonl(LOG()) if e.get("n") == n]
    if not ent:
        raise BindError("owner prompt %d is not in OWNER_LOG" % n)
    e = ent[0]
    if e.get("session") not in caller_sessions():
        raise BindError("owner prompt %d is from another owner token's session" % n)
    if e.get("time", 0) <= after:
        raise BindError("owner prompt %d is older than the item it acts on" % n)
    for t in texts:
        if not t or t not in e.get("text", ""):
            raise BindError("%r is not a verbatim substring of owner prompt %d" % ((t or "")[:80], n))
    if any(u.get("n") == n for u in C.read_jsonl(USED())):
        raise BindError("owner prompt %d was already used by an earlier command" % n)
    C.append_jsonl(USED(), {"n": n, "time": C.now(), "what": what})
    return e


def next_n():
    L = C.read_jsonl(LOG())
    return (max([e.get("n", 0) for e in L]) + 1) if L else 1


def last_assistant_question(path):
    try:
        lines = open(path, encoding="utf-8", errors="replace").read().strip().split("\n")
    except (OSError, TypeError):
        return None
    for l in reversed(lines[-400:]):
        try:
            e = json.loads(l)
        except ValueError:
            continue
        if e.get("type") == "assistant":
            c = (e.get("message") or {}).get("content")
            txt = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c or [] if isinstance(x, dict) and x.get("type") == "text")
            if txt.strip():
                return txt.strip()[-600:]
    return None


def cost_lines():
    """r3 §2k.1: totals today and this week, per role and per job kind (display only)."""
    now = C.now()
    day0 = time.mktime(time.localtime(now)[:3] + (0, 0, 0, 0, 0, -1))
    week0 = now - 7 * 86400
    agg = {"today": {}, "week": {}}
    for e in C.read_jsonl(C.p("jobs.jsonl")):
        if e.get("ev") != "end" or e.get("cost_usd") is None:
            continue
        for k, t0 in (("today", day0), ("week", week0)):
            if e.get("time", 0) >= t0:
                for key in ("role:" + e.get("role", "?"), "kind:" + e.get("kind", "?"), "all"):
                    a = agg[k].setdefault(key, [0.0, 0, 0])
                    a[0] += float(e["cost_usd"])
                    a[1] += 1
                    a[2] += int(e.get("input_tokens", 0)) + int(e.get("output_tokens", 0)) + int(e.get("cache_read_input_tokens", 0))
    out = []
    for k in ("today", "week"):
        a = agg[k]
        if "all" not in a:
            out.append("COST %s: no jobs" % k)
            continue
        parts = ", ".join("%s $%.2f/%d" % (x, v[0], v[1]) for x, v in sorted(a.items()) if x != "all")
        out.append("COST %s: $%.2f in %d jobs (%s)" % (k, a["all"][0], a["all"][1], parts))
    return out


def size_lines():
    last = {}
    for e in C.read_jsonl(C.p("expert_size.jsonl")):
        last[e.get("role")] = e
    return ["EXPERT %s %s: %s tokens at %s" % (r, (e.get("expert") or "")[:8], e.get("tokens"), e.get("head")) for r, e in sorted(last.items())]


def queue_lines():
    out = []
    pz = C.read_json(C.p("PAUSE"), None) if os.path.exists(C.p("PAUSE")) else None
    if pz is not None:
        out.append('PAUSED since %s: "%s"' % (C.iso(pz.get("time") or 0), pz.get("words", "")))
    try:
        import swarmd
        st = swarmd.stale_line()
        if st:
            out.append(st)
    except Exception as e:  # noqa: BLE001
        out.append("DISPATCHER STATE UNKNOWN: %r" % e)
    for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")):
        if not it.get("closed"):
            out.append("OPEN %d [%s] %.1f h: %s" % (it["n"], it["kind"], (C.now() - it["time"]) / 3600, it["text"][:240]))
    for r in C.read_jsonl(C.p("refusals.jsonl")):
        if not r.get("acked"):
            out.append("REFUSAL %s unacked: %s" % (r.get("n"), str(r.get("what"))[:160]))
    return out + cost_lines() + size_lines()


def close_item(n, answer, prompt_n):
    L = C.read_jsonl(C.p("owner", "QUEUE.jsonl"))
    hit = None
    for it in L:
        if it.get("n") == n and not it.get("closed"):
            it["closed"] = {"time": C.now(), "answer": answer, "prompt": prompt_n}
            hit = it
    if hit:
        tmp = C.p("owner", ".QUEUE.tmp")
        with open(tmp, "w") as f:
            for it in L:
                f.write(json.dumps(it, sort_keys=True) + "\n")
        os.replace(tmp, C.p("owner", "QUEUE.jsonl"))
    return hit


def hook(stdin_text):
    """UserPromptSubmit.  Record + display only; never blocks (exit 0)."""
    if os.environ.get("SWARM_JOB"):
        try:                                       # forks: only the cutover's proof that hooks see the swarm env
            import json as _j
            jid = os.environ["SWARM_JOB"]
            if any(os.path.exists(C.p("queue", r, "running", jid + ".json")) for r in C.ROLES):
                C.hook_seen("job", jid)
        except Exception:  # noqa: BLE001 - record only
            pass
        return 0
    if os.environ.get("SWARM_ROLE") != "owner":
        return 0
    try:
        d = json.loads(stdin_text or "{}")
        tok = os.environ.get("SWARM_OWNER_TOKEN")
        s = sessions()
        t = (s.get("tokens") or {}).get(tok) if tok else None
        if not t:
            C.alarm("owner_hook", "SWARM_ROLE=owner without a registered token (session %s): not recorded" % d.get("session_id"))
            return 0
        sid = d.get("session_id")
        if sid and sid not in t["sessions"]:
            t["sessions"].append(sid)
            s.setdefault("sessions", [])
            if sid not in s["sessions"]:
                s["sessions"].append(sid)
            C.write_json(SESS(), s)
        C.hook_seen("owner", sid)
        C.append_jsonl(LOG(), {"n": next_n(), "time": C.now(), "session": sid, "text": d.get("prompt", ""),
                               "prev_assistant_question": last_assistant_question(d.get("transcript_path"))})
        n = next_n() - 1
        print("OWNER PROMPT %d recorded (use --prompt %d to bind a command to it)" % (n, n))
        for l in queue_lines():
            print(l)
    except Exception as e:  # noqa: BLE001 - record/display only: never block the owner
        try:
            C.alarm("owner_hook", "hook error %r" % e)
        except Exception:  # noqa: BLE001
            pass
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if a[0] == "--hook":
        sys.exit(hook(sys.stdin.read()))
    if a[0] == "--queue":
        print("\n".join(queue_lines()) or "QUEUE EMPTY")
        sys.exit(0)
    print("owner.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
