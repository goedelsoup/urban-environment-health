---
name: "Koolik et al. 2024 — PM2.5 exposure disparities persist despite strict vehicle emissions controls in California"
description: "Inventory-driven reduced-complexity modelling (EMFAC2021 emissions → InMAP source-receptor matrix) of population-weighted annual PM2.5 from California's on-road fleet, 2000–2019: on-road PWM fell from about 3.2 to 1.1 µg/m³, while PWM from brake and tyre wear alone rose, read from a figure as about 0.10 to 0.12 µg/m³ statewide. Modelled, not measured; no road-dust resuspension is named. Full text and supplement read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1126/sciadv.adn8544
    description: the identifier this entry was added by; the published article
  - kind: identifier
    value: pmc:PMC11389777
    description: PMC open-access full text (read), and its supplementary materials zip from Europe PMC (read), SHA-1 01686b4c5057d8fb28857d121a1b0d648c418ecd; the supplement PDF inside it, SHA-1 968dec556a88ca81b63cdc280bb6dfbf15c9d014
---

# Koolik et al. 2024

## What it is

Koolik LH, Alvarado Á, Budahn A, Plummer L, Marshall JD, Apte JS. PM2.5 exposure disparities
persist despite strict vehicle emissions controls in California. *Science Advances* 2024;
10(37): eadn8544. A peer-reviewed modelling study from UC Berkeley, the University of
Washington and California's Office of Environmental Health Hazard Assessment.

## What was read

The full text from PMC (introduction, results, discussion, materials and methods) and the
supplementary materials PDF (49 pages): the supplementary text, Figures S1, S11–S14 captions and
Figure S18 with its caption, read as a rendered page image.

## What it establishes

- Method: annual on-road emissions for 2000–2019 from CARB's EMFAC2021, as "exhaust,
  evaporative, brake wear, and tire wear emissions for primary PM2.5" plus NOx, VOC, NH3 and
  SOx, allocated to a 1 km grid by CARB's ESTA surrogates. Concentrations come from the InMAP
  source-receptor matrix (ISRM), built from 2014 WRF-Chem runs and the 2014 NEI, on a variable
  grid of 21,705 cells with a population-weighted mean cell size of 2.4 km (urban 1.2 km),
  ground layer 0–57 m. Exposure is the population-weighted mean (PWM) over 2010 census tracts.
- Statewide PWM PM2.5 from on-road sources fell from about 3.2 to 1.1 µg/m³, 2000 to 2019.
- "approximately 90% or more of the PWM PM2.5 exposure ... is attributable to exhaust
  emissions", and about 80% or more to secondary PM2.5 formed from exhaust precursors.
- PWM exposure to non-exhaust primary PM2.5 (brake and tyre wear) "increased somewhat" over
  2000–2019, and its relative disparities stayed effectively constant (main text, Fig. S18).
- Figure S18A plots it, without tabulated numbers. Read by eye, the statewide average runs from
  about 0.10 µg/m³ in 2000 to about 0.12 in 2019, white Californians about 0.08 to 0.09, and
  residents of AB617 communities about 0.17 to 0.20. The caption calls it "only approximately
  1% of the current National Ambient Air Quality Standard". Figure S18B puts relative disparity
  near +70% for AB617 communities and −23% for white Californians, roughly flat over time.

## What it does not establish

- A measured concentration. Every value is a model output from emission inventories; the
  observational comparisons in Fig. S3 are of total PM2.5 and disparity, not of wear.
- Resuspended road dust. The paper names only brake and tyre wear as non-exhaust and does not
  mention resuspension or road dust anywhere in the text read.
- Near-road gradients: the authors state the model "does not capture sub-grid scale exposure
  gradients near roads".
- Wear mass as a number: the figure gives a curve, so the 0.10 and 0.12 are readings, not
  reported values.
- Any health effect of wear particles specifically. Exposure only.

## What else it holds, unread

Supplementary text on the observational comparisons (Fig. S3), the census-year sensitivity
(Figs. S15–S17), the per-fleet figures S4–S10, and Table S1's EMFAC vehicle classes. The
ECHO-AIR code on GitHub was not opened.

## Defects

- Crossref lists no updates, corrections or retractions (checked 2026-10-20).
- The S18 caption's "approximately 1%" does not name which standard or averaging time.
- The meteorology and chemistry are fixed at 2014 for all twenty years; only emissions vary.

## Access constraints

CC BY 4.0 (© The Authors, exclusive licensee AAAS).

## Currency

Published September 2024; the modelled years end in 2019, and the wear inventory is EMFAC2021.
A later EMFAC release with revised brake or tyre factors would change the curve.
