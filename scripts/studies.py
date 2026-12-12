"""Build the offline study and review pages from the reviewed case files."""
from collections import Counter
from html import escape as esc
import json
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .library import ROOT, load, studies
else:
    from library import ROOT, load, studies

BOOK = ROOT / "stylebook/studies"
NAMES = {"local": "Local device", "candidate": "Candidate sketch", "placed": "Placed proof"}


def link(path, text):
    return f'<a href="{esc(str(path))}">{esc(text)}</a>'


def page(title, lead, sections):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · SciVisRecipe</title><link rel="stylesheet" href="studies.css"></head>
<body><main id="top"><nav>{link('../index.html', '← Stylebook')}
{link('index.html', 'Case studies')} {link('audit.html', 'All 60 reviews')}</nav>
<header><h1>{esc(title)}</h1>{lead}</header>
{sections}
<footer>Local screen reviews · 12 December 2026 · Owner decisions pending</footer></main></body></html>
"""


def proof(folder, alt):
    spec = json.loads((ROOT / folder / 'resolved.json').read_text())
    stem = f'../../{folder}/'
    size = f'{spec["width_pt"]} × {spec["height_pt"]:g} pt'
    files = " · ".join(link(stem + 'figure.' + ext, ext.upper()) for ext in ("pdf", "svg", "png"))
    return f"""<figure><a href="{stem}figure.pdf"><img width="{round(spec['width_pt']*4/3)}"
src="{stem}figure.svg" alt="{esc(alt)}"></a>
<figcaption>{size} · {esc(spec['typography'])} · {files} · {link(stem+'resolved.json', 'Faces & sizes')}</figcaption></figure>"""


def preview(path, title, href):
    return f'<figure><a href="{href}"><img src="{path}" alt="{esc(title)}">{esc(title)}</a></figure>'


def study(key, row, atlas, audit):
    folder = f'studies/{key}'
    composition = row["composition"]
    parent = "L5" if key in audit["L5"] else "L4"
    mini = ''.join(preview(f'../primitives/{item}.svg', item.replace('-', ' '),
                           f'../primitives/index.html#{item}') for item in row["primitives"])
    devices = ' · '.join(link(f'../micro/index.html#{item}', item.replace('-', ' ')) for item in row["micro"])
    old = preview(f'original/compositions-{composition}.svg', f'L4 · {composition}',
                  f'audit.html#L4-{composition}')
    if parent == "L5":
        old += preview(f'original/recipes-{key}.svg', f'L5 · {key}', f'audit.html#L5-{key}')
    refs = []
    for ref in row["references"]:
        source = atlas[ref]
        refs.append(link(source["source"] + "#page=" + str(source["pdf_page"]),
                         f'{source["paper"]} · Fig. {source["figure"]}, p. {source["pdf_page"]}'))
    files = ' · '.join(link(f'../../{folder}/{item}', text) for item, text in
                        [('draw.py', 'Edit Python'), ('recipe.json', 'Recipe'), ('reference.md', 'Reference reading'),
                         ('review.md', 'Placement review')])
    return f"""<article id="{key}"><small>{esc(row['role'].replace('_', ' '))} &nbsp; / &nbsp; {key} · v{row['version']}</small>
<h2>{esc(row['title'])}</h2><p class="lead">{esc(row['claim'])}</p>
<h3>Symbols</h3><div class="strip">{mini}</div><nav>Local relationships &nbsp; {devices}</nav>
<h3>In context</h3><div class="pair">{proof(folder+'/context', row['context'])}<p>{esc(row['context'])}</p></div>
<h3>What the earlier sketch left open</h3><div class="before">{old}</div>
<p>{esc(audit[parent][key]['gap'])} {link(f'audit.html#{parent}-{key}', 'See the baseline review')}</p>
<h3>Paper application</h3><p>{esc(row['reading'])}</p>
{proof(folder+'/full', row['caption'])}
<p class="caption">{esc(row['caption'])}</p><nav>{files}</nav>
<div class="lesson"><h3>Why this arrangement?</h3><p>{esc(row['lesson'])}</p><p>{esc(row['location'])}</p>
<nav>{' '.join(refs)}</nav></div>
<details><summary>Alternative, limits and local feedback</summary>
<p>{esc(row['alternative'])}</p><p>{esc(row['limit'])}</p><p>{esc(row['feedback'])}</p></details>
<nav>{link('#top', '↑ All cases')} {link(f'../compositions/index.html#{composition}', 'Current composition')}</nav>
</article>"""


def gallery(rows, audit):
    atlas = load("inspections")
    nav = " ".join(link('#'+key, row['title']) for key, row in rows.items())
    lead = f"""<p>Follow the same object from a symbol to a scientific question.
The compact view and the paper figure are alternative placements. Pick the one the reader needs.</p>
<nav>{nav} {link('#spot-registration','Try a different question')}</nav>
<p class="note">Live SVG symbols depend on browser fonts. Earlier sketches preserve the exact artwork from d1453d1.
Open the outlined proofs at 252 or 504 pt to check placement. The paper caption stays outside the drawing.</p>"""
    items = ''.join(study(key, r, atlas, audit) for key, r in rows.items())
    root = 'research/spot-registration'
    items += f"""<article id="spot-registration"><small>Transfer exercise · Synthetic optics</small>
<h2>Which spot misses the target?</h2>
<div class="pair">{proof(root, 'Two detector images linked to an anisotropic acceptance contour.')}
<p>Both centroids are √5 px from the cross. A row above the center has a positive vertical offset.
B fails the weighted rule. A passes. The first suggestion supplied the contour.
The second supplied the link between a source and its own point.</p></div>
<nav>{link('../../'+root+'/brief.json','Brief')} {link('../../'+root+'/selection.json','Initial selection')}
{link('../../'+root+'/draw.py','Edit Python')} {link('../../'+root+'/README.md','Decision and review')}</nav>
<p>The replay added a reminder to check row direction for image offsets. No ranking changed.
This exercise checks use of the knowledge on another problem. It cannot establish a quality gain.</p></article>"""
    return page("From a mark to an argument", lead, items)


def reviews(rows, audit):
    lead = """<p>Read the sixty entries as a baseline assessment of d1453d1.
Live sketches below use the current lettering. The findings describe the scientific content at the baseline.
A local device answers part of a question. A candidate can carry a narrow argument but still needs a placed proof.
A placed proof has been inspected at the stated size. All three require fresh checks for a different paper.</p>
<nav><a href="#L4">L4 · Compositions</a> <a href="#L5">L5 · Recipes</a></nav>"""
    blocks = []
    for layer, items in audit.items():
        totals = Counter(r['status'] for r in items.values())
        counts = ' · '.join(f'{n} {NAMES[k].lower()}s' for k, n in sorted(totals.items()))
        blocks.append(f'<h2 id="{layer}">{layer}</h2><p>{counts}</p>')
        for key, entry in items.items():
            path = "compositions" if layer == "L4" else "recipes"
            current = f'../{path}/{key}.svg'
            if entry["status"] == "placed":
                current = f'../auto/{key}/figure.svg'
            versions = [link('index.html#'+name, 'Open '+name+' v2') for name, r in rows.items()
                        if key == (r['composition'] if layer == 'L4' else name)]
            blocks.append(f"""<article class="review" id="{layer}-{key}">
<small>{layer} &nbsp; / &nbsp; {NAMES[entry['status']]}</small>
<h3>{link(current,key)}</h3><div class="pair"><a href="{current}"><img src="{current}" loading="lazy"
alt="{esc(entry['visible'])}"></a><div><b>{esc(entry['intended'])}</b>
<p>{esc(entry['visible'])}</p><p class="gap">{esc(entry['gap'])}</p>
<nav>{' '.join(versions)} {link('#'+layer, '↑ '+layer)}</nav></div></div></article>""")
    return page("What can the reader see?", lead, '\n'.join(blocks))


def pages():
    rows, audit = studies(), load('maturity')
    return {'index.html': gallery(rows, audit), 'audit.html': reviews(rows, audit)}


if __name__ == '__main__':
    for filename, body in pages().items():
        (BOOK / filename).write_text(body, encoding="utf-8")
