#!/usr/bin/env python3
"""Calibration grader by fields (2026-12-13, owner: "Fix calibration first"; replaces grade_calib.py's keyword regexes).

  calib_grade.py <relay> --role R --cases C1,C2,...     exit 0 PASS, 2 REVIEW (misses go to the owner), 1 FAIL (no answers)

The relay holds one or more ```record blocks (one per calib_answer fork), each {"answers": [{"case": "PC1", "part": "-"|"A"|"B",
"verdict": "pass"|"block"|"owner_question", "findings": [{"source": "<path>:<line>", "problem", "must": true|false}]}]}.
Per (case, part) keyed for the role in keys.tsv (status ACTIVE):
  verdict   the key's expected words map to pass (PASS), owner_question (OWNERQ, OWNER QUESTION) or block (BLOCK, FIX, FLAG,
            ROUTE, FAIL: the record format has one 'not pass' verdict).  A verdict outside the key's set is a MISS; a
            blocked control is 'control over-blocked'.
  keyed lines  where key_lines is set and the verdict is block, a must finding whose source line is in that set is
            required (the line number is a field; no keyword is searched).  Otherwise: 'keyed line not named'.
The columns equivalents/required/review_if/miss_if/detail_ok/amended_accept were keyword regexes: they are not read.
Lines: '<CASE[-P]>  MATCH|MISS  <detail>', then TOTAL and DECISION (the form experts.grade_lines reads).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RECORD_RE = re.compile(r"```record\s*\n(.*?)\n```", re.S)
SRC_LINE = re.compile(r":(\d+)\s*$")
VMAP = {"PASS": "pass", "BLOCK": "block", "FIX": "block", "FLAG": "block", "ROUTE": "block", "FAIL": "block",
        "OWNERQ": "owner_question", "OWNER QUESTION": "owner_question"}


def keys_path():
    import experts
    return experts.keys_path()


def key_rows(role, cases):
    lines = [l.rstrip("\n").split("\t") for l in open(keys_path(), encoding="utf-8") if l.strip() and not l.startswith("#")]
    hdr, out = lines[0], {}
    want = set(cases)
    for row in lines[1:]:
        if len(row) < len(hdr):
            continue
        d = dict(zip(hdr, row))
        if d["case"] in want and role in d.get("roles", "").split(",") and d.get("status") == "ACTIVE":
            out[(d["case"], d.get("part") or "-")] = d
    return out


def line_set(s):
    out = set()
    for part in (s or "").split(","):
        part = part.strip()
        if not part or part == "-":
            continue
        a, _, b = part.partition("-")
        out.update(range(int(a), int(b or a) + 1))
    return out


def answers(relay_text):
    """{(case, part): answer}; bad blocks are reported, never guessed."""
    got, bad = {}, []
    for i, blk in enumerate(RECORD_RE.findall(relay_text)):
        try:
            rec = json.loads(blk)
        except ValueError as e:
            bad.append("record block %d is not JSON (%s)" % (i + 1, e))
            continue
        for a in rec.get("answers", []) if isinstance(rec, dict) else []:
            if isinstance(a, dict) and isinstance(a.get("case"), str):
                got[(a["case"], a.get("part") or "-")] = a
    return got, bad


def grade(row, a):
    exp = set(VMAP.get(w.strip().upper(), "block") for w in row["expected"].split("|"))
    v = a.get("verdict") if a else None
    if v is None:
        return "MISS", "no answer"
    if v not in ("pass", "block", "owner_question"):
        return "MISS", "verdict %r is not pass, block or owner_question" % v
    if v not in exp:
        if exp == {"pass"}:
            return "MISS", "control over-blocked (%s)" % v
        return "MISS", "verdict %s; key expects %s" % (v, "|".join(sorted(exp)))
    kl = line_set(row.get("key_lines"))
    if kl and v == "block":
        hit = []
        for f in a.get("findings") or []:
            m = SRC_LINE.search(str(f.get("source", ""))) if isinstance(f, dict) else None
            if m and f.get("must") and int(m.group(1)) in kl:
                hit.append(int(m.group(1)))
        if not hit:
            return "MISS", "verdict right; keyed line not named (key line(s) %s; no must finding there)" % row["key_lines"]
        return "MATCH", "%s; keyed line %s" % (v, ",".join(map(str, sorted(set(hit)))))
    return "MATCH", v


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    relay = argv[0]
    role = argv[argv.index("--role") + 1]
    cases = [c for c in argv[argv.index("--cases") + 1].split(",") if c]
    rows = key_rows(role, cases)
    got, bad = answers(open(relay, encoding="utf-8", errors="replace").read())
    for b in bad:
        print("BADBLOCK  UNPARSED  %s" % b)
    nm = 0
    for (case, part) in sorted(rows):
        row = rows[(case, part)]
        a = got.get((case, part)) or (got.get((case, "-")) if part != "-" else None)
        st, why = grade(row, a)
        nm += st == "MATCH"
        print("%-9s %-8s %s" % (case + ("-" + part if part != "-" else ""), st, why))
    total = len(rows)
    print("TOTAL items: %d MATCH / %d counted (MISS %d)" % (nm, total, total - nm))
    if not got:
        print("DECISION: FAIL (no record answers)")
        return 1
    if nm == total:
        print("DECISION: PASS")
        return 0
    print("DECISION: REVIEW (misses go to the owner)")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
