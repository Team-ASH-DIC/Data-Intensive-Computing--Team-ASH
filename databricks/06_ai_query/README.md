# AI Query and Research Interpretation

## Purpose

The purpose of this section is to evaluate how generative AI can help interpret rainfall forecasting results using actual numerical evidence from our Databricks Delta tables.

## Implementation

We used the Databricks ai_query() function with the databricks-gpt-oss-120b model.

The overall model evaluation metrics, rainy-location metrics and test dataset statistics were extracted using Spark SQL and combined into a textual context for the AI model.

## Experiments

Two prompting approaches were tested:

1. Basic Prompt: Asked the AI model to interpret the results and identify the best forecasting model.
2. Structured Prompt: Provided specific instructions to identify the best models for different evaluation metrics, explain the dataset imbalance and acknowledge experimental limitations.

## Evaluation Method

Both generated responses were manually evaluated using six criteria:

- Correct identification of the lowest overall MAE.
- Correct identification of the lowest overall RMSE.
- Correct identification of the best model at rainy locations.
- Explanation of the dry-location imbalance.
- Recognition of experimental limitations.
- Avoidance of unsupported conclusions.

## Results

| Experiment | Score | Checklist Accuracy |
|---|---:|---:|
| Basic Prompt | 4/6 | 66.67% |
| Structured Prompt | 6/6 | 100.00% |

The Basic Prompt incorrectly described Random Forest as having the lowest overall MAE and recommended operational deployment without sufficient validation.

The Structured Prompt correctly distinguished between MAE and RMSE performance, identified Random Forest as the best-performing model at rainy locations and acknowledged the limitations of evaluating only one forecast hour.

The results demonstrate that structured prompting improved the factual consistency of the generated interpretation in this experiment.

## Input Delta Tables

- workspace.team_ash.gold_model_metrics
- workspace.team_ash.gold_wet_model_metrics
- workspace.team_ash.gold_model_predictions

## Output Delta Tables

- workspace.team_ash.gold_ai_context
- workspace.team_ash.gold_ai_results
- workspace.team_ash.gold_ai_evaluation

## Reproduction

Complete the modeling notebook and execute the AI Query notebook in order using Databricks Serverless compute with access to the required foundation model endpoint.

## Limitations

Only two generated responses were evaluated using a manually defined checklist. The results do not establish the general accuracy of the foundation model. Generated responses may vary between executions, and the manual evaluation must be repeated if new responses are generated.