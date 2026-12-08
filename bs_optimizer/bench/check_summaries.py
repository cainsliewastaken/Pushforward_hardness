#!/usr/bin/env python
"""check_summaries.py -- summaries must not drift from the facts (charter §9).

For every summary (knowledge/SUMMARY.md, knowledge/*/SUMMARY.md, closed/SUMMARY.md, active/SUMMARY.md, theory/SUMMARY.md):
  * every content line (not a heading, not blank, not a table rule) cites at least one id in square brackets, e.g. [F1b] or [F6, OH4];
  * every cited id exists as a section heading ("## <ID>. ..." or an anchor <a id="<id>">) in the canonical files;
  * every number in the line (decimals, percentages, scientific notation, or integers of 2+ digits) appears verbatim in the
    text of at least one cited section.
A summary that still says "**Not yet written.**" is skipped.  Exit 0 = all pass; 1 = failures (listed).
Usage: check_summaries.py [ROOT]   (ROOT = the bs_optimizer folder; default: the parent of this script's folder)
"""
import glob
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
canon = [f for pat in ("knowledge/facts/*.md", "closed/README.md", "active/*.md", "theory/*.md")
         for f in glob.glob(os.path.join(root, pat)) if not f.endswith(("SUMMARY.md", "README.md")) or f.endswith("closed/README.md")]
sections = {}
for f in canon:
    text = open(f, encoding="utf-8").read()
    heads = [(m.start(), m.group(1)) for m in re.finditer(r"^#{1,3} ([A-Z]{1,3}\d+[a-z]?)\. ", text, re.M)]
    heads += [(m.start(), m.group(1).upper()) for m in re.finditer(r'<a id="([a-z]{1,3}\d+[a-z]?)"></a>', text)]
    heads.sort()
    for i, (pos, hid) in enumerate(heads):
        end = heads[i + 1][0] if i + 1 < len(heads) else len(text)
        sections.setdefault(hid, "")
        sections[hid] += text[pos:end]
num = re.compile(r"(?<![\w.])(?:\d+\.\d+(?:e-?\d+)?|\d+e-?\d+|\d+%|\d{2,})(?![\w])")
cite = re.compile(r"\[([A-Z]{1,3}\d+[a-z]?(?:\s*,\s*[A-Z]{1,3}\d+[a-z]?)*)\]")
bad = []
summaries = [f for pat in ("knowledge/SUMMARY.md", "knowledge/*/SUMMARY.md", "closed/SUMMARY.md", "active/SUMMARY.md", "theory/SUMMARY.md")
             for f in glob.glob(os.path.join(root, pat))]
for f in summaries:
    text = open(f, encoding="utf-8").read()
    if "**Not yet written.**" in text:
        continue
    for ln, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#") or re.fullmatch(r"\|?[-:| ]+\|?", s):
            continue
        ids = [i.strip() for c in cite.findall(s) for i in c.split(",")]
        rel = os.path.relpath(f, root)
        if not ids:
            bad.append("%s:%d no citation: %s" % (rel, ln, s[:90]))
            continue
        missing = [i for i in ids if i not in sections]
        if missing:
            bad.append("%s:%d unknown id(s) %s" % (rel, ln, missing))
            continue
        pool = " ".join(sections[i] for i in ids)
        body = cite.sub("", s)
        # 2026-12-08: dates, file paths and line references are not measured numbers
        body = re.sub(r"\b\d{4}-\d{2}-\d{2}\b|\S*/\S*|\bL\d+(?:-L?\d+)?\b", " ", body)
        for n in num.findall(body):
            if n not in pool:
                bad.append("%s:%d number %s not in %s" % (rel, ln, n, ids))
print("SUMMARIES OK (%d files, %d ids known)" % (len(summaries), len(sections)) if not bad else "SUMMARIES FAIL\n" + "\n".join(bad))
sys.exit(1 if bad else 0)
