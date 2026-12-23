"""Small toolkit: phone-width step animations, quick checks, code blocks, coding tasks."""
import html, re
e = lambda s: html.escape(s, quote=False)

def bi(t, tag="span"):
    if isinstance(t, tuple):
        return f'<{tag} class="en">{t[0]}</{tag}><{tag} class="te" lang="te">{t[1]}</{tag}>'
    return t if tag == "span" else f"<{tag}>{t}</{tag}>"

def _v(v):
    """'2' visible from step 2 | '=2,3' only in steps 2,3 | '!3' highlighted in step 3"""
    a = ""
    for p in v.split():
        if p[0] == "=": a += f' data-only="{p[1:].replace(",", " ")}"'
        elif p[0] == "!": a += f' data-hi="{p[1:].replace(",", " ")}"'
        else: a += f' data-s="{p}"'
    return a

def B(x, y, w, h, c, label, sub="", v=""):
    cx = x + w / 2; n = len([s for s in sub.split("|") if s]) if sub else 0
    ty = y + h / 2 + 4.5 - n * 7
    o = f'<g{_v(v)}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="bx{c}"/><text x="{cx:g}" y="{ty:g}" text-anchor="middle" class="b">{e(label)}</text>'
    for i, s in enumerate([s for s in sub.split("|") if s]):
        o += f'<text x="{cx:g}" y="{ty + 15 * (i + 1):g}" text-anchor="middle" class="s">{e(s)}</text>'
    return o + "</g>"

def F(x, y, w, h, c, label, v=""):
    """frame with a title in the top-left corner"""
    return f'<g{_v(v)}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="{c}"/><text x="{x+10}" y="{y+17}" class="s">{e(label)}</text></g>'

def L(d, c="", v=""):
    m = {"": "arr", "a": "arrA", "o": "arrO", "d": "arr"}[c]
    return f'<path d="{d}" class="ln{c}" marker-end="url(#{m})"{_v(v)}/>'

def T(x, y, t, c="s", v="", a="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" class="{c}"{_v(v)}>{e(t)}</text>'

def P(d, v, dur=1.6):
    return f'<g{_v(v)}><circle r="7" class="tok"><animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/></circle></g>'

def R(x, y, w, h, c, v=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" class="{c}"{_v(v)}/>'

def X(x, y, v=""):
    return f'<path d="M{x-9} {y-9} L{x+9} {y+9} M{x+9} {y-9} L{x-9} {y+9}" class="xbad"{_v(v)}/>'

def anim(title, H, items, steps):
    return (f'<figure class="anim ph"><div class="atitle">{bi(title)}</div><div class="stage"><svg viewBox="0 0 400 {H}" role="img" aria-label="{e(title[0] if isinstance(title, tuple) else title)}">'
            + "".join(items) + '</svg></div><ol class="asteps">' + "".join(f"<li>{bi(s)}</li>" for s in steps) + "</ol></figure>")

def checks(qs):
    o = '<div class="mq"><h4>Quick check</h4>'
    for q, opts, a, why in qs:
        assert 0 <= a < len(opts), q
        o += f'<div class="mqq" data-a="{a}"><p>{q}</p>' + "".join(f'<button type="button">{x}</button>' for x in opts) + f'<div class="why" hidden>{why}</div></div>'
    return o + "</div>"

def know(t):
    return '<div class="know"><b class="lbl">You already know this</b>' + bi(t, "p") + "</div>"

def code(title, lang, src, out="", foot="", tag="", var=""):
    tag = tag or {"dk": "Dockerfile", "sh": "Terminal", "py": "Python", "yml": "YAML", "json": "JSON"}.get(lang, "Code")
    o = f'<div class="ex {var}"><div class="exh">{title}<span class="tag">{tag}</span></div><pre><code class="{lang}">{e(src.strip(chr(10)))}</code></pre>'
    if out: o += f'<div class="outh">Output</div><pre class="out"><code class="outc">{e(out.strip(chr(10)))}</code></pre>'
    if foot: o += f'<div class="exf">{foot}</div>'
    return o + "</div>"

def task(title, lvl, body, hint, sol):
    return (f'<div class="cq"><div class="cqh"><span class="cqn"></span><span class="cqt">{title}</span><span class="lvl l-{lvl.lower()}">{lvl}</span></div>'
            f'<div class="cqb">{body}</div><details class="sol"><summary>Hint</summary><div class="solb"><p>{hint}</p></div></details>'
            f'<details class="sol"><summary>Show solution</summary><div class="solb">{sol}</div></details></div>')

def lesson(id, ch, title, lvl, mins, body):
    return (f'<section class="lesson" id="{id}" data-ch="{e(ch)}" data-t="{e(title)}" data-lvl="{lvl}" data-min="{mins}">\n<h1>{e(title)}</h1>\n{body}\n</section>')
