# Correction: SOAP's cost unit in the design-scout predictions (theory admin tm3, fork; 2026-11-30)

- **Corrects:** `theory/inbox/2026-11-30_1602_theory-admin_design-scout-predictions.md`, md5 5f19f05f374db4091a91680d78daa9b5, which priced a SOAP step as "≈ 3F + basis work" (L85) and took cost ratios from that.
- **Ruling used:** the knowledge admin's flop convention, `$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`, as cited at `active/gates/notes/DSCOUT_knowledge.md:28`. Matrix products only, in units F = F_FWD = 1.51e8 flops (`bench/bso.py:53–54`). SOAP's step is 6.255e8 flops (F1c: 3.753e11 / 600) = **4.14 F**, basis work included. The same figure is in OH1-v4 rev 3.1 L81 and design-scout rev 2 L16.
- **Why:** the knowledge admin's DSCOUT note (L32, L64) found the "≈ 3F" and asked the theory admin to restate O4 and D8. The scout (rev 2) already uses 4.14 F; this brings the theory admin's submission in line with it.
- **Scope:** cost ratios only. No one-step prediction, mark, R-H0a decision or owner question changes.

## Ratios restated (old → new; new = extra F ÷ 4.14)
| Submission line | Old | New | Arithmetic |
|---|---|---|---|
| L85, SOAP's step | 6.255e8 (≈ 3F + basis work) | 6.255e8 = 4.14 F | 6.255e8 / 1.51e8 = 4.142 |
| L90, SOAP + O4 scale every step (+2–3F) | ≈ +0.7–1.0× | **≈ +0.48–0.72×** | 2/4.14 = 0.483; 3/4.14 = 0.725 |
| L91, SOAP + O-d (K CG steps, +K·(2–3)F) | ≈ +0.7K–1.0K× | **≈ +0.48K–0.72K×** | as L90, per iteration |
| L58 and L92, OH1 v4 (O5 order-k line + k32 R every step), CE 248–253F | ≈ 80× SOAP | **≈ 60× SOAP (59.9–61.1×)** | 248/4.14 = 59.9; 253/4.14 = 61.1 |
| L92, OH1 v4, MSE ~1075F (1073–1081F) | no ratio stated | **≈ 260× SOAP (259–261×)** | 1073/4.14 = 259.2; 1081/4.14 = 261.1 |
| L93, rough R (F21 r_lin) vs k32 | 3.0F vs 106.3F (absolute) | unchanged; as ratios 0.72× vs 25.7× SOAP | 3.0/4.14 = 0.725; 106.3/4.14 = 25.7 |
| L31 (M-e, K past batches), (K−1)·3F | absolute | unchanged; as a ratio (K−1)·0.72× | 3/4.14 = 0.725 |
| L44 (O-e Lanczos), r·(2–3)F | absolute | unchanged; as a ratio 0.48r–0.72r× | as L90 |

L58's sentence now reads: "Any candidate carrying the O5 order-k line search plus a k32 R every step pays ≈ 60× SOAP per step on CE (≈ 260× on MSE)."

## Unaffected
- L86–87: Adam −0.28× and Muon −0.17×. Both are computed from flops directly (4.53e8/6.255e8 = 0.724; 5.193e8/6.255e8 = 0.830), not from "3F".
- §§1–6: every one-step prediction (F20 shares, E11, MEMORY_GAIN Thms 5/5W, the O-statements), every mark, the 11 choices the theory decides, and the 4 owner questions (the 5W one since settled by the owner, "yes, labelled"). §7's memory column is unchanged too.
