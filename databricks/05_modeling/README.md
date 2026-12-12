
# Machine Learning and Forecast Evaluation

## Objective

The objective of this stage was to investigate whether
machine learning could reduce rainfall forecast errors
by correcting NOAA HRRR predictions using historical
NASA GPM IMERG rainfall observations.

We compared multiple modeling approaches rather than
relying on a single algorithm or evaluation metric.

## Prototype Implementation

The initial experiment was performed using one matched
forecast verification hour.

The integrated prototype dataset contained 148,662
matched geographical grid locations.

A geographical group-based train-test split was used
to reduce spatial leakage.

| Dataset | Records |
|---|---:|
| Total observations | 148,662 |
| Training observations | 119,852 |
| Testing observations | 28,810 |
| Overlapping spatial groups | 0 |

### Prototype Results

| Model | MAE | RMSE | Bias |
|---|---:|---:|---:|
| HRRR Baseline | 0.4264 | 2.1327 | 0.1766 |
| Zero Baseline | 0.1461 | 0.9549 | -0.1461 |
| Linear Regression | 0.2366 | 0.9363 | -0.0222 |
| Random Forest | 0.2219 | 0.8441 | 0.0376 |

Random Forest achieved the lowest overall RMSE in the
prototype experiment.

It also achieved the lowest rainy-location MAE and RMSE,
with values of 0.9911 mm and 2.1794 mm respectively.

However, the experiment represented only one forecast
verification hour. This limited our ability to evaluate
performance across different dates.

The original prototype notebook, tables and models
are retained for reference.

## Extended Implementation

Notebook: `05_modeling_extended.ipynb`

After validating the prototype workflow, we extended
the experiment using 11 selected forecast dates and
81,963 CONUS grid locations per date.

The final integrated dataset contained 901,593 records.

## Features and Target Variable

The same three input features were used for both
machine learning algorithms:

- HRRR forecast rainfall in mm
- Latitude
- Longitude

Target variable:

- NASA IMERG observed hourly rainfall in mm

NASA observations were used as the prediction target,
not as an input feature.

This ensured that the models learned forecast
corrections without directly receiving the observed
rainfall value as an input.

## Models and Baselines

### 1. Original HRRR Baseline

The original NOAA forecast was used without applying
any machine learning correction.

This provided the primary benchmark for evaluating
whether the trained models added value.

### 2. Zero Rainfall Baseline

This approach predicts zero rainfall for every
observation.

It was included because rainfall datasets contain
a large proportion of dry observations.

A low overall error alone does not necessarily
indicate a useful rainfall prediction model.

### 3. Linear Regression

Linear Regression was selected as a simple and
interpretable model for learning relationships
between forecast rainfall, geographical coordinates
and observed rainfall.

Negative predictions were clipped to zero because
negative rainfall accumulation is physically invalid.

### 4. Random Forest Regressor

Random Forest was selected to investigate whether
nonlinear relationships could improve predictions.

Configuration:

- Number of trees: 60
- Maximum tree depth: 12
- Minimum samples per leaf: 20
- Random state: 42
- Parallel jobs: 2

These settings balanced model complexity and
computational requirements.

## Training and Testing Strategy

Unlike the prototype, the extended implementation
used a chronological train-test split.

The first eight forecast verification dates were
used for training, and the remaining three dates
were reserved for testing.

| Dataset | Dates | Records |
|---|---:|---:|
| Training | 8 | 655,704 |
| Testing | 3 | 245,889 |
| Total | 11 | 901,593 |

Training period:

August 4 to September 1, 2025.

Held-out testing dates:

- September 5, 2025
- September 9, 2025
- September 13, 2025

All selected forecast verification times were
00:00 UTC.

There were zero overlapping verification dates
between the training and testing datasets.

The same geographical locations were present in
both datasets. Therefore, this experiment evaluates
temporal generalization rather than generalization
to entirely unseen geographical regions.

## Evaluation Metrics

Three regression evaluation metrics were used.

### Mean Absolute Error (MAE)

Measures the average absolute difference between
predicted and observed rainfall.

MAE = mean(abs(predicted - observed))

### Root Mean Squared Error (RMSE)

Gives greater importance to larger prediction errors.

RMSE = sqrt(mean((predicted - observed)^2))

### Signed Mean Bias

Measures systematic overprediction or underprediction.

Bias = mean(predicted - observed)

Positive bias indicates average overprediction,
while negative bias indicates average underprediction.

All three metrics are expressed in millimeters.

## Final Overall Evaluation

| Model | MAE | RMSE | Bias |
|---|---:|---:|---:|
| HRRR Baseline | 0.1720 | 0.8483 | -0.0462 |
| Zero Baseline | 0.1296 | 0.6656 | -0.1296 |
| Linear Regression | 0.2176 | 0.6511 | -0.0132 |
| Random Forest | 0.2068 | 0.6684 | -0.0194 |

Linear Regression achieved the lowest overall RMSE
and the lowest absolute overall bias.

Compared with the original HRRR forecast, Linear
Regression reduced overall RMSE by approximately
23.24%.

However, both machine learning models produced
higher overall MAE than the original HRRR forecast.

The Zero Rainfall Baseline achieved the lowest
overall MAE.

## Rainy-Location Evaluation

The test dataset contained:

- Total observations: 245,889
- Rainy observations: 33,867
- Dry observations: 212,022
- Dry observation percentage: 86.23%

Due to the high proportion of dry observations,
we evaluated locations with positive observed
rainfall separately.

| Model | MAE | RMSE | Bias |
|---|---:|---:|---:|
| HRRR Baseline | 1.0102 | 1.9855 | -0.5741 |
| Zero Baseline | 0.9413 | 1.7934 | -0.9413 |
| Linear Regression | 0.8551 | 1.7215 | -0.8202 |
| Random Forest | 0.8873 | 1.7285 | -0.7549 |

Linear Regression achieved the lowest rainy-location
MAE and RMSE.

Compared with the original HRRR forecast, Linear
Regression reduced rainy-location MAE by approximately
15.35%.

However, the original HRRR forecast retained the
lowest absolute bias across rainy locations.

## Prototype vs Extended Experiment

| Experiment | Lowest Overall RMSE |
|---|---|
| Single-hour prototype | Random Forest |
| Extended temporal evaluation | Linear Regression |

Random Forest performed better during the prototype,
whereas Linear Regression achieved the lowest overall
RMSE in the extended experiment.

The change demonstrates why evaluating models across
additional forecast dates is important.

However, the datasets and evaluation strategies also
changed, so the two experiments are not directly
comparable benchmarks.

## What Worked and What Did Not

The spatial group-based split was useful for the
initial single-hour prototype.

Extending the dataset enabled chronological
evaluation on later forecast dates.

Both trained models improved overall RMSE and
rainy-location MAE and RMSE relative to the original
HRRR forecast.

However, neither model improved every evaluation
metric.

The high proportion of dry observations explained
why the Zero Rainfall Baseline achieved the lowest
overall MAE.

Random Forest's greater complexity did not guarantee
better performance in the extended evaluation.

We therefore avoided selecting a universally best
model based on a single metric.

Linear Regression was selected for further
geographical analysis because of its overall RMSE
and rainy-location error performance.

## Input Delta Table

workspace.team_ash.gold_integrated_extended

Required input records: 901,593.

## Output Delta Tables

| Table | Records |
|---|---:|
| gold_model_metrics_extended | 8 |
| gold_model_predictions_extended | 245,889 |

All tables are stored under workspace.team_ash.

The metrics table contains overall and rainy-location
evaluation results for all four approaches.

The predictions table contains observed rainfall,
baseline predictions, model predictions and
absolute prediction errors.

These outputs support the Generative AI experiment,
Use Case 2 and the final dashboard.

## Model Persistence

The trained models were saved using joblib in
persistent Unity Catalog volume storage.

Storage location:

/Volumes/workspace/team_ash/artifacts/models/extended/

Saved artifacts:

- linear_regression.joblib
- random_forest.joblib
- model_metadata.json

The saved models were successfully reloaded to
verify their persistence.

Approximate training times during the recorded run:

- Linear Regression: 0.07 seconds
- Random Forest: 22.32 seconds

Training times may vary depending on compute
availability and execution conditions.

## Research Value

The modeling experiment supports our second
research use case: investigating whether machine
learning can improve existing rainfall forecasts.

The results demonstrate that machine learning can
reduce larger forecasting errors while introducing
trade-offs in other metrics.

This supports a more meaningful interpretation
than simply reporting a single model accuracy score.

The geographical and date-wise consistency of
these improvements is investigated further in
Use Case 2.

## Limitations

- Only 11 selected forecast verification hours
  were included.
- The test dataset covers three verification dates.
- Only three input features were used.
- The same geographical locations occur in both
  training and testing.
- NASA IMERG is a satellite-derived observational
  reference rather than perfect ground truth.
- Spatial bin averaging introduces approximation.
- Improvement in one metric does not guarantee
  improvement across every location or rainfall event.

Future experiments could include more forecast dates,
additional meteorological features, systematic
hyperparameter tuning and independent geographical
validation.

## Dependencies

- Databricks Serverless Compute
- PySpark and Spark SQL
- pandas
- NumPy
- scikit-learn
- joblib
- Matplotlib

## Reproduction Instructions

Complete the following notebooks in order:

1. 00_environment_setup.ipynb
2. 01_bronze_full_scale.ipynb
3. 02_silver_full_scale.ipynb
4. 03_gold_full_scale.ipynb
5. 07_use_case_1.ipynb
6. 04_secondary_extended.ipynb
7. 05_modeling_extended.ipynb

Ensure that the integrated Delta table, required
Python libraries and artifact volume permissions
are available.

For a fresh implementation, use an appropriately
configured schema without conflicting output tables.

If the completed tables and saved models already
exist, inspect and validate the existing outputs
instead of unnecessarily retraining the models.

## Validation

Execute the following read-only SQL queries:

    SELECT *
    FROM workspace.team_ash.gold_model_metrics_extended
    ORDER BY evaluation_scope, model;

Expected: 8 evaluation records.

    SELECT COUNT(*) AS prediction_records
    FROM workspace.team_ash.gold_model_predictions_extended;

Expected: 245,889 prediction records.

The final workspace audit confirmed both table
counts matched their expected values.

## Next Stage

Proceed to:

../06_ai_query/06_ai_query_extended.ipynb

The next stage uses the stored evaluation metrics
as numerical context for Generative AI-assisted
interpretation.
