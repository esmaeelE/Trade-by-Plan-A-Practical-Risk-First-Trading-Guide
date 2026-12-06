# Backtesting Basics

Backtesting checks whether a setup has an edge before risking real money.

## Simple process

1. **Define one setup clearly** (entry, stop, target, invalidation).
2. **Choose market and timeframe.**
3. **Go back in history** and mark each valid setup.
4. **Record every trade** (win/loss, R-multiple, mistakes).
5. **Measure results** after enough samples (e.g. 30-50+).

## Metrics

- **Win rate:** how often you win.
- **Average win/loss (R):** average gain/loss in risk units.
- **Expectancy:** average result per trade (positive = edge).
- **Max drawdown:** biggest equity drop; shows survivability.
- **Profit factor:** gross profit / gross loss.
- **Rule adherence:** did you follow your rules?

### Quick expectancy example

- 40% wins, average win +2R, average loss -1R
- Expectancy = (0.40 × 2) - (0.60 × 1) = **+0.2R per trade**

### 20-trade mini-case (with costs)

Assume fixed 1R risk per trade and average trading cost (fees + spread/slippage) of **0.1R** per trade.

| Metric | Gross (before costs) | Net (after costs) |
|---|---:|---:|
| Trades | 20 | 20 |
| Wins / Losses | 8 / 12 | 8 / 12 |
| Win rate | 40% | 40% |
| Average win | +2.0R | +1.9R |
| Average loss | -1.0R | -1.1R |
| Expectancy / trade | +0.2R | +0.1R |
| Total result | +4.0R | +2.0R |

**Sample sequence (net R):** `+1.9, -1.1, -1.1, +1.9, -1.1, -1.1, -1.1, +1.9, +1.9, -1.1, -1.1, +1.9, -1.1, -1.1, +1.9, +1.9, -1.1, -1.1, +1.9, -1.1`

- Equity (net, R): `+1.9, +0.8, -0.3, +1.6, +0.5, -0.6, -1.7, +0.2, +2.1, +1.0, -0.1, +1.8, +0.7, -0.4, +1.5, +3.4, +2.3, +1.2, +3.1, +2.0`
- **Max drawdown:** about **-2.3R** (from +1.9 down to -0.4 during the losing streak)

**Lesson:** a strategy can have positive expectancy and still feel bad during drawdowns. Costs reduce edge, and position sizing/survivability matter.

## Avoid these mistakes

- Cherry-picking only good examples
- Moving stop/target after the fact
- Ignoring fees/spread/slippage
- Too small sample size
- Changing rules mid-test
- Not counting no-trade/filter rules (if your system depends on them)

## After backtest

- Forward test (paper trade)
- Start small real size
- Keep journaling


## What to record per test trade

- Date/time and market
- Setup name and direction
- Entry, stop, target
- R result and net result after costs
- Screenshot/link
- Followed rules? (yes/no)
- Note (why valid/invalid)

## Simple pass/fail criteria

- Positive expectancy over meaningful sample?
- Max drawdown survivable?
- Rules were clear enough to follow consistently?
- Edge still exists after fees/slippage?
- You can execute it emotionally?

If any answer is weak, do not go live.



## Review questions
- Is the setup rule clear enough to repeat?
- Did I include costs and no-trades?
- Is the sample size meaningful?

## Notes
- Backtests prove rules, not future certainty.
- Include costs and no-trade filters.
- A small edge with discipline beats a complex idea with chaos.

---

Next: [Trading Plan & Journal](trading-plan-journal.md)
