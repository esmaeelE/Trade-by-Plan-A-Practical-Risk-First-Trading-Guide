# Risk Calculator Worksheet

Use this before every trade.

## Inputs

- Account size: $______
- Risk per trade: ____%
- Entry price: ______
- Stop loss: ______
- Fee / spread estimate: ______
- Slippage estimate: ______

## Calculations

1. **Risk amount** = Account × Risk %
2. **Stop distance** = |Entry − Stop|
3. **Gross position size** = Risk amount / Stop distance
4. **Cost buffer** = Fees + Slippage estimate
5. **Adjusted risk** = Risk amount − Cost buffer, or reduce the size instead

## Example

- Account: $2,000.
- Risk: 0.5% = $10.
- Entry: 50,000.
- Stop: 49,800.
- Stop distance: 200.
- Gross size: $10 / 200 = 0.05 units.
- Fees and slippage: $1.50.
- Final step: reduce size slightly, or accept about $11.50 total risk.

## Rule

If you cannot calculate the size quickly and clearly, do not take the trade.

## Net-risk reminder

Your real loss is usually larger than the stop distance alone. Include fees, spread, and slippage. A planned -1R loss can become about -1.2R to -1.5R in real execution. See the examples in [Costs, Spread, and PnL](costs-and-pnl.md).

## Quick scenarios

| Account | Risk % | Risk $ | Stop distance | Size |
|---:|---:|---:|---:|---:|
| $500 | 1% | $5 | $10 | 0.5 units |
| $2,000 | 0.5% | $10 | $25 | 0.4 units |
| $10,000 | 0.25% | $25 | $50 | 0.5 units |

## Review questions

- Is my risk amount fixed and clear?
- Did I include a fee and slippage buffer?
- Is this trade worth taking after costs?

## Notes

- A smaller account means smaller dollar risk. Do not compensate with huge leverage.
- If spread or slippage is large, reduce size further.
- Recalculate whenever the stop distance changes.
- Use the same risk rule on wins and losses.

---

Next: [Backtesting Basics](backtesting-basics.md)
