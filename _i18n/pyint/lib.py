"""Helpers to author lessons and problems as HTML. Content files append to OUT."""
import textwrap, html

OUT = []

def esc(s):
    return html.escape(s, quote=False)

def code(src, label="Example", run=True, err=False, sql=False):
    src = textwrap.dedent(src).strip("\n")
    t = "text/x-sql" if sql else "text/x-python"
    r = ""
    if run and not sql:
        r = ' data-run="err"' if err else ' data-run'
    return f'<script type="{t}" data-label="{esc(label)}"{r}>\n{src}\n</script>\n'

def out(text, label="Output"):
    return f'<script type="text/x-output" data-label="{esc(label)}">\n{textwrap.dedent(text).strip(chr(10))}\n</script>\n'

def note(kind, title, body):
    # kind: dots (key idea), warn (trap), iv (interview)
    if not body.lstrip().startswith("<"):
        body = f"<p>{body}</p>"
    return f'<div class="note {kind}"><b>{title}</b>{body}</div>\n'

def say(text):
    return note("iv", "Say it in the interview", f"<p>{text}</p>")

def qa(pairs):
    h = '<div class="qa">\n'
    for q, a in pairs:
        if not a.lstrip().startswith("<"):
            a = f"<p>{a}</p>"
        h += f"<h3>{q}</h3>\n{a}\n"
    return h + "</div>\n"

def table(rows, head=True):
    h = '<div class="tw"><table>'
    for i, r in enumerate(rows):
        tag = "th" if head and i == 0 else "td"
        h += "<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in r) + "</tr>"
    return h + "</table></div>\n"

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>\n"

def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>\n"

def L(id, group, title, body, crumb=None, lede=None):
    h = f'<section class="lesson" id="{id}" data-group="{esc(group)}" data-title="{esc(title)}">\n'
    h += f'<p class="crumbs">{crumb or group}</p>\n<h1>{title}</h1>\n'
    if lede:
        h += f'<p class="lede">{lede}</p>\n'
    h += body + "\n</section>\n"
    OUT.append(h)

BADGE = {"brute": ("b-brute", "Brute force"), "better": ("b-better", "Better"),
         "optimal": ("b-optimal", "Optimal"), "pythonic": ("b-alt", "Pythonic"), "alt": ("b-alt", "Alternative")}

def P(id, group, title, diff, problem, io=None, clarify=None, think=None, sols=(), say_=None,
      fu=None, tags=(), trap=None, extra=""):
    d = {"E": "Easy", "M": "Medium", "H": "Hard"}[diff]
    h = f'<section class="lesson" id="{id}" data-group="{esc(group)}" data-title="{esc(title)}" data-kind="problem" data-diff="{diff}">\n'
    h += f'<p class="crumbs">{group}</p>\n<h1>{title}</h1>\n'
    h += '<div class="pills">' + f'<span class="pill d-{d.lower()}">{d}</span>' + "".join(f'<span class="pill">{t}</span>' for t in tags) + "</div>\n"
    if not problem.lstrip().startswith("<"):
        problem = f"<p>{problem}</p>"
    h += problem
    if io:
        h += '<div class="io">' + "".join(f'<div class="io-row"><span class="io-k">{k}</span><code>{esc(v)}</code></div>' for k, v in io) + "</div>\n"
    if clarify:
        h += "<h2>Clarify first</h2>\n" + ul(clarify)
    if think:
        h += "<h2>How to think</h2>\n<div class=\"think\">" + ul(think) + "</div>\n"
    if trap:
        h += note("warn", "Common trap", trap)
    for s in sols:
        cls, lab = BADGE[s["kind"]]
        h += f'<h2>{s["title"]} <span class="badge {cls}">{lab}</span></h2>\n'
        if s.get("why"):
            w = s["why"]
            h += w if w.lstrip().startswith("<") else f"<p>{w}</p>\n"
        h += code(s["code"], s.get("label", "Solution"), run=s.get("run", True))
        if s.get("t"):
            h += f'<div class="cx"><span>Time <b class="big-o">{s["t"]}</b></span><span>Space <b class="big-o">{s["s"]}</b></span></div>\n'
    h += extra
    if say_:
        h += say(say_)
    if fu:
        h += "<h2>Follow-up questions</h2>\n"
        for q, a in fu:
            h += f'<details class="fu"><summary>{q}</summary><p>{a}</p></details>\n'
    h += "</section>\n"
    OUT.append(h)

def S(kind, title, src, t=None, s=None, why=None, label="Solution", run=True):
    return dict(kind=kind, title=title, code=src, t=t, s=s, why=why, label=label, run=run)
