# Databricks notebook source

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pyspark.sql import functions as F

spark.conf.set("spark.sql.session.timeZone", "UTC")

PREDICTIONS_TABLE = (
    "workspace.team_ash.gold_model_predictions_extended"
)

METRICS_TABLE = (
    "workspace.team_ash.gold_model_metrics_extended"
)

predictions_df = spark.table(PREDICTIONS_TABLE)

metrics_pdf = (
    spark.table(METRICS_TABLE)
    .orderBy("evaluation_scope", "model")
    .toPandas()
)

print("USE CASE 2 ENVIRONMENT VALIDATION")
print("=" * 50)

print("Prediction records:", predictions_df.count())
print("Model evaluation records:", len(metrics_pdf))

print("\nPREDICTION TABLE SCHEMA")
predictions_df.printSchema()

print("\nAVAILABLE TEST DATES")

predictions_df.groupBy(
    "valid_time_utc"
).count().orderBy(
    "valid_time_utc"
).show(truncate=False)

print("\nMODEL PERFORMANCE SUMMARY")

print(
    metrics_pdf.round(4).to_string(index=False)
)


# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE workspace.team_ash.gold_daily_model_performance
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC WITH model_predictions AS (
# MAGIC
# MAGIC     SELECT
# MAGIC         valid_time_utc,
# MAGIC         observed_rainfall_mm,
# MAGIC         is_rainy,
# MAGIC         model,
# MAGIC         predicted_mm
# MAGIC
# MAGIC     FROM workspace.team_ash.gold_model_predictions_extended
# MAGIC
# MAGIC     LATERAL VIEW STACK(
# MAGIC         4,
# MAGIC         'HRRR Baseline',
# MAGIC             CAST(forecast_rainfall_mm AS DOUBLE),
# MAGIC         'Zero Baseline',
# MAGIC             CAST(zero_prediction_mm AS DOUBLE),
# MAGIC         'Linear Regression',
# MAGIC             CAST(lr_prediction_mm AS DOUBLE),
# MAGIC         'Random Forest',
# MAGIC             CAST(rf_prediction_mm AS DOUBLE)
# MAGIC     ) m AS model, predicted_mm
# MAGIC
# MAGIC ),
# MAGIC
# MAGIC evaluation_data AS (
# MAGIC
# MAGIC     SELECT *,
# MAGIC         'Overall' AS evaluation_scope
# MAGIC     FROM model_predictions
# MAGIC
# MAGIC     UNION ALL
# MAGIC
# MAGIC     SELECT *,
# MAGIC         'Rainy Locations' AS evaluation_scope
# MAGIC     FROM model_predictions
# MAGIC     WHERE is_rainy = TRUE
# MAGIC
# MAGIC )
# MAGIC
# MAGIC SELECT
# MAGIC     TO_DATE(valid_time_utc) AS forecast_date,
# MAGIC
# MAGIC     model,
# MAGIC
# MAGIC     evaluation_scope,
# MAGIC
# MAGIC     COUNT(*) AS observations,
# MAGIC
# MAGIC     AVG(
# MAGIC         ABS(predicted_mm - observed_rainfall_mm)
# MAGIC     ) AS mae,
# MAGIC
# MAGIC     SQRT(
# MAGIC         AVG(
# MAGIC             POWER(
# MAGIC                 predicted_mm - observed_rainfall_mm, 2
# MAGIC             )
# MAGIC         )
# MAGIC     ) AS rmse,
# MAGIC
# MAGIC     AVG(
# MAGIC         predicted_mm - observed_rainfall_mm
# MAGIC     ) AS bias
# MAGIC
# MAGIC FROM evaluation_data
# MAGIC
# MAGIC GROUP BY
# MAGIC     TO_DATE(valid_time_utc),
# MAGIC     model,
# MAGIC     evaluation_scope;
# MAGIC

# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC
# MAGIC SELECT
# MAGIC     forecast_date,
# MAGIC     evaluation_scope,
# MAGIC     model,
# MAGIC     observations,
# MAGIC     ROUND(mae, 4) AS mae,
# MAGIC     ROUND(rmse, 4) AS rmse,
# MAGIC     ROUND(bias, 4) AS bias
# MAGIC
# MAGIC FROM workspace.team_ash.gold_daily_model_performance
# MAGIC
# MAGIC ORDER BY
# MAGIC     forecast_date,
# MAGIC     evaluation_scope,
# MAGIC     model;
# MAGIC

# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE workspace.team_ash.gold_state_model_performance
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC WITH state_metrics AS (
# MAGIC
# MAGIC     SELECT
# MAGIC         state_code,
# MAGIC
# MAGIC         COUNT(*) AS observations,
# MAGIC
# MAGIC         COUNT_IF(is_rainy) AS rainy_observations,
# MAGIC
# MAGIC         AVG(hrrr_absolute_error_mm) AS hrrr_mae,
# MAGIC
# MAGIC         AVG(lr_absolute_error_mm) AS lr_mae,
# MAGIC
# MAGIC         AVG(rf_absolute_error_mm) AS rf_mae,
# MAGIC
# MAGIC         SQRT(AVG(POWER(
# MAGIC             forecast_rainfall_mm - observed_rainfall_mm, 2
# MAGIC         ))) AS hrrr_rmse,
# MAGIC
# MAGIC         SQRT(AVG(POWER(
# MAGIC             lr_prediction_mm - observed_rainfall_mm, 2
# MAGIC         ))) AS lr_rmse,
# MAGIC
# MAGIC         SQRT(AVG(POWER(
# MAGIC             rf_prediction_mm - observed_rainfall_mm, 2
# MAGIC         ))) AS rf_rmse
# MAGIC
# MAGIC     FROM workspace.team_ash.gold_model_predictions_extended
# MAGIC
# MAGIC     GROUP BY state_code
# MAGIC
# MAGIC )
# MAGIC
# MAGIC SELECT
# MAGIC     *,
# MAGIC
# MAGIC     hrrr_rmse - lr_rmse AS lr_rmse_improvement_mm,
# MAGIC
# MAGIC     hrrr_rmse - rf_rmse AS rf_rmse_improvement_mm,
# MAGIC
# MAGIC     CASE
# MAGIC         WHEN hrrr_rmse > 0 THEN
# MAGIC             100.0 * (hrrr_rmse - lr_rmse) / hrrr_rmse
# MAGIC     END AS lr_rmse_improvement_percentage
# MAGIC
# MAGIC FROM state_metrics;
# MAGIC

# COMMAND ----------

# MAGIC
# MAGIC %sql
# MAGIC
# MAGIC CREATE TABLE workspace.team_ash.gold_grid_model_error_extended
# MAGIC USING DELTA
# MAGIC AS
# MAGIC
# MAGIC WITH grid_metrics AS (
# MAGIC
# MAGIC     SELECT
# MAGIC         latitude,
# MAGIC         longitude,
# MAGIC         state_code,
# MAGIC
# MAGIC         COUNT(*) AS observations,
# MAGIC
# MAGIC         COUNT_IF(is_rainy) AS rainy_observations,
# MAGIC
# MAGIC         AVG(observed_rainfall_mm)
# MAGIC             AS mean_observed_rainfall_mm,
# MAGIC
# MAGIC         AVG(hrrr_absolute_error_mm)
# MAGIC             AS hrrr_mae,
# MAGIC
# MAGIC         AVG(lr_absolute_error_mm)
# MAGIC             AS lr_mae,
# MAGIC
# MAGIC         AVG(rf_absolute_error_mm)
# MAGIC             AS rf_mae,
# MAGIC
# MAGIC         SQRT(AVG(POWER(
# MAGIC             forecast_rainfall_mm - observed_rainfall_mm, 2
# MAGIC         ))) AS hrrr_rmse,
# MAGIC
# MAGIC         SQRT(AVG(POWER(
# MAGIC             lr_prediction_mm - observed_rainfall_mm, 2
# MAGIC         ))) AS lr_rmse
# MAGIC
# MAGIC     FROM workspace.team_ash.gold_model_predictions_extended
# MAGIC
# MAGIC     GROUP BY latitude, longitude, state_code
# MAGIC
# MAGIC )
# MAGIC
# MAGIC SELECT
# MAGIC     *,
# MAGIC     hrrr_rmse - lr_rmse AS lr_rmse_improvement_mm
# MAGIC
# MAGIC FROM grid_metrics;
# MAGIC

# COMMAND ----------


state_summary = spark.sql("""
    SELECT
        COUNT(*) AS states_and_dc,

        SUM(observations) AS total_observations,

        SUM(rainy_observations) AS rainy_observations,

        COUNT_IF(lr_rmse < hrrr_rmse)
            AS states_lr_improved,

        COUNT_IF(lr_rmse > hrrr_rmse)
            AS states_lr_worsened,

        COUNT_IF(lr_rmse = hrrr_rmse)
            AS states_unchanged

    FROM workspace.team_ash.gold_state_model_performance
""").toPandas()

grid_summary = spark.sql("""
    SELECT
        COUNT(*) AS grid_locations,

        SUM(observations) AS total_observations,

        MIN(observations) AS min_observations_per_grid,

        MAX(observations) AS max_observations_per_grid,

        COUNT_IF(lr_rmse_improvement_mm > 0)
            AS improved_locations,

        COUNT_IF(lr_rmse_improvement_mm < 0)
            AS worsened_locations,

        COUNT_IF(lr_rmse_improvement_mm = 0)
            AS unchanged_locations

    FROM workspace.team_ash.gold_grid_model_error_extended
""").toPandas()

print("STATE-LEVEL VALIDATION")
print("=" * 60)
print(state_summary.to_string(index=False))

print("\nGRID-LEVEL VALIDATION")
print("=" * 60)
print(grid_summary.to_string(index=False))

print("\nTOP 10 STATES BY ABSOLUTE RMSE REDUCTION")

top_states = spark.sql("""
    SELECT
        state_code,
        observations,
        ROUND(hrrr_rmse, 4) AS hrrr_rmse,
        ROUND(lr_rmse, 4) AS lr_rmse,
        ROUND(lr_rmse_improvement_mm, 4)
            AS improvement_mm,
        ROUND(lr_rmse_improvement_percentage, 2)
            AS improvement_percentage

    FROM workspace.team_ash.gold_state_model_performance

    ORDER BY lr_rmse_improvement_mm DESC

    LIMIT 10
""").toPandas()

print(top_states.to_string(index=False))


# COMMAND ----------


import matplotlib.pyplot as plt
import pandas as pd
import os

RESULTS_PATH = (
    "/Volumes/workspace/team_ash/artifacts/visualizations/"
)

os.makedirs(RESULTS_PATH, exist_ok=True)

date_metrics_pdf = spark.sql("""
    SELECT forecast_date, model, rmse

    FROM workspace.team_ash.gold_daily_model_performance

    WHERE evaluation_scope = 'Overall'

    ORDER BY forecast_date, model
""").toPandas()

rmse_pivot = date_metrics_pdf.pivot(
    index="forecast_date",
    columns="model",
    values="rmse"
)

rmse_pivot = rmse_pivot[[
    "HRRR Baseline",
    "Zero Baseline",
    "Linear Regression",
    "Random Forest"
]]

fig, ax = plt.subplots(figsize=(12, 6))

rmse_pivot.plot(
    kind="bar",
    ax=ax,
    color=[
        "#64748b",
        "#cbd5e1",
        "#2563eb",
        "#16a34a"
    ],
    width=0.8
)

ax.set_title(
    "Overall Forecast RMSE Across Held-Out Dates",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Forecast verification date")
ax.set_ylabel("RMSE (mm)")
ax.tick_params(axis="x", rotation=0)
ax.grid(axis="y", alpha=0.2)
ax.legend(title="Forecast approach")

plt.tight_layout()

fig.savefig(
    os.path.join(RESULTS_PATH, "datewise_model_rmse.png"),
    dpi=200,
    bbox_inches="tight"
)

plt.show()

print("DATE-WISE ML VISUALIZATION SAVED")


# COMMAND ----------


import numpy as np
import matplotlib.pyplot as plt

grid_error_pdf = spark.table(
    "workspace.team_ash.gold_grid_model_error_extended"
).toPandas()

improvement = grid_error_pdf[
    "lr_rmse_improvement_mm"
].astype(float)

# Symmetric color scale around zero
color_limit = max(
    float(improvement.abs().quantile(0.99)),
    0.000001
)

fig, ax = plt.subplots(figsize=(16, 9))

scatter = ax.scatter(
    grid_error_pdf["longitude"],
    grid_error_pdf["latitude"],
    c=improvement,
    cmap="RdBu",
    vmin=-color_limit,
    vmax=color_limit,
    s=6
)

cbar = fig.colorbar(
    scatter,
    ax=ax,
    shrink=0.75,
    extend="both"
)

cbar.set_label(
    "HRRR RMSE minus Linear Regression RMSE (mm)"
)

ax.set_title(
    "Geographical Impact of ML Forecast Correction\n"
    "Three Held-Out Forecast Hours - September 2025",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

ax.set_xlim(-125, -66)
ax.set_ylim(24, 50)

plt.tight_layout()

fig.savefig(
    os.path.join(
        RESULTS_PATH,
        "ml_geographical_improvement.png"
    ),
    dpi=200,
    bbox_inches="tight"
)

plt.show()

print("GEOGRAPHICAL IMPROVEMENT MAP SAVED")
print("Grid locations:", len(grid_error_pdf))
print("Color scale limit:", round(color_limit, 4))
print("Positive values indicate improvement.")
print("Negative values indicate deterioration.")
