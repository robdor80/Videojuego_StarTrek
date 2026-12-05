"""Resolve garment-fit regions in a skeletal coordinate frame."""

from math import isfinite


def linear_span(anchors, names):
    first, second = (anchors[name] for name in names)
    low, high = first[2], second[2]
    if not isfinite(low) or not isfinite(high) or high <= low:
        raise ValueError(f"Tramo anatómico inválido: {names}.")
    return low, high - low


def resolve_regions(anchors, entries):
    result = []
    clavicle_pair = (anchors["upperarm_l"], anchors["upperarm_r"])
    half_span = abs(clavicle_pair[0][0] - clavicle_pair[1][0]) / 2
    if not isfinite(half_span) or half_span <= 0:
        raise ValueError("El rig debe tener brazos izquierdo y derecho en pose de referencia.")
    for entry in entries:
        base, length = linear_span(anchors, entry["span"])
        start, end = entry["height_fraction"]
        if not (isfinite(start) and isfinite(end) and start < end):
            raise ValueError(f"Tramo regional inválido: {entry}.")
        item = {
            "height_m": [base + start * length, base + end * length],
            "blend_m": entry.get("blend_fraction", 0.15) * length,
        }
        for key in ("min_abs_x", "max_abs_x"):
            if key + "_fraction" in entry:
                item[key + "_m"] = half_span * entry[key + "_fraction"]
        for key in ("scale_xy", "clearance_mm"):
            if key in entry:
                item[key] = entry[key]
        result.append(item)
    return result


def resolve_fit(settings, source_anchors, target_anchors):
    profile = settings.get("anatomical_profile")
    if profile is None:
        return settings
    entries = profile["regions"]
    result = dict(settings)
    result["regions"] = list(settings.get("regions", ())) + resolve_regions(source_anchors, entries)
    result["clearance_bands"] = resolve_regions(target_anchors, entries)
    return result
