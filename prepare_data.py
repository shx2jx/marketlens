from pathlib import Path

import numpy as np
import pandas as pd

from src.analysis import (
    summarize_returns,
    annual_returns
)

Path("data/processed").mkdir(
    parents=True, exist_ok=True
)

print("Loading historical prices...")

stocks = pd.read_csv(
    "data/raw/sp500_stocks.csv",
    usecols=["date", "symbol", "close", "volume"],
    parse_dates=["date"]
)

companies = pd.read_csv(
    "data/raw/sp500_companies.csv",
    usecols=["symbol", "company", "sector", "sub_industry"]
)

stocks["symbol"] = stocks["symbol"].str.strip()
companies["symbol"] = companies["symbol"].str.strip()

assert not companies["symbol"].duplicated().any(), \
    "Duplicate company symbols found"

assert not stocks.duplicated(
    ["date", "symbol"]
).any(), "Duplicate stock-date records found"

stocks = stocks[
    (stocks["date"] >= "2020-01-01") &
    (stocks["date"] <= "2025-12-31")
].copy()

invalid = (
    stocks["close"].isna() |
    ~np.isfinite(stocks["close"]) |
    (stocks["close"] <= 0)
)

print("Invalid price records:", invalid.sum())

stocks = stocks.loc[~invalid].copy()

unmatched = sorted(
    set(stocks["symbol"]) - set(companies["symbol"])
)

print("Unmatched symbols:", unmatched)

stocks = stocks.merge(
    companies,
    on="symbol",
    how="inner",
    validate="many_to_one"
)

stocks = stocks.sort_values(
    ["symbol", "date"]
).reset_index(drop=True)

print("\n========== DATA SUMMARY ==========")
print("Observations:", len(stocks))
print("Companies:", stocks["symbol"].nunique())
print("Sectors:", stocks["sector"].nunique())
print("Trading dates:", stocks["date"].nunique())
print("Start date:", stocks["date"].min())
print("End date:", stocks["date"].max())

prices = stocks.pivot(
    index="date",
    columns="symbol",
    values="close"
).sort_index()

stock_returns = prices.pct_change(
    fill_method=None
)

print("\n========== EXTREME RETURN CHECK ==========")

extreme = stock_returns.stack()
extreme = extreme[extreme.abs() > 0.50]

print("Daily moves exceeding 50%:", len(extreme))

if len(extreme):
    print(extreme.sort_values().head(10))
    print(extreme.sort_values().tail(10))

# Require complete price coverage for full-period comparisons.
# This avoids comparing stocks over unequal investment periods.

eligible = prices.columns[
    prices.notna().all(axis=0)
]

print("\nCompanies with complete price histories:",
      len(eligible))

assert len(eligible) > 0, "No complete stock histories"

stock_returns = stock_returns[
    eligible
].iloc[1:].copy()

companies = companies[
    companies["symbol"].isin(eligible)
].copy()

stocks = stocks[
    stocks["symbol"].isin(eligible)
].copy()

sector_map = companies.set_index(
    "symbol"
)["sector"]

sector_returns = stock_returns.T.groupby(
    sector_map
).mean().T

assert sector_returns.shape[1] == 11, \
    "Expected all 11 sectors"

assert not stock_returns.isna().any().any()
assert not sector_returns.isna().any().any()

print("\n========== SECTOR COVERAGE ==========")
print(companies.groupby("sector").size())

stock_metrics = summarize_returns(stock_returns)

stock_metrics = stock_metrics.join(
    companies.set_index("symbol")[
        ["company", "sector"]
    ]
)

sector_metrics = summarize_returns(sector_returns)

annual = annual_returns(sector_returns)

correlations = sector_returns.corr()

print("\nSaving processed datasets...")

stocks.to_parquet(
    "data/processed/stocks.parquet",
    index=False
)

companies.to_parquet(
    "data/processed/companies.parquet",
    index=False
)

stock_returns.to_parquet(
    "data/processed/stock_returns.parquet"
)

sector_returns.to_parquet(
    "data/processed/sector_returns.parquet"
)

stock_metrics.to_csv(
    "data/processed/stock_metrics.csv"
)

sector_metrics.to_csv(
    "data/processed/sector_metrics.csv"
)

annual.to_csv(
    "data/processed/annual_sector_returns.csv"
)

correlations.to_csv(
    "data/processed/sector_correlations.csv"
)

print("\n========== SECTOR PERFORMANCE ==========")

print(
    sector_metrics.sort_values(
        "cumulative_return",
        ascending=False
    ).round(4).to_string()
)

print("\n========== TOP 10 STOCK RETURNS ==========")

print(
    stock_metrics.nlargest(
        10, "cumulative_return"
    )[["company", "sector", "cumulative_return",
       "volatility", "sharpe"]].round(4).to_string()
)

print("\n========== TOP 10 SHARPE RATIOS ==========")

print(
    stock_metrics.nlargest(
        10, "sharpe"
    )[["company", "sector", "annualized_return",
       "volatility", "sharpe"]].round(4).to_string()
)

print("\n========== WORST DRAWDOWNS ==========")

print(
    stock_metrics.nsmallest(
        10, "max_drawdown"
    )[["company", "sector", "max_drawdown",
       "cumulative_return"]].round(4).to_string()
)

print("\n========== ANNUAL SECTOR RETURNS (%) ==========")
print((annual * 100).round(1).to_string())

print("\n========== RISK-RETURN CORRELATION ==========")

stock_corr = stock_metrics[
    "volatility"
].corr(stock_metrics["annualized_return"])

sector_corr = sector_metrics[
    "volatility"
].corr(sector_metrics["annualized_return"])

print("Company-level correlation:", round(stock_corr, 4))
print("Sector-level correlation:", round(sector_corr, 4))

print("\n========== SECTOR CORRELATION MATRIX ==========")
print(correlations.round(3).to_string())

pairs = correlations.where(
    np.triu(
        np.ones(correlations.shape, dtype=bool),
        k=1
    )
).stack()

print("\nMost correlated sector pair:")
print(pairs.nlargest(1))

print("\nLeast correlated sector pair:")
print(pairs.nsmallest(1))

print("\n========== POTENTIAL KEY FINDINGS ==========")

best_return = sector_metrics["cumulative_return"].idxmax()
best_sharpe = sector_metrics["sharpe"].idxmax()
highest_risk = sector_metrics["volatility"].idxmax()
lowest_risk = sector_metrics["volatility"].idxmin()

print("Highest cumulative return:", best_return)
print("Best risk-adjusted sector:", best_sharpe)
print("Most volatile sector:", highest_risk)
print("Least volatile sector:", lowest_risk)

print("\n========== FINAL VALIDATION ==========")

assert np.isfinite(stock_returns.to_numpy()).all()
assert np.isfinite(sector_returns.to_numpy()).all()
assert (stock_returns >= -1).all().all()
assert (sector_metrics["volatility"] >= 0).all()
assert (sector_metrics["max_drawdown"] <= 0).all()
assert (sector_metrics["max_drawdown"] >= -1).all()
assert np.allclose(np.diag(correlations), 1)

print("All validation checks passed.")
print("DATA PREPARATION AND ANALYSIS COMPLETE")
