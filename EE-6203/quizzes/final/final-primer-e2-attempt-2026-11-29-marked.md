# E2 (final primer, Question 2 slot) — marked attempt, 2026-11-29

Script: `attempts/final-primer-e2-2026-11-29.pdf` (5 pp.).  Key: `final-primer-exercises.md` § E2.  Unofficial practice marking.

**Total 20.0 / 25 — exactly on the 20/25 line.**  No part is blank, so the protocol lets you move on, but C1 (ripple-free C(z)) is still open and (a)(ii) was left unanswered.

| Part | Item | Max | Got | Note |
|---|---|---|---|---|
| (a)(i) | CE z² + (0.1K − 1.7)z + (0.7 + 0.08K) | 1 | 1 | |
| | Jury: \|a₀\| < a₂ → K < 3.75; P(1) → K > 0; P(−1) → K < 170 | 3 | 3 | |
| | strict range (0, 3.75) | 1 | 1 | |
| (a)(ii) | ω at K = 3.75 | 1 | 0 | circled "K = 3.75, ω = ?" and moved on — **blank** (E2-1) |
| (a)(iii) | step error 0 (Kp = ∞, type 1) | 1 | 1 | |
| | ramp error 1/Kv | 1 | ½ | method and 1/T right; numerator evaluated as 0.18 instead of 0.2·1.8 = 0.36 (K = 2 dropped) → Kv = 6, e = 0.167; true Kv = 12, e = 0.0833 — **E2-2** |
| (b)(i) | C(z) = 10(z − 0.7)/(z + 0.8) | 2 | 2 | |
| | u(0…3) = 10, −15, 12, −9.6 | 1 | ½ | u(1), u(2), u(3) right; u(0) written 18.75 — **E2-3** |
| | ripple between samples (u never settles) | 1 | 1 | tied to the (−0.8)ᵏ terms in u: the right reason |
| (b)(ii) | conditions: causal, keep plant zero, 1 − G_cl holds the plant pole, G_cl(1) = 1 | 2 | 2 | causal written "relative degree < 0" (num − den); say "den degree − num degree ≥ 1" |
| | G_cl = K(z + 0.8)/z², K = 1/1.8 = 0.556 | 1 | 1 | |
| | 1 − G_cl = (z − 1)(z + 4/9)/z², C(z) | 1 | 0 | expanded in mixed z and z⁻¹, wrote 1 − 0.566z⁻¹ (slip for 0.556), then "This is just too much…" — **E2-4** |
| | u(k) = 5.556, −3.889, 0, … | 1 | 0 | not reached |
| | y(k) = 0, 0.556, 1, 1, …; settles in 2 samples, no ripple | 1 | 0 | not reached |
| (c)(i) | s = 20(z − 1)/(z + 1); D = (22z − 18)/(30z − 10) | 2 | 2 | |
| | D(z) = 0.7333(1 − 0.8182z⁻¹)/(1 − ⅓z⁻¹) | 1 | 1 | |
| | DC check D(1) = 0.2 = D(0) | 1 | 1 | you wrote it as "α·2/10 = 1/5 → α = 1": same check, no α needed |
| (c)(ii) | h(k) = e(k) + ⅓h(k−1); u(k) = 0.7333h(k) − 0.6h(k−1) | 2 | 2 | |
| | standard 1 delay, direct 2 | 1 | 1 | |

By part: (a) 6.5/8, (b) 6.5/10, (c) 7/7.  Lost 5: 1 blank, 3 on one unfinished algebra step, 1 in two arithmetic slips.

**Blanks.**  (a)(ii) was left unanswered, a gap of knowledge (no rule for ω).  The tail of (b)(ii) was left unfinished after the algebra got heavy.

## Verified values (re-derived)

- (a)(ii): z² − 1.325z + 1 = 0, product of roots 1 → on the circle, 2cos θ = 1.325, θ = 0.8466 rad/sample, ω = θ/T = **8.466 rad/s**.
- (a)(iii): 1 + CG numerator at z = 1 is 0 + 0.2·1.8 = 0.36; (1 − z⁻¹)(1 + CG)/T → (0.36/0.3)/0.1 = 12 → e = **1/12 = 0.0833**.
- (b)(i): U(z) = (G_cl/G)·z/(z − 1) = 10(z − 0.7)/(z + 0.8) = 10 − 7/(z + 0.8): u(0) = 10 (initial value, z → ∞); for k ≥ 1, u(k) = −15(−0.8)^{k−1}.
- (b)(ii): 1 − K(z + 0.8)/z² = (z² − 0.5556z − 0.4444)/z² = (z − 1)(z + 0.4444)/z² → C = **5.556(z − 0.7)/(z + 0.4444)**; U = (50/9)(1 − 0.7z⁻¹), u = 5.556, −3.889, 0, …; y = 0, 0.556, 1, 1, ….

## Mistakes logged

E2-1 … E2-4 in `final-mistakes.md`; C1 stays open (conditions and K now right, C(z) not reached).
