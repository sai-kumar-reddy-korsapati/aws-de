# usage: python3 fill.py left.json src/NAME.py  key=telugu ...   (others copied as-is: code, UI labels, log lines)
import json,sys
L=json.load(open(sys.argv[1])); over=dict(a.split('=',1) for a in sys.argv[3:])
with open(sys.argv[2],'w') as f:
    f.write('T={}\n')
    for x in L: f.write("T[%r]='''%s'''\n"%(x['k'],over.get(x['k'],x['en'])))
print(len(L),'written')
