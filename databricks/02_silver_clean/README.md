# Silver Cleaning

## Purpose

Clean and validate the rainfall observations stored in the Bronze layer.

## Implementation

The notebook checks missing values, invalid precipitation values and duplicate observations. It also creates a heavy rainfall indicator using the 5.3 mm/hr threshold established in Phase 2.

## Input

workspace.team_ash.bronze_rainfall_sample

## Output

workspace.team_ash.silver_rainfall_sample

## Results

- Bronze records: 306,800
- Silver records: 306,800
- Records removed: 0
- Heavy rainfall observations: 1,181
- Maximum rainfall rate: 34.17 mm/hr

All observations passed the implemented cleaning checks for the selected sample.

## Limitations

The cleaning results currently apply only to the two-file sample. Full dataset validation and exact CONUS filtering are pending.

## Reproduction

Execute the Bronze ingestion notebook followed by all cells in the Silver notebook.