---
name: "Urban, Huber, Henry, Plaza, Tušlová, … Gasparrini 2025 — The effectiveness of heat prevention plans in reducing heat-related mortality across Europe"
description: "MCC and COST PROCLIAS: 102 cities in 14 European countries, May–September 1990–2019. Warm-season temperature–mortality curves were fitted per city in 3-year subperiods and pooled in a longitudinal meta-regression with a national heat prevention plan (HPP) indicator and region-specific linear time trends. With a plan, RR at the 99th percentile was 1.27 (1.22–1.31) against 1.41 (1.35–1.46) without; heat-attributable deaths on days above the 95th percentile fell 25.2% (19.8–31.9), 1.8 (1.3–2.4) per 100,000 a year. Excluding summer 2003, the fall was 15.2% (4.1–23.7). No difference by region or plan class. Full text read from Europe PMC."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC12724396
    description: the identifier this entry was added by; Europe PMC's open-access full text (read)
  - kind: identifier
    value: doi:10.1088/1748-9326/ae2775
    description: the published article; Crossref metadata only
---

# Urban et al. 2025

## What it is

Urban A, Huber V, Henry S, Plaza NP, Tušlová L, Dasgupta S, Masselot P, … Sera F, Armstrong
B, Gasparrini A, for COST Action PROCLIAS and the MCC Collaborative Research Network.
*Environmental Research Letters* 20:124071, published December 2025. Peer-reviewed article.

## What was read

The full text from Europe PMC: abstract, methods, results with Table 1, discussion,
limitations and data statement. The supplement (Tables S1–S6, Figures S1–S5, including the
plan scores, implementation years and model comparison) was not read.

## What it establishes

- Data. Daily all-cause or non-external deaths and station daily mean temperature for 102
  cities in 14 countries (Finland, Sweden, UK; Czechia, Poland, Romania, Serbia; France,
  Germany, Netherlands, Switzerland; Italy, Portugal, Spain), May–September, 1990–2019 with
  spans differing by country. The year each country implemented a national heat prevention
  plan (a heat-health warning system with or without an action plan) came from national
  experts, and each plan was scored on eight WMO/WHO core elements weighted by an expert
  elicitation and grouped into three classes.
- Design. Stage 1: per city and 3-year subperiod, a quasi-Poisson DLNM over 10 days of lag.
  Stage 2: a multilevel longitudinal meta-regression of those curves on a plan indicator and
  region × linear time, with city random intercepts and slopes. Stage 3: city curves with the
  indicator as observed (factual) and set to 0 (counterfactual), and the heat-attributable
  fraction on days above each city's 95th percentile of summer temperature.
- Trends. RR at the 99th percentile against the minimum-mortality temperature fell from 2.03
  to 1.48 in Southern and 1.58 to 1.34 in Western Europe between 1990–1992 and 2017–2019, and
  rose from 1.09 to 1.32 in Northern and 1.27 to 1.45 in Eastern Europe.
- Plan effect. Likelihood-ratio p < 0.001. Pooled RR99 predicted for 2015 was 1.41
  (1.35–1.46) without a plan and 1.27 (1.22–1.31) with one. Heat-attributable deaths fell
  25.2% (19.8–31.9), 1.8 (1.3–2.4) per 100,000 a year, 14,551 (10,118–19,072) in all.
- By region (Table 1): Northern 33.2%, Eastern 29.6%, Western 29.2%, Southern 11.9% (6.9–16.6).
  By country from 10.0% (Portugal) and 11.6% (Italy) to 43.0% (Finland); Sweden's interval
  spans zero. Differences by region (p = 0.44) and by plan class (p = 0.19) were not
  significant, though the southern plans scored highest and Swedish, Finnish, Czech and
  Polish plans, alerts without follow-up actions, scored lowest.
- Sensitivity. Without summer 2003 the reduction was 15.2% (4.1–23.7).

## What it does not establish

- The effect of an alert on its day. The comparison is of curves before and after a national
  plan began, not of alert days against matched non-alert days at the same temperature.
- That the plan, rather than what else changed at the same time, lowered the curve. The
  indicator is a step in a country's subperiods, against a linear trend per region. Most
  plans began after 2003, and dropping that one summer cuts the estimate from 25% to 15%.
  The authors note that linear regional trends may miss local ones, and that air
  conditioning is not modelled.
- That more developed plans protect more: plan class made no significant difference, and
  the plans scored are national, not checked against what each city did.
- Anything outside cities, or for days cooler than each city's 95th percentile.

## What else it holds, unread

The supplement: HPP catalogue and scores for 34 countries or regions, implementation years,
the six meta-regression models compared (Table S4), RR99 by scenario (Table S5) and by class
(Table S6), and the 2003-excluded sensitivity (Figure S5). Stage-1 coefficients and R code
are announced on GitHub (urbanales/MCC-HEWS) and Zenodo (10.5281/zenodo.17507283).

## Defects

No correction or retraction in Crossref (`updates` filter, 2026-10-20). In the text:

- The plan indicator is defined as "0 if its implementation occurred earlier or in the first
  year of the subperiod in which the HPP started, and 1 otherwise", which read literally
  codes subperiods after implementation as 0. The results treat 1 as having a plan.
- The Northern Europe reduction's interval is 20.6–52.5% in the text and 20.7–52.5% in
  Table 1.

## Access constraints

CC BY 4.0, stated in the article. Mortality data are under MCC data-sharing agreements and
not public.

## Currency

Read 2026-10-20. Data end in 2019, so the 2022 and later summers are outside it.
