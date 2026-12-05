# Proposed architecture

Load and weather → chronological features → rolling backtest → forecasts and intervals → Plotly

## Implemented boundary

A seasonal naive forecast and rolling-origin MAE using only observations available at each forecast origin.

The starter uses equally spaced numeric demand observations. Weather integration, model comparisons, and interval estimation remain planned.
