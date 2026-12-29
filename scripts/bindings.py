"""Bind synthetic examples to actual values after generic composition selection."""
import math
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .library import load
else:
    from library import load


def finite(values):
    if any(type(v) not in (int, float) or not math.isfinite(v) for v in values):
        raise ValueError("Expected finite numeric values.")


def clock(data):
    times, interior, models = data["report_times"], data["interior_times"], data["models"]
    if (data["trajectory"] != "piecewise_linear" or len(models) != 2
            or len(times) < 3 or len(interior) != len(times) - 1):
        raise ValueError("Supply two piecewise linear estimates with an interior sample in every gap.")
    finite(times)
    gaps = [b - a for a, b in zip(times, times[1:])]
    if all(math.isclose(d, gaps[0]) for d in gaps):
        raise ValueError("This comparison requires irregular intervals.")
    for a, b, inside in zip(times, times[1:], interior):
        finite(inside)
        knots = [a, *inside, b]
        if not inside or any(x >= y for x, y in zip(knots, knots[1:])):
            raise ValueError("Each gap needs strictly ordered interior times.")
    labels = [data["time_unit"], data["state_unit"], *(m["name"] for m in models)]
    if (any(not isinstance(s, str) or not s.strip() for s in labels)
            or models[0]["name"] == models[1]["name"]):
        raise ValueError("Supply units and distinct model names.")
    held = []
    for model in models:
        pre, post, inside = model["before"], model["after"], model["inside"]
        if len(pre) != len(times) or len(post) != len(times) or len(inside) != len(interior):
            raise ValueError("Each model needs both sides of every report and all intervals.")
        finite([*pre, *post])
        for xs, ys in zip(interior, inside):
            if len(xs) != len(ys):
                raise ValueError("Missing within-interval state.")
            finite(ys)
        held.append(all(y == post[i] for i, ys in enumerate(inside) for y in [*ys, pre[i+1]]))
    if (sum(held) != 1 or models[0]["after"] != models[1]["after"]
            or len(set(models[0]["after"])) < 2):
        raise ValueError("Compare one hold against one moving estimate with matching, varying reports.")
    return data


def coupling(data):
    pilot, received, x = data["pilot_in"], data["pilot_out"], data["signal_in"]
    a, b = data["gain_slope"], data["offset_slope"]
    finite([pilot, received, x, a, b])
    if pilot != received or data["order"] != ["multiply", "add"]:
        raise ValueError("Require an unchanged pilot and multiplication before addition.")

    def settings(p):
        return 1 + a * p, b * p

    gain, offset = settings(pilot)
    if gain <= 0 or gain == 1 or offset == 0:
        raise ValueError("Require a positive non-unit gain and nonzero offset for this contrast.")
    scaled = gain * x
    y = scaled + offset
    inverse_gain, inverse_offset = settings(received)
    centered = y - inverse_offset
    recovered = centered / inverse_gain
    finite([gain, offset, scaled, y, centered, recovered])
    if not math.isclose(x, recovered, rel_tol=1e-12):
        raise ValueError("The supplied precision cannot preserve the input.")
    return dict(data, gain=gain, offset=offset, scaled=scaled, signal_out=y,
                inverse_gain=inverse_gain, inverse_offset=inverse_offset,
                centered=centered, recovered=recovered)


def increasing(xs):
    if not isinstance(xs, list):
        raise ValueError("Supply a numeric grid.")
    finite(xs)
    if len(xs) < 3 or any(a >= b for a, b in zip(xs, xs[1:])):
        raise ValueError("Supply a strictly increasing grid with at least three samples.")


def quantile_map(data):
    xs = data["level"]
    increasing(xs)
    if data["link"] != "logistic" or not isinstance(data["unit"], str) or not data["unit"].strip():
        raise ValueError("This example requires a logistic response and input units.")
    curves = [data[k] for k in ("q10", "q50", "q90")]
    for series in curves:
        finite(series)
        if not isinstance(series, list) or len(series) != len(xs):
            raise ValueError("Every level needs all three marginal quantiles.")
    if any(not lo <= mid <= hi for lo, mid, hi in zip(*curves)):
        raise ValueError("Quantiles are out of order.")

    def logistic(v):
        return 1 / (1 + math.exp(-v)) if v >= 0 else math.exp(v) / (1 + math.exp(v))

    return dict(data, mapped=[[logistic(v) for v in series] for series in curves])


def local_pair(data):
    if (type(data["count"]) is not int or data["count"] < 2 or data["independent"] is not True
            or data["inference"] != "approximate" or data["prior"] != data["likelihood"]
            or data["prior"] == data["posterior"]):
        raise ValueError("Require independent pairs, shared generative settings and a distinct estimator.")
    names = [data[k] for k in ("observed", "latent", "prior", "posterior")]
    if not all(isinstance(s, str) and s.strip() for s in names) or len(set(names)) != 4:
        raise ValueError("Distinguish both variables and both parameter sets.")
    return data


def nested_draws(data):
    """A shared mixture is not a single shared outcome."""
    counts = data["counts"]
    if (not isinstance(counts, list) or len(counts) < 2
            or any(type(n) is not int or n < 1 for n in counts) or max(counts) < 2):
        raise ValueError("Supply positive counts for multiple groups and at least one repeated draw.")
    labels = [data[k] for k in ("group", "item", "latent", "observed")]
    if (not all(isinstance(s, str) and s.strip() for s in labels)
            or len({s.strip().casefold() for s in labels}) != len(labels)):
        raise ValueError("Name distinct groups, items, hidden draws and observations.")
    if (data["source_scope"] != "item" or data["emission_scope"] != "global"
            or data["mixture_prior"] != "dirichlet" or data["conditional_independence"] is not True
            or data.get("inference") is not None):
        raise ValueError("Require one Dirichlet mixture per group, fresh conditional draws "
                         "per item and one shared emission law. Generation only.")
    return data


def selected_interval(data):
    xs, choices = data["time"], data["selected"]
    increasing(xs)
    finite(choices)
    if (not isinstance(choices, list) or len(choices) != 2 or choices[0] == choices[1] or any(t not in xs for t in choices)
            or data["selection_set"] != "design" or data["measurement_set"] != "evaluation"):
        raise ValueError("Require two distinct design decisions located on the held-out grid.")
    if (any(not isinstance(data[k], list) or len(data[k]) != 2 for k in ("names", "units"))
            or not all(isinstance(v, str) and v.strip() for v in
                       [*data["names"], *data["units"], data["time_unit"]])
            or data["names"][0] == data["names"][1]):
        raise ValueError("Name both measures and their units.")
    for key in ("first", "second"):
        finite(data[key])
        if not isinstance(data[key], list) or len(data[key]) != len(xs):
            raise ValueError("Require paired measurements across the sweep.")
    return dict(data, bounds=sorted(choices))


def shared_origin(data):
    times, origin, models = data['time'], data['origin'], data['models']
    increasing(times)
    finite([origin])
    split = times.index(origin)
    finite(data['truth'])
    if split < 3 or len(times) - split < 3 or len(times) != len(data['truth']) or len(models) != 2:
        raise ValueError('Supply one complete reference across the issue time and two forecasts.')
    labels = [data[k] for k in ('series_id', 'quantity', 'unit', 'time_unit')]
    names = [m['name'] for m in models]
    if (not all(isinstance(s, str) and s.strip() for s in labels + names)
            or len({s.strip().casefold() for s in names + ['Reference']}) != 3):
        raise ValueError('Identify the series, units and two distinct methods.')
    for model in models:
        finite([model['origin'], *model['prediction']])
        if (model['origin'] != origin or model['series_id'] != data['series_id']
                or len(model['prediction']) != len(times) - split):
            raise ValueError('Both paths must use this series, issue time and complete future grid.')
    return dict(data, split=split)


def ordered_pairs(data):
    vectors = data['vectors']
    if (data['frame'] != 'right-handed' or data['row_first'] is not True
            or not 4 <= len(vectors) <= 128):
        raise ValueError('Use 4 to 128 planar directions, row first in one right-handed frame.')
    for v in vectors:
        finite(v)
        if len(v) != 2 or not math.isclose(math.hypot(*v), 1, abs_tol=1e-6):
            raise ValueError('Expected planar unit tangents.')
    dot = [[x*u + y*v for u, v in vectors] for x, y in vectors]
    det = [[x*v - y*u for u, v in vectors] for x, y in vectors]
    return dict(data, dot=dot, det=det)


def known_sites(data):
    times, indices, models = data["time"], data["indices"], data["models"]
    finite([*times, *data["values"]])
    if (len(models) != 2 or len(indices) != len(data["values"]) or len(indices) < 2
            or any(a >= b for a, b in zip(times, times[1:]))
            or any(type(i) is not int or not 0 <= i < len(times) for i in indices)
            or indices != sorted(set(indices))):
        raise ValueError("Supply ordered unique observations on one increasing clock.")
    labels = [data["time_unit"], data["quantity"], data["unit"], *(m["name"] for m in models)]
    if any(not isinstance(v, str) or not v.strip() for v in labels) or labels[-2] == labels[-1]:
        raise ValueError("Name both reconstructions and supply units.")
    for model in models:
        finite([*model["mean"], *model["spread"]])
        if (model["indices"] != indices or len(model["mean"]) != len(times)
                or len(model["spread"]) != len(times) or min(model["spread"]) < 0):
            raise ValueError("Both reconstructions must use the same observed sites and full spread grid.")
    return dict(data, observed_time=[times[i] for i in indices])


def group_update(data):
    values, groups = data["values"], data["groups"]
    if (data["stage"] != "after_sum" or data["floor"] != 0 or len(groups) != 2
            or data["center"] in values or groups[0]["name"] == groups[1]["name"]):
        raise ValueError("Use two distinct neighbor classes plus a local term and one final zero floor.")
    members = [m for g in groups for m in g["members"]]
    if (len(set(members)) != len(members) or set(members) != set(values)
            or any(not 1 <= len(g["members"]) <= 4 for g in groups)):
        raise ValueError("Partition neighbors exactly once into two groups of one to four.")
    labels = [data["center"], *members, *(g["name"] for g in groups)]
    if any(not isinstance(v, str) or not v.strip() for v in labels):
        raise ValueError("Identify each member and group.")
    finite([data["retained"], *values.values(), *(g["weight"] for g in groups)])
    terms = [g["weight"] * math.fsum(values[m] for m in g["members"]) / len(g["members"])
             for g in groups]
    total = math.fsum([data["retained"], *terms])
    finite([*terms, total])
    return dict(data, terms=terms, total=total, updated=max(0, total))


def joint_futures(data):
    """Two tracks per alternative, one shared past and one simultaneous observation time."""
    past, times = data["history_times"], data["times"]
    mark = data["mark_time"]
    finite([*past, *times, mark])
    clock_values = past + times[1:]
    if (len(past) < 2 or len(times) < 3 or past[-1] != times[0]
            or any(a >= b for a, b in zip(clock_values, clock_values[1:]))
            or mark not in times[1:-1] or data["interpolation"] != "linear"):
        raise ValueError("Supply increasing clocks, a shared origin and an interior simultaneous sample.")
    labels = data["entities"]
    cases = data["scenarios"]
    names = [case["id"] for case in cases]
    if (len(labels) != 2 or len(cases) not in (2, 3)
            or not all(isinstance(v, str) and v.strip() for v in
                       [*labels, *names, data["unit"], data["time_unit"]])
            or len(set(labels)) != 2 or len(set(names)) != len(cases)):
        raise ValueError("Identify both objects, two or three joint alternatives and units.")

    def check(paths, clock):
        if len(paths) != 2:
            raise ValueError("Keep each pair together.")
        for path in paths:
            if len(path) != len(clock) or any(len(point) != 2 for point in path):
                raise ValueError("Provide planar coordinates at every common sample.")
            finite(value for point in path for value in point)
            if path[-1] == path[-2]:
                raise ValueError("Use a separate treatment for a stationary terminal object.")

    check(data["past"], past)
    origins = [track[-1] for track in data["past"]]
    marked = []
    for case in cases:
        check(case["paths"], times)
        if [p[0] for p in case["paths"]] != origins:
            raise ValueError("Both tracks must continue the same supplied histories in identity order.")
        marked.append([path[times.index(mark)] for path in case["paths"]])
    if all(pair == marked[0] for pair in marked):
        raise ValueError("No change at the chosen instant. Try another question.")
    return dict(data, marked=marked)


def aligned_traces(signals, count):
    if not isinstance(signals, dict) or len(signals) != count:
        raise ValueError(f"This placement needs {count} distinct traces.")
    lengths = set()
    for name, series in signals.items():
        if not isinstance(name, str) or len(name) != 1 or not name.isascii() or not name.isalnum():
            raise ValueError("Use distinct single-letter or digit keys at column width.")
        if not isinstance(series, list):
            raise ValueError("Each trace must be an ordered array.")
        finite(series)
        lengths.add(len(series))
    if len(lengths) != 1 or not 3 <= min(lengths) <= 32:
        raise ValueError("Provide 3 to 32 aligned samples per trace.")


def site_histories(data):
    signals, times, links = data["signals"], data["times"], data["links"]
    aligned_traces(signals, 5)
    increasing(times)
    if (len(times) != len(next(iter(signals.values())))
            or not isinstance(data["unit"], str) or not data["unit"].strip()):
        raise ValueError("A common increasing clock and time unit are required.")
    if len(links) != 4 or any(not isinstance(e, list) or len(e) != 2 for e in links):
        raise ValueError("Supply four directed pairs.")
    for hub in signals:
        left = [a for a, b in links if b == hub]
        right = [b for a, b in links if a == hub]
        if len(left) == len(right) == 2 and set(left + right) == set(signals) - {hub}:
            return dict(data, hub=hub, left=left, right=right)
    raise ValueError("This layout needs two incoming and two outgoing neighbors at one junction.")


def track_gains(data):
    tracks, weights = data["tracks"], data["weights"]
    aligned_traces(tracks, 3)
    if not isinstance(weights, list) or len(weights) != len(tracks):
        raise ValueError("Supply one coefficient row per track.")
    tracks = dict(sorted(tracks.items()))
    power = [sum(v*v for v in row) / len(row) for row in tracks.values()]
    finite(power)
    gains, output = {}, {}
    for (name, row), coeff in zip(tracks.items(), weights):
        if not isinstance(coeff, list) or len(coeff) != len(tracks):
            raise ValueError("Supply a square coefficient matrix.")
        finite(coeff)
        if not any(c for key, c in zip(tracks, coeff) if key != name):
            raise ValueError("Every gain must receive a complete row with cross-track influence.")
        z = sum(w*p for w, p in zip(coeff, power))
        finite([z])
        r = math.exp(-abs(z))
        gains[name] = (1 if z >= 0 else r) / (1 + r)
        output[name] = [v * gains[name] for v in row]
    return dict(data, power=power, gains=gains, output=output)


def bearing_gap(data):
    angle, lead, rays = data["separation_deg"], data["lead"], data["bearings_deg"]
    finite([angle, lead, *rays])
    if not 55 <= angle <= 85 or not 0 < lead < 1:
        raise ValueError("Use a resolved acute sector and a positive cosine lead.")
    mid = angle / 2
    ratio = lead / (2 * math.sin(math.radians(mid)))
    if ratio >= 1:
        raise ValueError("No interior handoff limits.")
    delta = math.degrees(math.asin(ratio))
    rays = sorted(rays)
    if (not 7 <= delta <= mid - 10 or not rays or rays[0] < 4 or rays[-1] > angle - 4
            or any(b - a < 5 for a, b in zip(rays, rays[1:]))
            or any(min(abs(v - cut) for cut in (mid-delta, mid, mid+delta)) < 2 for v in rays)):
        raise ValueError("Widen or rescale the sector to separate samples from each decision ray.")
    lost = [v for v in rays if abs(v - mid) < delta]
    if not lost or len(lost) == len(rays):
        raise ValueError("Show both retained and lost eligibility.")
    return dict(**data, bounds=[mid - delta, mid + delta], lost=lost)


def tile_support(data):
    sizes, bands, target = data["sides"], data["channels"], data["target"]
    if (len(sizes) != 4 or len(bands) != 4 or len(target) != 2
            or any(type(x) is not int for x in [*sizes, *bands, *target, data["kernel"], data["stride"]])
            or data["kernel"] != 2 or data["stride"] != 2
            or not 2 <= sizes[-1] <= 6 or not 1 <= bands[0] < bands[-1] <= 999
            or any(a != 2*b for a, b in zip(sizes, sizes[1:]))
            or any(a >= b for a, b in zip(bands, bands[1:]))
            or not all(0 <= x < sizes[-1] for x in target)):
        raise ValueError("Require three disjoint 2 by 2 reductions, growing channels and a valid output site.")
    r, c = target
    footprint = [[r*s, (r+1)*s, c*s, (c+1)*s] for s in (8, 4, 2, 1)]
    return dict(**data, half_open_boxes=footprint)


def distinct_names(items, limit):
    labels = [item['name'] for item in items]
    if (any(not isinstance(label, str) or not label.strip() or len(label) > limit for label in labels)
            or len(set(labels)) != len(labels)):
        raise ValueError("Use distinct short identities.")


def site_offsets(data):
    sites, cases = data['sites'], data['alternatives']
    if not 3 <= len(sites) <= 12 or len(cases) != 2:
        raise ValueError("Compare two alternatives for 3 to 12 paired sites.")
    distinct_names(cases, 14)
    for points in [sites, *(case['offsets'] for case in cases)]:
        if len(points) != len(sites) or any(len(p) != 2 for p in points):
            raise ValueError("Every site needs one planar offset in each alternative.")
        finite([v for point in points for v in point])
    if len({tuple(p) for p in sites}) != len(sites):
        raise ValueError("Supply distinct reference positions.")
    results = []
    for case in cases:
        ends = [[x+u, y+v] for (x, y), (u, v) in zip(sites, case['offsets'])]
        finite([v for point in ends for v in point])
        if len({tuple(p) for p in ends}) != len(sites):
            raise ValueError("Coincident destinations need a separate multiplicity encoding.")
        results.append(dict(name=case['name'], ends=ends))
    return dict(sites=sites, alternatives=results)


def pooled_support(data):
    axes, shape, groups = data['axes'], data['shape'], data['groups']
    if (len(shape) != 3 or any(type(v) is not int or not 2 <= v <= 8 for v in shape)
            or len(axes) != 3 or len(groups) != 3):
        raise ValueError("Use three complete axes of 2–8 values and three comparison groups.")
    distinct_names([dict(name=a) for a in axes], 6)
    distinct_names(groups, 16)
    selected = []
    for group in groups:
        a, b = group['extent']
        if type(a) is not int or type(b) is not int or not (1 <= a <= shape[0] and 1 <= b <= shape[1]):
            raise ValueError("A corner pool must be nonempty and fit both axes.")
        selected.append(dict(name=group['name'], extent=[a, b], count=a*b*shape[2]))
    return dict(axes=axes, shape=shape, groups=selected)


def signature_sources(data):
    classes, query, matrix = data["classes"], data["query"], data["calibration"]
    if (len(classes) != 3 or len(matrix) != 2 or data["metric"] != "euclidean"
            or data["bands"] != ["Red", "NIR"] or data["unit"] != "%"):
        raise ValueError("Supply three soil types, a two-band calibration and a common percentage scale.")
    distinct_names(classes, 1)
    if not all(c["name"].isascii() and c["name"].isalpha() for c in classes):
        raise ValueError("Use one letter per soil type.")
    points = [query, *matrix, *(c["descriptor"] for c in classes)]
    for c in classes:
        if len(c["replicates"]) < 2:
            raise ValueError("Each type needs repeated field readings.")
        points.extend(c["replicates"])
    for point in points:
        if len(point) != 2:
            raise ValueError("Each reading, descriptor and calibration row must have two entries.")
        finite(point)
    means = [[sum(axis)/len(axis) for axis in zip(*c["replicates"])] for c in classes]
    mapped = [[sum(a*b for a, b in zip(row, c["descriptor"])) for row in matrix] for c in classes]
    readings = [query, *mapped, *(p for c in classes for p in c["replicates"])]
    if any(not 0 <= v <= 100 for p in readings for v in p):
        raise ValueError("Reflectance must be in [0, 100] percent.")
    comparisons = []
    for reps in (means, mapped):
        distances = [math.dist(query, p) for p in reps]
        first, second, _ = sorted(distances)
        if not first or math.isclose(first, second) or len(set(map(tuple, reps))) < 3:
            raise ValueError("Ties and coincident markers require a different encoding.")
        winner = classes[distances.index(first)]["name"]
        comparisons.append(dict(representatives=reps, distances=distances, winner=winner))
    return dict(data, comparisons=comparisons)


def check_spot(spot, width, height):
    x, y, sigma, peak = spot
    finite(spot)
    if not (0 <= x < width and 0 <= y < height and sigma > 0 and peak > 0):
        raise ValueError("Supply an interior spot with positive width and peak.")


def gaussian(x, y, spot):
    cx, cy, sigma, peak = spot
    return peak * math.exp(-.5 * (math.hypot(x-cx, y-cy)/sigma)**2)


def detector_field(data):
    n = data["side"]
    return [[sum(gaussian(x, y, spot) for spot in data["spots"]) for x in range(n)] for y in range(n)]


def detector_read(data):
    n, spots = data["side"], data["spots"]
    dx, dy = data["offset"]
    x, y = data["target"]
    if (any(type(v) is not int for v in (n, dx, dy, x, y)) or not 5 <= n <= 64
            or data["sampling"] != "integer" or data["outside"] != "masked"
            or not (dx or dy) or len(spots) != 2):
        raise ValueError("Supply two spots and a nonzero integer translation with masked boundaries.")
    for spot in spots:
        check_spot(spot, n, n)
    source = [x-dx, y-dy]
    if not all(0 <= i < n for i in [x, y, *source]):
        raise ValueError("The selected target and its inverse read must both be in bounds.")
    field = detector_field(data)
    peak = max(map(max, field))
    finite([peak])
    if not peak:
        raise ValueError("No measurable intensity on the grid.")
    return dict(data, source=source, value=field[y-dy][x-dx], peak=peak)


def pressure_field(data, spot):
    """Common 1 mm cells. Mask the holes at integration and at drawing time."""
    w, h = data["plate_mm"]
    return [[gaussian(x+.5, y+.5, spot) for x in range(w)] for y in range(h)]


def material_means(data):
    w, h = data["plate_mm"]
    loads, holes = data["loads"], data["holes_mm"]
    lo, hi = data["scale"]
    limit = data["threshold"]
    finite([lo, hi, limit])
    if (any(type(v) is not int or not 10 <= v <= 240 for v in (w, h))
            or not holes or len(loads) != 2 or data["summary"] != "material_mean"
            or data["unit"] != "kPa" or not 0 == lo < limit < hi):
        raise ValueError("Use a perforated plate, two loads and one material mean threshold in kPa.")
    distinct_names(loads, 16)
    for i, (x, y, r) in enumerate(holes):
        finite([x, y, r])
        if (not 0 < r < min(x, y, w-x, h-y)
                or any(math.hypot(x-u, y-v) <= r+s for u, v, s in holes[:i])):
            raise ValueError("Holes must be disjoint and inside the plate.")
    results = []
    material = [(x, y) for y in range(h) for x in range(w)
                if all(math.hypot(x+.5-u, y+.5-v) > r for u, v, r in holes)]
    if not material:
        raise ValueError("No material remains at this sampling resolution.")
    for case in loads:
        check_spot(case["spot"], w, h)
        if case["spot"][3] > hi:
            raise ValueError("A response exceeds the shared scale.")
        field = pressure_field(data, case["spot"])
        values = [field[y][x] for x, y in material]
        mean = math.fsum(values)/len(values)
        if (round(mean, 1) > float(f"{limit:g}")) != (mean > limit):
            raise ValueError("The alarm comparison needs more display precision.")
        results.append(dict(case, mean=mean, peak=max(values), alarm=mean > limit))
    return dict(data, loads=results, area_mm2=len(material))


def reference_matches(data):
    """Compare individual unit vectors first, then average only along the survey."""
    refs, observations = data["references"], data["observations"]
    sizes = data["block_sizes"]
    if (data["axis"] != "observations" or data["stride"] != "block"
            or data["units"] != "index" or type(data["step"]) is not int or data["step"] != 1):
        raise ValueError("Keep all references and group consecutive samples without overlap.")
    if (not isinstance(sizes, list) or len(sizes) != 3 or not 3 <= len(refs) <= 10
            or not 6 <= len(observations) <= 32 or any(
                type(s) is not int or s < 1 or len(observations) % s for s in sizes)
            or sizes[0] != 1 or sizes != sorted(set(sizes))):
        raise ValueError("Use three increasing block sizes starting at one and no partial blocks.")

    def unit(v):
        finite(v)
        if len(v) != len(refs[0]) or any(x < 0 for x in v) or not any(v):
            raise ValueError("Use aligned nonnegative spectra with nonzero norm.")
        scaled = [x / max(v) for x in v]
        length = math.hypot(*scaled)
        return [x / length for x in scaled]

    targets = [unit(v) for v in observations]
    scores = [[math.fsum(x * y for x, y in zip(r, t)) for t in targets] for r in map(unit, refs)]
    levels = [[[math.fsum(row[j:j+s]) / s for j in range(0, len(row), s)]
               for row in scores] for s in sizes]
    return dict(block_sizes=sizes, levels=levels)


def matched_loss(data):
    times, target, estimates = data["time"], data["target"], data["estimates"]
    if not 5 <= len(times) == len(target) <= 200 or len(estimates) != 3:
        raise ValueError("Compare three complete paths against one measured time series.")
    finite([*times, *target])
    if any(b <= a for a, b in zip(times, times[1:])) or min(target) == max(target):
        raise ValueError("Use distinct increasing times and a varying reference.")
    distinct_names(estimates, 8)
    for label in (data["unit"], data["time_unit"]):
        if not isinstance(label, str) or not 0 < len(label.strip()) <= 6:
            raise ValueError("Specify compact measurement and time units.")
    losses = []
    for estimate in estimates:
        y = estimate["values"]
        if len(y) != len(times):
            raise ValueError("Do not fill a missing observation.")
        finite(y)
        losses.append(math.fsum((a-b)**2 for a, b in zip(y, target)) / len(times))
    finite(losses)
    if (losses[0] <= 0 or not all(math.isclose(v, losses[0], rel_tol=1e-6) for v in losses)
            or len({tuple(e["values"]) for e in estimates}) != len(estimates)):
        raise ValueError("Use distinct trajectories with equal nonzero sample MSE.")
    return dict(data, mse=losses)


def peak_route(data):
    values, filters, weights = data["signal"], data["filters"], data["weights"]
    finite([*values, *weights, data["threshold"]])
    if not (8 <= len(values) <= 40 and len(filters) == len(weights) == 2
            and data["pool"] == "per_filter"):
        raise ValueError("Require two independent maxima on one 8 to 40 sample record.")
    distinct_names(filters, 8)
    readouts = []
    for f in filters:
        kernel = f["kernel"]
        finite(kernel)
        if not 2 <= len(kernel) <= 6:
            raise ValueError("Use short kernels on full, unpadded windows.")
        response = [max(0., math.fsum(v*w for v, w in zip(values[i:], kernel)))
                    for i in range(len(values)-len(kernel)+1)]
        finite(response)
        peak = max(response)
        if not peak or sum(math.isclose(peak, v) for v in response) != 1:
            raise ValueError("Do not single out a tied or absent maximum.")
        start = response.index(peak)
        readouts.append(dict(response=response, start=start, end=start+len(kernel)-1, peak=peak))
    if max(r["start"] for r in readouts) <= min(r["end"] for r in readouts):
        raise ValueError("Use separate annotation for overlapping winning windows.")
    score = math.fsum(r["peak"] * w for r, w in zip(readouts, weights))
    finite([score])
    return dict(data, readouts=readouts, score=score, flag=score > data["threshold"])


def independent_fields(data):
    import numpy as np
    grid = data["field"]
    h, w = len(grid), len(grid[0])
    if not (4 <= h <= 64 and 12 <= w <= 200 and all(len(row) == w for row in grid)):
        raise ValueError("Supply a rectangular scan with one physical extent.")
    lo, hi = data["span"]
    x, y = zip(*data["knots"], strict=True)
    finite([v for row in grid for v in row] + [*x, *y, data["fill"]])
    if (data["source"] != "original" or type(lo) is not int or type(hi) is not int
            or not 0 <= lo < hi <= w or x == y or not x[0] == y[0] == 0
            or not x[-1] == y[-1] == w-1 or any(b <= a for z in (x, y) for a, b in zip(z, z[1:]))):
        raise ValueError("Each intervention needs the same base, a monotone read and a bounded mask.")
    ix = np.arange(w)
    read = np.interp(ix, x, y)
    warped = [np.interp(read, ix, row).tolist() for row in grid]
    masked = [row[:lo] + [data["fill"]]*(hi-lo) + row[hi:] for row in grid]
    if warped == grid or masked == grid or warped == masked:
        raise ValueError("An invisible perturbation needs another example.")
    return dict(data, warped=warped, masked=masked)


def bind(task, candidates):
    """Return a compatible placed view or abstain. Do not alter eligibility or scores."""
    spec = task["presentation"]
    if (task["evidence"] != "synthetic" or spec["placement"] != "single"
            or "vector" not in spec["materials"]):
        return None
    ids = {c["id"] for c in candidates}
    observations = set(spec.get("observables", []))
    routed = (task["relation"] == "dependence" and task["role"] == "explain_mechanism"
              and "typed-flow" in ids and {"edge_types", "id_map", "values"} <= set(task["inputs"]))
    transform = (task["relation"] == "transformation" and task["role"] == "explain_mechanism"
                 and "operator-map" in ids and "values" in task["inputs"])
    field = transform and "field" in spec["materials"]
    aligned = (task["position"] == "introduction" and task["relation"] == "contrast"
               and task["role"] == "compare_alternatives" and "time-alignment" in ids
               and {"shared_frame", "values"} <= set(task["inputs"]))
    if aligned and "equal_mse" in observations:
        key, via, compute = "matched-loss", "time-alignment", matched_loss
        needed = {"common_clock", "reference_path", "paired_paths", "equal_mse"}
        parts, devices = ["trajectory"], ["linked-event"]
    elif transform and task["position"] == "method" and "per_filter_max" in observations:
        key, via, compute = "peak-route", "operator-map", peak_route
        needed = {"ordered_samples", "valid_windows", "per_filter_max", "linear_threshold"}
        parts, devices = ["trajectory", "operation", "edges"], ["mapping"]
    elif field and task["position"] == "method" and "monotone_read" in observations:
        key, via, compute = "field-interventions", "operator-map", independent_fields
        needed = {"base_field", "monotone_read", "masked_span", "independent_inputs"}
        parts, devices = ["field", "mask"], ["field-probe"]
    elif transform and task["position"] == "introduction" and "library_descriptors" in observations:
        key, via, compute = "two-origins", "operator-map", signature_sources
        needed = {"replicate_signatures", "library_descriptors", "common_units", "euclidean_distance"}
        parts, devices = ["node", "edges"], ["mapping"]
    elif field and task["position"] == "method" and "target_block_means" in observations:
        key, via, compute = "fixed-references", "operator-map", reference_matches
        needed = {"reference_vectors", "ordered_samples", "cosine_similarity", "target_block_means"}
        parts, devices = ["matrix"], ["mapping"]
    elif field and task["position"] == "method" and "inverse_read" in observations:
        key, via, compute = "inverse-address", "operator-map", detector_read
        needed = {"detector_samples", "forward_offset", "output_pixel", "inverse_read"}
        parts, devices = ["field", "edges"], ["mapping", "field-probe"]
    elif field and task["position"] == "analysis" and "area_mean" in observations:
        key, via, compute = "registered-fields", "operator-map", material_means
        needed = {"common_mask", "response_profiles", "shared_scale", "area_mean", "threshold"}
        parts, devices = ["field", "mask"], ["field-probe", "term"]
    elif transform and task["position"] == "introduction" and "alternative_offsets" in observations:
        key, via, compute = "site-offsets", "operator-map", site_offsets
        needed = {"matched_sites", "common_units", "alternative_offsets"}
        parts, devices = ["node", "edges"], ["mapping"]
    elif transform and task["position"] == "method" and "pool_membership" in observations:
        key, via, compute = "pooled-support", "operator-map", pooled_support
        needed = {"complete_crossing", "shared_replicates", "pool_membership"}
        parts, devices = ["matrix"], ["mapping"]
    elif transform and task["position"] == "introduction" and "cosine_advantage" in observations:
        key, via, compute = "bearing-gap", "operator-map", bearing_gap
        needed = {"unit_directions", "fixed_bearings", "cosine_advantage"}
        parts, devices = ["feature-vector", "node"], ["mapping"]
    elif transform and task["position"] == "method" and "disjoint_support" in observations:
        key, via, compute = "tile-support", "operator-map", tile_support
        needed = {"square_extents", "channel_counts", "disjoint_support", "target_site"}
        parts, devices = ["matrix", "edges"], ["mapping"]
    elif routed and task["position"] == "introduction" and "local_histories" in observations:
        key, via, compute = "site-histories", "typed-flow", site_histories
        needed = {"directed_links", "local_histories", "common_clock"}
        parts, devices = ["node", "trajectory", "edges"], ["branch-expansion"]
    elif routed and task["position"] == "method" and "joint_gains" in observations:
        key, via, compute = "track-gains", "typed-flow", track_gains
        needed = {"local_waveforms", "mean_square", "joint_gains", "same_track_product"}
        parts, devices = ["operation", "trajectory", "edges"], ["branch-expansion"]
    elif (task["position"] == "introduction" and task["relation"] == "contrast"
            and task["role"] == "compare_alternatives" and "time-alignment" in ids
            and {"values", "shared_frame"} <= set(task["inputs"]) and "joint_continuations" in observations):
        if observations & {"future_truth", "known_samples", "pointwise_spread"}:
            raise ValueError("Keep observed targets and marginal uncertainty separate from joint alternatives.")
        key, via, compute = "joint-futures", "time-alignment", joint_futures
        needed = {"observed_prefix", "common_origin", "joint_continuations", "synchronized_positions"}
        parts, devices = ["trajectory", "node"], ["linked-event"]
    elif (task["position"] == "introduction" and task["relation"] == "contrast"
            and task["role"] == "compare_alternatives" and "time-alignment" in ids
            and "values" in task["inputs"] and "known_samples" in observations):
        if "common_origin" in observations:
            raise ValueError("Separate reconstruction at known sites from future forecast evaluation.")
        key, via, compute = "known-sites", "time-alignment", known_sites
        needed = {"known_samples", "paired_paths", "pointwise_spread"}
        parts, devices = ["trajectory", "interval"], ["linked-event"]
    elif (task["position"] == "method" and task["relation"] == "dependence"
          and task["role"] == "explain_mechanism" and "typed-flow" in ids
          and {"edge_types", "id_map"} <= set(task["inputs"]) and "group_means" in observations):
        if observations & {"group_mixture", "local_pair", "approximate_posterior"}:
            raise ValueError("Separate deterministic group reduction from stochastic generation.")
        key, via, compute = "group-update", "typed-flow", group_update
        needed = {"group_membership", "group_means", "self_term", "post_sum_floor"}
        parts, devices = ["node", "operation", "edges"], ["branch-expansion"]
    elif (task["position"] == "introduction" and task["relation"] == "contrast"
            and task["role"] == "compare_alternatives" and "time-alignment" in ids
            and "values" in task["inputs"] and "common_origin" in observations):
        key, via, compute = "shared-origin", "time-alignment", shared_origin
        needed = {"observed_prefix", "common_origin", "future_truth", "paired_paths"}
        parts, devices = ["trajectory", "event-train"], ["linked-event"]
    elif (task["position"] == "method" and task["relation"] == "transformation"
          and task["role"] == "explain_mechanism" and "operator-map" in ids
          and "field" in spec["materials"] and "values" in task["inputs"] and "ordered_vectors" in observations):
        key, via, compute = "ordered-pairs", "operator-map", ordered_pairs
        needed = {"ordered_vectors", "common_frame", "inner_product", "signed_area"}
        parts, devices = ["feature-vector", "matrix"], ["mapping", "field-probe"]
    elif (task["position"] == "introduction" and task["relation"] == "transformation"
            and "operator-map" in ids and "values" in task["inputs"]
            and "marginal_quantiles" in observations):
        key, via, compute = "linked-quantiles", "operator-map", quantile_map
        needed = {"input_levels", "marginal_quantiles", "increasing_link"}
        parts, devices = ["quantiles", "interval"], ["slice-registration"]
    elif (task["position"] == "method" and task["relation"] == "dependence"
          and task["role"] == "explain_mechanism" and "typed-flow" in ids
          and "id_map" in task["inputs"] and "group_mixture" in observations):
        if observations & {"approximate_posterior", "local_pair"}:
            raise ValueError("Separate nested generation from the single-pair inference view.")
        key, via, compute = "nested-draws", "typed-flow", nested_draws
        needed = {"group_mixture", "independent_events", "shared_emission", "observed_outcome"}
        parts, devices = ["latent", "node", "edges"], ["branch-expansion"]
    elif (task["position"] == "method" and task["relation"] == "dependence"
          and "typed-flow" in ids and "id_map" in task["inputs"]
          and observations & {"local_pair", "approximate_posterior"}):
        key, via, compute = "shared-latent", "typed-flow", local_pair
        needed = {"local_pair", "generative_factors", "approximate_posterior", "shared_parameters"}
        parts, devices = ["latent", "node", "edges"], ["branch-expansion"]
    elif (task["position"] == "analysis" and task["relation"] == "contrast"
          and "time-alignment" in ids and "metric-profile" in ids
          and "independent_choices" in observations):
        key, via, compute = "decision-window", "time-alignment", selected_interval
        needed = {"evaluation_grid", "paired_metrics", "independent_choices"}
        parts, devices = ["trajectory", "event-train"], ["linked-event"]
    elif (task["position"] == "introduction" and task["relation"] == "state_change"
            and task["role"] == "compare_alternatives" and "time-alignment" in ids
            and {"event", "state"} <= set(task["objects"]) and "values" in task["inputs"]):
        key, via, compute = "event-clock", "time-alignment", clock
        needed = {"report_times", "pre_report", "post_report", "between_report_states"}
        parts, devices = ["trajectory", "event-train"], ["event-alignment", "states"]
    elif (task["position"] == "method" and task["relation"] == "dependence"
          and task["role"] == "explain_mechanism" and "typed-flow" in ids
          and "representation" in task["objects"] and "id_map" in task["inputs"]
          and observations & {"channel_identity", "gain_from_pilot", "offset_from_pilot"}):
        key, via, compute = "reverse-coupling", "typed-flow", coupling
        needed = {"channel_identity", "gain_from_pilot", "offset_from_pilot", "operation_order"}
        parts, devices = ["operation", "edges"], ["branch-expansion"]
    else:
        return None
    if key in {"two-origins", "inverse-address", "registered-fields", "site-offsets", "pooled-support",
               "bearing-gap", "tile-support", "site-histories", "track-gains",
               "fixed-references", "matched-loss", "peak-route", "field-interventions"} and observations - needed:
        raise ValueError("Separate additional operations or inferred links from this illustration.")
    missing = needed - observations
    if missing:
        raise ValueError("Missing observables: " + ", ".join(sorted(missing)))
    try:
        bound = compute(spec["samples"])
    except (KeyError, TypeError, OverflowError, IndexError) as error:
        raise ValueError(f"Incomplete or invalid samples ({error}).") from error
    index = load("relationships")
    example, decision = index["examples"][key], index["decisions"][key]
    return dict(view=key, version=key + "@1", via=via, binding=bound,
                expand=decision["problem"], loss=decision["breaks"], checks=[decision["requires"]],
                example=example["image"], references=[example["reference"]],
                layers=dict(L1=["academic"], L2=parts, L3=devices, L4=[via]))
