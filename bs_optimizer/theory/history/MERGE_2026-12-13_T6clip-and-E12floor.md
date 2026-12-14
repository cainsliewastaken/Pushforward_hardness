# Merge record: T6clip-and-E12floor (theory fork of the theory expert, job 20261213-160440_NONE_followup_ed03, 2026-12-13)
Source: `theory/inbox/merged/2026-12-01_1315_theory-admin_T6clip-and-E12floor.md` (md5 7091795a011c36e4941976c0406d0808), written by a tm5 fork; merged by a separate fork (charter §9).

## What was merged into THEORY.md
- §8(d): the 1e-4 nat floor default is removed and replaced by "no floor unless the contract names a spread SE over F does not carry; then a stated, labelled placeholder, resolved-positive side only". Checked: THEORY.md §8(a)4 (SE over iid F units is the draw spread of F's mean); bitwise repeat at one flag, `$SCRATCH/hn_logs/node/d4_repro_ce.log` L41 ("max |diff| 0, 0"); KG1 (knowledge/facts/KG1.md) records the 1.3e-5 / −2.97e-6 pair from two code paths, not a measured draw spread.
- Old text (replaced in place): "First resolvability: $\bar D_n>0$, $\bar D_n\ge2SE(D_n)$, and $\bar D_n\ge$ a floor (a contract parameter; default about $10^{-4}$ nat, the resolution of one draw of $D$ or $F$, knowledge `knowledge/facts/KG1.md`)."
- OWED line added under §8(d): the across-draw spread measurement (source §(2) "Measurement that gives it"); no request file exists yet.

## Not merged into theory/ (not theory statements; owners named in the source)
- §(1) DF19 clip weight: knowledge (DF19 title/status), active (T6BIAS result rev 1.2 L14 wording), the T6BIAS note sibling (wording). No theory statement changes; THEORY.md §4 bounds do not use the clip weight.
- §(2) contract wording for BGPRIOR / BGKSTEP / D4: already applied by the active proposer (BGPRIOR rev 5 L101, BGKSTEP rev 2 L24, D4 rev 2.7 L7).
- KG1 label correction: knowledge.

FOLLOW-UP: DC-9f8b7c6b -> answered: bs_optimizer/theory/THEORY.md
