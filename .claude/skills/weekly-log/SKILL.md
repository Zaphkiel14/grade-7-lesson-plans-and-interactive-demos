---
name: weekly-log
description: Make a weekly Daily Lesson Log in ILAW format as a Word file, one column per session. Use when asked for a weekly log, DLL, daily lesson log or a one-week plan.
---

# Weekly log

The teacher makes the teaching decisions, as in the `lesson-plan` skill. Read `docs/guidelines/ilaw-format.md` first.

1. **Ask** with the question form, a few at a time: week and dates, sections, teacher, who checks and notes it, learner context in the teacher's words, and which sessions are lessons, a test, or remediation and enrichment.
2. **Reuse** any lesson plans already in `lesson-plans/term-N/week-NN/`.
3. **Offer choices** for the other sessions from DepEd materials, with sources. The teacher picks, edits or types their own. Don't fill a session by yourself.
4. **Write** `weekly-log.json` in that week's folder. Short bullets only. For `reflection`, write one guiding question; the teacher answers after class.
5. **Build** from the project root: `py .claude/skills/weekly-log/scripts/build_log.py <file>.json <file>.docx`. It stops if a competency isn't word for word or a session part is empty. Pass on any note about weeks.
6. **Look at it:** export to PDF with Word and view the pages.
7. **Declare AI use truthfully**, as in the `lesson-plan` skill.

## JSON format
Example: `.claude/skills/weekly-log/assets/example.json`, based on the photographed sample. It shows the layout only, so never copy its content into a new log without asking.

- `header`: lesson, area, term_week, section, teacher, references, ai_declaration
- `competencies` (list), `learner_context`; optional `content_standard`, `performance_standard`
- `sessions`: up to 5, each with objectives, pre_lesson, flow, resources, integration, assessment, extended, reflection. Use text or the same blocks as `lesson-plan`. Write N/A if there is none.
- `signatures`: [{label, name, position}]
