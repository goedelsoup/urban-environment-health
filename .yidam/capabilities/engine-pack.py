"""engine-pack: the corpus's models, parameters, effects and fixtures, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`. The generator is traffic-design's,
  carried over; only the unit table, the fidelity table and the source-term reason are local.
- Effects, scenarios and fixtures are curated below. The corpus holds them as prose, not as
  typed properties, so each entry quotes the text it rests on.
Every source the pack records, generated or curated, is checked as city-engine's check-spans
checks it: the span appears verbatim in the node file, a text carrying the tier's tag lies
within 600 bytes of it, and no span carries [open]. A curated entry that fails stops the run; a
generated parameter that fails is omitted and listed.

The method is in .yidam/decisions/engine-pack.yml.
"""

import json
import os
import re

CORPUS = ".yidam/corpus/"
REACH = 600  # city-engine crates/pack/src/spans.rs TIER_SPAN_REACH, bytes

# Corpus unit → schema unit. Each pair is one unit spelt two ways; none is a conversion. A unit
# not here (µg/m3, %, years, minutes/week, dB, °C) has no engine unit, and its parameter is
# omitted rather than converted or passed through.
UNITS = {
    "m": "m",
    "s": "s",
    "m/s": "m/s",
    "km/h": "km/h",
    "km/hour": "km/h",
    "m/s²": "m/s^2",
    "dimensionless": "1",
}

# model_family → the levels the model serves. A health impact assessment multiplies a relative
# risk, a baseline rate and a population over a city and a year: an analytical calculation on
# citywide aggregates, with no network loading and no agents.
FIDELITY = {
    "health-impact-assessment": ["macro"],
}

# Parameter names fixed by the engine's bindings. None yet: city-engine binds no model of this
# corpus, so every parameter is named from its file stem.
NAMES = {}

# ── curated ───────────────────────────────────────────────────────────────────

HEAT = "model/who-heat.yml"
WALKING = "exposure-pathway/walking-mortality-benefit.yml"
PM25 = "exposure-pathway/traffic-pm25-mortality.yml"
NOISE = "exposure-pathway/road-noise-ischaemic-heart-disease.yml"
HEAT_ISLAND = "exposure-pathway/urban-heat-mortality.yml"


def src(node, span, tier_span=None, note=None):
    s = {"node": node, "span": span}
    if tier_span is not None:
        s["tier_span"] = tier_span
    if note is not None:
        s["note"] = note
    return s


# The engine has no scenario kind for any of these, and no unit for the walking volume
# (minutes/week) that defines it, so the scenario carries its volume in its id and no
# parameters. Written so the concept is named; listed in the decision's context.
SCENARIOS = [
    {"id": "who-heat-walking-460-min-per-week", "kind": "active-travel-volume", "parameters": []},
]

HEAT_CAP = src(
    HEAT, "reduction, which is reached at 460 minutes a week.",
    "years, 20% a year. [verified]",
    "The volume at which WHO HEAT's walking risk reduction, (1 − RR) × volume / reference, "
    "reaches its 30% cap: 0.11 × 460 / 168 = 0.301. The stated figure is a percentage; the "
    "value is the same quantity as a fraction.")

FIXTURES = [
    {"id": "who-heat-walking-cap-volume", "finding": HEAT, "kind": "derivation", "model": HEAT,
     "parameter_sets": ["kahlmeier-2017"], "scenario": "who-heat-walking-460-min-per-week",
     "measure": "risk_reduction",
     "target": {"value": 0.3, "stated": "30%", "unit": "1", "tier": "verified",
                "source": HEAT_CAP}},
]

# One effect per exposure pathway: exposure → pathway → health outcome. Each is tiered at the
# pathway's causal reading, which the corpus holds as [inference]; the magnitude quotes the
# verified figure the pathway is sized by.
EFFECTS = [
    {"id": "walking-lowers-all-cause-mortality", "cause": "exposure/walking-met-hours.yml",
     "mechanism": WALKING, "measure": "health-outcome/all-cause-mortality.yml",
     "sign": "decrease",
     "magnitude": {"value": -0.11, "unit": "1", "relative": True,
                   "basis": "11.25 MET-h/week of walking against none (Kelly et al. 2014)"},
     "tier": "inference",
     "source": src(WALKING,
                   "The size of the effect is an 11% lower risk at 11.25 MET-h/week of walking.",
                   "regular activity lowers all-cause mortality.\n  [inference]")},
    {"id": "pm25-raises-natural-cause-mortality", "cause": "exposure/pm25-annual-mean.yml",
     "mechanism": PM25, "measure": "health-outcome/natural-cause-mortality.yml",
     "sign": "increase",
     "magnitude": {"value": 0.08, "unit": "1", "relative": True,
                   "basis": "per 10 µg/m³ of long-term PM2.5 mass from all sources "
                            "(Chen & Hoek 2020)"},
     "tier": "inference",
     "source": src(PM25, "The size of the effect is 8% per 10 µg/m³ of PM2.5 mass.",
                   "mainly cardiovascular and respiratory.\n  [inference]")},
    {"id": "road-noise-raises-ihd-incidence", "cause": "exposure/road-traffic-noise-lden.yml",
     "mechanism": NOISE, "measure": "health-outcome/ischaemic-heart-disease-incidence.yml",
     "sign": "increase",
     "magnitude": {"value": 0.05, "unit": "1", "relative": True,
                   "basis": "per 10 dB Lden above a threshold suggested at 54 dB; none below "
                            "about 55 dB (Pyko et al. 2023)"},
     "tier": "inference",
     "source": src(NOISE, "with 1.05 (1.02–1.08) per 10 dB above it.",
                   "not over the whole 40–80 dB range. [inference]",
                   "The pathway's own `effect` property gives 8% per 10 dB over 40–80 dB; the "
                   "node reads that as near the slope above about 55 dB, so the cohorts' "
                   "threshold slope is the magnitude exported.")},
    {"id": "heat-raises-all-cause-mortality", "cause": "exposure/daily-mean-temperature.yml",
     "mechanism": HEAT_ISLAND, "measure": "health-outcome/all-cause-mortality.yml",
     "sign": "increase",
     "tier": "inference",
     "source": src(HEAT_ISLAND,
                   "rises quickly and non-linearly with daily mean temperature, cumulated over "
                   "up to three weeks.",
                   "raised temperature raises mortality, most of all among older people. "
                   "[inference]",
                   "Above each location's minimum-mortality temperature. The relation is a "
                   "curve per location, not a relative risk per degree, so no magnitude is "
                   "exported.")},
]

# ── the graph ─────────────────────────────────────────────────────────────────


def unescape(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


def read_graph():
    path = os.environ.get("YIDAM_GRAPH")
    if not path:
        raise SystemExit("engine-pack: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    nodes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = [unescape(x) for x in line.rstrip("\n").split("\t")]
            if f[0] == "node":
                nodes[short(f[1])] = {"class": f[2], "label": f[3], "props": {}, "links": []}
            elif f[0] == "prop":
                kind, raw = f[3], f[4]
                value = int(raw) if kind == "int" else float(raw) if kind == "float" else raw
                nodes[short(f[1])]["props"][f[2]] = value
            elif f[0] == "link":
                nodes[short(f[1])]["links"].append((f[3], f[4], f[5], f[6] == "true"))
    return nodes


def short(path):
    return path[len(CORPUS):] if path.startswith(CORPUS) else path


_bodies = {}


def body(node):
    if node not in _bodies:
        with open(CORPUS + node, "rb") as fh:
            _bodies[node] = fh.read()
    return _bodies[node]


# ── span checking, as city-engine's check-spans does it ───────────────────────


def positions(haystack, needle):
    out, i = [], haystack.find(needle)
    while i >= 0:
        out.append(i)
        i = haystack.find(needle, i + 1)
    return out


def span_problem(source, tier):
    """None if the source holds; else what is wrong. `tier` None means either tag will do."""
    try:
        text = body(source["node"])
    except FileNotFoundError:
        return f"{source['node']} is not in the input tree"
    span = source["span"]
    governing = source.get("tier_span", span)
    if "[open]" in span or "[open]" in governing:
        return "a span carries [open]"
    at = positions(text, span.encode())
    if not at:
        return f"span not verbatim: {span!r}"
    gov = positions(text, governing.encode())
    if not gov:
        return f"tier_span not verbatim: {governing!r}"
    if not any(abs(s - g) <= REACH for s in at for g in gov):
        return f"tier_span more than {REACH} bytes from its span: {governing!r}"
    tags = [f"[{tier}]"] if tier else ["[verified]", "[inference]"]
    if not any(t in governing for t in tags):
        return f"governing text carries no {' or '.join(tags)}: {governing!r}"
    return None


def cited(pack):
    for m in pack["models"]:
        yield f"{m['node']} formulation", m["formulation"], None
        for s in m["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{m['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
    for f in pack["fixtures"]:
        t = f["target"]
        yield f"fixture/{f['id']}/target", t["source"], t["tier"]
        if "band_source" in t:
            yield f"fixture/{f['id']}/band", t["band_source"], t["tier"]
        if "source" in f.get("tolerance", {}):
            yield f"fixture/{f['id']}/tolerance", f["tolerance"]["source"], None


def cited_param(location, p):
    yield location, p["source"], p["tier"]
    if "valid_range" in p:
        yield location + "/valid_range", p["valid_range"]["source"], p["valid_range"]["tier"]


# ── generated: models and parameter sets ──────────────────────────────────────


def raw_line(text, prop):
    """The `prop: value` line of a node's properties block, as the file writes it."""
    m = re.search(rb"^  " + prop.encode() + rb": .*$", text, re.M)
    return m


def value_span(text, props):
    """The verbatim properties text from the first to the last of `props`."""
    found = [raw_line(text, p) for p in props]
    if not all(found):
        return None
    start = min(m.start() for m in found)
    end = max(m.end() for m in found)
    return text[start:end].decode().strip()


def tag_span(text, tier, span):
    """The first line carrying [tier] within reach of the span, cut through the tag. The first,
    because a parameter node's description opens with the sentence that states the value."""
    tag = f"[{tier}]".encode()
    anchor = text.find(span.encode())
    for i in positions(text, tag):
        line_start = text.rfind(b"\n", 0, i) + 1
        cut = text[line_start:i + len(tag)].decode().strip()
        if len(cut) >= 3 and abs(text.find(cut.encode()) - anchor) <= REACH:
            return cut
    return None


def catalog_stem(links):
    for rel, raw, _, _ in links:
        if rel == "cites" and "/catalog/" in raw:
            return os.path.splitext(os.path.basename(raw))[0]
    return None


def set_id_from_catalog(stem):
    """A catalog stem through its year — `kahlmeier-2017-who-heat-methods` → `kahlmeier-2017`."""
    m = re.match(r"^(.*?-(?:19|20)\d\d[a-z]?)(?:-|$)", stem)
    return m.group(1) if m else stem


def slug(text):
    """`Tier 1` → `tier-1`; the signs kept, so `e = +0.02` and `e = −0.02` stay apart."""
    text = text.replace("+", " plus ").replace("−", " minus ")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parameter(path, node):
    """(model, set key, set label, entry) or (None, reason)."""
    props, links = node["props"], node["links"]
    targets = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    models = [t for t in targets if t.startswith("model/")]
    if not models and targets and all(t.startswith("source-term/") for t in targets):
        # This corpus's local edge (decisions/parameter-class.yml): the value belongs to a
        # source term, which is not a model, so it has no model to be exported under.
        return None, "parameter-of a source-term, not a model"
    if len(models) != 1:
        return None, f"parameter-of resolves to {len(models)} models"
    model = models[0]
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        return None, f"standing is {tier or 'unstated'}"
    unit = UNITS.get(props.get("unit"))
    if unit is None:
        return None, f"unit {props.get('unit')!r} has no engine unit"
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = stem[len(model_stem) + 1:] if stem.startswith(model_stem + "-") else stem
    year = re.search(r"-((?:19|20)\d\d)$", name)
    if year and year.group(1) in str(props.get("parameter_set", "")):
        name = name[:year.start()]
    name = NAMES.get(path) or name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    text = body(path)
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "swept" and "value" in props and "lower" in props and "upper" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    else:
        return None, f"distribution {dist} without the values the schema needs for it"
    if span is None:
        return None, "its values are not on lines of their own"
    governing = tag_span(text, tier, span)
    if governing is None:
        return None, f"no [{tier}] within {REACH} bytes of its value"
    entry.update({"unit": unit, "tier": tier, "source": src(path, span, governing)})
    if dist == "swept":
        range_span = value_span(text, ["lower", "upper"])
        entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                "source": src(path, range_span, tag_span(text, tier, range_span),
                                              "The range the authors swept in simulation, not a calibration.")}
    problem = span_problem(entry["source"], tier)
    if problem is None and "valid_range" in entry:
        problem = span_problem(entry["valid_range"]["source"], tier)
    if problem:
        return None, problem

    named = props.get("parameter_set")
    stem_c = catalog_stem(links)
    if named:
        key, label = slug(named), f"{named} ({stem_c})" if stem_c else named
    elif stem_c:
        key, label = set_id_from_catalog(stem_c), stem_c
    else:
        return None, "no parameter_set and no cited catalog entry to name its set"
    return (model, key, label, named is not None, entry), None


def formulation(model, node):
    text = body(model)
    lines = [l.strip() for l in node["props"].get("formulation", "").splitlines() if l.strip()]
    if not lines:
        return None, "no formulation"
    # The first line, governed by the first tag near it; failing that, the first tagged line,
    # which carries its own tag.
    first = lines[0].split("[open]")[0].strip()
    tagged = []
    for l in lines:
        hits = [l.index(t) + len(t) for t in ("[verified]", "[inference]") if t in l]
        if hits and "[open]" not in l[:min(hits)]:
            tagged.append(l[:min(hits)])
    for cut in tagged:
        s = src(model, first, None if cut == first else cut)
        if span_problem(s, None) is None:
            return s, None
    if tagged and span_problem(src(model, tagged[0]), None) is None:
        return src(model, tagged[0]), None
    return None, "no formulation line carries [verified] or [inference]"


def models(graph, omitted):
    sets = {}  # model → key → {"label", "named", "params": {name: (path, entry)}}
    loose = {}  # model → [(path, entry)] from parameters with no parameter_set
    for path in sorted(p for p, n in graph.items() if n["class"] == "parameter"):
        result, reason = parameter(path, graph[path])
        if result is None:
            omitted["parameters"].append({"node": path, "reason": reason})
            continue
        model, key, label, named, entry = result
        s = sets.setdefault(model, {}).setdefault(key, {"label": label, "named": named, "params": {}})
        if entry["name"] in s["params"]:
            omitted["parameters"].append({"node": path, "reason": f"set {key} already has {entry['name']}"})
            continue
        s["params"][entry["name"]] = (path, entry)
        if not named:
            loose.setdefault(model, []).append((key, path, entry))

    # A parameter with no parameter_set, in a model that has named sets, is common to them.
    for model, items in loose.items():
        named_keys = [k for k, s in sets[model].items() if s["named"]]
        if not named_keys:
            continue
        for key, path, entry in items:
            del sets[model][key]["params"][entry["name"]]
            for k in named_keys:
                if entry["name"] in sets[model][k]["params"]:
                    omitted["parameters"].append({"node": path, "reason": f"set {k} already has {entry['name']}"})
                else:
                    sets[model][k]["params"][entry["name"]] = (path, entry)
        for key in [k for k, s in sets[model].items() if not s["params"]]:
            del sets[model][key]

    out = []
    exported = set(sets)
    for model in sorted(p for p, n in graph.items() if n["class"] == "model"):
        if model not in exported:
            omitted["models"].append({"node": model, "reason": "no parameter of it is exported"})
    for model in sorted(exported):
        node = graph.get(model)
        if node is None:
            omitted["models"].append({"node": model, "reason": "not in the input tree"})
            continue
        fidelity = FIDELITY.get(node["props"].get("model_family"))
        if fidelity is None:
            omitted["models"].append({"node": model, "reason": f"model_family {node['props'].get('model_family')!r} has no fidelity"})
            continue
        form, reason = formulation(model, node)
        if form is None:
            omitted["models"].append({"node": model, "reason": reason})
            continue
        parameter_sets = [
            {"id": key, "label": s["label"], "parameters": [e for _, e in s["params"].values()]}
            for key, s in sets.get(model, {}).items()
        ]
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": parameter_sets})
    return out


# ── assembling and checking ───────────────────────────────────────────────────


def check(pack, graph):
    problems = []
    for location, source, tier in cited(pack):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    problems += [f"{n}: not a node in the input tree" for n in sorted(named) if n not in graph]
    sets = {m["node"]: {s["id"] for s in m["parameter_sets"]} for m in pack["models"]}
    scenarios = {s["id"] for s in pack["scenarios"]}
    for f in pack["fixtures"]:
        if f["model"] not in sets:
            problems.append(f"fixture {f['id']}: model {f['model']} is not in the pack")
        for s in f["parameter_sets"]:
            if s not in sets.get(f["model"], set()):
                problems.append(f"fixture {f['id']}: {f['model']} has no parameter set {s}")
        if f["scenario"] not in scenarios:
            problems.append(f"fixture {f['id']}: scenario {f['scenario']} is not in the pack")
    ids = [f["id"] for f in pack["fixtures"]]
    problems += [f"fixture id {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    for m in pack["models"]:
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        ids = [s["id"] for s in m["parameter_sets"]]
        problems += [f"{m['node']}: set {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    return problems


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": []}
    pack = {
        "pack_format": 1,
        "corpus": "urban-environment-health",
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": "urban-environment-health/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class; effects, "
                "scenarios and fixtures are curated in the capability. Every span is checked "
                "against the corpus at corpus_commit before the pack is written. Omissions are "
                "listed in .yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
    problems = check(pack, graph)
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    n_params = sum(len(s["parameters"]) for m in pack["models"] for s in m["parameter_sets"])
    reasons = {}
    for o in omitted["parameters"]:
        reasons[o["reason"]] = reasons.get(o["reason"], 0) + 1
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml.",
        f"input_commit: {commit}",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in pack['models'])}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    lines.append(f"omitted_parameter_reasons:" + ("" if reasons else " {}"))
    lines += [f"  {yaml_str(r)}: {n}" for r, n in sorted(reasons.items(), key=lambda x: (-x[1], x[0]))]
    for kind in ("models", "parameters"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
