# Intelligent Electricity Demand Forecasting

## Current status

**In Development (starter).** A seasonal naive forecast and rolling-origin MAE using only observations available at each forecast origin.

## Project overview

Forecast short-term electricity demand and compare models across seasonal conditions and planning horizons.

## Problem statement

Electricity demand varies by time of day, weekday, season, and weather. Random splits can overestimate forecast quality.

## Research objectives

Build a reproducible benchmark, compare four model families with a seasonal baseline, and evaluate interval coverage.

## Proposed methodology

1. Normalize load timestamps and align weather and calendar features.
2. Explore seasonality and decompose historical load.
3. Compare ARIMA, Prophet, XGBoost, and LSTM with rolling-origin backtests.
4. Display point forecasts, interval coverage, and errors by horizon.

## Technology stack

The current starter uses Python 3.10+ and the standard library. Proposed stack: Python, Pandas, NumPy, Statsmodels, Prophet, XGBoost, TensorFlow, Plotly.

## Dataset sources

Begin with open hourly electricity load. Align weather once geography and licensing are confirmed. Document outages, time-zone shifts, and gap handling.

- [Open Power System Data](https://data.open-power-system-data.org/time_series/)

## Installation and checks

With Python 3.10 or later, clone the repository and run from its root.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The starter needs no external packages or downloaded data.

## Planned features

- Historical demand analysis
- decomposition
- seasonal features
- short-term prediction
- model comparison
- forecast intervals
- dashboard

## Development roadmap

1. Document dataset access and create a reproducible split.
2. Implement and evaluate the baseline pipeline.
3. Compare proposed methods and record limitations.
4. Publish reproducible findings and a demo after validation.

## Evaluation metrics

Report MAE and RMSE by forecast horizon, compare against seasonal naive, and check empirical interval coverage by season and peak demand.

## Limitations

The starter uses equally spaced numeric demand observations. Weather integration, model comparisons, and interval estimation remain planned.

## Future improvements

A forecast benchmark and dashboard that show model uncertainty and errors by horizon. Supports sustainable energy management, capacity planning, and peak-demand preparation.
