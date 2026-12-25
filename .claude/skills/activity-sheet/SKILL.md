---
name: activity-sheet
description: Make a printable Grade 7 Science learner activity sheet in Word with a separate teacher answer key. Use when asked for an activity sheet, worksheet, LAS, lab sheet or handout, usually from an existing lesson plan.
---

# Activity sheet

Read `docs/guidelines/slides-and-activities.md` first.

1. **Start from the lesson plan** (`lesson-plans/term-N/week-NN/<topic>.json`) if there is one. Use its activity, steps, questions and time. Without a plan, ask for the topic and offer activities from DepEd materials (`graphify query "<topic>"`), with sources. The teacher picks.
2. **Write** `<topic>-activity-sheet.json` beside the plan. Speak to the learner in short, simple steps. Don't add questions the teacher hasn't seen without saying so.
3. **Build:** `py .claude/skills/activity-sheet/scripts/build_sheet.py <file>.json <file>.docx`. It stops if an answer or a needed safety note is missing. Its safety check only looks for a few words, so judge the risk yourself.
4. **Look at it:** export to PDF with Word and view the pages. The learner part should fit one page. The answer key must start on its own page.
5. **Tell the teacher** what changed from the source and to try the activity before class.

If the plan changes later, say that the sheet needs rebuilding.

## JSON format
Example: `lesson-plans/term-3/week-01/heat-and-temperature-activity-sheet.json`

- Required: `title`, `objective`, `minutes`, `materials`, `steps`, `questions` [{q, a, lines}]
- Optional: `safety`, `paper` (short, a4, long), `table` with `table_title` and `widths`, `drawing` (heading for a blank box), `other_ways`, `expected`, `teacher_notes`, `source`
