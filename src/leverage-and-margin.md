# Leverage and Margin Basics

Leverage lets you control a larger position with less capital. It also amplifies risk.

![Leverage risk](img/leverage-risk.png)

## Key terms

| Term | Meaning |
|---|---|
| **Margin** | Collateral required to open and maintain a leveraged position. |
| **Leverage** | A multiplier of exposure, such as 5x or 10x. |
| **Liquidation** | A forced close when losses reduce margin below the required level. |
| **Isolated margin** | Only the margin assigned to that position is at risk (platform-specific). |
| **Cross margin** | Shared account margin supports positions; one loss can affect the whole account. |
| **Maintenance margin** | The minimum margin required to keep a position open. |

## Example: same move, different leverage

Account margin used: $100.

| Leverage | Position size | 1% adverse move | Impact on $100 margin |
|---:|---:|---:|---:|
| 1x | $100 | -$1 | -1% |
| 5x | $500 | -$5 | -5% |
| 10x | $1,000 | -$10 | -10% |
| 20x | $2,000 | -$20 | -20% |

The market move is the same. The account impact is not.

Leverage does not make a setup better. It only changes position size and how close liquidation is to entry.

## Liquidation is not the same as your stop

- A **stop loss** is your planned exit.
- **Liquidation** is the exchange's forced exit.
- A properly sized trade should hit your stop well before liquidation.

If liquidation is close to entry, the position is too big.

## Why beginners get hurt

- Too much leverage.
- No stop loss.
- Oversized positions.
- Holding through news or volatile moves.
- Adding margin to a losing trade without a plan.

## Safer rules

- Start with no leverage, or use spot only.
- If using leverage, keep it low.
- Risk a fixed percentage per trade based on the stop loss — not on the maximum leverage available.
- Use isolated margin where possible.
- Know the liquidation price before entry.
- Never trade without a stop or clear invalidation.

## Quick checklist

- [ ] Do I understand this product?
- [ ] Is leverage low?
- [ ] Is the stop loss set at invalidation?
- [ ] Is position size based on risk %, not leverage?
- [ ] Do I know the liquidation price?
- [ ] Can I survive a normal volatility spike?

## Review questions

- What is my liquidation price?
- Is my stop hit before liquidation?
- Am I sizing by risk, not leverage?

## Notes

- Leverage is a tool, not an edge.
- If you cannot explain liquidation price, do not use leverage.
- Lower leverage gives your stop room to work.
- Survive first, optimize later.

---

Next: [Crypto-Specific Notes](crypto-notes.md)
