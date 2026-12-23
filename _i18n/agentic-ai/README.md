Telugu text for ../../agentic-ai/index.html, one file per lesson (file name = lesson id).

- `N|text` is the Telugu for the Nth text block of that lesson (0-based). Leave a line out to keep English.
- `Q|question|options...|explanation` is one quiz question, in page order.

`python3 _i18n/agentic-ai/add_te.py` puts them into the page. It is safe to run again.
`python3 _i18n/agentic-ai/add_te.py --list LESSON` prints the block numbers of a lesson.
