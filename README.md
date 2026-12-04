# backtest-Iran-War-py.-
Event study and trend-following backtest of oil, energy, defence, gold and equities around the 2026 Iran war.
git clone https://github.com/YOUR-USERNAME/iran-war-markets-backtest.git
cd iran-war-markets-backtest
python -m venv .venv
# Windows: .venv\Scripts\activate    Mac/Linux: source .venv/bin/activate
pip install yfinance pandas numpy matplotlib jupyter
pip freeze > requirements.txt
When a geopolitical shock hits, which assets benefit, and could a simple rule have profited or protected?”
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
- **Surprising gold result.** Gold fell about [-0.291%] after the war began, against the usual safe-haven expectation. It had rallied strongly beforehand, and I have not tested why it fell.
- **Built with AI assistance.** I reviewed the code and can explain each part.