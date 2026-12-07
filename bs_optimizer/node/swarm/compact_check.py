#!/usr/bin/env python3
"""Mapping check for the experts' compact rule files (owner 2026-12-04, QN7: "if we can do this without lowering the
accuracy of the information, yes").

Full files: bs_optimizer/{CHARTER,SWARM_SETUP,AUDIT_RUBRIC,WORKER_GUIDE}.md.  Compact files:
bs_optimizer/compact/<NAME>.compact.md (what the experts read) and bs_optimizer/compact/HISTORY_MAP.md (never read by
experts: the full-text lines left out as history, each with a reason).
Every compact line that carries content ends with a source tag  {S: <NAME> L<a>[-L<b>][, L<c>...]}  naming the full-text
lines it carries.  HISTORY_MAP lines are  'DROPPED <NAME> L<a>[-L<b>] | <reason>'.
Checks (exit 1 on any failure):
  1. every non-blank, non-heading line of each full file is cited by >= 1 compact tag or a DROPPED line;
  2. every tag / DROPPED range lies inside the file and cites existing lines;
  3. no full-text line is both DROPPED and carried (a contradiction);
  4. each compact file's header line 'FROM: <NAME>.md md5 <md5>' equals the current full file (else: rebuild owed);
  5. the owner's goal (CHARTER §1, L5-L17) is carried with every quote of 20+ characters verbatim; elsewhere the compact
     form states rules and points to the full file, whose owner quotes win where they differ (compact header line
     'AUTHORITY: ...').
Prints sizes (full vs compact bytes) and per-file coverage.  Usage: compact_check.py [--repo R] [--help]
"""
import hashlib
import os
import re
import sys

NAMES = ["CHARTER", "SWARM_SETUP", "AUDIT_RUBRIC", "WORKER_GUIDE"]
TAG = re.compile(r"\{S: ([^}]*)\}\s*$")
RNG = re.compile(r"(?:(CHARTER|SWARM_SETUP|AUDIT_RUBRIC|WORKER_GUIDE) )?L(\d+)(?:-L?(\d+))?")
DROP = re.compile(r"^DROPPED (CHARTER|SWARM_SETUP|AUDIT_RUBRIC|WORKER_GUIDE) L(\d+)(?:-L?(\d+))? \| \S")
QUOTE = re.compile(r"\"([^\"]{20,})\"")


def ranges(spec, default):
    out = []
    for m in RNG.finditer(spec):
        name = m.group(1) or default
        a = int(m.group(2))
        b = int(m.group(3) or a)
        out.append((name, a, b))
    return out


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    repo = argv[argv.index("--repo") + 1] if "--repo" in argv else os.path.expanduser("~/Pushforward_hardness")
    B = os.path.join(repo, "bs_optimizer")
    probs = []
    full, carried, dropped = {}, {}, {}
    for n in NAMES:
        full[n] = open(os.path.join(B, n + ".md"), encoding="utf-8").read().split("\n")
        carried[n], dropped[n] = set(), set()
    compact_txt = {}
    for n in NAMES:
        cp = os.path.join(B, "compact", n + ".compact.md")
        if not os.path.exists(cp):
            probs.append("missing %s" % cp)
            continue
        txt = open(cp, encoding="utf-8").read()
        compact_txt[n] = txt
        md5 = hashlib.md5(open(os.path.join(B, n + ".md"), "rb").read()).hexdigest()
        m = re.search(r"^FROM: %s\.md md5 ([0-9a-f]{32})" % n, txt, re.M)
        if not re.search(r"^AUTHORITY: ", txt, re.M):
            probs.append("%s.compact.md has no AUTHORITY: line" % n)
        if not m or m.group(1) != md5:
            probs.append("%s.compact.md FROM md5 %s != current %s.md %s (rebuild owed)" % (n, m.group(1) if m else "-", n, md5))
        for i, line in enumerate(txt.split("\n"), 1):
            t = TAG.search(line)
            if not t:
                continue
            for name, a, b in ranges(t.group(1), n):
                if a < 1 or b > len(full[name]) or a > b:
                    probs.append("%s.compact L%d: tag %s L%d-L%d outside the file (%d lines)" % (n, i, name, a, b, len(full[name])))
                    continue
                carried[name].update(range(a, b + 1))
    hp = os.path.join(B, "compact", "HISTORY_MAP.md")
    for i, line in enumerate(open(hp, encoding="utf-8").read().split("\n") if os.path.exists(hp) else [], 1):
        m = DROP.match(line)
        if m:
            name, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
            if a < 1 or b > len(full[name]):
                probs.append("HISTORY_MAP L%d: range outside %s" % (i, name))
                continue
            dropped[name].update(range(a, b + 1))
        elif line.startswith("DROPPED"):
            probs.append("HISTORY_MAP L%d malformed: %s" % (i, line[:80]))
    for n in NAMES:
        miss, both = [], []
        for ln, line in enumerate(full[n], 1):
            s = line.strip()
            if not s or s.startswith("#") or re.match(r"^[-|: ]+$", s):
                continue
            if ln not in carried[n] and ln not in dropped[n]:
                miss.append(ln)
            if ln in carried[n] and ln in dropped[n]:
                both.append(ln)
            if ln in carried[n] and n in compact_txt and n == "CHARTER" and 5 <= ln <= 17:
                for q in QUOTE.findall(line):
                    if q.strip() not in compact_txt[n] and not any(q.strip() in t for t in compact_txt.values()):
                        probs.append("%s L%d: owner quote not verbatim in the compact form: \"%s...\"" % (n, ln, q[:50]))
        if miss:
            probs.append("%s: %d line(s) neither carried nor DROPPED: %s" % (n, len(miss), ",".join("L%d" % x for x in miss[:40])))
        if both:
            probs.append("%s: line(s) both carried and DROPPED: %s" % (n, ",".join("L%d" % x for x in both[:20])))
        fb = os.path.getsize(os.path.join(B, n + ".md"))
        cb = len(compact_txt.get(n, "").encode())
        print("%-13s full %6d B  compact %6d B (%3.0f%%)  carried %d lines, dropped %d" % (n, fb, cb, 100.0 * cb / fb if fb else 0,
                                                                                         len(carried[n]), len(dropped[n])))
    for p in probs:
        print("COMPACT:", p)
    print("COMPACT CHECK %s (%d problems)" % ("OK" if not probs else "FAIL", len(probs)))
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
