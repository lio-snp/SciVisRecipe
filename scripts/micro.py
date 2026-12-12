"""Build the offline L3 gallery. Edit the SVGs directly and the guidance in micro.json."""
import json
from html import escape
from pathlib import Path
from xml.etree import ElementTree
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .svg_type import preview, study_links
else:
    from svg_type import preview, study_links

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "stylebook" / "micro"
FAMILIES = {
    "mapping": "Follow an object",
    "term": "Read a quantity",
    "zoom": "Resolve a detail",
    "states": "Locate a change",
    "contrast": "Compare conditions",
}
FIELDS = {"inputs": "Bring", "combine": "Draw", "invariant": "Keep", "avoid": "Limit"}


def card(key, record, primitives):
    source = ROOT / record["image"]
    if source != BOOK / f"{key}.svg":
        raise ValueError(f"{key} must have its own editable SVG")
    original = source.read_text(encoding="utf-8")
    algebra = record["family"] == "term" and key not in {"unit-conversion", "constraint-slack"}
    profile = "theory" if algebra else "diagnostic"
    typed = preview(original, profile=profile, fraction=3/4)
    svg = ElementTree.fromstring(typed)
    if svg.get("viewBox") != "0 0 300 120":
        raise ValueError(f"Unexpected preview size for {key}")
    if original != typed:
        source.write_text(typed, encoding="utf-8")
    links = []
    for primitive in record["primitives"]:
        name = escape(primitives[primitive]["name"])
        links.append(f'<a href="../primitives/index.html#{primitive}">{name}</a>')
    rows = "".join(f"<dt>{label}</dt><dd>{escape(record[field])}</dd>"
                   for field, label in FIELDS.items())
    return f"""<article id="{key}">
<h3><a href="#{key}">{escape(record['title'])}</a></h3>
<a href="{source.name}"><img src="{source.name}" width="300" height="120"
 alt="{escape(record['purpose'])} {escape(record['combine'])}"></a>
<p>{escape(record['purpose'])}</p>
<dl>{rows}</dl>
<footer>Objects · {' / '.join(links)}</footer>{study_links("L3", key)}
</article>"""


def main():
    records = json.loads((ROOT / "knowledge/micro.json").read_text())
    primitives = json.loads((ROOT / "knowledge/primitives.json").read_text())
    grouped = {key: [] for key in FAMILIES}
    for key, record in records.items():
        grouped[record["family"]].append(card(key, record, primitives))
    sections = []
    navigation = []
    for key, title in FAMILIES.items():
        navigation.append(f'<a href="#family-{key}">{title}</a>')
        sections.append(f'<section id="family-{key}"><h2>{title}</h2>\n'
                        f'<div class="grid">{"".join(grouped[key])}</div>\n'
                        '<a href="#top">Back to categories ↑</a></section>')
    page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Local relationships · SciVisRecipe</title>
<style>
body{margin:auto;padding:1.5rem;max-width:76rem;font:1rem/1.48 Arial,Helvetica,sans-serif;color:#2d3236}
header{max-width:50rem}h1,h2{font:normal 2.4rem/1.1 Georgia,serif;color:#024638}
h2{font-size:1.8rem;margin:2.6rem 0 .8rem}h3{font-size:1.1rem;font-weight:500;margin:.6rem 0}
a{color:#024638;text-underline-offset:.2em}nav{display:flex;flex-wrap:wrap;gap:.6rem 1.5rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,21rem),1fr));gap:1.8rem;margin-bottom:1rem}
article{border-top:2px solid #5d9788;break-inside:avoid}
article:target{border-color:#bf5700;background:#fafaf8}img{max-width:100%;height:auto;display:block;margin:auto}
dl{display:grid;grid-template-columns:3.5rem 1fr;gap:.4rem;font-size:.94rem}dt{color:#024638}dd{margin:0}
footer{font-size:.9rem}p{margin:.7rem 0}
@media print{body{font-size:10pt}.grid{grid-template-columns:repeat(2,1fr)}nav,section>a{display:none}}
</style></head><body id="top">
<header><a href="../index.html">SciVisRecipe Stylebook</a> · L3
<h1>Local relationships</h1>
<p><a href="../studies/index.html">From symbol to complete figure</a> ·
<a href="../../docs/preview-type.md">How live preview type works</a></p>
<p>Choose the relationship a reader needs to see. Open a diagram to edit its SVG,
or follow the object links to inspect its L2 building blocks. Pair a local cue with
a <a href="../compositions/index.html">whole-figure composition</a> only when it
resolves a distinct question.</p>
<p>These are original synthetic sketches. No empirical findings, owner acceptance or
comparative evaluation are implied. The five categories extend
<a href="../../knowledge/components.json">existing components</a>.
Inspect the <a href="../../knowledge/micro.json">pattern records</a> for IDs and provenance. Read the <a href="review.md">screen review</a> for revisions and limits.
The guidance sits outside the artwork. Preserve the manuscript's caption style and
verify actual fonts, scales and contrast again at publication width.</p></header>
"""
    page += "<nav>" + "".join(navigation) + "</nav>\n" + "\n".join(sections)
    (BOOK / "index.html").write_text(page + "\n</body></html>\n", encoding="utf-8")
    print(f"Indexed {len(records)} editable micro-patterns in {BOOK / 'index.html'}")


if __name__ == "__main__":
    main()
