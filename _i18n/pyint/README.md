# Python Interview Book: sources

- `content/c*.py`: lessons and problems (English is the source of truth). `python3 build.py` runs every example and writes `en.html` with real outputs.
- `i18n/src/t*.py`: Telugu translations keyed by a hash of each English block. `python3 i18n/mk.py && python3 i18n/i18n.py build en.html i18n/te ../../python-interview/index.html` rebuilds the page with the English / తెలుగు toggle.
