# Machine Learning and Forecast Evaluation

## Purpose

Evaluate whether machine learning can reduce the differences between NOAA HRRR rainfall forecasts and NASA IMERG rainfall observations.

## Implementation

We used the integrated dataset containing 148,662 matched grid locations. Forecast rainfall, latitude and longitude were selected as input features, while observed NASA rainfall was used as the target variable.

A geographical group-based split was used instead of a normal random split to reduce spatial leakage.

## Dataset Validation

- Total records: 148,662
- Training records: 119,852
- Testing records: 28,810
- Missing values: 0
- Duplicate locations: 0
- Overlapping spatial groups: 0

## Models and Baselines

- Original HRRR forecast
- Zero Rainfall Baseline
- Linear Regression
- Random Forest Regressor

## Evaluation Results

| Model | MAE | RMSE | Mean Bias |
|---|---:|---:|---:|
| Original HRRR | 0.4264 | 2.1327 | 0.1766 |
| Zero Rainfall Baseline | 0.1461 | 0.9549 | -0.1461 |
| Linear Regression | 0.2366 | 0.9363 | -0.0222 |
| Random Forest | 0.2219 | 0.8441 | 0.0376 |

Both trained models reduced MAE and RMSE compared with the original HRRR forecast. Random Forest achieved the lowest RMSE, while the Zero Rainfall Baseline achieved the lowest MAE.

The performance of the zero-rainfall baseline shows the importance of evaluating rainy and dry locations separately.

## Input

workspace.team_ash.gold_integrated_sample

## Reproduction

Complete the secondary dataset integration and execute the modeling notebook in order using Databricks Serverless compute.

## Limitations

The current experiment covers one matched forecast hour. The results demonstrate the modeling workflow but do not establish future forecasting performance. Additional forecast dates, temporal validation and rainfall-event evaluation are required for the final analysis.

## Rainy Location Evaluation

Since most test locations had zero observed rainfall, we conducted an additional evaluation using only locations with positive observed rainfall.

- Rainy test locations: 3,491
- Dry test locations: 25,319

| Model | MAE | RMSE |
|---|---:|---:|
| Original HRRR | 1.7683 | 4.2418 |
| Zero Rainfall Baseline | 1.2058 | 2.7432 |
| Linear Regression | 1.1159 | 2.6588 |
| Random Forest | 0.9911 | 2.1794 |

Random Forest achieved the lowest MAE and RMSE at rainy locations. Compared with the original HRRR forecast, it reduced MAE by approximately 44% and RMSE by approximately 49%.

## Output Delta Tables

- workspace.team_ash.gold_model_metrics
- workspace.team_ash.gold_model_predictions
- workspace.team_ash.gold_wet_model_metrics

## Saved Models

Both trained models were saved using joblib in the following Unity Catalog volume:

/Volumes/workspace/team_ash/artifacts/models/

- linear_regression.joblib
- random_forest.joblib

A grouped bar chart was also created to compare model performance in Databricks.