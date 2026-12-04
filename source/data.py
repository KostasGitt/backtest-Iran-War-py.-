"""Download and clean daily prices for the Iran war markets project."""

from pathlib import Path
import pandas as pd
import yfinance as yf

# What each ticker represents (useful later for chart labels)
TICKERS = {
    "CL=F": "Crude oil (WTI futures)",
    "XLE": "US energy stocks",
    "ITA": "US defence stocks",
    "GLD": "Gold",
    "SPY": "S&P 500",
}

START = "2024-01-01"   
END = "2026-12-04"            # yfinance excludes this day, so data ends 3 Dec       # long pre-war history for a fair baseline
WAR_START = "2026-02-28"      # US-Israel strikes on Iran begin
CACHE = Path("data/prices.csv")


def download_prices(start=START, end=END, use_cache=True):
    """Return a DataFrame of daily closing prices, one column per ticker."""
    if use_cache and CACHE.exists():
        return pd.read_csv(CACHE, index_col=0, parse_dates=True)

    raw = yf.download(list(TICKERS), start=start, end=end, auto_adjust=True)
    prices = raw["Close"]

    # Different markets close on different days, so fill small gaps
    # (max 3 days), then drop any rows that are still incomplete.
    prices = prices.ffill(limit=3).dropna()

    CACHE.parent.mkdir(exist_ok=True)
    prices.to_csv(CACHE)
    return prices


if __name__ == "__main__":
    prices = download_prices(use_cache=False)
    print(f"Shape: {prices.shape}")
    print(prices.head(3))
    print(prices.tail(3))
    print("\nMissing values:\n", prices.isna().sum())
