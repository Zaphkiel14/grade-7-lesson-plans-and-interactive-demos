"""Build a weekly ILAW log (one column per session) in Word.

Usage: py build_log.py log.json log.docx      Run from the project root. Format: see ../SKILL.md
"""
import json
import re
import sys
from pathlib import Path
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lesson-plan" / "scripts"))
from build_plan import BANDS, PROMPTS, blocks, grid, put, shade  # noqa: E402

PER_SESSION = [("Learning Objectives:", "objectives"), ("Pre-Lesson:", "pre_lesson"), ("Flow:", "flow"),
               ("Learning Resources:", "resources"), ("Opportunities for integration:", "integration"),
               ("Formative Assessment:", "assessment"), ("Extended learning opportunities:", "extended"), ("Reflections:", "reflection")]
clean = lambda s: re.sub(r"\W+", " ", s.lower()).strip()


def check(log):
    bad, notes = [], []
    cur = Path("docs/guidelines/curriculum.md").read_text(encoding="utf-8")
    known = {clean(t): (int(a), int(b), int(c or b)) for a, b, c, t in re.findall(r"### T(\d) W(\d+)(?:-(\d+))?: (.+)", cur)}
    m = re.search(r"Term (\d).*?Week (\d+)", log["header"]["term_week"])
    if not m:
        bad.append("term_week must look like 'Term 2 | Week 4 | dates'")
    for c in log["competencies"]:
        hit = known.get(clean(c))
        if not hit:
            bad.append(f"Competency not word for word in curriculum.md: {c[:60]}")
        elif m and not (int(m[1]) == hit[0] and hit[1] <= int(m[2]) <= hit[2]):
            notes.append(f"Budget of Work puts this in Term {hit[0]}, Weeks {hit[1]}-{hit[2]}: {c[:60]}")
    for i, s in enumerate(log["sessions"], 1):
        for _, k in PER_SESSION:
            if not s.get(k):
                bad.append(f"Session {i}: {k} is empty (write N/A if none)")
    if not log["header"].get("ai_declaration", "").strip():
        bad.append("Declaration of AI use is empty")
    return bad, notes


def main(src, out):
    log = json.loads(Path(src).read_text(encoding="utf-8"))
    bad, notes = check(log)
    for n in notes:
        print("note:", n)
    if bad:
        raise SystemExit("Fix first:\n  " + "\n  ".join(bad))
    doc = Document()
    sec = doc.sections[0]
    sec.orientation, sec.page_width, sec.page_height = WD_ORIENT.LANDSCAPE, Inches(13), Inches(8.5)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(0.5)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("DAILY LESSON LOGS | ILAW Format")
    r.bold, r.font.name, r.font.size = True, "Times New Roman", Pt(12)

    h, ss = log["header"], log["sessions"]
    left, col = 1.9, 10.1 / len(ss)
    rows = [("Name of Lesson", h["lesson"]), ("Learning Area", h["area"]), ("Term and Week", h["term_week"]),
            ("Grade Level and Section", h["section"]), ("Teacher", h["teacher"]), ("No. of Sessions", None),
            ("References (books, websites, toolkits, etc.)", h["references"]), ("Declaration of AI use", h["ai_declaration"]),
            ("Intentions.", "BAND"), ("Learning Competency and Curriculum Standards:", "COMP"), ("Learning Objectives:", "objectives"),
            ("Learner Context:", "CONTEXT"), ("Learning Experience.", "BAND")]
    rows += [(k, v) for k, v in PER_SESSION[1:5]] + [("Assessing Learning.", "BAND"), PER_SESSION[5], ("Ways Forward.", "BAND")] + PER_SESSION[6:]
    keys = dict(PER_SESSION)
    t = grid(doc, len(rows), [Inches(left)] + [Inches(col)] * len(ss))
    for row, (label, val) in zip(t.rows, rows):
        if label not in ("Flow:", "Formative Assessment:"):
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        a = row.cells[0]
        shade(a, "EFEFEF")
        put(a, label, bold=True)
        if label in PROMPTS:
            put(a, PROMPTS[label], size=8, italic=True)
        if label == "No. of Sessions":
            for i, c in enumerate(row.cells[1:], 1):
                put(c, f"Session {i}", bold=True)
        elif label in keys:
            for c, s in zip(row.cells[1:], ss):
                v = s[keys[label]]
                if label == "Learning Objectives:" and isinstance(v, list):
                    put(c, "At the end of the session, learners will be able to:", size=10)
                    v = [{"steps": v}]
                if label == "Reflections:":
                    v = [v, "_" * 26, "_" * 26, "_" * 26, "_" * 26]
                blocks(c, [v] if isinstance(v, str) else v)
        else:
            c = row.cells[1].merge(row.cells[-1])
            if val == "BAND":
                shade(c, "EFEFEF")
                put(c, BANDS[label].replace("\n", " "), italic=True)
            elif val == "COMP":
                for k, name in (("content_standard", "Content Standard"), ("performance_standard", "Performance Standard")):
                    if log.get(k):
                        put(c, f"**{name}:** {log[k]}")
                put(c, "**Learning Competency:** The learners will be able to:")
                for i, x in enumerate(log["competencies"], 1):
                    put(c, f"{i}. {x}", indent=0.35)
            else:
                put(c, log["learner_context"] if val == "CONTEXT" else val)
    doc.add_paragraph()
    t = doc.add_table(rows=1, cols=len(log["signatures"]))
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    for c, x in zip(t.rows[0].cells, log["signatures"]):
        put(c, x["label"], bold=True, after=20)
        put(c, x["name"], bold=True, after=0)
        put(c, x["position"])
    doc.core_properties.title, doc.core_properties.author = h["lesson"], ""
    doc.save(out)
    print("Saved", out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
