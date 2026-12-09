# English / Telugu toggle for the SQL pages

The SQL pages are rendered by JavaScript, so the toggle works on the rendered page:

- `runtime.js` walks the page, keys every text block (h1–h4, p, li, td, summary, button… and loose text nodes)
  by a hash of its English HTML, and swaps in Telugu from `#te-data`. A MutationObserver translates whatever
  the app renders later (question tabs, step player, drill, flashcards). `TE_CFG.rx` handles strings with numbers.
- `cfg_wb.json` – selectors and regex rules for the SQL Interview Workbook.
- `wb_en.json` – every English block found by crawling all pages (`workbook_build/crawl_wb.py`).
- `src/wb*.txt` – translations, one per line: `key<TAB>Telugu`.
- `compile.py wb` → `te_wb/te.json`, which `workbook_build/build.py` embeds into `sql-interview/index.html`.
- `mkwork.py wb` lists blocks that still have no translation.

## SQL course (sql-de)

- English blocks: `de_en.json` (crawl with `workbook_build/crawl_de.py`), translations `src/de01–de13.txt`, config `cfg_de.json`.
- Rebuild: `python3 compile.py de && python3 de_build.py` (idempotent; re-injects the toggle into `sql-de/index.html`).
- Leftovers: `mkdir -p work && python3 mkwork.py de 13000` lists untranslated blocks (remaining ones are code/identifiers kept in English on purpose).
