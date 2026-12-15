#!/usr/bin/env python3
"""Builds ../../dea-c01-practice/index.html from:
  meta.py        domains, topics (one per exam-guide task statement), trap patterns, method page
  qs/*.txt       questions (format below), English + Telugu in one block
  notes.txt      quick-revision notes per topic
  shell.html + app.js

Question block:
  @ id=d1-01 | task=1.1 | src=v|n | trap=<trap id> | keys=word, word
  S: scenario            s: Telugu scenario
  Q: question            q: Telugu question
  + right option || why  (one + line per correct answer)
  - wrong option || why
  o: Telugu option || Telugu why   (same order and count as the +/- lines)
  G: deciding sentence   g: Telugu
  T: takeaway            t: Telugu
Notes: "# <task>" then "- English bullet" and "~ Telugu bullet" pairs.
"""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import meta

def md(s):
    s = s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return s

def parse_qs():
    out, errs = [], []
    for f in sorted(glob.glob(os.path.join(HERE, 'qs', '*.txt'))):
        for blk in re.split(r'\n(?=@ )', open(f, encoding='utf-8').read().strip()):
            blk = blk.strip()
            if not blk.startswith('@ '): continue
            head, *lines = blk.split('\n')
            h = dict(p.strip().split('=', 1) for p in head[2:].split('|'))
            q = {'id': h['id'], 'task': h['task'], 'd': int(h['task'][0]), 't': 't' + h['task'].replace('.', ''),
                 'src': h.get('src', 'n'), 'trap': h.get('trap') or None,
                 'k': [k.strip() for k in h.get('keys', '').split(',') if k.strip()], 'c': []}
            en = {'o': []}; te = {'o': []}
            for ln in lines:
                ln = ln.rstrip()
                if not ln: continue
                tag, _, val = ln.partition(' ') if ln[0] in '+-' else ln.partition(': ')
                tag = tag.strip()
                if tag in ('+', '-'):
                    a, _, b = val.partition(' || ')
                    if tag == '+': q['c'].append(len(en['o']))
                    en['o'].append([md(a.strip()), md(b.strip())])
                elif tag == 'o':
                    a, _, b = val.partition(' || ')
                    te['o'].append([md(a.strip()), md(b.strip())])
                else:
                    m = {'S': (en, 's'), 'Q': (en, 'q'), 'G': (en, 'sig'), 'T': (en, 'tip'),
                         's': (te, 's'), 'q': (te, 'q'), 'g': (te, 'sig'), 't': (te, 'tip')}.get(tag)
                    if not m: errs.append(f"{q['id']}: unknown line {ln[:40]}"); continue
                    m[0][m[1]] = md(val.strip())
            q['en'] = en
            if te['o'] or te.get('s'): q['te'] = te
            for k in ('s', 'q', 'sig', 'tip'):
                if not en.get(k): errs.append(f"{q['id']}: missing EN {k}")
                if 'te' in q and not te.get(k): errs.append(f"{q['id']}: missing TE {k}")
            if 'te' in q and len(te['o']) != len(en['o']): errs.append(f"{q['id']}: TE options {len(te['o'])} != {len(en['o'])}")
            if not q['c']: errs.append(f"{q['id']}: no correct option")
            if len(en['o']) < 4: errs.append(f"{q['id']}: only {len(en['o'])} options")
            if len(q['c']) > 1 and len(en['o']) < 5: errs.append(f"{q['id']}: multi-response needs 5+ options")
            if q['trap'] and q['trap'] not in meta.TRAPS: errs.append(f"{q['id']}: unknown trap {q['trap']}")
            if q['task'] not in meta.TASKS: errs.append(f"{q['id']}: unknown task {q['task']}")
            for o in en['o']:
                if not o[1]: errs.append(f"{q['id']}: option without why: {o[0][:30]}")
            out.append(q)
    ids = [q['id'] for q in out]
    for i in set(ids):
        if ids.count(i) > 1: errs.append(f'duplicate id {i}')
    return out, errs

def parse_notes():
    notes, cur = {}, None
    p = os.path.join(HERE, 'notes.txt')
    if not os.path.exists(p): return notes
    for ln in open(p, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('# '): cur = 't' + ln[2:].strip().replace('.', ''); notes[cur] = {'en': [], 'te': []}
        elif ln.startswith('- '): notes[cur]['en'].append(md(ln[2:]))
        elif ln.startswith('~ '): notes[cur]['te'].append(md(ln[2:]))
    return notes

def main():
    qs, errs = parse_qs()
    notes = parse_notes()
    for tid, n in notes.items():
        if n['te'] and len(n['te']) != len(n['en']): errs.append(f'notes {tid}: {len(n["te"])} TE vs {len(n["en"])} EN')
    if errs:
        print('\n'.join(errs)); sys.exit(1)
    topics = []
    for task, (en, te, den, dte) in meta.TASKS.items():
        tid = 't' + task.replace('.', '')
        topics.append({'id': tid, 'task': task, 'd': int(task[0]), 'name': {'en': task + ' ' + en, 'te': task + ' ' + te},
                       'desc': {'en': den, 'te': dte}, 'notes': notes.get(tid)})
    data = {'domains': meta.DOMAINS, 'topics': topics, 'traps': meta.TRAPS, 'method': meta.METHOD, 'qs': qs}
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page = open(os.path.join(HERE, 'shell.html'), encoding='utf-8').read()
    page = page.replace('/*QDATA*/', js).replace('/*APPJS*/', open(os.path.join(HERE, 'app.js'), encoding='utf-8').read())
    out = os.path.join(HERE, '..', '..', 'dea-c01-practice', 'index.html')
    open(out, 'w', encoding='utf-8').write(page)
    by = {}
    for q in qs: by.setdefault(q['task'], [0, 0]); by[q['task']][0] += 1; by[q['task']][1] += 'te' in q
    print(f'{len(qs)} questions, {len(page)//1024} KB ->', os.path.normpath(out))
    for t in meta.TASKS: print(' ', t, by.get(t, [0, 0]), 'notes' if t in [x['task'] for x in topics if x['notes']] else '')
    print('domains', {d: sum(1 for q in qs if q['d'] == d) for d in (1, 2, 3, 4)}, 'video', sum(q['src'] == 'v' for q in qs))

if __name__ == '__main__':
    main()
