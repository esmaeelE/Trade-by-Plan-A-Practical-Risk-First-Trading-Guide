# Trade by Plan: A Practical Risk-First Trading Guide

An mdBook reference for learning to trade. It covers crypto market basics, psychology, candlesticks, risk management, strategies, and chart patterns.

It began as an educational trading PDF and grew into a working study guide with practice tools, checklists, journal templates, and expanded explanations.

## Contents

- **Introduction** — start here, core rules, reading order
- **Practice tools** — getting started, 30-day plan, 50-trade tracker, playbook, session card, confluence checklist, grading rubric, checklists
- **Trading Basics** — market basics, sessions, liquidity, costs, leverage, crypto notes, market/order types, bots, security/venue selection
- **Technical Analysis Basics** — trend, structure, Dow/Wyckoff, confirmation, volume/liquidity
- **Risk Management** — stops, sizing, R:R, ruin/drawdown, event risk, calculator, backtesting, statistics, journal, reviews, metrics
- **Psychology** — FOMO, discipline, common mistakes
- **Candlestick Patterns** — anatomy and bullish, bearish, and bilateral patterns
- **Trading Strategies** — 7 setups, walkthroughs, and case studies
- **Chart Patterns** — reversal, continuation, and harmonic patterns with diagrams
- **Appendix** — figures, cheat sheet, printable cards, glossary, sayings, sources, credits

## About this edition

- The original PDF was converted to Markdown and organized with mdBook.
- Added or expanded material includes risk management, trading plans, practice tools, case studies, market and bot notes, glossaries, and explanatory diagrams.
- Custom diagram images can be regenerated with `python3 scripts/generate_diagrams.py` (see `scripts/README.md`).

## Source / attribution

- **Source material:** educational trading PDF; original title and author are not recorded in this repository.
- **Conversion status:** reorganized for navigation and readability. Some pages were added or expanded to make the material more complete and consistent.

### Rights / licensing status (important)

> **Status: rights not cleared for redistribution.** Treat this repository as private study material unless the original rights holder grants permission.

| Asset / content | Status | Notes |
|---|---|---|
| Original PDF text/content | **Unknown** | Original title, author, and license are not recorded in this workspace. Do not publish or redistribute until rights are verified. |
| Original/source images (`src/img/pat-*`, `sheet-*`, `strategy-*`, `candle-*`, and similar source-derived images) | **Unknown / verify** | Believed to come from the original source material; redistribution rights unverified. |
| People photos in `src/img/people/` | **Mixed** | Most have Wikimedia Commons file-page links in `src/image-credits.md`. Three web photos and the Michael Burry photo have unverified rights; see the same file. |
| Project-created diagrams/text added in this repo | **Unspecified** | Created for this project, but no explicit repository license is declared yet. Add a license before external reuse. |

**Before publishing or sharing:** confirm original PDF permission, confirm image licenses and attribution, add a repository license file, and remove or replace any asset without clear rights. See [`LICENSE.md`](LICENSE.md) for the current status.

## Build / view

Prerequisite: install [mdBook](https://rust-lang.github.io/mdBook/guide/installation.html).

```sh
# Serve locally with live reload
mdbook serve --open

# Build static site (output goes to book/)
mdbook build
```

## Maintainer checks

```sh
# Regenerate custom diagrams (does not replace original/source images)
python3 scripts/generate_all_custom.py

# Basic content checks: SUMMARY links + local image refs
python3 - <<'PY'
from pathlib import Path
import re, sys
root = Path('src')
summary = (root/'SUMMARY.md').read_text()
links = [line.split('](',1)[1].split(')',1)[0] for line in summary.splitlines() if '](' in line and line.lstrip().startswith(('-', '['))]
missing = [p for p in links if not p.startswith('http') and not (root/p).exists()]
imgs_missing = []
for md in root.rglob('*.md'):
    for m in re.finditer(r'!\[[^\]]*\]\(([^)]+)\)', md.read_text(errors='ignore')):
        p = m.group(1).split()[0].strip()
        if p.startswith(('http','data:')): continue
        if not (md.parent/p).exists(): imgs_missing.append(f'{md}: {p}')
print('missing summary:', missing)
print('missing images:', len(imgs_missing))
sys.exit(1 if missing or imgs_missing else 0)
PY
```

## Project layout

```text
book.toml          # mdBook config
src/               # Markdown source (edit this)
  SUMMARY.md       # Book navigation
  img/             # Diagrams, examples, and sheets
book/              # Generated HTML output (do not hand-edit; regenerate with mdbook build)
```

## Disclaimer

Educational content only. Chart patterns are subjective, and examples are curated. Nothing in this book is financial advice.
