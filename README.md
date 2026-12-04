# backtest-Iran-War-py.-
Event study and trend-following backtest of oil, energy, defence, gold and equities around the 2026 Iran war.
git clone https://github.com/YOUR-USERNAME/iran-war-markets-backtest.git
cd iran-war-markets-backtest
python -m venv .venv
# Windows: .venv\Scripts\activate    Mac/Linux: source .venv/bin/activate
pip install yfinance pandas numpy matplotlib jupyter
pip freeze > requirements.txt
When a geopolitical shock hits, which assets benefit, and could a simple rule have profited or protected?”
Iran War Markets: Event Study and Trend-Following Backtest

Question: When a geopolitical shock hits, which assets benefit, and could a simple trend rule have profited from it or protected against it?

Background

On 28 February 2026, the US and Israel began strikes on Iran. Oil moved first: on my data, WTI futures peaked about 65% above their pre-war level in early April, and shipping through the Strait of Hormuz was disrupted. This project looks at how oil, US energy stocks, US defence stocks, gold and the S&P 500 behaved before and after that date, and tests a simple rule against holding and shorting.

Data and method
Assets (daily prices from Yahoo Finance, via yfinance): WTI crude futures (CL=F), energy stocks (XLE), defence stocks (ITA), gold (GLD) and the S&P 500 (SPY).
Period: January 2024 to early December 2026. The strategy results start after a 50-day warm-up, so around April 2024.
Rule: hold the asset when its price is above its 50-day moving average. Below it, either sit in cash (“long/cash”) or go short (“long/short”).
Realism: signals are applied the next day (shift(1)) to avoid look-ahead bias, and a 0.1% cost is charged on every position change.
Benchmarks: buy-and-hold, and short-and-hold.
Metrics: annualised return, volatility, Sharpe ratio, maximum drawdown.
Results
Asset performance around the start of the war
Trend strategies vs buy-and-hold

Full period, annualised return / max drawdown:

Asset	Buy & hold	Trend (long/cash)
Oil	0.8% / -39.3%	-2.7% / -38.5%
Energy (XLE)	16.0% / -20.1%	-3.3% / -32.7%
Defence (ITA)	23.5% / -21.5%	12.5% / -15.7%
Gold (GLD)	21.8% / -34.9%	24.2% / -13.9%
S&P 500	15.6% / -18.8%	5.3% / -12.1%

Full tables are in results/strategy_tables.txt and results/metrics_tables.txt.

Findings
Oil and energy reacted most. Oil’s volatility roughly doubled after the war began (30% to 63% annualised), and energy stocks held up well.
Gold fell, not rose. After a very strong pre-war run, gold lost about 29% from the war’s start to early December. The trend rule limited the damage: in the war period buy-and-hold lost 36% annualised, long/cash lost about 12%, and long/short gained about 15%.
Trend-following cut drawdowns but cost returns. It reduced the maximum drawdown on gold, the S&P 500 and defence, but earned less than buy-and-hold on everything except gold.
It failed on oil and energy. News-driven, choppy prices whipsawed the rule, and on energy stocks it had a deeper drawdown than buy-and-hold.
Shorting mostly lost money. Short-and-hold only paid off for gold and, slightly, defence during the war.

## Limitations

This project describes what happened in one episode. It does not prove any trading edge.

- **One event, small sample.** The war period is about nine months, so annualised figures from it are noisy and should be read as description, not prediction.
- **Hindsight bias.** I chose this event because I knew it was significant. A fair test would apply the same rule to many shocks chosen in advance.
- **Untuned rule.** The strategy uses a single 50-day moving average, a common default, rather than a setting tuned to this data, to avoid overfitting. Other settings would give different results.
- **Simplified costs.** A flat 0.1% is charged per position change. Real costs (spreads, slippage, taxes, borrowing for shorts) would be higher, especially for shorting.
- **"Short & hold" is rebalanced daily,** like an inverse ETF, rather than a static short, so compounding effects differ from a true short position.
- **Oil data is a futures series.** `CL=F` is stitched together as contracts expire, which can create small artificial jumps.
- **Sharpe ratios assume a 0% risk-free rate,** which flatters them slightly.
- **ETF proxies are imperfect.** ITA holds broad aerospace and defence companies, including commercial aerospace that suffers when oil spikes, so it may not capture a pure "defence rally". GLD is a gold ETF, not spot gold.
- **Surprising gold result.** Gold fell about [29.1%] after the war began, against the usual safe-haven expectation. It had rallied strongly beforehand, and I have not tested why it fell.
- **Built with AI assistance.** I reviewed the code and can explain each part.