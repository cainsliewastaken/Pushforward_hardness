#!/usr/bin/env python3
"""Format check of one gate note before it is committed (owner 2026-11-30: format errors are fixed by a script, never by
an audit round). Read-only, seconds. Uses the installed gate's own patterns so the check matches what the gate parses.

  python3 bs_optimizer/node/note_lint.py bs_optimizer/active/gates/notes/<ID>_<role>.md

Only lines added since HEAD are checked (notes are append-only). Prints one 'LINT:' line per problem and 'LINT OK' (exit 0) or 'LINT FAIL' (exit 1). Checks: every SIGN line is column-0
and parses; gate= and role= match the file name; rule= is a known key for the role or a rubric id; items= are rubric
ids; contract_md5= is the current contract's md5 or carried by a CARRIED line (rev3); the signer is in AUDITORS.json for the
role and is not the AUTHOR; decorated or indented verdict keys (R-H0a:, ROW:, CONSOLIDATED: ...) are flagged; the note
has at least one QUOTE line and, if the active note has a DECISION, names that decision text.
"""
import hashlib, importlib.util, json, os, re, subprocess, sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
path = os.path.abspath(sys.argv[1])
# REPO is the note's own work tree (DEBTROUTE r3; coordinator fork diag_tf32_lint_1): a note in a clone, worktree or copy
# is linted against that tree's HEAD and that tree's gate_check, never against ~/Pushforward_hardness.
_top = subprocess.run(["git", "-C", os.path.dirname(path), "rev-parse", "--show-toplevel"], stdout=subprocess.PIPE,
                      stderr=subprocess.DEVNULL, universal_newlines=True)
_topd = _top.stdout.strip()
if _top.returncode or not _topd or subprocess.run(["git", "-C", _topd, "rev-parse", "--verify", "-q", "HEAD"],
                                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
    print("LINT FAIL: note not in a git work tree (cannot find HEAD)")
    sys.exit(1)
REPO = os.path.realpath(_topd)
BSO = os.path.join(REPO, "bs_optimizer")
spec = importlib.util.spec_from_file_location("gate_check", os.path.join(BSO, "bench/gate_check.py"))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
m = re.match(r"(.+)_(closed|theory|knowledge|active|code)\.md$", os.path.basename(path))
if not m:
    sys.exit("LINT FAIL: file name is not <ID>_<role>.md")
gid, role = m.group(1), m.group(2)
full = open(path, errors="replace").read()
probs = []
# append-only notes: check only what is added since HEAD (older lines are history the gate already reads by "last line")
rel = os.path.relpath(os.path.realpath(path), REPO)
head = subprocess.run(["git", "-C", REPO, "show", "HEAD:" + rel], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                      universal_newlines=True).stdout
if head and not full.startswith(head):
    probs.append("earlier lines changed: gate notes are append-only (only the coordinator relabels, on the signer's request)")
text = full[len(head):] if head and full.startswith(head) else full
offset = len(head.splitlines()) if head and full.startswith(head) else 0
act_p = os.path.join(BSO, "active/gates/notes/%s_active.md" % gid)
if role == "active":   # linting the active note itself: its own working-tree text
    A = full
else:   # M1 (SPEC_r3 D37; cam on DEBTROUTE r3): the active note as the gate reads it, at HEAD, never the working tree
    _ah = subprocess.run(["git", "-C", REPO, "show", "HEAD:" + os.path.relpath(act_p, REPO)], stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, universal_newlines=True)
    A = _ah.stdout if _ah.returncode == 0 else ""
    if _ah.returncode and os.path.exists(act_p):
        probs.append("the task's active note is not committed: the gate reads it at HEAD (commit it first)")
contract = (G.first_word(G.last_line(A, "CONTRACT")) or "") if A else ""
cmd5 = None
if contract and os.path.exists(os.path.join(REPO, contract)):
    cmd5 = hashlib.md5(open(os.path.join(REPO, contract), "rb").read()).hexdigest()
accepted = {cmd5} if cmd5 else set()
# rev3: an earlier-version SIGN counts only for roles listed in a 'CARRIED: <current md5> roles=..' line, on a committed
# version of a CONTRACT-named file that an allowed active signer (not the AUTHOR) bound with an active SIGN of this gate.
aud_all = json.load(open(os.path.join(BSO, "active/gates/AUDITORS.json")))
author0 = G.signer(G.first_word(G.last_line(A, "AUTHOR")) or "") if A else ""
if A and cmd5 and hasattr(G, "contract_versions"):
    # rev4: a CARRIED line counts only if an active SIGN of this gate on the CURRENT md5 (allowed, not the AUTHOR) follows it;
    # it may never list the active role.
    act_ok = set(G.signer(x) for x in aud_all.get("active", []))   # rev6: normalised
    ok_by = lambda by_: by_ in act_ok and not (author0 and G.name_of(by_) == G.name_of(author0))
    lines_ = A.splitlines()
    asigns = []
    for i_, l_ in enumerate(lines_):
        s4 = G.SIGN4.match(l_)
        if s4 and s4.group(1) == gid and s4.group(2) == "active":
            cr = s4.group(10) if len(s4.groups()) >= 11 else None   # rev5: carried=<roles> (absent in older gates)
            asigns.append((i_, s4.group(6), G.signer(s4.group(5)), frozenset(x for x in (cr or "").split(",") if x)))
    carried = set()
    for i_, l_ in enumerate(lines_):
        m_ = re.match(r"CARRIED:[ \t]*([0-9a-f]{32})[ \t]+roles=([a-z,]+)[ \t]*\|[ \t]*\S", l_)
        if m_ and m_.group(1) == cmd5:
            rl = set(m_.group(2).split(","))
            if "active" in rl:
                if role == "active":
                    probs.append("active note L%d: a CARRIED line may not list the active role" % (i_ + 1))
                continue
            if any(j_ > i_ and m5 == cmd5 and ok_by(by_) and cr == frozenset(rl) for j_, m5, by_, cr in asigns):
                carried |= rl
    if role in carried and role != "active":
        vers = G.contract_versions(re.findall(r"^CONTRACT(?:[ \t]*\([^)\n]{0,40}\))?[ \t]*:[ \t]*(\S+)", A, re.M))
        for _, m5, by_, _cr in asigns:
            if m5 in vers and ok_by(by_):
                accepted.add(m5)
rubric = set(re.findall(r"\bR-[HS][0-9][0-9A-Za-z]*\+?", open(os.path.join(BSO, "AUDIT_RUBRIC.md")).read()))
aud = json.load(open(os.path.join(BSO, "active/gates/AUDITORS.json")))
allowed = set(G.signer(x) for x in aud.get(role, []))   # rev6: ids normalised as the gate does (tmB -> tmb)
author = G.signer(G.first_word(G.last_line(A, "AUTHOR")) or "") if A else ""
keys = set(k for k, _ in G.NOTE_REQ.get(role, []))
# rev3 (coordinator 2026-11-30: a fork committed binding lines with unrendered template text into D1_closed.md):
# an added column-0 binding line must not hold a template placeholder ({sq}, {C}, {dec}, {K % (, %(name)s ...).
PLACEHOLDER = re.compile(r"(?<![A-Za-z0-9\\^_}])\{[A-Za-z_]\w*(?:\}|\s*%\s*\(|\[|\.|:)|%\([A-Za-z_]\w*\)[sdfr]")
BINDKEYS = {"QUOTE", "DECISION", "CONTRACT", "AUTHOR", "SCORED", "CARRIED", "RUN", "USES", "PLAN", "PASSMARK", "PLANLOG",
            "ROW", "VERDICT", "CONSOLIDATED", "BENCH_TREE", "CODE"} | set(k for k, _ in G.NOTE_REQ.get(role, []))
for i, l in enumerate(text.splitlines(), offset + 1):
    k0 = re.match(r"([A-Za-z][A-Za-z0-9_-]*)(?:[ \t]*\([^)\n]{0,40}\))?[ \t]*:", l)
    if (l.startswith("SIGN ") or (k0 and k0.group(1) in BINDKEYS)) and PLACEHOLDER.search(l):
        probs.append("L%d: unrendered template placeholder %r in a binding line: %r" % (i, PLACEHOLDER.search(l).group(0), l[:90]))
    if l.lstrip().startswith("SIGN"):
        s = G.SIGN4.match(l)
        if not s:
            probs.append("L%d: malformed or indented SIGN line (column 0, gate syntax): %r" % (i, l[:90])); continue
        g_, r_, rule, verdict, by, c5 = s.group(1), s.group(2), s.group(3), s.group(4), s.group(5), s.group(6)
        items = s.groups()[-1]   # items= is the last field in v5.1 and rev3
        if g_ != gid or r_ != role:
            probs.append("L%d: SIGN gate=%s role=%s in %s_%s.md" % (i, g_, r_, gid, role))
        if rule not in keys:
            probs.append("L%d: rule=%s is not a gate key for the %s role (%s); write other checks as plain text" % (i, rule, role, ",".join(sorted(keys))))
        if accepted and c5 not in accepted:
            probs.append("L%d: contract_md5=%s is not the current contract (%s) and no CARRIED line carries this role from an active-bound earlier version" % (i, c5, cmd5))
        if G.signer(by) not in allowed:
            probs.append("L%d: signer %s is not in AUDITORS.json for %s" % (i, by, role))
        if author and G.name_of(G.signer(by)) == G.name_of(author):
            probs.append("L%d: signer %s is the AUTHOR" % (i, by))
        if items:
            # rev2 (G2 fix 8): range items (R-H0a-c) as the gate's item_ok accepts them
            bad = [x for x in items.split(",") if x and x not in rubric and not (
                re.match(r"(R-H[0-9]+)([a-z])-([a-z])\Z", x) and G.item_ok(x, rubric, x))]
            if bad:
                probs.append("L%d: items= has non-rubric ids %s" % (i, ",".join(bad)))
    for k in keys | {"CONTRACT", "DECISION", "AUTHOR", "SCORED"}:
        if re.match(r"[ \t>*#-]+\**%s\**[ \t]*:" % re.escape(k), l):
            probs.append("L%d: decorated or indented '%s:' line (the gate reads column-0 lines only): %r" % (i, k, l.strip()[:70]))
if not re.search(r"^QUOTE:", full, re.M):
    probs.append("no column-0 'QUOTE: <repo file> | <40+ chars>' line")
dec = G.norm(G.unquote(G.last_line(A, "DECISION") or "")) if A else ""
if dec and role != "active" and dec not in G.norm(full):
    probs.append("does not name the task's DECISION text (copy the active note's DECISION line)")
for p_ in probs:
    print("LINT: " + p_)
print("LINT OK" if not probs else "LINT FAIL (%d)" % len(probs))
sys.exit(1 if probs else 0)
