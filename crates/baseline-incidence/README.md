# baseline-incidence

Connector stub. **Declared, not built.**

- **Source:** baseline mortality and incidence rates by place, age, sex and cause. The WHO
  Mortality Database (deaths by ICD-10 cause as countries register them) and the Global Burden
  of Disease results (modelled incidence and mortality). GBD's terms of use must be checked
  before any of its values are committed here.
- **Feeds:** `health-outcome`, `population`

Reads rates per person-year for an outcome defined by an ICD-10 range, in an age band, for a
jurisdiction and year. These are the baseline rates the `attributable-burden` calculator
multiplies. A registered death count is an observation. A GBD estimate is the output of a
model, so it enters as a parameter of a population's baseline and never as a finding.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet. There is no `crates/Cargo.toml` workspace, so CI does not build this crate.
