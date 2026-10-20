---
name: "Gasparrini et al. 2022 — Small-area assessment of temperature-related mortality risks in England and Wales: a case time series analysis"
description: "10.7 million deaths in 34,753 LSOAs of England and Wales, 2000–2019, against each LSOA's daily mean air temperature from the 1 km HadUK-Grid; curves fitted per local authority district (348) by case time series, pooled by meta-regression on age and three principal components of 15 area characteristics, then predicted down to LSOAs. Minimum-mortality temperature 14.9–22.6 °C, near the local 95th percentile; heat excess 791 deaths a year, 1.57 per 100,000 standardised, highest in London (3.21) and conurbations. Full text read from a university repository's copy of the published PDF; appendix not read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/s2542-5196(22)00138-3
    description: the identifier this entry was added by; the published article
  - kind: url
    value: https://flore.unifi.it/bitstream/2158/1279061/1/Gasparrini_2022.pdf
    description: the published PDF in the University of Florence repository (read; SHA-1 e55880881927f31b4b0186e7d6ae0838d71417d5)
---

# Gasparrini et al. 2022

## What it is

Gasparrini A, Masselot P, Scortichini M, Schneider R, Mistry MN, Sera F, Macintyre HL,
Phalkey R, Vicedo-Cabrera AM. Small-area assessment of temperature-related mortality risks in
England and Wales: a case time series analysis. *Lancet Planetary Health* 2022; 6(7): e557–64.
A peer-reviewed observational study. Funded by the UK MRC, NERC, NIHR and EU Horizon 2020; no
competing interests declared.

## What was read

The whole article in the publisher's PDF (11 pages, as deposited at the University of
Florence): Summary, Research in context, Methods, Results, Tables 1–2, figure captions,
Discussion. Figures 1–3 were read by caption and text, not as values. The appendix (methods
details, PCA loadings, maps of characteristics and age-specific risks) was not read.

## What it establishes

- **Data** (Methods). All deaths 2000–2019 (10,716,879) as daily series for 34,753 lower super
  output areas (about 1600 residents each) in 348 local authority districts. Daily mean air
  temperature per LSOA is the area-weighted mean of the HadUK-Grid 1 km cells it intersects,
  a gridded interpolation of station observations.
- **Model** (Methods). A conditional Poisson case time series per district and age group
  (0–64, 65–74, 75–84, 85+), with distributed-lag non-linear terms over 0–21 days. District
  curves pooled by multivariate meta-regression on age and the first three principal
  components of 15 area characteristics (age, density, income, employment, education, health,
  housing, central heating, building age, living environment, albedo, imperviousness,
  vegetation index, annual temperature range); these explain the variation across districts
  (residual I² 0.2%, Q p = 0.45). LSOA curves are then predicted from the model at each LSOA's
  characteristics, not fitted on its own deaths.
- **Curves** (Results). Inverse-J; minimum-mortality temperature on average near the 95th
  percentile of local temperature. Heat RR at the 99th percentile against it 1.038
  (1.008–1.069) at age 0–64 and 1.072 (1.050–1.095) at 85+.
- **Minimum-mortality temperature** (Results, Discussion). 14.9–22.6 °C across LSOAs, rising
  north to south and west to east; the authors read it as "some degree of adaptation to the
  local climate".
- **Burden** (Table 2). Heat 791 excess deaths a year (611–957), 1.57 per 100,000 standardised
  (1.21–1.90); cold 60,573 (55,796–65,145), 122.34 per 100,000. Heat rate highest in London,
  3.21 (2.47–3.97), against 1.02–2.02 in other regions; greater in conurbations; LSOA heat
  rates −0.74 to 13.16.
- **Deprivation** (Results). Cold excess, and to a lesser extent heat excess, higher in more
  deprived areas.

## What it does not establish

- **Risk per LSOA from its own deaths.** LSOA curves are model predictions from district fits
  and area characteristics; the authors name the assumption that district patterns hold at
  LSOA scale as a limitation.
- **Whether a city curve holds for a hotter cell.** No test sets one district's curve against
  its hotter or cooler LSOAs; the characteristics include no LSOA mean temperature or
  heat-island anomaly, only annual temperature range.
- **The heat island in the temperatures.** The grid is interpolated from stations; its
  uncertainty is not quantified, and the paper does not say how it represents urban heat.
- **Which factor drives risk.** The principal components prevent it, as the authors note.
- **A hotter climate.** Population-weighted annual means 9.7–11.6 °C.

## What else it holds, unread

The appendix: methods algebra, data sources, PCA loadings, correlation of the 15 variables,
age-specific maps, LAD-level maps, excess fractions. R code is available from the authors.

## Defects

The Discussion gives "37 453 small census areas" (Methods and Results: 34,753) and "60 753
deaths associated with cold" (Results and Table 2: 60,573). No correction or retraction is
listed for the DOI (Crossref's update filter, checked 2026-10-20).

## Access constraints

CC BY 4.0 (the article and Crossref's licence metadata). The publisher's HTML refused
automated access (HTTP 403); the deposited publisher PDF was read.

## Currency

The paper does not change.
