# Trade Management & Exit Rules

Entries get the attention. Management decides the result. Two traders can take the same entry and finish with far different outcomes because one followed written exit rules and the other reacted to the screen.

![Trade lifecycle: plan, entry, manage, exit, journal](img/trade-lifecycle.png)

This page is the **post-entry decision process**. Every rule here is written *before* the trade is opened, then applied mechanically while it is open. Nothing on this page is decided in the moment.

## Why this matters

- A good entry with bad management still loses. A managed trade can turn a planned -1R into a smaller loss or a bigger winner.
- Reacting to price is what produces widened stops, panic exits, and greedy targets.
- Management is the part of the trade you control after the entry. Grade it separately from the result.

## Before entry: write the management plan

Fill this in with the trade plan. If a field is blank, the trade is not ready.

| Field | Question | Example |
|---|---|---|
| **Stop** | Where is the idea invalid? | Below the retest low |
| **Target** | Where do I take full profit? | Measured move, 2.5R |
| **Partial rule** | Do I take part off, and where? | Half at 1R, rest to target |
| **Breakeven rule** | When may the stop move to entry? | Only after a close beyond the first opposing level |
| **Trailing rule** | How does the stop follow price? | Behind each new swing point |
| **Time stop** | How long may it stall? | 12 candles with no progress |
| **News rule** | What happens before scheduled news? | Reduce to half size, hold the stop |

## The non-negotiables

- **The stop stays where the plan put it.** Widening a stop is an automatic C grade, whatever the outcome.
- **Every exit has a reason.** Target, invalidation, structure change, time stop, news rule, or plan exit.
- **Manage structure, not P/L.** If the dollar number drives your decisions, the position is too large for your risk tolerance.
- **One rule per decision.** Never invent a new exit rule mid-trade.

## Management checkpoints

Stop and think at each of these moments. Between them, leave the trade alone.

1. **At entry** — set stop and target immediately. Use an OCO or bracket order when the platform offers it.
2. **At the first milestone** — for example +1R. Apply the written partial or breakeven rule, if there is one.
3. **After structure changes** — price closed beyond your invalidation level? Exit or tighten toward the trade.
4. **Before scheduled news** — apply the news rule you wrote down.
5. **At the time stop** — no progress within the planned window? Exit and reassess.

## Stop loss rules

- Place the stop at logical invalidation **before** entry, sized so the position fits the fixed risk rule.
- **Never widen it.** A wider stop converts a small planned loss into an unplanned one, and the position size no longer matches the risk.
- **Tightening is allowed only toward the trade.** Move it to lock in protection, never away from the loss.
- If price gaps through the stop, exit at the market and record the slippage in net R. Do not wait and hope.
- Re-evaluating a stop after entry is a new decision, not part of the plan. Assume it is wrong.

## Partial profits

- Take partials only when the plan says so. Deciding mid-trade is how winners get cut early.
- Two models worth choosing between:

| Model | How it works | Trade-off |
|---|---|---|
| **Fixed milestone** | Take a set portion at a set R, such as half at 1R | Locks in gains; caps the winner |
| **Structure-based** | Take a set portion at the next opposing level | Follows the chart; requires reading the level |

- Partials raise the win rate and lower the average win. Pick one model, keep it for the whole sample, so results stay comparable.
- Record the partial in the journal. A partial fill is still an exit decision with a grade.

## Breakeven

- Move to breakeven **only when structure supports it**, not because price touched +0.5R.
- Moving to breakeven too early stops out of winners that were never invalid. The market making noise is not the idea failing.
- A workable rule: move to entry only after price closes beyond the first opposing level in your favor.
- Breakeven is a stop change. Log it, and check that it follows the written rule.

## Trailing stops

| Style | How it works | Trade-off |
|---|---|---|
| **Structure-based** | Trail behind each new swing point | Fewer premature exits; gives back more open profit |
| **Fixed R** | Trail at a set distance from the best price | Mechanical and simple; exits earlier in fast trends |

- Choose one method before the trade and do not switch it mid-trade.
- Trailing only applies after the stop has moved to breakeven or beyond, never while risk is still full.

## Time stop

- If the setup does not progress within the planned window, exit. Stagnation ties up capital that belongs in an A+ setup.
- Set the window before entry: a number of candles, bars, or sessions.
- A time stop is a rule-based exit, not a loss of patience. Journal it as `time_stop`, separate from a loss.

## News and volatility

- Before scheduled news, apply the written rule: hold with size, reduce, or stand aside.
- If the spread widens beyond the plan, do not add. Consider exiting if the stop can no longer be honored.
- **Never widen a stop to survive news.** Either the position fits the risk rule or it does not.
- After news, re-check structure before any re-entry. The old plan may no longer apply.

## Scaling rules

- **Never add to a losing position.** Averaging down turns one planned risk into two unplanned ones.
- Adding to a winner is allowed only when the plan allows it and the new entry is itself A+.
- Treat each add as a new trade: new stop, new size, new grade, new journal row.

## Partials and scaling math

Example: Entry 100, stop 95 (risk 5), size 2 units, total risk $10 (1R = $10).

| Plan | Exit | Result |
|---|---|---:|
| Half at 1R (105) | +5 × 1 unit = $5 | +0.5R |
| Move stop to breakeven | Remaining 1 unit risk ~0R | - |
| Runner closed at 2R (110) | +10 × 1 unit = $10 | +1.0R |
| **Total** |  | **+1.5R** |

If runner stopped at breakeven: total = +0.5R (still positive).

### Partial impact

- Partials can increase win rate and smooth equity.
- They usually reduce average win compared to full runner.
- Track expectancy with your partial rules; do not mix rules randomly.

### If scaling in (advanced, rare)

- Only if planned before trade and original thesis is still valid.
- Total risk of all adds must stay within max risk limit.
- Example: initial risk 0.5R, add only if new stop keeps total <= 1R. Never "average down".

## Record the exit reason

Pick one for every close. It makes the review meaningful.

| Exit reason | Meaning |
|---|---|
| `target` | Full profit target reached |
| `stop` | Invalidation hit, planned loss |
| `structure` | Market structure changed against the idea |
| `time_stop` | No progress within the planned window |
| `news` | News or volatility rule triggered |
| `manual` | Deliberate plan exit before a level |
| `error` | Execution mistake; tag it as a mistake |

## Common management mistakes

| Mistake | Fix |
|---|---|
| Widening the stop | Stop fixed at invalidation; widening is a C grade |
| Moving to breakeven too early | Only after structure confirms, never on a price touch |
| Panic exit on noise | Exit only on a written trigger |
| Raising the target out of greed | Target written before entry; change it only on a new plan |
| Averaging down | Adds only into winners, by plan |
| Managing while watching P/L | Manage by structure; size so dollar swings do not matter |
| Re-entering right after an exit | Treat re-entry as a fresh A+ setup, or do nothing |
| No record of the decision | Log every checkpoint, including the ones where you did nothing |

## Worked example

- Entry: 100. Stop: 95. Distance: 5. Risk: $10, so size is 2 units. Target: 112 (2.4R).
- Price moves to 105 (+1R). The plan says take half at 1R. Sell 1 unit; stop moves to breakeven at 100 by rule.
- Price stalls for 14 candles. The time stop is 12. Exit at 101.
- Result: 1 unit at +1R, 1 unit at +0.2R, average +0.6R. Exit reason: `time_stop`.
- Grade: management followed the plan. The score is A, even though the full target was never reached.

## Review questions

- Did I write the management rules before entry?
- What exactly triggers a stop move, a partial, or an exit?
- What is my time stop for this setup?
- Am I managing the structure or the dollar number?

## Notes

- Management rules are written in calm and followed in heat.
- A rule you will not follow under pressure is not a rule. Simplify it.
- Log the decision, not only the result. The [Trade Review Rubric](trade-review-rubric.md) scores management separately.
- Small position size is what makes disciplined management possible.

---

Next: [Portfolio Risk & Correlation](portfolio-risk.md)
