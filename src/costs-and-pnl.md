# Costs, Spread, and PnL

A trade can be directionally right and still lose money after costs.

## Trading costs

| Cost | What it is | Why it matters |
|---|---|---|
| **Spread** | Bid/ask difference | You start slightly negative |
| **Commission/fee** | Exchange/broker fee | Adds up with frequent trades |
| **Slippage** | Worse fill than expected | Common in fast/illiquid markets |
| **Funding** | Perp funding payments | Holding cost/credit over time |
| **Overnight/financing** | CFD holding cost | Eats swing profits |

## PnL basics

- **Gross PnL:** profit/loss before costs.
- **Net PnL:** after fees, spread, funding, slippage.
- **Unrealized PnL:** open position.
- **Realized PnL:** closed position.

## Simple example

- Buy 1 BTC at $100,000, sell at $101,000.
- Gross profit: $1,000.
- Fees/slippage/funding: $30.
- Net profit: $970.

If you trade often, small costs become big.

## Realistic R impact example

- Account: $2,000, risk 0.5% = $10 planned risk (1R).
- Entry: $50,000, stop: $49,500 (distance $500), planned size: 0.02 BTC.
- Target: $51,000 (gross +$20 = +2R before costs).
- Costs (entry+exit fees + spread/slippage): $4.

| Outcome | Gross | Costs | Net | Net R (approx.) |
|---|---:|---:|---:|---:|
| Target hit | +$20 | -$4 | +$16 | +1.6R |
| Stop hit | -$10 | -$4 | -$14 | -1.4R |

Small costs do not look scary alone, but they reduce winners and make losers worse. Include them in your plan.

## Break-even thinking

Before entering, ask:
- Is the expected move larger than costs?
- Is spread normal right now?
- Is there news that can cause slippage?

## Practical tips

- Avoid overtrading.
- Use limit orders when appropriate.
- Check funding before holding perps.
- Track net results in your journal, not just gross wins.



## Review questions
- What is my net result after costs?
- Does this setup still work after fees/slippage?
- Am I overtrading?

## Notes

- Track net PnL, not gross PnL.
- High-frequency trading multiplies fee impact.
- Good backtests must include costs.
- If your edge is small, costs can erase it.

---

Next: [Leverage and Margin Basics](leverage-and-margin.md)
