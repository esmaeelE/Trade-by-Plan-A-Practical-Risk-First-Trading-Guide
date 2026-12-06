# Order Types & Execution

![Market order vs limit order diagram](img/market-vs-limit.png)

Good analysis can fail with bad execution. Before trading real money, understand how your orders are filled, what they cost, and when they can slip.

![News spike slippage risk](img/news-spike-slippage.png)

## Common order types

| Order type | What it does | When to use | Watch out for |
|---|---|---|---|
| **Market** | Buys/sells immediately at the best available price | When speed matters more than exact price | Slippage in fast or illiquid markets |
| **Limit** | Buys/sells only at your price or better | When you want price control (entries/targets) | May not fill |
| **Stop (trigger)** | Triggers when price hits a level (often becomes market order) | Stop losses, breakout triggers | Slippage after trigger |
| **Stop-limit** | Triggers at stop price, then places a limit order | When you want limit control after trigger | Can fail to fill in fast moves |
| **Take-profit** | Closes position at a target price | Locking profits by plan | May miss further move (that's okay) |

### Quick notes

- **Maker/taker:** a resting limit order usually adds liquidity (maker); an order that fills immediately usually removes liquidity (taker). Fees can differ.
- **Stop-loss trigger vs fill:** your stop may trigger at one price but fill at a worse price in fast markets.
- **Partial fills:** a limit order can fill partially if there is not enough volume at your price.
- **OCO (One Cancels the Other):** links TP and SL orders; when one executes, the other cancels (platform-specific behavior).

![Trading costs reduce net result](img/trading-costs.png)

## Practical execution rules

- **Know the fee model:** maker/taker, spread, commissions, funding.
- **Avoid market orders in thin liquidity.** Use limits when possible.
- **Plan for slippage.** Especially around news, opens, and low-liquidity pairs.
- **Set stop and target immediately** (or use alerts + strict discipline).
- **Check order size twice.** Wrong size is a common costly mistake.
- **Understand partial fills.** Limit orders may fill partially.

### Slippage example

You click buy at $100 with a market order, but fast price movement fills you at $100.40. That $0.40 difference is slippage. It gets worse with large size, low liquidity, or news spikes.

## Choose the right order

- Need speed in liquid market? **Market** (accept slippage risk).
- Need price control? **Limit** (accept no-fill risk).
- Need automatic protection? **Stop/stop-loss** (accept slippage risk).
- Need controlled post-trigger price? **Stop-limit** (accept no-fill risk).

## Example: breakout + retest plan

- Mark resistance and the planned entry zone.
- Place a **limit** near the retest zone (or wait for manual confirmation).
- Place a **stop loss** at invalidation.
- Place a **take-profit** at the target.
- If price never retests, **no trade**.

> Execution should follow the plan. If you find yourself changing orders emotionally, step back.

See also: [Risk Management](risk-management.md) and [Trading Plan & Journal](trading-plan-journal.md).



## Review questions
- Do I need speed or price control?
- What happens if my stop triggers during volatility?
- Do I understand OCO/trigger behavior on my platform?

## Notes

- Execution is part of risk management.
- A good setup with bad order choice can become a bad trade.
- Test order behavior on demo/paper first (especially stops and OCO).
- During news, expect slippage and wider spreads.

---

Next: [Computer-Aided Trading & Bots](trading-bots.md)
