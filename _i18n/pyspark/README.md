# English / Telugu toggle for the PySpark course and book

- `course_en.html`, `book_en.html`: English pages (the source of truth for content).
- `src/c*.py` (course) and `src/b*.py` (book): Telugu translations, `{hash of English block: Telugu HTML}`.
- `python3 mk.py` compiles them to JSON; `python3 i18n.py build course_en.html te_course ../../pyspark-de/index.html` rebuilds a page.
- `python3 i18n.py extract course_en.html <lesson ids> out.json te_course` lists blocks still to translate.
