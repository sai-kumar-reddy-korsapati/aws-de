"""Build the DEA-C01 Study Hub (English source + content parts + Telugu toggle).

  python3 build.py            -> ../../dea-c01/index.html (website) and artifact.html (Claude artifact)
  python3 build.py en-only    -> en.html (no Telugu data; used for extraction)

Sources
  base_en.html        the published page before this build system (lessons for Weeks 1-2, diagrams, practice banks)
  parts/infra.js      Telugu toggle runtime, interview pages, mock exam helpers
  parts/w*.js         new content: everything before '//@@EXTRA' goes with the lessons,
                      everything after it (practice banks, interview pages) goes after the practice-bank helpers
  parts/glossary_add.js  extra glossary rows
  te/*.py             Telugu: T = {block hash: telugu html}, Q = {question hash: {q, o, e, w}}
"""
import sys, re, glob, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
def P(*a): return os.path.join(HERE, *a)

def once(s, old, new, count=1):
    n = s.count(old)
    if n != count: sys.exit(f"anchor found {n}x (want {count}): {old[:90]!r}")
    return s.replace(old, new)

def assemble():
    s = open(P("base_en.html")).read()
    parts = sorted(glob.glob(P("parts", "w*.js")))
    lessons, extras = [], []
    for f in parts:
        t = open(f).read()
        a, _, b = t.partition("//@@EXTRA")
        lessons.append(f"/* ---- {os.path.basename(f)} ---- */\n" + a)
        extras.append(f"/* ---- {os.path.basename(f)} (practice, interview) ---- */\n" + b)
    # fonts
    s = once(s, "&family=JetBrains+Mono:wght@400;600&display=swap", "&family=JetBrains+Mono:wght@400;600&family=Noto+Sans+Telugu:wght@400;500;600;700&display=swap")
    # css
    s = once(s, "@media (max-width:900px){\n  .wrap{", open(P("parts", "infra.css")).read() + "\n@media (max-width:900px){\n  .wrap{")
    # glossary additions
    s = once(s, '["predicate pushdown","—","Applying a query\'s filter while reading files, so blocks of data that can\'t match are skipped. Parquet\'s min/max statistics make this possible."]',
             '["predicate pushdown","—","Applying a query\'s filter while reading files, so blocks of data that can\'t match are skipped. Parquet\'s min/max statistics make this possible."],\n' + open(P("parts", "glossary_add.js")).read().rstrip().rstrip(","))
    # coming-soon stubs out, new lessons in
    s, n = re.subn(r'^S\("[^\n]*\);\n', "", s, flags=re.M)
    s = once(s, "/* ===================== COMING SOON ===================== */", "\n".join(lessons))
    s = once(s, "/* ---------- practice banks (original exam-style questions) ---------- */",
             open(P("parts", "infra.js")).read() + "\n/* ---------- practice banks (original exam-style questions) ---------- */")
    s = once(s, "/* timed drill across all practice banks */", "\n".join(extras) + "\n/* timed drill across all practice banks */")
    # drill: covers every bank, sits after the decision-patterns page; mock exam after it
    m = re.search(r'\(\(\)=>\{const i=PAGES\.findIndex\(p=>p\.mod==="exam"\);\n PAGES\.splice\(i,0,\{mod:"exam",id:"drill-w12".*?\}\);\}\)\(\);', s, re.S)
    if not m: sys.exit("drill block not found")
    s = s[:m.start()] + open(P("parts", "exam_tail.js")).read() + s[m.end():]
    # render: Telugu quiz text, mock selection, translation pass, interview wiring
    s = once(s, "    if(p.practice){const src=p.drill?PAGES.filter(x=>x.practice&&!x.drill).flatMap(x=>x.quiz):p.quiz;p.view=shuffleQuiz(src,p.drill||src.length);p.finished=false;}",
             "    p.view=undefined;\n    if(p.practice){const src=(p.drill?PAGES.filter(x=>x.practice&&!x.drill).flatMap(x=>x.quiz):p.quiz).map(tq);p.view=p.mock?mockPick(src):shuffleQuiz(src,p.drill||src.length);p.finished=false;}\n    else if(p.quiz&&p.quiz.length) p.view=p.quiz.map(q=>stableOpt(tq(q),q.q));")
    s = once(s, '  if(id!=="glossary") linkTerms(page);\n  initAnims(page);',
             '  i18nPage(page);\n  if(p.interview) wireInterview();\n  if(id!=="glossary") linkTerms(page);\n  initAnims(page);')
    s = once(s, '  document.getElementById("popM").textContent=g.m;', '  document.getElementById("popM").innerHTML=k==="__demo"?g.m:teText(g.m);')
    s = once(s, "renderTree();updateProgress();render();",
             'document.documentElement.lang=LANG==="te"?"te":"en";\ndocument.querySelectorAll(".lang-sw button").forEach(b=>{b.setAttribute("aria-pressed",String(b.dataset.l===LANG));b.onclick=()=>{if(b.dataset.l!==LANG)setLang(b.dataset.l);};});\nrenderTree();updateProgress();render();')
    s = once(s, "r=ps.filter(x=>x.ready).length, first=ps[0];", "r=ps.filter(x=>x.ready&&!x.noDone).length, first=ps[0];")
    # language switch, after the popover
    s = once(s, '<div class="pop" id="pop" role="dialog" aria-live="polite" hidden>',
             '<div class="lang-sw" role="group" aria-label="Language"><button type="button" data-l="en">English</button><button type="button" data-l="te">తెలుగు</button></div>\n<div class="pop" id="pop" role="dialog" aria-live="polite" hidden>')
    # home page text
    for old, new in json.load(open(P("parts", "home_edits.json"))):
        s = once(s, old, new)
    return s

def load_te():
    T, Q = {}, {}
    for f in sorted(glob.glob(P("te", "*.py"))):
        g = {}
        exec(open(f).read(), g)
        T.update(g.get("T", {})); Q.update(g.get("Q", {}))
    return T, Q

def embed(s, T, Q):
    data = ('<script type="application/json" id="te-data">' + json.dumps(T, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
            '<script type="application/json" id="teq-data">' + json.dumps(Q, ensure_ascii=False).replace("</", "<\\/") + "</script>\n")
    i = s.index("\n<script>\n")
    return s[:i + 1] + data + s[i + 1:]

def artifact(s):
    s = re.sub(r'<link rel="(icon|apple-touch-icon|manifest)"[^>]*>\n?', "", s)
    s = re.sub(r'<a href="\.\./" aria-label="All courses"[^>]*>.*?</a>\n?', "", s, flags=re.S)
    return s.replace("<!doctype html>", "<!DOCTYPE html>", 1)

if __name__ == "__main__":
    en = assemble()
    if len(sys.argv) > 1 and sys.argv[1] == "en-only":
        open(P("en.html"), "w").write(embed(en, {}, {})); print("en.html", len(en)); sys.exit()
    T, Q = load_te()
    full = embed(en, T, Q)
    open(P("..", "..", "dea-c01", "index.html"), "w").write(full)
    open(P("artifact.html"), "w").write(artifact(full))
    print("index.html", len(full), "| Telugu blocks", len(T), "| Telugu questions", len(Q))
