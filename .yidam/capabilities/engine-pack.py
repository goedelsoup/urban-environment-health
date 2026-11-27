"""engine-pack: the corpus's models, source terms, parameters, effects and fixtures, as
city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node, model and
source term left out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models, source terms and their parameter sets are generated from the `parameter` class: every
  parameter node at `verified` or `inference` whose unit and distribution the schema can carry,
  grouped by the model or source term it is a parameter-of and by its `parameter_set`. The
  generator is traffic-design's, carried over; the unit table, the fidelity table and the
  source-term section are local.
- A source term's formulation span is curated below, because a source-term node holds its
  formulation in prose, not in a `formulation` property. Effects, scenarios and fixtures are
  curated too. The corpus holds them as prose, not as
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

# Corpus unit → schema unit (city-engine 097b804). Each pair is one unit spelt two ways; none is
# a conversion, and `%` is not read as a fraction. A unit not here has no engine unit, and its
# parameter is omitted rather than converted or passed through.
UNITS = {
    "m": "m",
    "s": "s",
    "m/s": "m/s",
    "km/h": "km/h",
    "km/hour": "km/h",
    "m/s²": "m/s^2",
    "dimensionless": "1",
    "%": "%",
    "percent": "%",
    "ft": "ft",
    "mi": "mi",
    "mile": "mi",
    "d": "d",
    "days": "d",
    "yr": "yr",
    "years": "yr",
    "°C": "degC",
    "µg/m3": "ug/m^3",
    "µg/m³": "ug/m^3",
    "dB": "dB",
    "dB/°C": "dB/degC",
    "g km-1 vehicle-1": "g/(veh*km)",
    "minutes/week": "min/week",
}

# A unit the node writes that names no engine unit by itself, and the statements that make it
# one: `g/km` is g/(veh*km) only where the node says the figure is per vehicle, and `unstated`
# is 1/(km/h) (city-engine 49565d1) only where the node says the coefficient is per km/h, or dB
# only where it says the coefficient is in dB. The node must hold the text, governed by a
# [verified] or [inference] tag, or the parameter is omitted. The first statement found wins.
STATED_UNITS = {
    "g/km": [("g/(veh*km)", "It is per vehicle-kilometre")],
    "unstated": [("1/(km/h)", "it is per km/h"), ("dB", "It is in dB")],
}

# Units that are omitted for a reason more specific than having no engine unit.
UNIT_REASONS = {
    "unstated": "unit 'unstated': the cited source states no unit for it, and the node states none",
    "g/km": "unit 'g/km' with no per-vehicle statement on the node",
}

# Distributions that are omitted for a reason more specific than missing values. An observed
# range is exported as `observed-range` (city-engine 1dcd837): bounds only, never sampled.
DISTRIBUTION_REASONS = {}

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


# A source term's formulation: the sentence that states what it computes, and the tag that
# governs it. Keyed by node; a source term not here is omitted with that reason.
FORMULATIONS = {
    "source-term/cnossos-rolling-noise.yml": src(
        "source-term/cnossos-rolling-noise.yml",
        "Rolling noise is L_WR = A_R + B_R·lg(v_m/70 km/h) + ΔL_WR, where the corrections are",
        "falls as air temperature rises, by 0.08 dB/°C for light vehicles. [verified]"),
    "source-term/road-vehicle-non-exhaust-pm25.yml": src(
        "source-term/road-vehicle-non-exhaust-pm25.yml",
        "PM2.5 emitted per vehicle-kilometre by tyre wear, brake wear and road-surface abrasion, as",
        "tyres are not covered. [verified]"),
    "source-term/asphalt-pavement-albedo.yml": src(
        "source-term/asphalt-pavement-albedo.yml",
        "The share of incoming shortwave radiation an asphalt road surface reflects.",
        "asphalt and concrete pavements reflect 5 to 40 percent. [verified]"),
}


# A parameter set's context: the conditions the set holds under, in the source term's own words,
# as one or more of its sentences each through the tag that governs it, whitespace collapsed and
# joined by a space. Keyed by (source term, set id); the check holds each part to the node.
# EMEP/EEA's speed corrections take the mean trip speed, and its Tier 2 factors are one vehicle
# class; its Tier 1 is the fallback where vehicle-km are not split by speed; CNOSSOS-EU's
# Table F-1 coefficients held are category 1's; asphalt's EPA set holds no course between its values,
# and restarts on an asphalt-concrete resurfacing but not on a chip seal; asphalt's Roesler and Sen
# set is one site's fitted course, nearly a step, restarted by an overlay, and not to be spliced
# onto the EPA set's values.
CONTEXTS = {
    ("source-term/road-vehicle-non-exhaust-pm25.yml", "tier-1"): (
        "The guidebook names the tier: Tier 2 must be used where the wear sources are a key "
        "category or disaggregated activity data are available, and its decision tree sends "
        "vehicle-km disaggregated by speed to Tier 2, leaving Tier 1's defaults for vehicle-km "
        "alone. [verified]",),
    ("source-term/road-vehicle-non-exhaust-pm25.yml", "tier-2"): (
        "V is the mean trip speed, not the constant travelling speed, and the corrections, "
        "measured on passenger cars, are to be used for all vehicle categories. [verified]",
        "The Tier 2 factors held are each one vehicle class, the medium ICE passenger car. "
        "Tables 3-4, 3-6 and 3-8 give a row per segment (Mini, Small, Medium, Large) and "
        "powertrain (ICE, Hybrid, PHEV, BEV), as well as two-wheelers, light-commercial and "
        "heavy-duty vehicles. Tier 1's \"Passenger cars\" are \"small or larger family cars\", "
        "and its TSP factors equal the Medium ICE rows: tyre and brake 0.0229 = 0.0107 + 0.0122, "
        "and road 0.0150. The chapter gives no fleet shares and no fleet-weighted factor. "
        "[verified]",
        "The guidebook names the tier: Tier 2 must be used where the wear sources are a key "
        "category or disaggregated activity data are available, and its decision tree sends "
        "vehicle-km disaggregated by speed to Tier 2, leaving Tier 1's defaults for vehicle-km "
        "alone. [verified]"),
    ("source-term/asphalt-pavement-albedo.yml", "epa-2012"): (
        "No course from asphalt's initial to its aged reflectance is held, in the chapter or in "
        "Pomerantz et al. 2000, so a straight line between them is a reader's assumption. "
        "[inference]",
        "A street resurfaced with asphalt concrete starts again at the fresh value: Pomerantz et "
        "al. 2000 counts a pavement's age from its resurfacing, and a pavement of age zero is "
        "fresh. [inference]",
        "A chip seal is a resurfacing that does not: its albedo is about 67 ± 10% of its "
        "aggregate's, in Pomerantz et al. 2000 (p. 11). [verified]"),
    ("source-term/asphalt-pavement-albedo.yml", "roesler-sen-2016"): (
        "A course is held for one site. Roesler and Sen 2016 fit α(N) = α0 + A·N^B, N the age in "
        "years, to asphalt sections of known age at a test track in Rantoul, Illinois, and "
        "calibrate it as α(N) = 0.1214 + 0.1056·N^0.0152 from four sections aged 0, 1, 7 and 8 "
        "years, of albedo 0.1214, 0.2272, 0.2266 and 0.2338, with an RMSE of 0.0025. [verified]",
        "With an exponent that small the curve is nearly a step: 0.121 at construction, 0.227 at "
        "one year, 0.230 at seven and eight. No section was measured between construction and "
        "one year, so the first year's shape is the functional form's and not the data's, and "
        "after the first year the data show no rise beyond ASTM E1918's precision of 0.01. "
        "[inference]",
        "The age-zero section is a new asphalt overlay, laid in 2014 on a section built in 2007, "
        "and it measured 0.1214 where the older surface measured 0.2338. [verified]",
        "So an asphalt overlay restarts the course at its at-construction albedo, as Pomerantz et "
        "al. 2000's counting of age from resurfacing implies. [inference]",
        "The fit is one site's, with aggregate and binder from the same sources, and its "
        "at-construction 0.12 is not the fresh 0.04–0.05 of Pomerantz et al. 2000 and the "
        "chapter, so its three values are a course of their own and not a course between the "
        "chapter's initial and aged values. [inference]"),
    ("source-term/cnossos-rolling-noise.yml", "eu-2021"): (
        "The coefficients below are for category 1 (light motor vehicles), from the table as "
        "replaced by Delegated Directive (EU) 2021/1226. [verified]",),
}


# active-travel-volume runs on WHO HEAT for walking (city-engine docs/scenario-kinds.md): it reads
# walking_volume in min/week, and rr_walking, reference_volume_walking and benefit_cap_walking
# from the parameter set. The volume is the one the model node states the cap is reached at.
SCENARIOS = [
    {"id": "who-heat-walking-460-min-per-week", "kind": "active-travel-volume",
     "parameters": [
         {"name": "walking_volume", "value": 460, "unit": "min/week", "tier": "verified",
          "source": src(HEAT, "reduction, which is reached at 460 minutes a week.",
                        "years, 20% a year. [verified]")}]},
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

# The Lden indicator's own figures, which city-engine asked for (2026-11-10) and its schema
# then gave a place: the penalties are parameters of the indicator, not of any model, and the
# periods are the hours it is taken over. Every span is checked like the rest.
LDEN = "exposure/road-traffic-noise-lden.yml"
LDEN_WHO = src(LDEN, "with a 5 dB penalty",
               "It is the indicator of WHO's 2018 guideline level for average road traffic noise. "
               "[verified]")
LDEN_ANNEX = src(LDEN, "by default 07.00 to 19.00, 19.00 to 23.00 and 23.00 to 07.00 local time.",
                 "without the reflection from the façade itself. [verified]",
                 "The act's default; a Member State chooses when the day starts and may shorten "
                 "the evening by one or two hours, lengthening the day or night to match.")
EXPOSURES = [
    {"node": LDEN, "label": "Road traffic noise, Lden", "metric": "Lden", "unit": "dB",
     "parameters": [
         {"name": "evening_penalty", "value": 5, "unit": "dB", "tier": "verified",
          "source": LDEN_WHO},
         {"name": "night_penalty", "value": 10, "unit": "dB", "tier": "verified",
          "source": src(LDEN, "added to the evening and 10 dB to the night",
                        LDEN_WHO["tier_span"])}],
     "periods": [
         {"name": name, "start": a, "end": b, "movable": True, "tier": "verified",
          "source": LDEN_ANNEX}
         for name, a, b in (("day", "07:00", "19:00"), ("evening", "19:00", "23:00"),
                            ("night", "23:00", "07:00"))]},
]
for e in EFFECTS:
    if e["id"] == "road-noise-raises-ihd-incidence":
        e["magnitude"]["threshold"] = {
            "value": 54, "unit": "dB", "tier": "verified",
            "source": src(NOISE, "The curve suggests a threshold at 54 dB,",
                          "with 1.05 (1.02–1.08) per 10 dB above it. [verified]",
                          "Suggested by the curve, not estimated as a parameter; the effect's "
                          "basis also says none below about 55 dB.")}

# Figures curated for a shape pack_format 1 has no place for. They are span-checked like the
# rest, and written to the omissions file under `awaiting_format`, each with the place
# .yidam/decisions/engine-pack.yml proposes for it, so that emitting them once the schema
# accepts them is a move and not a new reading. The annoyance relation is proposed as two
# effects because Guski et al. 2017 give an odds ratio and a curve from different analyses.
ANNOY = "exposure-pathway/road-noise-high-annoyance.yml"
GUSKI = "dose-response/guski-2017-road-noise-annoyance.yml"
ANNOY_OR = "effects[road-noise-raises-high-annoyance-odds]"
ANNOY_CURVE = "effects[road-noise-high-annoyance-share]"
AWAITING = [
    {"place": f"{ANNOY_OR}.magnitude.kind", "value": "odds-ratio", "unit": "", "tier": "inference",
     "source": src(ANNOY, "an odds ratio of 3.033 per 10 dB Lden",
                   "rises with road traffic noise. [inference]",
                   "The pathway's causal reading is [inference]; the ratio itself is verified on "
                   "the dose-response node. Value is the ratio, not ratio − 1.")},
    {"place": f"{ANNOY_OR}.magnitude.value", "value": 3.033, "unit": "1", "tier": "verified",
     "source": src(GUSKI, "3.033", "fields here hold that modelled odds ratio. [verified]",
                   "Per 10 dB Lden, from the logistic slopes of 19 studies, GRADE high; the review's "
                   "funnel plots point to an overestimate.")},
    {"place": f"{ANNOY_CURVE}.magnitude.curve.coefficients", "value": "78.9270, -3.1162, 0.0342",
     "unit": "%", "tier": "verified",
     "source": src(GUSKI, "78.9270 − 3.1162 × Lden + 0.0342 × Lden²",
                   "%HA = 116.4304 − 4.7342 × Lden + 0.0497 × Lden². [verified]",
                   "Ascending powers of Lden in dB; the full-dataset curve, GRADE low and tentative, "
                   "from which WHO's guideline level was read.")},
    {"place": f"{ANNOY_CURVE}.magnitude.curve.range", "value": "40-80", "unit": "dB",
     "tier": "verified",
     "source": src(GUSKI, "5-dB steps from 40 to 80 dB",
                   "The review calls both curves tentative and prefers neither. [verified]",
                   "No curve is given outside this range; below 40 dB the corpus holds [open].")},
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
    for t in pack["source_terms"]:
        yield f"{t['node']} formulation", t["formulation"], None
        for s in t["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{t['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
        if "threshold" in e.get("magnitude", {}):
            th = e["magnitude"]["threshold"]
            yield f"effect/{e['id']}/threshold", th["source"], th["tier"]
    for x in pack.get("exposures", []):
        for p in x["parameters"]:
            yield from cited_param(f"{x['node']}/{p['name']}", p)
        for q in x["periods"]:
            yield f"{x['node']}/period/{q['name']}", q["source"], q["tier"]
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


def following_tag(text, tier, span):
    """The span through the first [tier] after it: the tag that governs the sentence the span
    opens. The span itself if there is none."""
    at = text.find(span.encode())
    tag = text.find(f"[{tier}]".encode(), at) if at >= 0 else -1
    if tag < 0:
        return span
    return text[at:tag + len(tier) + 2].decode()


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
    """(owner, set key, set label, entry) or (None, reason). The owner is the model, or under
    this corpus's local edge (decisions/parameter-class.yml) the source term, it is a
    parameter-of."""
    props, links = node["props"], node["links"]
    targets = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    owners = [t for t in targets if t.startswith(("model/", "source-term/"))]
    if len(owners) != 1:
        return None, f"parameter-of resolves to {len(owners)} models or source terms"
    model = owners[0]
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        return None, f"standing is {tier or 'unstated'}"
    text = body(path)
    raw_unit = props.get("unit")
    unit = UNITS.get(raw_unit)
    stated, unit_tier = None, tier
    if raw_unit in STATED_UNITS:
        # The statement may carry either tag (decisions/engine-pack.yml). An [inference] one
        # makes the exported parameter [inference], whatever the node's standing.
        for engine_unit, phrase in STATED_UNITS[raw_unit]:
            for t in dict.fromkeys((tier, "inference")):
                statement = src(path, phrase, following_tag(text, t, phrase))
                if span_problem(statement, t) is None:
                    unit, stated, unit_tier = engine_unit, statement, t
                    break
            if stated is not None:
                break
    if unit is None:
        return None, UNIT_REASONS.get(raw_unit, f"unit {raw_unit!r} has no engine unit")
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = stem[len(model_stem) + 1:] if stem.startswith(model_stem + "-") else stem
    year = re.search(r"-((?:19|20)\d\d)$", name)
    if year and year.group(1) in str(props.get("parameter_set", "")):
        name = name[:year.start()]
    named_set = slug(str(props.get("parameter_set", "")))
    if named_set and name.endswith("-" + named_set):
        name = name[:-len(named_set) - 1]
    name = NAMES.get(path) or name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    if dist in DISTRIBUTION_REASONS:
        return None, DISTRIBUTION_REASONS[dist]
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "observed-range" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "observed-range", "min": props["lower"],
                                 "max": props["upper"]}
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
    if unit_tier != tier:
        governing = stated["tier_span"]
    note = None
    if stated is not None:
        note = (f"The node writes {raw_unit}; it is {unit} because the node states "
                f"\"{stated['span']}\" under [{unit_tier}].")
    entry.update({"unit": unit, "tier": unit_tier, "source": src(path, span, governing, note)})
    if dist == "swept":
        range_span = value_span(text, ["lower", "upper"])
        entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                "source": src(path, range_span, tag_span(text, tier, range_span),
                                              "The range the authors swept in simulation, not a calibration.")}
    problem = span_problem(entry["source"], unit_tier)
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


def parameter_sets(graph, omitted):
    sets = {}  # owner → key → {"label", "named", "params": {name: (path, entry)}}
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
    return {owner: [{"id": key, "label": s["label"], "parameters": [e for _, e in s["params"].values()]}
                    for key, s in owner_sets.items()]
            for owner, owner_sets in sets.items()}


def models(graph, sets, omitted):
    out = []
    exported = {o for o in sets if o.startswith("model/")}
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
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": sets[model]})
    return out


def source_terms(graph, sets, omitted):
    """Every source-term node with an exported parameter, its quantities in the node's words.
    `input_from` is left out where the node holds it [open]."""
    out = []
    for term in sorted(p for p, n in graph.items() if n["class"] == "source-term"):
        node = graph[term]
        props = node["props"]
        if term not in sets:
            omitted["source_terms"].append({"node": term, "reason": "no parameter of it is exported"})
            continue
        if term not in FORMULATIONS:
            omitted["source_terms"].append({"node": term, "reason": "no curated formulation span"})
            continue
        missing = [k for k in ("emitted_quantity", "activity_unit") if not props.get(k)]
        if missing:
            omitted["source_terms"].append({"node": term, "reason": f"no {', '.join(missing)}"})
            continue
        entry = {"node": term, "label": node["label"], "emitted_quantity": props["emitted_quantity"],
                 "activity_unit": props["activity_unit"]}
        held = " ".join(str(props.get("input_from", "")).split())
        if held and "[open]" not in held:
            entry["input_from"] = held
        entry["formulation"] = FORMULATIONS[term]
        entry["parameter_sets"] = sets[term]
        for s in entry["parameter_sets"]:
            if (term, s["id"]) in CONTEXTS:
                s["context"] = " ".join(CONTEXTS[(term, s["id"])])
        out.append(entry)
    return out


# ── assembling and checking ───────────────────────────────────────────────────


def check(pack, graph):
    problems = []
    for location, source, tier in cited(pack):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]} | {t["node"] for t in pack["source_terms"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    named |= {x["node"] for x in pack.get("exposures", [])}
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
    for m in pack["models"] + pack["source_terms"]:
        if "input_from" in m and "[open]" in m["input_from"]:
            problems.append(f"{m['node']}: input_from carries [open]")
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        for s in m["parameter_sets"]:
            if s.get("context") is None:
                continue
            flat = " ".join(body(m["node"]).decode().split())
            for c in CONTEXTS.get((m["node"], s["id"]), (s["context"],)):
                if "[open]" in c or not re.search(r"\[(verified|inference)\]$", c):
                    problems.append(f"{m['node']}#{s['id']}: context part ends in no [verified] "
                                    "or [inference]")
                elif c not in flat:
                    problems.append(f"{m['node']}#{s['id']}: context not in the node: {c!r}")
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
    omitted = {"parameters": [], "models": [], "source_terms": []}
    sets = parameter_sets(graph, omitted)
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
        "models": models(graph, sets, omitted),
        "source_terms": source_terms(graph, sets, omitted),
        "exposures": EXPOSURES,
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
    problems = check(pack, graph)
    problems += [f"awaiting/{a['place']} ({a['source']['node']}): {problem}"
                 for a in AWAITING if (problem := span_problem(a["source"], a["tier"]))]
    problems += [f"awaiting/{a['place']}: {a['source']['node']} is not a node in the input tree"
                 for a in AWAITING if a["source"]["node"] not in graph]
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    owners = pack["models"] + pack["source_terms"]
    n_params = sum(len(s["parameters"]) for m in owners for s in m["parameter_sets"])
    reasons = {}
    for o in omitted["parameters"]:
        reasons[o["reason"]] = reasons.get(o["reason"], 0) + 1
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml.",
        f"input_commit: {commit}",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  source_terms: {len(pack['source_terms'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in owners)}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        f"  exposures: {len(pack['exposures'])}",
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    lines.append("source_terms:" + ("" if pack["source_terms"] else " []"))
    lines += [f"  - source_term: {t['node']}\n    sets: [{', '.join(s['id'] for s in t['parameter_sets'])}]"
              for t in pack["source_terms"]]
    lines.append(f"omitted_parameter_reasons:" + ("" if reasons else " {}"))
    lines += [f"  {yaml_str(r)}: {n}" for r, n in sorted(reasons.items(), key=lambda x: (-x[1], x[0]))]
    for kind in ("models", "source_terms", "parameters"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    lines.append("awaiting_format:" + ("" if AWAITING else " []"))
    for a in AWAITING:
        v = a["value"] if isinstance(a["value"], (int, float)) else yaml_str(a["value"])
        lines += [f"  - place: {yaml_str(a['place'])}", f"    value: {v}",
                  f"    unit: {yaml_str(a['unit'])}", f"    tier: {a['tier']}",
                  f"    node: {a['source']['node']}", f"    span: {yaml_str(a['source']['span'])}"]
        if "note" in a["source"]:
            lines.append(f"    note: {yaml_str(a['source']['note'])}")
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
