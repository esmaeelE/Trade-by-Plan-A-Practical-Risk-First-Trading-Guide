# Order Book, Liquidity, and Spread

Understanding liquidity helps you avoid bad fills. Good analysis can still fail if execution is poor.

## Order book basics

The order book shows resting orders:

- **Bids (buyers):** prices people want to buy at.
- **Asks (sellers):** prices people want to sell at.
- **Best bid / best ask:** highest bid and lowest ask (top of book).
- **Depth:** how much size is available at each price level.

The gap between best bid and best ask is the **spread**.

## Spread

**Spread = ask - bid**

- Tight spread: usually liquid market, lower entry/exit cost.
- Wide spread: higher cost and often low liquidity or stressed conditions.

Example:
- Bid: 100.00
- Ask: 100.10
- Spread: 0.10 (you pay this indirectly when crossing the spread)

## Liquidity

Liquidity means how much can be traded without moving price much.

- **High liquidity:** easier entries/exits, less slippage, more reliable stops/fills.
- **Low liquidity:** slippage, spikes, fake moves, manipulation risk.

Liquidity can change by time (session open/close), asset, and news events.

## Slippage and market impact

If your market order is larger than available size at the best price, it fills across worse prices.

Example (simplified):
- You market-buy 5 BTC.
- Ask has 1 BTC at 100,000, 2 BTC at 100,020, 2 BTC at 100,050.
- Your average fill is worse than 100,000.

This is why market orders are risky in thin markets.

## When liquidity gets dangerous

- Around major news releases.
- During low-volume hours/weekends (especially some crypto pairs).
- In small-cap/low-volume tokens.
- During panic moves (spreads widen, depth disappears).

## Practical rules

- Check spread before trading.
- Prefer limit orders when price control matters.
- Avoid market orders in illiquid pairs.
- Reduce size in thin markets.
- Expect worse slippage during news/volatility spikes.
- Do not assume your stop will fill at the exact price in fast markets.

## Quick checklist

- [ ] Spread is normal for this market
- [ ] Order book has enough depth for my size
- [ ] No major news shock right now
- [ ] Order type matches urgency (market vs limit)
- [ ] Slippage/cost included in plan



## Review questions
- Is spread tight or wide right now?
- Is there enough depth for my size?
- Should I use limit instead of market?

## Notes

- Liquidity changes; check it before entry, not after.
- Wide spread = immediate cost.
- Thin books make stop/market orders dangerous.
- When in doubt, reduce size or use limit orders.

---

Next: [Costs, Spread, and PnL](costs-and-pnl.md)
