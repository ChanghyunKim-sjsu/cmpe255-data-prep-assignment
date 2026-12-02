# CMPE 255: Data preparation, AutoML and agentic EDA

## Videos

| Video | Link |
|---|---|
| Part 1, tabular: code walkthrough and user journey | `YOUTUBE_LINK_PART1_TABULAR` (to be added) |
| Part 1, time series: code walkthrough and user journey | `YOUTUBE_LINK_PART1_TIMESERIES` (to be added) |
| Part 2, agentic EDA: walkthrough and user journey | `YOUTUBE_LINK_PART2` (to be added) |

## Contents

| Path | What it is |
|---|---|
| [part1_tabular_airbnb/](part1_tabular_airbnb/airbnb_nyc_pipeline.ipynb) | Executed notebook: NYC Airbnb 2019, price prediction |
| [part1_timeseries_power/](part1_timeseries_power/household_power_pipeline.ipynb) | Executed notebook: household power, one-hour-ahead forecast |
| [part2_agentic_eda/](part2_agentic_eda/README.md) | Agentic EDA with the Colab Data Science Agent: two agent notebooks, prompts, and a verification of the agent's results |
| [reports/](reports/) | Automated EDA reports (download the HTML to view) and model result tables |

## What each Part 1 notebook does

Manual EDA and auto EDA (ydata-profiling), cleaning, imputation compared by hiding known values, anomaly detection,
clustering, feature engineering, feature selection (SULOV + mutual information + permutation importance),
baseline and ML models, and AutoML with [AutoViML](https://github.com/AutoViML/Auto_ViML).

Fitted steps use training data only. The time series is split chronologically and uses past values only as inputs.

## Results

**Airbnb** (test set, target = log price; lower RMSE is better)

| Model | RMSE (log) | R² | Median error (USD) |
|---|---|---|---|
| HistGradientBoosting | 0.433 | 0.618 | 23.1 |
| AutoViML (XGBoost, no feature reduction) | 0.433 | 0.618 | 22.8 |
| AutoViML (XGBoost, default feature reduction) | 0.444 | 0.598 | 23.4 |
| Baseline (median) | 0.703 | -0.010 | 45.0 |

**Household power** (last 180 days, one hour ahead)

| Model | RMSE (kW) | R² | MASE |
|---|---|---|---|
| AutoViML (XGBoost, no feature reduction) | 0.435 | 0.623 | 0.447 |
| Random Forest | 0.443 | 0.609 | 0.458 |
| SARIMA | 0.501 | 0.500 | 0.514 |
| Naive (previous hour) | 0.581 | 0.327 | 0.583 |

Things that did not work, reported as found:

- Removing anomalies did not improve test error on either dataset.
- AutoViML's default feature reduction scored worse than keeping all features.

## Datasets

- [New York City Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)
- [Individual household electric power consumption](https://www.kaggle.com/datasets/uciml/electric-power-consumption-data-set)

The notebooks download both with `kagglehub`; raw data is not stored here.

## Run it

Executed locally on macOS with Python 3.11 (not tested on Colab).

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 part1_tabular_airbnb/airbnb_nyc_pipeline.ipynb
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 part1_timeseries_power/household_power_pipeline.ipynb
```

Each notebook takes roughly 10 to 15 minutes, mostly in AutoViML.

## Use of AI

The notebooks and documentation were written with an AI coding agent (Claude Code), which the assignment permits.
