from math import isfinite
from statistics import mean


def seasonal_naive(history, season, horizon):
    """Repeat the most recent complete seasonal cycle."""
    if season < 1 or horizon < 1 or len(history) < season:
        raise ValueError("A full season and positive horizon are required")
    if not all(isfinite(value) for value in history):
        raise ValueError("Demand must be finite")
    cycle = history[-season:]
    return [cycle[step % season] for step in range(horizon)]


def rolling_mae(series, season, horizon):
    """Score forecasts from expanding origins against their future windows."""
    if season < 1 or horizon < 1 or len(series) < season + horizon:
        raise ValueError("Not enough observations for a backtest")
    if not all(isfinite(value) for value in series):
        raise ValueError("Demand must be finite")
    errors = []
    for origin in range(season, len(series) - horizon + 1):
        prediction = seasonal_naive(series[origin - season:origin], season, horizon)
        actual = series[origin:origin + horizon]
        errors.extend(abs(expected - observed) for expected, observed in zip(prediction, actual))
    return mean(errors)
