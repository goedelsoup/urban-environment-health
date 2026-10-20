---
name: "WHO HEAT online tool (heatwalkingcycling.org) — version labels, 2023–2026"
description: "The version label the HEAT web application served, read from its page title in Wayback Machine snapshots and on the live site: v5.0.6 to July 2023, v5.2.0 from August 2023 to at least 12 July 2024, v5.3.0 from at least 4 October 2024 and still on 20 October 2026. v5.3.0 was live before the 2024 methods document appeared (29 October 2024), which names 5.2 as the newest version. No change log for 5.3 could be read: the site's news and content load only inside the running Shiny app."
type: document
obtained: true
retrieved: 2026-10-20
ttl_days: 90
location:
  - kind: identifier
    value: wayback:20241004141608/https://www.heatwalkingcycling.org/
    description: the identifier this entry was added by; the earliest snapshot found that serves v5.3.0 (page title read)
  - kind: url
    value: https://www.heatwalkingcycling.org/
    description: the live site, fetched 2026-10-20 (page title and static scripts read)
---

# WHO HEAT online tool — version labels

## What it is

The HEAT web application at heatwalkingcycling.org, run by the WHO Regional Office for Europe.
It is an R Shiny app, so the landing page holds a frame, a title and scripts; the text of its
sections (news, how HEAT works, user guide, archive) arrives over the app's websocket. This
entry records only what the static page shows: the version label in its `<title>`.

## What was read

The `<title>` of the landing page in Wayback Machine snapshots: one per month from January
2023 to July 2024, then 4 October 2024, 6 November 2024 and 4 January 2025, the last snapshot
the archive holds. Snapshots from August and September 2024 came back empty. Then the live page
on 20 October 2026, with its two site scripts (`heat5.js`, `heat5_website.js`), which were
searched for version or news text and hold none.

## What it establishes

- **v5.0.6** from January to July 2023.
- **v5.2.0** from 29 August 2023 to at least 12 July 2024: the e-bike release the 2024 methods
  call the newest.
- **v5.3.0** from at least 4 October 2024, in November 2024 and January 2025, and on the live
  site on 20 October 2026. The change came between 12 July and 4 October 2024.
- So v5.3.0 predates the English 2024 methods (29 October 2024) by at least three weeks, and
  has been the label for two years.

## What it does not establish

- **What changed in 5.3.** No release note, change log or methods text for it was found; the
  version label is all the static page shows.
- **That parameters are unchanged in the running tool.** The defaults inside the app were not
  inspected. A minor version may change the interface, data or parameters alike.
- **That nothing changed within 5.3.0.** The scripts' query strings differ between every
  snapshot and look like cache-busters, not builds; they were not used.

## What else it holds, unread

The app's news, archive and "how HEAT works" pages, readable only in a browser session, and
the default values the calculator applies.

## Defects

None in the material read.

## Access constraints

Public website; WHO terms of use. The Internet Archive refused requests intermittently while
this was read.

## Currency

A live site. Read 2026-10-20; a short TTL, since the version label can change at any release.
