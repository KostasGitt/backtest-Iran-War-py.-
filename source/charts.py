"""Charts for the README. Saves PNG files into the results/ folder."""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from data import download_prices, TICKERS, WAR_START
from strategy import compare, MA_WINDOW

OUT = Path("results")
OUT.mkdir(exist_ok=True)


def war_chart(prices, days_before=40):
    """All assets rebased to 100 on the last trading day before the war."""
    base_date = prices.loc[:WAR_START].index[-1]
    pos = prices.index.get_loc(base_date)
    window = prices.iloc[max(0, pos - days_before):]
    rebased = window / window.loc[base_date] * 100

    fig, ax = plt.subplots(figsize=(10, 6))
    for ticker, name in TICKERS.items():
        ax.plot(rebased.index, rebased[ticker], label=name)
    ax.axvline(base_date, color="black", linestyle="--", label="War begins")
    ax.set_title("Asset performance around the start of the Iran war (rebased to 100)")
    ax.set_ylabel("Index level")
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / "war_event_chart.png", dpi=150)
    plt.close(fig)


def strategy_chart(prices):
    """Growth of 1 unit invested: each strategy vs buy-and-hold, per asset."""
    fig, axes = plt.subplots(3, 2, figsize=(13, 13))
    axes = axes.flatten()

    for ax, (ticker, name) in zip(axes, TICKERS.items()):
        growth = (1 + compare(prices, ticker).iloc[MA_WINDOW:]).cumprod()
        growth.plot(ax=ax)
        ax.axvline(pd.Timestamp(WAR_START), color="black", linestyle="--")
        ax.set_title(name)
        ax.set_ylabel("Growth of 1")

    axes[-1].axis("off")  # 5 assets, 6 slots: hide the empty one
    fig.suptitle("Trend strategies vs buy-and-hold (dashed line = war begins)")
    fig.tight_layout()
    fig.savefig(OUT / "strategy_comparison.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    prices = download_prices()
    war_chart(prices)
    strategy_chart(prices)
    print("Saved charts to results/")
    