# EE6204 Final Exam — Intelligence File

Gathered 2026-12-01; rebuilt 2026-12-02 around the five **official NTU Library finals** (`EE-6204/tests/`, git-ignored, NTU copyright). Official papers are the highest-priority evidence; unofficial archives only fill gaps.

## Sources consulted

| Source | Origin / Trust | What it gives |
|---|---|---|
| **`tests/test-final-2025-26-s2.pdf`** (Apr/May 2026) | **Official past final — most important.** Learner reports (unofficial) that the current Part 1 lecturer started that semester; `quiz-1-intel.md` also dates the current run from the Feb 2026 sitting | Q1 formulation + graphical; Q2 dual + simplex + all-costs Δ; Q3 DTMC inventory; Q4 M/M/3 vs fast M/M/1; Q5 decision tree + √x utility fee. |
| `tests/test-final-2025-26-s1.pdf`, `-2024-25-s2.pdf`, `-2024-25-s1.pdf`, `-2023-24-s1.pdf` | **Official past finals** (NTU Library, Graduates folder; fetched 2026-12-02) | Slot table below. No 2023-24 S2 paper exists in the library. |
| NTULearn Announcements (re-read 2026-12-01; see `LOG.md`) | **Official** | Weighting ("Welcome"): Quiz 1 16%, Quiz 2 16%, Assignment 8%, **Final Exam 60%**. No final-exam announcement posted yet (date, venue, calculator rule unconfirmed locally — check NTULearn / exam timetable). |
| `resources/public-archive-2026-08-24/course-outline/ee6204-obtl-abridged.pdf` | Official syllabus (AY2023-24) | 3-hour final examination covering ILO 1–16 (LP, NLP, Random Processes, Queuing Models, Decision Analysis). |
| `resources/part-2/exam-appendix.pdf` | **Official** (supplied on NTULearn) | **Appendix A** (2 pages): closed-form formulas ($\rho, \pi_0, \pi_k, L, Q, W, D$) for M/M/1, M/M/1/N, M/M/m, and $M^b$/M/1. Confirmed by Dr. Patricia Wong (Week 8 & 9 transcripts) to be provided in **both Quiz 2 and the Final Exam**. |
| `resources/transcripts-raw/week-01…13` + `week-13-25s2-transcript.txt` | Lecturer remarks (raw machine transcript; wording approximate) | Scope boundaries, exclusions, and "provided vs memorize" statements (table below). |
| `resources/part-2/two-questions-random-process-queue.pdf` & `resources/part-3/three-questions.pdf` (+ solutions) | **Official** lecturer sample questions | Exact exam-style phrasing and worked-solution depth for DTMC, Queues, Decision Tree/EVSI, and AHP (confirms AHP $RI$ is given in the question text). |
| `resources/public-archive-2026-08-24/past-exam-solutions-2012-2019/` | **Unofficial** public scans + student solutions | Older papers (2012–2019); superseded by the official papers for shape and recent patterns. |
| `resources/public-archive-2026-08-24/topic-explainers/EE6204-热门考点分析.xlsx` & `past-exam-walkthroughs-2015-2023/` | **Unofficial** student frequency table & walkthroughs (7 papers, 2015–2023) | Historical slot distribution (Q1–Q5). Student answer keys are never adopted; all primer/mock math is re-derived independently. |

## Paper shape (official, all five NTU Library finals)

- **Rules:** 3 hours, closed book, **5 compulsory questions, equal marks (5 × 20 = 100)**, Appendix A (M/M/1, M/M/1/N, M/M/m, $M^b$/M/1) printed at the back. Identical in every official paper 2023-24 S1 → 2025-26 S2. 26S1 date, venue and calculator rule: not posted yet.
- **Slot table (marks in brackets):**

| Paper | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| **2025-26 S2** ★ | LP formulation (5) + graphical, "draw proportionally" (15) | Dual of min LP with ≥ rows, solved by simplex (10) + all cost coefficients +Δ, range keeping basis (10). **No NLP.** | DTMC piano inventory, Poisson λ=½, restock when sold out: P in e (5), steady state + meaning (8), 3-step prob (7) | 3 parallel officers vs 1 team 3× faster: L, Q, W, D (12), compare (4), which matters most (4) | Decision tree food truck + partner fee y (12); √x utility, max contingent fee β (8) |
| 2025-26 S1 | Formulation, 3 products (5) + simplex (12) + max labour-budget cut (3) | Production–inventory transportation with holding/back-order (10) + Lagrange, 2 equality constraints (10) | DTMC bread: P (9), steady-state equations only (4), 2-step probs (7) | CTMC book reservation rate balance (9) + M/M/3 catering + suggestion (11) | √x utility max upgrade fee (11); Laplace + regret (9) |
| 2024-25 S2 | Simplex, min with equality row (12) + one cost +Δ (5) + Phase I artificial cost for max (3) | Lagrange (10) + RHS +Δ change in f* (2) + assignment 4×5 forbidden cells (8) | DTMC watches: P (9), sojourn (3), general m (8) | M/M/3 vs M/M/1 at 18 (identify, L Q W D, compare, recommend) | Pessimism, optimism, Laplace, regret, Hurwicz K ranges |
| 2024-25 S1 | Transportation: formulate (3), VAM + algorithm (15), cell cost +Δ (2) | Container NLP formulate (5) + Lagrange (15) | CTMC makeup artist: steady state + rate (8), 5-state (12) | 3×M/M/1 (λ/3) vs M/M/1 (3μ) vs M/M/3, symbolic W, stability, rank | Decision tree diamonds: final asset positions + probabilities (20) |
| 2023-24 S1 | Formulation, 3 products (5) + simplex (12) + max packing-budget cut (3) | Container NLP + Lagrange (12) + Δ volume −5 % (3) | DTMC bulbs: P, sojourn, steady state in e, 4-step | M/M/1, M/M/1/3, M³/M/1, M/M/3: L, W, break-even, choose | Pessimism, optimism, regret, Hurwicz p ranges |

- **Counts across 5:** LP formulation 3 · simplex 4 · LP sensitivity 4 · graphical 1 · duality 1 · transportation 2 · B&B **0** · assignment 1 · Lagrange equality 4 · NLP Δf* 2 · KKT **0** · Hessian **0** · DTMC inventory 4 · CTMC 2 · server-organisation comparison **5** · uncertainty criteria 3 · √x utility fee 2 · decision tree 2 · AHP **0** · EVSI **0**.
- **Reading:** Part 1 (Q1–Q2) is the only part whose setter changed; the 2025-26 S2 paper is the best guide to it, and its Q1 wording ("Formulate an optimization problem for the company to maximize the profit…") matches 2025-26 S1 and 2023-24 S1, so formulation + simplex/graphical + sensitivity is the safest core. Q3–Q5 patterns are stable across all five years.
- **Older unofficial archive (2015–2023):** additionally showed unconstrained Hessian, KKT, 2-week DTMC augmentation and AHP; none of these appears in an official paper.

## What IS provided vs what MUST be memorized / derived

| Item | Status | Source |
|---|---|---|
| **M/M/1, M/M/1/N, M/M/m, $M^b$/M/1** formulas ($\rho, \pi_0, \pi_k, L, Q, W, D$) | **Provided in Appendix A** (`exam-appendix.pdf`, 2 pp.) | Week 8 & Week 9 transcripts (Dr. Patricia Wong: *"all the formulas are in the exam appendix... we will have it in exam and also in quiz"*). |
| **AHP Random Index $RI$** (e.g., $n=3 \Rightarrow 0.58$, $n=4 \Rightarrow 0.90$) | **Provided in the question text** (when CR is asked) | Week 10 transcript (*"RI will be given for the particular n"*), Week 13-25s2 transcript (*"RI is given to be 0.58 in the question"*), `three-questions.pdf` p. 7. |
| **Pairwise comparison matrices, payoff/cost tables, utility functions** | **Provided in the question text** | Week 11 transcript & `three-questions.pdf`. |
| **ALL Part 1 LP / Sensitivity / Transportation / B&B / NLP / Lagrange / KKT formulas** | **NOT provided — Memorize / Derive** | Week 3 transcript (Prof. Su Rong: *"In the exam, we will not give you the table. You have to memorize. It's not going to be in the appendix."*). |
| **Probability & Poisson / Geometric / Exponential** PMFs, CDFs, means, memoryless property | **NOT provided — Memorize / Derive** | Absent from `exam-appendix.pdf`. |
| **DTMC & CTMC** ($P^n$, $\pi(n)=\pi(0)P^n$, $Y=YP$, $E(T_i)=1/(1-p_{ii})$, $Q$ row-sum 0, $\pi Q=0$, rate balance, Birth–Death product, $R=p\pi_1$, availability) | **NOT provided — Memorize / Derive** | Absent from `exam-appendix.pdf`. |
| **Little's Law, M/M/1 waiting-time CDFs ($F_d(t), F_w(t)$), server idle proportion, M/M/1/N $\rho=1$** | **NOT provided — Memorize / Derive** | Absent from `exam-appendix.pdf`; $F_d, F_w$ derived in Week 8 (`lecture-02` pp. 13–16). |
| **ALL Part 3 formulas** (AHP synthesis, $CI, CR \le 0.1$, composite priority; Decision Tree fold-back; $RP = EV - CE$; $EVSI = EVWSI - EVWOI$; Hurwicz, Savage Regret, Laplace) | **NOT provided — Memorize / Derive** | Absent from `exam-appendix.pdf`; summarised in `decision-analysis-summary.pdf`. |

## Lecturer scope statements & exclusions (transcripts)

- **Hungarian / Assignment method — OUT:** Week 3 transcript (Prof. Su Rong): tested in **neither Quiz 1 nor the final exam**.
- **Hungarian / Assignment note:** 2024-25 S2 Q2(c) (earlier lecturer) tested a 4×5 assignment problem; this semester's lecturer excluded it, so it stays out.
- **Branch & Bound (Integer LP) — IN (lecturer) but 0 of 5 official papers:** Week 3 transcript (Prof. Su Rong): explicitly flagged as **final-exam material**. Also: for 2-variable integer LPs, never enumerate lattice points (*"whenever you enumerate, I will give you zero marks"*).
- **Newton's method (1D & multivariable) — OUT:** Week 4 transcript (Prof. Su Rong): *"Newton method, we can ignore that."*
- **Part 1 NLP / KKT emphasis (26S1 vs historical conflict):**
  - *Prof. Su Rong (26S1 Week 4 transcript):* stated he expects conceptual questions and verifying whether a given $(X^*, \lambda^*, \mu^*)$ satisfies KKT/optimality rather than heavy algebraic solving, and warned he may flip min to max in the exam.
  - *Official papers:* the 2025-26 S2 paper (current lecturer) had **no NLP**; the four older official papers asked Lagrange with equality constraints (+ Δf* twice), never KKT or Hessian.
  - *Prep decision (2026-12-02):* Lagrange equality first; KKT only at the conceptual/verification level; Hessian last.
- **Part 2 Rate Balance:** Week 7 transcript (Dr. Patricia Wong): *"don't remember the formula... outflow from state j = inflow into state j"* directly from the transition diagram.
- **Part 3 Savage Regret:** Week 13-25s2 transcript: remember the principle (column best minus entry, absolute value, then minimax), not blind symbol recall.

## Slide-verified convention list

1. **Simplex tableau signs (`lecture-01-04` p. 26):**
   - *Minimization:* bottom row $C^T - C_0^T A$, RHS corner $-C_0^T B$ $\Rightarrow$ optimal $z = -(\text{bottom-right entry})$.
   - *Maximization:* bottom row $-C^T + C_0^T A$, RHS corner $+C_0^T B$ $\Rightarrow$ optimal $z = +(\text{bottom-right entry})$.
   - Both stop when **no entry in the bottom row (excluding RHS) is negative**.
2. **LP sensitivity tableau (`lecture-01-04` pp. 49–50):**
   - Final max tableau has slack block $S = B^{-1}$, shadow prices $y^T = C_B^T S$, body $S A^*$, RHS $S B$, reduced costs $y^T A^* - C^{*T}$, objective $y^T B$. Under changes $A^*_c, B_c, C^*_c$, substitute into $S A^*_c$, $S B_c$, $y^T A^*_c - C^{*T}_c$, $y^T B_c$.
3. **NLP & KKT sign convention (`lecture-01-04` pp. 129, 132, 139–140):**
   - Standard form is **Minimize** $f(X)$ s.t. $h_i(X)=0$ and **$g_j(X) \le 0$** (convert $\max f$ to $\min(-f)$, and $a(X)\ge b$ to $b-a(X)\le 0$).
   - $L(X,\lambda,\mu) = f(X) + \sum \lambda_i h_i(X) + \sum \mu_j g_j(X)$, with $\mu_j \ge 0$, $\mu_j g_j = 0$.
   - Convexity certificate: $f$ convex, all $g_j$ convex (in $g_j\le 0$ form), all $h_i$ linear $\Rightarrow$ any KKT point is globally optimal.
   - Sensitivity with $h_i = h'_i - \alpha_i = 0$ and $g_j = g'_j - \beta_j \le 0$: $\Delta f^* \approx -\sum \lambda_i^* \Delta \alpha_i - \sum \mu_j^* \Delta \beta_j$.
4. **DTMC / CTMC / Queues:**
   - DTMC $Y = YP$, $E(T_i) = 1/(1-p_{ii})$. CTMC $Q$ rows sum to $0$, $\pi Q = 0$, $T_i \sim \mathrm{EXP}(-q_{ii})$, production rate $R = p\pi_1$.
   - Queueing notation: $L$ (in system), $Q$ (in queue), $W$ (time in system), $D$ (delay in queue). **Important:** Appendix A's M/M/1/N formulas for $W$ and $D$ divide by **nominal $\lambda$** ($W = L/\lambda$, $D = Q/\lambda$), matching Lecture Eg 4.1 (`lecture-02` p. 19). Use Appendix A directly unless a question explicitly specifies effective arrival rate $\lambda_{\text{eff}} = \lambda(1-\pi_N)$.
5. **Part 3 Decision Analysis (`decision-analysis-summary.pdf`):**
   - AHP: column-normalize then row-average; $CI = (\lambda_{\max}-n)/(n-1)$; $CR = CI/RI \le 0.1$ acceptable; composite priority $= (\text{Level 3 matrix})(\text{Level 2 vector})$.
   - Risk: $RP(L) = EV(L) - CE(L)$ ($>0$ averse, $=0$ neutral, $<0$ seeking); $EVSI = EVWSI\text{ (costless test)} - EVWOI$.
   - Uncertainty: Hurwicz $H = C_{\text{opt}}(\text{best}) + (1-C_{\text{opt}})(\text{worst})$ (best = max payoff or min cost); Savage regret $r_{ij} = |g_j^* - g_{ij}|$ where $g_j^*$ is column best, then minimax on regret.

## Carried-forward open weaknesses (from Quiz 1 & Quiz 2 mocks)

Prioritize these in mocks and retraining:
1. **LP sensitivity analysis** (Quiz 1 Mock 2 Section C: all 8 items left blank) — RHS feasibility ranges, shadow prices, objective ranges, pricing a new variable.
2. **LP special cases** (Quiz 1 Mock 2 A6/B9): unbounded feasible region $\neq$ unbounded objective; degeneracy (basic RHS $= 0$) $\neq$ alternative optima (nonbasic reduced cost $= 0$).
3. **DTMC inventory modelling** (Quiz 2 Mock Q2: 1/6) — tail probability $p_{i0} = P(D \ge i)$ vs $P(D=i)$, and mean sojourn $E(T_i)=1/(1-p_{ii})$.
4. **CTMC rate balance & production rate** (Quiz 2 Mock Q3: 2/5) — generator diagonal $-q_{ii}$, resume vs discard arrows, $R = p\pi_1$.
5. **All queueing models** (Quiz 2 Mock Q4: blank) — selecting the right Appendix A block, per-server $\mu$ in M/M/m, idle fraction $\pi_0 + \frac{1}{2}\pi_1$, M/M/1 waiting-time CDFs $F_d(t), F_w(t)$.
6. **Part 3 Decision Analysis** — newly taught, not yet mocked.

## Final-exam protocol

| Step | Material | Mode | Status |
|---|---|---|---|
| 1 | `final-primer.html` | Self-taught primer; card A1 (before Q2) re-ranks it by the official papers | Q1 done; Q2–Q5 **current** |
| 2 | `final-mock-a-guided.html` | Full 5×20 paper broken into checked steps | Next |
| 3 | `final-mock-b.html` / `.md` | Cold, 3 h, handwritten; graded | Pending |
| 4 | `final-mistakes.md` | Retrain every lost mark on fresh variants | Pending |
| 5 | `final-mock-c.html` / `.md` | Cold, new numbers weighted to open mistakes | Pending |
| 6 | Hard mock H | Cold, tougher traps & mixed twists | Pending |
| 7 | `tests/test-final-2025-26-s1.pdf` (cold) | Official paper, exam conditions, graded & retrained | Pending |
| 8 | `tests/test-final-2025-26-s2.pdf` (cold dress rehearsal) | The current lecturer's paper, timed 3 h + mistakes-log re-test | Pending |

The two 2025-26 papers are reserved for steps 7–8: no mock or primer reuses their numbers. The 2024-25 and 2023-24 official papers may be mined for mocks B, C and H.
