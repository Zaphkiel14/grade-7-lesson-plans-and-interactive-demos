"""Build an ILAW lesson plan in Word from a JSON file.

Usage: py build_plan.py plan.json plan.docx      Format: see ../SKILL.md
"""
import json
import re
import sys
from pathlib import Path
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

LEFT, RIGHT = Inches(1.83), Inches(5.67)
PROMPTS = {
    "Learning Competency and Curriculum Standards:": "Write the competency/ies from the curriculum that we are targeting, and the content or performance standards applicable to the session.",
    "Learning Objectives:": "Write the smaller knowledge, skills, or tasks from the competency that the learners will work on and be able to show by the end of the sessions.",
    "Learner Context:": "Write your observations of your learners, and how they have been performing or responding to learning experiences recently. Include strengths, interests, and possible barriers to learning.",
    "Pre-Lesson:": "Describe how you will help the learners get ready for the lesson.",
    "Flow:": "Describe the activities that you can implement in 1 or more sessions to meet the learning objectives.",
    "Learning Resources:": "List down the learning resources that will help you reach your objectives. Ensure that they are available and inclusive.",
    "Opportunities for integration:": "Write down any possibilities to meaningfully anchor learning areas, special topic, or technology. Write N/A if none.",
    "Formative Assessment:": "Create a task, activity, or questions to evaluate learning and provide feedback.",
    "Extended learning opportunities:": "Suggest other learning experiences outside the classroom/class hours.",
    "Reflections:": "Think about what you need to change for the next session based on what happened today.",
}
BANDS = {
    "Intentions.": "Meaningful learning experiences are anchored in how we frame them. Start by deciding what you want learners to master by the end of the lesson - keep it clear and simple.\nRemember: Understanding your learners' evolving context and designing around it help ensure that your lessons connect with and are relevant to them.",
    "Learning Experience.": "A learning experience is like a thoughtfully designed journey. Each activity and interaction builds towards meaningful understanding and growth. Identify activities and interactions to help learners gain knowledge, skills, or understanding in a purposeful way.",
    "Assessing Learning.": "Assessments reveal what learners have gained and what they still need help with. These are helpful in providing you with information to guide your future instruction.",
    "Ways Forward.": "Meaningful learning can also happen beyond the classroom - for both the learners and the teacher.\nPause and reflect on what happened today.",
}


def shade(cell, fill):
    el = OxmlElement("w:shd")
    for k, v in (("val", "clear"), ("color", "auto"), ("fill", fill)):
        el.set(qn("w:" + k), v)
    cell._tc.get_or_add_tcPr().append(el)


def put(cell, text="", size=10, bold=False, italic=False, color=None, before=0, after=2, indent=None, hang=0.2, keep=False):
    """Add a paragraph. **double asterisks** make bold text."""
    first = cell.paragraphs[0]
    p = first if not first.runs and len(cell.paragraphs) == 1 and not cell.tables else cell.add_paragraph()
    f = p.paragraph_format
    f.space_before, f.space_after, f.line_spacing, f.keep_with_next = Pt(before), Pt(after), 1.0, keep
    if indent is not None:
        f.left_indent, f.first_line_indent = Inches(indent), Inches(-hang)
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part:
            r = p.add_run(part)
            r.font.name, r.font.size, r.bold, r.italic = "Times New Roman", Pt(size), bold or i % 2 == 1, italic
            if color:
                r.font.color.rgb = RGBColor.from_string(color)
    return p


def grid(doc_or_cell, rows, widths):
    t = doc_or_cell.add_table(rows=rows, cols=len(widths))
    t.autofit = False
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement("w:" + edge)
        for k, v in (("val", "single"), ("sz", "6"), ("space", "0"), ("color", "000000")):
            b.set(qn("w:" + k), v)
        borders.append(b)
    t._tbl.tblPr.append(borders)
    for r in t.rows:
        for c, w in zip(r.cells, widths):
            c.width = w
    for col, w in zip(t.columns, widths):
        col.width = w
    return t


def blocks(cell, items):
    for b in items:
        if isinstance(b, str):
            put(cell, b, after=4)
        elif "activity" in b:
            put(cell, f"Activity: {b['activity']}" if not b.get("plain") else b["activity"], bold=True, color="1F4E9E", before=4, after=0, keep=True)
            put(cell, f"Time allotment: {b['minutes']} minutes", italic=True, after=4, keep=True)
            blocks(cell, b.get("content", []))
        elif "label" in b:
            put(cell, b["label"], bold=True, before=3, after=1, keep=True)
            blocks(cell, b.get("content", []))
        elif "bullets" in b:
            for x in b["bullets"]:
                put(cell, "•  " + x, indent=0.35, after=1)
        elif "steps" in b:
            for i, x in enumerate(b["steps"], 1):
                put(cell, f"{i}. {x}", indent=0.35, after=1)
        elif "questions" in b:
            for i, x in enumerate(b["questions"], 1):
                put(cell, f"{i}. {x['q']}", indent=0.35, after=0, keep=True)
                for c in x.get("choices", []):
                    put(cell, c, indent=0.5, hang=0, after=0, keep=True)
                put(cell, f"Expected answer: {x['a']}", italic=True, indent=0.35, hang=0, after=3)
        elif "table" in b:
            data = b["table"]
            w = b.get("widths") or [5.2 / len(data[0])] * len(data[0])
            t = grid(cell, len(data), [Inches(x) for x in w])
            for i, row in enumerate(data):
                for c, x in zip(t.rows[i].cells, row):
                    put(c, x, size=9, bold=i == 0, after=0)
                    if i == 0:
                        shade(c, "EFEFEF")
            gap = cell.paragraphs[-1] if cell.paragraphs[-1]._p.getprevious() is t._tbl else cell.add_paragraph()
            gap.paragraph_format.space_after = Pt(0)
            gap.paragraph_format.line_spacing = Pt(6)
        else:
            raise SystemExit(f"Unknown block: {b}")


def main(src, out):
    plan = json.loads(Path(src).read_text(encoding="utf-8"))
    doc = Document(Path(__file__).parent.parent / "assets" / "template.docx")
    h = plan["header"]
    head = [("Name of the Lesson", h["lesson"]), ("Learning Area", h["area"]), ("Term and Week", h["term_week"]),
            ("Grade Level and Section", h["section"]), (h.get("teacher_label", "Teacher"), h["teacher"]),
            ("No. of Sessions", str(h["sessions"])), ("References (books, websites, toolkits, etc.)", h["references"]),
            ("Declaration of AI use", h["ai_declaration"])]
    t = grid(doc, len(head), [LEFT, RIGHT])
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row, (k, v) in zip(t.rows, head):
        shade(row.cells[0], "EFEFEF")
        put(row.cells[0], k, bold=True)
        put(row.cells[1], v)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

    lc = plan["intentions"]
    rows = [("Intentions.", None),
            ("Learning Competency and Curriculum Standards:", [f"**Content Standard:** {lc['content_standard']}", f"**Performance Standard:** {lc['performance_standard']}", f"**Learning Competency:** {lc['competency']} ({lc['code']})"]),
            ("Learning Objectives:", ["By the end of the lesson, learners will be able to:", {"steps": [o["text"] for o in lc["objectives"]]}]),
            ("Learner Context:", [lc["learner_context"]]),
            ("Learning Experience.", None),
            ("Pre-Lesson:", plan["pre_lesson"]), ("Flow:", plan["flow"]),
            ("Learning Resources:", [plan["resources"]]), ("Opportunities for integration:", plan["integration"]),
            ("Assessing Learning.", None), ("Formative Assessment:", plan["assessment"]),
            ("Ways Forward.", None), ("Extended learning opportunities:", plan["extended"]),
            ("Reflections:", ["_" * 78] * 6)]
    t = grid(doc, len(rows), [LEFT, RIGHT])
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row, (k, content) in zip(t.rows, rows):
        a, b = row.cells
        shade(a, "EFEFEF")
        if k not in ("Pre-Lesson:", "Flow:", "Formative Assessment:"):
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        put(a, k, bold=True)
        if content is None:
            shade(b, "EFEFEF")
            for line in BANDS[k].split("\n"):
                put(b, line, italic=True, after=0)
        else:
            put(a, PROMPTS[k], size=9, italic=True)
            blocks(b, content)

    doc.add_paragraph()
    s = plan["signatures"]
    t = doc.add_table(rows=1, cols=len(s))
    for c, x in zip(t.rows[0].cells, s):
        put(c, x["label"], bold=True, after=22)
        put(c, x["name"], bold=True, after=0)
        put(c, x["position"])
    doc.core_properties.title = h["lesson"]
    doc.save(out)
    print("Saved", out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
