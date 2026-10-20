---
name: "Li, Schubert, Kropp & Rybski 2020 — On the influence of density and morphology on the Urban Heat Island intensity"
description: "A modelling study of the canopy-layer (2-m air temperature) urban heat island during the August 2003 heat wave around Berlin, with the COSMO-CLM/DCEP urban climate model, over 50+ generated cities and 21 scenarios of Berlin's own building stock. Berlin's simulated daily-maximum air heat island is about 1.3 °C; doubling building height raises it to about 1.8 °C and doubling the urban fraction at the expense of vegetation to about 2.6 °C. Anthropogenic heat is excluded. Full text, Figure 4 and Supplementary Table 2 read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC7253412
    description: the identifier this entry was added by; Europe PMC's open-access full text (read)
  - kind: identifier
    value: doi:10.1038/s41467-020-16461-9
    description: the published article; metadata only
  - kind: url
    value: https://pmc-oa-opendata.s3.amazonaws.com/PMC7253412.1/PMC7253412.1.json
    description: PMC's open-access copy on S3, listing the figures and supplement (Figure 4 and the supplement read)
---

# Li, Schubert, Kropp & Rybski 2020

## What it is

Li Y, Schubert S, Kropp JP, Rybski D. On the influence of density and morphology on the Urban
Heat Island intensity. *Nature Communications* 2020; 11: 2647. A peer-reviewed modelling
study. Its results are outputs of urban climate simulations, not measurements.

## What was read

The full text from Europe PMC (Introduction, Results, Discussion, Methods, figure captions);
Figure 4 (the Berlin scenarios) as an image from PMC's open-access copy on S3; and the
supplementary information PDF's Table 2 (model validation). Figures 1–3 and the rest of the
supplement were not read closely.

## What it establishes

- **What is simulated** (Results, Methods). The canopy-layer heat island: 2-m air
  temperature, city mean minus a surrounding rural belt of about equal area. The mesoscale
  model COSMO-CLM is coupled to the multi-layer urban canopy model DCEP, nested to about 1 km,
  with the surface and vegetation of the region around Berlin, over 1–7 August 2003, a heat
  wave of clear skies and light winds. ΔT is each day's maximum heat island averaged over the
  seven days; the Introduction notes the heat island usually peaks at night.
- **Validation** (Methods; Supplementary Table 2). A reference run with Berlin's real 3D
  building data, against six weather stations: mean error −0.77 to +0.77 K, RMSE 0.93–1.85 K
  for 2-m air temperature. The authors call the reproduction satisfactory.
- **Generated cities** (Results). Over 50 mono-centric clusters ΔT = −0.43 ln A + 0.65 ln S
  + 3.90 K (A area in km², S gross building volume in km³; R² 0.96): at fixed volume a larger
  area lowers ΔT, at fixed area more volume raises it.
- **Berlin's scenarios** (Figure 4a, read off the chart, about ±0.05 °C). The reference run
  gives about 1.3 °C. Changing building height by −50% / −25% / +25% / +50% / +100% gives
  about 0.9 / 1.15 / 1.5 / 1.6 / 1.8 °C. Changing the urban fraction by −50% / −25% gives
  about 0.7 / 1.0 °C, and raising it by +25% / +50% / +100%, by replacing vegetation, about
  1.75 / 2.1 / 2.6 °C. Changing the city's extent gives about 1.4–1.7 °C throughout.
- **Plan area against height** (Discussion). "Increasing building plan area causes a more
  rapid increase in UHI intensity than adding vertical building height", because of aspect
  ratio: taller buildings shade and store less by day but trap outgoing radiation at night.
- **Anthropogenic heat** (Discussion). Excluded; the authors judge its influence on Berlin's
  nocturnal summer heat island "relatively small", since most households have no air
  conditioning.

## What it does not establish

- **A process attribution.** It relates the heat island to urban form, not to evaporation,
  storage or albedo terms, so it cannot be set term by term against a surface attribution.
- **Other European cities.** One region's surface, vegetation and weather; the authors name
  weather and rural surface wetness as very important and not varied.
- **Albedo.** Surface reflectance is not varied.
- **Anthropogenic heat's actual size.** Excluded by design.

## What else it holds, unread

Figures 1–3 (generated clusters and fits), Supplementary Figures 1–6 and Tables 1 and 3, and a
second supplementary file (reporting summary).

## Defects

The validation RMSE (up to 1.85 K at one station) is of the order of the heat island
simulated. No correction or retraction is listed for
the DOI (Crossref's update filter, checked 2026-10-20).

## Access constraints

CC BY 4.0, as the full text states.

## Currency

The paper does not change.
