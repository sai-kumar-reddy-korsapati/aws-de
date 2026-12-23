"""Builds ../../airflow-de/index.html. Edit lessons.html (full lessons), easy.py (easy version + Telugu),
problems.py (coding problems), shim.py (practice simulator), pre.js / main.js / app.css, then run: python3 build.py"""
import json, random, re
from easy import E
from problems import P
rd = lambda f: open(f, encoding="utf-8").read()
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
easy = {}
for k, e in E.items():
    q, o, a, w = e["q"]; ix = list(range(len(o))); random.Random(k).shuffle(ix)          # spread the right answers
    easy[k] = {**{x: v for x, v in e.items() if v}, "q": [q, [o[i] for i in ix], ix.index(a), w]}
head = rd("head.html").replace("</style>\n\n<svg", rd("app.css") + "</style>\n\n<svg", 1)
head = re.sub(r"/\* mock Spark UI \*/.*?/\* quiz \+ home \*/", "/* quiz + home */", head, flags=re.S)
head = head.replace("display=swap", "display=swap&family=Noto+Sans+Telugu:wght@400;600;700", 1) if "Telugu:" not in head.split("<style>")[1] else head
head = head.replace('<button class="tbtn" id="themeBtn"', '<div class="seg lng" role="group" aria-label="Language"><button type="button" data-l="en">EN</button><button type="button" data-l="te">తెలుగు</button></div>\n  <button class="tbtn" id="themeBtn"', 1)
head = re.sub(r'(<meta name="description" content=")[^"]*', r"\1Airflow 3 and Amazon MWAA for AWS data engineers: easy animated lessons, labs, coding problems you run in the browser, full reference lessons and interview prep, in English and Telugu.", head, count=1)
page = head + rd("home.html") + rd("lessons.html") + "\n</div></main>\n</div>\n"
page += '<script type="text/plain" id="shim">' + rd("shim.py").replace("</", "<\\/") + "</script>\n"
page += "<script>window.AF=" + js({"E": easy, "P": [{x: v for x, v in p.items() if x != "real"} for p in P]}) + ";</script>\n"
page += "<script>" + rd("pre.js") + "</script>\n<script>" + rd("quiz.js") + "</script>\n<script>" + rd("main.js") + "</script>\n"
page += '<a href="../" aria-label="All courses" style="position:fixed;z-index:35;right:max(14px,env(safe-area-inset-right,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));background:#0a7560;color:#fff;font:700 13px system-ui,sans-serif;text-decoration:none;padding:9px 13px;border-radius:999px;box-shadow:0 2px 10px rgba(0,0,0,.25)">&#8962; All courses</a>\n'
page += '<script defer src="../study-tools.js"></script>\n'  # shared Home / search / text size bar
open("../../airflow-de/index.html", "w", encoding="utf-8").write(page); print(len(page))
