# The Practical Trading Guide

A practical mdBook reference for crypto trading, covering market basics, psychology, candlestick patterns, risk management, strategies, and chart patterns.

It began as an educational trading PDF, converted and reformatted into Markdown with [mdBook](https://rust-lang.github.io/mdBook/).

## Contents

- **Introduction** — start here, core rules, reading order
- **Practice tools** — quick start, 30-day plan, 50-trade tracker, playbook, grading rubric, checklists
- **Trading Basics** — market basics, crypto notes, market types (spot/futures/options/perps), order types, bots
- **Technical Analysis Basics** — trend, structure, Dow/Wyckoff, confirmation
- **Risk Management** — stop loss, sizing, R:R, rules, calculator, backtesting, journal
- **Psychology** — FOMO, discipline, common mistakes
- **Candlestick Patterns** — anatomy and bullish/bearish/bilateral patterns
- **Trading Strategies** — 7 setups + walkthroughs/case studies
- **Chart Patterns** — common reversal/continuation/harmonic patterns with diagram + example
- **Appendix** — market figures, cheat sheet, printable cards/sheets, glossary, sayings, sources, image credits

## About this edition

- Original PDF material was converted to Markdown and organized as an mdBook.
- Added or expanded pages: risk management, trading plan and journal, practice tools, case studies, market types, bot notes, glossary, market sayings, and many explanatory diagrams.
- Custom diagram images are reproducible via `python3 scripts/generate_diagrams.py` (see `scripts/README.md`).

## Source / attribution

- **Source material:** educational trading PDF (original title/author not recorded in this repository).
- **Conversion status:** converted to Markdown/mdBook and reorganized for navigation and readability. Some pages were added or expanded, including Risk Management, How to Use This Book, practice tools, case studies, market and bot notes, glossaries, and explanatory diagrams, to make the material more complete and consistent.

### Rights / licensing status (important)

> **Status: rights not cleared for redistribution.** Treat this repository as private/study material unless the original rights holder grants permission.

| Asset / content | Status | Notes |
|---|---|---|
| Original PDF text/content | **Unknown** | Original title, author, and license are not recorded in this workspace. Do not redistribute commercially or publicly until verified. |
| Original/source images (`src/img/pat-*`, `sheet-*`, `strategy-*`, `candle-*`, and similar source-derived images) | **Unknown / verify** | Believed to come from the original source material; redistribution rights unverified. |
| People photos in `src/img/people/` | **Mixed** | Most have Wikimedia Commons file-page links in `src/image-credits.md`; verify the exact license/attribution requirements per file before reuse. `michael-burry.jpg` was provided by the project owner (local source noted) — verify rights before redistribution. |
| Project-created diagrams/text added in this repo | **Unspecified** | Created for this project, but no explicit repository license is declared yet. Add a license before external reuse. |

**Before publishing/sharing:** confirm original PDF permission, confirm image licenses/attribution, add a repository LICENSE, and remove/replace any asset without clear rights. See [`LICENSE.md`](LICENSE.md) for the current rights status.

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

# Basic content checks (same idea as CI): SUMMARY links + local image refs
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
  img/             # Diagrams/examples/sheets
book/              # Generated HTML output (do not hand-edit; regenerate with mdbook build)
```

## Disclaimer

Educational content only. Chart patterns are subjective and examples are cherry-picked. Nothing in this book is financial advice.
