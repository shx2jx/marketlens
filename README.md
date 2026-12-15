# MarketLens

## Financial Market Risk and Performance Explorer

MarketLens is an interactive financial data visualization
dashboard examining historical market performance, risk,
risk-adjusted returns, and sector behavior.

## Research question

Is higher risk rewarded with higher returns?

## Dataset

The project uses the Kaggle dataset:

[S&P 500 Stocks — 25 Years of Data](https://www.kaggle.com/datasets/darkmatternet/s-and-p-500-stocks-25-years-of-data-updated-daily)

The analysis covers 481 stock histories across 11 sectors
from January 2020 through December 2025.

## Dashboard features

- Historical investment performance
- Volatility and maximum drawdown comparisons
- Risk-return scatterplots and Sharpe ratio rankings
- Annual sector return heatmaps
- Sector correlation matrices

## Key findings

- Information Technology generated the highest cumulative
  sector return, approximately 273.2%.
- Energy had the highest annualized volatility, approximately
  39.0%, but did not produce the highest return.
- The relationship between stock volatility and annualized
  return was positive but modest, with a correlation of 0.261.

## Run locally

Install the dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    voila MarketLens.ipynb

Processed datasets are included so that the dashboard can
run without downloading the original raw dataset.

## Reproduce the analysis

Download the original dataset from Kaggle and extract both
CSV files into data/raw/.

Then run:

    python prepare_data.py
    python build_notebook.py

## Tests

    PYTHONPATH=. python tests/test_dashboard.py

## Methodology

Sector returns are equal-weighted and compounded daily.
Annualization assumes 252 trading days. Sharpe ratios
assume a zero risk-free rate.

The analysis uses current constituent metadata and requires
complete price histories, introducing selection and
survivorship biases. Closing-price adjustment methodology
has not been independently verified.

This is a descriptive educational project, not a
reconstruction of the historical S&P 500 index.

## Live dashboard

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/shx2jx/marketlens/main?urlpath=voila%2Frender%2FMarketLens.ipynb)

The initial Binder build may take several minutes.
