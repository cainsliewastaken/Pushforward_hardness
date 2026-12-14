# Theory proposal: complete the exact null directions in THEORY §2.8 (owed by the q1.r1 theory audit)

Proposer: theory dispatcher fork (propose_next job 20261214-045003_NONE_propose_next_24a1, HEAD d09db74).
No run, no GPU. Unaudited. THEORY.md is not edited by this note.

## Gap
- `active/gates/notes/q1.r1_theory.md:63` records an OWED line for theory: §2.8 lists only the attention symmetries and the
  cross-entropy shift as the bench's exact null directions.
- At HEAD d09db74, `theory/THEORY.md` §2.8 is unchanged, and no pending, running or held theory job names the line.

## What is missing (checked against the code)
`bench/yardstick_seq.py` (md5 4e4526aa): `ln` subtracts the feature mean, and every reader of the stream is an `ln`.
So a constant added across features to the stream, or to the input side of a weight that reads an `ln` output, changes no
output. These directions are exact nulls of Ψ at every θ, for both losses, for any ε:
- row means (over features) of emb, pos, q, k, v, w1 and head;
- column means of o and w2;
- the mean of c2.

Only the shift of hb and of head's dim-0 mean (over outputs) is cross-entropy only.

## The wrong sentence
§2.8 says of `lin_proj`: it "removes the `hb` and `head` means: every installed caller is cross-entropy only, and a
squared-error use must drop those two terms first". `lin_proj` removes two means of head (`bench/mop.py` L142–144, a copy):
dim 0 (cross-entropy only) and dim 1 (centring, null for squared error too). A squared-error use drops the hb line and the
head dim-0 line only, as `bench/q1r1_parts.py` L145–148 does; that copy is a squared-error caller.

## Edit
In §2.8: add the centring nulls to the list of exact null directions with the three-line reason above, and rewrite the
`lin_proj` sentence to name the two lines a squared-error use drops.

## Decision value and need
- Next decision: which lines a squared-error G⁺ solve's projector keeps (any redo of q1.r1's corner c, or a squared-error
  operator-class reading). Precision: exact. Effort: small (two sentences).
- Size of the effect of the error: these directions do not move with θ, so gradients and their averages have only rounding
  parts along them; no recorded number is expected to change.
- R-H0a theory: yes, by inspection of the model. R-H0b knowledge: not needed. R-H0c closed: not a retried idea.

## Follow-up (theory dispatcher fork, job 20261214-045231_q1.r1_followup_0a78; no run, unaudited)
Checked by inspection at HEAD 49f7a60: `ln` and `fwd` of `bench/yardstick_seq.py`, `lin_proj` of `bench/a1late.py` and of
`bench/q1r1_parts.py`. The Gap and Edit sections hold. One precision for the merge: in `a1late.py` the `hb` mean shares its
condition with `c2`, so a squared-error use drops the `hb` term of that line, not the line; the `c2` mean stays.
This job's write set does not hold THEORY.md: the merge is routed as a theory follow-up with target `theory/THEORY.md`.
