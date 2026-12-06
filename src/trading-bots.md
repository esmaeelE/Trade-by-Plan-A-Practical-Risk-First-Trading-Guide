# Computer-Aided Trading & Bots

![Bot workflow with safety](img/bot-workflow.png)

## Why this matters

Computers can improve speed, consistency, and research. But automation does not remove risk — a bad strategy automated is just faster loss.

## Computer-aided trading (before full automation)

Use tools to support your process:

- **Charting & alerts:** mark levels and get notified instead of staring at charts.
- **Screeners:** filter markets for setups/volatility.
- **Journals/spreadsheets:** track R, expectancy, drawdown, mistakes.
- **Risk calculators:** position size, max loss, leverage impact.
- **Backtesting tools:** test rules on historical data.

This is often the best first step before building a bot.

## Trading bots

A trading bot is software that executes trades automatically based on rules.

### What bots are good at
- Consistent execution (no hesitation)
- Speed and 24/7 monitoring
- Running repetitive rules across many pairs
- Removing some emotional decisions

### What bots are bad at
- Handling unexpected news/events
- Adapting to regime changes without redesign
- Avoiding bad logic/bugs
- Fixing a strategy with no edge

## Main risks

- **No edge:** automation of a losing idea.
- **Overfitting:** looks great in backtest, fails live.
- **Technical failures:** API errors, downtime, bad orders, duplicate trades.
- **Market risks:** slippage, spread, funding, liquidity gaps.
- **Leverage risk:** liquidation can happen quickly, especially in perps.
- **Security risk:** leaked API keys or excessive permissions.
- **Scam risk:** fake “profitable bots”, copied strategies, or malicious software asking for keys/withdrawal access.

## Safe bot workflow

1. **Define manual rules** (entry, exit, risk) so the bot has clear logic.
2. **Backtest** with realistic costs (fees, spread, slippage, funding).
3. **Paper trade / forward test** in real time to see if behavior matches expectations.
4. **Start with very small size** (smaller than you think).
5. **Monitor performance and system health** (logs, errors, missed orders).
6. **Use a kill switch and strict limits** (max loss, max position, max drawdown).

### Backtest vs forward test

- **Backtest:** test rules on historical data. Fast, but can be misleading (overfitting, missing slippage).
- **Forward/paper test:** run rules on live market data without real money (or very small money). Slower, but more realistic.

## Bot safety checklist

- [ ] Strategy has manual rules first
- [ ] Backtest + forward/paper test done
- [ ] Max risk per trade set
- [ ] Max daily loss / kill switch set
- [ ] Max drawdown stop set
- [ ] Position size limits set
- [ ] API keys have minimum permissions (no withdrawal)
- [ ] Fees, spread, slippage included in tests
- [ ] Logging/alerts enabled
- [ ] Manual emergency stop available

> A bot only automates your edge. If there is no edge, it automates losses.


## When NOT to use a bot

- You cannot explain the strategy in simple rules.
- You have no backtest/forward-test data.
- You do not understand API permissions or failure modes.
- You are using leverage to "make it work."
- You cannot monitor it.

## Bot logs to keep

- Signal time and reason
- Order type and requested price
- Fill price/slippage
- Fees/funding
- Error/retry events
- Daily PnL and drawdown


## Review questions
- Can I explain the rules manually?
- What is the kill switch?
- Have I tested with realistic costs?

## Notes

- Automation amplifies discipline *and* mistakes.
- Start with alerts and semi-automation before full execution bots.
- A manual strategy with good risk control is better than a bad bot.
---

Next: [How to Use This Book](how-to-use.md)
