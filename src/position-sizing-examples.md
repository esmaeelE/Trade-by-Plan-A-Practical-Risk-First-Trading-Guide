# Position Sizing Examples

![Risk-based position sizing diagram](img/risk-based-sizing.png)

Position size should come from risk, not from emotion.

## Formula

- **Risk amount** = Account × Risk %
- **Stop distance** = |Entry - Stop|
- **Position size** = Risk amount / Stop distance

## Example 1: Spot trade

- Account: $1,000
- Risk: 1% = $10
- Entry: $100
- Stop: $95
- Stop distance: $5
- Position size: $10 / $5 = **2 units**
- Position value: 2 × $100 = $200

If stop is hit: loss ≈ $10 (1%).  
Fees/slippage can make loss slightly larger.

## Example 2: CFD / leveraged trade

- Account: $1,000
- Risk: 1% = $10
- Entry: 2,000
- Stop: 1,990
- Stop distance: 10 points
- Position size: $10 / 10 = **$1 per point**

If stop is hit: loss ≈ $10 before fees/spread.

### Leverage warning

Leverage may let you open a bigger position, but **risk must stay the same**.  
Higher leverage does not mean higher allowed risk.

## Include costs

- Spread/commission: subtract from expected edge.
- Slippage: assume worse fill in fast markets.
- Funding/overnight: matters for swing/held CFD or perp positions.

## Common mistakes

- Choosing size first, then placing stop “somewhere”.
- Using same position size on every trade even when stop distance changes.
- Ignoring leverage/liquidation distance on derivatives.
- Forgetting that fees and slippage make real risk slightly bigger.

> Always calculate size before entry. Stop distance changes the size.


## Example 3: Wider stop = smaller size

- Account: $1,000
- Risk: 1% = $10
- Entry: $100
- Stop: $90 (distance $10)
- Position size: $10 / $10 = **1 unit**

Same risk, wider stop, smaller position.

## Example 4: Leverage does not change risk rule

- Account: $1,000
- Risk: 1% = $10
- Entry: 50,000
- Stop: 49,500 (distance 500)

Position size is still based on $10 / 500. Leverage only affects whether the platform allows the position/margin; it does **not** justify bigger risk.

## When to skip

- Stop is so wide that position size becomes too small to be worth fees.
- Stop is so tight it sits in normal noise.
- You need "bigger size" to feel excited (emotional reason).


## Review questions
- Did I calculate size from stop distance?
- Is real risk within my % limit after costs?
- Did I round down?

## Notes

- Calculate size before clicking buy/sell.
- Round down size when in doubt.
- Include fees/slippage in real risk.
- If you hit max daily loss, stop trading.
---

Next: [Risk Calculator Worksheet](risk-calculator.md)
