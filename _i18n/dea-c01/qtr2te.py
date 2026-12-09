"""qtr/<mod>.txt blocks:  'Q<n>| question' then optional 'O| a || b || ...', 'E| ...', 'W| a || b ...'. Writes te/q_<mod>.py with Q = {hash: {...}}"""
import sys,os,re,json
H=os.path.dirname(os.path.abspath(__file__))
for m in sys.argv[1:]:
    keys={};nopt={};nw={}
    for l in open(f'{H}/qwork/{m}.txt',encoding='utf-8'):
        mm=re.match(r'Q(\d+) \[(\w+)\]',l)
        if mm: cur=int(mm.group(1)); keys[cur]=mm.group(2); nopt[cur]=0; nw[cur]=0; continue
        if re.match(r'\s+o\d+:',l): nopt[cur]+=1
        if re.match(r'\s+w\d+:',l): nw[cur]+=1
    Q={};bad=[];cur=None
    for l in open(f'{H}/qtr/{m}.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        mm=re.match(r'Q(\d+)\|\s*(.*)',l)
        if mm: cur=int(mm.group(1)); Q[keys[cur]]={'q':mm.group(2).strip()}; continue
        tag,_,v=l.partition('|'); tag=tag.strip(); v=v.strip(); e=Q[keys[cur]]
        if tag=='O':
            e['o']=[x.strip() for x in v.split('||')]
            if len(e['o'])!=nopt[cur]: bad.append((cur,'o',len(e['o']),nopt[cur]))
        elif tag=='E': e['e']=v
        elif tag=='W':
            e['w']=[x.strip() for x in v.split('||')]
            if len(e['w'])!=nw[cur]: bad.append((cur,'w',len(e['w']),nw[cur]))
    missing=[n for n in keys if keys[n] not in Q]
    open(f'{H}/te/q_{m}.py','w',encoding='utf-8').write('# Telugu quiz text for section '+m+'\nQ = '+json.dumps(Q,ensure_ascii=False,indent=0)+'\n')
    print(m,len(Q),'of',len(keys),'bad:',bad,'missing:',missing[:10])
