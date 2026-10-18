//! baseline-incidence — connector stub. Source: WHO Mortality Database and GBD results.
//! Feeds: health-outcome, population. Declared, not built.

/// Which rate to fetch.
#[derive(Debug, Clone)]
pub struct RateQuery {
    pub provider: String,
    pub icd10: String,
    pub jurisdiction: String,
    pub year: u16,
    pub age_band: Option<String>,
}

/// One rate as the provider yields it, before it becomes a corpus value.
#[derive(Debug, Clone)]
pub struct RateRecord {
    pub provider: String,
    pub icd10: String,
    pub jurisdiction: String,
    pub year: u16,
    pub age_band: String,
    pub sex: Option<String>,
    pub rate_per_100k: f64,
    pub count: Option<u64>,
    /// True when the provider modelled the value rather than registering it.
    pub modelled: bool,
}

/// Retrieval failed, or the connector is running offline with no fixture for the query.
#[derive(Debug)]
pub enum FetchError {
    Unavailable(String),
    NoFixture,
    NotImplemented,
}

/// The retrieval interface every implementation of this connector provides.
pub trait Connector {
    fn fetch(&self, query: &RateQuery) -> Result<Vec<RateRecord>, FetchError>;
}
