# English / Telugu toggle for the PySpark course and book

- `course_en.html`, `book_en.html`: English pages (the source of truth for content).
- `src/c*.py` (course) and `src/b*.py` (book): Telugu translations, `{hash of English block: Telugu HTML}`.
- `python3 mk.py` compiles them to JSON; `python3 i18n.py build course_en.html te_course ../../pyspark-de/index.html` rebuilds a page.
- `python3 i18n.py extract course_en.html <lesson ids> out.json te_course` lists blocks still to translate.

## Lesson tabs (Lesson / Interview Qs / Recap)
`tabs_layer.html` is appended to the end of `course_en.html` between `<!--tabs:start-->` and `<!--tabs:end-->`.
It rearranges each lesson in the browser only (interview dropdowns → Interview Qs tab, "Say this" + "Remember" → Recap tab,
"On this page" chips for lessons with 3+ sections, Open all / Close all on question banks). The HTML text and Telugu hashes are untouched.
To change it: edit tabs_layer.html, replace the marked block in course_en.html, then run the normal build.
