> **Status:** draft, not started. Saved 2026-12-24 to continue later.

# Grade 7 Science (MATATAG + ILAW): project setup plan

Goal: set up the references, knowledge graph, `CLAUDE.md`, guidelines, agents and skills. Actual lesson plans and web demos come after.

## AI use
- The lesson plan skill starts with form-style questions (the pop-up kind with choices and a type-your-own option), asked a few at a time:
  - Lesson details: lesson name, learning area, term and week, date, grade level and section, teacher or student teacher, number of sessions and minutes per session.
  - Teaching details: learner context, available materials, your own objectives or activity ideas (optional), and which outputs you want (plan, weekly log, activity sheet, slides).
- It suggests answers from the Budget of Work where it can, such as the competency for that week, and skips anything you already told it.
- It then drafts the full plan from your answers, filling in any objectives or activities you left blank.
- The Humanizer plugin then edits the wording so it reads naturally and closer to your sample's style.
- Humanizer only changes wording. It doesn't make a plan meet DepEd Order 016, s. 2026 (para. 23 and 25), so submitting a fully AI-drafted plan is still a risk for you.
- The "Declaration of AI use" row follows the samples' style: "AI was utilized to format the lesson plan following the ILAW Framework, structure the instructional flow, generate formative assessment items, and design activities aligned with the learning competencies."
- That wording is used as is when you write the objectives and learner context yourself. If AI drafted those too, the row lists them as well, so it never leaves out something AI did.
- The line from your Balanced and Unbalanced Forces sample, that the teacher reviewed and revised the content, is added once you have done that.

## 1. Download references into `References/resources/`
- DO 016, s. 2026: signed order, with the ILAW rubric (Annex A) and guide (Annex B). I found a working official PDF.
- DO 003, s. 2026 (AI rules) and DO 010, s. 2024 (MATATAG implementation), if official copies are available.
- Your curriculum guide and April 2026 three-term Budget of Work are already here. I'll only look for newer official versions.
- Khan Academy, Oak National Academy and similar: save a list of links by topic, not copies.
- Add `SOURCES.md` with each file's origin, date and whether it is official.

## 2. Read the files and build the graph
- Extract text from the PDFs. The Q3 book (61 pages) and Ma'am Kate's plan are scans, so they need OCR or page-by-page reading; so does DO 016.
- Read the 7 daily lesson log photos; some look like repeat shots of the same page.
- Run graphify on `References`, with MELCs labelled outdated and the 7E plan labelled wrong format.
- This is the heaviest step on your plan's usage. Test the graph with several real curriculum questions afterwards.

## 3. Write the guidelines (`docs/guidelines/`)
- `curriculum.md`: exact standards and competencies by term and week, with page references. It maps the exemplars' four quarters to the current three terms.
- `ilaw-format.md`: ILAW sections, a single-session plan and a weekly 5-session log. No student activity column, and moderate detail.
- `alignment.md`: every objective is measurable and matched to a competency, an activity and an assessment item. Anything unmatched fails the check.
- `slides-and-activities.md`: large fonts, little text per slide, interactive checks, answer keys and low-cost materials.
- Source priority: Budget of Work and curriculum guide, then DepEd orders for format, exemplars and activity sheets, the Q3 book, then outside sites. MELCs never supply competencies.

## 4. Create the skills and agents (`.claude/`)
- Skills: `lesson-plan`, `weekly-log`, `activity-sheet`, `lesson-slides`, `alignment-check`.
- Agents: `curriculum-researcher` (finds and cites sources), `alignment-reviewer` (objectives, activities, assessments) and `science-reviewer` (accuracy and Grade 7 level).
- Word templates based on your sample: same header and rows, with the extra column removed. Your original files stay untouched.
- Rewrite `CLAUDE.md` as a short project guide, keeping the graphify section.

## 5. Check that it works
- Compare every competency in `curriculum.md` with the source PDFs.
- Rework your Balanced and Unbalanced Forces sample, using its existing objectives and activities, into the new plan plus a short PowerPoint.
- Open both in Word and PowerPoint to check the layout, then show you before we use the templates further.

## Questions
- How long is one class session? Your sample adds up to about 45 minutes, so I'll assume 45.
- Should single-session plans keep the 7E labels (Elicit, Engage and so on) inside Flow? I'll assume no, since you called 7E the wrong format.
