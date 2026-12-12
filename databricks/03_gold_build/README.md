# 03 — Gold Aggregation

**Project:** Large-Scale Analysis of Heavy Rainfall Patterns Across the United States Using NASA GPM IMERG  
**Team ASH | EAS 587 | Phase 3**  
**Primary responsibility:** Akshitha Tolupunuri (collaborative team implementation)

## Purpose

The Gold layer turns the cleaned half-hourly rainfall observations into smaller daily and location-level datasets. These summaries make it practical to explore rainfall patterns without repeatedly scanning more than 316 million individual observations. They also support the geographical filtering and state-level analysis in Use Case 1.

## Notebooks, inputs and outputs

The final executable is `03_gold_full_scale.ipynb`. The existing sample notebook remains as an earlier experiment. Run `../02_silver_clean/02_silver_full_scale.ipynb` before this stage. The notebook uses Spark SQL/PySpark on Databricks and writes Delta tables under `workspace.team_ash`.

| Type | Databricks table | Final rows |
|---|---|---:|
| Input | `workspace.team_ash.silver_rainfall_full` | 316,924,400 |
| Output | `workspace.team_ash.gold_daily_full` | 44 |
| Output | `workspace.team_ash.gold_spatial_full` | 153,400 |

## Implementation

### Daily summary

Group observations by UTC rainfall date. Calculate observation count, average and maximum precipitation rate, rainy and heavy observation counts, heavy rainfall frequency and mean accumulated rainfall per grid location. The frequency is the number of heavy observations divided by the total observations, multiplied by 100. For accumulation, a half-hour rate in mm/hr contributes its value multiplied by 0.5 hours. The mean daily accumulation is the sum of these contributions divided by the 153,400 grid locations.

We also record temporal coverage. A complete day has 48 half-hour timestamps and 7,363,200 grid-time observations (153,400 × 48). A partial day is retained in the daily summary for transparency, but excluded from the complete-day spatial analysis.

### Spatial summary

Use only the 43 complete days (August 3–September 14, 2025). Group by latitude and longitude and calculate observation count, mean and peak precipitation rate, accumulated rainfall, rainy and heavy observation counts and heavy rainfall frequency. Every location has 2,064 half-hour observations (43 × 48).

## What we tried and what changed

The original prototype used two half-hour observations at each of 153,400 locations. It produced two temporal summaries and a maximum hourly accumulation of 32.28 mm. That was useful for testing the aggregation formulas but insufficient to characterize the full study period.

The final version separates the daily coverage audit from the complete-day spatial summary. Pooling the incomplete August 2 observations into full-day comparisons would give unequal temporal coverage. We therefore retain the partial day in the daily audit and use complete days for comparable spatial summaries. Spark performs the aggregation before any compact results are collected for plotting.

## Final results

| Measure | Result |
|---|---:|
| Daily summary rows | 44 |
| Complete days | 43 |
| Incomplete days represented | 1 (August 2) |
| Complete-day period (UTC) | August 3–September 14, 2025 |
| Spatial grid locations | 153,400 |
| Observations per spatial location | 2,064 |

August 1 is absent from the ingested data; August 2 contains only two half-hour intervals. The 94 missing intervals are not imputed. The Gold outputs at this stage still represent the rectangular bounding box, not exclusively CONUS land/state locations. The exact grid-center classification is performed in Use Case 1.

## Hourly rainfall aggregation (prototype and extended workflow)

The original `workspace.team_ash.gold_hourly_sample` combined the two half-hour observations preceding August 4, 2025, 00:00 UTC. It retained 153,400 locations with two observations each, mean hourly rainfall of 0.1119 mm and maximum hourly rainfall of 32.28 mm. The earlier `gold_rainfall_sample` and `gold_spatial_sample` tables are also retained.

In the final secondary-data stage, the same rate-to-accumulation conversion is applied to the 11 selected HRRR verification hours after the CONUS grid is available. That extended hourly table is built by `../04_secondary_data/04_secondary_extended.ipynb`, not by the final Gold notebook in this directory.

## Reproduction and verification

1. Confirm environment setup, Bronze ingestion and Silver cleaning have completed.
2. On a fresh destination, execute `03_gold_full_scale.ipynb` in cell order. The account must have read access to Silver and permission to create Gold tables.
3. Validate the generated tables using the notebook's coverage and row-count checks. For the submitted workspace, use read-only queries instead of rerunning CTAS cells. If rebuilding, use a separate schema and adjust dependencies consistently.

```sql
SELECT 'Daily summary' AS artifact, COUNT(*) AS records
FROM workspace.team_ash.gold_daily_full
UNION ALL
SELECT 'Spatial summary', COUNT(*)
FROM workspace.team_ash.gold_spatial_full;
```

Expected counts are 44 and 153,400 respectively.

**Next step:** Run `../07_use_cases/07_use_case_1.ipynb` before the extended secondary-data notebook. Use Case 1 creates the CONUS grid mapping needed by the HRRR integration; the directory numbering alone is not the execution order.
