"""Build a classroom PowerPoint from a JSON file.

Usage: py build_slides.py slides.json slides.pptx      Format: see ../SKILL.md
"""
import json
import re
import sys
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

INK, PAPER, WHITE = "1B2A41", "F7F9FC", "FFFFFF"
MAX_WORDS, FONT = 45, "Calibri"
rgb = RGBColor.from_string


def text(slide, x, y, w, h, lines, size=30, bold=False, color=INK, align=None, anchor=MSO_ANCHOR.TOP, gap=10):
    f = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    f.word_wrap, f.vertical_anchor = True, anchor
    fill(f, [lines] if isinstance(lines, str) else lines, size, bold, color, align, gap)


def fill(f, lines, size, bold, color, align, gap=10):
    for i, line in enumerate(lines):
        p = f.paragraphs[0] if i == 0 else f.add_paragraph()
        p.space_after = Pt(gap)
        if align:
            p.alignment = align
        for j, part in enumerate(re.split(r"\*\*(.+?)\*\*", line)):
            if part:
                r = p.add_run()
                r.text, r.font.size, r.font.name = part, Pt(size), FONT
                r.font.bold, r.font.color.rgb = bold or j % 2 == 1, rgb(color)


def box(slide, x, y, w, h, lines, fillc, color=WHITE, size=30, shape=MSO_SHAPE.ROUNDED_RECTANGLE, bold=True, align=PP_ALIGN.CENTER):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fillc)
    s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.06
    f = s.text_frame
    f.word_wrap, f.vertical_anchor = True, MSO_ANCHOR.MIDDLE
    f.margin_left = f.margin_right = Inches(0.25)
    fill(f, [lines] if isinstance(lines, str) else lines, size, bold, color, align, 8)
    return s


def numbered(slide, items, accent, y=1.75, h=5.2):
    step = min(h / len(items), 1.3)
    for i, x in enumerate(items):
        box(slide, 0.7, y + i * step + 0.05, 0.62, 0.62, str(i + 1), accent, size=28, shape=MSO_SHAPE.OVAL).text_frame.margin_left = 0
        slide.shapes[-1].text_frame.margin_right = 0
        text(slide, 1.55, y + i * step, 11.1, step, x, 28)


def words(s):
    skip = {"type", "notes", "minutes"}
    out = []
    def walk(v):
        if isinstance(v, str): out.extend(v.split())
        elif isinstance(v, list): [walk(x) for x in v]
        elif isinstance(v, dict): [walk(x) for k, x in v.items() if k not in skip]
    walk({k: v for k, v in s.items() if k not in skip})
    return len(out)


def check(deck):
    bad, since = [], 0
    for i, s in enumerate(deck["slides"], 1):
        n = words(s)
        if n > MAX_WORDS:
            bad.append(f"slide {i}: {n} words (limit {MAX_WORDS}); move details to notes")
        if not s.get("notes"):
            bad.append(f"slide {i}: no speaker notes")
        for k in ("bullets", "steps"):
            if len(s.get(k, [])) > 5:
                bad.append(f"slide {i}: more than 5 {k}")
        since = 0 if s["type"] in ("question", "choices", "activity") else since + 1
        if since > 5:
            bad.append(f"slide {i}: more than 5 slides without learners doing something")
            since = 0
    return bad


def main(src, out):
    deck = json.loads(Path(src).read_text(encoding="utf-8"))
    bad = check(deck)
    if bad:
        raise SystemExit("Fix first:\n  " + "\n  ".join(bad))
    accent, second = deck.get("accent", "B5432A"), deck.get("second", "1F5F8B")
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for i, s in enumerate(deck["slides"], 1):
        sl = prs.slides.add_slide(prs.slide_layouts[5])
        kind, title = s["type"], sl.shapes.title
        dark = kind in ("title", "question")
        sl.background.fill.solid()
        sl.background.fill.fore_color.rgb = rgb((INK if kind == "title" else second) if dark else PAPER)
        big = kind == "title"
        title.left, title.top, title.width, title.height = [Inches(v) for v in ((0.9, 2.2, 11.5, 1.6) if big else (0.7, 0.45, 11.9, 1.05))]
        title.text_frame.word_wrap, title.text_frame.vertical_anchor = True, MSO_ANCHOR.BOTTOM if big else MSO_ANCHOR.MIDDLE
        fill(title.text_frame, [s["title"]], 60 if big else 38, True, WHITE if dark else INK, PP_ALIGN.LEFT, 0)
        if s.get("minutes") and not big:
            title.width = Inches(9.9)
            box(sl, 10.9, 0.62, 1.75, 0.72, f"{s['minutes']} min", INK if dark else accent, size=28)
        if kind == "title":
            text(sl, 0.9, 4.0, 11.5, 1.5, s["subtitle"], 30, color="D5DEEA")
        elif kind == "question":
            text(sl, 0.9, 1.7, 11.5, 5, s["question"], s.get("size", 40), True, WHITE, anchor=MSO_ANCHOR.MIDDLE, gap=18)
        elif kind == "bullets":
            text(sl, 0.7, 1.8, 11.9, 5.2, s["bullets"], 32, gap=18)
        elif kind in ("steps", "activity"):
            numbered(sl, s["steps"], accent, h=4.2 if s.get("warning") else 5.2)
            if s.get("warning"):
                box(sl, 0.7, 6.05, 11.9, 0.95, s["warning"], "FFE9B8", INK, 28)
        elif kind == "compare":
            for x, side, c in ((0.7, s["left"], accent), (6.85, s["right"], second)):
                box(sl, x, 1.8, 5.8, 0.95, side["head"], c, size=34)
                box(sl, x, 2.85, 5.8, 4.0, side["points"], WHITE, INK, 28, bold=False, align=PP_ALIGN.LEFT)
        elif kind == "transfer":
            box(sl, 0.7, 2.0, 3.9, 2.6, s["from"], accent, size=32)
            box(sl, 4.8, 2.2, 3.7, 2.2, s["arrow"], INK, size=28, shape=MSO_SHAPE.RIGHT_ARROW)
            box(sl, 8.7, 2.0, 3.9, 2.6, s["to"], second, size=32)
            text(sl, 0.7, 5.0, 11.9, 1.9, s["message"], 34, True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        elif kind == "choices":
            text(sl, 0.7, 1.55, 11.9, 1.3, s["question"], 32, True, anchor=MSO_ANCHOR.MIDDLE)
            for n, c in enumerate(s["choices"]):
                y = 2.95 + n * 1.05
                box(sl, 0.7, y, 0.85, 0.85, "ABCD"[n], second, size=30)
                text(sl, 1.8, y, 10.8, 0.85, c, 28, anchor=MSO_ANCHOR.MIDDLE, gap=0)
        elif kind == "image":
            pic = sl.shapes.add_picture(str(Path(src).parent / s["image"]), Inches(0.7), Inches(1.7), height=Inches(4.7))
            if pic.width > Inches(11.9):
                pic.height, pic.width = int(pic.height * Inches(11.9) / pic.width), Inches(11.9)
            pic.left = int((prs.slide_width - pic.width) / 2)
            pic._element.nvPicPr.cNvPr.set("descr", s["alt"])
            text(sl, 0.7, 6.45, 11.9, 0.7, s.get("caption", ""), 28, align=PP_ALIGN.CENTER)
        else:
            raise SystemExit(f"slide {i}: unknown type {kind}")
        sl.notes_slide.notes_text_frame.text = s["notes"]
    prs.core_properties.title, prs.core_properties.author = deck["title"], ""
    prs.save(out)
    print(f"Saved {out}: {len(deck['slides'])} slides")


if __name__ == "__main__":
    main(*sys.argv[1:3])
