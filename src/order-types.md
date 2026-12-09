# Order Types & Execution

![Market order vs limit order diagram](img/market-vs-limit.png)

Good analysis can fail through poor execution. Before trading real money, understand how orders fill, what they cost, and when they can slip.

![News spike slippage risk](img/news-spike-slippage.png)

## Common order types

| Order type | What it does | When to use | Watch out for |
|---|---|---|---|
| **Market** | Buys or sells immediately at available prices | When speed matters more than exact price | Slippage in fast or illiquid markets |
| **Limit** | Buys or sells only at your price or better | When you want price control on entries or targets | May not fill |
| **Stop (trigger)** | Triggers when price reaches a level, often becoming a market order | Stop losses and breakout triggers | Slippage after the trigger |
| **Stop-limit** | Triggers at the stop price, then places a limit order | When you want limit control after the trigger | Can fail to fill in fast moves |
| **Take-profit** | Closes the position at a target price | Locking in profit by plan | May miss a further move, which is acceptable |

## Quick notes

- **Maker / taker:** a resting limit order adds liquidity (maker). An order that fills immediately removes liquidity (taker). Fees can differ.
- **Stop trigger versus fill:** a stop may trigger at one price and fill at a worse price in fast markets.
- **Partial fills:** a limit order may fill partially if there is not enough volume at your price.
- **OCO, One Cancels the Other:** links take-profit and stop-loss orders. When one executes, the other cancels, subject to platform behavior.

![Trading costs reduce net result](img/trading-costs.png)

## Practical execution rules

- **Know the fee model:** maker/taker fees, spread, commissions, and funding.
- **Avoid market orders in thin liquidity.** Use limit orders when possible.
- **Plan for slippage** around news, market opens, and low-liquidity pairs.
- **Set the stop and target immediately**, or use alerts with strict discipline.
- **Check order size twice.** Wrong size is a common, costly mistake.
- **Understand partial fills.** A limit order may fill only part of the intended size.

## Slippage example

You buy with a market order at $100, but fast price movement fills you at $100.40. That $0.40 difference is slippage. It grows with larger size, low liquidity, and news spikes.

## Choose the right order

- Need speed in a liquid market? **Market** — accept slippage risk.
- Need price control? **Limit** — accept no-fill risk.
- Need automatic protection? **Stop / stop-loss** — accept slippage risk.
- Need controlled price after the trigger? **Stop-limit** — accept no-fill risk.

## Example: breakout and retest plan

- Mark resistance and the planned entry zone.
- Place a **limit** near the retest zone, or wait for manual confirmation.
- Place a **stop loss** at invalidation.
- Place a **take-profit** at the target.
- If price never retests, there is **no trade**.

> Execution should follow the plan. If you find yourself changing orders emotionally, step back and return to the checklist.

See also: [Risk Management](risk-management.md) and [Trading Plan & Journal](trading-plan-journal.md).

## Review questions

- Do I need speed or price control?
- What happens if my stop triggers during volatility?
- Do I understand OCO and trigger behavior on my platform?

## Notes

- Execution is part of risk management.
- A good setup with bad order choice can become a bad trade.
- Test order behavior on demo or paper first, especially stops and OCO.
- During news, expect slippage and wider spreads.

---

Next: [Computer-Aided Trading & Bots](trading-bots.md)
