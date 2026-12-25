---
name: lesson-slides
description: Make a classroom PowerPoint for a Grade 7 Science lesson, with large text, interactive checks and speaker notes. Use when asked for slides, a slide deck, PowerPoint or presentation for a lesson in this project.
---

# Lesson slides

Read `docs/guidelines/slides-and-activities.md` first.

1. **Start from the lesson plan** JSON. Keep its order, activity names, times and questions. Without a plan, suggest making one first.
2. **Write** `<topic>-slides.json` beside the plan. One idea per slide. Put answers, timing and teacher directions in `notes`. Never show an answer on the slide that asks the question.
3. **Build:** `py .claude/skills/lesson-slides/scripts/build_slides.py <file>.json <file>.pptx`. It stops if a slide has over 45 words or 5 points, has no notes, or if learners go more than 5 slides without doing something.
4. **Look at every slide:** export to PDF with PowerPoint and view the pages. Fix cut-off or crowded text by cutting words, never by shrinking text below 28 pt.
5. **Tell the teacher** about anything added that isn't in the plan.

Use pictures only if they help explain. Use the teacher's own or ones free to reuse, and name the source in the notes.

## JSON format
Example: `lesson-plans/term-3/week-01/heat-and-temperature-slides.json`

- Deck: `title`, `accent`, `second` (hex colors, dark enough for white text), `slides`
- Every slide: `type`, `title`, `notes`; optional `minutes`
- `title`: subtitle
- `question`: question (text or list), size
- `steps`, `activity`: steps, warning
- `bullets`: bullets
- `compare`: left and right, each {head, points}
- `transfer`: from, arrow, to, message. For anything moving from one thing to another, such as heat or energy.
- `choices`: question, choices (up to 4)
- `image`: image (path beside the JSON), alt, caption
