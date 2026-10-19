---
name: "Iungman et al. 2023 — Cooling cities through urban green infrastructure: a health impact assessment of European cities"
description: "A health impact assessment of 93 European cities for June–August 2015 at 250 m resolution: modelled (UrbClim) urban heat island averaging 1.5 °C population-weighted (city range 0.5–3.0 °C), to which 6,700 adult deaths (95% CI 5,254–8,162), 4.3% of summer mortality, are attributed; raising tree cover to 30% would cool cities 0.4 °C on average and prevent 2,644, 39.5% of them. Its city- and age-specific exposure–response functions come from Masselot et al. 2023, whose record carries a 2024 expression of concern and correction for a coding error. The supplement takes the functions from an unpublished 801-city version, maps each city's 250 m temperatures onto ERA5-Land by a linear correction, and caps risk at each curve's hottest temperature, which 86 of 93 cities exceed. Author accepted manuscript read from a Wayback snapshot of the LSHTM repository copy; supplement read from the repository."
type: paper
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: wayback:20260214054025/https://researchonline.lshtm.ac.uk/id/eprint/4668939/1/Iungman_etal_2023_Cooling-cities-through-urban-green.pdf
    description: the identifier this entry was added by; the author accepted manuscript in LSHTM Research Online, 14 February 2026, byte-identical to the live repository file (read)
  - kind: url
    value: https://researchonline.lshtm.ac.uk/id/eprint/4668939/7/Iungman_etal_2023_Supplement.pdf
    description: the supplementary appendix in LSHTM Research Online, 38 pages, retrieved 19 October 2026 (read)
  - kind: identifier
    value: doi:10.1016/S0140-6736(22)02585-5
    description: the published article in The Lancet; metadata only, not read
  - kind: url
    value: https://web.archive.org/web/20250801043713/https://www.thelancet.com/journals/lanplh/article/PIIS2542-5196(24)00022-6/fulltext
    description: Wayback snapshot of the Lancet Planetary Health editors' expression of concern on Masselot et al. 2023, the source of this paper's exposure–response functions (read)
  - kind: url
    value: https://web.archive.org/web/20250917075259/https://www.thelancet.com/journals/lanplh/article/PIIS2542-5196(23)00023-2/fulltext
    description: Wayback snapshot of Masselot et al. 2023 as corrected on 2 July 2024; searched for the correction notice and the nature of the error only (read in part)
---

# Iungman et al. 2023

## What it is

Iungman T, Cirach M, Marando F, Pereira Barboza E, Khomenko S, Masselot P, Quijal-Zamorano M,
Mueller N, Gasparrini A, Urquiza J, Heris M, Thondoo M, Nieuwenhuijsen M. Cooling cities
through urban green infrastructure: a health impact assessment of European cities. *The
Lancet* 2023; 401(10376): 577–589 (volume, issue and pages from Crossref). A peer-reviewed health impact assessment (comparative risk
assessment): modelled temperatures and borrowed exposure–response functions are combined to
attribute deaths to a counterfactual change, so its results are modelled estimates, not
observations.

## What was read

The whole author accepted manuscript (30 pages): Research in context, Abstract, Introduction,
Methods, Results and Discussion. The repository warns that "minor differences may exist"
from the published version, which was not read. The tables, figures and supplements were not
read. The supplementary appendix was read in full as text, with Table S3 parsed for all 93
cities; its figures and Tables S2, S6 and the uncertainty results were images and were not
read. Separately, the expression of concern on Masselot et al. 2023 was read, and the corrected
Masselot article was searched for a description of the error.

## What it establishes

- **Scope** (Methods). 93 European cities from Eurostat's Urban Audit 2018 with UrbClim
  temperature data; residents aged 20 years and over (57,896,852); June 1 to August 31, 2015,
  a summer the authors find typical of the current climate. All-cause mortality from Eurostat:
  weekly counts by age at NUTS3 for 81 cities, annual counts for 12.
- **Exposure** (Methods). Daily mean temperature from the UrbClim model at 100 m, averaged to
  250 m cells. The UHI is UrbClim's difference between each urban cell and the mean rural
  temperature (rural CORINE classes); the 24-hour UHI is the mean of the day-time and
  night-time UHI, and negative values are set to zero.
- **Exposure–response** (Methods). City- and age-specific functions (20–44, 45–64, 65–74,
  75–84 and 85 years and over) for all-cause mortality, from Masselot et al. They were fitted
  on ERA5-Land temperature at about 9 km, which covers rural areas, so the authors applied a
  city-specific correction to UrbClim temperatures before applying them.
- **The heat island** (Results, Discussion). Population-weighted city-average daily UHI 1.5 °C
  (city range 0.5–3.0 °C), up to 4.1 °C in a grid cell (Cluj-Napoca). Night-time UHI averages
  1.9 °C against 0.6 °C by day. Nearly 75% of the population lived where the summer UHI exceeds
  1 °C and 20% where it exceeds 2 °C.
- **Deaths attributed to the UHI** (Results). 6,700 (95% CI 5,254–8,162) premature deaths in
  summer 2015: 4.3% of summer mortality (city range 0.0–14.8%) and 1.8% of annual mortality
  (0.0–2.8%). Average 10 per 100,000 age-standardised population, from 0 (Göteborg) to 32
  (Cluj-Napoca); highest in southern and eastern Europe, lowest in northern Europe.
- **Tree cover** (Results). City-average tree cover 14.9% (2.1–34.6%); 10.9% when weighted
  by population. Raising it to 30% in each cell cools cities by 0.4 °C on average (0.0–1.3 °C)
  and prevents 2,644 (95% CI 2,444–2,824) deaths, 1.8% of summer mortality and 39.5% of the
  UHI-attributable deaths. 25% and 40% tree cover give 21% fewer and 41% more prevented deaths.
- **The temperature correction** (Supplement D). For each city, the 2015 daily city mean of
  UrbClim was regressed on that of ERA5-Land, T_urbclim = α + β·T_era5, and every 250 m cell
  was then mapped back as (T_urbclim − α)/β before the curves were applied. Across the 93
  cities (Table S3) β runs 0.91–1.05 (median 0.98), α −3.93 to 0.38 (median −0.90, negative in
  88), R² 0.95–1.00.
- **The cap** (Supplement D, Table S3). Even after the correction some days lay above the
  hottest temperature each curve covers. Rather than extrapolate, the authors gave those days
  the risk at the curve's maximum, "a conservative approach". The hottest 250 m UrbClim
  temperature exceeds the curve's maximum in 86 of 93 cities, by a median of 3.4 °C and up to
  10.5 °C (Sevilla: curve maximum 25.2 °C, UrbClim maximum 35.7 °C).
- **The curves' version** (Supplement C, D and reference 8). The functions are from "Masselot
  P. Excess mortality attributed to heat and cold in 801 cities in Europe. Forthcoming", and
  are elsewhere attributed to "Masselot et al 2021"; the published paper covers 854 cities.
- **Mortality inputs** (Supplement B). Annual city counts, used for 12 cities, ran 17% above
  the weekly-derived counts in the 81 cities that had both (Pearson r 0.98), and were scaled by
  0.86.
- **Sensitivity** (Results). The UHI estimate moves +20% with unadjusted mortality data, −18%
  with the city-average instead of the cell-level UHI, and −17% with Martínez-Solanas et al.'s
  NUTS2 functions (66 cities). The UHI is the largest source of uncertainty in the UHI scenario.

## What it does not establish

- **Observed deaths.** No death here is counted as caused by the UHI; each is the difference
  between two modelled scenarios, one of them "non-realistic" in the authors' word (a city
  without a UHI).
- **The cold side** (Discussion). Only summer heat is assessed; the UHI may reduce cold
  deaths, which are the larger temperature burden in Europe.
- **Surface materials.** It assesses tree cover only. It names changing ground materials
  (asphalt to granite) and street geometry as levers on night-time UHI but quantifies neither.
- **Exposure where people are.** Residential exposure only; commuting is ignored.

## What else it holds, unread

In the supplement: its figures, the coefficient summaries in Tables S2 and S6, and the
uncertainty results, all images. In the paper: Tables 1–3 with the city-level results, and
Figures 1–2.

## Defects

- **The exposure–response functions' source.** The functions come from Masselot et al., then
  "forthcoming", published as Lancet Planet Health 2023; 7: e271–81. On 8 February 2024 that
  journal's editors issued an expression of concern: the authors had found a coding error that
  "does not invalidate the paper's major findings" but changes many numbers, and "the overall
  effect is to reduce the magnitude of the estimates, consistently for heat and cold and across
  locations". A correction followed; the corrected article first appeared on 2 July 2024.
  The data release ([Masselot ERF dataset](masselot-2023-erf-dataset.md)) names the error: the
  baseline death rate for ages 85 and over, overstated about 2.2-fold. Comparing its two
  versions, the heat relative risks change by about 1–2% and the minimum-mortality
  temperatures hardly at all. This paper takes only the curves and its own Eurostat mortality,
  so it does not inherit the error; that is an inference, and the functions it used were
  pre-publication ones, not shown to be v1.0.0. Iungman is a co-author of Masselot et al.
- **No notice on this paper.** A Crossref query on 2026-10-18 for works updating its DOI
  returned none.
- **Version.** This is the accepted manuscript, not the published text.
- **Natural or all-cause.** Supplement C combines the attributable fractions with "daily
  natural-cause mortality"; Supplement B and the paper describe all-cause counts from
  Eurostat.
- **The cap understates.** Where a cell's adjusted temperature lies above the curve's maximum,
  removing part of the heat island there changes no risk, so no death is attributed to that
  part. That is an inference from the method; the authors call the approach conservative,
  and how much it lowers the 6,700 is not reported.

## Access constraints

The repository copy is available under CC BY-NC-ND 4.0, as the LSHTM record states.

## Currency

The paper does not change. The Masselot correction does not materially reach its curves; a
re-analysis with the v2.0.0 functions would still supersede its numbers.
