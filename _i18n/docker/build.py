#!/usr/bin/env python3
"""python3 build.py -> ../../docker-aws/index.html
base_en.html = the original guide; easy.py = simple explanations, animations, checks, Telugu;
practice.py = coding practice chapter; drills.js / extra.js / extra.css = behaviour and styles."""
import pathlib, re, sys
D = pathlib.Path(__file__).parent; sys.path.insert(0, str(D))
import easy, practice
s = (D / "base_en.html").read_text()

# ---- fact fixes and wording in the original text ----
for a, b, n in easy.FIXES:
    assert s.count(a) == n, (s.count(a), a)
    s = s.replace(a, b)

# ---- per-lesson additions ----
def patch(sid, x):
    global s
    m = re.search(rf'<section class="lesson" id="{sid}"[\s\S]*?</section>', s); assert m, sid
    t = m[0]
    p = re.search(r'<div class="plain"><p>([\s\S]*?)</p></div>', t); assert p, sid
    new = f'<div class="plain"><p class="en">{p[1]}</p><p class="te" lang="te">{x["te"]}</p></div>'
    add = (easy.kit.know(x["k"]) if "k" in x else "") + x.get("a", "") + (easy.kit.checks(x["q"]) if "q" in x else "")
    if add:
        # keep an analogy that directly follows the plain box next to it
        rest = t[p.end():]
        an = re.match(r'\s*<div class="analogy">[\s\S]*?</div>', rest)
        cut = p.end() + (an.end() if an else 0)
        t = t[:p.start()] + '<div class="easy">' + new + t[p.end():cut] + add + "</div>" + t[cut:]
    else:
        t = t[:p.start()] + '<div class="easy">' + new + "</div>" + t[p.end():]
    s = s[:m.start()] + t + s[m.end():]
for sid, x in easy.E.items(): patch(sid, x)

i = s.index(f'<section class="lesson" id="{practice.BEFORE}"')
s = s[:i] + "\n".join(practice.LESSONS) + "\n" + s[i:]

# ---- header toggle, styles, scripts ----
a = '<button class="tbtn" id="themeBtn"'
assert s.count(a) == 1
s = s.replace(a, '<button class="tbtn" id="langBtn" aria-label="Switch language / భాష మార్చండి">తెలుగు</button>\n  ' + a)
s = s.replace("</head>", "<style>\n" + (D / "extra.css").read_text() + "</style>\n</head>", 1)
k = s.rindex("</script>") + 9
s = s[:k] + "\n<script>\n" + (D / "drills.js").read_text() + "\n" + (D / "extra.js").read_text() + "</script>" + s[k:]
# tabs are grouped before the page's own script runs, so search and highlighting see the final DOM
j = s.index("<script>\nwindow.QUIZ")
s = s[:j] + "<script>\n" + (D / "tabs.js").read_text() + "</script>\n" + s[j:]

ids = re.findall(r'<section class="lesson" id="([^"]+)"', s)
assert len(ids) == len(set(ids))
(D / "../../docker-aws/index.html").resolve().write_text(s)
print(f"{len(s):,} bytes | lessons {len(ids)-1} | animations {s.count('<figure class=' + chr(34) + 'anim')} | quick checks {s.count('class=' + chr(34) + 'mqq')} | coding tasks {s.count('class=' + chr(34) + 'cq' + chr(34))}")
