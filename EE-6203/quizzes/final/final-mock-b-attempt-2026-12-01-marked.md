# Mock B — marked attempt, 2026-12-01

Script: four phone photos sent in chat on 1 Dec (not saved to `attempts/`).  Key: `final-mock-b.md`.  Unofficial practice marking.
The learner ran out of time.  Black ink = written after checking the primer (learner's statement), so those marks are **assisted**, not cold.  The ink attribution below is my reading of the photos.

**Total 40 / 100** (cold, blue ink only: about 33).  On the parts attempted: 40 / 60.
Blank: Q1(d) (knowledge: "I forgot about this part"), Q3(c), Q3(d), Q4 whole (time).

| Part | Item | Max | Got | Note |
|---|---|---|---|---|
| Q1(a)(i) | continuous-time; x(kT) sampled, not digital | 2 | 1 | wrote "x(kT) is a digital signal for discrete time and continuous value": continuous amplitude means sampled-data, not digital |
| Q1(a)(ii) | samples 2, 2, 1, e^{−0.5}, … (t ≥ 1 branch at t = 1) | 2 | 2 | x(kT) = e^{−(k/2−1)} for k ≥ 2 |
| | definition + geometric series | 2 | 1½ | tail written z⁻²e⁻²/(1 − e^{−0.5}z⁻¹) (reads as e⁻²); the k = 2 term is e⁰z⁻², so the factor is 1 |
| | closed form | 1 | 0 | true X = 2 + 2z⁻¹ + z⁻¹/(z − 0.60653) |
| Q1(b) | Y₁ FVT applies, 1 | 2 | 2 | |
| | Y₂ no FVT (pole at −1), y = 0, 1, 0, 1 … | 3 | 3 | y = ½(1 + (−1)^{k−1}) |
| Q1(c) | y(0) = y(1) = 0 | 2 | 2 | |
| | Y(z) = z/((z−1)(z−0.5)(z−0.4)) | 2 | 1½ | step written z/(1 − z) again (**E1-5, third time**), then silently switched to (z − 1) |
| | PFE 10/3, −20, 50/3 | 2 | 2 | |
| | y(k), check y(2) = 1 | 2 | 2 | check gave 0.997 ≈ 1 from rounded residues |
| Q1(d) | ZOH G_ZAS | 5 | 0 | **blank** (knowledge) — C2 still open |
| Q2(a) | CE, Jury, 0 < K < 2 | 6 | 6 | |
| | step and ramp error at K = 1 | 2 | 0 | K_p written lim (1 − z⁻¹)CG = 1.5 → e = 0.4 (true: K_p = lim G = ∞, e = 0); K_v written lim (1 − z⁻¹)(1 + CG)/T = 25 → 0.04 (true: the 1 is also multiplied by (1 − z⁻¹) and vanishes, K_v = 15, e = 0.0667) — **MB-1** |
| Q2(b)(i) | C = (z − 0.6)/(0.4(z + 0.5)) | 2 | 2 | |
| | U(z), u(0…3), ripple | 2 | ½ | U expression reached, no sequence, no ripple statement |
| Q2(b)(ii) | G_cl = (2/3)(z + 0.5)/z² | 3 | 3 | assisted (black) |
| | C(z) | 1 | 0 | not reached (C1 still open) |
| | u, y | 1 | ½ | U = G_cl/G with R dropped → u = 1.667, −2.667, 1.0, 0 (true 5/3, −1, 0); y = 0, 0.667, 1 right — **MB-2** |
| | settles in 2, no ripple | 1 | ½ | "after 2 settle", no ripple reason |
| Q2(c)(i) | z = e^{sT} map, DC match, D = 3.487(z − 0.8187)/(z − 0.3679) | 4 | 4 | setup in black (assisted); wrote z = e^{−sT} but used the right numbers |
| Q2(c)(ii) | difference equations | 2 | 1 | u(k) = 3.487(h(k) − 2.86h(k−1)): factored 3.487 out but kept 2.856; should be 3.487h(k) − 2.855h(k−1) |
| | 1 delay | 1 | 1 | |
| Q3(a) | A, B, C | 2 | 2 | |
| | (sI − A)⁻¹, e^{At} | 3 | ½ | [s −1; 3 s+4]⁻¹ treated as triangular: diagonal 1/s, 1/(s+4), det taken as s(s+4).  True det s² + 4s + 3 = (s+1)(s+3) — **MB-3** (E3-1 rule over-applied) |
| | Φ | 1 | 0 | [1 15/64; −45/64 1/16] (consistent with the wrong e^{At}); true [11/16 3/16; −9/16 −1/16] |
| | Θ | 3 | 1 | formula ∫e^{Aσ}B dσ right, not finished |
| Q3(b) | G(z) = C(zI − Φ)⁻¹Θ | 6 | 1 | formula only (black, assisted) |
| Q3(c), (d) | | 10 | 0 | blank (time) |
| Q4 | | 25 | 0 | blank (time); E4 was also skipped, so Lect 4–5 have never been sat |

By question: Q1 17/25, Q2 18.5/25, Q3 4.5/25, Q4 0/25.

## Mistakes logged (`final-mistakes.md` § Mock B)

MB-1 error constants, MB-2 R dropped in U, MB-3 non-triangular inverse, plus C1 (C(z) not reached), C2 (ZOH blank), E1-5 (z/(1 − z)), and time (Q3–Q4 blank).  Retries: `final-sprint.html`.
