# EE6204 official final 2025-26 S2 — attempt 2026-12-03, marked

Sat on paper as a cold mock (learner: "skipped a lot of calculation due to time limit"; the limit was the time left before the real exam, not the 3 h).  Scan: `attempts/final-2025-26-s2-2026-12-03.pdf` (5 pp.; pp. 1, 3, 5 written sideways).  Blue ink in Q1/Q2 = parts the learner says were blurry.  Rubric is mine (the paper prints marks per part only); every key re-derived in `final-relearn-2025-26-s2-check.py`.  Relearn page: `final-relearn-2025-26-s2.html`.

## Marks

| Part | Max | Got | Lost to | Certainty |
|---|---|---|---|---|
| Q1(a) formulation | 5 | 5 | — | derivable |
| Q1(b) graphical | 15 | 10 | no scale/intercepts on axes, no corner table, intersection (70/11, 48/11) never found | convention-dependent (how strictly "proportionally" is marked) |
| Q2(a) dual + simplex | 10 | 8.5 | slip −2/3 for −1/3 (s1 row, no effect on optimum); optimum never stated | derivable |
| Q2(b) all costs +Δ | 10 | 0 | blank | derivable |
| Q3(a) state space + P | 5 | 5 | — | derivable |
| Q3(b) steady state | 8 | 3 | equations right, not solved, no conclusion | derivable |
| Q3(c) 3-step | 7 | 2 | set-up (0 1 0)P³ only | derivable |
| Q4(a) L, Q, W, D | 12 | 3 | models identified (M/M/3 μ=20, M/M/1 μ=60), no numbers | derivable |
| Q4(b) compare | 4 | 0 | blank | derivable |
| Q4(c) key measure | 4 | 1 | named D "or" W, no option chosen | convention-dependent (W or D accepted with reason) |
| Q5(a)(i) best strategy | 7 | 7 | — | derivable |
| Q5(a)(ii) fee y | 5 | 2 | threshold compared with Office (11) not Tourist-no-partner (11.5) | derivable |
| Q5(b) max β | 8 | 5 | set-up right, not solved | derivable |
| **Total** | **100** | **51.5** | 48.5 lost: unfinished or blank 36 (Q2(b) 10, Q3 10, Q4(a)(b) 13, Q5(b) 3; Q2(b) may be a knowledge gap, not time), concept 6 (Q5(a)(ii) 3, Q4(c) 3), graph presentation 5, slips/no final statement 1.5 | |

## What was written (transcription)

- **Q1(a)** x₁ = A, x₂ = B; max z = 100x₁ + 110x₂; 60x₁ + 50x₂ ≤ 600; x₁ ≤ 2 + x₂; x₁, x₂ ≥ 0.  Correct.
- **Q1(b)** Sketch with 6x₁ + 5x₂ = 60 (intercepts 10, 12 noted beside) and x₁ − x₂ = 2; region shaded near the x₂ axis; optimum marked (0, 12), "max z = 1320".  Correct optimum.  Also ran a simplex (not asked): first try pivoted x₂ into row 2 (entry −1) → RHS −2, infeasible; noted "−2 skipped"; blue redo pivots row 1 but wrote 5/6 for 60/50 = 6/5, so the x₁ reduced cost came out negative and a third (unneeded) pivot followed.
- **Q2(a)** Dual: max 30w₁ + 20w₂; 2w₁ + w₂ ≤ 4, 6w₁ + 3w₂ ≤ 6 (written "6w₂"), w₁ + 4w₂ ≤ 3, w ≥ 0.  First wrote "Cᵀw ≤ A", corrected in blue to Aᵀw ≤ C (blurry).  Pivots w₁→s₂ row, then w₂→s₃ row, both correct.  Final bottom row 0 0 0 | 5 − 5/21 | 10/7 | 30 + 20/7.  Answer not stated: w* = (5/7, 4/7), g* = 230/7 ≈ 32.86; primal x* = (0, 100/21, 10/7).
- **Q2(b)** Blank.  Key: costs are the dual's RHS; B⁻¹(4+Δ, 6+Δ, 3+Δ) = (2 + 2Δ/3, (15+Δ)/21, (12+5Δ)/21) ≥ 0 ⇒ **Δ ≥ −12/5**.
- **Q3(a)** States {0, 1, 2}; P rows 0 and 2 = [P(D≥2), P(D=1), P(D=0)], row 1 = [P(D≥1), P(D=0), 0]; P(D=0) = e^{−1/2}, P(D=1) = ½e^{−1/2}, P(D≥1) = 1 − e^{−1/2}, P(D≥2) = 1 − (3/2)e^{−1/2}.  Correct.
- **Q3(b)** (y₁+y₃)P(D=0) = y₃; (y₁+y₃)P(D=1) + y₂P(D=0) = y₂; Σy = 1.  Key: π = (0.2222, 0.4353, 0.3425) = (2(1−a)²/(2−a), a/(2−a), 2a(1−a)/(2−a)), a = e^{−1/2}; long run: sold out at 22 % of month-ends, mean 1.12 pianos unsold.
- **Q3(c)** (0 1 0)P³, 3rd entry.  Key: **0.311**.
- **Q4** (a) "M/M/3 with μ = 20; M/M/1 with μ = 3μ = 60; equation ~"; (b) blank; (c) "mean time in queue cus people wanna get through asap, or mean time in system".  Key: M/M/3: π₀ = 4/89, L = 6.011, Q = 3.511, W = 7.21 min, D = 4.21 min; M/M/1: L = 5, Q = 4.167, W = 6 min, D = 5 min.  Team better on L, W; three lanes better on Q, D.  Safest (c): W, Option 2.
- **Q5(a)** Tree: Office EV 11, Night 10.5, Tourist 12.6 (with partner revenue EV 26.6 − 5 = 21.6 vs without 20.5, minus 9).  (i) Tourist + partner, 12.6K, profits 10K or 14K — correct.  (ii) "17.6 − 11 = 6.6; y ≤ 6.6 unchanged, profit 17.6 − y; y > 6.6 office, 11" — wrong comparator.  Key: partner iff **y ≤ 6.1**; else Tourist without partner, EV 11.5K, profits 8K or 13K.
- **Q5(b)** Wealth outcomes 6600 / 9600 and 8400 / 8400 − β / 9600; inequality 0.08√6600 + 0.92√9600 ≤ 0.04(√8400 + √(8400−β)) + 0.92√9600.  Correct set-up.  Key: √(8400−β) ≥ 2√6600 − √8400 ⇒ **β ≤ 3383.2**.

## Mistakes log entries

See `final-mistakes.md` #1–7.
