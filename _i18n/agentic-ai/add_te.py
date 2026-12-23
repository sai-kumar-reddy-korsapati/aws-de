import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
PAGE = HERE.parents[1] / "agentic-ai" / "index.html"
PAT = re.compile(r'<(h1|h2|h3|p|li|td|th|dt|dd|summary|figcaption)( [^>]*)?>(.*?)</\1>|<b class="lbl">(.*?)</b>|<div class="exh"><span>(.*?)</span>', re.S)
HIDE = re.compile(r'<svg.*?</svg>|<pre>.*?</pre>|<script.*?</script>', re.S)

def section(s, lid):
    i = s.index(f'<section class="lesson" id="{lid}"')
    return i, s.index('</section>', i)

def blocks(t):
    """(position where the opening tag ends, inner html) for each block, in page order"""
    t2 = HIDE.sub(lambda m: ' ' * len(m[0]), t)
    for m in PAT.finditer(t2):
        g = 3 if m[1] else 4 if m[4] is not None else 5
        yield m.start(g) - 1, t[m.start(g):m.end(g)]

s = PAGE.read_text()
s = re.sub(r'<!--i18n:start-->.*?<!--i18n:end-->\n?', '', s, flags=re.S)
s = re.sub(r' data-i18n="[^"]*"', '', s)
if '--list' in sys.argv:
    i, j = section(s, sys.argv[-1])
    for n, (_, x) in enumerate(blocks(s[i:j])): print(n, x)
    sys.exit()

data, quiz = {}, {}
for f in sorted((HERE / 'te').glob('*.txt')):
    lid, te, qs = f.stem, {}, []
    for line in f.read_text().splitlines():
        if not line.strip(): continue
        k, v = line.split('|', 1)
        if k == 'Q':
            p = v.split('|'); qs.append([p[0], p[1:-1], p[-1]])
        else: te[int(k)] = v
    i, j = section(s, lid); sec = s[i:j]; bl = list(blocks(sec))
    assert max(te) < len(bl), (lid, max(te), len(bl))
    for n in te:                                            # same tags and code in both languages
        tags = lambda x: sorted(re.findall(r'<code>.*?</code>|<a [^>]*>|</?(?:b|i)>|<span[^>]*>', x))
        if tags(te[n]) != tags(bl[n][1]): print('check tags:', lid, n, set(tags(te[n])) ^ set(tags(bl[n][1])))
    en = re.search(r'<div class="quiz"><script type="application/json">(.*?)</script>', sec, re.S)
    if en:
        en = json.loads(en[1]); assert [len(q[1]) for q in en] == [len(q[1]) for q in qs], lid
        quiz[lid] = qs
    for n in sorted(te, reverse=True):
        p = bl[n][0]; sec = sec[:p] + f' data-i18n="{lid}.{n}"' + sec[p:]
        data[f'{lid}.{n}'] = te[n]
    s = s[:i] + sec + s[j:]

ids = [f.stem for f in (HERE / 'te').glob('*.txt')]
order = sorted(ids, key=lambda x: s.index(f'<section class="lesson" id="{x}"'))
badge = ','.join(f'html[lang="te"] #side li[data-id="{x}"] a::after' for x in order)
blob = json.dumps({'t': data, 'q': quiz, 'o': order}, ensure_ascii=False).replace('</', '<\\/')
tail = (HERE / 'switch.html').read_text().replace('/*BADGE*/', badge).replace('/*DATA*/', blob)
k = s.rindex('</body>'); s = s[:k] + '<!--i18n:start-->' + tail.strip() + '<!--i18n:end-->\n' + s[k:]
PAGE.write_text(s)
print(len(data), 'blocks,', sum(map(len, quiz.values())), 'quiz questions,', len(order), 'lessons')
