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
Coordinator chats (owner, 2026-12-13: "My issue is with the command, and the fact that I can't just make a chat the
coordinator"): any chat in the repo becomes a coordinator chat when one of its prompts names the coordinator
(only a direct statement such as "you are the swarm coordinator" claims a chat; owner_hook.sh lets only prompts
that contain the word, or a registered chat, start Python); its session id goes to
SW/owner/coordinators.txt and from then on its prompts are recorded as above.  bind() accepts a prompt from the
caller's own chat (CLAUDE_CODE_SESSION_ID, set by Claude Code for every tool call) when that chat is a coordinator chat,
or from a session of the caller's owner token (swarm owner-start, still supported).  Never from a dispatcher job.
Usage: owner.py --hook [--chat]  (reads the hook JSON on stdin) | owner.py --queue | --help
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


COORD = lambda: C.p("owner", "coordinators.txt")  # noqa: E731
# Only a direct statement claims a chat, never a passing mention (owner 2026-12-13: "uhhh, thats not good..." on
# "a passing mention does it"): "you are (now) the swarm coordinator" / "you are (now) the coordinator for|of the
# (optimizer) swarm".
CLAIM_RE = __import__("re").compile(
    r"\byou(?:'re| are) (?:now )?the (?:swarm coordinator|coordinator (?:for|of) the (?:optimizer )?swarm)\b", __import__("re").I)


QUOTED_RE = __import__("re").compile(r'"[^"]*"|\u201c[^\u201d]*\u201d|(?<!\w)\'[^\']*\'(?!\w)')


def coordinators():
    try:
        return set(l.strip() for l in open(COORD(), encoding="utf-8") if l.strip())
    except OSError:
        return set()


def claim(sid):
    if sid and sid not in coordinators():
        os.makedirs(os.path.dirname(COORD()), exist_ok=True)
        with open(COORD(), "a", encoding="utf-8") as f:
            f.write(sid + "\n")
        C.append_jsonl(C.p("owner", "coordinators.jsonl"), {"time": C.now(), "session": sid})
        return True
    return False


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
        own = os.environ.get("CLAUDE_CODE_SESSION_ID")       # a coordinator chat (no token)
        return own if own and own in coordinators() and not os.environ.get("SWARM_JOB") else None
    return t["sessions"][-1]


def caller_sessions():
    """Every session of the caller's token.  A Remote Control coordinator spawns a new session per conversation, all
    with the same token (owner 2026-12-13: "a coordinator runs on nersc, and I remote into it")."""
    tok = os.environ.get("SWARM_OWNER_TOKEN")
    t = (sessions().get("tokens") or {}).get(tok) if tok else None
    return set(t.get("sessions", [])) if t else set()


def owner_sessions():
    s = sessions()
    return set(x for t in (s.get("tokens") or {}).values() for x in t.get("sessions", [])) | coordinators()


def bind(n, texts=(), after=0.0, what="", control=False):
    """Check prompt n backs a state-changing command; mark it used.  Raises BindError (caller alarms, exits non-zero).
    control=True (owner 2026-12-14: "the controls for the swarm is your job"): an operational control of the
    coordinator chat (pause, resume, priority, refusal-ack, gpu-node, retire, restart, stop, dispatcher-start) needs
    only a recorded prompt of this chat: no verbatim words and no single use.  Commands that spend money or record an
    owner ruling still bind as before."""
    if os.environ.get("SWARM_JOB"):
        raise BindError("a dispatcher job cannot act as the owner")
    mine = caller_sessions()
    own = os.environ.get("CLAUDE_CODE_SESSION_ID")
    if own and own in coordinators():
        mine.add(own)
    if not mine:
        raise BindError("caller is not a coordinator chat (say in this chat that it is the swarm coordinator)")
    try:
        n = int(n)
    except (TypeError, ValueError):
        raise BindError("--prompt needs a number")
    ent = [e for e in C.read_jsonl(LOG()) if e.get("n") == n]
    if not ent:
        raise BindError("owner prompt %d is not in OWNER_LOG" % n)
    e = ent[0]
    if e.get("session") not in mine:
        raise BindError("owner prompt %d is from another chat" % n)
    if e.get("time", 0) <= after:
        raise BindError("owner prompt %d is older than the item it acts on" % n)
    if control:
        C.append_jsonl(USED(), {"n": n, "time": C.now(), "what": what, "control": True})
        return e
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


def queue_lines(all_items=False):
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
    out += item_lines(all_items)
    # 2026-12-13 (owner: "what... you are the coordinator"): the coordinator role is this chat; its jobs are never
    # forked and are listed here for it to do (closed with `swarm coord-done <id> "<what was done>"`)
    import jobq as Q
    for st in ("pending", "held"):
        for j in Q.jobs("coordinator", st):
            fl = j.get("fields") or {}
            out.append("COORDINATOR JOB %s (%s, %s): %s" % (j["id"], j["kind"], st, str(fl.get("why") or fl.get("quote") or fl.get("item") or "")[:200]))
    for r in C.read_jsonl(C.p("refusals.jsonl")):
        if not r.get("acked"):
            out.append("REFUSAL %s unacked: %s" % (r.get("n"), str(r.get("what"))[:160]))
    return out + cost_lines() + size_lines()


def close_item(n, answer, prompt_n, by="owner"):
    hit = []
    C.close_items(lambda it: it.get("n") == n and not hit.append(it), answer, prompt_n, by)
    if hit:
        hit[0]["closed"] = {"time": C.now(), "answer": answer, "prompt": prompt_n, "by": by}
    return hit[0] if hit else None


def sweep_queue():
    """Close items whose cause is gone (each dispatcher cycle; cheap): INFO kinds and alarms after INFO_TTL (alarms.log
    and the logs keep them), job_held / job_failed once the job left that state.  Debt items close in sources when
    their debt line is gone."""
    import jobq as Q
    now = C.now()
    def gone(it):
        k = it.get("kind")
        if k in C.INFO_KINDS or k == "alarm":
            return now - it.get("time", now) > C.INFO_TTL
        if k in ("job_held", "job_failed"):
            jid = it.get("key", "").split("|", 1)[-1]
            return Q.find(jid)[1] != k[4:]
        return False
    return C.close_items(gone, "cleared: its cause is gone (code)")


QUEUE_SHOW = 15


def item_lines(all_items=False):
    """FOR THE OWNER (compute, direction) in full; the coordinator's list newest first (QUEUE_SHOW unless all); INFO as
    counts."""
    items = [it for it in C.read_jsonl(C.p("owner", "QUEUE.jsonl")) if not it.get("closed")]
    own = [it for it in items if it["kind"] in C.OWNER_KINDS]
    info = [it for it in items if it["kind"] in C.INFO_KINDS]
    coord = [it for it in items if it["kind"] not in C.OWNER_KINDS and it["kind"] not in C.INFO_KINDS]
    fmt = lambda it, w: "%d [%s] %.1f h: %s" % (it["n"], it["kind"], (C.now() - it["time"]) / 3600, it["text"][:w])  # noqa: E731
    out = []
    if own:
        out.append("FOR THE OWNER (%d):" % len(own))
        out += ["  OWNER " + fmt(it, 600) for it in own]
    if coord:
        coord.sort(key=lambda it: -it["time"])
        shown = coord if all_items else coord[:QUEUE_SHOW]
        kinds = {}
        for it in coord:
            kinds[it["kind"]] = kinds.get(it["kind"], 0) + 1
        out.append("COORDINATOR LIST (%d open: %s)%s:" % (len(coord), ", ".join("%s %d" % kv for kv in sorted(kinds.items())),
                                                          "" if all_items or len(coord) <= QUEUE_SHOW else "; newest %d, all with 'swarm queue --all'" % QUEUE_SHOW))
        out += ["  " + fmt(it, 240) for it in shown]
    if info:
        kinds = {}
        for it in info:
            kinds[it["kind"]] = kinds.get(it["kind"], 0) + 1
        out.append("INFO (counted, close after %d h): %s" % (C.INFO_TTL // 3600, ", ".join("%s %d" % kv for kv in sorted(kinds.items()))))
    g = [e for e in C.read_jsonl(C.p("guard.log.jsonl")) if str(e.get("decision", "")).startswith("deny")]
    if g:
        out.append("GUARD (log-only): %d would-deny lines in SW/guard.log.jsonl, last %s" % (len(g), C.iso(g[-1].get("time") or 0) if isinstance(g[-1].get("time"), (int, float)) else g[-1].get("time", "?")))
    return out


def _record(d, sid):
    C.hook_seen("owner", sid)
    C.append_jsonl(LOG(), {"n": next_n(), "time": C.now(), "session": sid, "text": d.get("prompt", ""),
                           "prev_assistant_question": last_assistant_question(d.get("transcript_path"))})
    n = next_n() - 1
    print("OWNER PROMPT %d recorded (use --prompt %d to bind a command to it)" % (n, n))
    for l in queue_lines():
        print(l)


def hook(stdin_text, chat=False):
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
        if not chat:
            return 0
        try:
            d = json.loads(stdin_text or "{}")
            sid = d.get("session_id")
            if sid not in coordinators():
                said = QUOTED_RE.sub(" ", d.get("prompt", "") or "")      # a quoted phrase is talk about it, not a claim
                if not (sid and CLAIM_RE.search(said)):
                    return 0
                claim(sid)
                print("COORDINATOR CHAT: this chat (session %s) is now a swarm coordinator chat. Read "
                      "bs_optimizer/CLAUDE.md and the owner queue below; change swarm state only with "
                      "`python3 bs_optimizer/node/swarm/swarm.py <cmd> --prompt <n>`, n being one of the owner's "
                      "prompts in this chat that contains the command's words." % sid)
            _record(d, sid)
        except Exception as e:  # noqa: BLE001 - record/display only: never block the owner
            try:
                C.alarm("owner_hook", "hook error %r" % e)
            except Exception:  # noqa: BLE001
                pass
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
        _record(d, sid)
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
        sys.exit(hook(sys.stdin.read(), chat="--chat" in a))
    if a[0] == "--queue":
        print("\n".join(queue_lines()) or "QUEUE EMPTY")
        sys.exit(0)
    print("owner.py: unknown argument %s" % a[0], file=sys.stderr)
    sys.exit(2)
