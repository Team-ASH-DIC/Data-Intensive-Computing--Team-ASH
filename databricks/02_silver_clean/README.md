# 02 — Silver Cleaning

**Project:** Large-Scale Analysis of Heavy Rainfall Patterns Across the United States Using NASA GPM IMERG  
**Team ASH | EAS 587 | Phase 3**  
**Primary responsibility:** Akshitha Tolupunuri (collaborative team implementation)

## Purpose

The Silver layer converts the Bronze rainfall observations into a cleaned, validated dataset suitable for temporal and spatial analysis. We wanted to preserve valid zero-rainfall observations as well as heavy rainfall observations, since removing zeros would distort rainfall frequency and mean intensity.

## Notebooks and dependencies

| Artifact | Purpose |
|---|---|
| `02_silver_full_scale.ipynb` | Final full-scale cleaning and validation |
| Existing sample notebook | Earlier two-file prototype, retained for reference |

Run the environment setup and `../01_bronze_ingest/01_bronze_full_scale.ipynb` first. The final Bronze table must be complete. The implementation uses Databricks serverless compute, PySpark DataFrame operations and Delta tables in `workspace.team_ash`. The user needs permission to read Bronze and create the Silver table.

## Inputs and outputs

| Type | Databricks table |
|---|---|
| Input | `workspace.team_ash.bronze_rainfall_full` |
| Output | `workspace.team_ash.silver_rainfall_full` |

The input contains latitude, longitude, precipitation rate (mm/hr), observation timestamp, fill value, source file and observation date. The final Silver data adds rainfall date, hour and a heavy rainfall indicator; the source fill-value metadata is removed after cleaning.

## Implementation

1. Read the full Bronze Delta table and inspect its schema and row count.
2. Check for null, NaN, infinite, negative and fill-value precipitation readings. Retain valid zero values.
3. Validate the bounding box (24–50° N, 125–66° W) and observation timestamps. Remove duplicate observations using latitude, longitude and observation time as the key.
4. Derive date and hour fields from the observation timestamp. Mark observations with precipitation rate at least 5.3 mm/hr as heavy rainfall. This is our project-specific threshold, based on the 95th percentile of positive rainfall in the earlier analysis, not an official meteorological definition.
5. Materialize the cleaned data as a Delta table and validate counts, coverage, duplicates and precipitation statistics.

## What we tried and what changed

The original sample workflow was tested on two HDF5 files, producing 306,800 Bronze and Silver records, 1,181 heavy observations and a maximum rainfall rate of 34.17 mm/hr. That established the cleaning logic, but it could not establish full-period data quality.

For the full dataset we used Spark rather than collecting the raw observations into pandas. The initial table-write attempt using `errorifexists` was not supported in our execution environment. We used a temporary view and SQL `CREATE TABLE AS SELECT` (CTAS) instead. The final materialization took approximately 43.47 seconds in our recorded run; runtime may vary.

## Final results

| Validation measure | Result |
|---|---:|
| Bronze records | 316,924,400 |
| Silver records | 316,924,400 |
| Records removed | 0 |
| Retention | 100% |
| Distinct input files / timestamps | 2,066 / 2,066 |
| Zero-rainfall observations | 289,064,588 |
| Positive-rainfall observations | 27,859,812 |
| Heavy rainfall observations | 1,389,687 |
| Heavy observation frequency | 0.4385% |
| Mean precipitation rate | 0.1152 mm/hr |
| Maximum precipitation rate | 70.15 mm/hr |
| Invalid precipitation, coordinates or timestamps | 0 detected |
| Duplicate observation keys | 0 detected |

All ingested observations passed the implemented cleaning checks. This does not mean that every expected time interval was available: 94 of the intended 2,160 half-hour intervals are missing from the source inventory. The available period starts on August 2, 2025 at 23:00 UTC and ends September 14 at 23:30 UTC. Exact CONUS filtering is performed later in Use Case 1; Silver still covers the rectangular bounding box.

## Reproduction and verification

- On a fresh deployment, complete environment setup and Bronze ingestion, then import and execute the final Silver notebook in cell order. Use the same raw inventory and threshold to reproduce the recorded counts.
- In the completed shared workspace, do not rerun table-creation cells simply to inspect results. CTAS requires a new table name or a deliberately prepared empty destination. Do not delete the submitted tables; use a separate test schema if rebuilding, updating all table references consistently.
- A read-only check of the existing tables is:

```sql
SELECT 'Bronze' AS layer, COUNT(*) AS records
FROM workspace.team_ash.bronze_rainfall_full
UNION ALL
SELECT 'Silver', COUNT(*)
FROM workspace.team_ash.silver_rainfall_full;
```

Both counts should equal 316,924,400. The notebook contains the more detailed quality checks. Continue to `../03_gold_build/03_gold_full_scale.ipynb` after Silver is verified.

## Prototype retained

The earlier sample input `workspace.team_ash.bronze_rainfall_sample` and output `workspace.team_ash.silver_rainfall_sample` are retained as evidence of the initial experiment. They are not the final analytical inputs.
