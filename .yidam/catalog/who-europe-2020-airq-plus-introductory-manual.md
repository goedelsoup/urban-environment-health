---
name: "WHO Regional Office for Europe 2020 — Health impact assessment of air pollution: introductory manual to AirQ+"
description: "WHO Europe's 2020 introductory manual to AirQ+ (WHO/EURO:2020-1557-41308-56210): AirQ+ computes the attributable proportion and attributable cases above a user-entered cut-off value; its worked PM2.5 long-term mortality example uses 'the default cut-off value recommended by the 2005 WHO AQG: 10 µg/m3' and a default all-cause RR of 1.062 (95% CI 1.040–1.083), and reports lower and upper estimates computed at the RR's confidence limits. Read in part from WHO IRIS."
type: document
obtained: true
retrieved: 2026-10-18
ttl_days: 3650
location:
  - kind: url
    value: https://iris.who.int/server/api/core/bitstreams/edcc8de5-f2a8-4d8c-989b-e4e21566a0ad/content
    description: the WHO IRIS bitstream of WHO-EURO-2020-1557-41308-56210-eng.pdf, 30 pages (read in part); the Internet Archive held no snapshot of it on 2026-10-18
---

# WHO Europe 2020 — introductory manual to AirQ+

## What it is

*Health impact assessment of air pollution: introductory manual to AirQ+*. Copenhagen: WHO
Regional Office for Europe; 2020. Document number WHO/EURO:2020-1557-41308-56210, published on
WHO's site on 26 January 2021. It is a user manual for the AirQ+ software, the first of a series
that "require increasing levels of expertise". It does not state the software's equations.

## What was read

The front matter, the overview (p. 1), the colour-coded data-entry fields (p. 4), the sample data
files (pp. 6–8), the PM2.5 long-term adult-mortality example and its results (pp. 9–11), the
interim-target example (p. 21), and the note on integrated exposure–response (IER) functions (p. 19), as text
extracted from the PDF. The companion *AirQ+: burden of disease due to air pollution manual*
(WHO/EURO:2020-1560-41311-56213) was searched for the risk equations and does not print them;
it is not catalogued.

## What it establishes

- **What AirQ+ computes** (overview). Users "calculate the attributable proportion of adverse
  health impacts estimated to occur due to exposure to a specific level of air pollution in a
  given population for a certain time period", which "is used to estimate the number of
  attributable cases".
- **The cut-off value is an input** (p. 10). The user enters it, and "AirQ+ calculates the burden
  or impact of exposure when this concentration is exceeded". The worked example for PM2.5 and
  long-term adult mortality uses "the default cut-off value recommended by the 2005 WHO AQG:
  10 µg/m3".
- **The example's inputs** (p. 10). Adults aged 30 and over; natural-cause mortality incidence
  939.73 per 100 000; "the default relative risk values for all-cause mortality: 1.062 (95% CI:
  1.040–1.083)", from the meta-analysis of 13 cohorts by Hoek et al. 2013.
- **Who is counted** (pp. 9–10). The example's population is adults aged 30 and over: "AirQ+
  uses the total number of adults (≥ 30 years) exposed to the pollutant, a value the user enters
  when creating a new Impact Analysis" (footnote 6), and "AirQ+ does not use the total population
  for the analysis". The population at risk can be entered as a number or as a percentage
  (footnote 8); the interim-target example enters "100% (default value)" (p. 21).
- **Baseline incidence is entered, not supplied** (pp. 9–10). The example lists the incidence,
  939.73 per 100 000, among the data to "enter", while the relative risk and cut-off are "the
  default" values. The manual names no incidence database.
- **Mandatory fields** (p. 4). "Mandatory fields must be filled for AirQ+ computations. When a new
  analysis is created, mandatory fields contain correct default data. For example, the
  concentration mean value is initially set to zero."
- **Sample data are for testing** (pp. 6–8). The CityData, life-table and multiple-area files
  are sample data; the age-group file is by five-year bands, for example "30;34;4234400;3344".
- **Where the defaults come from** (p. 1). "The software uses default values based on the
  scientific evidence on health effects from ambient air pollution that mainly comes from
  studies conducted in western Europe and North America."
- **How uncertainty is carried** (p. 11). "The values in the Lower and Upper columns correspond
  to the estimates calculated with, respectively, the lower and upper confidence interval limits
  of the relative risk."
- **IER functions** (p. 19). AirQ+ also offers IER functions "with pre-established cut-off
  values", suggested for cause-specific mortality or high PM levels.

## What it does not establish

- **The equations.** Neither the relative-risk scaling with concentration nor the attributable
  proportion formula is printed in what was read.
- **The concentration increment of the default RR.** The example does not state it.
- **A default baseline incidence or population.** None is given; both are the user's.
- **A route from emissions to concentration.** The manual takes concentrations as entered (a
  mean value or a frequency distribution) and describes no dispersion or intake-fraction step.
- **A cut-off for the 2021 guidelines.** The manual predates the 2021 WHO AQG and names only the
  2005 value.

## What else it holds, unread

Installation, the window-by-window walkthrough beyond the PM2.5 examples, the ozone and other
worked examples, and the glossary
inside the software that the manual refers to.

## Defects

None found in what was read.

## Access constraints

Licence CC BY-NC-SA 3.0 IGO, as the imprint states.

## Currency

The URL is WHO's live repository, not a snapshot, and no archive copy existed when it was read.
The text read is this edition only. AirQ+ is updated, and later manuals were not looked for.
