---
name: "Segersson et al. 2017 — Health impact of PM10, PM2.5 and black carbon exposure due to different source sectors in Stockholm, Gothenburg and Umea, Sweden"
description: "A dispersion-model exposure and health-impact assessment for 2011 over 35 × 35 km squares centred on Gothenburg, Stockholm and Umeå, with local sources split into traffic exhaust, traffic non-exhaust (wear and suspension), residential wood combustion, shipping and other. Population-weighted traffic-wear PM2.5 was 0.41, 0.73 and 0.07 µg/m³, above traffic-exhaust PM2.5 at 0.27, 0.21 and 0.04; long-range transport was 3.8–4.6 µg/m³ of 5.2–6.5. The wear PM2.5 share of non-exhaust PM10 (0.2–0.3) is assumed from measurements, and source contributions are not validated separately. Full text read from Europe PMC; supplement not read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: pmc:PMC5551180
    description: the identifier this entry was added by; Europe PMC's open-access full text (read)
  - kind: identifier
    value: doi:10.3390/ijerph14070742
    description: the published article; Crossref metadata only
---

# Segersson et al. 2017

## What it is

Segersson D, Eneroth K, Gidhagen L, Johansson C, Omstedt G, Engström Nylén A, Forsberg B.
Health impact of PM10, PM2.5 and black carbon exposure due to different source sectors in
Stockholm, Gothenburg and Umea, Sweden. *International Journal of Environmental Research and
Public Health* 2017; 14(7): 742. A peer-reviewed modelling study (exposure assessment and
health impact assessment), funded by the Swedish Environmental Protection Agency. The authors
declare no conflict of interest. Its exposure model underlies the Swedish cohort analysis in
[Ljungman et al. 2019](ljungman-2019-swedish-source-pm-ihd-stroke.md).

## What was read

The full text: abstract, Introduction, Methods (inventories, dispersion modelling, long-range
transport, exposure and health impact, evaluation), Results, Discussion, Conclusions, Tables
1–5 and Appendix Tables A1–A5. Figures were read by caption and text only. The supplement
(gridded emissions S1, 50 m concentration rasters S2, evaluation data S3) was not read.

## What it establishes

- **Design** (§2). Year 2011; Airviro Gaussian models with a quadtree receptor grid down to
  35–50 m along major roads; population on a 100 m grid from Statistics Sweden, resampled to
  50 m. Population 684,127 (Gothenburg), 1,655,490 (Stockholm), 109,823 (Umeå).
- **How non-exhaust is built** (§2.1.1). Non-exhaust PM10 is a multiple of exhaust PM10 —
  about 12 in Stockholm, 8 in Gothenburg and Umeå — from street-canyon measurements with NOx as
  tracer; it includes road wear, some brake and tyre wear and suspension. PM2.5 non-exhaust is
  a fixed share of that, A = 0.3 in Stockholm and 0.2 elsewhere, "estimated from
  measurements". Stockholm's higher values reflect studded tyres and road wetness.
- **Population-weighted exposure** (Table A4, µg/m³; Gothenburg, Stockholm, Umeå). Traffic
  wear PM2.5 0.41, 0.73, 0.07; traffic exhaust PM2.5 0.27, 0.21, 0.04; wood combustion PM2.5
  1.3, 0.96, 0.93; long-range PM2.5 4.2, 4.6, 3.8; total PM2.5 6.5, 6.5, 5.2. Traffic wear
  PM2.5–10 1.7, 1.7, 0.27. Local sources are 27–36% of PM2.5 and 55–70% of BC (Table 4).
- **Evaluation** (Appendix C). Modelled against measured annual totals at three to eight
  stations per pollutant: PM2.5 within −49% to +24%, PM10 within −16% to +11%. Source
  contributions are not evaluated; the authors say this is "more challenging".
- **Health impact** (Tables 3, A5). Applies risk functions per source: Jerrett, Hoek or
  Janssen for local PM2.5 and BC, Meister for coarse wear, and 6% per 10 µg/m³ above
  2 µg/m³ for long-range PM2.5. Its death counts are outputs of those choices, not observations.

## What it does not establish

- **Measured source exposure.** Wear and exhaust exposure are emission-inventory and
  dispersion outputs; the PM2.5 share of wear is an assumed constant.
- **Health effects of any source.** The deaths are computed from assumed relative risks.
- **Other cities.** Swedish studded-tyre conditions raise non-exhaust; Umeå is small and
  semi-rural.
- **Personal exposure.** It is ambient at the home address.

## What else it holds, unread

The supplement: gridded emissions and 50 m concentration rasters by source (GeoTIFF), and the
observations used for evaluation.

## Defects

The Discussion gives "local road traffic exhaust" as 10%, 14% and 2% of population-weighted
PM2.5; by Table A4 exhaust is about 4%, 3% and 1%, and 10%, 14% and 2% is exhaust plus wear.
Umeå's Biblioteket station is urban background in Table A1 and traffic in Table A2. A Crossref
query on 2026-10-20 for works updating its DOI returned none.

## Access constraints

CC BY 4.0, as the article states. The gridded population data are not free; they can be
ordered from Statistics Sweden.

## Currency

Exposure is for 2011. Fleet change since (Euro 6, electrification, fewer studded tyres in
central Stockholm) shifts exhaust against non-exhaust; a later model year would supersede it.
