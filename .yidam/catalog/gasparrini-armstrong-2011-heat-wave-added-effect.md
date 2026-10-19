---
name: "Gasparrini and Armstrong 2011 — The impact of heat waves on mortality"
description: "A multi-city time-series analysis of 108 US communities, summers 1987–2000 (NMMAPS), separating the mortality risk on heat-wave days into a main effect of the day's temperatures (distributed lag non-linear model, lags to 10 days) and an added effect of the heat being sustained. Across six wave definitions (2 or 4 days above the 97th–99th city percentile) the added effect was 0.2–2.8% against a main effect of 4.9–8.0%, and appeared only after 4 consecutive hot days. Larger added effects reported elsewhere are reproduced only with inflexible temperature or lag models. Author manuscript read in full from PMC."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC3324776
    description: the identifier this entry was added by; the UKPMC funders' author manuscript, read as XML through NCBI E-utilities (Europe PMC refused its copy)
  - kind: identifier
    value: doi:10.1097/EDE.0b013e3181fdcd99
    description: the published article; Crossref metadata only
---

# Gasparrini and Armstrong 2011

## What it is

Gasparrini A, Armstrong B. The impact of heat waves on mortality. *Epidemiology* 2011; 22(1):
68–73. A peer-reviewed observational time-series analysis, funded by the UK Medical Research
Council.

## What was read

The whole author manuscript: abstract, Introduction, Methods, Results, Discussion, Tables 1
and 2 and the figure caption. The figure was not read as an image; the eAppendix (modelling
choices, residuals, the Chicago 1995 prediction and the code) was not read. The published
version was not read.

## What it establishes

- **Data** (Methods). 108 US urban communities from NMMAPS, June–September 1987–2000; daily
  deaths excluding external causes; daily mean temperature as the average of the maximum and
  minimum. Mean summer temperature 12.8 °C (Anchorage) to 33.0 °C (Phoenix).
- **Decomposition** (Methods). In each city, log deaths = main effect of the series of daily
  temperatures (a distributed lag non-linear model, cubic spline with 6 df in temperature,
  natural spline with 5 df in lag, lags 0–10) + added effect of the wave. The main effect is
  the RR between the median heat-wave-day temperature and the 75th percentile of the year's
  temperatures. Pooled by random-effects and multivariate meta-analysis.
- **Wave definitions** (Methods, Results). At least 2 or 4 days above the city's 97th, 98th or
  99th percentile. 90.0 heat-wave days per city over 14 years at the mildest definition, 7.2 at
  the strictest.
- **Main against added** (Table 1). Main effect 4.9% (3.3–6.5) to 8.0% (5.7–10.4) excess
  risk, rising with the percentile. Added effect 0.2–0.7% with no definition's interval
  excluding zero, except at 4 days above the 99th percentile: 2.8% (0.4–5.3). "The
  contribution of the main effect substantially exceeds the added effect during heat wave days
  in all the 6 definitions."
- **Duration** (Results, Figure). Modelled by consecutive days above the 97th percentile: no
  added effect at the start of a wave, a rise after more than 4 uninterrupted days, and a peak
  near 7 days, with wide intervals. 76.3% of heat-wave days fall in a wave's first 3 days.
- **Model dependence** (Table 2, Discussion). The added effect was robust to most changes, but
  rose to 3.6–7.0% when temperature or lag was modelled inflexibly (2 df natural spline, or a
  single lag term). Earlier estimates of 4.3–8.3% (London, Milan, Budapest) and 6.5% (US) are
  of that magnitude and "can be probably explained by the limited flexibility of the functions
  used to account for the main effect".
- **Separability** (Results). Correlation between temperature and wave terms 0.40 and 0.32;
  R² of the wave terms on the main-effect basis 0.63 and 0.56; the authors conclude the two
  effects can be separated.

## What it does not establish

- **Europe.** US cities only, 1987–2000; the authors note air-conditioning prevalence as a
  more robust modifier than socio-economic factors or air pollution.
- **Declared warnings.** Waves are defined statistically from percentiles, not by any warning
  system's declarations.
- **Single events.** An average across cities and waves; an unusual event may depart from it.

## What else it holds, unread

The eAppendix, sections S1–S4: modelling choices, residual and correlation analyses, the
Chicago 1995 prediction, and the R and Stata code.

## Defects

None found. A Crossref query on 2026-10-19 for works updating its DOI returned none.

## Access constraints

The manuscript is in the UKPMC funders' author manuscript collection, marked "available to
download for the purposes of text mining, consistent with the principles of UK copyright
law"; it is not under an open licence. The published article is Wolters Kluwer's.

## Currency

The paper does not change.
