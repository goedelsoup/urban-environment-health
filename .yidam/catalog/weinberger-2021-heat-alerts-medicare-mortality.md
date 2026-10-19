---
name: "Weinberger et al. 2021 — Heat warnings, mortality, and hospital admissions among older adults in the United States"
description: "Medicare beneficiaries 65+ in 2,817 US counties, 2006–2016: 92,029 days under a National Weather Service heat advisory or excessive heat warning, each matched to a day without one in the same county and month within ±2 °F of daily maximum heat index. All-cause mortality on alert days, RR 1.005 (0.997–1.013); hospital admissions for fluid and electrolyte disorders 1.040 (1.015–1.065) and heat stroke 1.094 (1.038–1.152). Only 54.6% of alert days could be matched, the hottest least often. Author manuscript read in full from PMC; supplement not read."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC11549953
    description: the identifier this entry was added by; the NIH author manuscript in PMC (read)
  - kind: identifier
    value: doi:10.1016/j.envint.2021.106834
    description: the published article; Crossref metadata only
---

# Weinberger et al. 2021

## What it is

Weinberger KR, Wu X, Sun S, Spangler KR, Nori-Sarma A, Schwartz J, Requia W, Sabath BM, Braun
D, Zanobetti A, Dominici F, Wellenius GA. Heat warnings, mortality, and hospital admissions
among older adults in the United States. *Environment International* 2021; 157: 106834. A
peer-reviewed observational study funded by the NIH, US EPA, Wellcome Trust and Harvard; two
authors declare consulting for the Health Effects Institute, one a visiting role at Google.

## What was read

The NIH author manuscript, fetched from NCBI because Europe PMC's full-text service returned
an error: abstract, Introduction, Methods, Results, Discussion. Tables 1–3 and Figures 1–3
were read through the text that reports them. The supplement (heat-index construction, lagged
covariate estimates, R code, re-matched datasets) was not read.

## What it establishes

- **The declared episode** (Introduction; Methods). NWS regional offices issue heat advisories
  and excessive heat warnings from forecast heat index, typically at a forecast maximum above
  100 °F (37.8 °C) in the north and 105 °F (40.6 °C) in the south, with forecaster discretion.
  Alerts are issued by forecast zone; each county took its most populous zone's record.
- **Design** (Methods). Each alert day was matched 1:1 to a non-alert day in the same county
  and month, within ±2 °F of observed daily maximum heat index (PRISM, 4 km, population
  weighted) and not within three days of an alert. Conditional Poisson by county, adjusted for
  year, day of week, holidays and heat index at lags 1 and 2.
- **Coverage** (Results). 168,604 alert days in 2,837 counties; 92,029 (54.6%) matched in 2,817
  counties holding 94% of the US population. Matched alert days were cooler and earlier in the
  season than unmatched ones. 275,653 deaths in the analysis.
- **Mortality** (Results; Table 2). All-cause mortality on alert days against matched days, RR
  1.005 (0.997–1.013). Robust to same-day heat index, PM2.5 and ozone, to restriction to days
  of 100 °F or more, to excessive heat warnings only, and to ten re-matchings.
- **Admissions** (Table 2). Fluid and electrolyte disorders 1.040 (1.015–1.065); heat stroke and
  other external causes 1.094 (1.038–1.152); no association for five other heat-linked causes.
- **Heat itself** (Table 3). On the same days and counties, days averaging 100.8 °F against
  matched days at least 5 °F cooler (88.3 °F) had all-cause mortality RR 1.011 (1.005–1.016),
  so the population did respond to heat.

## What it does not establish

- **An episode effect separate from the alert's own effect.** Being declared could mark worse
  conditions and also prompt protective behaviour; the design measures the net of the two.
- **The hottest days.** Those were least often matched; the authors say results may not apply.
- **Cause-specific mortality, or anyone under 65.** All-cause deaths in Medicare only.
- **Heterogeneity by county,** including cities where an alert triggers cooling centres and
  outreach; earlier single-city studies (Philadelphia, Montreal, Hong Kong) found small
  decreases.
- **Europe.** US National Weather Service alerts only.

## What else it holds, unread

The supplement: heat-index construction (Appendix A), core R code (Appendix B), lagged-covariate
estimates (Table S1) and the ten re-matched datasets (Figure S1).

## Defects

The Results print the mortality CI as "(RR: 1.005 [95% CI: 0.997, 1.013)", missing its closing
bracket. A Crossref query on 2026-10-19 for works updating its DOI returned none.

## Access constraints

CC BY-NC-ND 4.0, as the manuscript and Crossref state. Medicare data are available only
through the Centers for Medicare and Medicaid Services.

## Currency

The paper does not change. A European study comparing declared and undeclared days at matched
temperature would move the question it bears on.
