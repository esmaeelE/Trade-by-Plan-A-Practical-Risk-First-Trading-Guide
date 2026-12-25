# Risk Management

The patterns and setups in this book show *where* a trade might work. Risk management decides whether a losing trade costs a little or a lot. This page fills that gap with practical rules.

![Capital protection](img/capital-protection.png)

## Why this chapter matters

- You can read the direction correctly and still lose money through poor sizing.
- A small edge becomes useless after a few large losses.
- Risk management turns trading from a gamble into a controlled process.

## The goal

Losses cannot be avoided completely. The goal is to keep them small, survivable, and consistent.

> **Not financial advice.** These are common risk-control rules. Use them to define your own plan before risking real money.

![Risk reward example: 1R risk vs 2R reward](img/risk-reward.png)

## Core rules

![Position sizing from risk example](img/position-sizing.png)

- **Risk a fixed fraction per trade.** Many traders risk a small, fixed percentage of their account, such as 0.5%–1%. The point is survivability: a string of losses should not wipe out the account.
- **Size the position from the stop.** Calculate size from entry, stop loss, and chosen risk amount — never guess. A wider stop means a smaller position.
- **Define the stop before entry.** Every setup in this book marks a stop. The stop is the price where the idea is invalid. Decide it before you click buy or sell.
- **Use risk/reward (R:R) deliberately.** R:R compares potential loss (entry to stop) with potential gain (entry to target). A 1:2 R:R means risking 1 to aim for 2. A good R:R does not guarantee a win, but it lets winning trades outweigh losing trades over time.
- **Limit leverage.** Leverage multiplies gains and losses. High leverage can liquidate a position on a small move against you. If you use leverage, size it so a full stop-loss loss still fits your normal risk limit.
- **Cap total exposure.** Avoid too many correlated trades at once, such as several crypto longs that all fail if Bitcoin drops.
- **Plan the trade, then trade the plan.** Write down entry, stop, target, and invalidation before entering. Do not move the stop farther away to "give it room."

## Simple example: why sizing matters

- Account: $1,000.
- Risk per trade: 1% = $10.
- Entry: $100.
- Stop: $95, a distance of $5.
- Position size: $10 / $5 = **2 units**.

If the stop is hit, the loss is about $10 (1R), not $100. If the stop were wider at $90, a $10 distance, the size would be 1 unit. Same dollar risk, different position size.

## R-multiple (R)

Think in **R**, or risk units:

- Lose the planned amount: **-1R**.
- Win twice the planned risk: **+2R**.
- Breakeven: **0R**.

This lets you judge performance by process, not by daily dollar swings.

## Common failure modes

- **Moving the stop farther away** after entry — turning a planned loss into a large one.
- **Oversizing after wins or losses** — overconfidence or revenge breaks risk consistency.
- **Correlated exposure** — several positions that can fail for the same reason. See [Portfolio Risk & Correlation](portfolio-risk.md).
- **Ignoring costs and liquidity** — spread, slippage, fees, and funding can ruin a marginal setup.
- **Trading during major news or thin liquidity** — invalidation becomes unreliable. See [News & Event Risk](news-event-risk.md).
- **Risking too much** — even a good strategy can fail. See [Risk of Ruin & Drawdown Recovery](risk-of-ruin.md).

## A simple pre-trade checklist

| Item | Your answer |
|---|---|
| Setup | Which strategy or pattern? |
| Entry | Where do I enter, and what confirms it? |
| Stop loss | Where is the idea invalid? |
| Target(s) | Where do I take profit? |
| Risk amount | How much of the account am I risking? |
| Position size | Does it match the stop and risk amount? |
| R:R | Is the reward worth the risk? |
| Leverage | None or low, sized to the same risk limit |

## Practical risk limits (starting defaults)

These are conservative starting points, not rules for every trader.

| Limit | Conservative default | Purpose |
|---|---|---|
| **Risk per trade** | 0.25%–1% | One loss stays survivable |
| **Max open risk** | 2%–3% total | Prevents stacked losses |
| **Daily loss limit** | 2R or 2 losses | Stops tilt and revenge trading |
| **Weekly loss limit** | 3–5R | Forces review before damage grows |
| **Max correlated positions** | Treat as one risk | Same idea = same loss event |
| **Leverage** | None for beginners | Avoid liquidation and oversizing |

## Drawdown response plan

Predefine actions before a drawdown happens.

| Trigger | Action | Return criteria |
|---|---|---|
| **-2R in a day** | Stop trading for the day | Next session only after journal/review |
| **-3R in a week** | Cut risk to 50% or pause | 10+ trades with rule adherence >= 90% |
| **-5R in a month / ~10% equity** | Pause live trading; review/backtest | Clear cause found + 20+ disciplined paper/small trades |
| **-10R / major drawdown** | Full stop; reset plan | Edge/process revalidated; restart at minimum size |
| **Rule breaks increase** | Reduce size immediately | Rules followed consistently again |

See [Risk of Ruin & Drawdown Recovery](risk-of-ruin.md) for recovery math.

## Where this connects in the book

- [Trading Terms](strategies/terms.md) defines entry, target, stop loss, retest, and R:R.
- Every [Trading Strategy](strategies/README.md) follows the same rule: wait for the break, then the retest, then a confirming candle. Never enter on the first break.
- The [Psychology](psychology/README.md) chapter covers FOMO, a common reason traders skip stops and oversize positions.
- Use the [Trading Plan & Journal](trading-plan-journal.md) to plan risk before entry and measure results after.
- [Portfolio Risk & Correlation](portfolio-risk.md) covers what happens when several open positions fail for the same reason.

## Review questions

- What is my maximum loss on this trade?
- Is position size calculated from the stop distance?
- Can I survive ten losses in a row at this risk?
- Is leverage increasing my real risk?

## Notes

- Risk is decided before entry, not during panic.
- A good trade can still lose; a bad risk decision can ruin an account.
- When uncertain, reduce size or do not trade.

---

Next: [Trading Survival & Success Rules](survival-rules.md)
