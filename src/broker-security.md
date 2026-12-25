# Broker & Exchange Security Checklist

![Account security: defense in depth](img/security-layers.png)

Protect the account as well as the trade. A platform outage, phishing attempt, or API key with excessive permissions can cost money even when your trade idea is correct.

Use this checklist before funding an account, connecting a bot, or leaving capital on a platform. Treat it as a gate: fund nothing until every line that applies to you is checked.

> **Rule:** No legitimate support agent, admin, or influencer will ever ask for your password, 2FA code, seed phrase, or private key. Anyone who asks is an attacker.

## Choosing a platform

- [ ] Regulated or licensed where applicable; registration verified on the regulator's own register
- [ ] Reputation and incident history reviewed, including hacks, outages, and withdrawal freezes
- [ ] Fee schedule is clear: trading, withdrawal, funding, overnight
- [ ] Withdrawal limits and processing times understood before depositing
- [ ] Status page and maintenance notices available and monitored
- [ ] Supported products match what you understand: spot, perps, options
- [ ] Customer support and dispute process reviewed
- [ ] Company details, license number, and jurisdiction are published
- [ ] Insolvency history, legal disputes, and past security incidents checked

### Platform red flags

| Red flag | What it usually means |
|---|---|
| Guaranteed returns or "risk-free" yield | Capital is at risk regardless of the promise |
| Deposit countdowns and urgency | Time pressure stops you from verifying |
| No company details or license number | There may be no one to hold accountable |
| Withdrawals delayed with no explanation | Liquidity or solvency problem |
| Support reachable only through DMs | Impersonation and social engineering |
| A familiar site at a different domain | Phishing page built to steal credentials |

## Account security

- [ ] Unique strong password; password manager recommended
- [ ] 2FA enabled; TOTP or hardware key preferred over SMS
- [ ] Anti-phishing code enabled if offered
- [ ] Login alerts enabled
- [ ] Device and session list reviewed; unknown sessions ended
- [ ] Recovery codes stored offline, away from email and cloud notes
- [ ] No shared account credentials
- [ ] Account email is dedicated, with its own strong password and 2FA
- [ ] Phone number protected with a carrier PIN against SIM swap
- [ ] Withdrawal changes require re-authentication, such as 2FA plus email confirmation

## Device and network safety

The strongest password is useless if the device is compromised.

- [ ] Operating system and browser kept updated; protection software active
- [ ] No trading on shared or public computers
- [ ] Public Wi-Fi avoided for logins; use mobile data or a trusted network
- [ ] Copied addresses checked character by character; clipboard malware swaps them
- [ ] Screen sharing and remote-control tools closed while logged in
- [ ] Browser extensions kept to a minimum; unknown wallet extensions removed
- [ ] Platform and wallet sites opened from bookmarks, never from links
- [ ] Password manager locked when not in use

## Wallet and self-custody safety

- [ ] Seed phrase written offline; never photographed, typed, or saved in cloud notes
- [ ] Seed phrase stored in two separate safe physical locations
- [ ] Hardware wallet for long-term funds; hot wallet only for active trading
- [ ] Test transfer sent before any large move
- [ ] Token approvals reviewed and revoked when a tool is no longer used
- [ ] Unlimited approvals avoided; read what a signature allows
- [ ] Receiving address verified character by character before sending

## Withdrawal safety

- [ ] Withdrawal address allowlist enabled
- [ ] Small test withdrawal completed and confirmed
- [ ] Withdrawal limits reviewed
- [ ] Withdrawal address verified character by character
- [ ] No unnecessary balances left on the exchange
- [ ] Deposit and withdrawal history tracked in your journal

## API keys and bots

- [ ] Key created with **minimum permissions**
- [ ] Withdrawal permission **disabled**
- [ ] IP allowlist set if supported
- [ ] Separate keys per tool or bot
- [ ] Key label records which tool it belongs to
- [ ] Keys rotated periodically and revoked when unused
- [ ] Keys stored securely, never in chat, screenshots, or public repos
- [ ] Kill switch and max-loss limits configured
- [ ] Bot has a manual emergency stop

See [Computer-Aided Trading & Bots](trading-bots.md).

## Connected apps and token approvals

- [ ] Connected wallets and authorized apps reviewed as a list
- [ ] Unused connections disconnected
- [ ] Token allowances revoked for assets you no longer hold
- [ ] API or sign-in grants reviewed for tools you stopped using
- [ ] Bot accounts kept separate from the main account
- [ ] Browser session logged out on devices you no longer use

## Phishing and social engineering

- [ ] Official URL bookmarked; links from DMs and ads avoided
- [ ] Seed phrase and private keys never shared or entered into websites
- [ ] Support impersonators ignored; support does not ask for passwords or codes
- [ ] Airdrops, contracts, and links verified from multiple sources
- [ ] “Guaranteed signal” or “guaranteed bot” offers rejected
- [ ] Urgency treated as a red flag
- [ ] Lookalike domains checked character by character before login

### Common scam patterns

| Pattern | How it works | Your defense |
|---|---|---|
| Phishing site | A copy of the real login page at a similar address | Bookmark the real URL and type it yourself |
| Fake support | An "admin" messages you after your public post | Support never asks for credentials |
| Giveaway or airdrop | Send coins first to receive more back | Nothing is free; never send first |
| Clipboard malware | The address you copy is swapped for the attacker's | Verify every address character by character |
| Fake investment platform | A long relationship builds trust, then funds move to a fake venue | Only deposit to venues you verified yourself |
| Impersonation | A known figure or brand promises returns | Confirm through official channels only |

See [Crypto Scams, Hype, and Security](crypto-notes.md#scams-hype-and-security-important).

## Custody and counterparty risk

Every platform holds your funds until you withdraw them. That makes the platform a counterparty, whatever the interface looks like.

- [ ] Only working capital sits on the venue; the rest is in your own custody
- [ ] Yield or "earn" products understood: the platform is lending or staking your funds
- [ ] Exposure spread across venues; no single venue holds everything
- [ ] Withdrawal tested on a schedule, not only before a crisis
- [ ] Events that freeze withdrawals, such as maintenance, legal action, or insolvency, known in advance

> **Note:** An exchange balance is a claim on the platform, not cash in your wallet. Platforms have failed while their dashboards still looked healthy.

## Platform outage and execution safety

- [ ] Status page monitored during volatile sessions
- [ ] Known maintenance windows avoided for important trades
- [ ] Backup venue or data source identified in advance
- [ ] Order status confirmed after every send; no blind retries
- [ ] Duplicate orders canceled immediately
- [ ] Leverage and position size re-checked before sending in a fast market
- [ ] Emergency plan written: close, hedge, or hold, with the trigger that decides

## Operational rules

- [ ] Know platform maintenance windows
- [ ] Avoid high-impact news on an untested platform
- [ ] Keep records of orders, fills, fees, and statements
- [ ] Export account statements monthly for records and taxes
- [ ] Have a backup plan if the platform is unavailable
- [ ] Avoid keeping all capital on one venue

## Security review schedule

| When | What to check |
|---|---|
| Every session | Login alerts, device list, withdrawal address |
| Weekly | Open orders, connected apps, bot permissions |
| Monthly | Active API keys, withdrawal history, statements |
| Quarterly | Passwords, 2FA devices, recovery codes, token allowances |
| After any change | Platform update, new device, or new tool: re-verify settings |

## If compromise is suspected

1. Stop trading and close or hedge risky positions if possible.
2. Revoke API keys and change passwords from a clean device.
3. Enable or reset 2FA, then move remaining funds to a safe address or wallet.
4. Review login, device, and withdrawal history.
5. Report it to platform support through the official channel.
6. Document the incident, the timeline, and the lesson.

## Stop immediately if

- Someone asks for a password, a 2FA code, or a seed phrase.
- A link arrives with a countdown or an urgent warning.
- A withdrawal is blocked with no explanation.
- Returns are presented as fixed or guaranteed.
- A stranger moves the conversation to a private channel.
- The site you opened looks right but the domain has one character changed.

## Review questions

- Do I trust this venue with the amount of capital I keep there?
- Are withdrawal permissions disabled for every API key?
- Have I tested a small withdrawal recently?
- Do I know what to do if the platform goes offline?
- Could I recover my account if I lost my phone today?
- What are my first five actions after a suspected compromise?

## Notes

- Security is part of risk management.
- Convenience is not the same as safety.
- Re-check settings after every platform update.
- Test the recovery path before you need it.
- Rotate credentials after any device is lost, shared, or infected.
- The weakest link is usually the person, not the software.

---

Next: [Broker & Exchange Selection Scorecard](broker-selection.md)
