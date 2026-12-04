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