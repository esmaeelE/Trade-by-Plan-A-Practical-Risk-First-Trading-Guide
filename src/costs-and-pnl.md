# Costs, Spread, and PnL

You can read the direction correctly and still lose money after costs.

![Costs turn a gross chart result into a smaller net result](img/costs-and-pnl.png)

## Trading costs

| Cost | What it is | Why it matters |
|---|---|---|
| **Spread** | Bid/ask difference | You pay it when you cross the spread |
| **Commission / fee** | Exchange or broker fee | Adds up with frequent trading |
| **Slippage** | Worse fill than expected | Common in fast or illiquid markets |
| **Funding** | Perpetual funding payment | Holding cost or credit over time |
| **Overnight / financing** | CFD holding cost | Can eat swing profits |

## PnL basics

- **Gross PnL:** profit or loss before costs.
- **Net PnL:** profit or loss after fees, spread, funding, and slippage.
- **Unrealized PnL:** open position.
- **Realized PnL:** closed position.

## Simple example

- Buy 1 BTC at $100,000, then sell at $101,000.
- Gross profit: $1,000.
- Fees, slippage, and funding: $30.
- Net profit: $970.

If you trade often, small costs add up quickly.

## Realistic R impact example

- Account: $2,000; risk 0.5% = $10 planned risk (1R).
- Entry: $50,000; stop: $49,500 (distance $500); planned size: 0.02 BTC.
- Target: $51,000 (gross +$20, or +2R before costs).
- Costs (entry and exit fees plus spread/slippage): $4.

| Outcome | Gross | Costs | Net | Net R (approx.) |
|---|---:|---:|---:|---:|
| Target hit | +$20 | -$4 | +$16 | +1.6R |
| Stop hit | -$10 | -$4 | -$14 | -1.4R |

Each cost looks small alone, but together they reduce winners and make losses worse. Include them in the plan.

## Slippage/spread case studies (same setup, different conditions)

Same plan: entry 50,000, stop 49,500, target 51,000, planned risk $10 (1R), size 0.02 BTC.

| Case | Context | Entry fill | Exit fill | Fees/spread/slippage | Net result | Net R |
|---|---|---:|---:|---:|---:|---:|
| **A: Liquid/calm** | Tight spread, no news | 50,000 | 51,000 (target) | $4 | +$16 | +1.6R |
| **B: Thin market** | Wide spread, small book | 50,020 | 50,980 | $9 | +$10.20 | +1.02R |
| **C: News spike** | Stop slippage + spread | 50,000 | 49,450 (stop slipped) | $7 | -$18 | -1.8R |
| **D: Chased entry** | Late market order | 50,120 | 49,500 (same stop) | $6 | -$18.40 | -1.84R |

**Lessons:** same idea, different net outcome. Execution quality and conditions are part of edge.

## Break-even thinking

Before entering, ask:

- Is the expected move larger than the costs?
- Is the spread normal right now?
- Is there news that could cause slippage?

## Practical tips

- Avoid overtrading.
- Use limit orders when price control matters.
- Check funding before holding perp positions.
- Track net results in your journal, not gross wins.

## Review questions

- What is my net result after costs?
- Does this setup still work after fees and slippage?
- Am I overtrading?

## Notes

- Track net PnL, not gross PnL.
- Frequent trading multiplies fee impact.
- Good backtests must include costs.
- If your edge is small, costs can erase it.

---

Next: [Leverage and Margin Basics](leverage-and-margin.md)
