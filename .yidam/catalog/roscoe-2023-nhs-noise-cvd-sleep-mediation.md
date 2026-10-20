---
name: "Roscoe et al. 2023 — modelled anthropogenic noise, incident CVD and short-sleep mediation in the Nurses' Health Study (114,116 US women)"
description: "Prospective cohort of 114,116 US female nurses, 1988–2018, with 10,331 incident CVD events (5,321 CHD). Outdoor anthropogenic noise from all sources (a US National Park Service land-use regression at 270 m, 2000–2014 average) went with CHD, HR 1.05 (1.02–1.09) per 3.67 dBA IQR of L50 nighttime. Self-reported sleep of 5 h or less explained under 0.01% of the association. Noise is not split by source. Full text and supplement read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC10695265
    description: the identifier this entry was added by; Europe PMC open-access full text (read)
  - kind: identifier
    value: doi:10.1289/EHP12906
    description: publisher record, Environmental Health Perspectives 131(12):127005
  - kind: url
    value: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10695265/supplementaryFiles
    description: supplement zip (Tables S1–S9, Figures S1–S3; read), SHA-1 fbb4a29a74e6f010ff6079ce096893f70ef5c15f; PDF inside, SHA-1 c912ff0d8fb600ffb382efbdf374207ebbcfecbd
---

# Roscoe et al. 2023 (Nurses' Health Study noise, CVD and sleep)

## What it is

Charlotte Roscoe, Stephanie T. Grady, Jaime E. Hart, Hari S. Iyer, JoAnn E. Manson,
Kathryn M. Rexrode, Eric B. Rimm, Francine Laden and Peter James: "Association between Noise
and Cardiovascular Disease in a Nationwide U.S. Prospective Cohort Study of Women Followed
from 1988 to 2018", *Environmental Health Perspectives* 131(12): 127005, December 2023.
Peer-reviewed. Crossref lists no correction.

## What was read

The full text from Europe PMC's open-access XML: abstract, methods, results, Tables 1–3,
discussion and limitations. The supplement PDF, from Europe PMC's supplementary-files zip:
Tables S7 (mediation), S8 (quintiles) and the table list. Tables S1–S6, S9 and Figures S1–S3
were skimmed by caption only.

## What it establishes

- Design: 114,116 Nurses' Health Study women, followed monthly for CVD from 1988 to 2018
  (2,548,927 person-years; mean age 67.6). Addresses were updated every two years. CVD is
  nonfatal MI, fatal CHD, or stroke, confirmed from medical records. [verified]
- Exposure: outdoor sound modelled by the US National Park Service, a random-forest land-use
  regression on 492 monitoring sites at 270 m resolution, 2000–2014 average, carried back to
  1988. The primary metric is anthropogenic L50 nighttime (1900–0700), mean 43.0 dBA, with
  quintile means from 37.9 to 47.1. The model does not separate road, aircraft, rail or
  industry. Total-sound Lden had mean 56.9 dBA. [verified]
- Per IQR of L50 nighttime (3.67 dBA), fully adjusted, including PM2.5, nSES and region:
  CVD HR 1.04 (1.02–1.06) and CHD HR 1.05 (1.02–1.09); stroke 1.02 (0.99–1.06). Adjusted
  for age and calendar year only, CHD was 1.02 (1.00–1.05). Per IQR of total-sound Lden
  (3.90 dBA), CHD was 1.09 (1.05–1.13). [verified]
- In quintiles, CHD in Q2–Q5 against Q1 was 1.10–1.14, with no rise from Q2 upward
  (Table S8). [verified]
- Mediation: self-reported sleep of 5 h or less a night, asked on six questionnaires from
  1986 to 2014, was tested by the difference method with a data-duplication CI. It explained
  under 0.01% of the noise association with CVD, CHD and stroke (Table S7). Short sleep was
  6% in the quietest quintile and 7% in the loudest (Table 1). [verified]
- Further adjustment for diabetes, high cholesterol, high blood pressure, statins, aspirin and
  physical activity, which the authors treat as possibly on the pathway, changed little.
  [verified]

## What it does not establish

- Anything about road noise alone. The exposure is all anthropogenic sound, and the authors
  say the model "did not differentiate between specific sources". [verified]
- That sleep plays no part. The mediator is self-reported duration under a 5 h cut, which
  hardly varied with noise; awakenings and sleep fragmentation were not measured. The
  authors make the same point. [verified]
- A mediated share with an interval: Table S7 gives "< 0.01%" without the CI its header
  promises. [verified]
- Effects in men, or outside a nurse cohort with mostly White members. [verified]

## What else it holds, unread

Tables S1–S6 (person-time; sensitivity analyses for 2000–2018, statins, aspirin, comorbidity
and Census Division), Table S9 (fatal events) and Figures S2–S3 (effect modification by
density, region, PM2.5, greenness and nSES) were not read beyond their captions.

## Defects

- The short-sleep cut is "<5 h" in the abstract and Table 1 but "≤5h" in the methods and
  "5 or less hours" in Table S7. [verified]
- Table S7's header promises 95% CIs, but the table gives none. [verified]
- Person-years are 2,548,927 in the main text, 2,544,035 in Table S8, and "2,636,82" in
  Table S9's caption, a figure with a digit missing. [verified]
- The L50 "nighttime" window is 1900–0700, while Lnight is 2300–0700, so "nighttime"
  means different hours for the two metrics. [verified]

## Access constraints

EHP content is public domain unless noted otherwise, as the full text states. Crossref lists
no licence. The publisher's supplement URL returned 403; Europe PMC served the supplement.

## Currency

Published in 2023. It is a mediation test for one self-reported sleep measure in one
cohort. A source-specific US noise model, which the authors call for, would supersede the
exposure.
