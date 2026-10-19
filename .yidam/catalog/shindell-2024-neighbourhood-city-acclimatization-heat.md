---
name: "Shindell et al. 2024 — Premature deaths due to heat exposure: the potential effects of neighborhood-level versus city-level acclimatization within US cities"
description: "A modelling study, not an epidemiological one: city-specific heat–mortality curves for 10 US cities applied to 1 km MODIS-derived daily air temperatures for 2019, with the minimum-mortality temperature set either per 1 km cell or city-wide. Hottest-15% cells: 70 heat deaths per million if people are adjusted to their neighbourhood, 115 if adjusted to the city; coolest-15%: 64 against 10. Idealized tests show a city-wide curve fitted to a central station cannot tell the two apart. Full text read from Europe PMC; supplement not read."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC10759151
    description: the identifier this entry was added by; Europe PMC's open-access full text (read)
  - kind: identifier
    value: doi:10.1029/2023GH000970
    description: the published article; Crossref metadata only
---

# Shindell et al. 2024

## What it is

Shindell D, Hunter R, Faluvegi G, Parsons L. Premature deaths due to heat exposure: the
potential effects of neighborhood-level versus city-level acclimatization within US cities.
*GeoHealth* 2024; 8(1): e2023GH000970. A peer-reviewed sensitivity analysis by health-impact
modelling; it estimates no exposure–response relationship of its own. No conflicts declared.

## What was read

The full text: abstract, Key Points, Introduction, Methods and Data, Results (sections 3.1 and
3.2) with Tables 1–2, and Conclusions. Figures were read by caption and text only. The
supporting information (Tables S1–S6, Figures S1–S5) was not read.

## What it establishes

- **Inputs** (Methods). MODIS skin temperature at about 1 km, converted to 2 m air temperature
  with ERA5 differences bilinearly downscaled from 0.25°, for 2019 (2018 as a check); city
  curves from Weinberger et al. 2017, refitted as second-order polynomials; US baseline death
  rates; 1 km population. The minimum-mortality temperature (OT, taken as the 84th percentile)
  is set either per 1 km cell ("fine") or degraded to 110 km and interpolated back ("coarse",
  in effect city-wide).
- **Both consistent cases agree with the epidemiology** (Methods; Results). Fine temperature
  with fine OT, and coarse with coarse, both reproduce the city totals; fine inputs give 20–80%
  more deaths, within the curves' uncertainty. Fine temperature with city-wide OT gives much
  larger totals and was scaled down to the fine case.
- **Distribution depends on the assumption** (Table 1; Table 2). Ten-city average deaths per
  million in 2019: hottest-15% cells 70 (neighbourhood OT) against 115 (city OT); coolest-15%
  cells 64 against 10. The slope of per-capita deaths on local OT averages 0.13 per 10,000 per
  10 °C with neighbourhood OT and 1.44 with city OT, about tenfold.
- **City-wide curves cannot tell the two apart** (section 3.2). Spreading a city's
  temperature symmetrically ±4 °C around the station value leaves the Chicago curve unchanged;
  an asymmetric −2 to +6 °C spread, scaled by 0.4, falls within the empirical curve's
  uncertainty. The authors conclude current city-wide epidemiology gives "very limited
  information on the spatial scale of acclimatization".
- **Neighbourhood studies disagree** (Introduction; Conclusions). Single-city heatwave studies
  (Philadelphia, Paris) found more deaths in hot neighbourhoods; London over many years and the
  US Northeast found little difference.

## What it does not establish

- **Which assumption is true.** It is a model comparison; it says so, and asks for
  neighbourhood-level mortality data to decide.
- **Anything about European curves or ERA5-Land at 9 km.** US cities, airport-station curves.
- **Absolute local deaths.** Baseline mortality is national and uniform across cells; the
  authors expect higher baselines in hot, poorer neighbourhoods would widen the gap.

## What else it holds, unread

The supporting information: fine against coarse totals (S1), comparison with earlier
projections (S2), annual-mean regressions (S3), the generalized-function results (S4–S6) and
city maps (S1–S5).

## Defects

The abstract gives "1.0–1.5 excess heat deaths per year per 100,000 persons" for a 10 °C
hotter neighbourhood, where Table 2's average slope with fine OT is 0.13 per 10,000 (1.3 per
100,000); consistent, but the abstract does not say this is a slope from one year's run. A
Crossref query on 2026-10-19 for works updating its DOI returned none.

## Access constraints

CC BY-NC 4.0, as the article and Crossref state. All input data are public.

## Currency

The paper does not change. A neighbourhood-level mortality study testing the two acclimatization
scales would move the question it frames.
