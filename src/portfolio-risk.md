# Portfolio Risk & Correlation

![Three correlated positions become one risk](img/correlated-risk.png)

One trade carries one risk. A book of trades can carry the same risk five times over. This page covers what happens when several open positions fail for the same reason.

> **Rule:** Count risk by the reason a trade can fail, not by the ticker symbol.

## Why one trade is not one risk

A trader opens three positions: BTC long, ETH long, SOL long. Each risks 0.5%. The journal shows three tickers, so the book looks diversified.

Then BTC drops. All three stops hit at once. The account loses 1.5%, which is three planned losses from one decision.

Those were three tickets, but one trade.

## Correlation in practice

Positions correlate when they depend on the same thing:

| Type | Example | What they share |
|---|---|---|
| Same direction | Two longs on one index | One trend |
| Same underlying | BTC long plus an altcoin long | BTC's move |
| Same sector | Two exchange tokens, two mining stocks | One sector cycle |
| Same catalyst | Two positions ahead of one CPI print | One event |
| Same quote currency | Several USDT pairs during a dollar move | One counterparty risk |
| Same liquidity | Positions in thin altcoins | One whale or withdrawal move |

The test: **would these positions be right together and wrong together?** If yes, count them as one.

## Portfolio heat

**Heat** is the total you lose if every open stop is hit at the same time.

Heat = the sum of risk across open positions.

With 0.5% risk per trade:

| Open positions | Heat |
|---:|---:|
| 1 | 0.5% |
| 3 | 1.5% |
| 6 | 3.0% |
| 10 | 5.0% |

On a $10,000 account, three positions at 0.5% put $150 at risk from a single market move.

## Worked example

- Account: $10,000. Risk per trade: 0.5% = $50.
- BTC long, stop 2% away: size = $50 / 0.02 = **$2,500**.
- ETH long, stop 3% away: size = $50 / 0.03 = **$1,667**.
- SOL long, stop 4% away: size = $50 / 0.04 = **$1,250**.

| Measure | Value |
|---|---|
| Heat (all stops hit) | $150, or 1.5% |
| Total notional | $5,417, or 54% of equity |
| Causes | One: a crypto-wide drop |

Heat is modest, notional is large. Both numbers matter: heat decides the bad night, notional decides the liquidation risk.

## Count by group, not by ticker

Tag every open position with its group, then count positions and heat per group. A group cap is what stops "diversification by ticker".

| Group | Positions | Heat | My cap |
|---|---:|---:|---|
| Crypto longs | 3 | 1.5% | ____ |
| Equities long | 1 | 0.5% | ____ |
| Forex USD short | 2 | 1.0% | ____ |
| **Total** | **6** | **3.0%** | ____ |

## The check before entry

Answer these four before sending any order:

1. Does this add a **new** risk, or repeat one I already hold?
2. What is my heat after this order?
3. Is that group already at its cap?
4. If every stop were hit tonight, what do I lose?

If the answer to question 2 or 4 exceeds your cap, there is no trade.

## Caps worth writing down

| Cap | What it limits | Example |
|---|---|---|
| **Max heat** | All stops hit at once | 2% of account |
| **Max per group** | One shared cause | 1% per group |
| **Max correlated positions** | Repeated tickets | 3 |
| **Max total exposure** | Notional against equity | 100% of equity |
| **Max leverage** | Distance to liquidation | 2x |

These belong in the playbook beside **Max correlated positions**. See [Getting Started](getting-started.md#4-my-risk-rules).

## Where correlation hides

- **Altcoins:** thirty altcoins become one position when BTC moves.
- **Index funds:** several funds tracking one index are one bet.
- **Gold, USD, and majors:** one dollar move drives several pairs the same way.
- **Sector stocks:** two "unrelated" stocks in one sector share one cycle.
- **Stablecoin pairs:** several USDT pairs share one venue and one redemption risk.

Diversification counts only when the reasons to fail are different.

## Leverage and heat

- Heat is measured from **planned risk**, not from notional.
- Leverage does not raise heat when size is set from the stop.
- Leverage does raise **liquidation risk**: a correlated group can be liquidated before any stop is reached.
- Keep leverage low enough that a group move cannot outpace your stops.

## Journal fields

Add these to every open position:

- Heat at entry: ____%
- Group tag: __________
- Positions already in that group: ____
- Cap respected? Yes / No

Carry the heat check into the [Monthly Review Template](monthly-review.md) and the [Trading Plan & Journal](trading-plan-journal.md).

## Common mistakes

| Mistake | Fix |
|---|---|
| Counting tickers instead of causes | Tag groups; count heat per group |
| Averaging into a correlated group | One group, one decision |
| Raising risk on a "sure" setup | Same fixed risk on every trade |
| Ignoring total notional | Cap exposure against equity |
| Adding while three positions are open | Check heat before every order |
| Leverage across a whole group | Size so liquidation cannot beat the stops |

## Review questions

- What is my heat right now?
- How many open positions share one cause?
- What is my per-group cap?
- Would a single BTC move stop out most of my book?
- What do I lose if every stop is hit tonight?

## Notes

- Diversification means different reasons to fail, not different tickers.
- Heat is the number that decides whether you survive a bad night.
- Correlation rises in a crisis: everything moves together when it matters most.
- A small book of unrelated risks beats a large book of one repeated risk.

---

Next: [Psychology](psychology/README.md)
