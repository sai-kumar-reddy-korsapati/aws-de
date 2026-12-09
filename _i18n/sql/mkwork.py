import json,re,sys,glob,html,os
prefix=sys.argv[1]; size=int(sys.argv[2]) if len(sys.argv)>2 else 11000
U=json.load(open(f'{prefix}_en.json'))
def canon(s): return re.sub(r'\s+',' ',html.unescape(s)).strip() if not re.search(r'<\w',s) else s
done=set()
en_of={u['k']:u['en'] for u in U}
for f in glob.glob(f'src/{prefix}*.txt'):
    for ln in open(f):
        k=ln.split('\t')[0]
        if k in en_of: done.add(canon(en_of[k]))
def words(s): return re.findall(r'[A-Za-z]{2,}',re.sub(r'<[^>]+>|&\w+;',' ',s))
cfg=json.load(open(f'cfg_{prefix}.json')) if os.path.exists(f'cfg_{prefix}.json') else {}
RX=[re.compile(r[0]) for r in cfg.get('rx',[])]
KEEP=set(json.load(open(f'keep_{prefix}.json'))) if os.path.exists(f'keep_{prefix}.json') else set()
seen=set(); work=[]
for u in U:
    c=canon(u['en'])
    if c in seen or c in done: continue
    seen.add(c)
    plain=html.unescape(re.sub(r'<[^>]+>','',u['en'])).strip()
    if any(r.match(plain) for r in RX) or c in KEEP or re.sub(r'^[^A-Za-z]+','',plain) in KEEP: continue
    if len(words(u['en']))>=2: work.append(u)
for f in glob.glob(f'work/{prefix}*.txt'): os.remove(f)
chunks=[];cur=[];n=0
for x in work:
    cur.append(x); n+=len(x['en'])
    if n>size: chunks.append(cur);cur=[];n=0
if cur: chunks.append(cur)
for i,c in enumerate(chunks):
    with open(f'work/{prefix}{i+1:02d}.txt','w') as f:
        for x in c: f.write(x['k']+'\t'+x['en']+'\n')
print(len(work), sum(len(x['en']) for x in work), 'chunks', len(chunks))
