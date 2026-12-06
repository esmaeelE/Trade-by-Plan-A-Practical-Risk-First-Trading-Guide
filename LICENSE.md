# License / Rights Status

## Status: No redistribution license granted (rights not fully cleared)

This repository is currently provided for **private study/review** unless and until the rights holder(s) grant explicit permission.

### Why

- The original source PDF used for conversion is **not fully recorded** in this workspace (title/author/license unknown).
- Some images come from the original source material and have **unverified redistribution rights**.
- Some people photos are from Wikimedia Commons and are subject to their **respective file licenses/attribution requirements**.
- Project-created diagrams/text do not currently have an explicit open-content license declared.

### Before public distribution or commercial use

1. Identify the original PDF/source author, title, and license/permission.
2. Verify rights for all third-party/source images (`pat-*`, `sheet-*`, `strategy-*`, `candle-*`, and any other non-original assets).
3. Keep required attribution for Wikimedia Commons images (see `src/image-credits.md`).
4. Add an explicit license for project-created material.
5. Remove/replace any asset or text that cannot be cleared.

## Rights cleanup checklist (actionable)

- [ ] Record original source metadata in `README.md`, `book.toml`, and `src/sources.md` (title, author, URL/file, license, attribution).
- [ ] Review all original-source images in `src/img/` matching: `pat-*`, `sheet-*`, `strategy-*`, `candle-*`.
- [ ] For each unverified original image: obtain permission, replace with project-created diagram, or remove the image/reference.
- [ ] Review `src/img/people/*` licenses/attribution on the exact Wikimedia file pages; confirm `michael-burry.*` permission.
- [ ] Add a real license for project-created text/diagrams (and state what it does NOT cover).
- [ ] Run a final publish check: no unverified assets remain.

### Quick manifest command

```sh
cd /home/esmaeel/dev/github/a_finance/book_yellow
find src/img -maxdepth 1 -type f \( -name 'pat-*' -o -name 'sheet-*' -o -name 'strategy-*' -o -name 'candle-*' \) | sort
```

If you are the rights holder and want to grant a license, replace this file with the appropriate license text and update `README.md`, `book.toml`, and `src/sources.md`.
