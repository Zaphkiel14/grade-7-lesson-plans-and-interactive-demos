"""Rebuild assets/template.docx (letterhead only) from the sample plan. The sample is only read."""
import glob
from pathlib import Path
from docx import Document

out = Path(__file__).parent.parent / "assets" / "template.docx"
doc = Document(glob.glob("References/(Sample) Revised*.docx")[0])
body = doc.element.body
seen_title = False
for el in list(body.iterchildren()):
    if el.tag.endswith("}sectPr"):
        continue
    if seen_title:
        body.remove(el)
    elif "I.L.A.W. Framework" in "".join(t.text or "" for t in el.iter() if t.tag.endswith("}t")):
        seen_title = True
used = body.xpath(".//@r:embed") + body.xpath(".//@r:id")
for rid, rel in list(doc.part.rels.items()):
    if rel.reltype.endswith("/image") and rid not in used:
        del doc.part.rels[rid]
doc.core_properties.author = doc.core_properties.last_modified_by = ""
doc.core_properties.title = "ILAW lesson plan"
doc.save(out)
print("Saved", out)
