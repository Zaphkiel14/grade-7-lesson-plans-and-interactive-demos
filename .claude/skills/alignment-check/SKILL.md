---
name: alignment-check
description: Check that a Grade 7 Science lesson plan's competency, objectives, activities and assessment match, that it fits 45 minutes, and that it follows ILAW. Use when asked to check, review or validate a lesson plan, or before building its Word file.
---

# Alignment check

Rules: `docs/guidelines/alignment.md`. Report only. Change the plan only if asked.

1. **Mechanical checks:** for a plan JSON, run `py .claude/skills/alignment-check/scripts/check_plan.py <plan>.json` from the project root. For a Word or PDF plan, check the same rules by reading it.
2. **Judgment checks:** the script can't see these, so read the plan and decide:
   - Is each objective really part of the competency, and no harder than it?
   - Does the activity make learners do what the objective's verb says?
   - Does each item need the same thinking as its objective?
   - Are the science, expected answers and answer key right?
   - Can the activity really be done in its time, safely, with the listed materials?
   - Does the AI declaration match what happened?
3. **Report:** one line per objective: competency code, activity, item, Pass or Fail, reason, suggested fix. Then list other problems. One Fail means the plan fails.

A mechanical PASS is not a full pass. Never report it as one.
