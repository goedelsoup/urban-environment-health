---
name: "Osborne et al. 2020 — transportation noise, amygdalar activity, arterial inflammation and cardiovascular events (Boston, 498 adults)"
description: "Retrospective cohort of 498 adults without CVD or active cancer imaged by 18F-FDG-PET/CT at Massachusetts General Hospital in 2005–2008, 84% with prior cancer. Transportation noise (road and aircraft together, 24-h average, from a 2014 US DOT map in 5 dBA bins) went with amygdalar activity (standardized β 0.112 per 5 dBA) and with 40 MACE over a median 4.06 years (HR 1.341 per 5 dBA, age and sex adjusted). A serial noise → amygdala → arterial inflammation → MACE path, fitted by logistic-regression mediation, was put at 12–26% of the association. Full text and supplement read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1093/eurheartj/ehz820
    description: the identifier this entry was added by
  - kind: url
    value: https://pmc.ncbi.nlm.nih.gov/articles/PMC7006229/
    description: PMC full text, HTML (read); Europe PMC holds the record (PMC7006229) without open-access XML
  - kind: url
    value: https://pmc.ncbi.nlm.nih.gov/articles/instance/7006229/bin/ehz820_supplementary_materials.zip
    description: supplement (methods, Tables S1–S6, Figures S1–S3; read), SHA-1 9f4d53e15f4d63af895e6dd60e67dde0ce30a0dd
---

# Osborne et al. 2020 (noise, amygdala and MACE)

## What it is

Michael T. Osborne, Azar Radfar (co-first), and colleagues, with Ahmed Tawakol as
corresponding author: "A neurobiological mechanism linking transportation noise to
cardiovascular disease in humans", *European Heart Journal* 41(6): 772–782, 2020 (online
26 November 2019). Peer-reviewed. Crossref lists no correction.

## What was read

The full text, Tables 1–3 and the figure legends, from the PMC HTML. The supplement was read:
the methods, the noise and covariate sources, Tables S1–S6, and the legends of Figures S1–S3.
The supplementary figures themselves were not viewed.

## What it establishes

- **Design** (Methods). The cohort is retrospective and single-centre. Of 6,088 people imaged
  by 18F-FDG-PET/CT at MGH in 2005–2008, mostly for cancer surveillance, 498 were included.
  They had no CVD, and either no prior cancer or remission for at least a year before imaging
  and through follow-up. Median age was 55, 42% were male, and 84.3% had prior cancer. Brain
  images good enough to measure amygdalar activity were available for 280. [verified]
- **Exposure** (Methods; supplement). A 24-hour equivalent level at the home address, from
  the US Department of Transportation road and aviation noise map. Road and aircraft noise are
  combined, with no night weighting. The data are for 2014, in 5 dBA bands from <35 to >70.
  The cohort's median band was 35–40 dBA, and 12.7% were above 55. [verified]
- **Noise and MACE** (Table 3). Forty MACE were adjudicated over a median 4.06 years: 18
  myocardial infarctions, 10 unstable angina, 8 strokes and 4 peripheral revascularizations.
  Per 5 dBA, the HR was 1.341 (1.147–1.567), adjusted for age and sex. Fully adjusted (risk
  factors, statin, PM2.5 and income, cancer history, healthcare access; N = 470), it was 1.326
  (1.129–1.558). [verified]
- **Noise and the mediators** (Table 2, age and sex adjusted, per 5 dBA). Amygdalar activity
  standardized β 0.112 (0.051–0.174). Arterial inflammation 0.045 (0.001–0.090), "attenuated
  in fully adjusted models". Venous background, the control, was 0 (−0.045 to 0.046).
  [verified]
- **Mediation** (Figure 4; Table S6). The method was the SPSS PROCESS Model 6, a serial path
  noise → amygdalar activity → arterial inflammation → MACE. It uses an OLS or
  logistic-regression path framework with 5,000 bias-corrected bootstrap samples. Results:
  - For >45 dBA, adjusted for age, sex and CVD risk factors, the indirect path's standardized
    log odds ratio was 0.11 (0.02–0.30), "accounting for ∼26% of the total effect".
  - Per 5 dBA it was 0.02 (0.003–0.06).
  - Seven of the eight fitted indirect paths had intervals excluding zero. The exception was
    >55 dBA with risk-factor adjustment, 0.08 (−0.01 to 0.33).
  - The text puts the indirect share at 12–26% across measures. [verified]

## What it does not establish

- **A road-noise result.** The exposure combines road and aircraft noise.
- **A sleep or hormonal mediator.** Amygdalar FDG uptake is a neural-activity measure that
  the authors call stress-associated. Health behaviour, SNS and HPA-axis measures were
  "unavailable".
- **The share mediated in time-to-event terms.** The mediation is logistic, on MACE as a
  binary outcome, while the total effect is reported from Cox models. The 12–26% is stated in
  the text and is not in Table S6, which gives only indirect-path coefficients.
- **A sample for the mediation model.** It is not stated. Amygdalar activity was measured in
  280, so the path model can hold at most that many. [inference]
- **A general-population estimate.** Most participants had prior cancer and were referred for
  clinical PET.

## What else it holds, unread

The supplementary figures (MACE by noise band; Kaplan–Meier curves by noise and by tissue
activity), and the cited Tawakol 2017 amygdala–MACE cohort that the method builds on.

## Defects

- The exposure is dated after the outcomes. Imaging was in 2005–2008, follow-up ran up to 5
  years, and the noise map is from 2014. The paper names the 2014 date and the 5 dBA bands as
  sources of misclassification, but not the order in time.
- The Limitations paragraph ends mid-sentence ("Finally,").
- The supplement's list of noise measures runs (a), b), c), c).
- A HR of 1.341 per 5 dBA is far larger than the cohort literature's estimates per 10 dB. The
  authors say their study "demonstrates a greater risk for CVD consequent to noise than
  previously reported", but do not reconcile it with that literature.

## Access constraints

© The Author(s) 2019, published by Oxford University Press on behalf of the European Society
of Cardiology, "All rights reserved", under OUP's Standard Journals Publication Model
(CHORUS). Free to read on PMC. Not openly licensed. The PMC supplement download passes a
browser check, so a plain HTTP fetch returns a holding page.

## Currency

Published 2019–2020, with no correction on Crossref. A later prospective test, which the
authors call for, was not sought.
