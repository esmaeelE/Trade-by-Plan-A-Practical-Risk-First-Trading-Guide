# Broker & Exchange Security Checklist

Market risk is not the only risk. A platform outage, phishing attempt, or API key with too many permissions can cost money even when your trade idea is correct.

Use this checklist before funding an account, connecting a bot, or leaving capital on a platform.

## Choosing a platform

- [ ] Regulated or licensed where applicable; registration verified
- [ ] Reputation and incident history reviewed
- [ ] Clear fee schedule (trading, withdrawal, funding, overnight)
- [ ] Withdrawal limits and processing times understood
- [ ] Status page and maintenance notices available
- [ ] Supported products match what you understand (spot / perps / options)
- [ ] Customer support and dispute process reviewed

## Account security

- [ ] Unique strong password (password manager recommended)
- [ ] 2FA enabled (TOTP or hardware key preferred over SMS)
- [ ] Anti-phishing code enabled if offered
- [ ] Login alerts enabled
- [ ] Device and session list reviewed
- [ ] Recovery codes stored offline
- [ ] No shared account credentials

## Withdrawal safety

- [ ] Withdrawal address allowlist / whitelist enabled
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
- [ ] Keys rotated periodically and revoked when unused
- [ ] Keys stored securely (never in chat, screenshots, or public repos)
- [ ] Kill switch and max-loss limits configured
- [ ] Bot has a manual emergency stop

See also: [Computer-Aided Trading & Bots](trading-bots.md).

## Phishing and social engineering

- [ ] Official URL bookmarked; links from DMs and ads avoided
- [ ] Seed phrase and private keys never shared or entered into websites
- [ ] Support impersonators ignored (support does not ask for passwords or codes)
- [ ] Airdrops, contracts, and links verified from multiple sources
- [ ] “Guaranteed signal/bot” offers rejected
- [ ] Urgency treated as a red flag

See also: [Crypto Scams, Hype, and Security](crypto-notes.md#scams-hype-and-security-important).

## Operational rules

- [ ] Know platform maintenance windows
- [ ] Avoid trading high-impact news on an untested platform
- [ ] Keep records of orders, fills, and fees
- [ ] Have a backup plan if the platform is unavailable
- [ ] Avoid keeping all capital on one venue

## If compromise is suspected

1. Stop trading and close risky positions if possible.
2. Revoke API keys and change passwords.
3. Move remaining funds to a safe address or wallet.
4. Review login and withdrawal history.
5. Document the incident and the lesson.

## Review questions

- Do I trust this venue with the amount of capital I keep there?
- Are withdrawal permissions disabled for every API key?
- Have I tested a small withdrawal?
- Do I know what to do if the platform goes offline?

## Notes

- Security is part of risk management.
- Convenience is not the same as safety.
- Re-check settings after platform updates.

---

Next: [Trading Basics](trading-basics.md)
