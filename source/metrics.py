"""Performance metrics used throughout the project."""

import numpy as np
import pandas as pd

from data import download_prices, WAR_START

TRADING_DAYS = 252  # trading days in a year


def daily_returns(prices):
    """Percentage change from one day to the next."""
    return prices.pct_change().dropna()


def annualised_return(returns):
    """Average yearly growth rate (compounded)."""
    total_growth = (1 + returns).prod()
    years = len(returns) / TRADING_DAYS
    return total_growth ** (1 / years) - 1


def annualised_volatility(returns):
    """How much the asset bounces around, scaled to a year."""
    return returns.std() * np.sqrt(TRADING_DAYS)


def sharpe_ratio(returns, risk_free=0.0):
    """Return earned per unit of risk (simplified: risk-free rate = 0)."""
    return (annualised_return(returns) - risk_free) / annualised_volatility(returns)


def max_drawdown(returns):
    """Worst peak-to-trough fall (a negative number, e.g. -0.25 = -25%)."""
    wealth = (1 + returns).cumprod()
    running_peak = wealth.cummax()
    return (wealth / running_peak - 1).min()


def summary_table(returns):
    """One row per asset with all four metrics."""
    return pd.DataFrame({
        "Ann. return": annualised_return(returns),
        "Volatility": annualised_volatility(returns),
        "Sharpe": sharpe_ratio(returns),
        "Max drawdown": max_drawdown(returns),
    }).round(3)


if __name__ == "__main__":
    prices = download_prices()
    rets = daily_returns(prices)

    print("PRE-WAR (before", WAR_START, ")")
    print(summary_table(rets.loc[:WAR_START]))

    print("\nWAR PERIOD (from", WAR_START, ")")
    print(summary_table(rets.loc[WAR_START:]))
    