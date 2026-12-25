# Risk of Ruin & Drawdown Recovery

A strategy can have an edge and still fail if risk is too large. Risk of ruin is the risk of losing so much capital that recovery becomes impractical.

## Why this matters

- Profitability is not only about win rate. Position size decides survival.
- Drawdowns are normal. Big drawdowns are mathematically hard to recover from.
- Your first job is to avoid a loss that removes you from the game.

## Drawdown recovery math

The bigger the loss, the bigger the gain needed to get back to breakeven.

| Drawdown | Equity left from $1,000 | Gain needed to recover |
|---:|---:|---:|
| -5% | $950 | +5.3% |
| -10% | $900 | +11.1% |
| -20% | $800 | +25% |
| -30% | $700 | +42.9% |
| -50% | $500 | +100% |
| -75% | $250 | +300% |
| -90% | $100 | +900% |

**Lesson:** small losses are manageable. Large losses change the game.

## Losing streaks are normal

Even good systems have losing streaks. Do not assume a streak means the market is "broken"; check process first.

Example probability intuition (independent trades, rough estimate):

| Win rate | Chance of 5 losses in a row (approx.) | Chance of 10 losses in a row (approx.) |
|---:|---:|---:|
| 40% | 7.8% | 0.6% |
| 50% | 3.1% | 0.1% |
| 60% | 1.0% | 0.01% |

A 50% win-rate system can still produce 5 losses in a row. Plan for it.

## Risk per trade and survival

Risk per trade controls how damaging a normal losing streak becomes.

| Risk per trade | 5-loss streak | 10-loss streak | 20-loss streak |
|---:|---:|---:|---:|
| 0.5% | -2.5% | -5% | -10% |
| 1% | -5% | -10% | -20% |
| 2% | -10% | -20% | -40% |
| 5% | -25% | -50% | -100% (ruin) |
| 10% | -50% | -100% (ruin) | -100% (ruin) |

*Approximate, assumes fixed % of current equity and no wins between losses.*

## Practical drawdown response plan

Use pre-written rules before emotions take over.

| Drawdown / loss trigger | Action |
|---|---|
| **-2R day** | Stop for the day. Journal. No revenge trade. |
| **-3R week** | Reduce size by 50% or pause. Review last 10-20 trades. |
| **-5R month / 10% equity** | Pause live trading. Backtest/review. Return only with checklist. |
| **Rule adherence < 90%** | Reduce size; fix process before increasing risk. |
| **Unusual market conditions** | Stand aside; protect capital. |

## Return-to-size criteria

After a drawdown, do not increase size because you "feel better".

Increase size only when:
- [ ] Rules were followed for 20+ trades.
- [ ] Daily/weekly loss limits were respected.
- [ ] Average loss is near -1R.
- [ ] You can explain the drawdown cause (normal variance vs rule break).
- [ ] Position size is recalculated from current equity.

## Drawdown behavior protocol (psychology)

| Situation | Wrong reaction | Correct rule |
|---|---|---|
| After 2-3 losses | Revenge trade / bigger size | Stop at daily limit; journal |
| Mid drawdown | Change system every day | Keep rules; review sample |
| Feeling “I must recover” | Increase risk | Keep risk fixed or reduce to 50% |
| Boredom/confidence after win | Overtrade | Follow max trades/day |
| Fear after drawdown | Skip valid A+ setups | Use checklist and small size |

Mandatory rules:
- No size increase during drawdown.
- No system hopping without review data.
- Pause when daily/weekly limit is hit.
- Resume only after process criteria are met.

## Simple survival rules

- Risk small and fixed (0.25%-1% for most beginners).
- Use a hard daily loss limit.
- Avoid correlated positions that multiply one loss into many.
- Do not increase risk to recover losses.
- Measure drawdown in R and in %.

## Review questions

- What is the maximum drawdown I can survive emotionally and financially?
- How many losses in a row can my risk plan handle?
- What is my rule at -2R day / -5R month?
- Am I risking too much for my edge certainty?

## Notes

- Survival comes before profit.
- A small edge with big risk can still lead to ruin.
- Recovery gets harder as drawdown gets deeper.
- The best drawdown rule is the one you follow before panic starts.

---

Next: [Rules of Trade](rules-of-trade.md)
