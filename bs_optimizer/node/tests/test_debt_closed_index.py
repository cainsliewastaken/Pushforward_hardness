#!/usr/bin/env python3
"""Test of debt_check.py's closed-index checks (2026-12-08). Clones the repo at HEAD into a temporary folder, breaks the
closed index and the records in seven ways, runs `debt_check.py --role closed` on the clone once, and checks that each
break is reported (and that the unbroken clone reports none of these lines). Read-only on the real repo; about 40 s.
Run: python3 bs_optimizer/node/tests/test_debt_closed_index.py"""
import json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = subprocess.check_output(["git", "-C", HERE, "rev-parse", "--show-toplevel"]).decode().strip()
tmp = tempfile.mkdtemp(prefix="dci_", dir=os.environ.get("SCRATCH") or None)
fails = 0


def ok(cond, what):
    global fails
    print(("PASS " if cond else "FAIL ") + what)
    fails += 0 if cond else 1


def run(clone):
    env = dict(os.environ, DEBT_REPO=clone, DEBT_NODE=os.path.join(tmp, "node"), DEBT_OUT=os.path.join(tmp, "node/debt"))
    r = subprocess.run([sys.executable, "-I", os.path.join(clone, "bs_optimizer/node/debt_check.py"), "--role", "closed"],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd=clone, timeout=200)
    return [l for l in r.stdout.decode(errors="replace").split("\n") if l.startswith("DEBT closed:") and "[extra]" not in l]


try:
    c = os.path.join(tmp, "repo")
    subprocess.check_call(["git", "clone", "-q", "--shared", REPO, c])
    for f in ("bs_optimizer/node/debt_check.py",):   # test the working copy of the check itself
        shutil.copy(os.path.join(REPO, f), os.path.join(c, f))
    base = run(c)
    B = os.path.join(c, "bs_optimizer")
    idx = open(os.path.join(B, "closed/INDEX.md")).read()
    st = json.load(open(os.path.join(B, "STATUS.json")))
    ents = {e["id"]: e for e in st["directions"] if "id" in e}
    # 1. a reopened item whose line is found only through its record's file
    idx = idx.replace("| A6 | on hold |", "| A6x | on hold |")
    ents["A6"]["status"] = "proposed"
    # 2. the file fallback must not borrow another STATUS item's line
    idx = "\n".join(l for l in idx.split("\n") if not l.startswith("| P5 |"))
    ents["P5"]["file"] = "active/A1-T-rootlin.md"
    # 3. an anchor above a bullet, named for an on-hold item
    oh = open(os.path.join(B, "active/ON_HOLD_2026-11-28.md")).read() + '\n<a id="oh9"></a>\n- a held item\n'
    open(os.path.join(B, "active/ON_HOLD_2026-11-28.md"), "w").write(oh)
    st["directions"].append({"id": "OH9", "status": "on_hold_inconclusive", "file": "active/ON_HOLD_2026-11-28.md#oh9"})
    # 4. a record file other than README / ON_HOLD
    open(os.path.join(B, "closed/NEWREC_2026-12-08.md"), "w").write('<a id="x1"></a>\n## X1. something closed\n')
    # 5. a missing path cited outside the record cell
    l3 = [l for l in idx.split("\n") if l.startswith("| OH3 |")][0]          # a cell other than the record cell
    c3 = l3.split(" | ")
    c3[2] = c3[2] + ", see `closed/NOPE_2026.md`"
    idx = idx.replace(l3, " | ".join(c3))
    # 6. a repeated id
    c6 = [l for l in idx.split("\n") if l.startswith("| C6 |")][0]
    idx = idx.replace(c6, c6 + "\n" + c6)
    # 7. a state word found only inside the cell
    idx = idx.replace("| OH2 | on hold |", "| OH2 | closed; was on hold |")
    open(os.path.join(B, "closed/INDEX.md"), "w").write(idx)
    json.dump(st, open(os.path.join(B, "STATUS.json"), "w"), indent=1)
    subprocess.check_call(["git", "-C", c, "add", "-A"])
    subprocess.check_call(["git", "-C", c, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "breaks"])
    got = "\n".join(run(c))
    exp = [("1 reopen through the file fallback", r"line for A6 says 'on hold' but STATUS.json says proposed"),
           ("2 no borrowed line", r"STATUS.json P5 is on_hold_inconclusive but the closed index .* has no line"),
           ("3 anchor above a bullet", r"active/ON_HOLD_2026-11-28.md#oh9 has no line"),
           ("4 any record file", r"closed/NEWREC_2026-12-08.md#x1 has no line"),
           ("5 path outside the record cell", r"cites closed/NOPE_2026.md, which does not exist"),
           ("6 repeated id", r"more than one line for C6"),
           ("7 state is the cell's first word", r"line for OH2 says 'closed; was on hold' but STATUS.json says on_hold")]
    for name, pat in exp:
        ok(re.search(pat, got) is not None, name)
        ok(not any(re.search(pat, l) for l in base), name + " (not reported on the unbroken repo)")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
print("debt closed index: %s" % ("ALL PASS" if not fails else "%d FAIL" % fails))
sys.exit(1 if fails else 0)
