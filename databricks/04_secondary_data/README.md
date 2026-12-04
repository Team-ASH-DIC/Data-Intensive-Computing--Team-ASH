# Secondary Dataset

## Purpose

Introduce historical NOAA HRRR rainfall forecasts to support rainfall forecast evaluation and comparison with NASA IMERG observations.

## Implementation

The professor-provided HRRR CSV sample was loaded into a Spark DataFrame and saved as a Delta table.

## Input

HRRR forecast CSV stored in:

/Volumes/workspace/team_ash/secondary_data/

## Output

workspace.team_ash.bronze_hrrr_sample

## Results

Successfully ingested 4,470 forecast records containing six columns.

## Limitations

The supplied forecast sample does not overlap with the dates of the current NASA sample. Temporal alignment, spatial alignment and verification of rainfall accumulation intervals are required before forecast comparison and modeling.

## Reproduction

Run the environment setup notebook, upload the HRRR CSV file to the secondary data volume and execute the secondary data notebook.

## Dataset Compatibility Validation

We checked the temporal and geographical coverage of the HRRR forecast sample before attempting integration with NASA IMERG.

The HRRR sample contains 4,470 records with a forecast lead time of 48 hours, valid on June 1, 2025, at 00:00 UTC.

Our NASA sample represents hourly rainfall accumulation ending on August 4, 2025, at 00:00 UTC.

The temporal compatibility query returned zero matching intervals. Additional historical forecast data is therefore required before performing spatial alignment and forecast evaluation.

## Historical Forecast Retrieval and Integration

We retrieved historical HRRR forecast data directly from the NOAA archive using HTTP byte-range requests. Only the required one-hour accumulated precipitation field was downloaded, reducing unnecessary data transfer.

The GRIB2 file was decoded using pygrib. Forecast metadata was validated to confirm the accumulation interval and correct ending timestamp.

HRRR forecast points were aggregated into 0.1-degree grid cells to match the spatial resolution of NASA IMERG. Both datasets were then joined using geographical grid keys and matching UTC timestamps.

## Additional Delta Tables

- workspace.team_ash.silver_hrrr_matched_sample
- workspace.team_ash.gold_hrrr_grid_sample
- workspace.team_ash.gold_integrated_sample

## Integration Results

- HRRR records processed: 1,638,757
- NASA hourly records: 153,400
- Matched records: 148,662
- Nominal matching coverage: 96.91%

## Baseline Forecast Evaluation

- Mean bias: 0.0557 mm
- MAE: 0.2495 mm
- RMSE: 1.4994 mm

The results indicate that HRRR overpredicted rainfall on average during the selected hourly interval.

## Limitations

The integration currently covers one forecast hour within the selected geographical bounding box. Further temporal coverage, exact CONUS filtering and spatial validation are required for the complete analysis.