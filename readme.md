# Stock Price Predictor (Linear Regression) — yfinance + scikit-learn

A simple, end-to-end stock prediction project using **yfinance** for historical market data and a **linear regression model (Ridge)** from **scikit-learn** to predict **next-day returns** (and optionally convert them into next-day price estimates).

> Why returns instead of raw price?  
> Raw prices are non-stationary and can make a linear model look “good” in-sample but fail out-of-sample. Predicting **next-day log returns** is typically more stable and reduces leakage pitfalls.

---

## Features

- Pulls historical OHLCV data with `yfinance`
- Builds **lag-based features** (no future data leakage)
  - Lagged log returns
  - Moving averages
  - Rolling volatility
  - Volume change signals
- Uses a **Pipeline** with:
  - `StandardScaler`
  - `Ridge` regression (linear model with regularization)
- Tunes hyperparameters (`alpha`) via **TimeSeriesSplit** cross-validation
- Evaluates performance on a true **time-based holdout** set
- Outputs:
  - Return predictions
  - Optional next-day price estimates
  - Directional accuracy

---

## Project Structure (suggested)

