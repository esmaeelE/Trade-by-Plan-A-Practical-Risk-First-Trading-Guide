# Risk Calculator Worksheet

Use this before every trade.

## Inputs

- Account size: $______
- Risk per trade (%): ____%
- Entry price: ______
- Stop loss: ______
- Fees/spread estimate: ______
- Slippage estimate: ______

## Calculations

1. **Risk amount** = Account × Risk %
2. **Stop distance** = |Entry - Stop|
3. **Gross position size** = Risk amount / Stop distance
4. **Cost buffer** = Fees + Slippage estimate
5. **Adjusted risk** = Risk amount - Cost buffer (or reduce size)

## Example

- Account: $2,000
- Risk: 0.5% = $10
- Entry: 50,000
- Stop: 49,800
- Stop distance: 200
- Gross size: $10 / 200 = 0.05 units
- Fees/slippage: $1.50
- Final: reduce size slightly or accept ~$11.50 total risk

## Rule

If you can't calculate size quickly and clearly, don't take the trade.

## Net-risk reminder

Your real loss is usually bigger than stop distance alone: include fees, spread, and slippage. A planned `-1R` loss can become about `-1.2R` to `-1.5R` in real execution. Use the [Costs, Spread, and PnL](costs-and-pnl.md) example when planning.


## Quick scenarios

| Account | Risk % | Risk $ | Stop distance | Size |
|---:|---:|---:|---:|---:|
| $500 | 1% | $5 | $10 | 0.5 units |
| $2,000 | 0.5% | $10 | $25 | 0.4 units |
| $10,000 | 0.25% | $25 | $50 | 0.5 units |


## Review questions
- Is my risk amount fixed and clear?
- Did I include fee/slippage buffer?
- Is this trade worth taking after costs?

## Notes

- Smaller account = smaller dollar risk. Do not compensate with huge leverage.
- If spread/slippage is large, reduce size further.
- Recalculate when stop distance changes.
- Use same risk rule for wins and losses.
---

Next: [Backtesting Basics](backtesting-basics.md)
