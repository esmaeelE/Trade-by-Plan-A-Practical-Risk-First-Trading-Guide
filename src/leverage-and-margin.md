# Leverage and Margin Basics

Leverage lets you control a larger position with less capital. It also increases risk.

![Leverage risk](img/leverage-risk.png)

## Key terms

| Term | Meaning |
|---|---|
| **Margin** | Collateral you put up to open/maintain a leveraged position. |
| **Leverage** | Multiplier of exposure (e.g., 5x, 10x). |
| **Liquidation** | Forced position close when losses approach margin limits. |
| **Isolated margin** | Only assigned margin is at risk for that position (platform-specific). |
| **Cross margin** | Shared account margin supports positions (can increase account-wide risk). |
| **Maintenance margin** | Minimum margin required to keep position open. |

## Example: same idea, different leverage

Account margin used: $100.

| Leverage | Position size | 1% adverse move | Impact on $100 margin |
|---:|---:|---:|---:|
| 1x | $100 | -$1 | -1% |
| 5x | $500 | -$5 | -5% |
| 10x | $1,000 | -$10 | -10% |
| 20x | $2,000 | -$20 | -20% |

The market move is the same; account impact is not.

## Liquidation is not the same as your stop

- A **stop loss** is your planned exit.
- **Liquidation** is the exchange/platform's forced exit.
- Your stop should be hit long before liquidation in a properly sized trade.

If liquidation is close to entry, your position is too big.

## Why beginners get hurt

- Too much leverage.
- No stop loss.
- Oversized position.
- Holding through news/volatility.
- Adding margin to losing trades without a plan.

## Safer rules

- Start with no leverage / spot.
- If using leverage, keep it low.
- Risk fixed % per trade based on stop loss (not based on max leverage).
- Use isolated margin where possible.
- Know liquidation price before entry.
- Never trade without stop/invalidation awareness.

## Quick checklist

- [ ] Do I understand this product?
- [ ] Is leverage low?
- [ ] Is stop loss set at invalidation?
- [ ] Is position size based on risk %, not leverage?
- [ ] Do I know liquidation price?
- [ ] Can I survive a normal volatility spike?



## Review questions
- What is my liquidation price?
- Is my stop hit before liquidation?
- Am I sizing by risk, not leverage?

## Notes

- Leverage is a tool, not an edge.
- If you can't explain liquidation price, don't use leverage.
- Lower leverage gives your stop room to work.
- Survive first, optimize later.

---

Next: [Crypto-Specific Notes](crypto-notes.md)
