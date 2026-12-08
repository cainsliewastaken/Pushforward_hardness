#!/usr/bin/env python3
"""Check that a contract's stated costs in F and in flops agree (F = F_FWD = 150994944 flops, knowledge/setup/ (the flop count)).

  python3 bs_optimizer/node/cost_check.py <contract.md> [--tol 0.10]

On each line, every 'X F' (X a number like 2.2e4, ~4.2e4, 1.0e4; also 'X F_FWD') is paired with a 'Y flops' written as the same statement
('X F ≈ Y flops', 'X F (Y flops)', 'X F = Y flops' or the reverse); the pair is a mismatch if |X*F - Y| / Y > tol.  'F/step' figures are not
paired.  Prints 'COST: L<n>: ...' per mismatch and 'COST OK (<pairs> pairs)' or 'COST MISMATCH (<n>)'.
Read-only; exit 1 on a mismatch.
"""
import re, sys

F = 150994944.0
args = sys.argv[1:]
if not args:
    sys.exit(__doc__)
tol = float(args[args.index("--tol") + 1]) if "--tol" in args else 0.10
text = open(args[0], errors="replace").read()

NUM = r"(\d+(?:\.\d+)?(?:\s*[eE×x]\s*10\^?\s*[-+]?\d+|[eE][-+]?\d+)?)"
def val(s):
    s = s.replace(" ", "")
    m = re.match(r"([\d.]+)(?:[×x]10\^?([-+]?\d+))$", s)
    return float(m.group(1)) * 10 ** int(m.group(2)) if m else float(s)

FPAT = re.compile(r"[~≈]?\s*" + NUM + r"\s*F(?:_FWD)?\b(?!\s*/)")
FLOPS = re.compile(r"[~≈]?\s*" + NUM + r"\s*flops\b", re.I)
bad, pairs = [], 0
for i, line in enumerate(text.splitlines(), 1):
    # pair only figures written as one statement: 'X F ≈ Y flops', 'X F (Y flops)', 'X F = Y flops', or the reverse
    for m in FPAT.finditer(line):
        x, sx = val(m.group(1)), m.group(0).strip()
        y = sy = None
        n = FLOPS.match(line, m.end()) if re.match(r"[ \t]*[≈~=(,]+[ \t]*", line[m.end():]) else None
        if n is None:
            g = re.match(r"[ \t]*[≈~=(,]+[ \t]*", line[m.end():])
            if g:
                n = FLOPS.match(line, m.end() + g.end())
        if n is None:
            for k in FLOPS.finditer(line[:m.start()]):
                if re.match(r"[ \t]*[≈~=(,]+[ \t]*\Z", line[k.end():m.start()]):
                    n = k
        if n is None:
            continue
        y, sy = val(n.group(1)), n.group(0).strip()
        pairs += 1
        if y > 0 and abs(x * F - y) / y > tol:
            bad.append("COST: L%d: %s = %.3g flops, but the line says %s (off by %.0f%%)" % (i, sx, x * F, sy, 100 * abs(x * F - y) / y))
for b in bad:
    print(b)
print("COST OK (%d pairs)" % pairs if not bad else "COST MISMATCH (%d of %d pairs)" % (len(bad), pairs))
sys.exit(1 if bad else 0)
