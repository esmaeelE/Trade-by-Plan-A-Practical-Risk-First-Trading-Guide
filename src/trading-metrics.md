# Trading Metrics Dashboard

Track metrics that show whether your process is working. Profit alone is not enough.

## Core dashboard

| Metric | How to calculate | Target / signal |
|---|---|---|
| **Net R total** | Sum of net R results | Positive over meaningful sample |
| **Expectancy (R)** | (Win% × Avg Win) − (Loss% × Avg Loss) | > 0 after costs |
| **Win rate** | Wins / total trades | Depends on strategy |
| **Average win (R)** | Mean net R of wins | Stable, not random outliers |
| **Average loss (R)** | Mean net R of losses | Near -1R |
| **Profit factor** | Gross profit / gross loss | > 1 (after costs better) |
| **Max drawdown** | Largest peak-to-trough drop in R/% | Survivable |
| **Rule adherence** | Trades followed plan / total | >= 90% |
| **Cost per trade** | Fees+spread+slippage+funding | Must not erase edge |
| **Biggest mistake** | Most frequent tag | Fix one at a time |

## Weekly dashboard template

| Week | Trades | Net R | Expectancy | Win rate | Avg win R | Avg loss R | Max DD | Adherence | Top mistake |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
|  |  |  |  |  |  |  |  |  |  |

## Interpretation guide

| Pattern | What it may mean | Action |
|---|---|---|
| Adherence low, results random | Execution problem | Simplify rules, reduce size |
| Adherence high, expectancy negative | No edge / costs too high | Review setup, filters, costs |
| Expectancy positive, big drawdown | Risk too high or variance | Reduce risk, check correlation |
| Avg loss worse than -1R | Stop/slippage/discipline issue | Enforce stops, avoid news/illiquid fills |
| Many trades, low quality | Overtrading | Max trades/day, A+ only |

## Per-setup scorecard

Track each setup separately.

| Setup | Trades | Net R | Expectancy | Win rate | Avg win R | Avg loss R | Max DD | Adherence | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
|  |  |  |  |  |  |  |  |  | Keep/Adjust/Pause |

Decision guide:
- **Keep:** enough sample, positive net expectancy, rules followed.
- **Adjust:** small sample or unclear rule causing errors.
- **Pause:** negative expectancy after costs, poor adherence, or regime mismatch.

## Review cadence

- **After each trade:** journal result, R, rule-followed, mistake tag.
- **Weekly:** compute dashboard and pick one fix.
- **Monthly:** compare samples, decide keep/adjust/drop setup.

## Review questions

- Which metric is weakest right now?
- Am I using net R after costs?
- What one fix improves the dashboard most?

## Notes

- Use net results, not chart-perfect results.
- One metric is not enough; read the dashboard together.
- A green week with poor adherence is a warning.

---

Next: [Trade Review Rubric](trade-review-rubric.md)
