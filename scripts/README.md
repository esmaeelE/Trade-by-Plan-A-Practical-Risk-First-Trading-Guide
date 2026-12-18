# Scripts / Assets

This folder tracks scripts used to generate custom diagram images in `src/img/`.

## Regenerate all custom diagrams

```bash
python3 scripts/generate_diagrams.py
```

What this covers:
- All custom top-level educational diagrams in `src/img/` (118 images) — i.e. files that are **not** original book/source images (`pat-*`, `sheet-*`, `strategy-*`, `candle-*`) and not `src/img/people/*` photos/cards.
- Key diagrams have hand-tuned specs: cover, roadmap, risk/reward, breakout-retest, support/resistance, stop/invalidation, and workflow, loop, and routine diagrams.
- Remaining custom diagrams are generated via category templates (chart/flow/card) so every custom image is reproducible.

What this does NOT regenerate:
- Original PDF/book chart and sheet images (`pat-*`, `sheet-*`, `strategy-*`, `candle-*`).
- People photos/cards in `src/img/people/` (third-party/user-provided assets; see `src/image-credits.md`).

## Notes
- Requires Python 3 + `matplotlib`.
- Generated files are written to `src/img/`.
- If you add a new custom diagram, add a specific function/spec in `generate_diagrams.py` for best quality; otherwise the generic generator will still produce a reproducible placeholder-style diagram based on filename.
