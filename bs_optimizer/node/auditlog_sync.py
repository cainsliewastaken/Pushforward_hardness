#!/usr/bin/env python3
"""Keep AUDIT_LOG.md complete: one line per committed gate SIGN line (charter §9: every audit verdict is
appended to AUDIT_LOG.md). The coordinator's job (SWARM_SETUP §0c).

  python3 bs_optimizer/node/auditlog_sync.py          # --check: print missing count, exit 1 if any
  python3 bs_optimizer/node/auditlog_sync.py --apply  # append the missing lines (then the coordinator commits)

Each appended line: `<commit date> | <role> (<signer>) | gate <ID> <rule> | <verdict> | sign:<md5[:10] of the SIGN line>`.
Only committed lines count (git blame); uncommitted SIGN lines are ignored until committed.
"""
import glob, hashlib, os, re, subprocess, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # wire: <repo>/bs_optimizer/node/
BSO = os.path.join(REPO, "bs_optimizer")
LOG = os.path.join(BSO, "AUDIT_LOG.md")


def blame(path):
    out = subprocess.run(["git", "-C", REPO, "blame", "--line-porcelain", "--", os.path.relpath(path, REPO)],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True).stdout
    sha, t = None, None
    for line in out.splitlines():
        if re.match(r"^[0-9a-f]{40} ", line):
            sha = line.split()[0]
        elif line.startswith("committer-time "):
            t = int(line.split()[1])
        elif line.startswith("\t"):
            if sha and not sha.startswith("0000000"):
                yield t, line[1:]


log = open(LOG, errors="replace").read()
have = set(re.findall(r"sign:([0-9a-f]{10})", log))
missing = []
SIGN_RE = re.compile(r"^SIGN gate=(\S+) role=(\S+) rule=(\S+) verdict=(\S+) by=(\S+)")
for p in sorted(glob.glob(os.path.join(BSO, "active/gates/notes/*.md"))):
    # r3b (debt_check run time): blame only a note that holds a SIGN line not yet in the log. A note whose SIGN lines
    # are all logged adds nothing below, so skipping its blame leaves the output unchanged (the blame of ~170 notes
    # took ~110 s of debt_check's 325 s; with the log in sync no note is blamed).
    if not any(SIGN_RE.match(l) and hashlib.md5(l.encode()).hexdigest()[:10] not in have
               for l in open(p, errors="replace").read().split("\n")):
        continue
    for t, line in blame(p):
        m = re.match(r"^SIGN gate=(\S+) role=(\S+) rule=(\S+) verdict=(\S+) by=(\S+)", line)
        if not m:
            continue
        h = hashlib.md5(line.encode()).hexdigest()[:10]
        if h in have:
            continue
        have.add(h)
        import time
        d = time.strftime("%Y-%m-%d %H:%M", time.localtime(t))
        missing.append((t, "%s | %s (%s) | gate %s %s | %s | sign:%s"
                        % (d, m.group(2), m.group(5), m.group(1), m.group(3), m.group(4), h)))
missing.sort()
if "--apply" in sys.argv and missing:
    with open(LOG, "a") as f:
        f.write("\n## Gate verdicts synced from committed SIGN lines (node/auditlog_sync.py)\n")
        for _, l in missing:
            f.write(l + "\n")
    print("AUDITLOG appended %d lines" % len(missing))
else:
    print("AUDITLOG %d committed SIGN lines missing from AUDIT_LOG.md" % len(missing))
    sys.exit(1 if missing else 0)
