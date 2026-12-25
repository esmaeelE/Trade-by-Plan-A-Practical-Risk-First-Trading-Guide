# Crypto-Specific Notes

![Crypto extra risks](img/crypto-risks.png)

## Why this matters

Crypto trades 24/7 and can move quickly. The same setup can behave differently because of liquidity, funding, and exchange risk.

This book uses crypto examples, but the concepts apply to other markets too. Crypto adds extra risks you need to plan for.

## Key differences

- **24/7 market:** no opening or closing bell. Moves can happen anytime, including weekends while you sleep.
- **High volatility:** big moves create opportunity and liquidation risk. A normal crypto move can be larger than a typical stock move.
- **Variable liquidity:** majors such as BTC and ETH are usually liquid. Small caps may have wide spreads, slippage, and manipulation risk.
- **Exchange risk:** custody, outages, hacks, withdrawal freezes, and delistings. "Not your keys" can matter.
- **Funding and perp mechanics:** perpetual futures use funding rates and mark-price rules. Holding a perp can cost or pay funding.
- **Costs add up:** trading fees, spread, funding, and slippage can hurt frequent traders.
- **News and sentiment:** social media, listings, regulation, and narratives can move price fast.

## Example: why costs matter

If you make 20 trades and pay fees, spread, and slippage each time, you need extra profit to break even. A strategy that looks good on a chart can fail after costs.

## What to check before a crypto trade

- Is the pair liquid, with a tight spread and enough depth?
- What are the maker/taker fees and funding, if it is a perp?
- Is there major news, a listing, an unlock, or regulatory risk?
- Can you manage the position if price moves overnight or on a weekend?
- Is the exchange stable (no maintenance, withdrawal issue, or abnormal spread)?
- Is the position size still safe if volatility doubles?

## Common crypto event risks

| Event / condition | Why it matters | What to do |
|---|---|---|
| **Funding spikes** | Holding a perp gets expensive or crowded | Check funding before entry and before holding overnight |
| **Token unlock** | New supply can pressure price | Avoid guessing; reduce size or wait for structure |
| **Exchange listing/delisting** | Fast pumps, dumps, or liquidity loss | Do not chase first candle; expect slippage |
| **Network congestion** | Transfers/withdrawals delayed | Do not rely on last-minute transfers |
| **Exchange outage** | Cannot exit or manage risk | Keep size sensible; avoid overexposure to one venue |
| **Weekend thin liquidity** | Stop can slip more than expected | Use smaller size and wider caution |
| **Regulatory/news shock** | Sudden correlated moves | Cut leverage and avoid overtrading |

## Custody and on-chain safety basics

| Wallet/type | Use case | Main risk |
|---|---|---|
| **Exchange (custodial)** | Active trading | Exchange hack/freeze/outage; not your keys |
| **Hot wallet (software)** | Small active on-chain funds | Malware, phishing, bad approvals |
| **Cold wallet (hardware/offline)** | Long-term storage | Losing seed phrase/device, user error |
| **Multi-sig / split custody** | Larger holdings | Setup complexity, recovery planning |

Practical rules:
- **Seed phrase/private key:** write offline, never share, never type into websites/forms, never store in cloud/chat/screenshots.
- **Separate wallets:** use one wallet for active DeFi/trading and another for long-term holdings.
- **Approvals:** avoid unlimited token approvals; review and revoke old approvals regularly.
- **Fake tokens/airdrops:** do not interact with random airdrops/NFTs; they can be approval-drain traps.
- **Verify contracts/URLs:** use official sources; bookmark dApps; check network and contract address before signing.
- **Test small first:** send a small test transaction before moving large funds.
- **Keep gas/fees in mind:** don't trap funds on a chain with no native gas token.

## Safety tips

- Use reputable exchanges and enable security, including 2FA and a withdrawal whitelist.
- Avoid oversized leverage.
- Check funding, fees, and spread before trading.
- Do not leave unnecessary funds on exchanges.
- Have a plan for weekend and overnight volatility. The market never closes.

## DeFi / on-chain execution risks (if you use DEXs)

On-chain trades have extra execution risks beyond chart analysis.

| Risk | What happens | Practical control |
|---|---|---|
| **Slippage / price impact** | You receive worse price in low liquidity pools | Set strict slippage tolerance; use small size |
| **MEV / sandwich attacks** | Bots front-run/back-run your swap | Lower slippage, avoid illiquid pools, use MEV-aware RPC when available |
| **Gas spikes** | Fee jumps; trade becomes too expensive | Check gas before confirming; avoid urgent swaps |
| **Failed transactions** | You pay gas but swap fails | Simulate/check route, slippage, balance, approvals |
| **Approval risk** | Malicious contract drains tokens | Limit approvals; revoke old approvals |
| **Fake tokens / honeypots** | You can buy but cannot sell | Verify contract, liquidity, taxes; test tiny amount |
| **RPC / UI issues** | Wrong state, pending tx, bad route | Verify on explorer; don't spam transactions |

Rules:
- Use limit/quote preview; do not accept huge slippage.
- Trade only liquid pairs with verified contracts.
- Keep a separate "DeFi wallet" with limited funds.
- For large swaps, split size or use better execution venues.

## Scams, hype, and security (important)

- **Fake signals and groups:** "guaranteed profits", screenshots without context, and paid pump groups are common. Never trade because of hype.
- **Phishing:** fake exchange or wallet sites, fake support messages, and fake airdrops. Bookmark official URLs and never share seed phrases or private keys.
- **API key risk:** for bots and tools, use minimum permissions (no withdrawals), set an IP whitelist where possible, and delete unused keys.
- **Withdrawal and custody safety:** enable 2FA, use a withdrawal allowlist, and check addresses carefully. Keep only the funds you need on exchanges.
- **Rug pulls and illiquid tokens:** avoid tokens with thin liquidity, unclear contracts, or concentrated ownership.
- **Social engineering:** urgency ("act now") is a red flag in both scams and bad trades.

If something promises easy money, treat it as risk, not opportunity.

For a fuller account and platform checklist, use the [Broker & Exchange Security Checklist](broker-security.md).

## Quick pre-trade checklist (crypto)

- [ ] Pair is liquid, with a tight spread and enough depth.
- [ ] Fees, funding, and spread are checked.
- [ ] Leverage is low or absent.
- [ ] Stop loss and position size are defined.
- [ ] Major unlock, news, or event risk is not ignored.
- [ ] Exchange and custody risk is considered.

## Review questions

- Is this pair liquid enough?
- What are the funding and fees right now?
- What exchange or custody risk am I taking?

## Notes

- A 24/7 market means you need rules for when *not* to monitor.
- Weekend moves can invalidate your expectations and your stops in illiquid pairs.
- Exchange risk is real: size positions and custody accordingly.
- Do not confuse volatility with opportunity.

---

Next: [Market Types: Spot, Futures, Options, Perpetuals](market-types.md)
