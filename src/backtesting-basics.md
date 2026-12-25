# Backtesting Basics

Backtesting checks whether a setup has an edge before risking real money.

## Simple process

1. **Define one setup clearly.** Specify entry, stop, target, and invalidation.
2. **Choose a market and timeframe.**
3. **Go back in history** and mark every valid setup.
4. **Record every trade**, including wins, losses, and rule breaks.
5. **Measure results** after a meaningful sample, such as 30–50+ trades.

![Backtesting flow: define rules, collect sample, measure, pass or fail](img/backtesting-basics.png)

## Metrics

- **Win rate:** how often trades win.
- **Average win and loss (R):** average gain and loss in risk units.
- **Expectancy:** the average result per trade. Positive expectancy suggests an edge.
- **Maximum drawdown:** the largest equity drop; a test of survivability.
- **Profit factor:** gross profit divided by gross loss.
- **Rule adherence:** did you follow the rules?

## Quick expectancy example

- 40% wins, average win +2R, average loss -1R.
- Expectancy = (0.40 × 2) − (0.60 × 1) = **+0.2R per trade**.

## 20-trade mini-case with costs

Assume a fixed 1R risk per trade and average trading costs (fees, spread, and slippage) of **0.1R** per trade.

| Metric | Gross, before costs | Net, after costs |
|---|---:|---:|
| Trades | 20 | 20 |
| Wins / losses | 8 / 12 | 8 / 12 |
| Win rate | 40% | 40% |
| Average win | +2.0R | +1.9R |
| Average loss | -1.0R | -1.1R |
| Expectancy per trade | +0.2R | +0.1R |
| Total result | +4.0R | +2.0R |

**Sample net R sequence:** `+1.9, -1.1, -1.1, +1.9, -1.1, -1.1, -1.1, +1.9, +1.9, -1.1, -1.1, +1.9, -1.1, -1.1, +1.9, +1.9, -1.1, -1.1, +1.9, -1.1`

- Equity in R: `+1.9, +0.8, -0.3, +1.6, +0.5, -0.6, -1.7, +0.2, +2.1, +1.0, -0.1, +1.8, +0.7, -0.4, +1.5, +3.4, +2.3, +1.2, +3.1, +2.0`
- **Maximum drawdown:** about **-2.3R**, from +1.9 down to -0.4 during the losing streak.

**Lesson:** a strategy can have positive expectancy and still feel bad during drawdowns. Costs reduce the edge, and position sizing and survivability matter.

## Avoid these mistakes

- Cherry-picking only good examples.
- Moving the stop or target after the fact.
- Ignoring fees, spread, and slippage.
- Using too small a sample.
- Changing the rules mid-test.
- Skipping no-trade and filter rules, if the system depends on them.

## Common backtest/data biases

| Bias | What it looks like | How to reduce it |
|---|---|---|
| **Look-ahead bias** | Using information not available at entry time | Scroll candle-by-candle; hide future bars |
| **Survivorship bias** | Testing only assets that survived/won | Include delisted/failed pairs where relevant |
| **Selection/cherry-pick bias** | Saving only clean examples | Record every valid setup in sequence |
| **Regime bias** | Testing only bull or only low-vol market | Test multiple market regimes |
| **Overfitting** | Tweaking rules until past data looks perfect | Keep rules simple; forward test |
| **Cost/slippage bias** | Ignoring fees/spread/funding/slippage | Use net R; add conservative costs |
| **No-trade rule bias** | Backtesting entries but ignoring filters | Include no-trade/news/volatility rules |

## What to record per test trade

- Date and time, and market.
- Setup name and direction.
- Entry, stop, and target.
- R result and net result after costs.
- Screenshot or chart link.
- Followed rules? Yes / No.
- Note on why the setup was valid or invalid.

## Simple pass/fail criteria

- Positive expectancy over a meaningful sample?
- Maximum drawdown is survivable?
- Rules were clear enough to follow consistently?
- The edge survives fees and slippage?
- You can execute it emotionally?

If any answer is weak, do not go live.

## After backtesting

- Forward test with paper trading.
- Start with small real size.
- Keep journaling.

## Review questions

- Is the setup rule clear enough to repeat?
- Did I include costs and no-trades?
- Is the sample size meaningful?

## Notes

- A backtest proves rules, not future certainty.
- Include costs and no-trade filters.
- A small edge with discipline beats a complex idea with chaos.

---

Next: [Expectancy, Variance & Sample Size](trading-statistics.md)
