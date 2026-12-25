# Trading Plan & Journal

A setup is only half the work. A written plan and a journal turn random trades into measurable decisions.

![Trading improvement loop: plan, execute, record, review, improve](img/trading-journal-loop.png)

## Trade plan template

Fill this in *before* entering. If you cannot complete it, the trade is not ready.

| Field | Your plan |
|---|---|
| Date / time |  |
| Market / pair |  |
| Time frame |  |
| Higher-timeframe context | Trend, key level, or no-trade zone? |
| Setup / pattern | Strategy or pattern name |
| Why this setup is valid | Break + retest + confirmation? |
| Entry | Price or zone, with trigger |
| Stop loss (invalidation) | Price or zone where the idea is wrong |
| Target(s) | TP1, TP2, or measured move |
| Position size | Based on stop distance and maximum risk |
| Risk amount | Percentage or dollar amount of the account |
| Reward/Risk (R:R) |  |
| Leverage, if any | None or low, sized to the same maximum loss |
| Execution notes | Limit or market order, fees, slippage |
| Emotion check | Calm, FOMO, revenge, or tired? |

## Journal template

Fill this in *after* the exit.

| Field | Result |
|---|---|
| Exit price / time |  |
| Result | Win, loss, or breakeven, in R-multiples |
| Followed plan? | Yes / No, and what changed |
| Screenshot / chart link |  |
| What went well |  |
| What went wrong |  |
| Lesson / rule update |  |

## Filled examples

| Field | Win | Loss, good process | No-trade |
|---|---|---|---|
| Date / market / TF | 2026-05-10 BTC/USDT 1H | 2026-05-11 ETH/USDT 15m | 2026-05-12 SOL/USDT 1H |
| Setup | Breakout + retest | Bearish flag retest | Range-middle breakout attempt |
| Entry / stop / target | 50,100 / 49,700 / 51,100 | 2,500 / 2,530 / 2,410 | No entry |
| Risk / size | 0.5% ($10), 0.025 BTC | 0.5% ($10), 0.33 ETH | 0, no trade |
| Exit / result | 51,100, +2.4R net | 2,530, -1.1R net | N/A, 0R |
| Followed plan? | Yes | Yes, stop respected | Yes, skipped |
| Lesson | Patience improved entry and R:R | Loss controlled; no revenge | Saved capital by not forcing a trade |

## Paper-trading and backtesting metrics

Track performance over a meaningful sample, not a handful of trades. The goal is to see whether your execution of a setup has an edge.

- **Win rate:** the percentage of trades that were profitable. A high win rate is not required if R:R is strong.
- **Average win and average loss in R:** results measured in risk multiples. One R equals planned risk. This normalizes trades of different sizes.
- **Reward/Risk (R:R):** planned reward divided by planned risk. Realized R can differ from planned R.
- **Expectancy:** the average outcome per trade.
  - `Expectancy = (Win rate × Avg win) − (Loss rate × Avg loss)`
  - Example: 40% win rate, average win 2R, average loss 1R → `(0.40 × 2) − (0.60 × 1) = 0.2R` per trade.
- **Maximum drawdown:** the largest peak-to-trough drop in equity during the sample. This tests survivability.
- **Rule adherence:** the percentage of trades that followed the plan. This matters as much as P/L while learning.

## Weekly review

- How many trades did I take?
- Did I follow my rules, as measured by rule adherence %?
- What were my average R and maximum drawdown?
- Which mistake repeated most?
- What is one rule to improve next week?

## Practice drill

Before using real money, complete 20 paper trades with the same setup. Record setup validity, confirmation, planned R, net R after costs, and an execution grade from the [Trade Review Rubric](trade-review-rubric.md).

> A strategy can look "good" with cherry-picked examples. Your journal and backtest show whether *you* can execute it with controlled risk.

## Review questions

- Did I plan before entry?
- Did I follow the plan?
- What one rule will I improve next week?

## Notes

- No journal means no reliable feedback.
- Track rule-following as a primary metric.
- Screenshots show what you did, not what you remember doing.
- Fixing one repeated mistake is real progress.

---

Next: [Personal Trading Business Plan](personal-trading-plan.md)
