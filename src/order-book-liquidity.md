# Order Book, Liquidity, and Spread

Understanding liquidity helps you avoid poor fills. Good analysis can still fail when execution is weak.

## Order book basics

The order book lists resting buy and sell orders:

- **Bids, buyers:** prices where people want to buy.
- **Asks, sellers:** prices where people want to sell.
- **Best bid / best ask:** the highest bid and lowest ask, also called the top of book.
- **Depth:** how much size is available at each price level.

The gap between the best bid and best ask is the **spread**.

![Order book ladder showing bids, asks, and the spread between them](img/order-book-liquidity.png)

## Spread

**Spread = ask − bid**

- A tight spread usually means a liquid market and lower entry and exit costs.
- A wide spread means higher costs and often signals low liquidity or stress.

Example:

- Bid: 100.00
- Ask: 100.10
- Spread: 0.10, paid indirectly when you cross the spread.

## Liquidity

Liquidity is how much you can trade without moving price much.

- **High liquidity:** easier entries and exits, less slippage, more reliable stops and fills.
- **Low liquidity:** slippage, spikes, false moves, and manipulation risk.

Liquidity changes with the trading session, the asset, and news events.

## Slippage and market impact

A market order larger than the size available at the best price fills across progressively worse prices.

Simplified example:

- You market-buy 5 BTC.
- The ask shows 1 BTC at 100,000, 2 BTC at 100,020, and 2 BTC at 100,050.
- Your average fill is worse than 100,000.

This is why market orders are risky in thin markets.

## When liquidity gets dangerous

- Around major news releases.
- During low-volume hours or weekends, especially for some crypto pairs.
- In small-cap or low-volume tokens.
- During panic moves, when spreads widen and depth disappears.

## Practical rules

- Check the spread before trading.
- Prefer limit orders when price control matters.
- Avoid market orders in illiquid pairs.
- Reduce size in thin markets.
- Expect worse slippage during news and volatility spikes.
- Do not assume a stop will fill at the exact level in fast markets.

## Quick checklist

- [ ] Spread is normal for this market.
- [ ] Order book has enough depth for my size.
- [ ] No major news shock right now.
- [ ] Order type matches urgency: market or limit.
- [ ] Slippage and costs are included in the plan.

## Review questions

- Is the spread tight or wide right now?
- Is there enough depth for my size?
- Should I use a limit order instead of a market order?

## Notes

- Liquidity changes; check it before entry, not after.
- A wide spread is an immediate cost.
- Thin books make stop and market orders dangerous.
- When in doubt, reduce size or use a limit order.

---

Next: [Costs, Spread, and PnL](costs-and-pnl.md)
