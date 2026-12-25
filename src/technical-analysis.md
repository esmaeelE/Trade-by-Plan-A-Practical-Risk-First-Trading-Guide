# Technical Analysis Basics

![Technical analysis workflow diagram](img/ta-workflow.png)

Technical analysis (TA) studies price and volume to support trading decisions. It focuses on what price is doing now, rather than on a company's or project's fundamentals.

## What you'll learn

- How to read market structure: trend, range, and support/resistance.
- How to use candlesticks and patterns as confirmation tools.
- How to combine TA with risk management.
- Where TA helps and where it fails.

## Practical note

TA does not predict the future. It helps you build scenarios: if price breaks and holds, do X; if it fails, do Y. Its value comes from structure and risk control, not from being right about every move.

## Core ideas

- **Price reflects information and behavior.** A chart shows the result of buying and selling.
- **Trends and ranges exist.** Markets often trend or consolidate.
- **History can rhyme.** Levels and patterns repeat because human behavior repeats, but never perfectly.

## Main tools

- **Market structure:** trend, support/resistance, ranges, and breakouts.
- **Candlesticks:** price action and confirmation signals.
- **Chart patterns:** triangles, flags, double tops and bottoms, and more.
- **Indicators, optional:** moving averages, RSI, MACD, and volume. Indicators are derived from price and volume; they are not magic.
- **Multi-timeframe analysis:** use a higher timeframe for context and a lower timeframe for entry.

## Simple TA workflow

1. **Check context.** Trend or range? Where are the key levels?
2. **Mark levels.** Where is price likely to react?
3. **Wait for a setup.** Look for structure that matches your plan.
4. **Confirm.** Wait for a break, a retest, and a confirming candle.
5. **Manage risk.** Set the stop, size, R:R, and exit plan.

## Why technical analysis is useful

Technical analysis turns price into a plan.

- **It works on any liquid market and timeframe.** The same tools apply to crypto, forex, stocks, and indices.
- **It gives structure.** You can define trend, levels, setup, trigger, invalidation, and target.
- **It improves timing.** Fundamentals may tell you *what*, while TA helps with *when* and *where*.
- **It can be enough for short-term trading** when paired with risk management and journaling.

TA is "enough" only when you also have a clear setup, confirmation, a stop, position sizing, and consistent review. Without those, TA becomes chart-watching.

## Strengths

- Helps with timing and trade planning.
- Gives clear invalidation levels — where the idea is wrong.
- Works across markets and timeframes.

## Limits (important)

- TA is **probabilistic**, not predictive.
- Patterns are subjective and can fail.
- Indicators can lag or conflict.
- News and liquidity shocks can override technical levels.
- Good TA without risk management still loses money.

## TA and risk management

Use TA to define:

- **Entry** — where to trade.
- **Invalidation / stop** — when the idea is wrong.
- **Target** — where to take profit.

Then use risk management to decide:

- **Position size**
- **Maximum loss**
- **Whether to take the trade at all**

> Technical analysis helps you structure decisions. Risk management keeps you in the game.

![Build technical analysis from price first](img/ta-price-first.png)

## Common TA building blocks

- **Support and resistance:** areas where price reacted before. Draw zones, not exact single-price lines.
- **Trendlines and channels:** visualize direction and momentum.
- **Candlesticks:** useful for confirmation at key levels.
- **Volume:** confirms the strength or weakness of a move. A high-volume breakout is often more meaningful.
- **Moving averages:** simple trend and bias filters, not entry signals by themselves.
- **Momentum indicators (RSI / MACD):** can show momentum shifts or divergence, but they may lag or remain "overbought" or "oversold" in strong trends.

## Indicator quick guide (optional)

Use indicators as support, not as the main decision.

| Tool | Useful for | Common mistake |
|---|---|---|
| **Moving average (SMA / EMA)** | Trend bias, dynamic support/resistance | Treating every crossover as an entry |
| **RSI** | Momentum and divergence context | Shorting "overbought" blindly in an uptrend |
| **MACD** | Momentum and trend-shift context | Entering late after the signal is obvious |
| **Volume** | Confirming breakouts and fakeouts | Ignoring price context |
| **ATR** | Volatility and stop-distance context | Using the same fixed stop in all conditions |

### When not to use indicators

- **Do not add indicators to fix a missing plan.** If entry, stop, and invalidation are unclear, indicators will add noise.
- **Do not stack similar indicators.** RSI + Stochastic + MACD often say the same thing; that is not confluence.
- **Do not use indicators as standalone signals.** "RSI oversold" is not a buy signal; it needs context and confirmation.
- **Do not ignore market condition.** Trend tools fail in ranges; range/oscillator signals fail in strong trends.
- **Do not change settings after every loss.** That creates curve-fitting and destroys consistency.

### Simple indicator stack (beginner-friendly)

Keep it small:

| Layer | Tool | Question it answers |
|---|---|---|
| **Context** | Price structure + 1 MA (e.g. 50/200 EMA) | Trend or range? With or against bias? |
| **Confirmation** | Volume | Is breakout/retest supported? |
| **Risk** | ATR | Is stop distance realistic for current volatility? |

Rule: if the indicator disagrees with price structure, trust structure and reduce or skip the trade.

### Simple indicator recipes (context only, not signals)

Use these only after structure, level, and risk are defined.

| Recipe | Components | Use | Do not do this |
|---|---|---|---|
| **Trend bias filter** | Market structure + 50 EMA (or 200 EMA) | Trade only in direction of structure and MA slope | Do not buy/sell every MA cross |
| **Breakout quality check** | Key level + volume + ATR | Confirm breakout has participation and room | Do not enter because volume is high alone |
| **Volatility-aware stop** | Structure invalidation + ATR buffer | Avoid stops too tight for normal noise | Do not replace invalidation with ATR only |
| **Range caution** | Horizontal range + RSI/MACD | Spot weakening momentum near range edges | Do not treat overbought/oversold as auto reversal |

> **Warning:** Indicators are derivatives of price/volume. They do not predict. No indicator recipe is a guaranteed entry.

## A practical TA example (step by step)

1. **Higher timeframe (4H or 1D):** price is making higher highs and higher lows above a support zone — bullish context.
2. **Level:** mark resistance at the prior swing high.
3. **Setup:** price breaks above resistance.
4. **No first break:** wait. The first push can be a fakeout.
5. **Retest:** price returns to the broken level.
6. **Confirmation:** a bullish close or rejection wick appears at the retest.
7. **Plan:** enter after confirmation, stop below invalidation, and target the next resistance.
8. **Risk check:** if the stop is too wide for your risk rule, reduce size or skip.

This is the same process used throughout the strategy chapter.

## Confluence (better than one signal)

A setup is stronger when several independent factors agree:

- Higher-timeframe trend supports the idea.
- Price is at a meaningful level, such as support, resistance, or a range edge.
- Structure is clear: break and retest.
- Candle confirmation appears.
- R:R and position size are acceptable.

Confluence does **not** guarantee a win. It only improves decision quality.

![Multi-timeframe analysis diagram](img/mtf.png)

![Lower timeframe noise](img/lower-timeframe-noise.png)

## Timeframe notes

- A higher timeframe gives more context and less noise.
- A lower timeframe gives more detail and more noise.
- Example: use 4H or 1D for trend and levels, and 15m or 1H for entry confirmation.
- Avoid taking a lower-timeframe long directly into strong higher-timeframe resistance.

## Dow Theory (core rules)

Dow Theory is one of the foundations of technical analysis.

1. **The market discounts everything.** Price reflects known information and expectations.
2. **There are three trend types.** Primary (major), secondary (correction), and minor (short-term noise).
3. **Trends have phases.** Accumulation, public participation, and distribution, with a reverse sequence for downtrends.
4. **Related markets should confirm.** In classic Dow Theory, indices should agree. In modern trading, look for confirmation across related markets and timeframes.
5. **Volume should confirm the trend.** Volume tends to expand in the direction of the primary trend.
6. **A trend persists until a clear reversal.** Do not assume a reversal too early; wait for structure to break.

![Dow-style trend phases diagram](img/dow-phases.png)

## "Trend is your friend"

- Trade in the direction of the dominant trend when possible.
- Counter-trend trades need stronger confirmation and tighter risk.
- Wait for pullbacks in a trend, then confirmation — not random middle-of-range entries.
- If the trend is unclear, stand aside or treat the market as a range.

## Wyckoff (notes)

The Wyckoff method studies the relationship between price, volume, and supply and demand.

- **Accumulation:** larger players build positions after a downtrend. A range forms. Look for selling exhaustion, support, a spring, then a markup phase.
- **Distribution:** larger players sell into demand after an uptrend. A range forms. Look for buying exhaustion, resistance, an upthrust, then a markdown phase.
- **Phases A–E:** stop the prior trend, build cause or range, test with a spring or upthrust, develop the trend, then continue.
- **Spring:** a false breakdown below support that quickly reverses, often trapping sellers.
- **Upthrust (UT / UTAD):** a false breakout above resistance that quickly reverses, often trapping buyers.

Wyckoff is advanced, but the key lesson is simple: watch how price behaves around ranges and key levels, and wait for confirmation.

![Liquidity sweep then reversal](img/liquidity-sweep-reversal.png)

## Common TA mistakes

- Adding too many indicators and creating confusion.
- Ignoring context: trend, range, news, and volatility.
- Drawing patterns to force a trade.
- Entering before confirmation.
- Using TA without a stop loss or position sizing.

## Mini exercise

Pick one chart and do this without placing a trade:

- Mark the trend or range on 4H or 1D.
- Mark three key levels.
- Label one valid setup and one failed or fakeout example.
- Write where invalidation and target would be.
- Calculate position size for a hypothetical $1,000 account at 1% risk.

## Quick TA checklist

- What is the trend or range?
- Which levels matter most?
- Is there a valid setup?
- What confirms entry?
- Where is invalidation?
- Are R:R and size acceptable?

See also: [Common Market Sayings](market-sayings.md) for reminders such as "trend is your friend" and "cut losses, let winners run".

## Review questions

- Is the market trending or ranging?
- Where are the key levels?
- What would confirm my idea?
- What would invalidate it?

## Notes

- TA is a decision framework, not a prophecy.
- Levels and scenarios beat predictions.
- Indicators are secondary to structure and risk.
- The best TA is the TA you can execute consistently.

---

Next: [Volume & Liquidity Confirmation](volume-and-liquidity.md)
