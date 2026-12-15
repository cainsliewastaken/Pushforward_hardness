#!/usr/bin/env python3
"""Output-form validators (SPEC_r2 §2b.8 = r1 §2b.7 + r2; r3 §2d.6 propose_next).  One validator per form id.

validate(job, text, repo) -> list of problems (empty = valid).  `text` is the fork's final reply (claude -p json
`result`).  Gate notes the job wrote are also run through node/note_lint.py.  Checks done here:
  all forms: request-like prose with an empty outbound block is bad_form (CS12); an outbound block must parse;
             a rule-text output citing an FL marked "awaiting owner" in FAILURES is refused (A30).
  followup:  'unfiled by choice' refused; a hold needs a machine TRIGGER (r2 §2d.3); a claim of absence needs
             'GREP: <regex> -- <paths>', re-run here; a number needs 'SRC: <path>:<line>'.
  fact:      every number cited carries 'SRC: <path>:<line>' and the number is at that line.
  audit_note: column-0 verdict line; contract_md5 equals the job's md5; code roles carry 'CODE:' or 'CODE: NONE'.
  propose_next: 'NOTHING: <reason>' alone, or PROPOSE lines naming files in the job's write set.
  update_ack: 'UPDATED <commit> <files>' (the transcript Read check is in swarmd).
  owner_reply_record: the CHARTER diff is exactly the quote line plus the generated context line.
  revise:    CHANGES lines '<STRUCTURAL|WORDING> L<a>-L<b> areas=<roles> | <reason>' (diff check in tasks.py).
Usage: forms.py --help | <form> <job.json> <reply.txt>
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

OUTBOUND_RE = re.compile(r"```outbound\s*\n(.*?)\n```", re.S)
REQUESTISH = re.compile(r"\bplease (run|check|send)\b|\bREQUEST\b|\bask (the )?(coordinator|theory|knowledge|closed|active|code)\b", re.I)
GREP_RE = re.compile(r"^GREP: (\S.*) -- (\S+( \S+)*)$", re.M)
SRC_RE = re.compile(r"SRC: ([^:\s]+):(\d+)")
TRIGGER_RE = re.compile(r"^TRIGGER: (label \S+ exists|file \S+ exists|task \S+ state \S+|date \d{4}-\d{2}-\d{2}|fact F\S+ exists)\s*$", re.M)
NUM_RE = re.compile(r"(?<![\w.:/-])[-+]?\d+\.\d+(?:[eE][-+]?\d+)?(?![\w.])|(?<![\w.:/-])\d+(?:[eE][-+]?\d+)(?![\w.])")
CHANGES_RE = re.compile(r"^CHANGES: (STRUCTURAL|WORDING) L(\d+)-L(\d+) areas=([a-z,]*) \| \S.*$")
PROPOSE_RE = re.compile(r"^PROPOSE: (\S+) \| (\S+) \| (\S.*?) \| (\S+)\s*$")
VERDICT_RE = re.compile(r"^(SIGN|VERDICT|RULE|ALL_PASS|ALL_FOUR_PASS|BLOCK|OWNER QUESTION|KEEP-OPEN (HOLDS|FAILS))\b", re.M)
OUT_KINDS = ("request", "followup", "owner_question", "contradicts", "owed")


OUT_KEYS = {"kind", "text", "role", "task", "item", "target"}


def outbound(text):
    """Parse the fenced outbound JSON block.  Returns (items, problem)."""
    m = OUTBOUND_RE.search(text or "")
    if not m:
        return [], None
    try:
        items = json.loads(m.group(1))
    except ValueError as e:
        return [], "outbound block is not JSON: %s" % e
    if not isinstance(items, list):
        return [], "outbound block must be a JSON list"
    for it in items:
        if not isinstance(it, dict) or it.get("kind") not in OUT_KINDS or not isinstance(it.get("text"), str):
            return [], "outbound item needs kind in %s and text: %r" % (OUT_KINDS, it)
        bad = sorted(set(it) - OUT_KEYS)
        if bad:     # 2026-12-14: 'to' was ignored and the item went to the default role
            return [], "outbound item has unknown keys %s (allowed: %s)" % (bad, ", ".join(sorted(OUT_KEYS)))
    return items, None


def _rd(repo, path):
    try:
        with open(os.path.join(repo, path), encoding="utf-8", errors="replace") as f:
            return f.read().split("\n")
    except OSError:
        return None


def check_src(text, repo):
    probs = []
    for line in (text or "").split("\n"):
        nums = NUM_RE.findall(line)
        if not nums or line.startswith(("GREP:", "SRC:", "TRIGGER:", "CHANGES:", "UPDATED")):
            continue
        srcs = SRC_RE.findall(line)
        if not srcs:
            probs.append("number without SRC: %s" % line[:120])
            continue
        for path, ln in srcs:
            L = _rd(repo, path)
            if L is None or int(ln) < 1 or int(ln) > len(L):
                probs.append("SRC %s:%s does not exist" % (path, ln))
                continue
            for n in nums:
                if n not in L[int(ln) - 1]:
                    probs.append("number %s not at %s:%s" % (n, path, ln))
    return probs


def check_grep(text, repo):
    probs = []
    for m in GREP_RE.finditer(text or ""):
        rx, paths = m.group(1), m.group(2).split()
        r = subprocess.run(["grep", "-rEn", "--", rx] + paths, cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if r.returncode == 0:
            probs.append("GREP claims absence but matches: %s" % r.stdout.decode(errors="replace").split("\n")[0][:120])
        elif r.returncode > 1:
            probs.append("GREP did not run: %s" % r.stderr.decode(errors="replace")[:120])
    return probs


def lint_notes(job, repo):
    probs = []
    for w in job["write"]:
        if re.search(r"active/gates/notes/[^/]+\.md$", w) and os.path.exists(os.path.join(repo, w)):
            r = subprocess.run([sys.executable, os.path.join(repo, "bs_optimizer/node/note_lint.py"), os.path.join(repo, w)],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=repo)
            out = r.stdout.decode(errors="replace")
            last = out.strip().split("\n")[-1] if out.strip() else "(no output)"
            if "LINT OK" not in last:
                # 2026-12-14: the LINT: lines are what a retry must fix; 7 audits were held after a retry that only saw
                # "LINT FAIL (1)"
                why = [l[5:].strip()[:220] for l in out.split("\n") if l.startswith("LINT:")][:6]
                probs.append("note_lint %s: %s%s" % (w, last[:60], (": " + " | ".join(why)) if why else ""))
    return probs


def awaiting_owner_fls(repo):
    out = set()
    for f in ("bs_optimizer/FAILURES.md", "bs_optimizer/active/FAILURES.md"):
        for l in _rd(repo, f) or []:
            m = re.match(r"^#+\s*(FL\d+)\b.*awaiting owner", l, re.I)
            if m:
                out.add(m.group(1))
    return out


# 2026-12-13: a calibration answer's verdict may be 'OWNER QUESTION' or name a request; it is graded, never routed,
# so the outbound and request-prose checks do not apply (two coordinator batches were held on them).
CALIB_FORMS = ("calib_relay", "calib_review")


def validate(job, text, repo=None):
    repo = repo or C.repo()
    form = job["output"]
    text = text or ""
    probs = []
    items, bad = outbound(text)
    if bad and form not in CALIB_FORMS:
        probs.append(bad)
    # 2026-12-13 (owner: "the dispatcher should be checking a set of variables ... why is it doing a search over a
    # bunch of text?"): requests travel only in the outbound block; prose is not searched for request words (CS12 off).
    if any(w.endswith(("CHARTER.md", "SWARM_SETUP.md", "AUDIT_RUBRIC.md", "WORKER_GUIDE.md")) for w in job["write"]):
        for fl in awaiting_owner_fls(repo):
            if re.search(r"\b%s\b" % fl, text):
                probs.append("rule text cites %s, which awaits the owner (A30)" % fl)
    f = FORMS.get(form)
    if f is None:
        probs.append("unknown form %s" % form)
    else:
        probs += f(job, text, repo, items)
    return probs


def holds(text):
    """A hold is the kind field of a FOLLOW-UP line ('-> trigger: ...'), nothing else.  2026-12-13: the word 'hold'
    anywhere in the prose failed 8 of 38 follow-ups whose FOLLOW-UP line was '-> answered' (owner: check variables,
    not text)."""
    return any(k.lower().startswith(("trigger", "hold")) for k in re.findall(r"^FOLLOW-UP: \S+ -> (\S+)", text, re.M))


def f_followup(job, text, repo, items):
    p = []
    if re.search(r"unfiled by choice", text, re.I):
        p.append("'unfiled by choice' is refused (C7)")
    if not items and not re.search(r"^FOLLOW-UP: \S+ -> \S", text, re.M):
        p.append("followup needs an outbound block or a line 'FOLLOW-UP: <task id> -> answered: <file or commit>' "
                 "(or -> contract / assignment / declined: / trigger:) at column 0")
    if holds(text) and not TRIGGER_RE.search(text):
        p.append("a hold needs a machine TRIGGER line")
    # absence claims are no longer searched for in prose (owner 2026-12-13); a GREP line given is still re-run
    return p + check_grep(text, repo) + check_src(_strip(text), repo)


def _strip(text):
    return OUTBOUND_RE.sub("", text)


FACT_RE = re.compile(r"^FACT: ([A-Z]+\d+[A-Za-z]?) \| (\S+)\s*$", re.M)
KANSWER_RE = re.compile(r"^(?:NOT-A-RESULT|NOT-NEW)[ \t]*:[ \t]*([^\s|]+)[ \t]*\|[ \t]*\S", re.M)   # = bench/gate_check.py KANSWER


def _names(text, ident):
    """Whole-token test of bench/gate_check.py knowledge_cites (a log name after the id still cites it)."""
    return re.search(r"(?<![A-Za-z0-9_.-])%s(?=\Z|[^A-Za-z0-9_.-]|[.-](?:\Z|[^A-Za-z0-9_])|\.(?:log|txt|json|out|csv|md)\b)"
                     % re.escape(ident), text) is not None


def f_fact(job, text, repo, items):
    """Checked by the record block's fields (runrec.validate_fact): outcome, facts with sourced values and their
    knowledge/facts/<ID>.md files, differences with their cover, closed items (2026-12-13: no reply-text patterns)."""
    import runrec
    return runrec.validate(job, text) + lint_notes(job, repo)


def f_audit(job, text, repo, items):
    p = []
    if not VERDICT_RE.search(text):
        p.append("no column-0 verdict line")
    md5 = job["fields"].get("md5")
    m = re.search(r"contract_md5=([0-9a-f]+)", text)
    if md5 and md5 != "-" and job["kind"] != "code_review" and (not m or not md5.startswith(m.group(1)[:8]) and not m.group(1).startswith(md5[:8])):
        p.append("contract_md5 missing or not the job's md5 %s" % md5)
    if job["role"] == "code" and not re.search(r"^CODE: \S", text, re.M):
        p.append("code role needs 'CODE: <...>' or 'CODE: NONE'")
    return p + lint_notes(job, repo) + check_grep(text, repo)


def f_propose(job, text, repo, items):
    lines = [l for l in _strip(text).strip().split("\n") if l.strip()]
    if len(lines) == 1 and re.match(r"^NOTHING: \S", lines[0]):
        return []
    props = [PROPOSE_RE.match(l) for l in lines if l.startswith("PROPOSE:")]
    if not props:
        return ["propose_next: neither 'NOTHING: <reason>' alone nor PROPOSE lines"]
    p = []
    for m in props:
        if not m:
            p.append("malformed PROPOSE line")
        elif m.group(4) not in job["write"]:
            p.append("PROPOSE names %s, not in the job's write set" % m.group(4))
        elif not os.path.exists(os.path.join(repo, m.group(4))):
            p.append("PROPOSE names %s, which the job did not write" % m.group(4))
        else:
            # owner 2026-12-14: every proposal serves a row of the design ledger, or proposes a new one
            d = re.match(r"^(DS-\d+|DS-new):\s*\S", m.group(3))
            if not d:
                p.append("PROPOSE '%s': the what must start 'DS-<n>: ' (a row of %s) or 'DS-new: <change>'" % (m.group(3)[:60], C.DESIGN_FILE))
            elif d.group(1) != "DS-new" and d.group(1) not in C.design_ids():
                p.append("PROPOSE names %s, which is not a row of %s" % (d.group(1), C.DESIGN_FILE))
    return p


def f_update(job, text, repo, items):
    m = re.search(r"^UPDATED (\S+) (.+)$", text.strip(), re.M)
    if not m:
        return ["no 'UPDATED <commit> <files>' line"]
    if not job["fields"]["head"].startswith(m.group(1)[:7]) and not m.group(1).startswith(job["fields"]["head"][:7]):
        return ["UPDATED names %s, not %s" % (m.group(1), job["fields"]["head"])]
    want = set(job["fields"]["files"].split())
    got = set(m.group(2).replace(",", " ").split())
    if want - got:
        return ["UPDATED misses %s" % sorted(want - got)]
    return []


def f_owner_reply(job, text, repo, items):
    """The CHARTER diff (working tree vs HEAD) adds exactly the quote line and the generated context line."""
    q = job["fields"].get("quote", "")
    d = subprocess.run(["git", "diff", "-U0", "--", "bs_optimizer/CHARTER.md"], cwd=repo, stdout=subprocess.PIPE).stdout.decode()
    added = [l[1:] for l in d.split("\n") if l.startswith("+") and not l.startswith("+++")]
    removed = [l for l in d.split("\n") if l.startswith("-") and not l.startswith("---")]
    want_ctx = "  Context (generated): %s" % job["fields"].get("context", "")
    pat = re.compile(r'^- \*\*[^*]+\*\* \(\d{4}-\d{2}-\d{2}, owner, Q:%s\): "%s"$' % (re.escape(job["fields"].get("item", "")), re.escape(q)))
    p = []
    if removed:
        p.append("owner_reply_record may only add lines")
    if len(added) != 2 or not pat.match(added[0]) or added[1] != want_ctx:
        p.append("CHARTER entry must be exactly the quote line and the generated context line (got %d added lines)" % len(added))
    return p


def f_revise(job, text, repo, items):
    ch = [l for l in text.split("\n") if l.startswith("CHANGES:")]
    if not ch:
        return ["revise needs CHANGES: lines"]
    return ["malformed %s" % l[:80] for l in ch if not CHANGES_RE.match(l)] + lint_notes(job, repo)


def f_index_row(job, text, repo, items):
    lines = [l for l in _strip(text).strip().split("\n") if l.strip()]
    if len(lines) != 1 or "|" in lines[0] or len(lines[0]) > 200:
        return ["index_row: one line, no '|', at most 200 characters"]
    return []


def f_files(job, text, repo, items):
    return lint_notes(job, repo)


def f_contract(job, text, repo, items):
    p = lint_notes(job, repo)
    for w in job["write"]:
        L = _rd(repo, w)
        if L is None:
            p.append("contract %s not written" % w)
            continue
        for m in re.finditer(r"`((?:bs_optimizer|best_step|optimizer|chain)/[^`\s]+)`", "\n".join(L)):
            if not os.path.exists(os.path.join(repo, m.group(1))):
                p.append("cited path %s does not exist" % m.group(1))
    return p


def f_consolidate(job, text, repo, items):
    if not re.search(r"^(ALL_PASS|ALL_FOUR_PASS|BLOCK|OWNER QUESTION|CARRIED: )", text, re.M):
        return ["consolidate needs ALL_PASS, BLOCK, OWNER QUESTION or CARRIED lines"] + lint_notes(job, repo)
    return lint_notes(job, repo)


def f_score(job, text, repo, items):
    import runrec
    return runrec.validate(job, text)


def f_record(job, text, repo, items):
    """Kinds whose whole answer is a record block (closed_review, bench_review), checked by field."""
    import runrec
    return runrec.validate(job, text) + lint_notes(job, repo)


def f_code_dir(job, text, repo, items):
    p = []
    for w in job["write"]:
        if w.endswith("/") and not os.path.exists(os.path.join(repo, w, "MD5SUMS")):
            p.append("code dir %s has no MD5SUMS" % w)
    return p


def f_calib(job, text, repo, items):
    if not any(w.startswith("held/calib_keys/") for w in job["write"]):
        return ["calib_case must write its key under held/calib_keys/"]
    return []


def f_calib_relay(job, text, repo, items):
    """calib_answer: one record block; every asked case answered; verdict and findings by field (2026-12-13)."""
    import runrec
    rec, bad = runrec.parse(text)
    if bad:
        return [bad]
    want = [c for c in re.split(r"[ ,]+", job["fields"].get("cases", "")) if c]
    ans = rec.get("answers") if isinstance(rec, dict) else None
    if not isinstance(ans, list):
        return ["the record needs answers: a list"]
    p, got = [], set()
    for i, a in enumerate(ans):
        if not isinstance(a, dict) or a.get("verdict") not in ("pass", "block", "owner_question"):
            p.append("answer %d: verdict must be pass, block or owner_question" % (i + 1))
            continue
        got.add(a.get("case"))
        fs = a.get("findings") or []
        if not isinstance(fs, list) or any(not isinstance(f, dict) or not isinstance(f.get("must"), bool) or
                                           not re.search(r":\d+\s*$", str(f.get("source", ""))) for f in fs):
            p.append("answer %d (%s): each finding needs source '<file>:<line>' and must true/false" % (i + 1, a.get("case")))
        if a["verdict"] == "block" and not any(isinstance(f, dict) and f.get("must") for f in fs):
            p.append("answer %d (%s): block needs a must finding" % (i + 1, a.get("case")))
    miss = [c for c in want if c not in got]
    if miss:
        p.append("cases not answered: %s" % miss)
    return p


def f_calib_review(job, text, repo, items):
    want = job["fields"].get("items", "").split()
    got = set(re.findall(r"^(?:ACCEPT|REJECT) (\S+) \| \S", text, re.M))
    miss = [w for w in want if w not in got]
    return ["no 'ACCEPT|REJECT <item> | <reason>' line for %s" % miss] if miss else []


def f_expert_init(job, text, repo, items):
    p = []
    if not re.search(r"^RESTATEMENT: %s \| \S.{20,}$" % re.escape(job["role"]), text, re.M):
        p.append("no 'RESTATEMENT: %s | <goal, target, question>' line" % job["role"])
    m = re.search(r"^READ: (.+)$", text, re.M)
    missing = [f for f in job["fields"]["files"].split() if not m or f not in m.group(1).split()]
    if missing:
        p.append("READ line misses %s" % missing[:5])
    return p


FORMS = {"expert_init": f_expert_init, "calib_relay": f_calib_relay, "followup": f_followup, "fact": f_fact, "audit_note": f_audit, "propose_next": f_propose, "update_ack": f_update,
         "owner_reply_record": f_owner_reply, "revise": f_revise, "index_row": f_index_row, "free_files": f_files,
         "contract": f_contract, "consolidate": f_consolidate, "score": f_score, "code_dir": f_code_dir,
         "calib_case": f_calib, "calib_review": f_calib_review, "record": f_record}


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if len(a) != 3 or a[0] not in FORMS:
        print("forms.py: want <form> <job.json> <reply.txt> (forms: %s)" % ", ".join(sorted(FORMS)), file=sys.stderr)
        sys.exit(2)
    j = json.load(open(a[1]))
    j["output"] = a[0]
    pr = validate(j, open(a[2]).read())
    for x in pr:
        print("FORM:", x)
    print("FORM OK" if not pr else "FORM FAIL")
    sys.exit(1 if pr else 0)
