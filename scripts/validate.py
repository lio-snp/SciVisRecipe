"""Offline structural checks only. Never assign a visual verdict or approval."""
import hashlib
import json
from pathlib import Path
import re
import struct
from typing import TYPE_CHECKING
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

import comparison
import lineage
import library
import planning
import references
import reuse
from style import resolve

if TYPE_CHECKING:
    from . import studies
else:
    import studies

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / "knowledge" / name).read_text(encoding="utf-8"))


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def require(record, fields, where):
    for field in fields.split():
        check(record.get(field) and str(record[field]).strip(), f"{where}: missing {field}")


def records(rows):
    result = {}
    for row in rows:
        key = row["id"]
        check(re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", key) and key not in result,
              f"Bad or duplicate ID: {key}")
        result[key] = row
    check(result, "Empty catalog")
    return result


def source(row):
    url = urlparse(row["source"])
    check(url.scheme == "https" and url.netloc and row["locator"], f"Source: {row}")


def dimensions(folder, width, height, dpi):
    # These formats are the local Matplotlib exports, not arbitrary PDF/SVG files.
    png = (folder / "figure.png").read_bytes()
    check(png.startswith(b"\x89PNG\r\n\x1a\n") and len(png) > 24, folder)
    px = struct.unpack(">II", png[16:24])
    check(all(abs(pixels - pt*dpi/72) < 1 for pixels, pt in zip(px, (width, height))), f"{folder}: PNG size")
    svg = ET.parse(folder / "figure.svg").getroot()
    check(svg.get("viewBox") == f"0 0 {width} {height}" and svg.find(".//{*}path") is not None,
          f"{folder}: SVG bounds or content")
    pdf = (folder / "figure.pdf").read_bytes()
    check(pdf.startswith(b"%PDF") and f"/MediaBox [ 0 0 {width} {height} ]".encode() in pdf,
          f"{folder}: PDF size")
    check(pdf.count(b"/FontFile2") == pdf.count(b"/Type /FontDescriptor") > 0, f"{folder}: PDF fonts")
    return list(px)


def artifacts(folder, proof, style):
    width, height = proof["size_pt"]
    check(width == style["width_pt"], folder)
    check(dimensions(folder, width, height, style["dpi"]) == proof["png_px"], folder)
    hashes = proof["sha256"]
    check(set(hashes) == {"figure.pdf", "figure.png", "figure.svg", "draw.py", "recipe.json", "resolved.json"}, folder)
    for name, digest in hashes.items():
        check(hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest,
              f"{folder.name}/{name} differs from review. Reinspect before updating the record.")


def archived_face(names, weight):
    """Verify the archived contract without probing fonts installed on this computer."""
    check(names == ["DejaVu Sans"] and weight in (400, 700), "Unexpected archive font")
    return dict(family=names[0], requested=names, unavailable=[],
                postscript="DejaVuSans-Bold" if weight == 700 else "DejaVuSans")


def check_case_proof(folder, recipe):
    """Check each reproduction at its own recorded size, independent of paper profiles."""
    require(recipe, "width_pt height_pt dpi sha256", folder)
    size = [recipe[k] for k in ("width_pt", "height_pt", "dpi")]
    check(all(type(v) in (int, float) and v > 0 for v in size), folder)
    dimensions(folder / "full", *size)
    files = {p.name: p for p in folder.glob("*.py")}
    check("draw.py" in files, folder)
    for name in ("figure.pdf", "figure.svg", "figure.png"):
        files[name] = folder / "full" / name
    check(isinstance(recipe["sha256"], dict) and files.keys() == recipe["sha256"].keys(),
          f"Incomplete study proof: {folder}")
    for name, path in files.items():
        check(hashlib.sha256(path.read_bytes()).hexdigest() == recipe["sha256"][name],
              f"Changed study material: {path}. Reinspect the proof before updating its checksum.")


def check_scenes(manifest):
    """Check new routes against inspected references and placed artifacts."""
    layers = {k: library.placed_views(k) for k in ("L1", *library.LAYERS, "atlas")}
    for key, view in library.load("views").items():
        check(isinstance(view.get("reading"), str) and view["reading"].strip(), key)
        node = lineage.NODES[view["version"]]
        check(node["kind"] == "scene", key)
        folder = Path(node["artifact"]).parent
        proof = Path(view["image"])
        if folder.parent == Path("learning/cases"):
            check(key == folder.name and proof == folder / "full/figure.svg", key)
            check((ROOT / folder / "review.md").read_text().strip(), key)
            check_case_proof(ROOT / folder, json.loads((ROOT / node["artifact"]).read_text()))
        else:
            check(proof.parent.parent == folder and str(proof.parent) in manifest["proofs"], key)
        check(set(view.get("objects", [])) <= set(planning.VOCAB["object"]), key)
        check(set(view["components"]) <= planning.COMPONENTS.keys(), key)
        check(set(view["requires"]) <= set(planning.INPUTS), key)
        check(set(view["references"]) <= layers["atlas"].keys(), key)
        check(set(view["links"]) == {"L1", *library.LAYERS}, key)
        for layer, devices in view["links"].items():
            check(set(devices) <= layers[layer].keys(), key)
    placements = {}
    for record in (ROOT / "scenes").glob("*/*/resolved.json"):
        size = json.loads(record.read_text())["publication"]
        name = str(record.parent.relative_to(ROOT))
        check(size in ("single", "double"), name)
        placements[name] = size
    return placements


def check_studies(design):
    rows = library.studies()
    routes = library.load("study_routes")
    coordinates = library.load("coordinates")
    audit = library.load("maturity")
    check(set(audit) == {"L4", "L5"}, "Review inventory")
    for layer, entries in audit.items():
        check(entries.keys() == library.catalog(layer).keys(), layer)
        for key, row in entries.items():
            require(row, "intended visible gap", key)
            check(row["status"] in studies.NAMES, key)
    assets = {field: library.load(name) for field, name in (
        ("primitives", "primitives"), ("micro", "micro"), ("references", "inspections"))}
    placements = {"research/spot-registration": "single"}
    for key, row in rows.items():
        require(row, "claim inputs evidence context reading invariant alternative limit caption "
                "lesson location feedback primitives micro references", key)
        check(row["id"] == key and f"{key}@{row['version']}" in lineage.NODES, key)
        check(row["composition"] in library.load("compositions"), key)
        check(all(row[dim] in vocab for dim, vocab in coordinates.items()), key)
        for field, options in assets.items():
            check(set(row[field]) <= options.keys(), f"{key}: invalid {field}")
        route = routes[key]
        pattern = planning.PATTERNS[route["pattern"]]
        check(set(route["objects"]) <= set(pattern["object"]) and
              set(route["relations"]) <= set(pattern["relations"]) and
              set(route["inputs"]) <= set(planning.INPUTS), f"{key}: invalid lesson conditions")
        placements[f"studies/{key}/context"] = "single"
        placements[f"studies/{key}/full"] = "double"
    manifest = library.load("placements")
    placements.update(check_scenes(manifest))
    check(placements.keys() == manifest["proofs"].keys(), "Placement inventory")
    for name, publication in placements.items():
        folder = ROOT / name
        spec = json.loads((folder / "resolved.json").read_text())
        width = design["publication_profiles"][publication]["width_pt"]
        check(spec["publication"] == publication and spec["width_pt"] == width, name)
        check(spec["mathtext"] == design["type_profiles"][spec["typography"]]["math"], name)
        check([width, spec["height_pt"]] == manifest["proofs"][name]["size_pt"], name)
        px = dimensions(folder, width, int(spec["height_pt"]), spec["dpi"])
        check(px == manifest["proofs"][name]["png_px"], name)
        check(spec["export"]["pdf_faces"] == spec["export"]["svg_outlines"] != [], name)
        for file in ("figure.pdf", "figure.png", "figure.svg", "resolved.json"):
            check(f"{name}/{file}" in manifest["sha256"], name)
        source = folder if name.startswith("research/") else folder.parent
        if name.startswith("scenes/"):
            files = ["draw.py", "brief.json", "selection.json", "recipe.json", "review.md"]
        else:
            files = ["draw.py", "README.md"] if source == folder else [
                "draw.py", "recipe.json", "reference.md", "review.md"]
        check(all(str((source / f).relative_to(ROOT)) in manifest["sha256"] for f in files), name)
    for path, digest in manifest["sha256"].items():
        check(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest,
              f"Changed reviewed material: {path}. Reopen the affected proofs before repinning.")
    for page, content in studies.pages().items():
        check((studies.BOOK / page).read_text() == content, f"Rebuild {page} with scripts/studies.py")


def check_applied_studies():
    """A lesson is a traceable candidate. A source link alone supplies no measurement."""
    rows = library.applied_studies()
    active = set()
    for mark, view in comparison.VIEWS.items():
        for proposal in [view, *view.get("variants", {}).values()]:
            if "lesson" in proposal:
                version = proposal["lesson"]
                check(rows.get(version, {}).get("mark") == mark, f"Lesson binding: {mark}")
                active.add(version)
    for key, row in rows.items():
        require(row, "hold vary lesson location condition check omit drawing reference source "
                "inspection image primitives micro role perspective", key)
        check(key in active and row["mark"] in comparison.AUTOMATIC, key)
        check(set(row.get("requires", [])) <= set(planning.INPUTS), key)
        check(row["state"] == lineage.NODES[key]["state"] and not row["evidence_for_claim"], key)
        check(set(row["primitives"]) <= library.load("primitives").keys(), key)
        check(set(row["micro"]) <= library.load("micro").keys(), key)
        check(all(row[k] in vocab for k, vocab in library.load("coordinates").items()), key)
        for attr in ("inspection", "image", "source"):
            check((ROOT / row[attr].split("#")[0]).is_file(), f"Missing {attr} for {key}")
        if row.get("example"):
            folder = ROOT / row["example"]
            proof = json.loads((folder / "proof.json").read_text())
            resolved = json.loads((folder / "resolved.json").read_text())
            check(resolved["visual_lesson"] == key and resolved["drawing"] == row["drawing"], key)
            check(resolved["option"] == proof["option"] and resolved["used"]["mark"] == row["mark"], key)
            expected = {"figure.png", "figure.pdf", "figure.svg", "resolved.json", "caption.txt"}
            if row["mark"] == "selection-scope":
                expected.add("table.csv")
            for name in expected:
                digest = hashlib.sha256((folder / name).read_bytes()).hexdigest()
                check(proof["files"][name] == digest, f"Stale lesson proof: {key}/{name}")


def main():
    library.check_library()
    comparison.validate(planning.PATTERNS, planning.INPUTS)
    lineage.validate()
    reuse.validate()
    check_applied_studies()
    references.validate()
    seeds = records(read("recipes.json"))
    for key, seed in seeds.items():
        require(seed, "role aim composition required_evidence avoid source locator observed_feature "
                "evidence_basis artwork", key)
        check(seed["role"] in {"motivation", "theory", "framework", "mechanism", "diagnostics", "results"}
              and seed["artwork"].startswith("reference link only"), key)
        source(seed)

    registry = read("references.json")
    require(registry, "license provenance", "references")
    refs = records(registry["records"])
    check({f"user-ref-{n:02}" for n in range(1, 15)} <= refs.keys(), "Incomplete audit")
    for key, ref in refs.items():
        require(ref, "title role objects relations lesson caution audit_locator audit_inspection", key)
        if ref["publication_view"] is not None:
            view = ref["publication_view"]
            require(view, "visible composition confidence authors viewed method pdf_sha256", key)
            source(view)

    design, index = read("design.json"), read("index.json")
    for pos, settings in design["positions"].items():
        check(settings["profile"] in design["profiles"] and settings["job"] and "layout" not in settings, pos)
    for profile in design["profiles"].values():
        check(set(profile["layouts"]) <= design["layouts"].keys(), profile)
        check(profile["type_scale"] in design["typography"]["single_column_ranges_pt"], profile)
    for arrow in design["arrows"].values():
        check(arrow["stroke"] in design["strokes"], arrow)
    for name, tags in index["recipes"].items():
        check(tags.keys() == index["vocabulary"].keys(), name)
        for dim, values in tags.items():
            check(values and set(values) <= set(index["vocabulary"][dim]), f"{name}: {dim}")

    check(not planning.PATTERNS.keys() & index["recipes"].keys(), "Ambiguous pattern ID")
    for key, part in planning.COMPONENTS.items():
        require(part, "purpose inputs output invariant variants avoid visible", key)
        if "reference" in part:
            check(refs[part["reference"]]["publication_view"] and "example" not in part, key)
        else:
            check(part["example"] in planning.PROOFS, key)
    for key, pattern in planning.PATTERNS.items():
        require(pattern, "relations components focus avoid audience", key)
        for dim, values in planning.tags(pattern).items():
            check(values and set(values) <= set(index["vocabulary"][dim]), f"{key}: {dim}")
        for profile in pattern["profile"]:
            check(pattern["layout"] in design["profiles"][profile]["layouts"], key)
        check(set(pattern.get("when", {})) <= set(pattern["relations"]), key)
        check(set(pattern["illustrations"]) <= planning.PROOFS.keys(), key)
        for relation in pattern["relations"]:
            parts = planning.parts(pattern, relation)
            check(set(parts) <= planning.COMPONENTS.keys() and len(parts) == len(set(parts)), key)
            check(planning.requirements(pattern, relation), key)

    feedback = read("feedback.json")
    reviews = read("reviews.json")
    for name in ("scripts/render.py", "scripts/style.py", "knowledge/design.json"):
        check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == reviews["shared_sha256"][name],
              f"{name} differs from the reviewed version. Check all affected figures.")
    for transfer in reviews["verified_transfers"]:
        require(transfer, "pattern task version review", "verified transfer")
        check(transfer["pattern"] in planning.PATTERNS and transfer["version"] in lineage.NODES
              and lineage.NODES[transfer["version"]]["state"] in ("reviewed", "accepted")
              and (ROOT / transfer["review"]).is_file(), transfer)
    proofs = reviews["examples"]
    examples = {p.parent.name: p.parent for p in (ROOT / "examples").glob("*/recipe.json")}
    check(set(examples) == set(proofs) and not seeds.keys() & examples.keys(), "Review inventory")
    check(seeds.keys() | examples.keys() == index["recipes"].keys(), "Index inventory")
    for key, folder in examples.items():
        recipe = json.loads((folder / "recipe.json").read_text(encoding="utf-8"))
        require(recipe, "version parents profile layout placement claim evidence assets objects "
                "reading_order geometry_pt encoding bindings references alternative avoid caption review", key)
        check(recipe["id"] == key, key)
        spec = json.loads((folder / "resolved.json").read_text(encoding="utf-8"))
        archive = resolve(design, recipe, family=reviews["preset"], face_lookup=archived_face)
        check(all(spec[k] == v for k, v in archive.items()), f"{key}: resolved style")
        check([spec["width_pt"], spec["height_pt"]] == proofs[key]["size_pt"], key)
        check(recipe["profile"] in index["recipes"][key]["profile"], key)
        check(recipe["layout"] in design["profiles"][recipe["profile"]]["layouts"], key)
        check(recipe["state"] in feedback["states"] and recipe["state"] == proofs[key]["state"], key)
        proof = proofs[key]
        check(proof["profile"] == recipe["profile"] and proof["version"] == recipe["version"], key)
        check(set(proof["publication_views"]) == set(recipe["references"]), key)
        check(folder / recipe["review"] == ROOT / proof["review"], key)
        if recipe["state"] == "accepted":
            require(proofs[key], "owner_decision", key)
        for ref, transfer in recipe["references"].items():
            check(refs[ref]["publication_view"] and transfer, f"{key}: uninspected reference {ref}")
        check((folder / recipe["review"]).read_text(encoding="utf-8").strip(), key)
        artifacts(folder, proofs[key], design["render"])
    check_studies(design)
    print("Visual library", {name: len(library.catalog(name)) for name in [*library.LAYERS, "atlas"]})
    print(f"Structure verified: {len(seeds)} seeds, {len(refs)} audit observations, "
          f"{len(examples)} original bundles, {len(library.studies())} studies, "
          f"{len(library.applied_studies())} linked lessons, one transfer exercise and scene placements. "
          "No visual or efficacy score.")


if __name__ == "__main__":
    main()
