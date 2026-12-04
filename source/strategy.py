"""Trend-following strategy and comparison against buy-and-hold and shorting."""

import pandas as pd

from data import download_prices, TICKERS, WAR_START
from metrics import daily_returns, summary_table

MA_WINDOW = 50      # days in the moving average
COST = 0.001        # 0.1% cost every time we change position


def trend_signal(prices, window=MA_WINDOW):
    """1 if price is above its moving average, 0 if below.
    NaN until there are enough days to calculate the average."""
    ma = prices.rolling(window).mean()
    return (prices > ma).astype(float).where(ma.notna())


def strategy_returns(prices, mode="long_cash", window=MA_WINDOW, cost=COST):
    """Daily returns of the trend strategy.

    long_cash : hold when above the average, sit in cash when below
    long_short: hold when above, short when below
    """
    rets = daily_returns(prices)
    signal = trend_signal(prices, window)

    position = signal if mode == "long_cash" else signal * 2 - 1

    # KEY STEP: use yesterday's signal for today's return.
    # Without .shift(1) we'd be trading on information we didn't have yet
    # (look-ahead bias), which makes backtests look better than reality.
    position = position.shift(1).reindex(rets.index).fillna(0)

    trades = position.diff().abs().fillna(0)   # size of each position change
    return position * rets - trades * cost


def compare(prices, ticker):
    """Four strategies side by side for one asset."""
    p = prices[[ticker]]
    rets = daily_returns(p)[ticker]
    return pd.DataFrame({
        "Buy & hold": rets,
        "Trend (long/cash)": strategy_returns(p, "long_cash")[ticker],
        "Trend (long/short)": strategy_returns(p, "long_short")[ticker],
        "Short & hold": -rets,
    })


if __name__ == "__main__":
    prices = download_prices()

    for ticker, name in TICKERS.items():
        results = compare(prices, ticker)
        print(f"\n=== {name} ({ticker}) ===")
        print("Full period:")
        print(summary_table(results.iloc[MA_WINDOW:]))
        print("War period:")
        print(summary_table(results.loc[WAR_START:]))
        