---
name: "WHO HEAT online tool v5.3.0 — cycling, e-biking and air-pollution calculator runs, 2026-10-21"
description: "Seven assessments run through the live HEAT v5.3.0 calculator (Germany, country level, full interface, single case) with population 100,000, mortality 1,000 per 100,000 and VSL 1,000,000, to read off what the tool applies beyond walking physical activity. Cycling: RR 0.903 at 100 min/week, linear, 45% cap binding between 450 and 465 min/week, not at the documented 447. E-biking: RR 0.903 at 124 min/week, default age band 20–64 where the pages say 20–74. With the air-pollution module: walking PA RR 0.883, cycling 0.899, RR_PM2.5 1.08, Germany PM2.5 11.7 µg/m³; walking 24 min/day gives 117 deaths prevented by activity and 2.5 caused by pollution. Volume entries above about 60 minutes a day for cycling and e-biking do not advance the wizard. An observation of the tool's behaviour, not research evidence."
type: document
obtained: true
retrieved: 2026-10-21
ttl_days: 90
location:
  - kind: url
    value: https://www.heatwalkingcycling.org/tool/
    description: the live calculator (page title HEAT v5.3.0), driven in headless Chrome through the DevTools protocol 2026-10-21; each run's parameter table, page log and general-results text saved, SHA-1 values below
---

# WHO HEAT calculator — cycling, e-biking and air-pollution runs (v5.3.0)

## What it is

A second set of runs of the HEAT web calculator, after the
[walking runs](who-heat-calculator-walking-runs-2026.md), made by the same method to see what
the tool applies for cycling, e-biking and the air-pollution module, against what its pages
say ([HEAT news and method pages](who-heat-online-tool-news-and-method-pages.md)). The outputs
are the tool's arithmetic on inputs chosen here, so they tell what the tool does, not what is
true of cycling or of air pollution.

## What was read

Each run from a fresh load, accepting the cookie notice: English, the full interface, one
mode, Germany at country level, single case, a hypothetical scenario, the default population
type and age band, no adjustments. Population overwritten to 100,000, all-cause mortality to
1,000 per 100,000, VSL to 1,000,000 local currency; reference year 2026, ten years. For each,
the parameter-review tables and the general-results text; for some, the selected values on the
data page and the air-pollution page's text.

Saved outputs (SHA-1):

- cycling, 10 min/day: `57895eaa77cd70f6210c3cfc5931157becf0920a`
- cycling, 60 min/day: `96f1436dc167ee2a3ddd5679cdcd4cda5e19f386`
- cycling, 15 km/day: `ffd47b630ea68d702109fb2cc1585f40676cad31`
- cycling, 15.5 km/day: `8a2c02cc6809c0e8f7a0670150bb39de7ae5cfde`
- e-biking, 10 min/day, with the data page's selections: `e82c678f3be4fc6b59b15269736ea8b1740109ea`
- walking, 24 min/day, physical activity and air pollution, with the air-pollution page:
  `d87c939c786aea676d3b669b7d4d5eb6479d862b`
- cycling, 10 min/day, physical activity and air pollution:
  `7b6c2e1323cadb21c3d957e435ca4fa95864a446`

The walking air-pollution run's detailed-results page, split by pathway, was read on screen
and not saved to a file.

## What it establishes

- **Cycling** (parameter review). `RR_bike` 0.903 at 14 km/h, not the rounded 0.90. 10 min/day
  (70 min/week) gives 68 deaths prevented a year, 0.097 × 70/100: the reference is 100 minutes
  a week and the reduction is linear. 60 min/day gives 408 (0.097 × 4.2).
- **The cycling cap.** 15 km/day at 14 km/h (64 min/day, 450 min/week) gives 437, uncapped;
  15.5 km/day (66 min/day, 465 min/week) gives 450, a 45% reduction. The cap is on the
  reduction and binds between 450 and 465 minutes a week.
- **E-biking.** `RR_ebike` 0.903 at 17 km/h; 10 min/day gives 55, 0.097 × 70/124, so the
  reference is 124 minutes a week. The default age band on the data page is "Adult population
  (20-64 years)", as for cycling.
- **Air-pollution-adjusted relative risks.** With both modules on, the parameter table lists
  `RR_walk_corrected_ap` 0.883, `RR_bike_corrected_ap` 0.899 and `RR_PM2.5` 1.08, as the RR
  page says.
- **Walking with air pollution, 24 min/day.** Physical activity alone: 117 deaths prevented a
  year (1 − 0.883). Air pollution: 2.5 deaths caused a year. Net 114, the same as the
  physical-activity-only run with 0.886. The air-pollution page offers PM2.5 11.7 µg/m³ for
  Germany, "Country-level data from WHO Global Health Observatory Repository", and uses it by
  default.
- **Cycling with air pollution, 10 min/day.** Net 67 a year, against 68 without the module.
- **A volume ceiling.** Cycling at 65 and 67 min/day and e-biking at 81 and 84 min/day did not
  get past the data page; nor did e-biking at 22.5 and 24 km/day (about 79 and 85 min/day).
  Cycling at 60 min/day, and at 15.5 km/day (66 min/day), did.

## What it does not establish

- Where the cycling cap binds exactly. With 0.903, 45% / 0.097 × 100 is about 464 minutes a
  week, inside the bracket. [inference]
- The e-bike cap: no e-bike run got above 60 min/day, so it was never reached.
- The split of the cycling air-pollution run. At 0.899 physical activity alone would give
  about 71, so pollution costs about 4 a year. [inference]
- How the air-pollution harm is computed from 11.7 µg/m³, RR 1.08 and the volume; the
  formula was not shown.
- The ceiling's rule: whether it is 60 minutes a day of entered or of converted volume, and
  whether a message is shown. Cycling at 66 min/day by distance passed.
- Anything about cycling, e-biking, air pollution and mortality.

## What else it holds, unread

The e-bike air-pollution path, the crash and carbon modules, two-case runs for cycling, other
countries and city-level PM2.5, and the air-pollution methods text behind the page's link.

## Defects

- The pages give the cycling cap as 45% "corresponding to 447 minutes per week". The tool's
  cap binds between 450 and 465 minutes; at 450 it is not yet reached.
- The pages give e-biking ages 20–74; the calculator's default band for e-biking is 20–64.
- Volume entries for cycling and e-biking above about an hour a day do not advance, and the
  run gave no reason the script could read; the e-bike cap the pages state (554 minutes a
  week) is above anything the wizard accepted.

## Access constraints

Public website under WHO terms of use; the calculator asks the user to accept analytics
cookies before use, which was done in a throwaway browser profile. The runs depend on a live
session and cannot be repeated with a plain HTTP fetch.

## Currency

A live tool. Run 2026-10-21 against v5.3.0; a short TTL, since any release can change it.
