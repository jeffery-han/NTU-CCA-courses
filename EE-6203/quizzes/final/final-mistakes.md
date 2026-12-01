# EE6203 final — mistakes log (unofficial practice)

One entry per lost mark, most marks first.  An entry closes only when its retry is right.

## Carried forward from Quiz 3 (`../quiz-03/quiz-03-mistakes.md`, still open on 2026-11-27)

| # | Topic | What went wrong | Rule | Where it is retried |
|---|---|---|---|---|
| C1 | Ripple-free deadbeat (Q3 #1, D1) | Blank in Mock A and Mock D | G_cl = K z⁻¹(1 + b z⁻¹) keeps the plant zero; K from G_cl(1) = 1; C = G_cl/[G(1 − G_cl)]; give u(k), y(k) | Primer D1; E2(b); Mock B Q2(b) |
| C2 | ZOH discretisation (Q3 #2) | Wrong order, no derivation | G_ZAS = (1 − z⁻¹)Z{G(s)/s}; order = denominator degree | Primer Z3; Mock B Q1(d) |
| C3 | Pole-zero matching (Q3 #4, D4) | Dropped the mapped zero; α not divided through | Map every pole and zero by z = e^{sT}; α from D(z=1) = D(s=0) | Primer P1; Mock B Q2(c) |
| C4 | Standard vs direct programming (Q3 #5, #8) | Used the direct count | Standard: n delays; direct: n + m | Primer P1; E2(c)(ii); Mock B Q2(c)(ii) |
| C5 | Jury: strict range; 3rd-order b-row (Q3 #6, D2) | Closed interval; skipped the b-row | Strict inequalities; n = 3 needs \|b₂\| > \|b₀\| | Primer J1; Mock B Q2(a) |
| C6 | Bilinear normalisation, difference equation (D3, D5) | Leading coefficients not divided out; signs | Divide by the leading z coefficient; denominator signs flip | Primer P1; E2(c) |
| C7 | Type and step error (D6) | Assumed type 1 | Type = number of poles at z = 1 | Primer J1; Mock B Q2(a) |

## Part exercises E1–E4 (`final-primer-exercises.md`)

E1 sat 2026-11-28: 16.5/25 (`final-primer-e1-attempt-2026-11-28-marked.md`).  Retry variants R1–R4 are in the chat of that day; their key is under "E1 retries" in `final-primer-exercises.md`.

| # | Marks lost | Item | What was written | Why wrong | Rule | Retry |
|---|---|---|---|---|---|---|
| E1-1 | 4 | E1(c) difference equation by z-transform (concept gap) | (z² − 0.7z + 0.1)Y = 2(zX − z) → Y = 2z/((z−1)(z−0.5)(z−0.2)); y(k) one step late; failed y(1) check ignored | Initial-condition terms subtracted on the right only; the left needs −z²y(0) − zy(1) = −2z, which cancels the right's −2z | At rest before k = 0: Y = [b(z)/a(z)]·X with no IC terms at all; otherwise subtract ICs on **both** sides.  If the formula misses y(0) or y(1), stop and fix | R1 2026-11-29 wrong (`attempts/final-primer-e1-r1-2026-11-29.pdf`): kept IC terms, then −z·y(1) moved as +3z and 3z²/(z−1) − 3z simplified to 3/(z−1) (true 3z/(z−1)); Y numerator −3z²+3z+3, PFE right for it, y(1) = −3 caught by own check.  Recursion y = 0, 3, 4.8 right.  R1′ 2026-11-29 (`attempts/final-primer-e1-r1b-2026-11-29.pdf`): short way with no IC terms, cover-up, y(0), y(1), y(2) all right; answer sign-flipped only by X = z/(1−z) (→ E1-5).  **Closed (concept)** |
| E1-2 | 1½ | E1(d)(i) ZOH combine (slip) | numerator sum ½z (constant ¼ lost) | ¼ − 1 + 1 = ¼ | After combining, test G_ZAS(1) = G(0) and leading coefficient = first step-response sample | R4 open |
| E1-3 | 2 | E1(a)(ii) step tail (slip) | Σ_{k≥4} z⁻ᵏ = z⁻⁴/(1 − z); not combined | Ratio is z⁻¹: Σ_{k≥n} z⁻ᵏ = z⁻ⁿ/(1 − z⁻¹) = z^{−(n−1)}/(z − 1); "single rational function" means one fraction | Tail from k = n: z^{−(n−1)}/(z − 1); then put all over zⁿ⁻¹(z − 1) and check the FVT gives the final level | R2 open |
| E1-4 | 1 | E1(b) Y₂ = z/(z−1)² behaviour | y₂ = k·1^(k−1), "lim = 1" | 1^(k−1) = 1 but the factor k grows: y₂ = k → ∞ | A double pole at z = 1 is a ramp; a pole at −1 is a non-decaying ±1 oscillation; neither has a limit | R3 open |
| E1-5 | (R1′) | Unit step written z/(1−z); failed check not acted on (2nd time) | (z² − 0.75z + 0.125)Y = z²/(1−z) → y(k) = −8/3 − (4/3)0.25ᵏ + 4(0.5)ᵏ; check gave y(2) = −7/4 against recursion 1.75, left as is | Step is 1/(1−z⁻¹) = z/(z−1); writing 1 − z for 1 − z⁻¹ flips the sign (same mix-up as E1-3) | Convert z⁻¹ form by multiplying top and bottom by z: 1/(1−az⁻¹) = z/(z−a), never 1−z.  A check that disagrees means stop: same size, wrong sign → look for a sign slip in X | R5 open |

E2 sat 2026-11-29: 20.0/25 (`final-primer-e2-attempt-2026-11-29-marked.md`).  C1 progress: conditions and K = 1/1.8 now right; C(z), u, y not reached → still open (retry R6).  C3/C4/C6 (bilinear, standard programming) and C5/C7 (Jury, type) were all right in E2(a), (c).

| # | Marks lost | Item | What was written | Why wrong | Rule | Retry |
|---|---|---|---|---|---|---|
| E2-4 | 3 | E2(b)(ii) C(z), u, y (= C1, concept + technique) | expanded G_cl/[G(1−G_cl)] in mixed z and z⁻¹, 1 − 0.566z⁻¹; "just too much…" | 1 − G_cl was never factored: it must contain (z − 1), which cancels the plant pole and collapses C | Write G_cl = K(z+b)/zⁿ, so 1 − G_cl = (zⁿ − K(z+b))/zⁿ; divide out the known root (z − 1) → C = G_cl/[G(1−G_cl)] shrinks to a ratio of two first-order terms.  Then U = G_cl R/G, Y = G_cl R | R6 open |
| E2-1 | 1 | E2(a)(ii) ω at the stability limit (blank) | "K = 3.75, ω = ?" | Did not know that a₂ = 1 puts the roots on the circle at e^{±jθ} | At the Jury limit |a₂| = a₀: roots e^{±jθ}, 2cos θ = −a₁, ω = θ/T (rad/s) | R6 open |
| E2-2 | ½ | E2(a)(iii) ramp error (slip) | numerator 0.18/0.3 → Kv = 6 → 0.167 | K = 2 dropped in 0.2(z+0.8) at z = 1: 0.36 not 0.18 | Plug the actual K into 1 + CG before taking the limit; sanity: higher K, smaller error | R6 open |
| E2-3 | ½ | E2(b)(i) u(0) (slip) | u(0) = 10 − 7/(−0.8) = 18.75 | Row 19 (a^{k−1}) holds for k ≥ 1 only; at k = 0 that term is zero, so u(0) = 10 | Initial value: u(0) = lim z→∞ U(z) = 10; apply a^{k−1} rows from k = 1 | R6 open |

E3 sat 2026-11-30: 13.5/25 (`final-primer-e3-attempt-2026-11-30-marked.md`).  Below the line: retry R7 before E4.

| # | Marks lost | Item | What was written | Why wrong | Rule | Retry |
|---|---|---|---|---|---|---|
| E3-1 | ~5 (with follow-through) | 2×2 inverse, (sI − A)⁻¹ and (zI − Φ)⁻¹ (concept, twice) | [s −1; 0 s+2]⁻¹ = [1/(s+2), 1/(s(s+2)); 0, 1/s] | adj swaps the diagonal, but dividing by det = s(s+2) cancels: (1,1) = (s+2)/(s(s+2)) = 1/s.  For a triangular matrix each diagonal entry of the inverse is 1/(its own entry) | [a b; 0 d]⁻¹ = [1/a, −b/(ad); 0, 1/d].  Check: d/dt e^{At} at t = 0 must give A; the integrator state x₁ keeps the 1 (eigenvalue 1) in Φ | R7 open |
| E3-2 | 2 | Θ₁ = ∫₀ᵀ (1 − e^{−2σ})/2 dσ (slip) | [½ + e^{−2σ}/4] at T only → 0.4176 | ∫½ dσ = σ/2, not ½; lower limit dropped.  Θ₁ = T/2 − (1 − e^{−2T})/4 = 0.01758 | Evaluate both limits.  Sanity: Θ ≈ [T²/2; T] for small T (position cannot exceed T²/2 = 0.02 from a unit input) | R7 open |
| E3-3 | 2½ | (d)(ii), (iii) used the continuous A for one sample step (concept) | x(1) = A x(0) = [x₂(0); −2x₂(0)] → x(0) = [0; 0.1] | The discrete recursion is x(k+1) = Φx(k) + Θu(k); A is a rate, not a one-step map | After discretising, A and B disappear: every discrete question (W_C, W_O, recursion) uses Φ, Θ | R7 open |
| E3-4 | ½ | DC check (c) | lim G(s) = ½ vs 2.588, mismatch noticed, not traced | Left side is lim sG(s) (G(s) has an integrator, G(s) → ∞).  The mismatch was a real alarm: it came from Θ₁ and the inverse | lim sG(s) = lim (z − 1)G(z)/(Tz) (= (1 − z⁻¹)G/T).  A failed check means stop and trace (third time: E1-5) | R7 open |

## Mock B

Sat 2026-12-01: 40/100 (`final-mock-b-attempt-2026-12-01-marked.md`).  Out of time: Q3(c)–(d), Q4 blank.  Retries in `final-sprint.html`.

| # | Marks lost | Item | What was written | Why wrong | Rule | Retry |
|---|---|---|---|---|---|---|
| MB-3 | 5½ | Q3(a) (sI − A)⁻¹ for [s −1; 3 s+4] (concept) | triangular shortcut, det s(s+4) | corner 3 ≠ 0: det = s² + 4s + 3 | 1/(own entry) only when a corner is 0; companion det = plant polynomial | R8 open |
| MB-1 | 2 | Q2(a) K_p, K_v (concept) | K_p = lim(1−z⁻¹)CG; K_v = lim(1−z⁻¹)(1+CG)/T | step uses no extra (1−z⁻¹); in K_v the 1 also vanishes | K_p = lim CG, K_v = lim(1−z⁻¹)CG/T | R11 open |
| MB-2 | 1 | Q2(b)(ii) U without R (slip) | U = G_cl/G | U = G_cl R/G | write R = z/(z−1) in | R10 open |
| C2 | 5 | Q1(d) ZOH blank (knowledge) | "I forgot about this part" | — | G_ZAS = (1−z⁻¹)Z{G/s} | R9 open |
| E1-5 | ½ | Q1(c) step as z/(1−z), third time | | | z/(z−1) | sprint §10 |
