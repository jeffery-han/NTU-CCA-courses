# EE-6221 status

Robotics and Intelligent Sensors.  Part 1: manipulator kinematics, robot control, mobile robots.  Part 2 (Prof. Hu Guoqiang, "HGQ"): sensors, vision, pose estimation, Kalman filter, vision-based control.  History and settled quiz details: `LOG.md`.  Paths are relative to `EE-6221/`.

## Now

- **Next assessment: final exam.**  Date and venue **not verified** (no NTULearn announcement on 2026-11-20; check the exam timetable).  Format, from all five official past papers in `tests/` (git-ignored): 3 h, closed book, 5 compulsory questions × 20 marks, fixed slots Q1 D-H, Q2 robot control, Q3 mobile-platform constraints + arm IK, Q4 homography, Q5 multi-sensor Kalman.  Part 2 scope HGQ Lec 2–4 (Week 8 transcript).  Evidence and conventions: `quizzes/final/final-intel.md`.
- Prep protocol (8 steps, as EE-6407): steps 1–2 built (`final-primer.html`, `final-mock-a-guided.html`).  D-H solid (19/20 on 24-25 S2 & Mock B).  2025-26 S1 Q2–Q5 sat 2026-11-27: **39/80** (Q2 15/20, Q3 11.5/20, Q4 10.5/20, Q5 2/20; 18 marks blank; closed #8–12).  **Next: work through `quizzes/final/final-relearn-2025-26-s1.html` and `quizzes/final/final-sprint.html` until every check is green (closes #6–7, #13, #15–19), then sit official 2025-26 S2 cold** (step 8 dress rehearsal).  Open items: `quizzes/final/final-mistakes.md` #6–7, #13–19.
- Open loops:
  1. Robot control, mobile-robot kinematics and all of Part 2 are in no LaTeX note (HTML pages only; HGQ Lec 5–6 has none).
  2. No Quiz 2 mistake record exists (`quizzes/quiz-02/quiz-02-mistakes.md` was never created).
  3. `resources/ee6221-tutor-exam-review-2026.pdf` pp. 27–58 (dynamics and control exam questions) are unused; candidate material for Mock B / H.

## Notes

- `notes/beginner-notes.tex` (+ PDF) – teaching note, manipulator kinematics only (frames, rotations, homogeneous transforms, D-H, inverse kinematics, trajectory planning, Jacobians).
- `notes/notes.tex` (+ PDF) – review note, same scope.
- `notes/week-01-beginner-notes.tex` – old Week 1 supplement, kept, not maintained.
- `assignments/ca2-report/ca2-humanoid-robots-report.tex` (+ PDF) – CA2 report, complete.

## Sources

| Source (`resources/`) | Pages | Covered in | Qualifier |
|---|---|---|---|
| `lecture-01-manipulator-kinematics.pdf` | 1–156 | beginner §1–8; review note; pp. 53–71, 91–108, 133–141 cited in `quizzes/final/` pages | Long manipulator derivations summarised. |
| `additional-materials/` (13 review and section PDFs) | all | partly, beginner §3–7 | Not cross-checked.  In that folder `example-3.1.pdf`, `week-05-velocity-kinematics.pdf` and `control-worked-example.pdf` are not covered. |
| `exercises-kinematics-not-for-submission.pdf`, `exercises-kinematics-solutions.pdf` | 1–2, 1–3 | Problem 1(c), 1(d) in both notes | Problem 1(a), (b) and Problem 2 not covered. |
| `lecture-02-robot-control.pdf` | 1–54 | pp. 6–13, 20–54 in `quizzes/final/final-primer.html` (C1–C6) | HTML only; single-link and polar dynamics derivation pp. 14–19 not covered. |
| `lecture-03-mobile-robot-kinematics.pdf` | 1–40 | pp. 20–31, 35–40 in `quizzes/final/final-primer.html` (M1–M3) | HTML only; wheel types, kinematic models (pp. 1–19) and Swedish wheel (pp. 32–34) not covered. |
| `additional-materials/review-week-06-control.pdf`, `robot-control-examples-additional-info.pdf`, `review-week-07-mobile-robot-kinematics.pdf` | 1, 3, 6 | `quizzes/final/final-primer.html` | Lecturer review sheets. |
| `exercises-robot-control-not-for-submission.pdf`, `exercises-robot-control-solutions.pdf` | 1, 5 | `quizzes/final/final-primer.html` C1–C2 | Handwritten solutions. |
| `../tests/test-final-2023-24-s2.pdf` … `-2025-26-s2.pdf` | 5 papers | topic map in `quizzes/final/final-intel.md` | Official, NTU-only, git-ignored.  2025-26 S1/S2 reserved for steps 7–8. |
| `part-2/part-2-lecture-01…04-….pdf` (HGQ Lec 1–4) | 42, 51, 46, 45 pp. | HTML only: `output/self-studying/beginner-notes-quiz-2.html`, `quizzes/quiz-02/quiz-02-*.html` | No LaTeX.  Lec 2 pp. 38–51 and Lec 3 p. 18, pp. 33–36 are reference-only per the lecturer. |
| `part-2/part-2-lectures-05-06-vision-based-control-estimation.pdf` | 42 pp. | not covered | |
| `part-2/part-2-summary.pdf` | 88 pp. | not covered | HGQ's own summary; start here for exam scope. |
| `ee6221-tutor-exam-review-2026.pdf` | slides 1–59 | pp. 4–26 used in `quizzes/quiz-01/quiz-01-mock-05.html` | Exam-style questions, not authenticated papers.  Row-6 sign error corrected in the mock key. |
| `peer-tutor-deck-04-quiz2-mobile-kalman.pptx` | — | slides 2–10 in `quizzes/quiz-02/quiz-02-sprint.html` | Last year's Quiz 2 paper plus mobile-robot and Kalman exam questions. |
| `week-01…04-transcript.txt` (cleaned) | Weeks 1–4 | Weeks 1–2 in both notes; 3–4 not covered | |
| `transcripts-raw/week-01…13-transcript.txt` | Weeks 1–13 | Weeks 8–10 mined for Quiz 2 intel; Weeks 5–7, 11–13 for final intel | All 13 gallery transcripts local (2026-11-20). |
| `course-syllabus.pdf`, `course-outline-part-01.pdf`, `cobot-programming-manual.pdf`, `important-notice-copyright.pdf` | all | course map only | Administrative. |
| `public-archive-2026-08-24/` | 19 files | 2015–18 and AY24-25 exam Q4/Q5 used in `quizzes/quiz-02/quiz-02-past-guided.html` | Unofficial solutions; two corrected in that page.  Rest unread. |

## Study pages

Open from `index.html`.  All are unofficial practice.  Each assessment has its own folder under `quizzes/` (`quiz-01/`, `quiz-02/`, `final/`) holding its pages, keys, checkers, intel, page images, its own `quiz-assets/` (KaTeX + figures) and `attempts/`; rule in the `quiz-prep` skill "Folder layout".

- Quiz 1 (`quizzes/quiz-01/`): `quiz-01-mock-01.html` … `-05.html` with keys in the matching `.md` (checker for 05: `quiz-01-mock-05-check.py`); `quiz-01-mock-02-q1-visual-answer.html` (interactive walkthrough); `quiz-01-stretch-01.html`; `quiz-01-tutor-kinematics-mock.html`; intel `quiz-01-intel.md`.  Marked attempts: `quiz-01-mock-0{1,2,5}-attempt-*-marked.md`, scans in `attempts/`.
- Part 2 teaching: `output/self-studying/beginner-notes-quiz-2.html` (full lessons for Lec 1–4), `beginner-notes.html` (Quiz 1 topics), `review-page.html`.  Built from `output/self-studying/notes-bank.json` by `build-beginner.py`; validate with `node output/self-studying/check-visual-lessons.cjs`.  Never rebuild with `--mode both`.
- Quiz 2 (`quizzes/quiz-02/`): `quiz-02-primer.html`, `quiz-02-guided.html`, `quiz-02-past-guided.html` (real past exam questions), `quiz-02-mock-01.html` / `.md`, `quiz-02-kalman-sprint.html`, `quiz-02-sprint.html` (last year's paper + variants), `quiz-02-final-mocks.html` (Papers A, B), `quiz-02-mocks-cd.html` (Papers C, D); intel `quiz-02-intel.md`.  Each has a checker `<page>-check.py`.  Page images: `quiz-02-primer-pages/`, `quiz-02-past-pages/`, `quiz-02-sprint-pages/`.
- Final (`quizzes/final/`): `final-primer.html` (step 1, full self-taught reading material for all 13 slots Q1–Q5), `final-mock-a-guided.html` (step 2, full 5 × 20 paper in checked steps); `final-mock-b.html` (step 3, cold 5 × 20 paper, answer-free; key and rubric `final-mock-b.md`, checker `final-mock-b-check.py`); `final-relearn-q2-q5.html` (step 4 retrain from Mock B: Hz gains, hybrid force servo, force-joint disturbance, wheel l/α/β and rows, platform speeds, w/V/IK, homography rows and counts, Kalman information form, formula card; checker `final-relearn-q2-q5-check.py`); `final-mock-c.html` (step 5, cold 5 × 20 weighted to mistakes #6–14; key `final-mock-c.md`, checker `final-mock-c-check.py`); `ntu-only/final-2025-26-s1.html` (git-ignored local copy of official 2025-26 S1 paper, cold 5 × 20, 3 h, answer-free; key `ntu-only/final-2025-26-s1.md`, checker `ntu-only/final-2025-26-s1-check.py`); `final-relearn-q1-q2.html` (retrain: D-H offsets, α sign, right-handed y, Part 6 official 2024-25 S2 Q1 D-H, Part 7 what goes in β, Part 8 official 2024-25 S1 Q2 hybrid control + disturbances; figure crops in git-ignored `quizzes/final/ntu-only/`; checker `final-relearn-q1-q2-check.py`); `final-relearn-2025-26-s1.html` (retrain from official 2025-26 S1 Q2–Q5 39/80, largest loss first: N-sensor Kalman gains and information form, homography group counts by line split and row entries, fixed-wheel rows `[1,0,-y]`/`[0,1,x]`, IK numbers with `q3` from distance, `β` signs and coupled `α⁻¹d`; also published as a private claude.ai artifact; checker `final-relearn-2025-26-s1-check.py`); `final-relearn-hybrid-control.html` (retrain from 2024-25 S1 Q2 10/20: motion vs force subspace, 1/ke force servo, keeping α in disturbance equations, ke/m3 force disturbance, fresh 20-mark retry; checker `final-relearn-hybrid-control-check.py`); `final-sprint.html` (15-min targeted drill closing open items #6–7, #13, #15–19 across Q1–Q5; checker `final-sprint-check.py`); intel `final-intel.md`.  Checker `final-check.py`; page images `final-pages/`.  Marked attempts (script transcription + marks; read these, not the scans): `final-mock-a-attempt-2026-11-24-marked.md`, `final-2024-25-s2-attempt-2026-11-25-marked.md`, `final-mock-b-attempt-2026-11-26-marked.md`, `final-2024-25-s1-attempt-2026-11-26-marked.md`, `final-2025-26-s1-attempt-2026-11-27-marked.md`; scans in `attempts/`.

## Unresolved

- Final-exam date, venue and calculator rule (see Now).
- Two illegible cells in the Mock 1 script (`quizzes/quiz-01/attempts/quiz-01-mock-01-2026-09-17.pdf`) were never confirmed by the learner.
