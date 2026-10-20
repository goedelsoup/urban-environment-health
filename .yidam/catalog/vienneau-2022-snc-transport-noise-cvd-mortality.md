---
name: "Vienneau et al. 2022 — road, railway and aircraft noise and cardiovascular mortality, with night intermittency and event counts (Swiss National Cohort, 4.1 million adults, 2001–2015)"
description: "Nationwide administrative cohort of 4,136,220 Swiss adults aged 30+ followed 2001–2015 (277,506 CVD and 109,570 IHD deaths), time-varying façade Lden by source in one model with PM2.5 and area SEP, no lifestyle data. Road Lden and IHD mortality HR 1.034 (1.027–1.042) per 10 dB, rising from about 52 dB. Adding night intermittency or night event count, both pooled across sources, left road HR at 1.033 and 1.035; intermittency was associated on its own, event count was not. Publisher PDF and supplement read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.envint.2021.106974
    description: the identifier this entry was added by; publisher record, Environment International 158:106974
  - kind: url
    value: https://edoc.unibas.ch/server/api/core/bitstreams/da2bce5d-204a-4db7-8f83-127a6af4fcf9/content
    description: publisher PDF (9 pages; read) from the University of Basel repository, edoc.unibas.ch/90992, SHA-1 9abf956a38431a95552b7ac720b0a6d27329dc60
  - kind: url
    value: https://ars.els-cdn.com/content/image/1-s2.0-S0160412021005997-mmc1.docx
    description: supplement (Tables S1–S6, Figures S1–S5; Tables S4 and S5 read), SHA-1 fc6c4dfd8dcfa20ad66f983b726d557d1dbbdf73
---

# Vienneau et al. 2022 (Swiss National Cohort, transport noise and CVD mortality)

## What it is

Danielle Vienneau, Apolline Saucy, Beat Schäffer and colleagues, with Martin Röösli as senior
author, for the SNC study group: "Transportation noise exposure and cardiovascular mortality:
15-years of follow-up in a nationwide prospective cohort in Switzerland", *Environment
International* 158: 106974, 2022 (received 6 July 2021, accepted 6 November 2021).
Peer-reviewed. Crossref lists no correction. It extends Héritier et al. 2017 (same cohort,
follow-up to 2008, baseline exposure only).

## What was read

The whole publisher PDF, from the repository copy. In the supplement, Table S4 (Models 0, 3b,
4.1 and 4.2) and Table S5 (hazard ratios by quartile of night intermittency and event count).
Table 2 was read from a scrambled text layer and its Model 3 column checked against the text
and against Table S4.

## What it establishes

- **Design.** The Swiss National Cohort links censuses to death and emigration registries.
  4,136,220 adults aged 30+ on 1 January 2001 were followed to 2015: 56 million person-years,
  mean 13.4 years. Follow-up is split into three 5-year sub-cohorts. Exposure is set at each
  sub-cohort's start from SiRENE noise models for 2001 and 2011, at the most exposed façade
  and floor of the dwelling. For 2006 it is reconstructed from moving history.
- **Model.** Cox regression with age as time scale, stratified by sex and period. Road, rail
  and aircraft Lden are in one model, adjusted for civil status, education, mother tongue,
  nationality, local, community and regional SEP, unemployment, and PM2.5 in quartiles (2010
  land-use model). No smoking, alcohol, activity or body mass.
- **Road noise and IHD mortality.** 109,570 deaths (ICD-10 I20–I25). HR 1.034 (1.027–1.042)
  per 10 dB road Lden in the main model, 1.033 (1.025–1.042) with NO2 instead of PM2.5. MI
  mortality (34,200 deaths) 1.043 (1.029–1.058). All CVD 1.029 (1.024–1.034). Mean road Lden
  54.3 dB (SD 8.2); 1.4% of values censored at 35 dB.
- **Shape.** Splines (3 df) show road noise and IHD mortality rising only from about 52 dB,
  whereas CVD and MI mortality rise linearly from below 40 dB.
- **Night eventfulness.** Two metrics, both for all transport sources combined at the
  assigned façade point: the intermittency ratio at night (23:00–07:00; mean 69.7%) and the
  count of night events standing 3 dB above background (mean 171). Adding either one left road
  Lden and IHD at 1.033 (1.025–1.041) with intermittency and 1.035 (1.025–1.046) with event
  count. Variance inflation factors were under 2.6.
- **Intermittency on its own.** Against the lowest quartile, intermittency went with IHD
  mortality at 1.019, 1.022 and 1.027 in the second to fourth quartiles. Event count gave
  0.997, 0.988 and 0.996: no pattern.
- **Modifiers.** Road–IHD was 1.052 (1.041–1.062) in men and 1.014 (1.003–1.026) in women
  (interaction p<0.0001). By age it was 1.101 (1.081–1.121) at 30–64, 1.028 at 65–79 and
  1.009 (0.995–1.022) at 80+. It held across the three 5-year sub-cohorts.

## What it does not establish

- It does not split eventfulness by source. Road events and rail or aircraft events are
  pooled, so whether road noise's timing adds risk beyond its level is untested here.
- Mortality is not incidence. 3.4% per 10 dB for IHD death is below the 8% for incidence and
  sits beside the Scandinavian pooled incidence estimate. Without lifestyle data, residual
  confounding by smoking is open, though the authors cite Danish results where lifestyle
  adjustment lowered estimates.
- It tests no mediator. Sleep and stress appear only in the discussion.
- Air pollution is a single 2010 surface, not time-varying.

## What else it holds, unread

Supplement Tables S1–S3 and S6 (exclusions, death counts by cause, all mentions of death,
absolute excess risk by age and sex) and Figures S1–S5 (correlations, splines for other
outcomes, model sequences, sub-cohort and age-sex estimates).

## Defects

- The text says the IHD–road risk began "around the guideline limit of 52 dB"; the Figure 1
  legend gives the road guideline as 53 dB.
- Methods and the supplement's notes say intermittency and event count entered "in
  quintiles"; Table S5 reports quartiles Q2–Q4.
- Table S5's confidence intervals are implausibly narrow for categorical contrasts: IHD
  intermittency Q4 1.027 (1.026–1.028) on 109,570 deaths, while the per-10 dB Lden HRs in the
  same models have intervals several times wider. One interval excludes its own estimate:
  CVD event count Q3 0.990 (0.998–0.990). The quartile estimates cannot be taken at their
  stated precision.
- The text cites "Models 4.1 and 4.1 vs. Model 3" for 4.1 and 4.2.
- Local SEP is said to enter in quartiles (covariates section, Table 1 note) and in
  quintiles (model description, Table 2 and Table S4 notes).

## Access constraints

CC BY-NC-ND 4.0, gold open access. ScienceDirect served a captcha and was not used; the
publisher PDF came from the University of Basel repository, the supplement from Elsevier's
public file store.

## Currency

Retrieved 2026-10-20. A later SNC analysis that splits night events by source would supersede
the eventfulness result here.
