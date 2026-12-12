# 07 — Research Use Cases

**Project:** Large-Scale Analysis of Heavy Rainfall Patterns Across the United States Using NASA GPM IMERG  
**Team ASH | EAS 587 | Phase 3**

**Primary responsibilities:** Akshitha Tolupunuri — Use Case 1; Harini Karnati — Use Case 2. The implementation was developed collaboratively in the shared workspace. Both contributors should review this combined guide.

## Use Case 1 — Where and when did heavy rainfall occur?

**Notebook:** `07_use_case_1.ipynb`

### Research question and significance

How did heavy rainfall frequency, intensity and geographical distribution vary across the contiguous United States during the available study period? Identifying where and when heavy rainfall is concentrated can support retrospective weather analysis, regional risk screening and further investigation by researchers and emergency planning teams. The results are descriptive, not flood forecasts or operational alerts.

### Data and approach

Inputs are `workspace.team_ash.gold_spatial_full`, `gold_daily_full` and the cleaned full-scale rainfall observations in `silver_rainfall_full`. All table names in this guide use the `workspace.team_ash` schema. We use the 43 complete days from August 3 to September 14, 2025 (UTC) and the project-specific heavy rainfall threshold of 5.3 mm/hr.

The initial Gold results covered a rectangular bounding box including locations outside the United States. To make the geographical analysis more meaningful, we downloaded the 2025 U.S. Census cartographic state boundaries (1:500,000 scale):

https://www2.census.gov/geo/tiger/GENZ2025/shp/cb_2025_us_state_500k.zip

Using GeoPandas, we excluded Alaska, Hawaii and territories, aligned coordinates to EPSG:4326 and performed a grid-center spatial join against the state polygons. We retained 81,963 of the 153,400 bounding-box locations and excluded 71,437. The result includes the 48 contiguous states and the District of Columbia (49 jurisdictions), with no duplicate grid assignments. State and daily summaries are computed over the classified locations; frequency means the percentage of grid-time observations meeting the heavy threshold, not the percentage of calendar days with heavy rainfall.

### Outputs and evidence

| Final table | Rows | Purpose |
|---|---:|---|
| `gold_conus_grid` | 81,963 | Grid coordinates and state mapping |
| `gold_state_rainfall_full` | 49 | State/DC rainfall summaries |
| `gold_conus_daily_full` | 43 | Complete-day CONUS rainfall summaries |

| Key finding | Result |
|---|---:|
| CONUS grid-time observations | 169,171,632 |
| Positive-rainfall observations | 10,531,745 |
| Heavy rainfall observations | 477,936 |
| Overall heavy rainfall frequency | 0.2825% |
| Highest state frequency | Florida, 1.3272% |
| Florida heavy observations | 38,269 |
| Florida mean accumulated rainfall | 314.7774 mm |
| Highest daily frequency | August 13, 0.6103% |
| Heavy observations on August 13 | 24,012 |

Georgia (0.7738%) and South Carolina (0.6833%) followed Florida in the state ranking. September 6 had a heavy rainfall frequency of 0.5634% and a mean daily accumulation of 4.2394 mm. A spatial hotspot map, state ranking and daily trend chart help explain why frequency, intensity and accumulation should be considered separately.

### Iteration and limitations

The bounding-box analysis was useful as a first step but included grid centers outside CONUS. The state-polygon join addressed this. During visualization, a decimal/float type mismatch in the percentile-based color scaling was resolved by explicitly converting the plotted values to float.

The grid-center join is an approximate geographical classification, not an area-weighted rainfall estimate. Coastal/border grid cells may be imperfectly represented. Equal grid counts are not equal physical areas at different latitudes. The missing 94 intervals were not filled; the analysis uses complete days only. These findings describe this period rather than long-term climatology, and the threshold is a project convention rather than an official hazard definition.

### Reproduction

After environment setup, full Bronze, Silver and Gold, execute `07_use_case_1.ipynb` in order. The workspace must have Spark, pandas, GeoPandas and access to the Census boundary file (or an equivalent locally available copy of the same file). Plotting uses Matplotlib. Verify the three table counts above before proceeding to the secondary-data stage. In the submitted workspace use existing tables for inspection; table creation is not intended as an unconditional repeatable overwrite.

---

## Use Case 2 — Can ML improve HRRR rainfall forecasts?

**Notebook:** `07_use_case_2.ipynb`

### Research question and significance

Can Linear Regression or Random Forest reduce the error of NOAA HRRR hourly precipitation forecasts relative to NASA IMERG estimates? We also wanted to know whether the improvements were consistent across dates and locations. This can help forecast analysts identify where statistical correction is useful and where it should be applied cautiously.

### Inputs and method

This stage depends on the final extended HRRR integration and ML notebook. It reads `gold_model_predictions_extended` (245,889 test predictions) and uses the final evaluation metrics from `gold_model_metrics_extended` for context. The model target is IMERG-estimated hourly accumulation, not direct ground-truth gauge measurements.

The final experiment uses 11 fixed forecast verification times at 00:00 UTC and a 48-hour lead (47–48 hour accumulation). Eight dates are used for training; September 5, 9 and 13, 2025 are held out for testing. Each held-out date contains 81,963 CONUS locations. Models are compared with raw HRRR and a zero-rainfall baseline using MAE, RMSE and signed bias (prediction minus observation), all in mm. Rainy locations are those with positive observed hourly rainfall. We aggregate errors by date and evaluation scope, by state/DC and by grid location.

### Outputs and evidence

| Final table | Rows |
|---|---:|
| `gold_daily_model_performance` | 24 (3 dates × 4 approaches × 2 scopes) |
| `gold_state_model_performance` | 49 |
| `gold_grid_model_error_extended` | 81,963 |

**Overall test RMSE by date (mm; lower is better):**

| Date (UTC) | HRRR | Zero | Linear Regression | Random Forest |
|---|---:|---:|---:|---:|
| Sep 5 | 0.8810 | 0.6669 | 0.6436 | 0.6851 |
| Sep 9 | 0.7823 | 0.6619 | 0.6504 | 0.6557 |
| Sep 13 | 0.8778 | 0.6680 | 0.6592 | 0.6639 |

Linear Regression had the lowest overall RMSE on each held-out date. Both ML models improved rainy-location MAE and RMSE versus HRRR on all three dates, but both increased overall MAE versus HRRR. The zero baseline has the lowest aggregate overall MAE because roughly 86.23% of test observations are dry. Linear Regression reduced overall RMSE by 23.24% and rainy-location MAE by 15.35% relative to raw HRRR (from unrounded aggregate metrics). HRRR retained the smallest absolute rainy-location bias. No approach won on every metric.

**Geographical comparison of Linear Regression versus HRRR:**

| Grid-level RMSE outcome | Locations | Share |
|---|---:|---:|
| Improved | 22,353 | 27.27% |
| Worsened | 57,354 | 69.98% |
| Unchanged | 2,256 | 2.75% |
| Total | 81,963 | 100% |

Linear Regression improved pooled RMSE in 31 of 49 state/DC jurisdictions and worsened it in 18. Florida showed the largest absolute state-level reduction, from approximately 3.6200 mm to 2.1266 mm (41.25%). The grid-level map and date-wise RMSE chart are saved in `/Volumes/workspace/team_ash/artifacts/visualizations/` as `ml_geographical_improvement.png` and `datewise_model_rmse.png`.

### Iteration and interpretation

The initial two-file prototype used a spatial group split for a single verification hour. The extended experiment tests temporal generalization across three held-out dates, with the same locations represented in training and testing. It is not a spatial generalization test. The aggregate score alone did not reveal regional trade-offs, which motivated the date, state and grid analyses in this notebook.

Overall RMSE can improve even if most individual locations worsen: squared errors give greater weight to large errors, so improvements at a smaller number of high-error locations can outweigh many small deteriorations. Grid classification is based on exact RMSE comparisons over just three observations per location; no practical-significance tolerance was applied. The analysis does not establish statistical significance or operational readiness. More forecast times, storm events and independent spatial testing are needed.

### Reproduction

Run the extended secondary-data and modeling notebooks after Use Case 1. The AI experiment is independent of this notebook's error aggregation but is executed before Use Case 2 in the team workflow. Execute `07_use_case_2.ipynb` in a fresh, consistently configured destination to create the three analytical tables and two figures. Dependencies include Databricks Spark SQL/PySpark, pandas and Matplotlib, plus access to the output volume. Avoid overwriting the submitted artifacts when simply verifying the results.

---

## Full execution order and read-only audit

Environment setup → Bronze → Silver → Gold → **Use Case 1** → Secondary integration → Modeling → AI query → **Use Case 2** → Final results story/dashboard.

```sql
SELECT 'CONUS grid' AS artifact, COUNT(*) AS records
FROM workspace.team_ash.gold_conus_grid
UNION ALL
SELECT 'State rainfall', COUNT(*) FROM workspace.team_ash.gold_state_rainfall_full
UNION ALL
SELECT 'Daily rainfall', COUNT(*) FROM workspace.team_ash.gold_conus_daily_full
UNION ALL
SELECT 'Daily model', COUNT(*) FROM workspace.team_ash.gold_daily_model_performance
UNION ALL
SELECT 'State model', COUNT(*) FROM workspace.team_ash.gold_state_model_performance
UNION ALL
SELECT 'Grid model', COUNT(*) FROM workspace.team_ash.gold_grid_model_error_extended;
```

Expected counts in the above order: 81,963; 49; 43; 24; 49; 81,963. The final workspace row-count audit matched all six expectations. Continue to `../08_dashboard_results_story/08_final_results_story.ipynb` to present the combined findings.
