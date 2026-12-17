"""Compile the reviewed F06-B QA request into typed, private Core bootstrap data."""
from __future__ import annotations

import copy
import json
import math
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "desarrollo/tools/generation"))
import f06_b_world_reference as reference


def request_with_experimental_ship():
    request = reference.load(ROOT / "desarrollo/validation/fixtures/f06_b/world_request_v1.json")
    need = copy.deepcopy(request["needs"][0])
    need.update(need_id="qa:need:experimental", cause_ref="qa:cause:experimental",
                mode="experimental", operator="qa_unknown", role="survey",
                cargo_orders=[], refits=[], transponder_mode="silent")
    request["needs"].append(need)
    request["causes"].append(dict(cause_ref=need["cause_ref"], kind="experimental_test",
                                  need_id=need["need_id"], authority_ref="qa:authoring:experimental"))
    return request


def leaves(value, path=()):
    if isinstance(value, dict) and value:
        for key, child in sorted(value.items()):
            yield from leaves(child, (*path, key))
    elif isinstance(value, list) and value:
        for index, child in enumerate(value):
            yield from leaves(child, (*path, str(index)))
    else:
        yield ".".join(path), value


def graph(world, catalog, events):
    nodes = {}

    def add(kind, key, data, parent=None, refs=(), count=0, population=None):
        if key in nodes:
            raise ValueError(f"duplicate identity: {key}")
        nodes[key] = (kind, parent, refs, count, population, dict(leaves({**data, "identity_key":key})))

    root = "b11:qa:v1"
    system = world["system"]["system"]
    system_id = system["system_id"]
    add("root", root, {k: world[k] for k in ("schema_version", "epoch", "status", "catalog_sha256",
                                             "generation_request_sha256", "spatial_frame")})
    add("system", system_id, {**system, "generator":world["system"]["generator"]}, root)
    for body in world["system"]["entities"]:
        data = {k:v for k,v in body.items() if k not in ("entity_id", "parent_entity_id", "entity_type")}
        data["ground_truth"]["properties"].pop("parent_entity_id", None)
        add(body["entity_type"], body["entity_id"], data, body["parent_entity_id"] or system_id)
    for location, position in world["locations"].items():
        add("location", location, {"position_m":position}, system_id)

    for tech, definition in sorted(catalog["technologies"].items()):
        add("technology", tech, definition, root)
    for cause, data in sorted(world["causes"].items()):
        add("cause", cause, {k:v for k,v in data.items() if k != "cause_ref"}, root,
            refs=[("mission", data["need_id"])])
    initial = {(row["location_id"],row["commodity"]):row["mass_kg"] for row in world["initial_stock"]}
    for row in world["remaining_stock"]:
        place, commodity = row["location_id"], row["commodity"]
        add("stock", f"{place}:{commodity}", {"commodity":commodity, "mass_kg":row["mass_kg"],
            "initial_mass_kg":initial[place,commodity]}, place)

    for ship in world["ships"]:
        sid, did, mission = ship["ship_id"], ship["design_id"], ship["mission"]
        if did not in nodes:
            add("design", did, {"geometry":ship["geometry"], **ship["physical_design"]}, root)
        data = {k:ship[k] for k in ("identity", "registry_status", "operator", "design_key", "energy")}
        data["registration"] = data.pop("identity")
        data["baseline"] = {k:v for k,v in ship["reference_baseline"].items() if k != "population"}
        add("ship", sid, data, system_id, [("design",did), ("mission",mission["need_id"])],
            count=len(ship["people"]))
        mid = mission["need_id"]
        add("mission", mid, {"purpose":mission["purpose"]}, sid,
            [("origin",mission["origin"]), ("destination",mission["destination"]),
             ("cause",mission["cause_ref"])])
        for node in mission["route"]:
            add("waypoint", f"{mid}:{node['tick']}", {"tick":node["tick"]}, mid,
                [("location",node["location_id"])])
        for room in ship["compartments"]:
            add("compartment", room["id"], {k:v for k,v in room.items() if k not in ("id","adjacent_ids")},
                sid, [("adjacent", other) for other in room["adjacent_ids"]])
        for person in ship["people"]:
            add("person", person["person_id"],
                {k:v for k,v in person.items() if k not in ("person_id","compartment_id")},
                person["compartment_id"], population=sid)
        for module in ship["modules"]:
            refs = [("technology",module["technology_id"])]
            refs.extend(("cause", cause) for cause in module["modification_refs"])
            add("module", module["module_id"], {k:v for k,v in module.items() if k not in
                ("module_id", "compartment_id", "technology_id", "modification_refs")},
                module["compartment_id"], refs)
        for lot in ship["cargo"]:
            source = f"{lot['source_location']}:{lot['commodity']}"
            add("cargo", lot["cargo_id"], {k:lot[k] for k in ("order_id","mass_kg")},
                lot["compartment_id"], [("stock",source), ("destination",lot["destination"])])

    for event in events:
        refs = [("cause",event["cause_ref"])]
        if "target_id" in event:
            refs.append(("target",event["target_id"]))
        add("event", event["event_id"], {k:event[k] for k in ("tick","kind")}, event["ship_id"], refs)
    return nodes


def typed(path, value):
    if value is None:
        if path.endswith(("declared_registry","asset_id",".ammo",".source")):
            return "absent", None
        if path.endswith(("pressure_bar","temperature_k","greenhouse_delta_k","partial_bar")):
            return "unknown", None  # Refined below where the domain declares no surface.
        return "absent", None
    if isinstance(value, bool):
        return "boolean", int(value)
    if isinstance(value, int):
        if not -(1 << 63) <= value < (1 << 63):
            raise ValueError(path)
        return "integer", value % (1 << 64)
    if isinstance(value, float) and math.isfinite(value):
        return "real", int.from_bytes(struct.pack(">d", value), "big")
    if isinstance(value, str):
        return "text", value
    if value == [] or value == {}:
        return ("empty_list" if value == [] else "empty_object"), None
    raise ValueError(f"unsupported field {path}")


def render():
    request = request_with_experimental_ship()
    catalog = reference.load(reference.CATALOG)
    initial = reference.generate(request, catalog)
    ticks = sorted({e["tick"] for e in initial["planned_actions"]} |
                   {point["tick"] for s in initial["ships"] for point in s["mission"]["route"]})
    final = reference.evolve(initial, ticks[-1], catalog)
    if not reference.verify_candidate(request, final, catalog):
        raise ValueError("invalid final fixture")
    events = final["events"]

    def properties(world):
        nodes = graph(copy.deepcopy(world), catalog, events)
        happened = {e["event_id"] for e in world["events"]}
        for key, (kind, _, _, _, _, values) in nodes.items():
            if kind == "event":
                values["occurred"] = key in happened
        return nodes

    nodes = properties(initial)
    current = nodes
    changes = []
    checkpoints = []
    for tick in sorted(set(ticks) | {1, 299, 319, 541}):
        world = reference.evolve(initial, tick, catalog)
        before, current = current, properties(world)
        for key, record in current.items():
            old, new = before[key][-1], record[-1]
            if old.keys() != new.keys() or before[key][:-1] != record[:-1]:
                raise ValueError("unsupported scripted structural mutation")
            for path in sorted(new):
                if old[path] != new[path]:
                    changes.append((tick, key, path, new[path]))
        for ship in world["ships"]:
            checkpoints.append((tick, ship["ship_id"], ship["position_m"], ship["velocity"]))

    indices = {key:i for i,key in enumerate(nodes)}
    fields = sorted({path for *_, values in nodes.values() for path in values})
    field_index = {field:i for i,field in enumerate(fields)}
    links = sorted({label for _,_,refs,*_ in nodes.values() for label,_ in refs})
    strings = sorted({v for *_,values in nodes.values() for v in values.values() if isinstance(v,str)} |
                     {v for _,_,_,v in changes if isinstance(v,str)})
    texts = {s:i for i,s in enumerate(strings)}
    if len(fields) >= 2048 or len(nodes) >= 32768:
        raise ValueError("Core fixture vocabulary exceeded")

    def value(path, v, kind, fields):
        t, bits = typed(path, v)
        if t == "unknown" and kind == "planet" and fields.get(
                "ground_truth.properties.atmosphere.has_solid_surface") is False:
            t = "absent"
        if t == "text":
            bits = texts[bits]
        return f"{field_index[path]}, ValueKind::{t}, {0 if bits is None else bits}ULL"

    # Stamp covers the layout as well as the input fixture and scripted transitions.
    stamp = reference.digest([1, list(nodes.items()), changes, fields, links, strings])
    files = ['// Generated from the reviewed QA inputs. Private to the native B11 test.',
             'namespace f06_data {', f'constexpr std::string_view fingerprint = "{stamp}";',
             f'constexpr std::string_view oracle = "{reference.digest(final)}";']

    def array(declaration, rows):
        files.extend([f"constexpr {declaration}[] = {{", *(f"    {row}," for row in rows), "};"])

    array("std::string_view strings", (json.dumps(s, ensure_ascii=True) for s in strings))
    array("std::string_view fields", (json.dumps(s) for s in fields))
    array("std::string_view links", (json.dumps(s) for s in links))
    records, values, edges = [], [], []
    for kind, parent, refs, count, population, data in nodes.values():
        start, first = len(values), len(edges)
        values.extend("{" + value(path,v,kind,data) + "}" for path,v in sorted(data.items()))
        edges.extend(f"{{{links.index(label)}, {indices[target]}}}" for label,target in refs)
        records.append(f'{{"b11_{kind}", {indices.get(parent,-1)}, {indices.get(population,-1)}, '
                       f'{count}, {start}, {len(values)}, {first}, {len(edges)}}}')
    array("Property properties", values)
    array("Link relations", edges)
    array("Record records", records)
    array("Change changes", (f"{{{tick}, {indices[key]}, {{{value(path,v,nodes[key][0],nodes[key][-1])}}}}}"
                             for tick,key,path,v in changes))

    def xyz(items):
        return "{" + ", ".join(map(str,items)) + "}"

    array("Checkpoint checkpoints", (
        f"{{{tick}, {indices[sid]}, {xyz(pos)}, {xyz(vel['delta_m'])}, {vel['interval_s']}}}"
        for tick,sid,pos,vel in checkpoints))
    files.append("} // namespace f06_data\n")
    return "\n".join(files)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(render().encode("ascii"))
