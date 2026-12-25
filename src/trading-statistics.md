# Expectancy, Variance & Sample Size

A trading result is a mix of edge and randomness. Statistics help you avoid judging a system too early.

## Why this matters

- A few wins do not prove an edge.
- A few losses do not prove a system is broken.
- You need enough clean data before changing rules or size.

## Core metrics

| Metric | Formula / meaning | Use |
|---|---|---|
| **Win rate** | Wins / total trades | How often you win |
| **Average win/loss (R)** | Mean win/loss in R | Payoff profile |
| **Expectancy (R)** | (Win% × Avg Win) − (Loss% × Avg Loss) | Average edge per trade |
| **Profit factor** | Gross profit / gross loss | Profitability ratio |
| **Max drawdown** | Largest peak-to-trough drop | Pain/risk |

Use **net R** (after fees, spread, slippage, funding).

## Expectancy example

- Win rate: 40%
- Avg win: +2R
- Avg loss: -1R
- Expectancy = (0.40 × 2) − (0.60 × 1) = **+0.2R/trade**

After costs (0.1R per trade), edge may drop to about +0.1R.

## Variance and streaks

Even with positive expectancy, results vary.

- Short-term outcomes are noisy.
- Losing streaks are normal.
- A good month can happen in a bad system; a bad month can happen in a good system.

Questions to ask:
- Was the loss within normal variance?
- Did I follow rules?
- Is the sample large enough?

## Sample size guide

| Sample | What it can tell you | Caution |
|---:|---|---|
| 10-20 trades | Execution mistakes, obvious rule issues | Too small for edge |
| 30-50 trades | Rough behavior and process quality | Still noisy |
| 100 trades | Early expectancy estimate | Regime-sensitive |
| 200-300+ trades | Better confidence in edge | Still monitor market changes |

## When to trust a result

Trust improves when:
- [ ] Rules were consistent (same setup/criteria).
- [ ] Results are in net R.
- [ ] No-trades/rule breaks are tracked.
- [ ] Sample includes different market conditions.
- [ ] Drawdown is survivable.

## Decision rules (simple)

| Observation | Likely action |
|---|---|
| Low rule adherence | Fix execution first |
| Negative expectancy after costs | Do not go live; review setup/costs |
| Positive expectancy but high drawdown | Reduce risk/size |
| Good results but tiny sample | Keep testing |

## Review questions

- Is my sample size large enough?
- Am I judging edge or randomness?
- Did I use net results after costs?

## Notes

- Do not change strategy after 3-5 trades.
- Change one variable at a time.
- Track process metrics before money metrics.
- Avoid backtest/data biases (look-ahead, survivorship, overfitting). See [Backtesting Basics](backtesting-basics.md).

---

Next: [Trading Plan & Journal](trading-plan-journal.md)
