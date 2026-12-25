"""Mechanical checks for a lesson plan JSON. Exit code 1 means it failed.

Usage: py check_plan.py plan.json        Run from the project root.
Judgment checks (does the activity really practice the objective?) are in ../SKILL.md
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
fails, notes = [], []
clean = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
lc, h = plan["intentions"], plan["header"]
cur = Path("docs/guidelines/curriculum.md").read_text(encoding="utf-8")

m = re.search(r"Term (\d).*?Week (\d+)", h["term_week"])
hit = None
for t, a, b, text, code in re.findall(r"### T(\d) W(\d+)(?:-(\d+))?: (.+)\n\n- Code: (CG Q\d LC\d+)", cur):
    if clean(text) == clean(lc["competency"]):
        hit = (int(t), int(a), int(b or a), code)
if not hit:
    fails.append("Competency is not word for word in curriculum.md")
elif not m:
    fails.append("Term and Week must look like 'Term 3 | Week 1 | date'")
else:
    if not (int(m[1]) == hit[0] and hit[1] <= int(m[2]) <= hit[2]):
        fails.append(f"Competency belongs to Term {hit[0]}, Weeks {hit[1]}-{hit[2]}, not {h['term_week']}")
    if hit[3] != lc["code"]:
        fails.append(f"Code should be {hit[3]}, not {lc['code']}")
for name in ("content_standard", "performance_standard"):
    for part in re.split(r"(?<=\.)\s+", lc[name]):
        if clean(part) and clean(part) not in clean(cur):
            fails.append(f"{name}: not in curriculum.md: {part[:70]}")

acts = [("Pre-Lesson", b) for b in plan["pre_lesson"]] + [("Flow", b) for b in plan["flow"]] + [("Assessment", b) for b in plan["assessment"]]
acts = [(w, b) for w, b in acts if isinstance(b, dict) and "activity" in b]
total = sum(b["minutes"] for _, b in acts)
limit = 45 * int(h["sessions"])
(fails if total > limit else notes).append(f"Time: {total} of {limit} minutes")

ids = {o["id"] for o in lc["objectives"]}
vague = {"know", "understand", "learn", "appreciate", "realize", "familiarize"}
for o in lc["objectives"]:
    if o["text"].split()[0].lower() in vague:
        fails.append(f"{o['id']}: '{o['text'].split()[0]}' can't be observed")
    a = [b["activity"] for w, b in acts if w == "Flow" and o["id"] in b.get("objectives", [])]
    e = [str(i["item"]) for i in plan["assessment_map"] if o["id"] in i["objectives"]]
    if not a:
        fails.append(f"{o['id']}: no Flow activity practices it")
    if not e:
        fails.append(f"{o['id']}: no assessment item measures it")
    notes.append(f"{o['id']}: activities {a or 'none'}; items {e or 'none'}")
for w, b in acts:
    if not b.get("objectives") and not b.get("routine"):
        fails.append(f"{w} activity '{b['activity']}' serves no objective")
    for x in set(b.get("objectives", [])) - ids:
        fails.append(f"'{b['activity']}' points to unknown objective {x}")
for i in plan["assessment_map"]:
    if not i["objectives"] or set(i["objectives"]) - ids:
        fails.append(f"Assessment item {i['item']} serves no known objective")

text = json.dumps(plan, ensure_ascii=False)
seven = re.findall(r'"activity": "(Elicit|Engage|Explore|Explain|Elaborate|Evaluate|Extend)\b', text, re.I)
if seven:
    fails.append(f"7E labels used: {seven}")
if not h["ai_declaration"].strip():
    fails.append("Declaration of AI use is empty")
for x in sorted(set(re.findall(r"\[[A-Za-z][^\]\"]{2,}\]", text))):
    notes.append(f"Still for the teacher: {x}")

print("RESULT:", "FAIL" if fails else "PASS (mechanical checks only)")
for x in fails:
    print("  FAIL ", x)
for x in notes:
    print("  note ", x)
sys.exit(bool(fails))
