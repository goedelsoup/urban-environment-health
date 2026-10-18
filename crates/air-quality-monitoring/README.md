# air-quality-monitoring

Connector stub. **Declared, not built.**

- **Source:** air-quality monitoring station data. The European Environment Agency's air-quality
  e-reporting (the validated data member states report under the Ambient Air Quality
  Directives) and OpenAQ (an aggregator of government and research monitors worldwide).
- **Feeds:** `finding`, `exposure`

Reads station time series: per station, the pollutant, its averaging period, the value and the
station's classification (traffic, background, industrial; urban, suburban, rural). It returns
aggregates over a period, such as an annual mean or a count of exceedance days, as candidate
`finding` nodes with `method: measurement-campaign` that `measures` an `exposure`. They are
tagged with the station's jurisdiction and year. A station reading is an observation, not a
model run, so it can enter as a finding. A modelled concentration field cannot.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet. There is no `crates/Cargo.toml` workspace, so CI does not build this crate.
