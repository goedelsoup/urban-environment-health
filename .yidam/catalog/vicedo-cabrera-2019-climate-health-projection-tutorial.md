---
name: "Vicedo-Cabrera, Sera & Gasparrini 2019 — Hands-on tutorial on a modeling framework for projections of climate change impacts on health"
description: "A methods tutorial for projecting temperature-related mortality under climate scenarios, worked on London 1990–2012 with five climate models. It names log-linear extrapolation of the exposure–response curve beyond the observed temperature range, as natural cubic splines give, as a viable method, and states that this rests on strong assumptions about risk over an unobserved range and is a main source of uncertainty. Full text read from Europe PMC; figures and R code not read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC6533172
    description: the identifier this entry was added by; Europe PMC's open-access full text (read)
  - kind: identifier
    value: doi:10.1097/EDE.0000000000000982
    description: the published article; metadata only
---

# Vicedo-Cabrera, Sera & Gasparrini 2019

## What it is

Vicedo-Cabrera AM, Sera F, Gasparrini A. Hands-on tutorial on a modeling framework for
projections of climate change impacts on health. *Epidemiology* 2019; 30(3): 321–329. A
peer-reviewed methods tutorial from the group behind the MCC network's temperature–mortality
curves. Its London example is illustrative, not a finding to carry.

## What was read

The full text from Europe PMC: introduction, the illustrative example, each tutorial section
(exposure–response estimation, climate projections, extrapolation, ensemble estimates and
uncertainty, complex scenarios) and the conclusions, with figure captions. The figures and
the supplementary R code and data were not read.

## What it establishes

- **Extrapolation is needed** ("Extrapolation of Exposure–Response Curves"). Future
  temperatures "can extend further than the region of the estimated exposure–response curve",
  so projections need "an additional step consisting in the extrapolation of the
  exposure–response beyond the observed boundaries", which "implies the adoption of additional
  assumptions on the hypothetical shape of the association over the unobserved range".
- **The method it uses** (same section; Figure 5 caption). "A viable method is based on a
  log-linear extrapolation of the curve beyond the observed boundaries", which a natural cubic
  spline ensures; with other functions the step "can be more problematic". On the heat side
  of a curve rising at its edge, this extends the rise rather than holding risk flat.
- **Its status** (same section; "Ensemble Estimates"). This "entails a series of strong
  assumptions": that the curve will not change, and "that the extrapolation represents
  appropriately the risk over the unobserved range". Extrapolation "constitutes an important
  source of uncertainty", and uncertainty arises mainly from the exposure–response function,
  "especially regarding the range over which we extrapolated the curve", and from climate
  projections.

## What it does not establish

- **The true shape beyond the observed range.** No data are shown above the observed maximum;
  the extrapolation is an assumption, as the authors say.
- **A comparison with holding risk flat.** The tutorial does not compute a capped
  alternative, so the size of the difference between the two choices is not given.
- **Any urban-heat-island assessment.** It concerns climate projections in one city.

## What else it holds, unread

Figures 1–6 (the London curves, projected temperatures and excess mortality) and the R code
and data supplement.

## Defects

None found in the text read. No correction or retraction is listed for the DOI (Crossref's
update filter, checked 2026-10-20).

## Access constraints

CC BY-NC 4.0 (Crossref licence metadata; Lippincott Open Access).

## Currency

The paper does not change; projection practice since 2019 is not covered by it.
