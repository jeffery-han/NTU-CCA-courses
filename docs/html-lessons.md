# Interactive HTML study pages

Read this before building or editing any learner-facing HTML page (lesson, primer, mock).

## Learning-delivery formats

Where the two LaTeX notes exist, they and their compiled PDFs are the course's durable record.  Use the PDF of `beginner-notes.tex` for polished, printable teaching material and the PDF of `notes.tex` for compact review.

For a difficult first-learning topic, create a self-contained interactive HTML companion when progressive disclosure or interaction would materially improve understanding.  Design it around the learner's preference for construction over memorization: reveal derivations step by step, explain why each algebraic choice is made, connect prerequisites before use, include expandable definitions and pitfalls, and add small self-checks or interactive plots where useful.  End every named part or module with an exercise or explicit verification of the idea just taught, with immediate feedback before the learner continues.  Write the companion as authored teaching text — numbered parts, short paragraphs, inline worked examples — never as dumped notes-bank or slide-summary text, and keep process labels (`generated`, "sympy-checked") out of it.  Pitch exercises at the real assessment's difficulty (multi-step hand calculations, True/False with a reason, self-marked derivations), keep answers hidden until attempted, and verify every numeric key in a checker script.  Save answered checks in `localStorage` (stable keys, try/catch, a reset control) so a refresh does not erase progress.  The full checklist is the "Checklist" section below.  Keep the HTML course-specific, source-grounded, usable offline when practical, and supplementary to rather than a replacement for the canonical notes.  Make every source citation in the companion, including named references such as a lecture example or section number, open a pop-up showing the cited source pages as images, with a link to the original PDF at that page.  Record the companion and its source coverage in `STATUS.md`, and place it as "File conventions" below says.

Use an executable notebook such as `.ipynb` only when running code, changing parameters, or reproducing numerical results is itself part of learning the topic.  Prefer HTML for interactive explanation, PDF for durable reading and annotation, and notebooks for computation.  When a learner asks which single delivery format would teach a difficult topic best, default to self-contained HTML; when they ask for permanent or exam-review notes, default to the LaTeX-generated PDF.

## File conventions

- Safari on `file://` refuses to load anything through `../`.  So every folder that holds HTML keeps its own `vendor/` (MathJax) and its own page-image folder beside the pages, and every course has a root `index.html` launcher that links to all pages.  Add each new page to the launcher.
- The vendored MathJax bundle cannot autoload extensions: `\boldsymbol` stops all typesetting, so use `\mathbf`.
- Put new pages in the assessment's own folder, `quizzes/<assessment>/` (`quiz-01/`, `quiz-02/`, `final/`; layout and migration rule in `docs/quiz-prep.md` "Folder layout").  Each such folder holds its own maths bundle (`quiz-assets/` or `vendor/`), figures and image folder, so Safari never needs `../` to render it.  Name the image folder `<assessment>-pages/` (e.g. `quiz-03-pages/`, `final-pages/`) and each image `<pdf-stem>-pNNN.jpg`.  Source-PDF hrefs from there are `../../resources/…`.
- Each page with numeric keys has a checker script beside it (`<page>-check.py`) that recomputes every key.  Run it before handing off; `sh docs/run-checkers.sh EE-XXXX` runs every checker in a course.
- Record each new page as one line in the course `STATUS.md` "Study pages" section: path, what it is, its checker.

## Citations and page pop-ups

- Every source citation, and every named reference such as "Lecture Example 6.2" or "§7", is a link: `<a href="../resources/<file>.pdf#page=N" data-pages="<pdf-stem>:<first>-<last>">`.  `N` is the PDF page index, not the printed page number; check for an offset (EE-6204 `lecture-00`: printed p. 98 is PDF p. 103).
- Clicking the link opens one shared `<dialog>` that shows the cited pages as JPG images from the page-image folder beside the HTML file.  Reference implementations: `EE-6204/notes/quiz2-prep-learning.html` (PDF pages) and `EE-6203/notes/quiz2-prep-learning.html` (slides).
- Render pages with a Swift PDFKit script (this machine has no poppler or mutool).  Watch for `/Rotate` pages, and do not pipe the renderer into `head`.
- A citation for a topic covers the **whole section** that teaches it, from its heading (or the page where its formula is first set up) to its last worked example, with no pages skipped inside the stated range.  If the card uses a general form (e.g. \(M(q)\) for \(n\) joints), cite where that form is defined, not only the one-joint intro.  A narrow range is fine only for one specific item (one table, one example), labelled as such.  Give each link a short label of what the range holds ("Lec 2 pp. 20–31 (mass matrix, computed torque for n joints)") and separate adjacent links with " · ".  The checker should fail on a gap inside a range (see `EE-6221/quizzes/final/final-check.py`).
- Confirm that every target PDF and every image exists (the checker script should assert it) and spot-check that each page shows the cited content.

## Layout

- Self-contained and offline, light and dark colour tokens, palette and structure taken from the course's existing pages.
- A page with more than a few sections gets a sticky contents sidebar, modelled on `EE-6203/notes/quiz2-prep-learning.html`: a 270px left column (`.app` grid `270px minmax(0,1fr)`; `position: sticky; height: 100vh; overflow-y: auto`) with the page title, one link per section built by script from the headings, a per-section `done/total` score that turns green when complete, and links to sibling pages.  Give the content column `min-width: 0`.  Under 860px the sidebar moves to the top as a two-column link grid.  Do not keep a second inline contents box.

## Checklist

Each rule records a failure a learner reported on a shipped page.
## Teaching text, not a source dump

- Do not print `content`, `examples` or `exercises` verbatim into the lesson, even inside a collapsed block. Learners read it as unprocessed slide text. Author the lesson itself.
- Build each module from numbered parts in source order. Within a part, use short paragraphs: motivation, then definition, then intuition, then a worked example, then a pitfall. Introduce each symbol before its first use.
- Turn slide lists into explanation around one organising idea. For example, sort sensor families into "rate sensors integrate and drift" versus "absolute references correct them" instead of listing one slide per family.
- Collapse each slide conflict (wording that differs between pages, a label the lecturer overrode) into one short pitfall or exam-tip callout that states the answer to give. Do not narrate page-by-page.
- Keep process labels out of learner text: `generated`, `historical`, "agent-derived", "checked with sympy", "machine transcript". Keep provenance in the bank's `source_locator` and in the course manifest. Tell the learner only what affects trust, such as "supplementary example" or "the slide only poses this question".
- Put each worked example inline where it is needed, as its own visually distinct block.  Always state the complete **Question** (what is being asked) before the **Solution**, never jump straight into an unmotivated substitution (e.g. "Change $b_1 \to 10+\Delta$"), and illustrate every symbol introduced in that section's symbol table.
- Never open a topic with a formula box.  Order is fixed: (1) the exam-style question the formula answers, stated in full with its citation; (2) a symbol table (symbol, meaning, value in that question); (3) the picture or timeline as a table; (4) the base equation; (5) each derived result built from it, with why.  A formula whose letters the learner has not met yet is unreadable, however correct.  The learner has raised this many times (latest: EE-6204 R3 inventory box, 2026-12-02).
- Keep every check block self-contained: restate all needed conditions and given values (e.g. the LP, $B_{\text{RHS}}$, $z^*$, $S$, $y^T$) right inside the check block so the learner never has to scroll up to look up a number.  If the check builds on a grid, tableau or matrix, redraw that table in the check block; a parameter list plus "same as the worked example" is not self-contained.  Before handing over, grep every check for "same as", "above", "worked example", "previous" and fix each one.
- Print the formulas each question needs right beside it, in every worked example, check, exam-style question and hidden solution, including formulas the exam supplies (e.g. an appendix or formula sheet).  The learner studies without the appendix at hand, so "use Appendix A" or "from Appendix A p. 2" with no formula is unusable.  Show only the formulas that question uses, with the badge saying whether the exam provides it or it must be memorised.  The learner asked for this twice (latest: EE-6204 final primer Q4 cards, 2026-12-02).

## Show every process as tables

The learner cannot follow a procedure written as a paragraph ("pure word").  Every multi-step method on a page is shown as the tables you would draw on paper.

- Before the method, define its working objects in plain words with one small concrete table: what a row, a column and an entry mean ("cell (i,j) is the route from source i to destination j"), and what the key terms mean (basic/nonbasic, node, incumbent, tangent space).
- Lay out a worked example as a sequence of tables, one per stage, each with a one-line heading saying what that stage does.  Examples: simplex tableaux with a ratio/row-operation column; VAM rounds; a plan grid with u/v potentials; a reduced-cost grid; the loop with +/− marks; a B&B node table (node, bounds, LP optimum, z, action, incumbent); a KKT active-set table; π(n) step rows; steady-state equations by column; TPM rows built from I_start; CTMC outflow/inflow rows; AHP normalisation and Aw/w tables; fold-back node tables; a payoff table with helper columns (row min/max, Hurwicz, Laplace) and a separate regret table.
- Highlight the deciding entry in each table (pivot, most negative cost, chosen branch, winner) with the page's colour classes, and keep prose to the reason for each step and the "why" derivation.
- Use the same tables in hidden exam solutions, but do not repeat a full worked process the lesson already showed: show a different stage there (for example, the lesson shows the loop for one unit, the solution shows a full θ pivot).
- Every number in a new table is recomputed in the page's checker.

## Depth follows the assessment scope

- Sort each part by what the assessment tests, not by how much the slides say. Teach at full depth, with every step and a real check: the lecturer's named key points, examinable derivations, and definitions that true/false items can test. Cut to a short gist and one concept check: background, hardware specifications, and slides the lecturer called "not tested".
- Mark every part with a visible depth badge (for example "Quiz focus" or "Idea only") and explain the badges once at the top.
- Do not drill arithmetic the assessment cannot ask for, such as log or picosecond calculations in a no-calculator quiz. Keep needed reference formulas in a collapsed "reference" block. Do not use folding to hide over-long text: if a part is background, rewrite it short.
- When a check is removed or replaced, give the new check a new legend. Saved progress is keyed by legend, so reusing one would mark the new check as already done.

## Exercises that teach

- End every named part with a check that gives immediate feedback. If the page claims this, count the parts to confirm it.
- Match the real assessment's format and difficulty. Read the quiz intel first. Prefer:
  - multi-step hand calculations with numbers that work without a calculator;
  - True/False items built on real misconceptions, whose feedback gives the one-line reason;
  - for each examinable derivation, "predict the next move" step reveals plus a self-marked derivation with a model answer.
- Avoid one-step recall such as "V(3X) = ?".
- Never print an answer directly after its question. Hide solutions behind a reveal shown after the attempt.
- Give every distractor feedback that names the specific misconception it represents.
- Numeric inputs must accept fractions such as `4/3`. Do not set `inputmode="decimal"`, because the iOS keyboard then has no `/` key.
- Compute every numeric answer independently in the page's checker script, so a wrong key fails the build. Recompute every new worked number exactly with fractions or sympy before publishing.

## Progress must survive a refresh

- Save each answered check in `localStorage` and restore it on load. Without this, a refresh wipes the learner's work.
- Key each check by a stable identity, such as section id plus legend, not by position. Assert in the checker that these keys are unique.
- Restore by replaying saved answers through the existing handlers, so feedback and tallies rebuild in one code path.
- Wrap every storage call in try/catch. The page must still work when storage is blocked.
- Provide a visible "Reset my answers" control.
- Test it in a real browser: answer, reload, confirm the state came back; reset, confirm it cleared.

## Rewrites keep coverage

- Before rewriting a lesson, record the set of cited source pages. Afterwards, list every page that lost its citation and either cite it again or confirm it holds no teachable content (references, history, title slides).

## Rendering traps

- KaTeX does not render inside attributes such as `data-feedback`. Use Unicode math there.
- If a build step splits HTML with a tag regex, keep raw `<` and `>` out of attribute values and math. Write `\lt`, `\gt` or entities instead.
- Show matrices as display math. Inline matrices break their lines badly.
- Break multi-part display equations across lines with `\begin{aligned} ... \end{aligned}` instead of packing multiple formulas onto one long horizontal line that scrolls.
- Never place display math `\[...\]` mid-sentence where trailing punctuation or conjunctions (such as `, so` or `.`) orphan onto their own line; write the full lead-in sentence with a colon, then place the display block cleanly.
- Before handing off, open the page and confirm three things: no KaTeX errors, no horizontal overflow at phone width, and every interactive check accepts its key and rejects a wrong value.
