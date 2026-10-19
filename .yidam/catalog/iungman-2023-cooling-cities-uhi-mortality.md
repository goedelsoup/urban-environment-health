---
name: "Iungman et al. 2023 — Cooling cities through urban green infrastructure: a health impact assessment of European cities"
description: "A health impact assessment of 93 European cities for June–August 2015 at 250 m resolution: modelled (UrbClim) urban heat island averaging 1.5 °C population-weighted (city range 0.5–3.0 °C), to which 6,700 adult deaths (95% CI 5,254–8,162), 4.3% of summer mortality, are attributed; raising tree cover to 30% would cool cities 0.4 °C on average and prevent 2,644, 39.5% of them. Its city- and age-specific exposure–response functions come from Masselot et al. 2023, whose record carries a 2024 expression of concern and correction for a coding error. Author accepted manuscript read from a Wayback snapshot of the LSHTM repository copy."
type: paper
obtained: true
retrieved: 2026-10-18
ttl_days: 365
location:
  - kind: identifier
    value: wayback:20260214054025/https://researchonline.lshtm.ac.uk/id/eprint/4668939/1/Iungman_etal_2023_Cooling-cities-through-urban-green.pdf
    description: the identifier this entry was added by; the author accepted manuscript in LSHTM Research Online, 14 February 2026, byte-identical to the live repository file (read)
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

The supplements (city selection, population and mortality processing, the temperature
correction, the UHI and cooling models, the uncertainty analysis), Tables 1–3 with the
city-level results, and Figures 1–2.

## Defects

- **The exposure–response functions' source.** The functions come from Masselot et al., then
  "forthcoming", published as Lancet Planet Health 2023; 7: e271–81. On 8 February 2024 that
  journal's editors issued an expression of concern: the authors had found a coding error that
  "does not invalidate the paper's major findings" but changes many numbers, and "the overall
  effect is to reduce the magnitude of the estimates, consistently for heat and cold and across
  locations". A correction followed; the corrected article first appeared on 2 July 2024.
  Neither notice says at which stage the error lay. Comparing the article before and after the
  correction ([Masselot et al. 2023](masselot-2023-european-cities-temperature-mortality.md))
  shows relative risks moving by 0.01 at most and the heat attributable fraction unchanged at
  0.69%, while heat excess deaths fall by a third; so the error lay downstream of the curves,
  in the death counts, and this paper, which computes its own deaths from its own mortality
  data, is unlikely to inherit it. That is an inference, and the functions Iungman et al. used
  were pre-publication ones, which may match neither version. Iungman is a co-author of
  Masselot et al.
- **No notice on this paper.** A Crossref query on 2026-10-18 for works updating its DOI
  returned none.
- **Version.** This is the accepted manuscript, not the published text.

## Access constraints

The repository copy is available under CC BY-NC-ND 4.0, as the LSHTM record states.

## Currency

The paper does not change. The Masselot correction appears not to reach its curves; a
re-analysis with the published functions would still supersede its numbers.
