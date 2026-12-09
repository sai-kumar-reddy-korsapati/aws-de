"""Compile src/<prefix>*.txt (key<TAB>telugu) into te_<prefix>/te.json.
Each translation is copied to every rendered block with the same English text
(element blocks keep HTML; text-node blocks get plain text)."""
import json, re, sys, glob, html, os
prefix = sys.argv[1]                      # wb or de
units = json.load(open(f'{prefix}_en.json'))
en_of = {u['k']: u['en'] for u in units}
def canon(s): return re.sub(r'\s+', ' ', html.unescape(s)).strip()
by_canon = {}; bad = []
for f in sorted(glob.glob(f'src/{prefix}*.txt')):
    for ln in open(f, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip(): continue
        k, _, te = ln.partition('\t')
        if k not in en_of: bad.append((f, k)); continue
        en = en_of[k]
        # tags in English must survive in Telugu
        if sorted(re.findall(r'<(\w+)', en)) != sorted(re.findall(r'<(\w+)', te)): bad.append((f, k, 'tags'))
        by_canon[canon(en) if not re.search(r'<\w', en) else en] = (te, k.startswith('t'))
out = {}
for u in units:
    en = u['en']; c = canon(en) if not re.search(r'<\w', en) else en
    if c not in by_canon: continue
    te, from_text = by_canon[c]
    if u['k'].startswith('t'):
        out[u['k']] = html.unescape(re.sub(r'<[^>]+>', '', te))
    else:
        out[u['k']] = html.escape(te, quote=False) if from_text else te
os.makedirs(f'te_{prefix}', exist_ok=True)
json.dump(out, open(f'te_{prefix}/te.json', 'w'), ensure_ascii=False)
print('translated entries', len(by_canon), '-> keys', len(out), '| problems', len(bad))
for b in bad[:20]: print('  ', b)
