---
name: "Masselot & Gasparrini — Temperature-related mortality exposure–response functions for 854 cities in Europe (Zenodo)"
description: "The data release behind Masselot et al. 2023: B-spline coefficients and covariances of the temperature–mortality curves for five age groups in 854 European cities, the ERA5-Land temperature percentiles, and per-city results. Version 2.0.0 (7 December 2023) corrects an error in the age-specific baseline mortality rates; v1.0.0 (14 March 2023) holds the original. Comparing the authors' per-city results across the two: heat and cold relative risks and minimum-mortality temperatures barely move, and the baseline death rate changes only for ages 85 and over, by a median factor of 0.447, which is where the excess deaths fell."
type: dataset
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.5281/zenodo.10288665
    description: the identifier this entry was added by; version 2.0.0, the corrected release (record metadata, coefs.csv, tmean_distribution.csv and results.zip/cityage.csv read)
  - kind: url
    value: https://zenodo.org/records/7672108
    description: version 1.0.0, the original release (record metadata, coefs.csv and city_results.csv read)
  - kind: url
    value: https://github.com/PierreMasselot/Paper--2023--LancetPH--EUcityTRM
    description: the authors' code repository; README.md read
---

# Masselot & Gasparrini, ERF dataset for 854 European cities

## What it is

Masselot P, Gasparrini A. Temperature-related mortality exposure-response functions for 854
cities in Europe. Zenodo, concept record 7672107; v1.0.0 published 14 March 2023, v2.0.0
published 7 December 2023. The data release of
[Masselot et al. 2023](masselot-2023-european-cities-temperature-mortality.md), with a code
repository on GitHub.

## What was read

- The v2.0.0 record description, which states the correction, and the version list.
- `coefs.csv` from both versions and `tmean_distribution.csv` from v2.0.0.
- The authors' per-city, per-age results: `city_results.csv` from v1.0.0 and `cityage.csv`
  from v2.0.0's `results.zip`. Every city × age-group row (4,270 in each) was compared by
  script.
- The GitHub README.

An attempt to rebuild the curves from `coefs.csv` and the percentiles did not reproduce the
authors' relative risks (Paris, 85+: 1.20 against their 1.60). The basis or its boundary knots
were evidently specified wrongly, so nothing below rests on that reconstruction.

## What it establishes

- **The nature of the error** (v2.0.0 description). The update contains "revised data after the
  correction of an error in the code related to the computation of the age-specific baseline
  mortality rates"; it "only affects the figures of excess mortality … while the ERFs are
  negligibly affected".
- **The comparison bears this out** (v1.0.0 against v2.0.0, 4,270 rows):
  - Heat RR at the 99th percentile: v2/v1 median 0.998, 10th–90th percentile 0.982–1.013,
    largest absolute change 0.12. Cold RR: median 0.998, 0.978–1.020.
  - Minimum-mortality temperature: median change 0, 90th percentile 0.5 °C.
  - Baseline death rate: unchanged (ratio 1.000) for 20–44, 45–64, 65–74 and 75–84; median
    ratio 0.447 for 85 and over. Paris 85+, for example: 0.264 → 0.120.
  - Heat excess deaths: median ratio 0.99–1.00 for the four younger groups, 0.439 for 85 and
    over. The heat attributable fraction changes by at most 1.4% in the median in any group.
- **The curve form** (description). A quadratic B-spline with knots at the 10th, 75th and 90th
  percentiles of each city's ERA5-Land temperature, as in Gasparrini et al. 2015.
- **Use by Iungman et al.** (README). The repository gives Iungman et al. 2023, *Cooling
  cities through urban green infrastructure*, as "an example on how to use the results of this
  analysis".

## What it does not establish

- **That Iungman et al. used v1.0.0 exactly.** Their paper cites the functions as forthcoming;
  no file in either version is identified as theirs.
- **Why the 85+ rate was wrong.** The record points to the GitHub repository for details; its
  README does not give them, and the code was not read.

## What else it holds, unread

`coef_simu.csv` (1,000 coefficient simulations), `vcov.csv`, `metadata.csv`,
`additional_data.zip` (daily ERA5-Land series, first-stage coefficients, the second-stage
model), the other files in `results.zip`, and the R scripts.

## Defects

- **v1.0.0 is superseded.** Its excess deaths, rates and 85+ death rates are wrong; its
  curves are not materially.
- **Age-group labels changed** between versions ("20-45" → "20-44", and so on). Rows were
  matched by order, which is identical in both.

## Access constraints

CC BY 4.0, as both records state.

## Currency

Zenodo versions do not change; a further version would supersede v2.0.0.
