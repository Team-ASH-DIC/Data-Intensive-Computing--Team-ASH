
# Secondary Dataset Integration — NOAA HRRR

## Objective

The purpose of introducing a secondary dataset was to extend
our rainfall analysis beyond historical observations and
investigate whether machine learning could improve existing
rainfall forecasts.

We selected NOAA's High-Resolution Rapid Refresh (HRRR)
forecast data and integrated it with NASA GPM IMERG rainfall
observations.

## Prototype Implementation

Initially, we experimented with the professor-provided HRRR
CSV dataset containing 4,470 forecast records.

However, the supplied forecasts were valid on June 1, 2025,
while our NASA sample represented August 4, 2025. The temporal
compatibility check returned zero matching intervals.

To resolve this issue, we downloaded historical HRRR forecast
data directly from the NOAA archive.

The initial prototype used two NASA HDF5 files and one
corresponding HRRR forecast.

Prototype results:

- NASA grid locations: 153,400
- Matched observations: 148,662
- Spatial matching coverage: 96.91%

The original prototype notebook and Delta tables are retained
for reference.

## Extended Implementation

Notebook: `04_secondary_extended.ipynb`

After validating the prototype, we extended the integration
to 11 selected forecast verification dates across the
study period.

### 1. Data Acquisition

Historical HRRR GRIB2 files were retrieved from the NOAA
public archive:

https://noaa-hrrr-bdp-pds.s3.amazonaws.com/

We used HTTP byte-range requests to extract only the required
accumulated precipitation (APCP) field instead of downloading
complete forecast files.

The selected field represents one-hour rainfall accumulation
between forecast hours 47 and 48.

A total of 11 GRIB2 files were successfully downloaded,
requiring approximately 3.77 MB of storage.

### 2. GRIB2 Processing

The downloaded files were decoded using pygrib.

We validated the following properties:

- Forecast verification date and time
- Forecast accumulation interval
- Precipitation units
- Geographical coordinates
- Missing and invalid precipitation values

The original HRRR grid dimensions were 1059 x 1799.

Accumulated precipitation expressed in kg/m2 was treated as
equivalent to rainfall depth in millimeters.

### 3. Temporal Alignment

NASA IMERG provides half-hourly precipitation rates in mm/hr,
whereas the selected HRRR field represents hourly accumulated
rainfall in mm.

To make the datasets comparable, we converted two consecutive
NASA precipitation rates into hourly rainfall accumulation:

Hourly rainfall (mm) = 0.5 * (rate_1 + rate_2)

The resulting observations were aligned with the corresponding
HRRR forecast verification timestamp in UTC.

### 4. Spatial Alignment

HRRR and NASA IMERG have different geographical grids.

We normalized longitude coordinates and grouped HRRR forecast
points into 0.1-degree geographical bins corresponding to
the IMERG grid.

The mean forecast rainfall within each bin was calculated.

We then used the CONUS geographical mapping created in
Use Case 1 to retain grid locations within the contiguous
United States.

Both datasets were joined using geographical grid coordinates
and forecast verification timestamps.

This bin-based averaging approach provided practical spatial
alignment, although it is not conservative area-weighted
regridding.

## Selected Forecast Dates

All verification timestamps are at 00:00 UTC in 2025.

Training dates:

- August 4
- August 8
- August 12
- August 16
- August 20
- August 24
- August 28
- September 1

Testing dates:

- September 5
- September 9
- September 13

The chronological separation supports evaluation on later,
unseen forecast dates.

## Input Data and Dependencies

Required Delta tables:

- workspace.team_ash.silver_rainfall_full
- workspace.team_ash.gold_conus_grid

HRRR storage location:

/Volumes/workspace/team_ash/secondary_data/extended/

Required tools and libraries:

- Databricks Serverless Compute
- PySpark and Spark SQL
- Python
- requests
- pygrib
- NumPy
- pandas

The environment setup, Bronze, Silver, Gold and Use Case 1
notebooks must be completed before this stage.

## Output Delta Tables

| Table | Records |
|---|---:|
| gold_hrrr_extended | 901,593 |
| gold_hourly_extended | 901,593 |
| gold_integrated_extended | 901,593 |

All tables are stored under workspace.team_ash.

The integrated dataset contains:

- Latitude and longitude
- State information
- Forecast verification timestamp
- HRRR forecast rainfall
- NASA IMERG observed rainfall
- Forecast lead information
- Training or testing designation

## Final Integration Results

| Metric | Result |
|---|---:|
| Forecast verification dates | 11 |
| CONUS grid locations per date | 81,963 |
| Total integrated observations | 901,593 |
| Training observations | 655,704 |
| Testing observations | 245,889 |
| Invalid integrated records | 0 |
| Duplicate integrated records | 0 |

The final integrated dataset provides the input for Linear
Regression, Random Forest and baseline forecast evaluation.

## What Worked and What Did Not

The original CSV dataset could be ingested successfully,
but its dates did not overlap with the NASA observations.

Historical GRIB2 retrieval resolved the temporal mismatch.

Byte-range requests reduced unnecessary downloads, while
geographical binning enabled the alignment of different
forecast and observation grids.

The prototype helped validate the integration logic before
extending it to additional forecast dates.

## Research Value

The secondary dataset enabled our second research use case:
evaluating whether machine learning can reduce rainfall
forecast errors relative to the original HRRR predictions.

Without this dataset, our project would have been limited
primarily to descriptive rainfall analysis.

The integrated data allowed us to compare forecasts with
observations and investigate forecasting performance across
different dates and geographical regions.

## Limitations

- Only 11 selected hourly forecast verification periods
  were evaluated.
- The extended forecasting experiment does not cover every
  hour of the primary rainfall dataset.
- Spatial bin averaging introduces approximation.
- NASA IMERG is a satellite-derived observational reference,
  not perfect ground truth.
- The same geographical locations occur in training and
  testing, although the verification dates are different.

Additional forecast dates, meteorological variables and
independent observational datasets could strengthen future
experiments.

## Reproduction Instructions

Execute the notebooks in the following order:

1. 00_environment_setup.ipynb
2. 01_bronze_full_scale.ipynb
3. 02_silver_full_scale.ipynb
4. 03_gold_full_scale.ipynb
5. 07_use_case_1.ipynb
6. 04_secondary_extended.ipynb

Ensure that the required volumes, libraries, source files
and Unity Catalog permissions are available.

For a fresh reproduction, use an appropriately configured
schema without conflicting output tables.

If the final tables already exist, validate the stored
outputs instead of unnecessarily recreating them.

## Validation

Run the following read-only SQL query:

```sql
SELECT
    COUNT(*) AS integrated_records,
    COUNT(DISTINCT valid_time_utc) AS forecast_dates
FROM workspace.team_ash.gold_integrated_extended;
```

Expected results:

- Integrated records: 901,593
- Forecast verification timestamps: 11

## Next Stage

Proceed to:

../05_modeling/05_modeling_extended.ipynb

The modeling stage uses the integrated forecast and
observation dataset to train and evaluate rainfall
forecast correction models.
