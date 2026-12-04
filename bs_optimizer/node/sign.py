#!/usr/bin/env python3
"""Format SIGN / CARRIED / QUOTE lines for a gate note (rev6, MACHINERY gate_format).  A formatter only: the caller states the
role, rule, verdict, signer and items; the script fills the fields the gate computes (contract_md5, runs=, bench_tree=,
uses=, carried=) with the installed gate's own functions, checks each QUOTE text the way the gate does, and prints the
lines (or appends them to the role's own note with --append).  It never chooses a verdict and never writes into another
role's note.

  python3 bs_optimizer/node/sign.py --gate ID --role ROLE --by ID [--append]
      [--sign RULE=VERDICT:items,items ...]       one or more SIGN lines (e.g. R-H00=PASS:R-H00,R-H0p)
      [--carried-line ROLES "REASON"]              active role only: a CARRIED line for the current contract md5, placed
                                                    before the SIGN lines; their carried= then equals ROLES
      [--quote FILE "TEXT" ...]                    QUOTE lines; TEXT must be found (normalised) in FILE at HEAD
      [--runs LABEL,...]                           optional: assert these RUN labels exist in the active note
      [--uses FILE,...]                            code role: assert this equals the code note's USES set
      [--from-head]                                read the notes from HEAD instead of the working tree

Fields, as gate_check.py (rev5/rev6) reads them:
  contract_md5  md5 of the contract named by the active note's last CONTRACT line (the file at HEAD; it must be committed
                and equal to the working copy)
  runs=         gate_check.runs_md5(run_lines(active), plan_lines(active)) -- on (active, R-H00) and (code, CODE) only
  bench_tree=   the code note's last BENCH_TREE line -- on (code, CODE) only
  uses=         md5 of the code note's sorted USES set -- on (code, CODE) only, when a USES line exists
  carried=      active role only: the roles of the active note's last CARRIED line for the current md5 (or --carried-line)
Exit 0 and the lines on stdout; exit 2 with the reason on stderr.
"""
import argparse, hashlib, importlib.util, os, re, subprocess, sys

REPO = os.environ.get("SIGN_REPO") or os.path.expanduser("~/Pushforward_hardness")   # tests set SIGN_REPO to a clone
BSO = os.path.join(REPO, "bs_optimizer")
ROLES = ("closed", "theory", "knowledge", "active", "code")
RULES = {"closed": {"R-H0c", "ROW"}, "theory": {"R-H0a", "ROW"}, "knowledge": {"R-H0b", "ROW"},
         "active": {"R-H00", "ROW", "CONSOLIDATED"}, "code": {"CODE"}}


def die(msg):
    sys.stderr.write("SIGN.PY: %s\n" % msg)
    sys.exit(2)


def load_gate():
    p = os.environ.get("SIGN_GATE") or os.path.join(BSO, "bench/gate_check.py")   # tests point SIGN_GATE at the staged rev6
    spec = importlib.util.spec_from_file_location("gate_check_for_sign", p)
    G = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(G)
    G.REPO = REPO
    return G


def git_show(rel):
    p = subprocess.run(["git", "-C", REPO, "show", "HEAD:" + rel], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return p.stdout if p.returncode == 0 else None


def note_text(rel, from_head):
    if from_head:
        raw = git_show(rel)
        return raw.decode("utf-8") if raw is not None else ""
    full = os.path.join(REPO, rel)
    return open(full, encoding="utf-8").read() if os.path.exists(full) else ""


SW = os.environ.get("SWARM_SW") or os.path.join(os.environ.get("SCRATCH", "/pscratch/sd/c/cainslie"), "hn_logs/swarm")


def fl36_open_reviews(uses):
    """M1 (SPEC_r2 §2i (ii), owner Q2 "yes", ships ON; FAILURES FL36): no code sign while a code review of any file in its
    USES set is open.  "Open" = a code_review job in the dispatcher's queue, pending or running, whose read set names a
    USES file (fnmatch on repo-relative paths); the job doing this sign ($SWARM_JOB) is not counted.  Before the
    dispatcher exists there is no queue: say so on stderr (never a silent pass) and go on."""
    import fnmatch, glob, json
    qd = os.path.join(SW, "queue", "code")
    if not os.path.isdir(qd):
        print("sign.py: FL36 not checked: no dispatcher queue at %s (open code reviews cannot be seen)" % qd, file=sys.stderr)
        return
    me = os.environ.get("SWARM_JOB", "")
    rel = lambda p: os.path.relpath(p, REPO) if os.path.isabs(p) else p
    for st in ("pending", "running"):
        for jf in sorted(glob.glob(os.path.join(qd, st, "*.json"))):
            try:
                j = json.load(open(jf))
            except (OSError, ValueError) as e:
                die("FL36: cannot read queue job %s (%s): refusing rather than guessing" % (jf, e))
            if j.get("kind") != "code_review" or j.get("id") == me:
                continue
            hit = sorted(u for u in uses for g in j.get("read", []) if fnmatch.fnmatch(u, rel(g)) or u == rel(g))
            if hit:
                die("FL36: code review job %s (%s, task %s) is open on %s, which this sign's USES names; sign after it ends"
                    % (j.get("id"), st, j.get("task"), ",".join(sorted(set(hit)))))


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--gate", required=True)
    ap.add_argument("--role", required=True, choices=ROLES)
    ap.add_argument("--by", required=True)
    ap.add_argument("--sign", action="append", default=[])
    ap.add_argument("--carried-line", nargs=2, metavar=("ROLES", "REASON"))
    ap.add_argument("--quote", nargs=2, action="append", default=[], metavar=("FILE", "TEXT"))
    ap.add_argument("--runs")
    ap.add_argument("--uses")
    ap.add_argument("--from-head", action="store_true")
    ap.add_argument("--append", action="store_true")
    a = ap.parse_args(argv)
    G = load_gate()
    gid, role = a.gate, a.role
    if not re.match(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\Z", gid):
        die("bad gate id %r" % gid)
    by = G.signer(a.by)
    if not by:
        die("bad signer id %r" % a.by)
    notes = G.NOTES
    act_rel = "%s%s_active.md" % (notes, gid)
    own_rel = "%s%s_%s.md" % (notes, gid, role)
    A = note_text(act_rel, a.from_head)
    if not A:
        die("no active note %s" % act_rel)
    contract = G.first_word(G.last_line(A, "CONTRACT"))
    if not contract or not re.match(r"bs_optimizer/active/(?:inbox/)?[^/]+\.md\Z", contract):
        die("active note has no usable last CONTRACT line (%r)" % contract)
    raw = git_show(contract)
    if raw is None:
        die("contract %s is not committed at HEAD" % contract)
    full_c = os.path.join(REPO, contract)
    if not os.path.isfile(full_c) or open(full_c, "rb").read() != raw:
        die("contract %s: working copy differs from HEAD" % contract)
    cmd5 = hashlib.md5(raw).hexdigest()
    author = G.signer(G.first_word(G.last_line(A, "AUTHOR")) or "")
    if author and G.name_of(author) == G.name_of(by):
        die("signer %s is the task's AUTHOR (the author never signs)" % by)
    out = []
    # CARRIED line (active only)
    carried = None
    if a.carried_line:
        if role != "active":
            die("only the active role writes CARRIED lines")
        rl = [x for x in a.carried_line[0].split(",") if x]
        if not rl or "active" in rl or any(x not in ROLES for x in rl):
            die("CARRIED roles must be a non-empty subset of %s without 'active'" % ",".join(r for r in ROLES if r != "active"))
        if not a.carried_line[1].strip():
            die("CARRIED needs a reason")
        carried = ",".join(sorted(set(rl), key=ROLES.index))
        out.append("CARRIED: %s roles=%s | %s" % (cmd5, carried, a.carried_line[1].strip()))
    elif role == "active":
        for l in A.splitlines():
            m = re.match(r"CARRIED:[ \t]*([0-9a-f]{32})[ \t]+roles=([a-z,]+)[ \t]*\|[ \t]*\S", l)
            if m and m.group(1) == cmd5:
                carried = m.group(2)   # the gate compares sets; keep the line's own text
    # RUN digest
    runs = G.run_lines(A)
    rmd5 = G.runs_md5(runs, G.plan_lines(A))
    if a.runs:
        have = set(l_ for l_, _ in runs)
        miss = [x for x in a.runs.split(",") if x and x not in have]
        if miss:
            die("--runs labels not in the active note's RUN lines: %s" % ",".join(miss))
    # code fields
    tree = uses_md5 = None
    if role == "code":
        C = note_text("%s%s_code.md" % (notes, gid), a.from_head)
        tree = (G.last_line(C, "BENCH_TREE") or "").strip() or None
        uses_v = G.last_line(C, "USES")
        if uses_v is not None:
            declared = set(w.strip(",;") for w in uses_v.split() if w.strip(",;"))
            uses_md5 = hashlib.md5("\n".join(sorted(declared)).encode("utf-8")).hexdigest()
            if a.uses is not None and set(x for x in a.uses.split(",") if x) != declared:
                die("--uses differs from the code note's USES line")
            if any(re.match(r"CODE=", s_) for s_ in a.sign):
                fl36_open_reviews(declared)
        elif a.uses:
            die("--uses given but the code note has no USES line")
    # rubric ids
    rub = git_show(G.RUBRIC)
    rubric_ids = set(re.findall(r"\bR-[HS][0-9][0-9A-Za-z]*\+?", rub.decode("utf-8") if rub else ""))
    for spec_ in a.sign:
        m = re.match(r"([A-Za-z][A-Za-z0-9_-]*)=([A-Z][A-Z_]*):([A-Za-z0-9,+-]+)\Z", spec_)
        if not m:
            die("--sign must be RULE=VERDICT:item,item (verdict in capitals), got %r" % spec_)
        rule, verdict, items = m.groups()
        if rule not in RULES[role]:
            die("rule %s is not a gate key for the %s role (%s)" % (rule, role, ",".join(sorted(RULES[role]))))
        bad = [x for x in items.split(",") if x and x not in rubric_ids and not (
            re.match(r"(R-H[0-9]+)([a-z])-([a-z])\Z", x) and G.item_ok(x, rubric_ids, x))]
        if bad:
            die("items not in AUDIT_RUBRIC.md: %s" % ",".join(bad))
        f = ["SIGN gate=%s role=%s rule=%s verdict=%s by=%s contract_md5=%s" % (gid, role, rule, verdict, by, cmd5)]
        if role == "code" and rule == "CODE":
            if not tree:
                die("code note has no BENCH_TREE line")
            f.append("bench_tree=%s" % tree)
        if (role, rule) in (("active", "R-H00"), ("code", "CODE")) and runs:
            f.append("runs=%s" % rmd5)
        if role == "code" and rule == "CODE" and uses_md5:
            f.append("uses=%s" % uses_md5)
        if role == "active" and carried:
            f.append("carried=%s" % carried)
        f.append("items=%s" % items)
        line = " ".join(f)
        if not G.SIGN4.match(line):
            die("internal: formatted line does not parse as the gate's SIGN: %r" % line)
        out.append(line)
    for qf, qt in a.quote:
        raw = git_show(qf)
        if raw is None:
            die("quote file %s is not committed at HEAD" % qf)
        t = G.norm(qt)
        if len(t) < G.MIN_QUOTE:
            die("quote shorter than %d characters" % G.MIN_QUOTE)
        if t not in G.norm(raw.decode("utf-8", "replace")):
            die("quoted text not found (normalised) in %s at HEAD" % qf)
        if "\n" in qt:
            die("quote must be one line")
        out.append("QUOTE: %s | %s" % (qf, qt.strip()))
    if not out:
        die("nothing to write (give --sign, --carried-line or --quote)")
    if a.append:
        p = os.path.join(REPO, own_rel)
        if not os.path.exists(p):
            die("%s does not exist (create the note first)" % own_rel)
        prev = open(p, encoding="utf-8").read()
        with open(p, "a", encoding="utf-8") as fh:
            fh.write(("" if prev.endswith("\n") else "\n") + "\n".join(out) + "\n")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
