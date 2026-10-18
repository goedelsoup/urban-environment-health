//! air-quality-monitoring — connector stub. Source: EEA AQ e-reporting and OpenAQ station data.
//! Feeds: finding, exposure. Declared, not built.

/// What to aggregate.
#[derive(Debug, Clone)]
pub struct StationQuery {
    pub provider: String,
    pub pollutant: String,
    pub averaging_period: String,
    pub year: u16,
    pub jurisdiction: Option<String>,
    pub station_type: Option<String>,
}

/// One station aggregate as the provider yields it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct StationRecord {
    pub provider: String,
    pub station_id: String,
    pub station_type: String,
    pub area_type: String,
    pub jurisdiction: String,
    pub pollutant: String,
    pub averaging_period: String,
    pub year: u16,
    pub value: f64,
    pub unit: String,
    pub data_coverage: f64,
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
    fn fetch(&self, query: &StationQuery) -> Result<Vec<StationRecord>, FetchError>;
}
