---
name: "Brunekreef et al. 2021 — HEI Research Report 208: the ELAPSE project in full"
description: "The Health Effects Institute's full report of ELAPSE (Research Report 208, September 2021). Appendix 2 Table P13: delaying the start of follow-up to 2000, 2005 or 2008, so the 2010 exposure sits closer to the years followed, lowers the natural-cause mortality HR per 5 µg/m³ PM2.5 from 1.130 to 1.120, 1.084 and 1.058 (1.025–1.093). Figure P24 gives per-cohort HRs as an image only; most point estimates are positive. Main report text and Appendix 2 read from the HEI site."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 3650
location:
  - kind: identifier
    value: pmc:PMC9476567
    description: the identifier this entry was added by; Europe PMC holds no open-access text
  - kind: url
    value: https://www.healtheffects.org/publication/mortality-and-morbidity-effects-long-term-exposure-low-level-pm25-bc-no2-and-o3-analysis
    description: HEI publication page, from which the report and appendices were downloaded
  - kind: url
    value: https://www.healtheffects.org/system/files/brunekreef-rr-208-report_0.pdf
    description: main report, 150 pp. (read in part), SHA-1 ad57bc9fdf8240c0d5003e9dd1ed1b240fe5bc28
  - kind: url
    value: https://www.healtheffects.org/system/files/brunekreef-rr-208-additional-materials-2_0.pdf
    description: Appendix 2, pooled-cohort results, 129 pp. (read in part), SHA-1 2e3db33b1671e4fa4d9c1aa287789f72159f85fd
---

# Brunekreef et al. 2021 (HEI Research Report 208)

## What it is

Bert Brunekreef, Maciej Strak, Jie Chen, Zorana J. Andersen, Richard Atkinson and 38
co-authors, *Mortality and Morbidity Effects of Long-Term Exposure to Low-Level PM2.5, BC, NO2,
and O3: An Analysis of European Cohorts in the ELAPSE Project*. Research Report 208. Boston,
MA: Health Effects Institute, September 2021. ISSN 2688-6855 (online). It includes a
Commentary by HEI's Low-Exposure Epidemiology Studies Review Panel. HEI reports are reviewed
by that panel rather than by a journal. Its pooled cohort is the same 325,367 participants,
with the same main HR, as the BMJ paper
([Strak et al. 2021](strak-2021-elapse-pm25-mortality.md)).

## What was read

From the main report, the front matter, the contents, and the pooled-cohort sensitivity
section ("Sensitivity analyses", pp. 34–35). From Appendix 2, Table P13 (p. 54) and
Figure P24 (p. 57). Figure P24 is an image, and its values were read by eye from the
rendered page. The text of Appendices 1, 3 and 4 was searched for any numeric
per-cohort table, and none was found. The rest of the report was not read, including the
HEI Commentary, the administrative-cohort results, the morbidity results and the
mechanistic chapters.

## What it establishes

- **Delayed start of follow-up** (Appendix 2, Table P13). The main model was refit with
  follow-up starting in 2000, 2005 or 2008 rather than at each baseline. The model was
  adjusted for cohort, age, sex, baseline year, smoking, BMI, marital status, employment and
  2001 neighbourhood income. HR for natural-cause mortality per 5 µg/m³ PM2.5:

  | Start of follow-up | Subjects | Person-years | Deaths | HR (95% CI) |
  |---|---|---|---|---|
  | baseline (main) | 325,367 | 6,339,553 | 47,131 | 1.130 (1.106–1.155) |
  | 2000 | 316,410 | 4,397,789 | 39,505 | 1.120 (1.094–1.147) |
  | 2005 | 304,177 | 2,917,358 | 29,767 | 1.084 (1.054–1.114) |
  | 2008 | 294,835 | 2,019,793 | 21,891 | 1.058 (1.025–1.093) |

  NO2 per 10 µg/m³ falls from 1.086 to 1.060, and BC per 0.5×10⁻⁵/m from 1.081 to 1.055. The
  O3 HR (per 10 µg/m³) is below 1 throughout and rises from 0.896 to 0.935. [verified] The
  report describes the delayed starts as making "the exposure more closely represent[] exposure
  during most of the follow-up time". It finds HRs "smaller than in the main analysis though
  still statistically significant". (main report p. 34) [verified]
- **When deaths fell** (main report p. 34). Of all deaths, 33% occurred in 2010–2017,
  63% in 2005–2017 and 84% in 2000–2017. [verified]
- **Cohort exclusion and adjustment** (main report p. 35). HRs were "robust when individual
  cohorts were excluded… especially for PM2.5" (Figure P23). Leaving out cohort adjustment
  gave smaller but still significant PM2.5, BC and NO2 estimates. Alternative methods of
  adjusting for differences between cohorts gave very similar estimates (Figure P22).
  [verified]
- **Per-cohort estimates** (Appendix 2, Figure P24; main report p. 35). The report says "in
  most cohorts a positive association with PM2.5, NO2, and BC was found". [verified] The PM2.5
  panel, read by eye, places the point estimates roughly as follows. The pooled estimate is
  about 1.13. DCH, DNC and CEANS lie near 1.15–1.17, and VHM&PP near 1.10. E3N and EPIC-NL
  lie near 1.04–1.07, and HNR near 1.5 with a wide interval. KORA is the one cohort below 1,
  near 0.8, with an interval spanning 1. These are approximations from a plot, not reported
  values. [inference]

## What it does not establish

- **Why the delayed-start HRs fall.** A later start puts the 2010 exposure closer to the
  years followed. It also drops early deaths and leaves an older, surviving population with
  fewer person-years. The table cannot separate these. [inference]
- **Numeric per-cohort HRs or confidence intervals.** None were found in the text read.
- **A delayed-start analysis on baseline-year exposure.** Table P13 uses the 2010 exposure
  only.

## What else it holds, unread

The HEI Review Panel's Commentary. The administrative-cohort analyses (Appendix 3), including
MAPLE-based exposure and threshold model fits. Incidence analyses of stroke, coronary events,
asthma and COPD. Traffic-noise adjustment (Table P21), multiple imputation (Table P15) and
measurement-error analyses (Tables P19–P20).

## Defects

- Figure P24 gives per-cohort estimates only as a forest plot, with no table. Any value taken
  from it is approximate.
- The Appendix 2 caption of Figure P25 reads "mortlaity". This is cosmetic.

## Access constraints

The report is © 2021 Health Effects Institute and is free to download from the HEI site.
No open licence was found on the report itself. Some figures are adapted from CC BY-NC-ND 4.0
papers and are marked as such. Europe PMC indexes it (PMC9476567) without open-access text.

## Currency

A final report published in September 2021, so it is unlikely to change. ttl_days is 3650.
