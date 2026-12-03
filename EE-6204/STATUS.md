# EE-6204 status

Systems Analysis.  Part 1: LP / NLP (Prof. Su Rong).  Part 2: random processes, Markov chains, queueing.  Part 3: decision analysis (AHP, decision trees, uncertainty).  History and settled quiz details: `LOG.md`.  Paths are relative to `EE-6204/`.

## Now

- **Next assessment: final exam, 60 %** (official Welcome announcement: Quiz 1 16 %, Quiz 2 16 %, Assignment 8 %, Exam 60 %).  Date, venue and 26S1 official rules are **not posted on NTULearn yet**.  Official paper shape (five NTU Library finals in `tests/`, 2023-24 S1 to 2025-26 S2): 3 h, closed book, 5 compulsory × 20 marks, Appendix A (queues) printed at the back.  **2025-26 S2 is the key paper** (current Part 1 lecturer's first, learner-reported): Q2 was LP duality + cost sensitivity, no NLP.  See `quizzes/final/final-intel.md`.
- **Current protocol step:** official 2025-26 S2 sat on paper 2026-12-03: **51.5/100** (Q1 15, Q2 8.5, Q3 10, Q4 4, Q5 14; 36 marks blank/unfinished; marked in `quizzes/final/final-2025-26-s2-attempt-2026-12-03-marked.md`).  **Next: work through `quizzes/final/final-relearn-2025-26-s2.html` until every check is green** (closes `quizzes/final/final-mistakes.md` #1–7), then `quizzes/final/final-gap-drill.html` (topics S2 did not test), then a timed cold mock to fix speed.  Primer review and `final-mock-a-guided.html` still pending.
- Lecturer scope bounds on file (transcripts, unofficial wording): Hungarian / assignment method out; Newton's method out (Week 4); branch and bound is final-exam material (Week 3) though 0 of 5 official papers test it; Prof. Su Rong flagged conceptual/verification KKT questions for Part 1B (Week 4), while historical Q2 papers test full Lagrange/KKT derivation.
- Open loops:
  1. Part 2 and Part 3 are not yet in either LaTeX note (`notes/beginner-notes.tex`, `notes/notes.tex`); both are covered in `quizzes/final/final-primer.html` (and Part 2 in `notes/quiz2-prep-learning.html`).
  2. Carried-forward mock weaknesses to drill in final mocks: LP sensitivity (blank in Quiz 1 Mock 2), DTMC inventory, CTMC rate balance, all queueing models (9/25 in Quiz 2 Mock), plus newly taught Part 3.
  3. Build `quizzes/final/final-mock-a-guided.html` and cold Mock B next, weighted by the official slot table (server-organisation comparison 5/5, DTMC inventory 4/5, Lagrange 4/5, LP sensitivity 4/5).

## Notes

- `notes/beginner-notes.tex` (+ PDF, 13 pp.) – teaching note, Part 1 only: LP modelling, graphical method, simplex, duality, sensitivity, integer LP, transportation / assignment, NLP, KKT.
- `notes/notes.tex` (+ PDF, 14 pp.) – review note, same scope.
- `notes/week-01-beginner-notes.tex` – old Week 1 supplement, kept, not maintained.
- `slides/sensitivity-analysis-simplex-method-v2.pptx` – nine-slide sensitivity teaching deck.

## Sources

| Source (`resources/`) | Pages | Covered in | Qualifier |
|---|---|---|---|
| `lecture-01-04-linear-and-nonlinear-programming.pdf` | 1–141 | beginner §1–9; review §1–6; `quizzes/final/final-primer.html` | Tableaux summarised selectively; primer cites slide ranges with pop-ups. |
| `introduction-to-linear-programming.pdf` | 1–43 | beginner §1–4; review §1–2 | |
| `EE6204_Exercises-part1.pdf` (keep this filename: iCloud sync target) | 5 pp. | both notes, Appendix A; `notes/exercises-part1-mock.html`; `quizzes/final/final-primer.html` (pp. 1–3) | Q3 B&B tree and Q4–Q5 completed in notes. |
| `week-01…03-transcript.txt` (cleaned) | Weeks 1–3 | both notes; `quizzes/final/final-intel.md` | Week 3 = exercise class. |
| `transcripts-raw/week-01…13-transcript.txt` & `week-13-25s2-transcript.txt` | Weeks 1–13 + 25S2 Wk 13 | Mined for Quiz 2 & Final intel (`quizzes/final/final-intel.md`) | Machine transcripts; 26S1 Wk 13 is noise (use 25S2 Wk 13). Not yet folded into LaTeX. |
| `part-2/lecture-00-probability-preliminaries.pdf` | 115 pp. | `notes/quiz2-prep-learning.html` & `quizzes/final/final-primer.html` (PDF pp. 103–110) | Poisson r.v. only; no LaTeX. |
| `part-2/lecture-01-random-processes.pdf` | 72 pp. | `notes/quiz2-prep-learning.html`; `quizzes/final/final-primer.html` (Q3–Q4) | No LaTeX. |
| `part-2/lecture-02-queuing-models.pdf` | 33 pp. | `notes/quiz2-prep-learning.html`; `quizzes/final/final-primer.html` (Q4) | Generating-function proof omitted; no LaTeX. |
| `part-2/exam-appendix.pdf` | 2 pp. | `quizzes/quiz-2-intel.md`; `quizzes/final/final-intel.md` & `final-primer.html` | Official Appendix A: M/M/1, M/M/1/N, M/M/m, Mᵇ/M/1. |
| `part-2/two-questions-random-process-queue.pdf`, `part-2/exercises-solution.pdf` | 7, 1 pp. | `notes/quiz2-prep-learning.html`; `quizzes/final/final-primer.html` | Lecturer's sample questions. |
| `part-2/main-points-lecture-{1,2,3}.pdf`, `part-2/queue-summary.pdf`, additional/handwritten notes | — | consistent with HTML pages | `dtmc-ctmc-notation-comparison.pdf` (18 pp.) not read in detail. |
| `part-3/decision-analysis-ahp.pdf` | 43 pp. | `quizzes/final/final-primer.html` (D1, EX5) | No LaTeX. |
| `part-3/decision-analysis-decision-tree.pdf`, `decision-tree-handwritten-notes.pdf` | 77, 9 pp. | `quizzes/final/final-primer.html` (D2–D3, EX5) | No LaTeX. |
| `part-3/decision-analysis-uncertainty.pdf` | 15 pp. | `quizzes/final/final-primer.html` (D4, EX5) | No LaTeX. |
| `part-3/decision-analysis-summary.pdf` | 14 pp. | `quizzes/final/final-primer.html` (Q5) | Lecturer's summary. |
| `part-3/three-questions.pdf`, `three-questions-solutions.pdf` | 11, 13 pp. | `quizzes/final/final-primer.html` (R3, D1, D2 citations) | Lecturer's sample questions with worked solutions. |
| `../assignments/decision-analysis-ahp-assignment.pdf` | 1–8 | not covered | Question paper only, no key. |
| `../tests/test-final-{2023-24-s1,2024-25-s1,2024-25-s2,2025-26-s1,2025-26-s2}.pdf` | 6–7 pp. each | `quizzes/final/final-intel.md` (slot table); primer card A1 | **Official** NTU Library finals, git-ignored; page images in git-ignored `quizzes/final/ntu-only/`.  2025-26 papers reserved for cold Steps 7–8. |
| `public-archive-2026-08-24/` | ~110 files | Mined for historical exam shape (`quizzes/final/final-intel.md`) | Unofficial student archive; keys not adopted. |

## Study pages

Open from `index.html`.  All are unofficial practice.

- `quizzes/final/final-primer.html` – Step 1 self-taught final primer (Q1–Q5 cards, exam-test questions, bridge questions, provision badges; "Low priority" badges on 0-of-5, never-flagged material (N1 Hessian/Sylvester + 1D search, R3 delivery-lag augmentation); card A1 before Q2 re-ranks topics by the five official papers; R3 now opens with the lecturer's PC-shop question + symbol table; 23 formula boxes, only N2, R3 and Q1 birth–death have question-first set-ups; 110 checks); checker `quizzes/final/final-check.py`.
- `quizzes/final/final-primer-review.html` – pre-mock review of every question asked and mistake made in the primer (L2 matrices, transportation u/v + loop, B&B child node, N2 tangent test, R3 letters, birth–death, resume/discard, server comparison, AHP weight vs local priority + CR slip, advisor tree retry, CE): 11 cards R1–R11, fresh numbers, formulas beside each question, 34 checks, plus a quick equation review table; checker `quizzes/final/final-primer-review-check.py`.  Also a private artifact (built copy, KaTeX inlined): https://claude.ai/artifact/LYgCgrr5keHdCxMTGh7sqh.
- `quizzes/final/final-equation-glance.html` – one-page equation glance before the test (primer-review table + dual-of-min, primal-cost-via-dual, ratio test rows + 7 traps from 2025-26 S2); no answer key, no checker.  Private artifact: https://claude.ai/artifact/Rv2qRyCPgztDz2d7FnzK4r.
- `quizzes/final/ntu-only/final-2025-26-s2-paper.html` – official 2025-26 S2 final as page images (git-ignored, NTU copyright) with 3 h timer, per-part "answered on paper" ticks, export block; no key, no checker.
- `quizzes/final/final-memory-refresh.html` – last-read refresh sheet: pass plan, one card per slot Q1–Q5 (recipe table with base/derived/Appx A tags, own traps), 9 recall flips; no checker (numbers quoted from the relearn checker).
- `quizzes/final/final-relearn-2025-26-s2.html` – relearn page for the 2025-26 S2 attempt: 5 cards R1–R5 by marks lost (queues, dual + all-costs Δ, DTMC steady state + 3-step, fee threshold + max β, graph + ratio test), official question finished as tables, fresh retry each, 30 checks; checker `quizzes/final/final-relearn-2025-26-s2-check.py`.  Also a private artifact (KaTeX and page images inlined; PDF and sibling links do not work there): https://claude.ai/artifact/2RLPJuUKuS1VfCdq8ZPBKh.
- `quizzes/final/final-gap-drill.html` – 10 cards G1–G10 on final topics absent from 2025-26 S2 (coverage map with official-paper counts; Lagrange + Δf*, primal simplex + labour cut, production–inventory transportation, CTMC rate balance, five uncertainty criteria, DTMC general m + sojourn, separate/pooled/fast queues + M/M/1/N, B&B, KKT check, AHP), fresh numbers, 40 checks; checker `quizzes/final/final-gap-drill-check.py`.  Private artifact: https://claude.ai/artifact/RKj9FLmyz7irae3gaexR6p.
- `notes/quiz1-prep-learning.html` – LP / simplex / sensitivity course, 10 modules, pivot walker.
- `notes/exercises-part1-mock.html` – the five Week 3 exercise problems as a marked mock.
- `notes/quiz2-prep-learning.html` – Part 2 course, 10 modules, 47 checks, steady-state solver, queue calculator; page images `notes/quiz2-pages/`.
- `quizzes/quiz-1-mcq-practice.html` / `.md` – 18-item MCQ mock in the official Quiz 1 format.
- `quizzes/quiz-1-prediction.html` / `.md` – free-response method drill (not the real format).
- `assessment/quiz.html` – second 27-item MCQ mock (`course-assessment` skill).  Frozen; do not add new work here.
- `quizzes/quiz-2-prediction.html` / `.md` – 25-box mock in the official Quiz 2 format; checker `quiz-2-prediction-check.py`.
- `quizzes/quiz-2-followup.html` – 20-box drill on the mock's misses.
- `quizzes/quiz-2-flashcards.html` – 41 cards; not checked page by page against the PDFs.
- Intel: `quizzes/quiz-1-intel.md`, `quizzes/quiz-2-intel.md`, `quizzes/final/final-intel.md`, `quizzes/quiz-1-official-announcement.pdf`.

## Unresolved

- Final-exam date, venue, and official 26S1 announcement (not yet posted on NTULearn).
- Four pages carry uncommitted local edits from 2026-10-15 that swap `../resources/`, `../notes/`, `../quizzes/` links for nonexistent `*-link/` folders: `notes/exercises-part1-mock.html`, `notes/quiz1-prep-learning.html`, `quizzes/quiz-1-mcq-practice.html`, `quizzes/quiz-1-prediction.html`.  Waiting for the learner to say revert or keep (also blocks flat-to-folder migration of `quiz-1-*` / `quiz-2-*`).
- `notes/quiz2-prep-learning.html`: one long inline formula overflows at phone width.
