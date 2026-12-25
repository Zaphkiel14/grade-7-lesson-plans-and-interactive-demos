"""Build a learner activity sheet, with the answer key on a separate teacher page.

Usage: py build_sheet.py sheet.json sheet.docx      Format: see ../SKILL.md
"""
import json
import sys
from pathlib import Path
from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lesson-plan" / "scripts"))
from build_plan import grid, put, shade  # noqa: E402

PAPER = {"short": (8.5, 11), "a4": (8.27, 11.69), "long": (8.5, 13)}
REQUIRED = ["title", "objective", "minutes", "materials", "steps", "questions"]


class Body:
    """Lets put() and grid() write straight onto the page."""
    def __init__(self, doc):
        self.doc, self.tables, self.paragraphs = doc, [1], [None]
        self.paragraphs = [type("P", (), {"runs": [1]})()]

    def add_paragraph(self):
        return self.doc.add_paragraph()

    def add_table(self, rows, cols):
        return self.doc.add_table(rows=rows, cols=cols)


def main(src, out):
    s = json.loads(Path(src).read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if not s.get(k)]
    missing += [f"question {i} answer" for i, q in enumerate(s.get("questions", []), 1) if not q.get("a")]
    if missing:
        raise SystemExit("Missing: " + ", ".join(missing))
    if any(w in " ".join(s["steps"] + [s["materials"]]).lower() for w in ("hot water", "boil", "flame", "acid", "blade", "knife", "candle")) and not s.get("safety"):
        raise SystemExit("This activity needs a safety note")

    doc = Document()
    sec = doc.sections[0]
    w, h = PAPER[s.get("paper", "short")]
    sec.page_width, sec.page_height = Inches(w), Inches(h)
    sec.left_margin = sec.right_margin = Inches(0.75)
    sec.top_margin = sec.bottom_margin = Inches(0.6)
    width, page = w - 1.5, Body(doc)
    heading = lambda t: put(page, t, size=11, bold=True, before=7, after=2, keep=True)

    put(page, f"{s.get('subject', 'Science 7')} Activity Sheet", size=10, after=0)
    put(page, s["title"], size=17, bold=True, after=5)
    put(page, "Name: " + "_" * 34 + "   Section: " + "_" * 14 + "   Date: " + "_" * 10, size=10, after=5)
    put(page, f"**Objective:** {s['objective']}", size=11)
    put(page, f"**Time:** {s['minutes']} minutes", size=11)
    put(page, f"**Materials:** {s['materials']}", size=11)
    if s.get("safety"):
        t = grid(page, 1, [Inches(width)])
        shade(t.rows[0].cells[0], "EFEFEF")
        put(t.rows[0].cells[0], f"**Stay safe:** {s['safety']}", size=11, before=2)
    heading("What to do")
    for i, x in enumerate(s["steps"], 1):
        put(page, f"{i}. {x}", size=11, indent=0.3, after=2)
    if s.get("table"):
        heading(s.get("table_title", "Record your observations"))
        widths = s.get("widths") or [width / len(s["table"][0])] * len(s["table"][0])
        t = grid(page, len(s["table"]), [Inches(x) for x in widths])
        for i, (row, data) in enumerate(zip(t.rows, s["table"])):
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            if i:
                row.height = Inches(0.36)
            for c, x in zip(row.cells, data):
                put(c, x, size=10, bold=i == 0, after=0)
                if i == 0:
                    shade(c, "EFEFEF")
    if s.get("drawing"):
        heading(s["drawing"])
        t = grid(page, 1, [Inches(width)])
        t.rows[0].height = Inches(1.6)
    heading("Questions")
    for i, q in enumerate(s["questions"], 1):
        put(page, f"{i}. {q['q']}", size=11, indent=0.3, after=1, keep=True)
        for n in range(q.get("lines", 2)):
            put(page, "_" * int((width - 0.35) * 12.4), size=11, indent=0.3, hang=0, before=3, after=1, keep=n + 1 < q.get("lines", 2))
    if s.get("other_ways"):
        put(page, f"**Another way to answer:** {s['other_ways']}", size=10, before=5)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    put(page, "TEACHER'S PAGE. Do not hand out.", size=10, bold=True, after=0)
    put(page, f"Answer key: {s['title']}", size=15, bold=True, after=6)
    for i, q in enumerate(s["questions"], 1):
        put(page, f"{i}. {q['q']}", size=11, indent=0.3, after=0, keep=True)
        put(page, q["a"], size=11, italic=True, indent=0.3, hang=0, after=5)
    for title, key in (("Expected observations", "expected"), ("Preparation and substitutes", "teacher_notes")):
        if s.get(key):
            heading(title)
            for x in s[key]:
                put(page, "•  " + x, size=11, indent=0.3)
    put(page, f"**Source:** {s.get('source', '[add source]')}", size=10, before=8)
    doc.core_properties.title, doc.core_properties.author = s["title"], ""
    doc.save(out)
    print("Saved", out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
