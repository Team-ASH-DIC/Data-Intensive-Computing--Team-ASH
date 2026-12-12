
# Generative AI and Research Interpretation

## Objective

The objective of this stage was to investigate whether
Databricks Generative AI capabilities could help interpret
complex rainfall forecasting results and communicate
meaningful research findings.

Rather than simply demonstrating that an AI function
could execute successfully, we evaluated the quality
of its responses against actual numerical evidence
from our machine learning experiments.

## Tools and AI Model

We used the Databricks ai_query() function with the
following foundation model endpoint:

databricks-gpt-oss-120b

The implementation was performed using Databricks
Serverless Compute, Spark SQL and persistent Delta tables.

## Prototype Implementation

Initially, we experimented with Databricks ai_query()
using the results of our single-hour forecasting
prototype.

We compared basic and structured prompting to
understand how prompt design influenced the quality
of AI-generated interpretations.

The prototype helped validate the AI integration
workflow before extending it to the final machine
learning results.

The original prototype notebook and evaluation
tables are retained for reference.

The final Phase 3 findings are based exclusively
on the extended experiment described below.

### Prototype Evaluation Results

| Prompt | Score | Checklist Completion |
|---|---:|---:|
| Basic Prompt | 4/6 | 66.67% |
| Structured Prompt | 6/6 | 100.00% |

The Basic Prompt incorrectly identified Random Forest
as having the lowest overall MAE and recommended
operational deployment without sufficient validation.

The Structured Prompt correctly distinguished between
the evaluation metrics and acknowledged the limitations
of the single-hour experiment.

The original prototype notebook and AI output tables
are retained for reference.

## Extended Implementation

Notebook: `06_ai_query_extended.ipynb`

Following the extended machine learning experiment,
we repeated the Generative AI investigation using
the final temporal evaluation results.

The extended ML experiment included:

- 11 selected forecast verification dates
- 901,593 integrated observations
- 245,889 held-out test observations
- Four forecasting approaches
- Overall and rainy-location evaluation metrics

This provided a more complex analytical context for
evaluating the AI-generated interpretations.

## Grounded Context Preparation

We extracted the final evaluation metrics and dataset
statistics directly from the Databricks Delta tables.

The context included:

- Overall MAE, RMSE and signed bias
- Rainy-location MAE, RMSE and signed bias
- Training and testing record counts
- Number of selected forecast dates
- Rainy and dry observation counts
- Experimental limitations

Both prompting approaches received the same underlying
numerical context to reduce differences caused by
unequal information availability.

The AI model was not used to calculate the original
machine learning evaluation metrics.

Instead, it was used to interpret metrics that had
already been calculated and stored.

## Prompting Experiments

### Experiment 1: Basic Prompt

The Basic Prompt requested a general interpretation
of the forecasting results and asked the AI to
identify the strongest forecasting approach.

This approach provided relatively limited instructions
regarding how different metrics should be interpreted.

### Experiment 2: Structured Prompt

The Structured Prompt provided more explicit
instructions to:

- Compare overall model evaluation metrics.
- Compare rainy-location evaluation metrics.
- Quantify relative improvements.
- Explain the high proportion of dry observations.
- Identify trade-offs between forecasting approaches.
- Acknowledge experimental limitations.
- Avoid unsupported conclusions.

The purpose was to investigate whether more detailed
instructions could improve the factual consistency
and analytical usefulness of the generated response.

## Evaluation Methodology

Both generated responses were manually evaluated
against a six-criterion checklist.

The evaluation considered:

1. Correct overall model performance comparisons.
2. Correct rainy-location performance comparisons.
3. Correct interpretation of relative improvements.
4. Correct explanation of dry-observation imbalance.
5. Evidence-grounded interpretation without
   unsupported conclusions.
6. Recognition of experimental limitations.

Each criterion received a binary score of either
zero or one.

The exact evaluation criteria, assigned scores and
supporting assessments are stored in the evaluation
Delta table.

The maximum possible score was six.

## Final Evaluation Results

| Prompt | Score | Checklist Completion |
|---|---:|---:|
| Basic Prompt | 1/6 | 16.67% |
| Structured Prompt | 4/6 | 66.67% |

Structured prompting improved checklist completion
by three points, equivalent to a 50-percentage-point
increase in this specific evaluation.

These scores represent the evaluation of two stored
responses and should not be interpreted as general
foundation model accuracy.

## Basic Prompt Findings

The Basic Prompt produced several incorrect or
unsupported interpretations.

For example:

- It incorrectly reported that approximately 78%
  of test observations were dry.

- The actual dry-observation percentage was 86.23%.

- It incorrectly identified the model with the
  lowest absolute rainy-location bias.

- It incorrectly described the Zero Rainfall Baseline
  as having the worst rainy-location MAE and RMSE.

- It did not sufficiently acknowledge the limitations
  of the experimental design.

These findings demonstrate the risks of relying
on loosely instructed AI-generated interpretations.

## Structured Prompt Findings

The Structured Prompt provided a more useful
interpretation of the numerical results.

It correctly explained several important findings,
including:

- Linear Regression achieved the lowest overall RMSE.

- Linear Regression reduced overall RMSE by
  approximately 23.24% compared with HRRR.

- Linear Regression reduced rainy-location MAE
  by approximately 15.35%.

- The high proportion of dry observations explained
  the strong overall MAE performance of the
  Zero Rainfall Baseline.

- The experiment covered a limited number of
  forecast verification dates.

However, the structured response was not completely
correct.

It incorrectly identified Random Forest as having
the lowest absolute rainy-location bias.

The actual evaluation results showed that the
original HRRR forecast had the lowest absolute
rainy-location bias.

The response also introduced unsupported explanations
regarding rainfall measurement and prediction behavior.

Therefore, structured prompting improved the quality
of the reviewed response but did not eliminate
incorrect or unsupported claims.

## Prototype vs Extended Experiment


## Final AI Evaluation Results

| Prompt | Score | Criteria Satisfied |
|---|---:|---:|
| Basic Prompt | 1/6 | 16.67% |
| Structured Prompt | 4/6 | 66.67% |

The structured prompt satisfied three additional
evaluation criteria, representing an improvement
of 50 percentage points in our manual evaluation.

These results are consistent with the final
Databricks dashboard and Phase 3 presentation.

The experiment demonstrates the usefulness of
structured prompting while highlighting the
continued need for human verification.

## Input Delta Tables

- workspace.team_ash.gold_model_metrics_extended
- workspace.team_ash.gold_model_predictions_extended
- workspace.team_ash.gold_integrated_extended

These tables provide the numerical context and
training/testing dataset statistics.

## Output Delta Tables

| Table | Records |
|---|---:|
| gold_ai_context_extended | 2 |
| gold_ai_results_extended | 2 |
| gold_ai_evaluation_extended | 12 |

All tables are stored under workspace.team_ash.

The outputs preserve the experimental context,
generated AI responses and individual criterion
evaluation scores.

The final evaluation table contains six criterion
records for each prompting approach.

## What Worked and What Did Not

Extracting numerical context directly from Delta
tables helped ground the AI responses in actual
research evidence.

Structured prompting produced a more useful and
factually consistent interpretation than basic
prompting in the reviewed experiments.

However, supplying numerical evidence and structured
instructions did not guarantee complete correctness.

Some model comparisons and explanatory statements
remained incorrect or unsupported.

Manual verification against the original evaluation
tables was therefore necessary.

## Research Value

The Generative AI component provided an additional
layer of research interpretation.

Its main value was assisting with:

- Summarizing complex model evaluation results.
- Explaining differences between evaluation metrics.
- Communicating forecasting trade-offs.
- Identifying important experimental limitations.
- Supporting the final analytical research story.

The AI-generated responses were treated as
interpretation assistance rather than replacements
for statistical analysis or verified research findings.

## Dashboard Integration

The final manual evaluation scores were included
in the published Team ASH Rainfall Analytics
dashboard.

The visualization compares:

- Basic Prompt: 1/6
- Structured Prompt: 4/6

The chart explicitly communicates that the scores
are based on a six-criterion manual evaluation.

## Limitations

- Only one stored response per prompting approach
  was evaluated in the extended experiment.

- Generative AI responses may vary between executions.

- Manual evaluation introduces subjective judgment.

- Structured prompting does not guarantee factual
  correctness.

- The experiment does not establish the general
  accuracy or reliability of the foundation model.

- AI-generated explanations must be verified against
  the original numerical evidence.

Future experiments could evaluate multiple responses
per prompt, additional foundation models and more
systematic evaluation criteria.

## Dependencies

- Databricks Serverless Compute
- Spark SQL
- Python
- pandas
- Matplotlib
- Access to the databricks-gpt-oss-120b endpoint
- Completed extended machine learning tables

## Reproduction Instructions

Complete the preceding implementation stages:

1. 00_environment_setup.ipynb
2. 01_bronze_full_scale.ipynb
3. 02_silver_full_scale.ipynb
4. 03_gold_full_scale.ipynb
5. 07_use_case_1.ipynb
6. 04_secondary_extended.ipynb
7. 05_modeling_extended.ipynb
8. 06_ai_query_extended.ipynb

Ensure that the required Delta tables, compute
resources and foundation model endpoint permissions
are available.

For fresh reproduction, use an appropriately
configured schema without conflicting output tables.

If the final AI tables already exist, inspect
the stored responses rather than unnecessarily
regenerating them.

If new responses are generated, repeat the manual
evaluation because the original scores may no
longer apply.

## Validation

Execute the following read-only SQL query:

    SELECT
        prompt_type,
        SUM(score) AS total_score,
        COUNT(*) AS maximum_score
    FROM workspace.team_ash.gold_ai_evaluation_extended
    GROUP BY prompt_type
    ORDER BY prompt_type;

Expected results:

| Prompt Type | Total Score | Maximum Score |
|---|---:|---:|
| Basic Prompt | 1 | 6 |
| Structured Prompt | 4 | 6 |

The final workspace audit confirmed the expected
record counts for all three extended AI tables.

## Next Stage

Proceed to:

../07_use_cases/07_use_case_2.ipynb

The following stage investigates the temporal and
geographical consistency of machine learning
forecast corrections.
