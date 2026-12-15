import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
_env.fresh(repo=False)
import common as C, tasks as K
T = _env.Tally("tasks")
C.ensure_dirs()
# Expected replay states, written before the first replay run (2026-12-04):
# D4 was first written ("AUDITING", True, ...) from a partial read of its notes.  The first replay gave SIGNED on
# 7f2425ab (rev 2.5 ALL_FOUR_PASS, which the partial read missed) and STATUS.json says rev 2.6 (e906bb84, CARRIED
# closed,knowledge) is pending audit; the replay then gained CONTRACT: lines as contract events.  Corrected expectation:
# DRAFTED on e906bb84 with closed and knowledge carried (= STATUS 'contract_pending_audit').
EXPECT = {"D4": ("DRAFTED", False, ["CONSOLIDATED", "SIGNED", "CODE_PASS"]),
          # 2026-12-13: 796df37 committed BGPRIOR rev 5 (CONTRACT line md5 896046e1, unaudited): DRAFTED, no block
          "BGPRIOR": ("DRAFTED", False, []),
          # 2026-12-14: the pipeline audits of 01:59-02:05 (5781e01, 92da5b2, 016597e) appended CONTRACT lines of the new
          # BGKSTEP text, which the legacy replay reads as a new contract with no legacy verdicts yet: DRAFTED, no block
          "BGKSTEP": ("DRAFTED", False, [])}
M1, M2, M3 = "a" * 32, "b" * 32, "c" * 32


def ev(e, **k):
    k["ev"] = e
    return k


def illegal(t, e):
    try:
        K.apply(t, e)
        return False
    except K.Illegal:
        return t["state"] == "STUCK"


# full legal path, code task
t = K.new("X", code=True, plan=["r1", "r2"])
K.apply(t, ev("contract", md5=M1)); T.ok(t["state"] == "DRAFTED", "PROPOSED->DRAFTED")
for r in ("closed", "theory", "knowledge"):
    K.apply(t, ev("audit", role=r, verdict="PASS", md5=M1))
T.ok(t["state"] == "AUDITING", "DRAFTED->AUDITING")
K.apply(t, ev("audit", role="code", verdict="PASS", md5=M1)); K.apply(t, ev("audit", role="active", verdict="PASS", md5=M1))
T.ok(t["state"] == "AUDITED" and not t["block"], "AUDITING->AUDITED")
K.apply(t, ev("consolidate", verdict="ALL_PASS", md5=M1)); T.ok(t["state"] == "CONSOLIDATED", "->CONSOLIDATED")
K.apply(t, ev("signed")); T.ok(t["state"] == "SIGNED", "->SIGNED")
K.apply(t, ev("code", diff_md5="d1")); T.ok(t["state"] == "CODE", "->CODE")
K.apply(t, ev("code_pass", diff_md5="d1")); T.ok(t["state"] == "CODE_PASS", "->CODE_PASS")
t2 = dict(t, history=list(t["history"])); t2 = __import__("copy").deepcopy(t)
K.apply(t2, ev("code", diff_md5="d2")); T.ok(t2["code_pass"] is None and t2["state"] == "CODE", "code change voids 8-9")
T.ok(illegal(t2, ev("install", diff_md5="d1")), "install of the old diff refused (STUCK)")
K.apply(t, ev("install", diff_md5="d1")); T.ok(t["state"] == "INSTALLED", "->INSTALLED")
K.apply(t, ev("notice", label="r1")); T.ok(t["state"] == "RUNNING" and t["runs"]["r1"] == "NOTICED", "->NOTICED/RUNNING")
t3 = __import__("copy").deepcopy(t)
T.ok(illegal(t3, ev("notice", label="r2")), "run r2 refused while r1 lacks FACT")
for e in ("running", "ran", "scored", "recorded", "fact"):
    K.apply(t, ev(e, label="r1"))
T.ok(t["runs"]["r1"] == "FACT", "run steps 11-15")
t4 = __import__("copy").deepcopy(t)
T.ok(illegal(t4, ev("recorded", label="r1")), "run step backwards refused")
K.apply(t, ev("notice", label="r2"))
for e in ("running", "ran", "scored", "recorded", "fact", "followed"):
    K.apply(t, ev(e, label="r2"))
K.apply(t, ev("followed", label="r1"))
T.ok(t["state"] == "DONE", "all runs FOLLOWED -> DONE")
# CLOSED: each of the five missing
full = {"setup": "x", "replicated": "x", "theory": "x", "keep_open_fails": "x", "owner_log": "n=5"}
for k in full:
    tt = __import__("copy").deepcopy(t)
    a = dict(full); a.pop(k)
    K.apply(tt, ev("close", artifacts=a))
    T.ok(tt["state"] == "DONE" and tt["missing"] == [k] and tt["note"] == "on hold: inconclusive", "CLOSED refused without %s" % k)
tt = __import__("copy").deepcopy(t); K.apply(tt, ev("close", artifacts=full)); T.ok(tt["state"] == "CLOSED", "CLOSED with all five")
tt = __import__("copy").deepcopy(t); K.apply(tt, ev("close", artifacts={"owner_rejected_plan": 1, "owner_log": "n=9"})); T.ok(tt["state"] == "CLOSED", "owner-rejected plan closes on (5) alone")
T.ok(illegal(K.new("Y"), ev("close", artifacts=full)), "close from PROPOSED refused")
# HELD needs a machine trigger
h = __import__("copy").deepcopy(t)
T.ok(illegal(h, ev("hold", trigger="when theory is ready")), "prose hold refused")
h = __import__("copy").deepcopy(t); K.apply(h, ev("hold", trigger="label bgk_ce exists")); T.ok(h["state"] == "HELD", "machine TRIGGER hold")
# BLOCK -> revise -> new md5 voids audits; CARRIED valid / invalid
b = K.new("B")
K.apply(b, ev("contract", md5=M1))
for r, v in (("closed", "PASS"), ("theory", "FAIL"), ("knowledge", "PASS"), ("active", "PASS")):
    K.apply(b, ev("audit", role=r, verdict=v, md5=M1))
T.ok(b["state"] == "AUDITED" and b["block"], "BLOCK -> AUDITED with revise owed")
K.apply(b, ev("carried", md5=M2, roles=["closed", "knowledge"], structural_areas=["theory"]))
K.apply(b, ev("contract", md5=M2))
T.ok(b["passed"] == {"closed": M2, "knowledge": M2} and b["state"] == "DRAFTED", "md5 change voids all but carried roles (%s)" % b["passed"])
bb = K.new("BB"); K.apply(bb, ev("contract", md5=M1))
T.ok(illegal(bb, ev("carried", md5=M2, roles=["closed", "theory"], structural_areas=["theory"])), "CARRIED of a STRUCTURAL area refused")
K.apply(b, ev("audit", role="theory", verdict="PASS", md5=M2)); K.apply(b, ev("audit", role="active", verdict="PASS", md5=M2))
T.ok(b["state"] == "AUDITED" and not b["block"], "re-audit covers only rows not carried")
nb = K.new("NB"); K.apply(nb, ev("contract", md5=M1)); K.apply(nb, ev("audit", role="closed", verdict="PASS", md5=M1)); K.apply(nb, ev("contract", md5=M3))
T.ok(nb["passed"] == {}, "contract change without CARRIED voids every pass")
# stale audit (G3)
K.apply(nb, ev("audit", role="theory", verdict="PASS", md5=M1)); T.ok(nb["passed"] == {} and nb["history"][-1]["ev"] == "audit_stale", "audit on an old md5 does not count")
# OWNER QUESTION holds that task only
o1, o2 = K.new("O1"), K.new("O2")
for o in (o1, o2):
    K.apply(o, ev("contract", md5=M1))
K.apply(o1, ev("audit", role="closed", verdict="OWNER QUESTION", md5=M1))
K.apply(o2, ev("audit", role="closed", verdict="PASS", md5=M1))
T.ok(o1["state"] == "HOLD_OWNER" and o2["state"] == "AUDITING", "OWNER QUESTION holds only its task")
T.ok(illegal(__import__("copy").deepcopy(o1), ev("audit", role="theory", verdict="PASS", md5=M1)), "held task takes no other event")
K.apply(o1, ev("owner_answer", prompt=7)); T.ok(o1["state"] == "AUDITING", "owner answer releases the hold")
# consolidation refused without all passes; signed only after CONSOLIDATED
c = K.new("C"); K.apply(c, ev("contract", md5=M1)); K.apply(c, ev("audit", role="closed", verdict="PASS", md5=M1))
T.ok(illegal(c, ev("consolidate", verdict="ALL_PASS", md5=M1)), "ALL_PASS without theory/knowledge refused")
T.ok(illegal(K.new("S"), ev("signed")), "signed from PROPOSED refused")
# PARKED (owner 2026-12-14): park from any open state, events ignored, unpark only with a ledger row
pk = K.new("PK"); K.apply(pk, ev("contract", md5=M1))
T.ok(illegal(__import__("copy").deepcopy(pk), {"ev": "park"}), "park needs a reason")
K.apply(pk, {"ev": "park", "why": "no design row depends on it"})
T.ok(pk["state"] == "PARKED" and pk["before_park"] == "DRAFTED", "park keeps the state it left")
K.apply(pk, ev("audit", role="closed", verdict="PASS", md5=M1))
T.ok(pk["state"] == "PARKED" and pk["history"][-1]["why"].startswith("ignored"), "an event on a parked task is ignored and logged")
T.ok(illegal(__import__("copy").deepcopy(pk), {"ev": "unpark", "design": "x"}), "unpark needs a DS-<n> row")
K.apply(pk, {"ev": "unpark", "design": "DS-1"})
T.ok(pk["state"] == "DRAFTED" and pk["design"] == "DS-1" and pk["design_depth"] == 0, "unpark returns it under the row named")
# carry rules: hunks and WORDING
lines = ["intro", "RUN: x | ./run.sh", "the step uses 0.1", "plain words here", "more words"]
p, ar = K.check_changes([("WORDING", 4, 4, [])], [(4, 4)], lines); T.ok(not p, "WORDING on plain words ok")
p, ar = K.check_changes([("WORDING", 3, 3, ["theory"])], [(3, 3)], lines); T.ok(p and "theory" in ar, "WORDING touching a number reclassed STRUCTURAL")
p, ar = K.check_changes([("WORDING", 2, 2, ["code"])], [(2, 2)], lines); T.ok(p, "WORDING touching a RUN: line reclassed")
p, ar = K.check_changes([("STRUCTURAL", 2, 3, ["theory"])], [(5, 5)], lines); T.ok(p and "no declared" in p[0], "hunk outside declared ranges")
T.ok(K.hunks_of("a\nb\nc", "a\nB\nc") == [(2, 2)], "hunks_of")
# replay from committed history (live repo HEAD, read-only git)
os.environ["SWARM_REPO"] = os.environ.get("TASKS_REPLAY_REPO") or os.path.expanduser("~/Pushforward_hardness")
for tid, (st, blk, must) in EXPECT.items():
    r = K.replay(tid)
    seen = [h["to"] for h in r["history"]]
    T.ok(r["state"] == st and r["block"] == blk and all(m in seen for m in must),
         "replay %s: %s block=%s (expected %s block=%s, path has %s)" % (tid, r["state"], r["block"], st, blk, must))
# a non-zero exit stops the plan (request c074): not DONE, the next label is refused
_s = K.new("STP", plan=["sa", "sb"]); _s["state"] = "INSTALLED"
for e in ("notice", "running", "ran"):
    K.apply(_s, {"ev": e, "label": "sa"})
_s["exits"] = {"sa": "3"}
for e in ("scored", "recorded", "fact", "followed"):
    K.apply(_s, {"ev": e, "label": "sa"})
try:
    K.apply(_s, {"ev": "notice", "label": "sb"}); _ref = False
except K.Illegal:
    _ref = True
T.ok(_s.get("stopped") == "sa" and _s["state"] != "DONE" and _ref and "plan stopped at sa" in _s.get("next", ""),
     "exit 3 stops the plan: %s stopped=%s next refused=%s" % (_s["state"], _s.get("stopped"), _ref))
_s2 = K.new("STQ", plan=["qa"]); _s2["state"] = "INSTALLED"
for e in ("notice", "running", "ran"):
    K.apply(_s2, {"ev": e, "label": "qa"})
_s2["exits"] = {"qa": "0"}
for e in ("scored", "recorded", "fact", "followed"):
    K.apply(_s2, {"ev": e, "label": "qa"})
T.ok(_s2["state"] == "DONE", "exit 0 plan reaches DONE (%s)" % _s2["state"])
_cu = K.new("CU", code=True); _cu.update(state="SIGNED", diff_md5="d" * 32, code_pass="d" * 32)
K.apply(_cu, {"ev": "code", "diff_md5": "d" * 32, "src": "j", "time": 1})
T.ok(_cu["state"] == "CODE_PASS", "a code round restaging the passed diff goes to CODE_PASS (%s)" % _cu["state"])
K.apply(_cu, {"ev": "code", "diff_md5": "e" * 32, "src": "j2", "time": 2})
T.ok(_cu["state"] == "CODE" and _cu["code_pass"] is None, "a changed diff still needs review")
_ci = K.new("CI", code=True); _ci.update(state="CODE_PASS", kind="code", diff_md5="f" * 32, code_pass="f" * 32, plan=[])
K.apply(_ci, {"ev": "install", "diff_md5": "f" * 32, "src": "j", "time": 1})
T.ok(_ci["state"] == "DONE", "a code task with no run ends DONE at its install (%s)" % _ci["state"])
_ce = K.new("CE", code=True); _ce.update(state="CODE_PASS", kind="experiment", diff_md5="f" * 32, code_pass="f" * 32, plan=["r1"])
K.apply(_ce, {"ev": "install", "diff_md5": "f" * 32, "src": "j", "time": 1})
T.ok(_ce["state"] == "INSTALLED", "an experiment with runs stays INSTALLED")
_cv = K.new("CV", code=True); _cv.update(state="SIGNED", diff_md5="d" * 32, code_pass="d" * 32, installed="d" * 32)
K.apply(_cv, {"ev": "code", "diff_md5": "d" * 32, "src": "j", "time": 1})
T.ok(_cv["state"] == "INSTALLED", "restaged diff that is reviewed and installed goes to INSTALLED (%s)" % _cv["state"])
sys.exit(T.done())
