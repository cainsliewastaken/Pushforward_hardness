#!/usr/bin/env python3
"""Task state machine (SPEC_r2 §2c).  SW/tasks/<ID>.json; transitions only from committed files and job ends.

States: 1 PROPOSED, 2 DRAFTED, 3 AUDITING, 4 AUDITED, 5 CONSOLIDATED, 6 SIGNED, 7 CODE, 8 CODE_PASS, 9 INSTALLED,
10 NOTICED, 11 RUNNING, 12 RAN, 13 SCORED, 14 RECORDED, 15 FACT, 16 FOLLOWED (10-16 per run), 17 DONE / HELD,
18 CLOSED; PARKED (owner 2026-12-14: no design choice depends on the answer; no jobs; 'unpark' with a design id
returns it to the state it was parked from); plus HOLD_OWNER (an OWNER QUESTION verdict holds that whole task only) and STUCK (illegal transition; loud).
Events (apply): contract, carried, audit, consolidate, signed, code, code_pass, install, notice, running, ran, scored,
recorded, fact, followed, hold, owner_answer, close, park, unpark.  Any other event on a PARKED task is ignored (logged).
Rules: a contract change voids steps 3-6 for roles not carried by a valid CARRIED line; a code change voids 8-9; a run of
task T is refused while an earlier run in T's plan lacks FACT (step 15).  CLOSED only from DONE/HELD and only with all
five CHARTER L183-189 artifacts; otherwise the task stays with 'on hold: inconclusive' and the missing items.
Carry rules (§2c.2): check_changes() checks CHANGES lines against the diff; check_carried() checks a CARRIED line.

Usage: tasks.py --help | show <ID> | replay <ID> [--expect <state>] | --selftest
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

ORDER = ["PROPOSED", "DRAFTED", "AUDITING", "AUDITED", "CONSOLIDATED", "SIGNED", "CODE", "CODE_PASS", "INSTALLED",
         "NOTICED", "RUNNING", "RAN", "SCORED", "RECORDED", "FACT", "FOLLOWED", "DONE", "HELD", "CLOSED", "PARKED"]
RUN_STATES = ["NOTICED", "RUNNING", "RAN", "SCORED", "RECORDED", "FACT", "FOLLOWED"]
FULL_ROLES = ["closed", "theory", "knowledge", "active"]
LOW_RISK_ROLES = ["code", "active"]
PASS_V = {"PASS", "ALL_PASS", "ALL_FOUR_PASS", "NOT_DONE_BEFORE", "PARTLY_ANSWERED", "PARTLY_MEASURED"}
BLOCK_V = {"BLOCK", "FAIL"}
TRIGGER_RE = re.compile(r"^(label \S+ exists|file \S+ exists|task \S+ state \S+|date \d{4}-\d{2}-\d{2}|fact F\S+ exists)$")
WORDING_FORBIDDEN = [re.compile(x) for x in (r"^RUN:", r"\d", r"\b(threshold|DECISION|decide|rule|>=|<=|<|>)\b",
                                              r"`[^`]*/[^`]*`", r"\b(bs_optimizer|best_step|optimizer)/\S+")]


def new(tid, code=False, low_risk=False, plan=None):
    return {"id": tid, "state": "PROPOSED", "md5": None, "needed": list(LOW_RISK_ROLES if low_risk else
            FULL_ROLES + (["code"] if code else [])), "code": bool(code), "passed": {}, "verdicts": {}, "block": False,
            "diff_md5": None, "code_pass": None, "installed": None, "plan": list(plan or []), "runs": {},
            "hold": None, "before_hold": None, "missing": [], "history": []}


def path(tid):
    return C.p("tasks", tid + ".json")


def load(tid):
    return C.read_json(path(tid), None)


def save(t):
    C.write_json(path(t["id"]), t)


class Illegal(Exception):
    pass


def _to(t, st, ev, why=""):
    t["history"].append({"from": t["state"], "to": st, "ev": ev.get("ev"), "why": why, "time": ev.get("time", C.now()),
                         "src": ev.get("src")})
    t["state"] = st


def _audits_complete(t):
    md5 = t["md5"]
    return all(t["passed"].get(r) == md5 or r in t["verdicts"] for r in t["needed"] if r != "code" or t["code"])


def apply(t, ev):
    """Apply one event.  Illegal transitions make the task STUCK (loud) and raise."""
    try:
        _apply(t, ev)
    except Illegal as e:
        _to(t, "STUCK", ev, str(e))
        C.alarm("tasks", "task %s STUCK: %s (event %s)" % (t["id"], e, ev.get("ev")))
        raise
    return t


def _apply(t, ev):
    e, s = ev["ev"], t["state"]
    if e == "park":
        if s in ("STUCK", "CLOSED", "PARKED"):
            raise Illegal("park from %s" % s)
        if not str(ev.get("why", "")).strip():
            raise Illegal("park needs a reason")
        t["before_park"] = s
        _to(t, "PARKED", ev, ev["why"])
        return
    if s == "PARKED":
        if e != "unpark":
            t["history"].append({"from": s, "to": s, "ev": e, "why": "ignored: task parked", "time": ev.get("time", C.now())})
            return
        if not C.DESIGN_ID.fullmatch(str(ev.get("design", ""))):
            raise Illegal("unpark needs a design id (DS-<n>), got %r" % ev.get("design"))
        t["design"], t["design_depth"] = ev["design"], 0
        _to(t, t.get("before_park") or "PROPOSED", ev, "unparked for %s" % ev["design"])
        return
    if s in ("STUCK", "CLOSED"):
        raise Illegal("event %s on a %s task" % (e, s))
    if s == "HOLD_OWNER" and e not in ("owner_answer",):
        raise Illegal("task held for the owner; only owner_answer moves it")
    if e == "contract":
        if ev["md5"] == t["md5"]:
            return
        if any(st in RUN_STATES[1:6] for st in t["runs"].values()) and t["state"] in ("RUNNING",):
            raise Illegal("contract changed while a run is running")
        carried = (t.get("carry_pending") or {}).get(ev["md5"], [])
        old = t["md5"]
        t["prev_passed"], t["prev_md5"] = {r: m for r, m in t["passed"].items() if m == old and old}, old
        t["passed"] = {r: ev["md5"] for r, m in t["passed"].items() if m == old and r in carried and old}
        t["verdicts"], t["block"], t["md5"] = {}, False, ev["md5"]
        if t["code_pass"]:
            t["code_pass_contract"] = None
        _to(t, "DRAFTED", ev, "contract md5 %s; carried %s" % (ev["md5"][:8], sorted(t["passed"])))
        if _audits_complete(t) and t["passed"]:
            _to(t, "AUDITED", ev, "all needed roles carried")
        return
    if e == "carried":
        probs = check_carried(ev.get("roles", []), ev.get("structural_areas", []))
        if probs:
            raise Illegal("; ".join(probs))
        t.setdefault("carry_pending", {})[ev["md5"]] = list(ev["roles"])
        if ev["md5"] == t["md5"]:      # CARRIED written after the contract event
            for r in ev["roles"]:
                if r in t["needed"] and r not in t["passed"] and r in t.get("prev_passed", {}):
                    t["passed"][r] = t["md5"]
            if _audits_complete(t) and s in ("DRAFTED", "AUDITING"):
                _to(t, "AUDITED", ev, "carried")
        return
    if e == "audit":
        if ev["md5"] != t["md5"]:
            t["history"].append({"from": s, "to": s, "ev": "audit_stale", "why": "%s audit on %s, contract is %s" %
                                 (ev["role"], ev["md5"][:8], (t["md5"] or "-")[:8]), "time": ev.get("time", C.now())})
            return
        if s not in ("DRAFTED", "AUDITING", "AUDITED", "CONSOLIDATED", "SIGNED", "CODE", "CODE_PASS", "INSTALLED"):
            raise Illegal("audit in state %s" % s)
        if s == "DRAFTED":
            _to(t, "AUDITING", ev)
        v = ev["verdict"]
        t["verdicts"][ev["role"]] = v
        if v in PASS_V:
            t["passed"][ev["role"]] = t["md5"]
        t["block"] = any(x in BLOCK_V for x in t["verdicts"].values())   # the latest verdict per role counts
        if v == "OWNER QUESTION":
            t["before_hold"] = t["state"]
            _to(t, "HOLD_OWNER", ev, "OWNER QUESTION from %s" % ev["role"])
            return
        if t["state"] == "AUDITING" and _audits_complete(t):
            _to(t, "AUDITED", ev, "BLOCK: revise job owed" if t["block"] else "all needed roles ended")
        return
    if e == "consolidate":
        if ev["md5"] != t["md5"]:
            raise Illegal("consolidate on %s, contract is %s" % (ev["md5"][:8], (t["md5"] or "-")[:8]))
        if s not in ("AUDITING", "AUDITED"):
            raise Illegal("consolidate in state %s" % s)
        if ev["verdict"] in ("ALL_PASS", "ALL_FOUR_PASS"):
            miss = [r for r in t["needed"] if r not in ("active", "code") and (t["passed"].get(r) != t["md5"] or
                    t["verdicts"].get(r) in BLOCK_V)]
            if miss:
                raise Illegal("ALL_PASS while %s have not passed on %s" % (miss, t["md5"][:8]))
            t["passed"]["active"] = t["md5"]
            _to(t, "CONSOLIDATED", ev)
        return
    if e == "signed":
        if s != "CONSOLIDATED":
            raise Illegal("signed in state %s" % s)
        _to(t, "SIGNED", ev)
        if not t.get("plan") and not t.get("code") and (t.get("no_run") or t.get("kind") in ("code", "theory")):
            if t.get("kind") == "theory":     # 2026-12-14 (D4.u1): the audited derivation is the result; its merge is a job
                t["merge_pending"] = t.get("md5")
            _to(t, "DONE", ev, ("decided from saved output %s (no run)" % t["no_run"]) if t.get("no_run")
                else "signed derivation with no run: merge into THEORY.md queued" if t.get("kind") == "theory"
                else "a code task whose signed contract needs no code and no run")
        return
    if e == "code":
        if s not in ("SIGNED", "CODE", "CODE_PASS", "INSTALLED", "CONSOLIDATED"):
            raise Illegal("code in state %s" % s)
        if ev.get("diff_md5") != t["diff_md5"]:
            t["diff_md5"], t["code_pass"], t["installed"] = ev.get("diff_md5"), None, None
        if t.get("code_pass") and t["code_pass"] == t["diff_md5"]:
            # 2026-12-14 (A4): a code round that restages the reviewed diff unchanged needs no new review; in CODE it
            # waited for a review job that already exists for that diff, and nothing queued one. Already installed:
            # straight back to INSTALLED (the install job for that diff exists too)
            if t.get("installed") == t["diff_md5"]:
                _to(t, "INSTALLED", ev, "code %s unchanged, reviewed and installed" % t["diff_md5"][:8])
            else:
                _to(t, "CODE_PASS", ev, "code %s unchanged from its passed review" % t["diff_md5"][:8])
            return
        _to(t, "CODE", ev)
        return
    if e == "code_pass":
        if s not in ("CODE", "SIGNED", "CONSOLIDATED", "CODE_PASS"):
            raise Illegal("code_pass in state %s" % s)
        t["diff_md5"] = t["diff_md5"] or ev["diff_md5"]
        if ev["diff_md5"] != t["diff_md5"]:
            raise Illegal("code_pass on diff %s, code is %s" % (ev["diff_md5"][:8], t["diff_md5"][:8]))
        t["code_pass"] = ev["diff_md5"]
        _to(t, "CODE_PASS", ev)
        return
    if e == "install":
        if s != "CODE_PASS" or ev["diff_md5"] != t["code_pass"]:
            raise Illegal("install of %s in state %s (reviewed %s)" % (ev["diff_md5"][:8], s, t["code_pass"]))
        t["installed"] = ev["diff_md5"]
        _to(t, "INSTALLED", ev)
        if not t.get("plan") and (t.get("kind") == "code" or t.get("no_run")):
            # 2026-12-14 (BENCH.f4): a code task, or one decided with no run, has nothing left after its install
            _to(t, "DONE", ev, "installed %s; no run in the plan" % ev["diff_md5"][:8])
        return
    if e in RUN_STATES_EV:
        lab = ev["label"]
        want = RUN_STATES[RUN_STATES_EV.index(e)]
        cur = t["runs"].get(lab)
        if e == "notice":
            ok_from = "INSTALLED" if t["code"] else "SIGNED"
            if t["state"] not in (ok_from, "RUNNING", "CODE_PASS" if not t["code"] else ok_from, "SIGNED", "INSTALLED",
                                  "CONSOLIDATED") or (t["code"] and not t["installed"] and not ev.get("replay")):
                raise Illegal("notice of %s in state %s" % (lab, t["state"]))
            plan = t["plan"] or list(t["runs"]) + [lab]
            for prev in plan[:plan.index(lab)] if lab in plan else []:
                if RUN_STATES.index(t["runs"].get(prev, "NOTICED")) < RUN_STATES.index("FACT"):
                    raise Illegal("run %s refused: earlier run %s lacks its FACT (step 15)" % (lab, prev))
                if str((t.get("exits") or {}).get(prev, "0")) != "0":
                    raise Illegal("run %s refused: earlier run %s exited %s; the plan stops there" % (lab, prev, t["exits"][prev]))
        else:
            if cur is None or RUN_STATES.index(want) != RUN_STATES.index(cur) + 1:
                raise Illegal("run %s: %s -> %s" % (lab, cur, want))
        t["runs"][lab] = want
        if t["state"] != "RUNNING":
            _to(t, "RUNNING", ev, "run %s %s" % (lab, want))
        plan = t["plan"] or list(t["runs"])
        if want == "FOLLOWED" and str((t.get("exits") or {}).get(lab, "0")) != "0":
            # 2026-12-14 (request c074, SWARM_SETUP L20): a planned label starts only after earlier ones exited 0, so a
            # non-zero exit stops the plan; the task is not DONE, its author revises (fix, new label) or closes it
            t["stopped"] = lab
            t["next"] = "plan stopped at %s (exit %s): revise the contract (fix, new label) or close" % (lab, t["exits"][lab])
        elif all(t["runs"].get(l) == "FOLLOWED" for l in plan) and not t.get("stopped"):
            _to(t, "DONE", ev, "every run of the plan FOLLOWED with exit 0")
        return
    if e == "hold":
        if not TRIGGER_RE.match(ev.get("trigger", "")):
            raise Illegal("HELD needs a machine TRIGGER, got %r" % ev.get("trigger"))
        t["hold"] = ev["trigger"]
        _to(t, "HELD", ev, ev["trigger"])
        return
    if e == "owner_answer":
        if s != "HOLD_OWNER":
            raise Illegal("owner_answer in state %s" % s)
        _to(t, t["before_hold"] or "AUDITED", ev, "owner answered (prompt %s)" % ev.get("prompt"))
        return
    if e == "close":
        if s not in ("DONE", "HELD"):
            raise Illegal("close from %s (only DONE or HELD)" % s)
        a = ev.get("artifacts") or {}
        if a.get("owner_rejected_plan") and a.get("owner_log"):
            _to(t, "CLOSED", ev, "owner-rejected plan: %s" % a["owner_log"])
            return
        need = ["setup", "replicated", "theory", "keep_open_fails", "owner_log"]
        miss = [k for k in need if not a.get(k)]
        if miss:
            t["missing"] = miss
            t["note"] = "on hold: inconclusive"
            t["history"].append({"from": s, "to": s, "ev": "close_refused", "why": "missing %s" % miss, "time": C.now()})
            return
        _to(t, "CLOSED", ev, "all five closure conditions")
        return
    raise Illegal("unknown event %s" % e)


RUN_STATES_EV = ["notice", "running", "ran", "scored", "recorded", "fact", "followed"]


def check_carried(roles, structural_areas):
    """CARRIED roles must exclude every role in any STRUCTURAL change's areas."""
    bad = sorted(set(roles) & set(structural_areas))
    return ["CARRIED carries %s, named in a STRUCTURAL change's areas" % bad] if bad else []


def check_changes(changes, hunks, new_lines):
    """changes: [(cls, a, b, areas)]; hunks: [(start, end)] line ranges in the new text; new_lines: list of str.
    Returns (problems, structural_areas).  Every hunk must lie in a declared range; a WORDING change touching a RUN:
    line, a number, a threshold/decision word or a cited path is reclassed STRUCTURAL (and is a problem)."""
    probs, areas = [], set()
    for (h0, h1) in hunks:
        if not any(a <= h0 and h1 <= b for _, a, b, _ in changes):
            probs.append("diff hunk L%d-L%d is in no declared CHANGES range" % (h0, h1))
    for cls, a, b, ar in changes:
        if cls == "WORDING":
            for i in range(a, b + 1):
                if i - 1 < len(new_lines) and any(rx.search(new_lines[i - 1]) for rx in WORDING_FORBIDDEN):
                    if any(h0 <= i <= h1 for h0, h1 in hunks):
                        probs.append("WORDING L%d-L%d touches L%d (%s): reclassed STRUCTURAL" % (a, b, i, new_lines[i - 1][:60]))
                        areas |= set(ar)
                        break
        else:
            areas |= set(ar)
    return probs, sorted(areas)


def hunks_of(old, new_text):
    import difflib
    sm = difflib.SequenceMatcher(None, old.split("\n"), new_text.split("\n"))
    return [(j1 + 1, max(j1 + 1, j2)) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]


# ---------------- replay from git history (committed notes only) ----------------
SIGN_RE = re.compile(r"^SIGN gate=(\S+) role=(\S+) rule=(\S+) verdict=(\S+) .*?contract_md5=([0-9a-f]{32})")
CARRIED_RE = re.compile(r"^CARRIED: ([0-9a-f]{32}) roles=([a-z,]+) \|")
SCORED_RE = re.compile(r"^SCORED: (\S+) \|")
CONTRACT_RE = re.compile(r"^CONTRACT: (\S+) md5 ([0-9a-f]{32})\s*$")


def events_from_history(tid, repo=None):
    repo = repo or C.repo()
    d = "bs_optimizer/active/gates/notes"
    commits = C.git("log", "--reverse", "--format=%h %ct", "--", "%s/%s_*.md" % (d, tid), cwd=repo).split("\n")
    seen, evs = set(), []
    for c in commits:
        if not c.strip():
            continue
        h, ct = c.split()
        files = C.git("ls-tree", "--name-only", h, d + "/", cwd=repo).split("\n")
        mine = sorted(f for f in files if re.search(r"/%s_[a-z]+\.md$" % re.escape(tid), f))
        mine.sort(key=lambda f: f.endswith("_active.md"))      # audits before the consolidation of the same commit
        for f in mine:
            txt = C.git("show", "%s:%s" % (h, f), cwd=repo, check=False)
            for line in txt.split("\n"):
                key = (f, line)
                if key in seen:
                    continue
                m, mc, ms, mk = SIGN_RE.match(line), CARRIED_RE.match(line), SCORED_RE.match(line), CONTRACT_RE.match(line)
                if not (m or mc or ms or mk):
                    continue
                seen.add(key)
                if mk:
                    evs.append({"ev": "contract_line", "md5": mk.group(2), "src": h, "time": int(ct)})
                elif mc:
                    evs.append({"ev": "carried", "md5": mc.group(1), "roles": mc.group(2).split(","), "src": h, "time": int(ct)})
                elif ms:
                    evs.append({"ev": "scored_line", "label": ms.group(1), "src": h, "time": int(ct)})
                else:
                    gate, role, rule, verdict, md5 = m.groups()
                    if gate != tid:
                        continue
                    if rule == "CONSOLIDATED":
                        evs.append({"ev": "consolidate", "verdict": verdict, "md5": md5, "src": h, "time": int(ct)})
                    elif role == "code" and rule == "CODE":
                        evs.append({"ev": "code_pass_line", "verdict": verdict, "md5": md5, "src": h, "time": int(ct)})
                    elif rule == "ROW":
                        evs.append({"ev": "audit", "role": role, "verdict": verdict, "md5": md5, "src": h, "time": int(ct)})
    return evs


def replay(tid, repo=None):
    """Feed committed history into the machine.  Contract md5s come from the audits (a new md5 = a contract event)."""
    evs = events_from_history(tid, repo)
    t = new(tid, code=any(e["ev"] == "code_pass_line" for e in evs))
    out = []
    for e in evs:
        try:
            if e["ev"] in ("audit", "consolidate") and e["md5"] != t["md5"]:
                if e["md5"] in [h.get("md5") for h in out if h.get("md5")] and e["md5"] != t["md5"]:
                    out.append({"ev": "stale", "md5": e["md5"]})
                    continue           # a late audit of an older text: recorded as stale (G3), no state change
                apply(t, {"ev": "contract", "md5": e["md5"], "src": e["src"], "time": e["time"]})
                out.append({"ev": "contract", "md5": e["md5"]})
            if e["ev"] == "contract_line":
                if e["md5"] not in [h.get("md5") for h in out if h.get("md5")]:
                    apply(t, {"ev": "contract", "md5": e["md5"], "src": e["src"], "time": e["time"]})
                    out.append({"ev": "contract", "md5": e["md5"]})
                continue
            if e["ev"] == "carried":
                apply(t, e)
            elif e["ev"] == "audit":
                apply(t, e)
            elif e["ev"] == "consolidate":
                if t["state"] in ("AUDITING", "AUDITED"):
                    apply(t, e)
                    apply(t, {"ev": "signed", "src": e["src"], "time": e["time"]})   # sign.py runs at consolidation
            elif e["ev"] == "code_pass_line" and e["verdict"] == "PASS" and e["md5"] == t["md5"]:
                if t["state"] in ("SIGNED", "CODE", "CODE_PASS"):
                    apply(t, {"ev": "code", "diff_md5": e["src"], "src": e["src"]})
                    apply(t, {"ev": "code_pass", "diff_md5": e["src"], "src": e["src"]})
            out.append({"ev": e["ev"], "state": t["state"]})
        except Illegal:
            break
    return t


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "show":
        print(load(argv[1]))
        return 0
    if argv[0] == "replay":
        t = replay(argv[1])
        for h in t["history"]:
            print("%-12s -> %-12s %s %s" % (h["from"], h["to"], h["ev"], h["why"][:90]))
        print("FINAL %s %s md5=%s block=%s" % (t["id"], t["state"], (t["md5"] or "-")[:8], t["block"]))
        if "--expect" in argv:
            want = argv[argv.index("--expect") + 1]
            return 0 if t["state"] == want else 1
        return 0
    if argv[0] == "--selftest":
        return subprocess.call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests", "test_tasks.py")])
    print("tasks.py: unknown argument %s (see --help)" % argv[0], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
