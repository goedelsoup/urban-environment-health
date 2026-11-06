---
name: "Commission Directive (EU) 2015/996 — common noise assessment methods (CNOSSOS-EU)"
description: "The Commission directive of 19 May 2015 (OJ L 168, 1.7.2015) that replaced Annex II of Directive 2002/49/EC with the CNOSSOS-EU methods, to be used from 31 December 2018: each road vehicle is a point source 0.05 m above the road, and its sound power is the energetic sum of rolling noise L_WR = A_R + B_R·lg(v_m/v_ref) + ΔL_WR and propulsion noise, both with v_ref = 70 km/h, under stated reference conditions. Read from a Wayback snapshot of the EUR-Lex PDF."
type: document
obtained: true
retrieved: 2026-10-18
ttl_days: 3650
location:
  - kind: identifier
    value: wayback:20230507203114/https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32015L0996
    description: the identifier this entry was added by; the snapshot is the EUR-Lex PDF of the Official Journal text, 7 May 2023 (read)
---

# Commission Directive (EU) 2015/996 (CNOSSOS-EU)

## What it is

Commission Directive (EU) 2015/996 of 19 May 2015 establishing common noise assessment methods
according to Directive 2002/49/EC of the European Parliament and of the Council. *Official
Journal of the European Union*, L 168, 1 July 2015. It is binding legislation, addressed to the
member states. The snapshot captured the EUR-Lex PDF on 7 May 2023. A snapshot of the EUR-Lex
HTML address for the same CELEX number captured only a stub page.

## What was read

The recitals, the articles, and the road traffic source section of the Annex (§2.2: §2.2.1 the
traffic flow and vehicle categories, §2.2.2 the number and position of sources and the
reference conditions, §2.2.3 rolling noise, and the propulsion noise formula), as text
extracted from the PDF. Re-read 2026-11-05: §2.1.1 with its list of noise parameters and
units, the working-hours correction of §2.4.1, and the closing summation of §2.5.5
(equation 2.5.11). The rest of the propagation section, and the railway, industrial and
aircraft sections, were not read. References below are to sections of the Annex.

## What it establishes

- **What it does** (Article 1, recital 8, Article 2). "Annex II to Directive 2002/49/EC is
  replaced by the text set out in the Annex to this Directive." Member states use "these
  methods from 31 December 2018 onwards", and transposition is due "by 31 December 2018 at the
  latest".
- **The source** (§2.2.1–2.2.2). Each vehicle of categories 1 to 5 is represented by a point
  source 0.05 m above the road. The vehicle's speed v_m is the lower of the road's legal speed
  limit and the category's legal limit. Road-vehicle sound power is computed "for each octave
  band i from 125 Hz to 4 kHz", although noise calculations in general are defined from 63 Hz
  to 8 kHz and the temperature correction applies from 63 to 8 000 Hz. Sound power is the
  energetic sum of rolling noise and propulsion noise (2.2.2). Below 20 km/h the level at
  20 km/h is used. Category 4 (powered two-wheelers) has propulsion noise only.
  Aerodynamic noise is included in rolling noise.
- **The reference conditions** (§2.2.2). Constant speed on a flat road; air temperature
  20 °C; a virtual reference road surface, the average of dense asphalt concrete 0/11 and stone
  mastic asphalt 0/11, between 2 and 7 years old; a dry road surface; no studded tyres.
- **Rolling noise** (§2.2.3). L_WR = A_R + B_R·lg(v_m/v_ref) + ΔL_WR, with v_ref = 70 km/h.
  The corrections ΔL_WR are for road surface, studded tyres, acceleration and deceleration,
  and air temperature. The temperature correction makes rolling noise fall as temperature
  rises: it is K_m·(20 − τ), positive below 20 °C and negative above, with K_m 0.08 dB/°C for light
  vehicles and 0.04 dB/°C for heavy ones.
- **Units** (§2.1.1, re-read 2026-11-05). The list of noise parameters gives the 'in situ'
  sound power level of a point source, L_W, and its directional level per octave band,
  L_W,i,dir, in "[dB] (re. 10–12 W)", and sound pressure levels in "[dB] (re. 2 10–5 Pa)", as
  extracted (10⁻¹² W and 2·10⁻⁵ Pa). After equation 2.2.1, "LW′,m is expressed in dB (re. 10–12
  W/m)"; equation 2.2.2's L_WR,i,m "is the sound power level for rolling noise". No unit is
  printed for the coefficients themselves.
- **A-weighting** (§2.1.1; §2.5.5, re-read 2026-11-05). Octave-band results are summed into
  "the A-weighted long term average sound pressure level for the day, evening and night
  period, as defined in Annex I and referred to in Art. 5 of Directive 2002/49/EC", with "Ai
  denotes the A-weighting correction according to IEC 61672-1" (equation 2.1.1). The
  propagation section closes on the same sum at the receiver, L_Aeq,LT = 10·lg Σ
  10^((L_tot,LT,i + AWC_f,i)/10) (equation 2.5.11), "the long-term A-weighted sound pressure
  level at the receiver point on a specific reference time interval (e.g. day or evening, or
  night ...)". The weighting is applied to receiver levels, not to source sound power.
- **The periods** (§2.4.1, re-read 2026-11-05). The only durations given are an example in the
  industrial working-hours correction: "(e.g. day is 12 hours, evening is 4 hours, night is 8
  hours)". How the three period levels combine into Lden is left to Annex I of Directive
  2002/49/EC, which was not read.
- **Propulsion noise**. L_WP = A_P + B_P·(v_m − v_ref)/v_ref + ΔL_WP (2.2.11), with v_ref = 70 km/h;
  the corrections are for road surface, gradient and acceleration.

## What it does not establish

- **The current coefficients.** The coefficient table A_R, B_R, A_P and B_P (Appendix F of the
  Annex) was replaced by Delegated Directive (EU) 2021/1226; this entry does not hold the 2015
  values.
- **That a map was made with it.** The directive prescribes a method. It says nothing about
  whether any member state's strategic noise maps follow it.
- **Accuracy.** The text does not report how far computed levels agree with measurements.
- **Lden.** The Annex computes period levels; the Lden formula, with its evening and night
  weightings and period lengths, is in Annex I of Directive 2002/49/EC, not here.

## What else it holds, unread

The propagation method (§2.5) up to its closing summation, the railway, industrial and aircraft source sections, the
assessment of the number of people exposed, and the appendices. A corrigendum (CELEX
32015L0996R(01)) appears in the archive's index of the address and was not read.

## Defects

None found in what was read. The extracted text breaks some formulas across lines; the
formulas above were read from those lines.

## Access constraints

EUR-Lex's terms of reuse apply; they were not read. An archive holding a copy is not a licence
to redistribute it.

## Currency

The snapshot never changes. The directive's Annex has been amended since, by Delegated
Directive (EU) 2021/1226 at least; this entry holds the 2015 text, not the consolidated one.
