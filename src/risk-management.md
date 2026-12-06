# Risk Management

The patterns and setups in this book show *where* a trade might work. Risk management decides whether a bad trade hurts a little or a lot. The original material does not cover this; this page fills that gap.

![Capital protection](img/capital-protection.png)

## Why this chapter matters

- You can be right about direction and still lose money with bad sizing.
- A small edge becomes useless with large losses.
- Risk management turns trading from gambling into a controlled process.

## The goal

Not to avoid losses completely (impossible), but to keep losses small, survivable, and consistent.

> **Not financial advice.** These are common risk-control rules. Use them to define your own plan before risking real money.

![Risk reward example: 1R risk vs 2R reward](img/risk-reward.png)

## Core rules

![Position sizing from risk example](img/position-sizing.png)

- **Risk a fixed fraction per trade.** Many traders risk a small, fixed percentage of their account on a single trade (for example 0.5%–1%). The point is survivability: a string of losses should not wipe out the account.
- **Size the position from the stop.** Position size should be calculated from your entry, stop loss, and chosen risk amount — not guessed. If the stop is wider, the position must be smaller.
- **Always define the stop loss before entry.** Every setup in this book marks a stop. The stop is the price where the idea is invalid; decide it before you click buy/sell.
- **Use risk/reward (R:R) deliberately.** R:R compares potential loss (entry to stop) to potential gain (entry to target). A 1:2 R:R means risking 1 to aim for 2. A good R:R does not guarantee profit, but it means winners can outweigh losers.
- **Limit leverage.** Leverage multiplies both gains and losses. High leverage can liquidate a position on a small move against you. If you use leverage at all, size it so the *full stop-loss loss* is still within your normal risk limit.
- **Cap total exposure.** Avoid having too many correlated trades open at once (for example several crypto longs that all fail if Bitcoin drops).
- **Plan the trade, then trade the plan.** Write down entry, stop, target, and invalidation before entering. Do not move the stop farther away to "give it room."

### Simple example (why sizing matters)

- Account: $1,000
- Risk per trade: 1% = $10
- Entry: $100
- Stop: $95 (distance = $5)
- Position size: $10 / $5 = **2 units**

If stop is hit, you lose about $10 (1R), not $100. If the stop were wider ($90, distance $10), size would be 1 unit. Same dollar risk, different size.

### R-multiple (R)

Think in **R** (risk units):
- Lose planned amount = **-1R**
- Win twice planned risk = **+2R**
- Breakeven = **0R**

This helps you judge performance by process, not by dollars alone.

## Common failure modes

- **Moving stop farther away** after entry ("give it room") — turns a small planned loss into a large one.
- **Oversizing after wins/losses** — revenge or overconfidence breaks risk consistency.
- **Correlated exposure** — multiple positions that fail for the same reason (e.g., several crypto longs).
- **Ignoring costs/liquidity** — spread, slippage, fees, or funding can ruin marginal setups.
- **Trading during major news/illiquidity** — invalidation becomes unreliable.

## A simple pre-trade checklist

| Item | Your answer |
|---|---|
| Setup | Which strategy/pattern? |
| Entry | Where do I enter, and what confirms it? |
| Stop loss | Where is the idea invalid? |
| Target(s) | Where do I take profit? |
| Risk amount | How much of the account am I risking? |
| Position size | Size that matches the stop and risk amount |
| R:R | Is the reward worth the risk? |
| Leverage | None / low — and sized to the same risk |

## Where this connects in the book

- The [Trading Terms](strategies/terms.md) page defines target, entry, stop loss, retest, and ratio.
- Every [Trading Strategy](strategies/README.md) in this book follows the same confirmation rule: wait for the break, then the retest, then a confirming candle — and never enter on the first break.
- The [Psychology](psychology/README.md) chapter covers FOMO, which is a common reason traders skip stops and oversize positions.
- Use the [Trading Plan & Journal](trading-plan-journal.md) template to plan risk before entry and measure results after.



## Review questions

- What is my max loss on this trade?
- Is position size calculated from stop distance?
- Can I survive 10 losses in a row at this risk?
- Is leverage increasing my real risk?

## Notes
- Risk is decided before entry, not during panic.
- A good trade can still lose; a bad risk decision can ruin an account.
- When uncertain, reduce size or do not trade.

---

Next: [Trading Survival & Success Rules](survival-rules.md)
