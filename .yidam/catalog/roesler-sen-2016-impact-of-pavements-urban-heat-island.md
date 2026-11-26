---
name: "Roesler & Sen 2016 — Impact of Pavements on the Urban Heat Island"
description: "Final project report for the Center for Highway Pavement Preservation (University of Illinois, October 2016, 112 pp.; ICT-16-025). Its Chapter 5, the study published as Sen & Roesler 2016 in the Journal of Cleaner Production 117, fits a three-parameter aging albedo model to asphalt overlays of known age at the ATREL test track in Rantoul, Illinois: α(N) = 0.1214 + 0.1056·N^0.0152, N in years, from four sections aged 0, 1, 7 and 8 years, RMSE 0.0025. Nearly all the rise falls in the first year or two. Chapter 5 read from the ROSA P PDF; the other chapters were not read."
type: report
obtained: true
retrieved: 2026-11-11
ttl_days: 3650
location:
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/31738
    description: the USDOT ROSA P record (first author misspelt "Roelser" there)
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/31738/dot_31738_DS1.pdf
    description: the report PDF, 112 pages, typeset text, sha256 dd5cae5d1bc97dc115d2d78363d18452cf5716d25e9eb5c88c3800c1e7b690fa (Chapter 5 read)
---

# Roesler & Sen 2016: an aging albedo model for asphalt

## What it is

J. Roesler and S. Sen. October 2016. *Impact of Pavements on the Urban Heat Island.* Final
Project Report for the Center for Highway Pavement Preservation (CHPP), with the US DOT
Research and Innovative Technology Administration. University of Illinois at
Urbana-Champaign. Cited as Illinois Center for Transportation Research Report ICT-16-025,
UILU-ENG-2016-2025. Its Chapter 5, "Aging albedo model for asphalt pavement surfaces"
(pp. 42–56), is the study published as Sen, S. and Roesler, J. (2016), *Journal of Cleaner
Production* 117: 169–175, doi:10.1016/j.jclepro.2016.01.019. The journal paper was not
obtained, since its publisher page is paywalled. This entry is the report's text.

## What was read

Chapter 5 complete (§5.1–5.4, pp. 42–56), from the PDF's text layer. Figures 5-4 to 5-9 were
not read off their images.

## What it establishes

- **The sample** (§5.2.1, Table 5-1, pp. 43–45). There are three asphalt sections at the ATLAS
  facility of the Advanced Transportation Research and Engineering Laboratory, Rantoul, IL,
  each about 4 m wide and 150 m long. AC1, built 2008, and AC2, built 2007, are typed "Asphalt
  overlay", and "Towards the east end of AC2 is an asphalt overlay that was recently
  constructed", a "Newer overlay" of 2014. AC3, built 2013, is typed "Asphalt". Albedo was measured per ASTM
  E1918 with a Kipp & Zonen CMA6 albedometer, on clear days on 3, 5 and 10 November 2014, in
  subsections of about 15 m, each with at least 30 readings.
- **The section albedos** (Table 5-3 and Table 5-4, pp. 52–53). By age at measurement, the
  representative albedos are 0.1214 at 0 years (AC2's new overlay), 0.2272 at 1 (AC3), 0.2266
  at 7 (AC1) and 0.2338 at 8 (AC2, sections 1–5).
- **The model** (§5.2.3, Equation 5.1, p. 46). "α(N) = α0 + A·N^B", where "α0 is the
  'at-construction' albedo of the section, N is the age of the pavement in years and A and B
  (both less than 1) are constants that depend on the local climate and weathering". The model
  assumes the sections share an at-construction albedo, "justified by the fact that the
  aggregates and binder used for these sections are obtained from the same sources", and a
  common weathering.
- **The calibration** (§5.3.3, Equation 5.3, p. 52). "α(N) = 0.1214 + 0.1056·N^0.0152", with
  RMSE 0.0025, "much less than the accepted precision of 0.01 for albedo per ASTM E1918". "The
  measured 'at-construction' albedo of 0.1214" is the static case's constant.
- **The shape** (§5.3.4, p. 54, and §5.4, p. 55). "a large part of the aging or weathering
  takes place in the first one or two years and after that, there is not much change in the
  albedo. This is based on limited data and would need to be verified with a larger dataset
  including different climate zones and asphalt concrete mixes." In the conclusion: "asphalt
  concrete albedo increases and reaches a steady state value in one or two years."
- **The literature it sets beside its own** (§5.1, p. 42). Freshly paved asphalt is 0.04 to
  0.06 (Taha et al. 1992; Li et al. 2013), "which rises to 0.09 to 0.18 after environmental
  aging" (Santamouris et al. 2011). AASHTO's 2011 design guide defaults to a static 0.15 for
  asphalt concrete. Richard et al. 2015 fit a two-parameter logarithmic model, which is "not
  valid at N = 0". "there is a lack of long-term data relating albedo with age for a given
  pavement" (p. 53).

## What it does not establish

- **A course within the first year.** No section was measured between 0 and 1 year. The curve's
  shape there belongs to its functional form and not to any measurement.
- **A course elsewhere.** The fit comes from one site, one climate and one source of aggregate
  and binder. Its at-construction 0.1214 lies well above the fresh 0.04–0.06 the chapter quotes
  from the literature, and above Pomerantz et al. 2000's 0.04–0.05.
- **A rise after the first year.** Within the data, albedo at 7 years (0.2266) is below albedo at
  1 year (0.2272). The 1-to-8-year spread, 0.007, is inside ASTM E1918's 0.01 precision.
- **What a reconstruction lays.** Three of the four points are overlays, and the age-zero point
  is a new asphalt overlay on an older section. AC3 is typed only "Asphalt", and its build is
  not described in what was read. No chip seal or other surface treatment is measured.

## What else it holds, unread

The ILLI-THERM radiative-forcing and Global Warming Potential analysis (Chapters 2–4) and the
view-factor albedo method (Chapter 6), apart from §5.2.4's use of Equation 5.2. Also the concrete
sections and the polymer fibre's albedo beyond Table 5-3.

## Defects

The text layer renders the equations from Unicode math italics. Equation 5.3 reads
"𝛼(𝑁) = 0.1214 + 0.1056𝑁 0.0152", where the exponent is set as a superscript. It was checked
against the fit: the residuals at 1, 7 and 8 years give an RMSE of 0.0025, as reported.

## Access constraints

A report funded under the US DOT's University Transportation Centers program and distributed
through ROSA P. Its terms of reuse were not read.

## Currency

A 2016 report, and it will not change. Its sequel, García Mainieri, Sen, Roesler and Al-Qadi
2022 (*Transportation Research Record* 2676(7)), on the mechanism of the albedo change, was
not obtained.
