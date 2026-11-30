# E3 (final primer, Question 3 slot) — marked attempt, 2026-11-30

Script: `attempts/final-primer-e3-2026-11-30.pdf` (2 pp.).  Key: `final-primer-exercises.md` § E3.  Unofficial practice marking.

**Total 13.5 / 25 — below the 20/25 line.**  Nothing blank.  Most of the loss traces to one concept error (the 2×2 inverse, made twice) plus one integration slip; the rest is follow-through.  Retry R7 before moving to Q4.

| Part | Item | Max | Got | Note |
|---|---|---|---|---|
| (a) | A = [0 1; 0 −2], B = [0; 1], C = [1 0] | 3 | 3 | |
| (b) | (sI − A)⁻¹ | 2 | ½ | wrote [1/(s+2), 1/(s(s+2)); 0, 1/s]: diagonal swapped — **E3-1** |
| | e^{At} by inverse Laplace | 1 | 1 | row 8 used right on what was written (margin question: yes, 1/(s(s+2)) = ½·2/(s(s+2)) → (1 − e^{−2t})/2) |
| | Φ numbers | 2 | 1 | e^{−0.4} = 0.6703 and 0.1648 right; matrix [0.6703 0.1648; 0 1] carries the swap |
| | Θ = ∫₀ᵀ e^{Aσ}dσ B | 2 | 1 | formula right; ∫(1 − e^{−2σ})/2 dσ evaluated as [½ + e^{−2σ}/4]₀ᵀ top limit only, s term lost → 0.4176 — **E3-2** |
| | Θ value | 1 | 0 | [0.4176; 0.2]; true [0.01758; 0.1648] |
| (c) | G(z) = C(zI − Φ)⁻¹Θ method | 2 | 1 | method right; (zI − Φ)⁻¹ diagonal swapped again — **E3-1** |
| | G(z) value | 2 | 0 | 0.4176/(z − 1) + 0.03296/((z − 1)(z − 0.6703)) |
| | poles 1, 0.6703 vs e^{0·T}, e^{−2T} | 1 | ½ | poles right; the e^{sT} check not written |
| | DC check | 1 | ½ | got 2.588 vs 0.5, noticed the mismatch ("something got wrong?") but did not trace it; left side labelled lim G(s), should be lim sG(s) — **E3-4** |
| (d)(i) | W_C = [Θ ΦΘ], det, conclusion | 3 | 2 | arithmetic right on carried numbers (det 0.02094); conclusion right; value wrong |
| (d)(ii) | x(0) from y(0), y(1) | 3 | 1 | y(0) → x₁(0) = 0 right; then x(1) = **A**x(0) with the continuous A → x(0) = [0; 0.1] — **E3-3** |
| (d)(iii) | not observable + meaning | 2 | 1½ | W_O built with A, not Φ (same conclusion here); physical explanation good |

By part: (a) 3/3, (b) 3.5/8, (c) 2/6, (d) 4.5/8.

## Verified values (re-derived)

- (sI − A)⁻¹ = (1/(s(s+2)))·[s+2 1; 0 s] = [**1/s**, 1/(s(s+2)); 0, **1/(s+2)**].  e^{At} = [1, (1 − e^{−2t})/2; 0, e^{−2t}].
- Φ = [1 0.1648; 0 0.6703].  Θ = [T/2 − (1 − e^{−2T})/4; (1 − e^{−2T})/2] = [0.01758; 0.1648].
- G(z) = (0.01758z + 0.01539)/((z − 1)(z − 0.6703)); DC check (0.03297)/(0.3297·0.2) = 0.5 = lim sG(s).
- det W_C = −0.005434; x(0) = [0; 0.6066].

## Mistakes logged

E3-1 … E3-4 in `final-mistakes.md`; retry R7 (key in `final-primer-exercises.md`).
