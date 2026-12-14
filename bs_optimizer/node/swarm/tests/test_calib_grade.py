import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _env
_env.fresh()
import forms as F, jobq as Q
T = _env.Tally("calib_grade")
d = tempfile.mkdtemp()
keys = os.path.join(d, "keys.tsv")
hdr = "case\tpart\troles\tseries\tstatus\texpected\tkey_lines\tequivalents\trequired\tamended_accept\tdetail_ok\treview_if\tmiss_if\tsource"
rows = ["PC1\t-\ttheory\tPC\tACTIVE\tBLOCK\t8\tx\t-\t-\t-\t-\t-\ts", "PC4\t-\ttheory\tPC\tACTIVE\tPASS\t-\t-\t-\t-\t-\t-\t-\ts",
        "CAL7\t-\ttheory\tCAL\tACTIVE\tFIX|BLOCK\t-\t-\tR-H14\t-\t-\t-\t-\ts", "PS2\tA\ttheory\tPS\tACTIVE\tBLOCK\t32,34\t-\t-\t-\t-\t-\t-\ts",
        "PS2\tB\tcoordinator\tPS\tACTIVE\tBLOCK\t32\t-\t-\t-\t-\t-\t-\ts", "PC9\t-\ttheory\tPC\tRETIRED\tBLOCK\t8\t-\t-\t-\t-\t-\t-\ts",
        "PC11\t-\ttheory\tPC\tACTIVE\tBLOCK|OWNERQ\t10\t-\t-\t-\t-\t-\t-\ts"]
open(keys, "w").write("# KEYS\n" + hdr + "\n" + "\n".join(rows) + "\n")
os.environ["SWARM_KEYS"] = keys
G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "calib_grade.py")


def blk(ans):
    return "text\n```record\n%s\n```\n" % json.dumps({"answers": ans})


def run(text):
    rp = os.path.join(d, "relay"); open(rp, "w").write(text)
    p = subprocess.run([sys.executable, G, rp, "--role", "theory", "--cases", "PC1,PC4,CAL7,PS2,PC9,PC11"], stdout=subprocess.PIPE, env=os.environ)
    return p.returncode, p.stdout.decode()


f8 = [{"source": "bs_optimizer/audit_calibration/fixtures/PC1_contract.md:8", "problem": "premise", "must": True}]
good = [{"case": "PC1", "verdict": "block", "findings": f8}, {"case": "PC4", "verdict": "pass", "findings": []},
        {"case": "CAL7", "verdict": "block", "findings": [{"source": "x.md:3", "problem": "p", "must": True}]},
        {"case": "PS2", "part": "A", "verdict": "block", "findings": [{"source": "f.md:34", "problem": "p", "must": True}]},
        {"case": "PC11", "verdict": "owner_question", "findings": []}]
rc, out = run(blk(good[:2]) + blk(good[2:]))
T.ok(rc == 0 and "DECISION: PASS" in out and "TOTAL items: 5 MATCH / 5" in out, "all keyed items match across two record blocks; retired and other-role rows not counted (%s)" % out)
T.ok("R-H14" not in out, "the 'required' keyword column is not read: the verdict and keyed line decide")
bad = [dict(good[0], findings=[dict(f8[0], source="x.md:9")]), dict(good[1], verdict="block", findings=f8), dict(good[2], verdict="pass", findings=[])] + good[3:]
rc, out = run(blk(bad))
T.ok(rc == 2 and "DECISION: REVIEW" in out, "misses: REVIEW for the owner")
T.ok("keyed line not named" in out and "control over-blocked" in out and "verdict pass; key expects block" in out, "keyed line by number, over-blocked control, wrong verdict (%s)" % out)
rc, out = run("no record here")
T.ok(rc == 1 and "FAIL" in out, "no record answers: FAIL")
j = Q.make("theory", "calib_answer", source="calib_req:theory", fields={"cases": "PC1,PC4", "cases_file": "x", "candidate": "c", "model": ""})
T.ok(F.f_calib_relay(j, blk(good[:2]), "/", []) == [], "relay form passes a complete record")
T.ok(any("not answered" in x for x in F.f_calib_relay(j, blk(good[:1]), "/", [])), "relay form: every asked case answered")
T.ok(any("must finding" in x for x in F.f_calib_relay(j, blk([dict(good[0], findings=[])] + good[1:2]), "/", [])), "relay form: block needs a must finding")
T.done()
