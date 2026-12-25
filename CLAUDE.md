# Grade 7 Science lesson plans and demos

Lesson materials for Grade 7 Science in the Philippines: MATATAG curriculum, three terms, ILAW format. A demo web app comes later. Status and next steps: `docs/PLAN.md`.

## Rules
- Competencies come only from `docs/guidelines/curriculum.md`, word for word. Never use the outdated MELCs.
- One session is 45 minutes. No 7E labels. One activity column.
- The teacher chooses objectives and activities. Offer options from DepEd materials with their sources; don't decide for the teacher (DO 016, s. 2026, para. 25).
- Declare AI use truthfully. Never say the teacher reviewed something before they have.
- Never ask for or store learners' names or personal details.
- Never change the original files in `References/`.
- The Balanced and Unbalanced Forces plan is a sample of content structure only.

## Where things are
- `docs/USER-GUIDE.md`: how the teacher uses the skills and agents. Update it when a skill changes.
- `docs/guidelines/`: curriculum map, ILAW format, alignment, slides and activity sheets
- `lesson-plans/term-N/week-NN/`: plan data (`.json`) and Word files
- `References/text/`: searchable text of every reference. OCR text can have errors, so check the source page before quoting.
- `References/resources/`: DepEd orders, `SOURCES.md`, `LINKS.md`
- Skills: `lesson-plan`, `weekly-log`, `activity-sheet`, `lesson-slides`, `alignment-check`. The builders share helpers in `lesson-plan/scripts/build_plan.py`, so test all the Word builders after changing it.
- Agents: `curriculum-researcher`, `alignment-reviewer`, `science-reviewer`.
- Use `py`, not `python`.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- After changing `docs/guidelines/curriculum.md`, also run `py scripts/link_curriculum.py` to restore competency links.
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
