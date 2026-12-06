# Market Types: Spot, Futures, Options, Perpetuals

Different markets let you trade the same asset in different ways. The risk is not the same.

## Spot market

**What it is:** You buy/sell the actual asset (e.g., BTC, ETH, stock).

- You own the asset (if you buy spot).
- Simple: profit if price goes up (and you sell higher).
- No funding rate, no futures expiry.
- Can still lose money if price drops.

**Use when:** long-term holding, simple investing, lower complexity.

## Futures market

**What it is:** A contract to buy/sell an asset at a set price on a future date (or cash-settled).

- Can go long or short.
- Often uses leverage.
- Has expiry/settlement (traditional futures).
- Used for hedging and speculation.

**Use when:** hedging, short-term trading, or expressing directional view with leverage (advanced).

## Perpetual futures (Perps)

**What it is:** Futures contract with **no expiry**. Common in crypto.

- Tracks spot price using **funding rate** payments between longs/shorts.
- Usually highly leveraged.
- Has liquidation risk.

**Use when:** active crypto trading/hedging. Requires strict risk control.

## Options market

**What it is:** Contract giving the right (not obligation) to buy/sell at a strike price before/at expiry.

- **Call:** right to buy.
- **Put:** right to sell.
- You pay a **premium**.
- Can be used for hedging, speculation, or income strategies.

**Use when:** hedging risk, defined-risk trades, volatility strategies (advanced).

## Quick comparison

| Market | Own asset? | Short? | Leverage? | Key risk |
|---|---|---|---|---|
| Spot | Yes | Usually no | Usually no | Price drop |
| Futures | No (contract) | Yes | Often | Leverage/liquidation/expiry |
| Perpetual | No (contract) | Yes | Often | Leverage/liquidation/funding |
| Options | No (contract) | Yes (strategies) | Depends | Premium loss/complexity/volatility |

## Options: simple example

- BTC is $100,000. You buy a **call** option with strike $105,000 for a $1,000 premium.
- If BTC stays below strike by expiry, the option may expire worthless and you lose the premium ($1,000 max for that buyer).
- If BTC rises far above strike, the option can gain value.

This is simplified (real pricing depends on time, volatility, and other factors).

## How to use safely

- Start with **spot** to learn.
- Understand fees: spread, commissions, funding.
- If using perps/futures: low leverage, stop loss, fixed risk %.
- If using options: learn strike, expiry, premium, Greeks before trading.
- Never trade a product you don't understand.

## Beginner recommendation

1. Learn on **spot**.
2. Add **paper trading** for execution practice.
3. Use derivatives only after you can manage risk consistently.
4. If you use perps, treat leverage as a risk multiplier, not a profit shortcut.

## Perpetual futures leverage risks (important)

Perpetual futures can wipe accounts fast when leverage is high.

- **Liquidation:** if price moves against you enough, exchange closes your position.
- **Leverage amplifies losses:** small move can cause big % loss.
- **Funding costs:** holding perp can cost money over time (or pay you, depending on side/rate).
- **Slippage/wicks:** fast moves can fill worse than expected.
- **Fees:** open/close/funding fees reduce edge.
- **Emotional overtrading:** easy access + leverage leads to gambling behavior.

### Simple leverage example

- 10x leverage: ~10% adverse move can wipe most/all margin (before fees).
- 20x leverage: ~5% adverse move can be catastrophic.
- 50x leverage: ~2% adverse move can liquidate.

### Practical safety rules for perps

- Use low leverage (or none while learning).
- Use **isolated margin** when possible.
- Always set a stop loss (سفارش محافظ) and position size from risk.
- Avoid trading during major news if spreads/slippage expand.
- Do not add margin to a losing trade without a pre-planned reason.

**Rule:** if you use perps, use low leverage, fixed small risk, and always define stop loss (سفارش محافظ).



## Review questions
- Do I understand this product's mechanics?
- What is the worst-case loss?
- Am I using the simplest product for my level?

## Notes

- Same chart, different product = different risk.
- Know what you are trading before you trade it.
- Perps/options add mechanics (funding/expiry/Greeks) beyond spot.
- "I know the coin" is not the same as "I know this instrument."

---

Next: [Order Types & Execution](order-types.md)
