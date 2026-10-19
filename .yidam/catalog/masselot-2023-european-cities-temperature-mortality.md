---
name: "Masselot et al. 2023 — Excess mortality attributed to heat and cold: a health impact assessment study in 854 cities in Europe"
description: "A three-stage study of temperature and mortality in 854 European cities (30 countries, adults 20 and over): exposure–response functions fitted on daily ERA5-Land temperature and mortality in 232 MCC cities, then extrapolated by age and city characteristics. Corrected on 2 July 2024 for a coding error. Comparing the two published versions, the age-specific relative risks barely move and the heat attributable fraction (0.69%) is unchanged, but annual excess deaths fall by about a third (heat 20 173 → 13 589; cold 203 620 → 130 228), together with the population and death denominators. Read from two Wayback snapshots, before and after the correction."
type: paper
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: wayback:20250917075259/https://www.thelancet.com/journals/lanplh/article/PIIS2542-5196(23)00023-2/fulltext
    description: the identifier this entry was added by; the corrected article (first appeared 2 July 2024) as captured on 17 September 2025 (read)
  - kind: url
    value: https://web.archive.org/web/20230608091815/https://www.thelancet.com/journals/lanplh/article/PIIS2542-5196(23)00023-2/fulltext
    description: Wayback snapshot of the article before the correction, 8 June 2023 (read in the parts compared)
  - kind: identifier
    value: doi:10.1016/S2542-5196(23)00023-2
    description: the published article; metadata only
---

# Masselot et al. 2023

## What it is

Masselot P, Mistry M, Vanoli J, et al., with the MCC Collaborative Research Network and the
EXHAUSTION project (Iungman T and Gasparrini A among the authors). Excess mortality attributed
to heat and cold: a health impact assessment study in 854 cities in Europe. *Lancet Planetary
Health* 2023; 7: e271–81. A peer-reviewed epidemiological study whose last stage is a health
impact assessment. It is the source of the exposure–response functions in
[Iungman et al. 2023](iungman-2023-cooling-cities-uhi-mortality.md), which cites it as
"forthcoming".

## What was read

The corrected version (snapshot of 17 September 2025): Summary, Introduction, Research in
context, Methods, Results with Tables 1 and 2, Discussion, and the correction line ("This online
publication has been corrected. The corrected version first appeared at
thelancet.com/planetary-health on July 2, 2024"). The pre-correction version (snapshot of
8 June 2023): the Summary, the relative risks and minimum-mortality percentiles in the Results,
and the totals and selected rows of Tables 1 and 2, compared sentence by sentence and row by row
against the corrected one. Neither version's appendix, figures or the correction notice itself
(Lancet Planet Health e531) was read.

## What it establishes

- **Scope** (Methods). 854 Urban Audit cities in 30 countries (EU-27, Norway, Switzerland, UK),
  adults 20 and over, 2000–19. Observed daily all-cause or non-accidental mortality for 232 MCC
  cities; annual Eurostat vital statistics at NUTS3 and NUTS2 for all 854, used to reconstruct
  daily city-level counts.
- **Exposure** (Methods). Daily mean 2 m air temperature from ERA5-Land, about 9 km grid,
  averaged over the cells with centroids inside each city; 1990–2019. The authors cannot
  "explore intra-city differences in exposure and vulnerability" (Discussion).
- **Model** (Methods). Stage 1: quasi-Poisson distributed lag non-linear models in the 232
  cities, with the parameterisation of Gasparrini et al. 2015. Stage 2: a meta-regression on
  age (continuous) and five partial least-squares components of 22 city characteristics, plus a
  kriged spatial residual. Stage 3: ERFs predicted for five age groups (20–44, 45–64, 65–74,
  75–84, ≥85) in every city; excess deaths by a standard method, with 1,000 Monte Carlo draws for
  empirical CIs.
- **Corrected results** (Summary, Table 2). Annual excess deaths 130 228 (95% eCI
  115 893–143 929) from cold and 13 589 (11 530–15 475) from heat; attributable fractions 6.63%
  and 0.69%; age-standardised rates 83 and 9 per 100 000 person-years. MMTs from 14.5 °C
  (Aberdeen) to 27.2 °C (Nicosia); MMPs from the 64th percentile (Ferrol, Bilbao) to the 96th
  (UK and Ireland).
- **What the correction changed and did not** (both versions compared):

  | Measure | Before (2023) | After (2024) |
  |---|---|---|
  | Cold RR, 1st percentile, age 65 | 1.21 (1.17–1.26) | 1.22 (1.17–1.26) |
  | Cold RR, 1st percentile, age 85 | 1.36 (1.31–1.40) | 1.36 (1.32–1.40) |
  | Heat RR, 99th percentile, age 65 | 1.21 (1.17–1.26) | 1.21 (1.16–1.26) |
  | Heat RR, 99th percentile, age 85 | 1.27 (1.23–1.32) | 1.27 (1.22–1.32) |
  | London ≥85 cold RR | 2.05 (1.82–2.32) | 2.06 (1.81–2.34) |
  | Paris ≥85 heat RR | 1.60 (1.42–1.81) | 1.60 (1.42–1.80) |
  | Age at which the MMP reaches the 90th percentile | 70 | 65 |
  | Attributable fraction, cold / heat | 7.01% / 0.69% | 6.63% / 0.69% |
  | Annual excess deaths, cold / heat | 203 620 / 20 173 | 130 228 / 13 589 |
  | Standardised rate, cold / heat (per 100 000) | 129 / 13 | 83 / 9 |
  | Table 1 population | 205 011 394 | 203 715 024 |
  | Table 1 annual deaths | 1 988 278 | 1 978 587 |

  The curves move in the second decimal at most, while the death counts fall by about a third
  and the denominators also shift. In the corrected version the attributable fractions times
  Table 1's annual deaths give the reported counts (0.69% × 1 978 587 ≈ 13 650 against 13 589;
  6.63% ≈ 131 180 against 130 228); in the 2023 version they do not (0.69% × 1 988 278 ≈ 13 720
  against 20 173). Neither version says where the error lay; the data release does: the
  baseline death rate for ages 85 and over
  ([Masselot ERF dataset](masselot-2023-erf-dataset.md)).

## What it does not establish

- **The nature of the coding error.** The article carries only the correction line; the
  expression of concern says the error reduces the estimates "consistently for heat and cold
  and across locations" but not what it was. The correction notice was not read. The data
  release names it.
- **The ERFs Iungman et al. used.** Those were taken before publication; they may match
  neither published version.
- **Intra-urban exposure.** One temperature series per city.

## What else it holds, unread

The appendix (city lists, mortality data, the 22 characteristics, PLS and kriging details,
uncertainty method), Figures 1–4, and the full rows of Tables 1 and 2 in the pre-correction
version. The ERFs and code are deposited at doi:10.5281/zenodo.10288665 and on the
corresponding author's GitHub; not read.

## Defects

- **Coding error, corrected.** Expression of concern 8 February 2024 (read; recorded in the
  Iungman entry), corrected version 2 July 2024. This entry reads the corrected text as the
  record and the 2023 text only for comparison.

## Access constraints

Open access under CC BY 4.0, as both snapshots state.

## Currency

The corrected article is the version of record. A further correction would supersede it.
