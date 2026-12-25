---
name: lesson-plan
description: Prepare a Grade 7 Science lesson plan in ILAW format as a Word file. The teacher chooses the objectives and activities; this skill finds DepEd options, organizes, words and formats. Use when asked to make, draft, revise or format a lesson plan (LP, DLP, ILAW) for a topic, week or competency.
---

# ILAW lesson plan

The teacher makes the teaching decisions. You find options, organize, word and format. DO 016, s. 2026, para. 25 bars AI from defining objectives, unpacking competencies or designing learning experiences.

Read `docs/guidelines/ilaw-format.md` and `docs/guidelines/alignment.md` first.

## 1. Get the details
Ask with the question form, a few at a time. Skip anything already given.

- **Lesson:** topic or competency, term and week, date, grade and section, teacher or student teacher and name, who checks it, number of sessions. One session is 45 minutes unless told otherwise.
- **Class:** learner context in the teacher's own words, materials on hand. Never ask for learners' names, scores or health details.

Suggest the competency for that week from `docs/guidelines/curriculum.md`. If its weeks are marked "to confirm", say so.

## 2. Offer choices from DepEd materials
Run `graphify query "<topic>"`, then `graphify explain "<competency heading>"` to get the linked exemplar and activity sheet. Read them in `References/text/`.

Offer objectives, a main activity, a pre-lesson activity, discussion and assessment items as choices. Name the source of each. Let the teacher pick, edit or type their own. If nothing fits, say so and ask. Don't invent an objective or an activity.

If an activity is too long, propose what to cut and ask.

## 3. Write the plan
Create `lesson-plans/term-N/week-NN/<topic>.json` using the format below, then:

1. `py .claude/skills/alignment-check/scripts/check_plan.py <plan>.json`, then do the judgment checks in the alignment-check skill.
2. Edit the wording with the humanizer skill if it is installed. Never let it change competencies, standards, answers or numbers.
3. `py .claude/skills/lesson-plan/scripts/build_plan.py <plan>.json <plan>.docx`
4. Open the result (export to PDF with Word, then view the pages) and check the layout.

Leave unknown details in [square brackets]. Leave Reflections blank.

## 4. Declare AI use truthfully
Say which tool was used and for what, matching what happened in this session. State what the teacher chose. If you supplied anything the teacher didn't choose, say that too. Remind the teacher that DO 003, Annex A also asks for the prompts used.

Add "reviewed and revised by the teacher" only after the teacher says they have done it.

## 5. Finish
Tell the teacher what is still in brackets, what you shortened, and any Fail. Tell them to review before submitting.

## JSON format
See `lesson-plans/term-3/week-01/heat-and-temperature.json` for a full example.

- `header`: lesson, area, term_week ("Term 3 | Week 1 | date"), section, teacher_label, teacher, sessions, references, ai_declaration
- `intentions`: content_standard, performance_standard, competency, code, objectives [{id, text}], learner_context
- `pre_lesson`, `flow`, `assessment`: lists of `{activity, minutes, objectives, content}`. Use `"routine": true` for routines and `"plain": true` to drop the "Activity:" prefix.
- `integration`, `extended`: lists of blocks. `resources`: text.
- `assessment_map`: [{item, objectives}]
- `signatures`: [{label, name, position}]
- Blocks: text, `{label, content}`, `{bullets}`, `{steps}`, `{questions: [{q, a, choices}]}`, `{table, widths}`. `**text**` is bold.
