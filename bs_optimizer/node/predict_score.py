#!/usr/bin/env python3
"""Score PREDICT lines mechanically (FORMAT.md; CHARTER appendix "Mechanical lines by script").  The theory admin then
diagnoses the misses (R-H2b), routes them, and scores everything without a PREDICT line.

  python3 -I bs_optimizer/node/predict_score.py <ID> [--apply]
  test options: --notes <dir> --done <done.txt> --node <dir>  (or MECH_* env)

Reads column-0 lines of <ID>_theory.md:  PREDICT: <label> | <metric key> | <low> <high> | <prediction ref> [| log=<path> ...]
For each label whose LAST done.txt run (gate=<ID>, 'exit=0') has no counting SCORED line:
  - the PREDICT line must have been committed before that run's start (git log -S of the note; fix 6), else "post-hoc";
  - only logs (node/<label>.log and log= paths, confined to $SCRATCH/hn_logs or the repo, fix 8) whose mtime lies in
    [run start, run end + 10 min] are read (fix 5);
  - the key must match at a token boundary (fix 7); the value is the LAST number after it;
  - a non-finite value (nan, inf, -inf, any case) is never scored: reported "non-finite, unscored" (fix 4);
  - a NaN bound or low > high is an error: no line, exit 1 (re-audit 3); an earlier unscored run of the label: no line (re-audit 1).
Writes: SCORED: <label> | <refs> | <key> = <value>; ... | held|missed | auto: predict_score.py; <key> in/out of [low, high]
A label is held only if every PREDICT of it holds.  Exit 2 if done.txt or the theory note cannot be read.
"""
import math, os, re, sys
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("mech_common", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mech_common.py"))
M = _ilu.module_from_spec(_spec); _spec.loader.exec_module(M)   # N4: explicit path; run with python3 -I

args = sys.argv[1:]
if not args or args[0].startswith("--"):
    sys.exit(__doc__)
gid = args[0]
if not M.GID_OK.match(gid):
    M.die("bad gate id %r" % gid)
apply_ = "--apply" in args
for k, attr in (("--notes", "NOTES"), ("--done", "DONE"), ("--node", "NODE")):
    if k in args:
        setattr(M, attr, args[args.index(k) + 1])

NUM = r"([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[-+]?(?:inf(?:inity)?|nan))"
PRED = re.compile(r"^(PREDICT[ \t]*:[ \t]*([A-Za-z0-9][A-Za-z0-9_.-]*)[ \t]*\|[ \t]*(.+?)[ \t]*\|[ \t]*" + NUM + r"[ \t]+" + NUM +
                  r"[ \t]*\|[ \t]*([^|]+?)[ \t]*(?:\|(.*))?)$", re.M | re.I)
note = os.path.join(M.NOTES, gid + "_theory.md")
rel_note = os.path.relpath(os.path.realpath(note), os.path.realpath(M.REPO))
GRACE = 600


def compute(report):
    text = M.read(note, must=True)
    preds = {}
    for m in PRED.finditer(text):
        whole, label, key, lo, hi, ref, extra = m.groups()
        preds.setdefault(label, []).append((whole, key, float(lo), float(hi), ref.strip(), re.findall(r"log=(\S+)", extra or "")))
    ran = dict((lab, r) for (lab, g), r in M.last_run_per_label().items() if g == gid)
    done_scored = M.scored(gid)
    out = []
    for label, ps in sorted(preds.items()):
        r = ran.get(label)
        if label in done_scored:
            report.append("%s: already scored" % label); continue
        if not r:
            report.append("%s: not run yet" % label); continue
        if r[1] != "0":
            report.append("%s: last run exit=%s (score_aborted.py or the theory admin)" % (label, r[1])); continue
        if M.earlier_unscored(label, gid):
            report.append("%s: an earlier run of this label is unscored; left to the theory admin" % label); continue
        t0, t1 = M.iso_ts(r[2]), M.iso_ts(r[3])
        if t0 is None or t1 is None:
            report.append("%s: run start/end unreadable in done.txt L%d" % (label, r[6])); continue
        cells, skip = [], False
        for whole, key, lo, hi, ref, logs in ps:
            if math.isnan(lo) or math.isnan(hi) or lo > hi:   # re-audit fix 3
                report.append("%s: ERROR bad range [%s, %s] in %r; no line" % (label, lo, hi, whole)); errors.append(label)
                skip = True; continue
            ct = M.committed_time(rel_note, whole)
            if ct is None or ct >= t0:
                report.append("%s: post-hoc prediction (PREDICT line %s the run's start); unscored" % (label, "uncommitted at" if ct is None else "committed after"))
                skip = True; continue
            paths = [M.run_log(label)] + [M.confined(p.replace("${SCRATCH}", M.SCRATCH).replace("$SCRATCH", M.SCRATCH)) for p in logs]
            txt = ""
            for p in paths:
                if not p:
                    report.append("%s: a log= path is outside $SCRATCH/hn_logs and the repo, or missing; ignored" % label); continue
                try:
                    mt = os.path.getmtime(p)
                except OSError:
                    continue
                if t0 <= mt <= t1 + GRACE:
                    txt += M.read(p) + "\n"
                else:
                    report.append("%s: %s not written during the run (stale or later); ignored" % (label, p))
            # re-audit fix 4: the exact key as a whole token: preceded by line start, whitespace or ( [ , ; | and followed by
            # whitespace or : = , ; ) ] (so "loss" matches neither "val-loss" nor "train_loss" nor "loss_ema")
            vals = re.findall(r"(?:^|(?<=[\s(\[,;|]))" + re.escape(key) + r"(?=[\s:=,;)\]]|$)[ \t]*[:=]?[ \t]*" + NUM, txt, re.M)
            if not vals:
                report.append("%s: no value for %r in the run's logs" % (label, key)); skip = True; continue
            v = float(vals[-1])
            if math.isnan(v) or math.isinf(v):
                report.append("%s: %s = %s non-finite, unscored (theory admin routes it)" % (label, key, vals[-1])); skip = True; continue
            cells.append((ref, key, vals[-1], lo <= v <= hi, lo, hi))
        if skip or not cells:
            continue
        held = all(c[3] for c in cells)
        out.append("SCORED: %s | %s | %s | %s | auto: predict_score.py; %s" % (
            label, "; ".join(sorted(set(c[0] for c in cells))), "; ".join("%s = %s" % (c[1], c[2]) for c in cells),
            "held" if held else "missed", "; ".join("%s %s [%g, %g]" % (c[1], "in" if c[3] else "out of", c[4], c[5]) for c in cells)))
    return out


errors = []
report = []
out = compute(report)
for l in report:
    print("PREDICT_SCORE note: " + l)
for l in out:
    print(l)
print("PREDICT_SCORE %d line(s)" % len(out))
if apply_ and out:
    n = M.locked_append(note, lambda _t: compute([]))
    print("PREDICT_SCORE appended %d to %s" % (n, note))
if errors:
    sys.exit(1)
