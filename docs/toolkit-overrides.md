# Workspace overrides for the toolkit skills

The process and page rules live in the toolkit skills (`AGENTS.md` "Workflow skills").  This file holds only what is specific to this workspace; where it differs from a skill, this file wins.  `$TOOLKIT` below means `~/Projects/STEM-student-toolkit`.

## quiz-prep

- **Progress file**: the course `STATUS.md`.  "Now" names the next assessment and the current step of the loop; "Study pages" lists every page (path, purpose, checker); new source files go in "Sources".
- **Assessment folders**: EE-6204 and EE-6407 use `quiz-1`/`quiz-2`; continue each course's pattern.  EE-6221 is the reference layout.
- **Migrating a course still laid out flat**: the first time a course's `quizzes/` is touched, move every `<assessment>-*` file (and its `-pages/` folder, figures and attempts) into its folder; give each folder its own asset copy; rewrite `../resources/` to `../../resources/`, cross-assessment links, export/key paths and any links from `index.html`, `output/` or notes; record the mapping in `LOG.md`; run the checkers and open a page in a browser.  Do it in a change of its own, never while another job has uncommitted edits in that course's `quizzes/`.
- **Step 1, sync**: run `ntulearn-browser` for the course (slides, Media Gallery transcripts, announcements, assessment pages) in Claude in Chrome, the browser this workspace chose (not the skill's in-app browser).  First run `ntulearn runtime-info --json`; if it fails or a capture helper is false, re-run `~/.ntulearn-skill-venv/bin/python -m pip install -e ~/Projects/ntulearn-skill` (the daily CLI is an editable install of that checkout; `ntulearn` and `ntulearn-organize` are wrappers in `~/.local/bin`).  File each transcript with `ntulearn-organize --dest <Courses root> transcript FILE --course-code EE6204 --title "Week N" --layout "{prefix}-{number}/resources/transcripts-raw/{slug}-transcript.txt"`.  Never report a transcript as "not posted" without a screenshot of its Attachments tab.  If the browser is unavailable, say so and ask for the files.
- **Step 2, sources**: official past papers are the NTU Library exam papers.  Save them as `tests/test-final-<year>-s<N>.pdf`; they and any crops (`quizzes/*/ntu-only/`) are NTU-only and git-ignored: never commit them.  Peer material: the class group chat export and `resources/public-archive-*/`.  Convention example: EE-6407 Gini is `½(1 − Σp²)`.
- **Step 8, notes**: the teaching and review notes are `beginner-notes.tex` and `notes.tex` (`docs/notes-style.md`; `STATUS.md` "Notes" names them).  If no LaTeX note covers the topic, add a "Start here" block to the study page and leave the gap listed in `STATUS.md`.
- **Checkers**: `sh "$TOOLKIT/packs/quiz-prep/skills/quiz-prep/scripts/run-checkers.sh" EE-XXXX` (from the repository root; `.` runs every course).

## HTML pages

- **Formats**: the LaTeX PDFs are the durable record; HTML pages are supplementary companions; a notebook only when computation is itself the learning.  Asked for one format for a hard topic: HTML.  Asked for permanent or exam-review notes: the LaTeX PDF.
- **Maths bundle**: older pages use vendored MathJax in `vendor/` (use `\mathbf`, never `\boldsymbol`); new pages use KaTeX in `quiz-assets/`.
- Add every new page to the course `index.html` launcher and to `STATUS.md` "Study pages".
- Render PDF pages with the skill's Swift script: this machine has no poppler or mutool.
- Known page offset: EE-6204 `lecture-00` printed p. 98 is PDF p. 103.
- Reference implementations: sidebar `EE-6203/notes/quiz2-prep-learning.html`; page pop-ups `EE-6204/notes/quiz2-prep-learning.html` (PDF pages) and `EE-6203/notes/quiz2-prep-learning.html` (slides); citation-range gap check `EE-6221/quizzes/final/final-check.py`.
