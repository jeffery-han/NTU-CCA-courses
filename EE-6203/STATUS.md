# EE-6203 status

Computer Control Systems.  Three teaching blocks: C. Wen Ch 1–4 (Weeks 1–4), Lee Peng Hin "LPH" Lect 1–5 (state space, optimal control), C. Wen Ch 5–6 (Weeks 10–12).  History and settled quiz details: `LOG.md`.  Paths are relative to `EE-6203/`.

## Now

- **Next assessment: final exam, Tue 1 Dec 2026** (date from the learner; time, venue and calculator rule not verified).  Format: 3 h, four questions × 25 marks, 60 % (Wen Weeks 1–2, Lee Week 5 transcripts).  Slots, unofficial (2022–23 walkthroughs): Q1 Wen Ch 1–3, Q2 Wen Ch 4–6, Q3 Lee Lect 1–3, Q4 Lee Lect 3–5.  Evidence and conventions: `quizzes/final/final-intel.md`.
- Prep (`final-intel.md` protocol): E1 16.5, E2 20.0, E3 13.5/25; E4 skipped.  **Mock B sat 1 Dec: 40/100** (`quizzes/final/final-mock-b-attempt-2026-12-01-marked.md`; Q4 and Q3(c)–(d) unreached, Q1(d) ZOH blank).  **Next: `quizzes/final/final-sprint.html` (Q4 via E4 first, then Q3 Φ/Θ, ZOH, deadbeat U), then the exam.**
- Open loops:
  1. No official past paper is local: download EE6203 papers from the NTU Library into `tests/` (git-ignored) for the last protocol step.
  2. NTULearn not synced since 27 Oct (no browser on 27 Nov): check for a final-exam announcement.
  3. Quiz 3 mistakes carried into `quizzes/final/final-mistakes.md` C1–C7; they close through Mock B Q2.
  4. No LaTeX note covers anything after Ch 4 (LPH Lect 1–5, Wen Ch 5–6).  Those topics exist only as HTML study pages.

## Notes

This course uses its own note filenames instead of `beginner-notes.tex` / `notes.tex`; keep them.

- `notes/quiz1-prep-learning.tex` (+ PDF, 30 pp.) – teaching note, Ch 1–4, with a Quiz 1 appendix.
- `notes/quiz1-prep-reviewing.tex` (+ PDF, 9 pp.) – review note, Ch 1–4.
- `notes/week-01-zero-background-notes.tex` – old Week 1 supplement, kept, not maintained.
- `notes/quiz1-prep-reviewing-pre-rename-2026-08-24.pdf` – superseded build, kept for traceability.

## Sources

| Source (`resources/`) | Pages | Covered in | Qualifier |
|---|---|---|---|
| `lecture-notes-weeks-01-04.pdf` (Wen Ch 1–4) | 1–225 | both `.tex` notes; `notes/quiz1-prep-learning.html` | Full at note depth.  pp. 196–225 are a recap.  Ch 4 = pp. 144–195. |
| `course-exercises.pdf`, `course-exercises-solutions.pdf` | 1–5, 1–26 | both `.tex` notes (representative methods) | Solutions are an unofficial compilation; re-derive before use. |
| `lph-lecture-01-…pdf`, `-02-…`, `-03-…` (§1–13) | 28, 20, 31 pp. | `notes/quiz2-prep-learning.html` only | No LaTeX.  Ex 1.3, 1.8, 2.8, 2.9, 3.6 summarised, not worked. |
| `lph-lecture-01-slide-40-theta-note.pdf`, `lph-matrix-basics-summary.pdf` | 1, 3 pp. | `notes/quiz2-prep-learning.html` Modules 3, 0 | |
| `lph-lecture-04-observers-integral-control.pdf` (§14–21) | 30 pp. | pp. 1–30 in `quizzes/final/final-primer.html` O1–O3 | Primer depth; no LaTeX.  p. 15 (Ex 4.4) typo: B_a printed 0.05 for T²/2 = 0.005, so −0.15u should be +0.075u (my check, simulated). |
| `lph-lecture-05-optimal-control-lqr.pdf` (§22–23) | 26 pp. | pp. 10–26 in `quizzes/final/final-primer.html` L1–L2 | Primer depth; pp. 1–9 (dynamic-programming intro) not covered.  p. 26 typo (0.2807 for 0.2087). |
| `lph-transform-table-ay2018-19-s1.pdf` | 2 pp. | rows 3–5, 8, 18–20, 24, shifts quoted beside their use in `quizzes/final/final-primer.html` (cards Z1–Z3, D1, S1; E1–E3) | The table issued in LPH's quiz and exam (exam Appendix A); pages in `final-pages/`. |
| `lecture-notes-chapters-05-06.pdf` (Wen Ch 5–6) | 1–151 | `quizzes/quiz-03/quiz-03-primer.html` only | Primer depth.  Ex 5.5, Ex 5.13 and §6.6–6.7 summarised.  No LaTeX. |
| `week-01…07-transcript.txt` (cleaned) | Weeks 1–7 | Weeks 1–3 in the `.tex` notes; 4–7 mined for quiz rules only | Week 7 file is the 26 Sep make-up lecture. |
| `transcripts-raw/week-01…12-transcript.txt` | Weeks 1–12 | Weeks 8–12 raw only; 10–12 mined for Quiz 3 intel; 1–2, 5, 8–9 for final intel | Machine transcripts; do not adopt their wording. |
| `public-archive-2026-08-24/` | 163 files | 2022–23 walkthroughs, the past-final topic spreadsheet, one Ch 4 example, two explainers used as question-pattern evidence (`quizzes/final/final-intel.md`) | Unofficial student material; index in its `README.md`.  Rest unread. |

## Study pages

Open from `index.html`.  All are unofficial practice.

- `quizzes/final/final-primer.html` – light final primer, 14 cards over the four slots, 21 checks, slide pop-ups from `quizzes/final/final-pages/`, plus one answer-free exam-style exercise per part (E1–E4, key `final-primer-exercises.md`); checker `final-check.py`.
- `quizzes/final/final-relearn-e1-e3.html` – relearn page from the marked E1–E3: one section per open mistake (E1-2…E3-4, C1), rule, retries R2–R7 with checks; checker `final-relearn-e1-e3-check.py`.
- `quizzes/final/final-formula-sheet.html` – one-page formula sheet for Q1–Q4, base/derived labels, conventions, checks; no answer key (KaTeX render-checked).  Also a private artifact.
- `quizzes/final/final-sprint.html` – exam-day sprint from the marked Mock B and the unseen E4: 11 sections ordered by marks (blurry black-ink parts tagged), retries R8–R12 and E4 with checks; checker `final-sprint-check.py`.  Also published as a private artifact.
- `quizzes/final/final-mock-b.html` / `.md` – cold 4 × 25 paper, 3 h, with key and rubric; checker `final-mock-b-check.py`.
- Final records: `quizzes/final/final-intel.md`, `final-mistakes.md`.

- `notes/quiz1-prep-learning.html` – Ch 1–4 course, 6 modules, 48 checks, 2 mocks.
- `notes/quiz2-prep-learning.html` – LPH Lect 1–3 from zero, 12 modules, 71 checks; checker `notes/quiz2-prep-learning-check.py`; slide images `notes/quiz2-slides/`.
- `quizzes/quiz-01/quiz-01-evaluation-set.html` (+ `…-solutions.tex/.pdf`) – 44-item Ch 1–3 diagnostic.
- `quizzes/quiz-01/quiz-01-prediction-papers.html` – four Quiz 1 papers.
- `quizzes/quiz-02/quiz-02-prediction-paper.html` / `.md` – one 25-mark question; checker `quiz-02-prediction-check.py`.
- `quizzes/quiz-02/quiz-02-mock-tests.html` / `.md` – three 3-question papers; checker `quiz-02-mock-tests-check.py`.
- `quizzes/quiz-02/quiz-02-mock-test-a-solutions.html`, `quiz-02-mock-q1-rlc-explainer.html`, `quiz-02-transfer-function-explainer.html`, `quiz-02-complete-process-explainer.html` (checker `quiz-02-complete-process-check.py`) – worked walkthroughs for Test A.
- `quizzes/quiz-02/quiz-02-quick-reminder.html` – one-page Quiz 2 recall sheet.
- `quizzes/quiz-03/quiz-03-primer.html` – Ch 4–6 primer with beginner "Start here" blocks; checker `quiz-03-check.py`; page images `quizzes/quiz-03/quiz3-pages/`.
- `quizzes/quiz-03/quiz-03-mock-a.html` / `.md` (answer-free), `quiz-03-mock-b.html` / `.md` (step-by-step walkthrough) – checker `quiz-03-check.py`.
- `quizzes/quiz-03/quiz-03-mock-c.html`, `quiz-03-mock-d.html` – timed papers in the real Quiz 3 format (4 MCQ + 3 written); checker `quiz-03-mock-cd-check.py`.
- `quizzes/quiz-03/quiz-03-commute.html` – phone cram sheet ordered by marks lost.
- Intel and records: `quizzes/quiz-02/quiz-02-intel.md`, `quiz-03-intel.md`, `quiz-03-mistakes.md`, `quiz-03/attempts/`.

## Unresolved

- Final-exam time, venue and calculator rule (not on NTULearn as of the 27 Oct sync).
- Whether 2024–2026 papers keep the 23-S1 slot split; no official paper is held locally (the archive stops at AY2018-19 solutions and 2015–2023 personal walkthroughs).
