
# Final Dashboard and Results Story

## Objective

The purpose of this stage was to bring together
the findings from our rainfall analysis, machine
learning experiments and Generative AI evaluation.

We developed a final results notebook and an
interactive Databricks dashboard to communicate
the major findings of both research use cases.

## Files

- 08_final_results_story.ipynb
- team_ash_dashboard.lvdash.json
- README.md

The notebook summarizes the final analytical
results and produces additional visualizations.

The dashboard definition contains the SQL datasets
and visualization configurations used in the
published Databricks dashboard.

## Tools Used

- Databricks
- Spark SQL
- PySpark
- Delta Lake
- pandas
- Matplotlib
- Databricks AI/BI Dashboards

## Input Delta Tables

The final results notebook and dashboard use
analytical tables stored under workspace.team_ash.

Important input tables include:

- gold_state_rainfall_full
- gold_conus_daily_full
- gold_model_metrics_extended
- gold_daily_model_performance
- gold_state_model_performance
- gold_grid_model_error_extended
- gold_ai_evaluation_extended

These tables contain the outputs of the earlier
rainfall analysis, modeling and AI experiments.

## Dashboard Visualizations

The published dashboard contains six main
visualizations.

### 1. Overall Model Performance

Compares MAE and RMSE for the original HRRR
forecast, Zero Rainfall Baseline, Linear
Regression and Random Forest.

### 2. State-Level Rainfall Rankings

Displays the ten states with the highest
heavy rainfall frequency during the selected
study period.

### 3. Daily Rainfall Trends

Shows how heavy rainfall frequency changed
across the 43 complete observation days.

### 4. Date-Wise Model Performance

Compares forecast RMSE across the three
held-out testing dates.

### 5. Geographical Model Impact

Displays the number of geographical grid
locations where Linear Regression improved,
worsened or did not change forecast RMSE.

### 6. Generative AI Evaluation

Compares the manually evaluated scores of
the basic and structured AI prompts.

## Use Case 1 - Final Findings

The complete-day rainfall analysis covered
43 days and 81,963 CONUS grid locations.

| Metric | Result |
|---|---:|
| Complete observation days | 43 |
| CONUS grid locations | 81,963 |
| Rainfall observations | 169,171,632 |
| Heavy rainfall observations | 477,936 |

Florida recorded the highest heavy rainfall
frequency at approximately 1.3272%.

August 13, 2025 recorded the highest daily
CONUS heavy rainfall frequency of approximately
0.6103%.

These findings demonstrate that heavy rainfall
was unevenly distributed across regions
and observation dates.

## Use Case 2 - Final Findings

The extended forecasting experiment compared
machine learning corrections against the
original NOAA HRRR forecast.

Linear Regression reduced overall RMSE by
approximately 23.24% and rainy-location MAE
by approximately 15.35%.

However, both machine learning models increased
overall MAE compared with the original forecast.

Linear Regression achieved the lowest overall
RMSE across all three held-out forecast dates.

State-level analysis showed improved RMSE in
31 of the 49 evaluated regions.

### Geographical Performance

| Impact | Grid Locations |
|---|---:|
| Improved | 22,353 |
| Worsened | 57,354 |
| Unchanged | 2,256 |
| Total | 81,963 |

Although overall RMSE decreased, most individual
grid locations experienced an increase in
local RMSE.

This demonstrates why geographical analysis
and multiple evaluation metrics are important
when interpreting model performance.

## Generative AI Findings

| Prompt | Final Evaluation Score |
|---|---:|
| Basic Prompt | 1/6 |
| Structured Prompt | 4/6 |

The structured prompt satisfied three additional
manual evaluation criteria.

However, incorrect and unsupported statements
were still present in the generated responses.

The results demonstrate that AI can assist
research interpretation, but its conclusions
must be verified against numerical evidence.

## Saved Visualizations

The final visualization artifacts are stored in:

/Volumes/workspace/team_ash/artifacts/visualizations/

Files include:

- datewise_model_rmse.png
- ml_geographical_improvement.png
- final_state_rainfall.png
- final_model_comparison.png
- final_geographical_impact.png

These visualizations complement the interactive
dashboard and support the final research story.

## Published Dashboard

Dashboard name:

Team ASH - Rainfall Analytics

Dashboard URL:

https://dbc-f48458ef-d4fe.cloud.databricks.com/dashboardsv3/01f1efc276de164eb5d36b1df8ccf611/published?o=7474644448504517

Appropriate Databricks workspace and dashboard
permissions are required to access the results.

## What Worked and What Did Not

Using aggregated Delta tables allowed us to
visualize the results without loading the
entire primary rainfall dataset into memory.

The dashboard brought together rainfall trends,
model performance and AI evaluation in a
single interface.

The separate date-wise and geographical
visualizations helped identify limitations
that were not apparent from overall model
evaluation alone.

During development, adding notebook charts
directly to the dashboard was unsuccessful.
The final dashboard was instead configured
using SQL datasets and individual visualizations.

## Reproduction Instructions

1. Complete the Bronze, Silver and Gold stages.
2. Complete Use Case 1.
3. Complete the extended HRRR integration.
4. Complete the machine learning implementation.
5. Complete the Generative AI experiment.
6. Execute 07_use_case_2.ipynb.
7. Execute 08_final_results_story.ipynb.
8. Import team_ash_dashboard.lvdash.json
   into the Databricks dashboard environment.
9. Verify that the required Delta tables exist.
10. Configure the required compute and access
    permissions, then publish the dashboard.

If the final tables already exist, inspect
their contents instead of unnecessarily
reprocessing the original rainfall dataset.

## Limitations

- The primary dataset contains 94 missing
  half-hour observation intervals.
- The heavy rainfall threshold is specific
  to this project.
- Forecast evaluation covers only three
  held-out hourly verification periods.
- Grid-level model improvements are based
  on three observations per location.
- The AI evaluation covers a limited number
  of generated responses.
- Dashboard access depends on the available
  workspace, tables and permissions.

## Conclusion

The final results notebook and dashboard
summarize the complete Phase 3 investigation.

The findings highlight regional differences
in heavy rainfall frequency, the benefits and
trade-offs of machine learning corrections,
and the importance of verifying AI-generated
research interpretations.
