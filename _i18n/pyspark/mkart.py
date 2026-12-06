import re,sys
src,dst=sys.argv[1],sys.argv[2]
h=open(src).read()
h=re.sub(r'<link rel="(icon|apple-touch-icon|manifest)"[^>]*>\n?','',h)
h=re.sub(r'<a[^>]*>[^<]*All courses[^<]*</a>','',h)
open(dst,'w').write(h); print(dst,len(h))
