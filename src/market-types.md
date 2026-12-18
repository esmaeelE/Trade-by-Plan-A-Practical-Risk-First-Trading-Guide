# Market Types: Spot, Futures, Options, Perpetuals

The same asset can be traded through different products, and each product carries different risks.

![Spot, perpetuals, futures, and options compared at a glance](img/market-types.png)

## Spot market

**What it is:** you buy or sell the actual asset, such as BTC, ETH, or a stock.

- You own the asset when you buy spot.
- The basic trade profits when price rises and you sell higher.
- There is no funding rate or futures expiry.
- You can still lose money if price falls.

**Use when:** long-term holding, simple investing, lower complexity.

## Futures market

**What it is:** a contract to buy or sell an asset at a set price on a future date, often cash-settled.

- You can take a long or short position.
- Leverage is common.
- Traditional futures have an expiry and settlement.
- Traders use futures for hedging and speculation.

**Use when:** hedging, short-term trading, or expressing a directional view with leverage. This is advanced.

## Perpetual futures (perps)

**What it is:** a futures contract with **no expiry**, common in crypto.

- A **funding rate** between long and short positions keeps price close to spot.
- Leverage is often high.
- Liquidation is a real risk.

**Use when:** active crypto trading or hedging. Requires strict risk control.

## Options market

**What it is:** a contract that gives the right, not the obligation, to buy or sell at a strike price before or at expiry.

- **Call:** the right to buy.
- **Put:** the right to sell.
- You pay a **premium**.
- Options can be used for hedging, speculation, or income strategies.

**Use when:** hedging risk, defined-risk trades, or volatility strategies. This is advanced.

## Quick comparison

| Market | Own asset? | Short? | Leverage? | Key risk |
|---|---|---|---|---|
| Spot | Yes | Usually no | Usually no | Price drop |
| Futures | No, contract | Yes | Often | Leverage, liquidation, expiry |
| Perpetual | No, contract | Yes | Often | Leverage, liquidation, funding |
| Options | No, contract | Yes, via strategies | Depends | Premium loss, complexity, volatility |

## Options: a simple example

- BTC is $100,000. You buy a **call** option with a $105,000 strike for a $1,000 premium.
- If BTC stays below the strike by expiry, the option may expire worthless and you lose the premium ($1,000 maximum for that buyer).
- If BTC rises far above the strike, the option can gain value.

This is simplified. Real pricing depends on time, volatility, and other factors.

## How to use safely

- Start with **spot** while you learn.
- Understand fees: spread, commissions, and funding.
- For perps or futures: use low leverage, a stop loss, and fixed risk percentage.
- For options: learn strike, expiry, premium, and the Greeks before trading.
- Never trade a product you do not understand.

## Beginner recommendation

1. Learn on **spot**.
2. Add **paper trading** for execution practice.
3. Use derivatives only after you can manage risk consistently.
4. If you use perps, treat leverage as a risk multiplier, not a profit shortcut.

## Perpetual futures leverage risks (important)

Perpetual futures can wipe out accounts quickly when leverage is high.

- **Liquidation:** if price moves against you far enough, the exchange closes your position.
- **Amplified losses:** a small price move can create a large account loss.
- **Funding costs:** holding a perp can cost money or pay you, depending on side and rate.
- **Slippage and wicks:** fast moves can fill worse than expected.
- **Fees:** opening, closing, and funding fees reduce edge.
- **Emotional overtrading:** easy access plus leverage can turn trading into gambling.

### Simple leverage example

- 10x leverage: about a 10% adverse move can wipe out most or all margin, before fees.
- 20x leverage: about a 5% adverse move can be catastrophic.
- 50x leverage: about a 2% adverse move can liquidate.

### Practical safety rules for perps

- Use low leverage, or none while learning.
- Use **isolated margin** where possible.
- Always set a stop loss (سفارش محافظ) and size from risk.
- Avoid trading during major news when spreads and slippage expand.
- Do not add margin to a losing trade without a pre-planned reason.

**Rule:** if you use perps, keep leverage low, risk a fixed small amount, and always define your stop loss (سفارش محافظ).

## Review questions

- Do I understand this product's mechanics?
- What is the worst-case loss?
- Am I using the simplest product for my level?

## Notes

- The same chart with a different product carries different risk.
- Know what you are trading before you trade it.
- Perps and options add mechanics such as funding, expiry, and the Greeks.
- "I know the coin" is not the same as "I know this instrument."

---

Next: [Order Types & Execution](order-types.md)
