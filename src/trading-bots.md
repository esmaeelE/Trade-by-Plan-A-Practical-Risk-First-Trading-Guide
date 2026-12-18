# Computer-Aided Trading & Bots

![Bot workflow with safety](img/bot-workflow.png)

## Why this matters

Computers can improve speed, consistency, and research, but automation does not remove risk. Automating a losing strategy only makes it a faster loss.

## Computer-aided trading before full automation

Use tools to support, not replace, your process:

- **Charting and alerts:** mark levels and get notified instead of staring at charts.
- **Screeners:** filter markets for setups and volatility. Use them to build a list, then grade it by hand; see [Watchlist & Scanning Routine](watchlist-scanning.md).
- **Journals and spreadsheets:** track R, expectancy, drawdown, and mistakes.
- **Risk calculators:** calculate position size, maximum loss, and leverage impact.
- **Backtesting tools:** test rules on historical data.

This is often the best first step before building a bot.

## Trading bots

A trading bot is software that executes trades automatically from a set of rules.

### What bots are good at

- Consistent execution without hesitation.
- Speed and round-the-clock monitoring.
- Applying repetitive rules across many pairs.
- Removing some emotional decisions.

### What bots are bad at

- Handling unexpected news and events.
- Adapting to regime changes without a redesign.
- Preventing bad logic and bugs.
- Fixing a strategy that has no edge.

## Main risks

- **No edge:** automating a losing idea.
- **Overfitting:** a backtest looks great, but live results fail.
- **Technical failures:** API errors, downtime, bad orders, and duplicate trades.
- **Market risks:** slippage, spread, funding, and liquidity gaps.
- **Leverage risk:** liquidation can happen quickly, especially with perps.
- **Security risk:** leaked API keys or excessive permissions.
- **Scam risk:** fake "profitable bots", copied strategies, or malicious software asking for keys and withdrawal access.

## Safe bot workflow

1. **Define manual rules** for entry, exit, and risk so the bot has clear logic.
2. **Backtest** with realistic costs, including fees, spread, slippage, and funding.
3. **Paper trade or forward test** in real time to see whether behavior matches expectations.
4. **Start smaller than feels necessary.**
5. **Monitor performance and system health**, including logs, errors, and missed orders.
6. **Use a kill switch and strict limits**, including max loss, max position, and max drawdown.

### Backtest vs. forward test

- **Backtest:** test rules on historical data. Fast, but can mislead through overfitting or missing slippage.
- **Forward / paper test:** run rules on live data without real money, or with a small amount. Slower, but more realistic.

## Bot safety checklist

- [ ] The strategy has manual rules first.
- [ ] Backtest and forward/paper test are done.
- [ ] Maximum risk per trade is set.
- [ ] Daily loss limit and kill switch are set.
- [ ] Maximum drawdown stop is set.
- [ ] Position-size limits are set.
- [ ] API keys have minimum permissions, with no withdrawal access.
- [ ] Fees, spread, and slippage are included in tests.
- [ ] Logging and alerts are enabled.
- [ ] A manual emergency stop is available.

For account and API security details, use the [Broker & Exchange Security Checklist](broker-security.md).

> A bot only automates your edge. If there is no edge, it automates losses.

## When not to use a bot

- You cannot explain the strategy in simple rules.
- You have no backtest or forward-test data.
- You do not understand API permissions or failure modes.
- You are using leverage to "make it work".
- You cannot monitor the bot.

## Bot logs to keep

- Signal time and reason.
- Order type and requested price.
- Fill price and slippage.
- Fees and funding.
- Error and retry events.
- Daily PnL and drawdown.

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
