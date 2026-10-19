---
name: "Chen et al. 2023 — Long-term exposure to low-level PM2.5 and mortality: investigation of heterogeneity by harmonizing analyses in large cohort studies in Canada, United States, and Europe"
description: "MAPLE (CanCHEC), Medicare and the six ELAPSE administrative cohorts re-analysed at ages 65+, with one satellite-derived PM2.5 surface, matched confounder sets and all-cause mortality. Per 5 µg/m³: MAPLE 1.039 (1.032–1.046), Medicare 1.025 (1.021–1.029), ELAPSE 1.041 (1.014–1.069), against 1.041, 1.032 and 1.058 originally; harmonization barely cut between-study variance. In ELAPSE the harmonized exposure gave a similar pooled HR to the original exposure but moved single cohorts both ways; the full 30+ population gave higher HRs than 65+. A common eSCHIF rises from the lowest level, 3.7 µg/m³. Full text read from Europe PMC; supplement not read."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC10691665
    description: the identifier this entry was added by; Europe PMC's open-access full text (read)
  - kind: identifier
    value: doi:10.1289/EHP12141
    description: the published article; Crossref metadata only
---

# Chen et al. 2023

## What it is

Chen J, Braun D, Christidis T, Cork M, Rodopoulou S, Samoli E, Stafoggia M, Wolf K, Wu X,
Yuchi W, et al., Burnett RT, Hoek G, Dominici F, Brauer M, Brunekreef B. Long-term exposure to
low-level PM2.5 and mortality: investigation of heterogeneity by harmonizing analyses in large
cohort studies in Canada, United States, and Europe. *Environmental Health Perspectives* 2023;
131(12): 127003. A peer-reviewed observational re-analysis, conducted under contract to the
Health Effects Institute (funded by the US EPA and motor vehicle and engine manufacturers);
the authors declare no competing interests.

## What was read

The full text: abstract, Introduction, Methods, Results, Discussion and Conclusions, Tables 1
and 2, and the figure captions. Figures 1–3 were read by caption and text only. The supplement
(Tables S1–S3, Figures S1–S2), which holds the exposure-model comparison and tau-squared, was
not read; its results are taken as the text states them.

## What it establishes

- **Design** (Methods). Three administrative studies harmonized to ages 65+, all-cause
  mortality and one PM2.5 surface (1 × 1 km, satellite AOD with chemical transport and ground
  monitors; V4.NA.02.MAPLE and V4.EU.02), with four nested confounder models; Model 4 (age,
  sex, year, individual and area SES, large-region indicator) is the main one. Exposure stayed
  assigned as in each original study: a 10-year moving average at postal code in MAPLE, the
  calendar year at ZIP code in Medicare and at the address in ELAPSE.
- **The ELAPSE arm is not Strak's eight cohorts** (Methods). It is the six administrative
  cohorts (Belgium, Denmark, the Netherlands, Norway, Switzerland, nationwide; Rome, citywide),
  28 million adults 30+, without individual lifestyle data, meta-analysed by random effects.
- **Harmonized estimates** (Table 2; per 5 µg/m³, Model 4, 65+, all-cause). MAPLE 1.039
  (1.032–1.046); Medicare 1.025 (1.021–1.029); ELAPSE 1.042 (1.015–1.069). The original
  reports gave 1.041, 1.032 and 1.058 (1.022–1.095). Between-study variance fell only slightly
  (Results, by tau-squared in Figure S1).
- **Exposure model** (Results; Discussion). In ELAPSE the harmonized satellite surface "yielded
  comparable HRs" overall to the original ELAPSE exposure, but HRs rose in the Belgian, Danish
  and Dutch cohorts and fell in the Norwegian and Swiss. The authors attribute this to
  Europe-wide models averaging out national variation.
- **Age** (Table 2). ELAPSE full population (30+) 1.064 (1.021–1.108) against 1.042 at 65+;
  MAPLE was the same at both ages. The authors have no clear explanation; competing risk in the
  elderly is one they cite.
- **Covariates** (Table 2, Figure 1). Model 1 HRs ran from 0.954 (CanCHEC) upward; SES and
  regional adjustment moved them differently by cohort. Single ELAPSE cohorts ranged from
  1.006 (Belgian) to 1.095 (Danish) in Model 4.
- **Outcome definition** (Table 2). All-cause and natural-cause HRs differed little; under 4%
  of deaths at 65+ were non-natural.
- **Shape** (Figure 3). Cohort curves differed (sigmoidal in Medicare and Switzerland,
  supralinear in Denmark and Norway). The common eSCHIF rose monotonically from 3.7 µg/m³,
  steepest from 7 to 9, and was dominated by Medicare (weight 0.444) at low concentrations.
- **Cohort type** (Discussion). The MAPLE and ELAPSE reports found smaller estimates in the
  administrative cohorts than in cohorts with individual lifestyle data.

## What it does not establish

- **The Strak eight-cohort estimate.** None of those cohorts is re-analysed here.
- **Why the studies still differ.** The authors list the remaining differences (exposure
  window, geocoding scale, covariate definitions, the time axis, PM2.5 composition) without
  apportioning the heterogeneity among them.
- **A threshold.** The common curve shows risk down to 3.7 µg/m³ with wide uncertainty below
  7; nothing is measured below the cohorts' 2.5th percentiles.
- **Lifestyle confounding.** No smoking or other lifestyle data; the authors rely on indirect
  adjustment reported elsewhere.

## What else it holds, unread

The supplement: confounder sets by cohort (Table S1), full-population characteristics (S2),
the original-against-harmonized exposure HRs (S3), tau-squared (Figure S1) and per-cohort
curves (S2).

## Defects

The abstract gives ELAPSE as 1.041 (1.014, 1.069), which is Table 2's natural-cause value;
the all-cause main estimate is 1.042 (1.015, 1.069). The Results count "more than 106 million
participants" where the abstract counts 81 million, without saying the first includes the
full-age populations. The eSCHIF's added term is written "γ log (z/γ+1)", where the model
equation has δ in the denominator. A Crossref query on 2026-10-19 for works updating its DOI
returned none.

## Access constraints

Public domain, as EHP content is; reuse to be acknowledged. The cohort data cannot be shared.

## Currency

The paper does not change. A re-analysis of the ELAPSE eight pooled cohorts on the harmonized
exposure would move the question it leaves open.
