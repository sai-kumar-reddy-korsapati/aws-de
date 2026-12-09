import json,re,os
B='/home/claude/build'
tpl=open(B+'/template.html').read()
css=open(B+'/pydsa.css').read()
data=json.load(open(B+'/data.json'))
data['seed']=open(B+'/seed.sql').read()
js=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
src=open('/home/claude/aws-de/sql-de/index.html').read()
eng=''.join(re.findall(r'<script type="application/octet-stream" id="pg(?:wasm|data)">.*?</script>',src,re.S))
assert len(eng)>5_000_000
out=tpl.replace('/*__CSS__*/',css).replace('__DATA__',js).replace('__ENGINE__',eng)
import glob
I='/home/claude/aws-de/_i18n/sql/'
te={}
for f in sorted(glob.glob(I+'te_wb/*.json')): te.update(json.load(open(f)))
cfg=json.load(open(I+'cfg_wb.json'))
inj=('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;600;700&display=swap">'
 '<style>'+open(I+'style.css').read()+cfg.get('css','')+'</style>'
 '<script type="application/json" id="te-data">'+json.dumps(te,ensure_ascii=False).replace('</','<\\/')+'</script>'
 '<script>window.TE_CFG='+json.dumps(cfg,ensure_ascii=False)+';</script>'
 '<script>'+open(I+'runtime.js').read()+'</script>')
j=out.rfind('</body>'); out=out[:j]+inj+out[j:]
print('te keys',len(te))
os.makedirs(B+'/out',exist_ok=True)
open(B+'/out/index.html','w').write(out)
print('bytes',len(out),'data',len(js))
