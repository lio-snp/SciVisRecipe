"""Apply the publication resolver to editable SVG previews. No system font lookup."""
from functools import lru_cache
import re
from typing import TYPE_CHECKING
from xml.etree import ElementTree as ET

if TYPE_CHECKING or __package__:
    from .library import load, studies
    from .style import resolve
else:
    from library import load, studies
    from style import resolve

DESIGN = load("design")
NS = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", NS[1:-1])


def _browser(candidates, weight):
    """Leave actual face selection to the renderer, including missing glyph fallback."""
    return {"requested": candidates}


def _stack(names):
    families = DESIGN["typography"]["families"]
    if names == families["academic"]:
        return ", ".join(names)
    generic = "sans-serif" if names in (families["sans"], families["historical"]) else "serif"
    return ", ".join([*names, generic])


def _math_names(fontset):
    families = DESIGN["typography"]["families"]
    if fontset == "stix":
        return families["math"]
    if fontset == "dejavusans":
        return families["historical"]
    raise ValueError(f"No live SVG approximation for MathText {fontset}")


def _expression(node):
    """Italicize simple variables, keep operators upright and set numeric scripts.

    Existing tspan elements in hand-edited SVGs remain the source of truth.
    Complex notation belongs in a formal typeset export.
    """
    if len(node):
        return
    tokens = re.split(r"([A-Za-z]+|[α-ω]|[_^][0-9]+)", node.text or "")
    if any(part.startswith(("^", "_")) for part in tokens[1::2]):
        node.set("aria-label", node.text)
    node.text = tokens[0]
    for token, tail in zip(tokens[1::2], tokens[2::2]):
        span = ET.SubElement(node, NS + "tspan")
        if token.startswith(("^", "_")):
            span.set("baseline-shift", "super" if token[0] == "^" else "sub")
            span.set("font-size", "70%")
            token = token[1:]
        elif len(token) == 1 or token.isupper():
            span.set("font-style", "italic")
        span.text, span.tail = token, tail


def preview(svg, *, profile="diagnostic", typography=None, placement="single", fraction=1):
    """Scale the chosen role sizes to the sketch's slot in a publication-width page."""
    recipe = dict(id="preview", profile=profile, layout=DESIGN["profiles"][profile]["layouts"][0])
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    root = ET.fromstring(svg, parser=parser)
    # Re-edits preserve the face recorded on an existing proof. Untyped sketches
    # use the same first-drawing profile as manuscript figures.
    spec = resolve(DESIGN, recipe, publication=placement,
                   typography=typography or root.get("data-typography"), face_lookup=_browser)
    slot_pt = spec["width_pt"] * fraction
    units_per_pt = float(root.attrib["viewBox"].split()[2]) / slot_pt
    root.attrib.update({"data-profile": profile, "data-typography": spec["typography"],
                        "data-placement": placement, "data-slot-pt": f"{slot_pt:g}",
                        "data-math": spec["mathtext"]})
    for node in root.iter(NS + "text"):
        role = node.attrib["data-role"]
        style = spec["roles"][role]
        names = style["requested"]
        if not len(node) and node.text:
            node.text = re.sub(r"(?<!\w)-(?=\d)", "−", node.text)
            node.text = re.sub(r"(?<=\d) (?=(?:ms|s|Hz|mg|°C|GB|GiB|px)\b)", "\u202f", node.text)
        if role in ("formula", "symbol"):
            names = _math_names(spec["mathtext"])
            _expression(node)
        node.attrib.update({"font-family": _stack(names), "font-weight": str(style["weight"]),
                            "font-size": f'{style["size_pt"] * units_per_pt:.3f}',
                            "data-size-pt": f'{style["size_pt"]:g}'})
    return ET.tostring(root, encoding="unicode").replace(" />", "/>") + "\n"


@lru_cache(maxsize=1)
def _studies_by_asset():
    """Reverse the same links that appear on the placed recipe."""
    index: dict[tuple[str, str], list[str]] = {}
    for name, recipe in studies().items():
        parents = [ref.partition("@")[0] for ref in recipe["parents"]]
        for layer, keys in [("L2", recipe["primitives"]), ("L3", recipe["micro"]),
                            ("L4", [recipe["composition"]]), ("L5", parents)]:
            for key in keys:
                index.setdefault((layer, key), []).append(name)
    return index


def study_links(layer, key):
    links = [f'<a href="../studies/index.html#{name}">{name.replace("-", " ")}</a>'
             for name in _studies_by_asset().get((layer, key), [])]
    if links:
        links.insert(0, "In context")
    if (layer, key) in {("L2", "weights"), ("L3", "frozen-path")}:
        links.append('<a href="../studies/index.html#dual-head-loss">Compare the two-head model</a>')
    if layer in ("L4", "L5"):
        links.append(f'<a href="../studies/audit.html#{layer}-{key}">Scope and gaps</a>')
    return '<p>' + ' · '.join(links) + '</p>' if links else ''
