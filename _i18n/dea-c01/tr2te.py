"""tr/<mod>.txt has lines 'N| telugu html' (N = line number in work/<mod>.txt). Writes te/<mod>.py keyed by hash."""
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__))
for m in sys.argv[1:]:
    keys=[l.split('\t',1)[0] for l in open(f'{H}/work/{m}.txt',encoding='utf-8')]
    ens=[l.split('\t',1)[1].rstrip('\n') for l in open(f'{H}/work/{m}.txt',encoding='utf-8')]
    T={};bad=[]
    for l in open(f'{H}/tr/{m}.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        n,_,v=l.partition('|'); n=int(n.strip()); v=v.strip()
        e=ens[n-1]
        # tag sanity: same count of <b>, <code>, <a
        for t in ('<b>','<code>','<a ','<i>','<span'):
            if e.count(t)!=v.count(t): bad.append((n,t))
        T[keys[n-1]]=v
    out=f'{H}/te/{m}.py'
    open(out,'w',encoding='utf-8').write('# Telugu for section '+m+'\nT = '+json.dumps(T,ensure_ascii=False,indent=0)+'\n')
    print(m,len(T),'of',len(keys),'tag mismatches:',bad[:20])
