# Course plan: AY2026-27 Semester 2 (Jan–May 2027)

Built 2026-12-04.  Times and exams: `timetable-ay2026-27-s2.md` (official, GSLink).  Rules: `curriculum.md`.
Difficulty verdicts are **unofficial** student opinion (RedNote, GitHub); treat them as hints, not facts.

## Constraints

- Done in S1: EE6203, EE6204, EE6221, EE6407, which are the 4 specialized electives.  Every remaining course can be any elective.
- Need 10 courses total → 6 left.  **EE6009 internship is already one of them**, and the limit is 5 courses per semester, so S2 = EE6009 + **3 or 4** others.
- Rule from the learner: take 4 only if all four are easy to pass; otherwise take 3.
- Assumption: the internship fills weekdays, so prefer **evening** classes.  Daytime options are marked ☀.
- Career direction (from the learner's EE6221 CA2 report, Sec. 9): **AI infrastructure for the robot-learning train → deploy → collect → retrain cycle**.  So the plan favours deep learning, foundation models, vision and NLP over power and comms.

## Candidates

| Course | Class | Exam | Career fit | Pass difficulty (unofficial) | Evidence |
|---|---|---|---|---|---|
| EE7207 Neural Networks & Deep Learning | Thu eve | Tue 27 Apr 17:00 | ★★★ | Medium.  Weeks 1–7 (Mao Kezhi, also taught the EE6407 ML half) are clean, and the exam has ~1 past + 1 modified question from them.  The second half is a fitting risk (question types change yearly).  "3 past papers + one PPT pass → 3.5" | RedNote S3, S7; 3 past papers in GitHub `Dennis-JwWeng/NTU-EE7207-Peer-Tutoring` |
| EE7208 Advances in Foundation Models | Tue eve | **none** | ★★★ (VLA / LLM training is the career core) | **Unknown**: no review exists on RedNote, GitHub or the web (searched 2026-12-04); likely a new course.  No final exam, so likely project/report heavy | official timetable only |
| EE6405 Natural Language Processing | Fri 19:00–20:50 | **none** | ★★ (transformers, LLM basics) | Easy.  Per-lecture mini quizzes + coursework; "can't really fail" | RedNote S4 |
| EE6222 Machine Vision | Wed eve | Fri 23 Apr 09:00 | ★★ (robot perception) | Medium; **reviews conflict**.  All agree the quiz is easy, grading is lenient and there is no attendance.  One 2025-26 poster says 1–2 days of revision with Jiang's key points; another rates it 5/5 hard, with questions "getting more creative" and fitting past papers risky | RedNote S5, S8, R2, R3; cheat sheets in `bibuzhang-crypto/NTU_EEE_SPML` |
| EE6497 Pattern Recognition & Deep Learning ☀ | Tue 09:30 | Fri 30 Apr 09:00 (2 h) | ★★★ | Medium, **not "easy"**.  Many small graded tasks (2 quizzes, 2 homeworks, 1 assignment/survey report, 5 % attendance by online sign-in, reportedly doable remotely).  Open-book final, but past papers "have zero effect", so you need real understanding.  Easy if you've done DL projects | R2, R3; GitHub `Wccurate/NTU_EE6497_Cheatsheets`, `503133214/ee6497-survey-template` |
| EE6483 AI & Data Mining | Thu eve (A) / Thu 09:30 ☀ (B) | Fri 23 Apr 14:30 (2 h) | ★★ | Easy coursework + group project; the 2-hour open-book final has so many questions that "nobody finishes" | RedNote S4, S5, S11, R3 |
| EE6427 Video Analysis & Processing | Wed eve | Mon 26 Apr 13:00 | ★★ (neural nets + transformers) | Medium; mixed: "light" (R2) vs difficulty 4/5 with lots of DL to memorise (R3) | RedNote S1, S2, R2, R3 |
| EE6406 Analytic & Ensemble ML | Thu eve | Thu 29 Apr 13:00 | ★★ | **Not easy**: 3 quizzes, closed-book 3 h final with derivation questions, "felt I didn't understand" | R4 |
| EE6285 Computational Intelligence ☀ | Thu 13:30 | Thu 29 Apr 13:00 | ★ (fuzzy / NN / GA; overlaps EE6407) | Medium: the fuzzy-logic half is definition-heavy "pure math"; the NN half is easy (fixed question type, simple CNN calculations); Prof Su Rong | R1 |
| EE6223 Computer Control Networks | Tue eve | Thu 6 May 09:00 | ★ (control networking) | Part 1 easy (Shao draws scope); Part 2 graph/control math is hard | RedNote S2 |
| EE6102 Cyber Security & Blockchain | Fri eve | Fri 23 Apr 14:30 | ✗ | Easy ("strongly recommended" water course) | RedNote S1, S4 |
| EE6010 Project Mgmt & Technopreneurship | Mon eve | Mon 3 May 13:00 | ✗ | Easy to pass, hard to score high | RedNote S1, S2 |

Exam clashes to avoid (same date and time): EE6102 + EE6483; EE6497 + EE7403; EE6285 + EE6406.
Class clashes: EE7207, EE6406, EE6483 A and EE6516 all run on Thursday evening; EE6405 sits inside Friday evening with EE6102 and EE7403.

## Combinations (checked: no class or exam clash)

**Plan A: 4 courses, evening only, career-first (recommended if EE7208 turns out light)**
EE6009 + **EE7207 + EE7208 + EE6405 + EE6222**
- Mon free · Tue EE7208 · Wed EE6222 · Thu EE7207 · Fri EE6405.
- Only **2 written finals**: Fri 23 Apr (EE6222) and Tue 27 Apr (EE7207), finished by 27 Apr.  EE7208 and EE6405 have no exam.
- Risk: EE7208's workload is unknown.  If it is project-heavy, coursework piles up mid-semester alongside the internship.

**Plan B: 3 courses, the safe version of A**
EE6009 + **EE7207 + EE6405 + EE6222**
- Drops the unknown course.  Two finals (23 and 27 Apr) and one no-exam course.
- Add EE7208 later only if it reappears; foundation-model skills can also come from the internship.

**Plan C: 4 courses, deep-learning heavy, needs one free weekday morning ☀**
EE6009 + **EE6497 + EE7207 + EE7208 + EE6405**
- EE6497 and EE7207 overlap (NN/CNN, probability), so they reinforce each other; EE6497's final is open-book.
- Finals: 27 Apr (EE7207) and 30 Apr (EE6497).  Cost: Tuesday 09:30–12:20 class, plus a group survey report.

**Plan D: 4 courses, swap vision for data mining ☀**
EE6009 + EE7207 + EE7208 + EE6405 + **EE6483 Group B** (Thu morning; Group A clashes with EE7207).

## Recommendation (after the RedNote check, 2026-12-04)

No 4-course plan meets the "all easy" rule: EE7208 has no reviews at all, EE6222's reviews conflict, and EE6497 has too many graded tasks to count as easy.

**Register Plan B: EE6009 + EE7207 + EE6405 + EE6222.**  Then, in week 1, sit in on EE7208 (Tuesday evening, no clash) and read its assessment breakdown.  If it turns out to be a light project/report course, add it during the add/drop period (Plan A); otherwise stay at 3.  The S2 add/drop dates were not found; confirm them on GSLink before week 1.

If you can spare Tuesday mornings (EE6497 sign-in is reportedly doable remotely), a career-heavier 3-course alternative is EE6009 + **EE7207 + EE6497 + EE6405**.  EE6497 and EE7207 overlap, but EE6497 brings more weekly work.

## Remaining after S2

- Plan A/C/D: 9 of 10 done → 1 left.  Plan B: 8 done → 2 left.
- Best career fit for the remainder: the Special Term electives **EE6231 Special Topics on Reinforcement Learning** and **EE6230 Multi-Robot Systems** (curriculum list; Special Term timetable not yet published).

## Open checks

1. EE7208 assessment breakdown: check it in week 1 (no review exists anywhere).
2. Whether the internship really blocks daytime, and whether lectures are recorded (unverified).
3. Registration and add/drop dates for S2 (not found on an EEE page; MAE's page lists S1 dates only).

## Sources

- Official: `timetable-ay2026-27-s2.md`, `curriculum.md`.
- RedNote S1–S14 (compiled 2026-09-03) and R1–R5 (2026-12-04): `../ntu-eee-course-reviews-rednote.md`.
- GitHub: <https://github.com/Wccurate/NTU_EE6497_Cheatsheets>, <https://github.com/503133214/ee6497-survey-template>, <https://github.com/yichatani/NTU_EE6497_83_Sheets>, <https://github.com/Dennis-JwWeng/NTU-EE7207-Peer-Tutoring>, <https://github.com/Wccurate/NTU_EE6483_Cheat_Sheet>, <https://github.com/bibuzhang-crypto/NTU_EEE_SPML>.
- Web search (2026-12-04) found no reviews for EE6497, EE6285, EE6406 or EE7208.
