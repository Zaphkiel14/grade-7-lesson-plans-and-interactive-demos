"""Add competency -> exemplar / activity sheet edges to the graphify graph.

Run after `graphify update .` from the project root. Links come only from the
"Material" lines in docs/guidelines/curriculum.md, so nothing is inferred.
"""
import json
import re
from pathlib import Path

GRAPH = Path("graphify-out/graph.json")
MAP = "docs/guidelines/curriculum.md"

graph = json.loads(GRAPH.read_text(encoding="utf-8"))
key = "links" if "links" in graph else "edges"
norm = lambda s: str(s or "").replace("\\", "/")
by_line = {str(n.get("source_location")): n["id"] for n in graph["nodes"]
           if norm(n.get("source_file")) == MAP}
titles = {}
for n in graph["nodes"]:
    if n.get("source_location") == "L1" and n["label"].startswith(("Lesson Exemplar", "Activity Sheet")):
        titles[Path(norm(n["source_file"])).stem] = n["id"]

have = {frozenset((e["source"], e["target"])) for e in graph[key]}
current, added, missing = None, 0, []
for i, line in enumerate(Path(MAP).read_text(encoding="utf-8").splitlines(), 1):
    if line.startswith("### "):
        current = by_line.get(f"L{i}")
        if current is None:
            missing.append(f"heading at line {i}")
    elif line.startswith("- Material:"):
        for stem in re.findall(r"/(L(?:E|AS)_Q\d_W\d)\.md", line):
            target = titles.get(stem)
            if not (current and target):
                missing.append(f"{stem} at line {i}")
            elif frozenset((current, target)) not in have:
                have.add(frozenset((current, target)))
                graph[key].append({"source": current, "target": target, "relation": "references",
                                   "confidence": "EXTRACTED", "confidence_score": 1.0, "weight": 1.0,
                                   "source_file": MAP, "source_location": f"L{i}", "_origin": "semantic"})
                added += 1
GRAPH.write_text(json.dumps(graph, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Added {added} links; {len(missing)} missing", *missing, sep="\n")
