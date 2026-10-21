---
name: "Weinberger et al. 2018 — Effectiveness of National Weather Service heat alerts in preventing mortality in 20 US cities"
description: "Non-external deaths at all ages in 20 US cities, April–October 2001–2006, case-crossover within calendar month on days whose heat index made an alert possible but not certain, adjusted for the day's maximum heat index. Heat alerts overall −0.5% (−2.8 to 1.9); Philadelphia −4.4% (−8.3 to −0.3), 45.1 deaths averted a year if causal; no other city significant. Adding the two previous days' heat index and alerts left the summary materially unchanged; the estimate is for the alert day only. Author manuscript read in full from PMC; supplement not read."
type: paper
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC5970988
    description: the identifier this entry was added by; the NIH author manuscript in PMC (read via NCBI efetch, as Europe PMC's full-text service returned 500)
  - kind: identifier
    value: doi:10.1016/j.envint.2018.03.028
    description: the published article; Crossref metadata only
---

# Weinberger et al. 2018

## What it is

Weinberger KR, Zanobetti A, Schwartz J, Wellenius GA. Effectiveness of National Weather
Service heat alerts in preventing mortality in 20 US cities. *Environment International* 2018;
116: 30–38. A peer-reviewed research article from Brown University and Harvard T.H. Chan
School of Public Health. It precedes the same first author's Medicare study
([Weinberger et al. 2021](weinberger-2021-heat-alerts-medicare-mortality.md)).

## What was read

The whole author manuscript in PMC: abstract, methods, results, discussion, Tables 1–3 and
the figure captions. The supplement (Tables S1–S3, among them the sensitivity estimates and
the seasonal split) was not read; the figures given here for those come from the main text.

## What it establishes

- **Design** (2.1–2.3). National Weather Service heat advisories and excessive heat warnings,
  parsed from NOAA's text products for each city's forecast zone, April–October 2001–2006, in
  20 cities across the US. Deaths are all non-external causes (ICD-10 except V01–Y98) at all
  ages, from NCHS, by county. Case-crossover: the death day against all other eligible days in
  the same calendar month, by conditional logistic regression with the day's maximum heat
  index (linear and quadratic), year, day of week and holidays. Eligible days lie between the
  lowest heat index on which an alert was issued, less 2 °F, and the highest on which none
  was, plus 2 °F; in Philadelphia 90–105 °F, 35.7 days a year, 26% of them with an alert.
  City estimates are pooled by random effects.
- **Overall** (abstract, 3). Heat alerts went with −0.5% (−2.8 to 1.9) in the rate of death.
- **Philadelphia** (3). −4.4% (−8.3 to −0.3), the one city with a significant reduction:
  against about 111 deaths on a typical eligible July day, 4.8 (0.3–9.1) averted per alert and
  45.1 (3.1–84.1) a year, if the association is causal. The authors point to Philadelphia's
  heat response plan.
- **Prior days** (2.3, 3). In a sensitivity analysis the model also took the maximum heat
  index and the presence of an alert on each of the two days before the death day; the summary
  estimate was not materially different. So were alerts restricted to excessive heat warnings
  (six cities) and to alerts not later cancelled.
- **Season** (3). April–July 0.1% (−2.8 to 3.1); August–October −2.8% (−6.0 to 0.5), with no
  consistent trend city by city.
- **City characteristics** (3, Fig. 3). Effectiveness was not associated with mean heat
  index, air-conditioning prevalence, share aged 65 and over, or share of alerts that were
  warnings rather than advisories.

## What it does not establish

- Protection on a later day of an alert. Every estimate is for the day the alert is in
  force; the prior-day terms adjust it and are not reported as effects of their own in the
  main text.
- Protection on the hottest days: days above the highest heat index without an alert (plus
  2 °F) are left out by design, and the authors say the result may not generalise to them.
- The effect of the alert as opposed to a city's response plan; the plans of 18 cities were
  not known.
- Whether averted deaths are displaced by days or weeks.

## What else it holds, unread

Supplementary Tables S1 (forecast zones, counties and weather stations), S2 (sensitivity
analyses, including the prior-day model) and S3 (the seasonal split by city).

## Defects

- Crossref lists no correction or update (checked 2026-10-21).
- The discussion gives Philadelphia's per-alert interval as 0.3–9.0, the results 0.3–9.1.

## Access constraints

Elsevier's article is under its own user licence; the PMC author manuscript is free to read
and marked as available for text mining.

## Currency

The data end in 2006. The Medicare study of 2006–2016
([Weinberger et al. 2021](weinberger-2021-heat-alerts-medicare-mortality.md)) is the later
national test, for people 65 and over only.
