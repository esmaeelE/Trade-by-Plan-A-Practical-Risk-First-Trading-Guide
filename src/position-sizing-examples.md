# Position Sizing Examples

![Risk-based position sizing diagram](img/risk-based-sizing.png)

Position size should come from risk, not from emotion.

## Formula

- **Risk amount** = Account × Risk %
- **Stop distance** = |Entry − Stop|
- **Position size** = Risk amount / Stop distance

## Example 1: spot trade

- Account: $1,000.
- Risk: 1% = $10.
- Entry: $100.
- Stop: $95.
- Stop distance: $5.
- Position size: $10 / $5 = **2 units**.
- Position value: 2 × $100 = $200.

If the stop is hit, the loss is about $10, or 1%. Fees and slippage can make it slightly larger.

## Example 2: CFD or leveraged trade

- Account: $1,000.
- Risk: 1% = $10.
- Entry: 2,000.
- Stop: 1,990.
- Stop distance: 10 points.
- Position size: $10 / 10 = **$1 per point**.

If the stop is hit, the loss is about $10 before fees and spread.

### Leverage warning

Leverage may let you open a bigger position, but **risk must stay the same**. Higher leverage does not mean higher allowed risk.

## Include costs

- **Spread and commission:** subtract from the expected edge.
- **Slippage:** assume a worse fill in fast markets.
- **Funding or overnight cost:** matters for swing trades in CFDs or perps.

## Common mistakes

- Choosing the size first, then placing the stop "somewhere."
- Using the same size on every trade, even when the stop distance changes.
- Ignoring the liquidation distance on derivatives.
- Forgetting that fees and slippage make real risk slightly larger.

> Always calculate size before entry. The stop distance determines the size.

## Example 3: wider stop means smaller size

- Account: $1,000.
- Risk: 1% = $10.
- Entry: $100.
- Stop: $90, a distance of $10.
- Position size: $10 / $10 = **1 unit**.

Same risk, wider stop, smaller position.

## Example 4: leverage does not change the risk rule

- Account: $1,000.
- Risk: 1% = $10.
- Entry: 50,000.
- Stop: 49,500, a distance of 500.

Position size is still based on $10 / 500. Leverage only affects whether the platform allows the position and margin. It does **not** justify bigger risk.

## When to skip

- The stop is so wide that the position is too small to justify fees.
- The stop is so tight that it sits inside normal noise.
- You want a bigger size because it feels exciting.

## Review questions

- Did I calculate size from the stop distance?
- Is real risk within my percentage limit after costs?
- Did I round down?

## Notes

- Calculate size before clicking buy or sell.
- Round down when in doubt.
- Include fees and slippage in real risk.
- If the daily loss limit is hit, stop trading.

---

Next: [Risk Calculator Worksheet](risk-calculator.md)
