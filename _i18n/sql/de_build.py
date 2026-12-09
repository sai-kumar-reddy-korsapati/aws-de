"""Add the English/Telugu toggle to sql-de/index.html (idempotent)."""
import json, re, glob, sys
P='/home/claude/aws-de/sql-de/index.html'; I='/home/claude/aws-de/_i18n/sql/'
s=open(P,encoding='utf-8').read()
s=re.sub(r'<!--te-start-->.*?<!--te-end-->','',s,flags=re.S)
patches=[
 ("cap.innerHTML=`<span class=\"snum\">${k+1}/${n}</span> `+a.steps[k].c;","cap.innerHTML=`<span class=\"snum\">${k+1}/${n}</span> <span class=\"capt\">`+a.steps[k].c+'</span>';"),
 ("<div class=\"q\"><small>Exercise</small>${arg}</div>","<div class=\"q\"><small>Exercise</small><span class=\"qt\">${arg}</span></div>"),
 ("<label><input type=\"radio\" name=\"q${i}\" value=\"${j}\"> ${o}</label>","<label><input type=\"radio\" name=\"q${i}\" value=\"${j}\"> <span class=\"qo\">${o}</span></label>"),
 ("font:700 13px system-ui,sans-serif;text-decoration:none","font:700 13px system-ui,'Noto Sans Telugu',sans-serif;text-decoration:none"),
]
for a,b in patches:
    if b in s: continue
    assert s.count(a)==1, a[:60]; s=s.replace(a,b)
te={}
for f in sorted(glob.glob(I+'te_de/*.json')): te.update(json.load(open(f)))
cfg=json.load(open(I+'cfg_de.json'))
inj=('<!--te-start--><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;600;700&display=swap">'
 '<style>'+open(I+'style.css').read()+cfg.get('css','')+'</style>'
 '<script type="application/json" id="te-data">'+json.dumps(te,ensure_ascii=False).replace('</','<\\/')+'</script>'
 '<script>window.TE_CFG='+json.dumps(cfg,ensure_ascii=False)+';</script>'
 '<script>'+open(I+'runtime.js').read()+'</script><!--te-end-->')
j=s.rfind('</body>'); s=(s[:j]+inj+s[j:]) if j>=0 else s+inj
open(P,'w',encoding='utf-8').write(s)
print('te keys',len(te),'bytes',len(s))
