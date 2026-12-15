import numpy as np
import pandas as pd

TRADING_DAYS = 252
RISK_FREE_RATE = 0.0


def calculate_metrics(returns):
    returns = returns.dropna()

    if len(returns) < 2:
        return pd.Series({
            "cumulative_return": np.nan,
            "annualized_return": np.nan,
            "volatility": np.nan,
            "max_drawdown": np.nan,
            "sharpe": np.nan,
            "observations": len(returns)
        })

    growth = (1 + returns).cumprod()
    cumulative = growth.iloc[-1] - 1

    annualized = (
        growth.iloc[-1] ** (TRADING_DAYS / len(returns))
    ) - 1

    volatility = returns.std() * np.sqrt(TRADING_DAYS)

    peak = growth.cummax().clip(lower=1)
    drawdown = growth / peak - 1

    sharpe = (
        (returns.mean() * TRADING_DAYS - RISK_FREE_RATE)
        / volatility
        if volatility > 0 else np.nan
    )

    return pd.Series({
        "cumulative_return": cumulative,
        "annualized_return": annualized,
        "volatility": volatility,
        "max_drawdown": drawdown.min(),
        "sharpe": sharpe,
        "observations": len(returns)
    })


def summarize_returns(returns):
    return pd.DataFrame({
        name: calculate_metrics(returns[name])
        for name in returns.columns
    }).T


def cumulative_returns(returns):
    return (1 + returns).cumprod() - 1


def annual_returns(returns):
    return (1 + returns).groupby(
        returns.index.year
    ).prod(min_count=1) - 1


def load_data():
    stocks = pd.read_parquet(
        "data/processed/stocks.parquet"
    )

    companies = pd.read_parquet(
        "data/processed/companies.parquet"
    )

    stock_returns = pd.read_parquet(
        "data/processed/stock_returns.parquet"
    )

    sector_returns = pd.read_parquet(
        "data/processed/sector_returns.parquet"
    )

    return stocks, companies, stock_returns, sector_returns
