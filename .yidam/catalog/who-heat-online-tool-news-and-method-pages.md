---
name: "WHO HEAT online tool (heatwalkingcycling.org) — news and method pages as served by v5.3.0, read 2026-10-20"
description: "The text the running HEAT v5.3.0 app serves inside its Shiny session, rendered in headless Chrome: the news page dates v5.3 to July 2024 and lists only Spanish translation and diagrams in the Results section; it lists no change to methods or parameters. The physical-activity pages give the walking module the 2024 methods text holds (RR 0.89, CI 0.83–0.96, at 168 min/week and 5.3 km/h; ages 20–74; 30% cap at 460 min/week; five-year build-up). This is documentation the tool serves, not the calculator's internal defaults."
type: document
obtained: true
retrieved: 2026-10-20
ttl_days: 90
location:
  - kind: url
    value: https://www.heatwalkingcycling.org/
    description: the live app, rendered in headless Chrome 2026-10-20 and its tabs opened by click; text saved per tab
  - kind: url
    value: https://www.heatwalkingcycling.org/#shiny-tab-news
    description: news and announcements (read in full), text SHA-1 2d3411a0d365d5725dbad9e6e729ddef4cad651f
  - kind: url
    value: https://www.heatwalkingcycling.org/#shiny-tab-how_does_PA_work
    description: physical activity assessment (read in full), text SHA-1 bf3d7212023ba603ee013052e89f73984788711e
  - kind: url
    value: https://www.heatwalkingcycling.org/#shiny-tab-RR_for_PA
    description: relative risks for physical activity (read in full), text SHA-1 7ca146c20ae2f092cd240a78e08aae452cf85647
  - kind: url
    value: https://www.heatwalkingcycling.org/#shiny-tab-generic_data_default
    description: default values (read in full), text SHA-1 4502145eafb25542bac5f7e0cd875836dc48d287
---

# WHO HEAT online tool — news and method pages (v5.3.0)

## What it is

The HEAT web application at heatwalkingcycling.org, run by the WHO Regional Office for Europe,
labelled v5.3.0 (see [HEAT tool versions](who-heat-online-tool-versions.md)). It is an R Shiny
app. Its page text is not in the static HTML. It arrives over the app's websocket when a tab
is opened. Here it was read by rendering the site in headless Chrome and clicking each tab
through the Chrome DevTools protocol. These are the tool's own explanatory pages. They are
not a versioned document and carry no date of their own, apart from dated news items.

## What was read

The home page, and five tabs in full: "News and announcements", "Physical activity assessment
in HEAT", "Relative risk estimate used in the HEAT for physical activity assessments",
"Default values" and "Information on previous versions". The calculator itself was not run,
so the defaults it applies when computing were not observed.

## What it establishes

- **What 5.3 is** (home page; news). The home banner reads "July 2024: Update to HEAT version
  5.3 with results diagrams and translation to Spanish". The news item adds that the Spanish
  translation is "partially machine-generated" and that "we have also added diagrams to the
  Results section". It names no change to methods, relative risks or parameters. [verified]
- **The news timeline**:
  - November 2021, v5.0, globally applicable, with three interface options;
  - July 2023, v5.2, e-biking;
  - July 2024, v5.3;
  - December 2024, "the most recent update of the HEAT methods booklet", with e-bike
    methodology and "updated estimation of country-specific VSL values". [verified]
- **The walking module as served** (physical activity page). Ages 20–74; RR 0.89 (CI
  0.83–0.96) at 168 minutes a week; reference volume at 5.3 km/hour; benefits capped at 30%
  (460 minutes a week). It is linear by choice, "to avoid additional data requirements on
  baseline activity levels", and reaches full effect over five years at 20% a year. The
  formula is printed as (1−RR) × (local volume / reference volume). [verified]
- **Cycling and e-biking as served**. Cycling ages 20–64, RR 0.90 (0.87–0.94) at 100 minutes a
  week at 14 km/h, capped at 45% (447 minutes). E-biking ages 20–74, RR 0.90 at 124 minutes a
  week at 17 km/h (MET 5.5 against 6.8), capped at 45% (554 minutes). [verified]
- **Air-pollution-adjusted relative risks** (RR page). When the physical-activity and
  air-pollution modules run together, the tool uses walking 0.883 (0.803–0.970) in place of
  the unadjusted 0.886 (0.806–0.973). For cycling and e-biking it uses 0.899 (0.861–0.939) in
  place of 0.903 (0.866–0.943). [verified]
- **General defaults** (default values page). Walking speed 5.3 km/h, 1.3 km per walking trip,
  a 10-year frame for the mean annual benefit, and a 5% discount rate. [verified]

## What it does not establish

- **What the calculator applies.** These are documentation pages. The values inside the
  running computation were not observed.
- **When each method page was last edited.** Only the news items are dated.
- **Whether the December 2024 booklet is the English 2024 methods text** already catalogued.
  Its link was not followed. The timing (October to December 2024) fits. [inference]

## What else it holds, unread

The other method tabs (air pollution, crashes, carbon, VSL, mortality calculation, FAQ),
the acknowledgements, the Spanish interface, and the calculator itself.

## Defects

- The walking RR's interval differs between two pages. The physical activity page gives
  0.89 (0.83–0.96), and the RR page gives the unadjusted value as 0.886 (0.806–0.973).
- The e-biking reference volume is stated as "124 minutes per at an estimated speed", with
  the time unit missing.
- The archive page's link text repeats itself: "Back to start using the tool using the tool".

## Access constraints

Public website, under WHO terms of use. The content loads only in a running browser session,
so this read cannot be repeated with a plain HTTP fetch. The tab texts saved at read time are
identified by the SHA-1 values above.

## Currency

A live site. Read 2026-10-20. Short TTL, since any release can change these pages.
