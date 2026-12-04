# Gold Aggregation

## Purpose

Transform cleaned rainfall observations into analytical summaries for temporal and geographical analysis.

## Implementation

Spark SQL was used to calculate rainfall frequency, intensity, maximum rainfall and accumulated rainfall across observation times and geographical locations.

## Input

workspace.team_ash.silver_rainfall_sample

## Outputs

- workspace.team_ash.gold_rainfall_sample
- workspace.team_ash.gold_spatial_sample

## Results

- Temporal summaries: 2
- Geographical grid locations: 153,400
- Observations per location: 2
- Maximum hourly rainfall accumulation: 32.28 mm

A bar chart was created to compare heavy rainfall observations across the two half-hour intervals.

## Limitations

The results currently represent one hour of observations. They should not be interpreted as findings for the complete study period or exclusively for locations within CONUS.

## Reproduction

Execute the Silver cleaning notebook followed by all cells in the Gold notebook.

## Hourly Rainfall Aggregation

We converted half-hourly precipitation rates into hourly rainfall accumulation by multiplying each observation by 0.5 and adding the two measurements.

Only grid locations containing both required half-hour observations were retained.

### Additional Output

workspace.team_ash.gold_hourly_sample

### Validation Results

- Total grid locations: 153,400
- Observations per location: 2
- Average hourly rainfall: 0.1119 mm
- Maximum hourly rainfall: 32.28 mm
- Hour-ending timestamp: August 4, 2025, 00:00 UTC

This table prepares the NASA observations for comparison with compatible hourly HRRR rainfall forecasts.