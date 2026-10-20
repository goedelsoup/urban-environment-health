---
name: "Feldbusch, Schneider, Matthies-Wiesler, Matzarakis, Peters, Breitner-Busch & Huber 2025 — Assessing the effectiveness of the heat health warning system in preventing mortality in 15 German cities: a difference-in-differences approach"
description: "Germany's 15 largest cities, May–September 1993–2020, 1.73 million deaths. Difference-in-differences on 'eligible' days (DWD heat-alert days from 2005; days a random forest classes as alert-like before) against other days, before and after the 2005 warning system, adjusted for daily mean temperature, humidity and time; same-day deaths only. City RRs ran from 0.94 (Frankfurt) to 1.09 (Duisburg); pooled at the cities' average characteristics, RR 1.00 (0.98–1.01), and 1.01 (0.98–1.03) in the seven cities whose pre-2005 trends looked parallel. The meta-regression intercept, 0.85 (0.75–0.97), is reported as a protective effect. Full text read from a university repository's copy of the published PDF; appendix not read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.envint.2025.109746
    description: the identifier this entry was added by; the published article
  - kind: url
    value: https://freidok.uni-freiburg.de/dnb/download/270237
    description: a zip from the University of Freiburg repository (FreiDok) holding the published PDF (read; SHA-1 5c8c3af04488e6f57e70f4f0dc673c89a664f4b9) and the appendix as .docx (not read)
---

# Feldbusch et al. 2025

## What it is

Feldbusch H, Schneider A, Matthies-Wiesler F, Matzarakis A, Peters A, Breitner-Busch S,
Huber V. *Environment International* 203:109746, 2025. Peer-reviewed article.

## What was read

The published PDF from FreiDok: abstract, methods, results with Tables 1–2 and Figures 1–2,
discussion and conclusion. Appendix A (the random-forest classification, city tables
A.5–A.40, the parallel-trend plots) was not read.

## What it establishes

- Setting. The German Weather Service (DWD) warning system began in 2005. It warns on a
  forecast perceived temperature with region-specific thresholds adjusted for the last 30
  days, adds an urban heat island for cities over 100,000 and an indoor night model, and
  goes to authorities, care homes and the public. Action plans following the alerts were
  not implemented systematically.
- Data. Daily all-cause deaths in the 15 largest cities (Berlin to Stuttgart),
  May–September 1993–2020, 1,731,269 deaths; DWD station temperature and humidity; official
  alerts 2005–2020, all warning levels pooled.
- Design. "Eligible" days are alert days after 2005 and, before it, days a random forest
  trained on weather classes as days an alert would most likely have been issued. Per city,
  a quasi-Poisson DID compares eligible with non-eligible days before (1993–2004) and after
  (2005–2020), adjusted for daily mean temperature, relative humidity, day of week, year,
  day of year and date, with bootstrap intervals. Deaths are same-day: lags were not modelled.
- Eligible days were alike across eras: median daily mean temperature 24.6 °C before and
  after, maximum 31.6 and 31.8 °C. Mean deaths on eligible days were 31.1 before and 30.5
  after, against 26.9 and 26.6 on other days.
- City results. Six of 15 RRs below 1: Berlin 0.95 (0.91–0.99), Frankfurt 0.94
  (0.88–1.00), Hamburg 0.95 (0.90–1.00); Duisburg 1.09 (1.01–1.18). Pre-2005 trends looked
  parallel in only seven cities (Bremen, Duisburg, Essen, Frankfurt, Hannover, Munich,
  Nuremberg).
- Pooled. With no city characteristics, 0.99 (0.97–1.01), I² 35%. Predicted at the
  cities' average characteristics in the AIC-selected model: 1.00 (0.98–1.01) for all 15,
  1.01 (0.98–1.03) for the seven. The model intercepts, 0.85 (0.75–0.97) and 0.90
  (0.81–0.99), are what the authors report as a "significant but small protective effect".
- Sensitivity. Dropping summer 2003 made the pooled intercepts non-significant for both
  sets; for the seven cities the intercept ran 0.85–0.92 across other checks.

## What it does not establish

- A protective effect at the cities' own characteristics: at their average it is null.
  The intercept is the model's prediction where every selected characteristic is zero; the
  paper does not say they were centred, and zero population and density are no city.
  [inference]
- Effects on later days, or on subgroups or causes: deaths are same-day and aggregated.
- That an alert rather than whatever came with it acted; action plans varied by city and
  were not observed. Nor whether the 2005 step is the warning system rather than another
  change at the time, though eligible days' temperatures were alike across eras.
- The pre-2005 eligible days are model-predicted, not real alerts; alert forecast errors
  after 2005 are not separated.

## What else it holds, unread

Appendix A in the FreiDok zip (.docx): random-forest details (Fig. A.1), parallel-trend plots
(Fig. A.2), city tables of temperature and alerts (A.5–A.19), city RRs (A.20), and the
sensitivity tables (A.21–A.40).

## Defects

No correction or retraction in Crossref (`updates` filter, 2026-10-20). In the text:

- A 15% fall (RR 0.85) is called "small" in the abstract and conclusion.
- The pooled estimate is given as the intercept "which controls for the identified
  meta-variables", without saying at what values; the prediction at their averages is null.
- The stepwise procedure is said to "select the best set of 16 meta-variables", where 16
  is the number of candidates.

## Access constraints

CC BY 4.0, stated in the article. The publisher's site blocked automated reading; the PDF
was read from the repository. Mortality data are confidential.

## Currency

Read 2026-10-20. Data end in 2020.
