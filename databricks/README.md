
# EAS 587 - Phase 3 Databricks Implementation

## Project Title

Large-Scale Analysis of Heavy Rainfall Patterns
Across the United States Using NASA GPM IMERG

## Team ASH

- Akshitha Tolupunuri
- Saksham Saxena
- Harini Karnati

## Project Overview

Phase 3 extends our earlier rainfall analysis into
a large-scale and reproducible Databricks workflow
using Apache Spark, Delta Lake, Unity Catalog,
machine learning and Generative AI.

We initially developed a small prototype using two
NASA HDF5 files to validate the implementation.

After successfully testing the individual stages,
we extended the primary data pipeline to the full
available dataset and expanded our forecasting
experiment to multiple verification dates.

The project connects data engineering, rainfall
analysis, forecast evaluation and AI-assisted
research interpretation.

## Research Use Cases

### Use Case 1 - Heavy Rainfall Patterns

Investigate how the frequency, intensity and
geographical distribution of heavy rainfall vary
across the contiguous United States during the
selected study period.

This analysis can support rainfall monitoring,
regional risk assessment and environmental research.

### Use Case 2 - Rainfall Forecast Correction

Investigate whether machine learning can reduce
rainfall forecast errors compared with original
NOAA HRRR predictions.

The analysis evaluates overall model performance,
rainy-location performance and the geographical
and temporal consistency of forecast corrections.

## Datasets

### Primary Dataset

NASA GPM IMERG Final Run V07

- Format: HDF5
- Temporal resolution: 30 minutes
- Spatial resolution: 0.1 degrees
- Intended study period: August 1 to September 14, 2025
- Available files: 2,066
- Original dataset size: approximately 16 GB

The intended study period contains 2,160 half-hour
intervals. We identified 94 missing intervals and
2,066 available observation timestamps.

The complete-day geographical analysis uses the
43 fully available days from August 3 to
September 14, 2025.

### Secondary Dataset

NOAA High-Resolution Rapid Refresh (HRRR)

- Format: GRIB2
- Selected forecast lead: 48 hours
- Accumulation interval: forecast hours 47 to 48
- Forecast verification dates: 11
- Verification time: 00:00 UTC

Only the required accumulated precipitation field
was retrieved using HTTP byte-range requests.

The secondary dataset was spatially and temporally
aligned with NASA IMERG observations.

### Geographical Reference Data

US Census Bureau state boundary data was used
to identify grid locations within CONUS and
support state-level rainfall analysis.

The geographical classification uses grid-center
locations and is not an area-weighted analysis.

## Technologies Used

- Databricks Serverless Compute
- Apache Spark and PySpark
- Spark SQL
- Delta Lake
- Unity Catalog
- Python
- h5py
- NumPy and pandas
- GeoPandas
- requests and pygrib
- scikit-learn
- joblib
- Matplotlib
- Databricks ai_query()
- Databricks AI/BI Dashboards
- Git and GitHub

## Medallion Architecture

### Bronze Layer

The primary HDF5 rainfall files were extracted
within the geographical bounding box covering
the contiguous United States.

Batch-based ingestion was used to manage memory
and computational requirements.

Source filenames and observation timestamps
were retained to support validation and recovery
from interrupted ingestion.

Final Bronze records: 316,924,400.

### Silver Layer

The Bronze observations were validated by checking
precipitation values, missing values, geographical
coordinates, timestamps and duplicate records.

A project-specific heavy rainfall threshold of
5.3 mm/hr was used to classify observations.

All available Bronze records passed the implemented
cleaning and validation checks.

Final Silver records: 316,924,400.

### Gold Layer

The cleaned observations were transformed into
daily and geographical rainfall aggregations.

Additional Gold tables support CONUS filtering,
state-level analysis, secondary forecast
integration, machine learning evaluation and
Generative AI interpretation.

The Gold layer provides the analytical foundation
for both research use cases and the final dashboard.

## Prototype to Extended Implementation

| Component | Prototype | Final Implementation |
|---|---|---|
| Primary HDF5 files | 2 | 2,066 |
| Bronze records | 306,800 | 316,924,400 |
| Silver records | 306,800 | 316,924,400 |
| Forecast verification dates | 1 | 11 |
| Integrated forecast records | 148,662 | 901,593 |
| ML validation | Spatial groups | Temporal holdout |
| Geographical coverage | Bounding box | CONUS filtering |
| Results presentation | Initial charts | Published dashboard |

The original prototype notebooks and Delta tables
are retained for reference.

The final project conclusions are based on the
full-scale rainfall analysis and extended
forecasting experiment.

## Repository Organization

    databricks/
        00_environment_setup.ipynb
        README.md
        01_bronze_ingest/
            01_bronze_full_scale.ipynb
            README.md
        02_silver_clean/
            02_silver_full_scale.ipynb
            README.md
        03_gold_build/
            03_gold_full_scale.ipynb
            README.md
        04_secondary_data/
            04_secondary_extended.ipynb
            README.md
        05_modeling/
            05_modeling_extended.ipynb
            README.md
        06_ai_query/
            06_ai_query_extended.ipynb
            README.md
        07_use_cases/
            07_use_case_1.ipynb
            07_use_case_2.ipynb
            README.md
        08_dashboard_results_story/
            08_final_results_story.ipynb
            team_ash_dashboard.lvdash.json
            README.md

This structure represents the intended complete
Phase 3 implementation.

Earlier prototype artifacts are retained in
their corresponding directories.

Each directory-level README explains the purpose,
methodology, inputs, outputs, findings, challenges,
limitations and reproduction instructions for
that implementation stage.

## Databricks Environment

The implementation uses the following Unity
Catalog namespace:

Catalog: workspace

Schema: team_ash

Primary data volume:

/Volumes/workspace/team_ash/raw_data/

Secondary data volume:

/Volumes/workspace/team_ash/secondary_data/

Persistent artifact volume:

/Volumes/workspace/team_ash/artifacts/

The required catalog, schema, volumes and access
permissions must be available before executing
the implementation notebooks.

## Execution Order

The notebooks should be executed in the following
order when reproducing the final implementation.

| Step | Notebook |
|---:|---|
| 1 | 00_environment_setup.ipynb |
| 2 | 01_bronze_ingest/01_bronze_full_scale.ipynb |
| 3 | 02_silver_clean/02_silver_full_scale.ipynb |
| 4 | 03_gold_build/03_gold_full_scale.ipynb |
| 5 | 07_use_cases/07_use_case_1.ipynb |
| 6 | 04_secondary_data/04_secondary_extended.ipynb |
| 7 | 05_modeling/05_modeling_extended.ipynb |
| 8 | 06_ai_query/06_ai_query_extended.ipynb |
| 9 | 07_use_cases/07_use_case_2.ipynb |
| 10 | 08_dashboard_results_story/08_final_results_story.ipynb |
| 11 | Import or configure the dashboard definition |

Use Case 1 must be executed before the extended
secondary data notebook because it creates the
CONUS geographical mapping required for forecast
integration.

The numerical directory order is therefore not
identical to the actual execution order.

## Final Databricks Artifacts

All final Delta tables are stored under
workspace.team_ash.

| Delta Table | Validated Records |
|---|---:|
| bronze_rainfall_full | 316,924,400 |
| silver_rainfall_full | 316,924,400 |
| gold_daily_full | 44 |
| gold_spatial_full | 153,400 |
| gold_conus_grid | 81,963 |
| gold_state_rainfall_full | 49 |
| gold_conus_daily_full | 43 |
| gold_hrrr_extended | 901,593 |
| gold_hourly_extended | 901,593 |
| gold_integrated_extended | 901,593 |
| gold_model_metrics_extended | 8 |
| gold_model_predictions_extended | 245,889 |
| gold_ai_context_extended | 2 |
| gold_ai_results_extended | 2 |
| gold_ai_evaluation_extended | 12 |
| gold_daily_model_performance | 24 |
| gold_state_model_performance | 49 |
| gold_grid_model_error_extended | 81,963 |

The final workspace audit confirmed that all 18
tables contained their expected record counts.

## Use Case 1 - Key Findings

The geographical analysis identified 81,963 grid
locations within the contiguous United States.

The complete-day CONUS dataset represented
169,171,632 rainfall observations.

Of these, 477,936 observations satisfied the
selected heavy rainfall threshold.

Florida recorded the highest heavy rainfall
frequency among the evaluated states and
District of Columbia, at approximately 1.3272%.

August 13, 2025 recorded the highest daily
CONUS heavy rainfall frequency, approximately
0.6103%.

The results demonstrate that heavy rainfall
was unevenly distributed across geographical
regions and observation dates.

## Machine Learning Implementation

The integrated forecasting dataset contained
901,593 matched observations.

Two machine learning algorithms were evaluated:

- Linear Regression
- Random Forest Regressor

The trained models were compared with the
original HRRR forecast and a zero-rainfall
baseline.

The selected input features were forecast
rainfall, latitude and longitude.

The prediction target was NASA IMERG observed
hourly rainfall.

Eight forecast dates were used for training
and three later dates were reserved for testing.

| Dataset | Records |
|---|---:|
| Training | 655,704 |
| Testing | 245,889 |

## Final Overall Model Results

All error metrics are expressed in millimeters.

| Model | MAE | RMSE | Bias |
|---|---:|---:|---:|
| HRRR Baseline | 0.1720 | 0.8483 | -0.0462 |
| Zero Baseline | 0.1296 | 0.6656 | -0.1296 |
| Linear Regression | 0.2176 | 0.6511 | -0.0132 |
| Random Forest | 0.2068 | 0.6684 | -0.0194 |

Linear Regression reduced overall RMSE by
approximately 23.24% compared with the original
HRRR forecast.

It also reduced rainy-location MAE by approximately
15.35%.

However, the zero-rainfall baseline achieved the
lowest overall MAE because approximately 86.23%
of the test observations were dry.

Both trained models increased overall MAE
relative to the original HRRR forecast.

These findings demonstrate that no single
approach performed best across every metric.

## Use Case 2 - Key Findings

Linear Regression achieved the lowest overall
RMSE on all three held-out forecast dates.

State-level evaluation showed improved RMSE
in 31 of the 49 evaluated regions.

The grid-level evaluation produced the
following results:

| Geographical Impact | Grid Locations |
|---|---:|
| Improved | 22,353 |
| Worsened | 57,354 |
| Unchanged | 2,256 |
| Total | 81,963 |

Although overall RMSE improved, the majority
of individual grid locations experienced
an increase in their local RMSE.

The findings highlight the importance of
evaluating geographical performance rather
than relying only on aggregated metrics.

Each grid-level result is based on three
held-out hourly forecast observations.

## Generative AI Implementation

Databricks ai_query() was used with the
databricks-gpt-oss-120b foundation model.

The actual machine learning evaluation
metrics were supplied as numerical context.

Two prompting approaches were compared:

- Basic prompting
- Structured prompting

Final extended experiment results:

| Prompt | Evaluation Score |
|---|---:|
| Basic Prompt | 1/6 |
| Structured Prompt | 4/6 |

The structured response satisfied three
additional manual evaluation criteria.

However, incorrect and unsupported statements
were still observed.

Generative AI was therefore used as an
interpretation assistant rather than a
replacement for statistical evaluation.

The scores represent the specific reviewed
responses and do not establish the general
accuracy of the foundation model.

## Saved Model Artifacts

The trained models and metadata are stored in:

/Volumes/workspace/team_ash/artifacts/models/extended/

- linear_regression.joblib
- random_forest.joblib
- model_metadata.json

The trained models were successfully reloaded
to validate their persistent storage.

## Final Dashboard and Results Story

The final Databricks dashboard contains six
interactive visualizations:

1. Overall model performance
2. Top 10 states by heavy rainfall frequency
3. Daily CONUS heavy rainfall frequency
4. Forecast RMSE across held-out dates
5. Geographical impact of Linear Regression
6. Generative AI prompt quality evaluation

Additional maps and visualizations are provided
through the research notebooks and final
results-story notebook.

The exported dashboard definition preserves
the SQL datasets and visualization configuration.

The dashboard requires access to its underlying
Databricks environment and Delta tables.

## Implementation Challenges and Lessons

The project encountered several challenges
during development.

Large HDF5 files required memory-efficient
extraction and batch-based ingestion.

Interrupted processing was handled by tracking
previously committed source files and resuming
ingestion from the remaining files.

The initial secondary forecast sample did not
overlap with the NASA observation dates.

Historical HRRR retrieval resolved this
temporal mismatch.

Spatial differences between NASA IMERG and
HRRR required geographical grid alignment.

The transition from a single-hour prototype
to multiple forecast dates required a change
from spatial to chronological model validation.

The AI experiments demonstrated that structured
prompting can improve interpretation quality,
but human verification remains necessary.

## Reproduction Guidelines

1. Obtain access to the Databricks workspace.

2. Verify Unity Catalog permissions and the
   required storage volumes.

3. Obtain the primary NASA IMERG dataset and
   place the available files in the raw data
   volume.

4. Install the notebook-specific Python
   dependencies where required.

5. Execute the environment setup notebook.

6. Follow the documented notebook execution
   order.

7. Complete the Bronze ingestion batches and
   verify the available source-file coverage.

8. Validate the resulting Silver, Gold,
   integrated, modeling and AI tables.

9. Review the saved model artifacts and
   analytical results.

10. Import the dashboard definition when
    its required Delta tables are available.

For a fresh reproduction, use an appropriately
configured catalog and schema with sufficient
storage and compute resources.

Some notebooks use fixed table names and
volume paths. These must be consistently
updated when reproducing the project in a
different environment.

Some table creation statements assume that
their output tables do not already exist.

Do not blindly rerun every notebook against
the completed submission workspace.

If the existing outputs are available,
use the read-only validation queries in
the individual README files.

Generated AI responses may vary between
executions. Newly generated responses must
be evaluated separately.

## Workspace Validation

The final Databricks audit included:

- Verification of the Delta table inventory
- Record-count validation of all 18 final tables
- Verification of saved model artifacts
- Verification of historical GRIB2 files
- Verification of saved visualization artifacts
- Review of the final directory organization
- Publication of the interactive dashboard

The row-count audit passed for all 18
expected final Delta tables.

## Team Contributions

| Member | Primary Responsibilities |
|---|---|
| Akshitha Tolupunuri | Silver cleaning, Gold aggregations and Use Case 1 |
| Saksham Saxena | Environment setup, Bronze ingestion, secondary data integration, ML and Generative AI |
| Harini Karnati | Use Case 2, final results story and dashboard |

The team collaborated on implementation,
testing, interpretation and documentation.

The implementation was developed using a
shared workspace and a common active
Databricks session.

Individual GitHub contributions document
each member's respective project work.

## Project Limitations

- 94 observation intervals were missing from
  the intended primary data coverage.
- The heavy rainfall threshold is specific
  to our project.
- Grid-center classification approximates
  geographical boundaries.
- The forecasting experiment covers only
  11 selected verification hours.
- The ML evaluation uses three held-out dates.
- Spatial generalization to unseen locations
  was not established by the extended experiment.
- NASA IMERG is a satellite-derived reference
  rather than perfect ground truth.
- The AI evaluation covers a limited number
  of generated responses.

## Future Work

Future extensions could include:

- Additional rainfall observation periods
- More historical HRRR forecast dates
- Additional meteorological input features
- Independent geographical model validation
- Rain gauge and radar-based comparisons
- Systematic model tuning
- Additional AI prompts and independent
  response evaluation
- Automated pipeline orchestration

## Conclusion

Phase 3 demonstrates the transition from a
small rainfall analysis prototype to an
integrated large-scale Databricks workflow.

The project combines distributed data
processing, Medallion Architecture,
secondary data integration, machine
learning, Generative AI and interactive
visualization.

Our results demonstrate meaningful regional
and temporal rainfall patterns and highlight
both the benefits and limitations of
machine learning-based forecast correction.

The final findings emphasize the importance
of appropriate validation, reproducibility,
multiple evaluation metrics and careful
interpretation of AI-generated conclusions.
