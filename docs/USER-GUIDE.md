# User guide: lesson plans, activities and presentations

Open Claude Code in this project folder and type your request in plain words. You can also start a skill by typing its name with a slash, such as `/lesson-plan`.

## The five skills
- `/lesson-plan`: a one-session lesson plan in Word
- `/weekly-log`: a log for the week in Word, one column per session
- `/activity-sheet`: a learner sheet in Word, with the answer key on a separate page
- `/lesson-slides`: a PowerPoint with speaker notes
- `/alignment-check`: checks that a plan's parts match

## Quick start
1. Type: `/lesson-plan heat transfer, Term 3 Week 2`
2. Answer the questions. Pick the objectives and activities you want.
3. Open the Word file and fill in anything in [square brackets].
4. Ask for a check: `/alignment-check` and the plan's name.
5. Review and revise it yourself before you submit.

## Make a lesson plan
**Have these ready**
- Topic or competency, term and week, date, grade and section
- Your name and position, and who checks the plan
- What you've observed about the class, in your own words, with no learner names
- Materials you have

**What happens**
1. Claude finds the competency for that week.
2. It offers objectives and activities from the DepEd exemplars and activity sheets. You pick, edit or type your own.
3. It writes the plan in ILAW format, checks that it fits 45 minutes, and makes the Word file.

**Where it goes:** `lesson-plans/term-N/week-NN/`. The Word file is yours to edit. The `.json` file beside it is what Claude uses to rebuild the plan.

**To change a plan, ask Claude:**
- "Change the main activity in the heat and temperature plan to the sorbetes story."
- "Shorten the discussion to 10 minutes and add 3 minutes to the activity."

Rebuilding replaces the Word file. If you've edited it in Word, tell Claude first so your edits aren't lost.

## Make an activity sheet
Start from a finished plan so the sheet matches it:

> /activity-sheet for the heat and temperature plan

- The first page is for learners. The answer key is on its own page, so **don't print that page for the class**.
- Paper is short bond (8.5 x 11) unless you ask for A4 or long.
- To see ideas first, ask: "Show me the DepEd activities on faults and earthquakes, with their sources."

Try the activity yourself before class, especially with hot water, glass or chemicals.

## Make a presentation
> /lesson-slides for the heat and temperature plan

- The slides follow the plan's activities in order. Answers and timing are in the speaker notes, so use Presenter View and don't show the notes to the class.
- To add a picture, put the file in the lesson's folder and tell Claude which slide it goes on.
- Check it on the classroom screen if you can.

## Make a weekly log
> /weekly-log Term 3 Week 1

Tell Claude which sessions are lessons, a test, or remediation. It reuses the lesson plans already saved for that week and offers DepEd activities for the rest. You choose.

## See finished examples
`lesson-plans/term-3/week-01/` has a matching plan, activity sheet and slides on heat and temperature.

## Use the agents
Agents are helpers that look things up or review work. They're set up only to report, not to edit your files. Name the one you want:

- **curriculum-researcher** finds competencies, DepEd rules and activities, with sources.
  "Use the curriculum-researcher agent to find what DepEd has on tsunamis."
- **alignment-reviewer** checks that the competency, objectives, activities and assessment match.
  "Use the alignment-reviewer agent on the heat and temperature plan."
- **science-reviewer** checks accuracy, safety and grade level.
  "Use the science-reviewer agent on this activity sheet."

These agents are new and haven't been tried on real work yet. They also use more of your Claude plan than a normal request, so save the two reviewers for finished work.

## Suggested order for one lesson
1. Make the lesson plan.
2. Run `/alignment-check` and fix any Fail.
3. Run `/activity-sheet` and `/lesson-slides` on that plan. If you change the plan later, rebuild both.
4. Use the science-reviewer agent on all three.
5. Do your own review, then update the AI declaration.

## Before you submit
- Fill in everything in [square brackets]. Leave Reflections blank until after class.
- Make sure the objectives and activities are your own choices. DepEd Order 016, s. 2026 doesn't allow fully AI-generated plans, or AI deciding objectives and activities (para. 23 and 25).
- Read the AI declaration and correct it so it matches what really happened. DO 003, s. 2026, Annex A also asks for the prompts you used, so keep a copy of them.
- Ask Claude to add "reviewed and revised by the teacher" only after you've done it.
- Never give Claude learners' names, scores or health details.

## If something goes wrong
- **"PASS (mechanical checks only)":** the script checked wording, time and links. The activities and science still need a person's review.
- **"FAIL":** read the reason, then ask Claude for a suggested fix.
- **The file won't rebuild:** close it in Word or PowerPoint and try again.
- **"Fix first":** the builder found a missing answer, safety note or session part, or a crowded slide. Ask Claude to fix it.
- **Odd words in a quote:** some references were scanned. Check the original page.
- **Term 3, Weeks 3 and 4:** the Budget of Work lists both Heat Transfer and Earthquakes. Ask your department head which to teach.

## Where to find things
- [Curriculum map](guidelines/curriculum.md): competencies by term and week
- [ILAW format](guidelines/ilaw-format.md), [alignment rules](guidelines/alignment.md), [slides and activity sheets](guidelines/slides-and-activities.md)
- [Lesson links by topic](../References/resources/LINKS.md)
- [Project plan](PLAN.md): what's done and what's next
