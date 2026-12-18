"""Resolve scientific role, publication width, text policy and mark choices separately."""
from copy import deepcopy


def face(candidates, weight):
    """Look for each actual face without Matplotlib's silent default substitution."""
    from matplotlib import font_manager as fm
    from matplotlib.ft2font import FT2Font

    tried = []
    for name in candidates:
        try:
            path = fm.findfont(fm.FontProperties(family=[name], weight=weight),
                               fallback_to_default=False)
        except ValueError:
            tried.append(name)
            continue
        font = FT2Font(path)
        return dict(family=font.family_name, postscript=font.postscript_name,
                    requested=candidates, unavailable=tried)
    raise ValueError(f"No usable font in {candidates}")


def resolve(design, recipe, *, family="auto", publication="double", identities=None,
            typography=None, palette=None, marks=None, text=None, paper_font=None,
            face_lookup=face):
    """The explicit overrides win over a preset. Auto also reads the paper brief."""
    profile, layout = recipe["profile"], recipe["layout"]
    rhetoric = design["profiles"][profile]
    if layout not in rhetoric["layouts"]:
        raise ValueError(f"Undeclared layout {layout} for profile {profile}")
    context = design["publication_profiles"][publication]
    families = design["style_families"]
    appearance = {}
    reported = family
    if family == "auto":
        appearance = recipe.get("appearance", {})
        family = appearance.get("family", "auto")
        pins = families["auto"]["previous_versions"]
        if family == "auto" and recipe["id"] in pins and pins[recipe["id"]] == recipe.get("version"):
            family = "previous-auto"  # Keep the archived "auto" receipt for pinned studies.
        else:
            family = families["auto"]["default"] if family == "auto" else family
            reported = family
    preset = families[family]
    if paper_font and not typography:
        typography = "manuscript"
    paper_font = paper_font or appearance.get("paper_font")
    preset = {**preset, **appearance}
    standalone = profile in ("slides", "teaser")
    text = text or preset.get("text") or ("standalone" if standalone else "local")
    if text not in design["text_strategies"]:
        raise ValueError(f"Unknown text strategy {text}")
    default = ("manuscript" if paper_font else "mixed" if text == "standalone"
               else "serif" if profile == "theory" else "scientific")
    typography = typography or appearance.get("typography") or (
        "manuscript" if paper_font else preset.get("typography", default))
    palette = palette or preset["palette"]
    marks = marks or preset["marks"]
    style = design["marks"][marks]
    typ = design["type_profiles"][typography]
    system = design["typography"]
    if "role_source" in context:
        ranges = system[context["role_source"]][rhetoric["type_scale"]]
        sizes = {key: pair[1] for key, pair in ranges.items() if pair}
    else:
        sizes = dict(context["role_pt"])
    for role, base in {"condition": "panel_title", "object": "module",
                       "conclusion": "panel_title", "source": "annotation"}.items():
        sizes[role] = sizes.get(base, sizes["legend"])
    roles = {}
    faces = {}
    for key, size in sizes.items():
        group = typ.get("faces", {}).get(key, typ["body"])
        names = system["families"][group] if isinstance(group, str) else group
        if group == "paper" and paper_font:
            names = list(dict.fromkeys([paper_font, *names]))
        weight = system["roles"][key]["weight"]
        if key == "panel_title":
            weight = typ.get("title_weight", weight)
        lookup = (tuple(names), weight)
        if lookup not in faces:
            faces[lookup] = face_lookup(names, weight)
        roles[key] = dict(size_pt=size + typ.get("size_add", {}).get(key, 0),
                          weight=weight, **faces[lookup])
    colors = {**design["colors"], **design["palettes"][palette]["colors"]}
    entities = deepcopy(design["encodings"]["entities"].get(recipe["id"], {}))
    for name, identity in (identities or {}).items():
        if name in entities and identity != entities[name]:
            raise ValueError(f"Paper and local identity conflict: {name}")
        entities[name] = dict(identity)
    for entity in entities.values():
        entity["hex"] = colors[entity["color"]]
    arrows = deepcopy(design["arrows"])
    if "transform_head_pt" in style:
        arrows["transform"]["length_pt"], arrows["transform"]["width_pt"] = style["transform_head_pt"]
    strokes = deepcopy(design["strokes"])
    for stroke in strokes.values():
        stroke["width_pt"] *= style["stroke_factor"]
    for name, override in style.get("strokes", {}).items():
        strokes[name] = {**strokes.get(name, {}), **override}
    if "transform" in strokes:
        arrows["transform"]["stroke"] = "transform"
    fills = deepcopy(design["fills"])
    for fill in fills.values():
        if fill["color"] is not None:
            fill["opacity"] *= style["fill_factor"]
    return dict(recipe=recipe["id"], profile=profile, layout=layout, publication=publication,
                style=reported, width_pt=context["width_pt"], dpi=design["render"]["dpi"],
                typography=typography, palette=palette, marks=marks, text=text,
                mathtext=typ["math"], roles=roles, colors=colors, entities=entities,
                strokes=strokes, fills=fills, connectors=arrows,
                **({"plot_frames": deepcopy(style["plot_frames"])} if "plot_frames" in style else {}),
                states=design["encodings"]["states"], selected=design["markers"]["selected"],
                importance=design["encodings"]["importance"], scales=design["encodings"]["scales"])
