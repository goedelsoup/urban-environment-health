---
name: "WHO HEAT online tool v5.3.0 — walking-only calculator runs, 2026-10-21"
description: "Six walking-only, physical-activity-only assessments run through the live HEAT v5.3.0 calculator (Germany, country level, full interface) with the population fixed at 100,000, mortality at 1,000 per 100,000 and VSL at 1,000,000, so that the applied risk reduction can be read off the result. At 24 min/day (168 min/week) 114 deaths a year are prevented, i.e. 1 − 0.886; 48 min gives 228, 62 min 295, and 64 and 120 min both 300, the 30% cap. Single case: build-up 0 years; two cases: 5 years at 20% a year. Discounting 5% from year one. The cap is on risk reduction and binds between 434 and 448 min/week, below the 460 minutes the documentation gives. An observation of the tool's behaviour, not research evidence."
type: document
obtained: true
retrieved: 2026-10-21
ttl_days: 90
location:
  - kind: url
    value: https://www.heatwalkingcycling.org/tool/
    description: the live calculator (page title HEAT v5.3.0), driven in headless Chrome through the DevTools protocol 2026-10-21; each run's parameter table and general-results text saved, SHA-1 values below
---

# WHO HEAT calculator — walking runs (v5.3.0)

## What it is

A record of runs of the HEAT web calculator at heatwalkingcycling.org/tool, labelled v5.3.0
(see [HEAT tool versions](who-heat-online-tool-versions.md)), made to see what the tool
applies when it computes rather than what its pages say it applies (those pages are in
[HEAT news and method pages](who-heat-online-tool-news-and-method-pages.md)). The calculator
is the R Shiny wizard behind the site's "Start HEAT" button. Its outputs are the tool's
arithmetic on inputs chosen here, so they tell what the tool does, not what is true of walking.

## What was read

Six runs, each from a fresh load of the calculator, accepting the cookie notice: English,
en-GB, the full interface, walking only, Germany at country level, physical activity as the
only impact, a hypothetical scenario in minutes per person per day, general population aged
20–74, no adjustments. Population was overwritten to 100,000 and the all-cause mortality rate
to 1,000 per 100,000; VSL to 1,000,000 in local currency; reference year 2026, ten years,
discounting at the default. For each, the parameter-review tables (all rows, read from the
widget) and the general-results text up to the figures. Single case at 24, 48, 62, 64 and 120
minutes a day; two cases at 24 against 48. The VSL page's formulas and default parameters
were also shown once.

Saved outputs (SHA-1):

- single case, 24 min: `2347cefae2317db1bcf2de18c95503d36eb4c8ad`
- single case, 48 min: `ee5308bac264bc0c163daf2cbf25106d93e7a3cf`
- single case, 62 min: `df1e387063d5f548e644d807804270c05ce6cd15`
- single case, 64 min: `7376023ad8f790dfa8d1c0488d25c1aa228e3c34`
- single case, 120 min: `467e117306b7c46815d6157c2bbaffaef0202b50`
- two cases, 24 against 48 min: `51277502f3c032cde7265b8db9acb913d4de3508`

## What it establishes

- **Parameters shown as applied** (parameter review). Walking speed 5.3 km/h (editable);
  `RR_walk` 0.886 and, as background values the user cannot change,
  `builduptime_onecase` 0 years in a single case and `builduptime_twocases` 5 years in two
  cases. No cap, reference volume or age band is listed in the table.
- **The relative risk applied** (single case, 24 min/day = 168 min/week). 114 deaths
  prevented a year in 100,000 at 1,000 per 100,000: a risk reduction of 0.114, i.e. 1 − 0.886,
  the unadjusted RR, not the rounded 0.89.
- **Linear in volume.** 48 min/day gives 228, twice the reference; 62 min/day gives 295
  (0.114 × 62/24 = 0.2945). So the reduction is (1 − RR) × local/reference volume, not
  1 − RR × the ratio.
- **The cap.** 64 min/day (448 min/week) and 120 min/day both give 300, a 30% reduction,
  while 62 min/day (434 min/week) gives 295. The cap is applied to the risk reduction and
  binds between 434 and 448 minutes a week.
- **Build-up.** Single case: the full effect from the first year (1,140 over ten years at
  24 min). Two cases, 24 against 48 min/day: 912 over ten years, i.e. 114 × (0.2 + 0.4 + 0.6
  + 0.8 + 1 + 5 × 1), 20% a year to full effect in year five; the "per year" figure, 91, is
  the ten-year mean.
- **Discounting.** 5% a year, from year one: 880 million for 114 a year flat (114 × 7.722),
  673 million for the two-case build-up.
- **Defaults met on the way** (Germany, 20–74). Population share in the age band 70% of
  82,658,409; all-cause mortality 480 per 100,000 (WHO Global Health Observatory); VSL
  3,823,000 local currency by the default benefit transfer, from the OECD 2005 base of
  US$ 3.013 million carried to 2017.

## What it does not establish

- That the calculator behaves the same for cycling, e-biking, other countries, the basic or
  flexible interface, or with the air-pollution module on (where the pages say walking's RR
  becomes 0.883). Only the walking physical-activity path was run.
- Where exactly the cap binds. With RR 0.886, 30% / 0.114 × 168 is about 442 minutes a week;
  the runs bracket it at 434–448. [inference]
- Anything about walking and mortality. The outputs are the tool's arithmetic.

## What else it holds, unread

The detailed-results pages, the PDF export, every module other than walking physical
activity, two-case runs with different reference years, and the alternative VSL method's
parameters.

## Defects

- The documentation states the walking cap as 30% "corresponding to 460 minutes per week".
  That figure follows from the rounded RR 0.89 (0.30 / 0.11 × 168 ≈ 458); with the 0.886 the
  tool applies, the cap is already reached at 448 minutes.
- Ten-year totals run about 0.03% above ten times the annual figure (2,281 for 228 a year,
  3,001 for 300), while the monetary totals do not; unexplained, perhaps rounding of displayed
  annual values.
- Opening the default VSL parameters recomputes VSL from the rounded values shown, giving
  3,803,000 in place of the background 3,823,000.
- The value charts are labelled "(USD)" when local currency was chosen.

## Access constraints

Public website under WHO terms of use; the calculator asks the user to accept analytics
cookies before use, which was done in a throwaway browser profile. The runs depend on a live
session and cannot be repeated with a plain HTTP fetch.

## Currency

A live tool. Run 2026-10-21 against v5.3.0; a short TTL, since any release can change it.
