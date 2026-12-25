> **Status (2026-12-25):** sections 0 to 5 built, and the plan format is approved. The sample slides, activity sheet and weekly log layout are waiting for your check. Next: section 6, the demo web app, which gets its own plan first.

# Grade 7 Science (MATATAG + ILAW): project setup plan

Goal: set up the references, knowledge graph, `CLAUDE.md`, guidelines, agents and skills. Actual lesson plans and the demo web app come after.

Order of work: setup, core references, core graph, `curriculum.md`, the other guidelines, two skills, the sample check, then everything else.

## Decisions
- One class session is 45 minutes.
- Lesson plans follow the ILAW format and the DO 016, s. 2026 guidelines. No 7E labels (Elicit, Engage and so on); activities go under Pre-Lesson and Flow.
- Demos will be a web app on Vercel, free for educational use.
- The Balanced and Unbalanced Forces plan is only a sample of how content should be structured with the ILAW format. It is not a lesson to rework or a required topic.

## AI use
- The lesson plan skill starts with form-style questions (the pop-up kind with choices and a type-your-own option), asked a few at a time:
  - Lesson details: lesson name, learning area, term and week, date, grade level and section, teacher or student teacher, number of sessions, and minutes per session (45 unless you change it).
  - Teaching details: learner context, available materials, your own objectives or activity ideas (optional), and which outputs you want (from those built so far).
- It suggests answers from the Budget of Work where it can, such as the competency for that week, and skips anything you already told it.
- You choose the objectives and activities. The skill offers options from DepEd exemplars and activity sheets with their sources, then organizes, words and formats the plan. It doesn't fill in blanks by itself, because DO 016, para. 25(a) bars AI from making those decisions.
- The Humanizer plugin then edits the wording so it reads naturally and closer to your sample's style.
- Humanizer only changes wording. It doesn't make a plan meet DepEd Order 016, s. 2026 (para. 23 and 25), so submitting a fully AI-drafted plan is still a risk for you.
- The "Declaration of AI use" row follows the samples' style: "AI was utilized to format the lesson plan following the ILAW Framework, structure the instructional flow, generate formative assessment items, and design activities aligned with the learning competencies."
- That sample wording says AI designed activities and structured the flow, which DO 016 doesn't allow. The row now states what you chose and what AI really did for that plan.
- The line from your Balanced and Unbalanced Forces sample, that the teacher reviewed and revised the content, is added once you have done that.

## 0. Set up the tools
- Already installed: `pdftotext`, Word, PowerPoint, Python and graphify.
- Install Python libraries for Word files, PowerPoint files and turning PDF pages into images.
- No OCR tool was found. Default: read scanned pages as images. Install OCR only if that proves too slow or inaccurate.

**Done when:** a test Word file and slide open correctly, and one scanned page has been read.

## 1. Download references into `References/resources/` (to create)
- First: DO 016, s. 2026, the signed order with the ILAW rubric (Annex A) and guide (Annex B). I found a working official PDF.
- Then: DO 003, s. 2026 (AI rules) and DO 010, s. 2024 (MATATAG implementation), if official copies are available.
- Your curriculum guide and April 2026 three-term Budget of Work are already here. I'll only look for newer official versions.
- Later: a list of links by topic from Khan Academy, Oak National Academy and similar, not copies.
- Add `SOURCES.md` with each file's origin, date and whether it is official.

**Done when:** DO 016 is saved and readable, and every download is listed in `SOURCES.md`.

## 2. Read the files and build the graph
Built from the searchable text in `References/text/`, which uses no AI credits. `scripts/link_curriculum.py` then links each competency to its exemplars and activity sheets. The steps below were the original order.

- **Core files first:** Budget of Work, curriculum guide, DO 016, your ILAW sample, Ma'am Kate's plan and the 7 weekly log photos.
  - Check the Budget of Work pages by eye. Its week labels come out jumbled as text.
  - Ma'am Kate's plan is a scan and needs page-by-page reading. So does DO 016. Some log photos look like repeat shots of the same page.
- **Test:** ask the graph several real curriculum questions and compare the answers with the source pages.
- **Then add the rest:** exemplars, activity sheets and the Q3 book (61 scanned pages).
- Label the MELCs outdated and the 7E plan wrong format.

**Done when:** the core graph answers the test questions correctly with sources, then again after the rest is added.

## 3. Write the guidelines (`docs/guidelines/`, to create)
- `curriculum.md`, written first: exact standards and competencies, each with its term, week, source page and matching exemplar. It maps the exemplars' four quarters to the current three terms. Unclear weeks are marked "to confirm", never guessed.
- `ilaw-format.md`: ILAW sections, a 45-minute single-session plan and a weekly 5-session log. No student activity column, no 7E labels, and moderate detail.
- `alignment.md`: every objective is measurable and matched to a competency, an activity and an assessment item. Anything unmatched fails the check.
- `slides-and-activities.md`: large fonts, little text per slide, interactive checks, answer keys and low-cost materials.
- Source priority: Budget of Work and curriculum guide, then DepEd orders for format, exemplars and activity sheets, the Q3 book, then outside sites. MELCs never supply competencies.

**Done when:** every competency in `curriculum.md` has been compared with the source PDFs, and you have seen the list of weeks to confirm.

## 4. Create the skills and agents (`.claude/`)
- First skills: `lesson-plan` and `alignment-check`.
- After the test plan passes in section 5: `weekly-log`, `activity-sheet` and `lesson-slides`.
- Agents: `curriculum-researcher` (finds and cites sources), `alignment-reviewer` (objectives, activities, assessments) and `science-reviewer` (accuracy and Grade 7 level).
- Lesson plan template in Word, based on your sample: same header and rows, with the teacher and learner columns merged into one. The weekly log template comes with its skill. Your original files stay untouched.
- Rewrite `CLAUDE.md` as a short project guide, keeping the graphify section.

**Done when:** `lesson-plan` produces a complete Word file, and `alignment-check` catches a deliberately mismatched objective.

## 5. Check that it works
- Write one new test plan on a different topic, following the content structure of your Balanced and Unbalanced Forces sample and the ILAW format. Default topic: heat and temperature, the first Term 3 lesson. Its activities must fit 45 minutes.
- Compare it with the sample for structure and level of detail.
- Open it in Word to check the layout, then show you before the template is used further.
- Once you approve it, build the other three skills and use `lesson-slides` to make a short PowerPoint for the same lesson.

**Done when:** you approve the plan, and later the slides, after both pass the alignment and layout checks.

## 6. Later: interactive demo web app
- One educational web app with a page per topic. You choose the first topic.
- Hosted on Vercel's free plan. Confirm its current terms and limits before building.
- Works on a classroom projector and on phones. No student accounts and no personal data collected.
- Each demo names its competency from `curriculum.md` and passes the `science-reviewer` check.
- Gets its own short plan before any building. Publishing waits for your go-ahead.

**Done when:** the first demo is live and tested on a large screen and a phone.

## Assumptions to correct if wrong
- Two skills first is fine, and the weekly log can wait until the test plan passes.
- Demos need to work on both projectors and phones.
