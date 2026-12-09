"""English/Telugu toggle (copied from the PySpark pages; storage key pyint-lang, nav titles follow h1).

  python3 i18n.py extract <page.html> <section_id,...> <out.json>   untranslated blocks for those sections
  python3 i18n.py build   <page.html> <te_dir> <out.html>           tag blocks, embed Telugu, add the toggle

Every leaf text block inside a lesson (h1-h4, p, li, td, th, summary, dt, dd, figcaption, SVG-free)
gets data-t="<hash of its English HTML>". Translations are a dict {hash: telugu_html} in te_dir/*.json,
so they survive later edits to other blocks. The page always ships English; Telugu is swapped in by JS.
"""
import sys, re, json, glob, hashlib, os
from html.parser import HTMLParser

LEAF = {"h1", "h2", "h3", "h4", "p", "li", "td", "th", "summary", "dt", "dd", "figcaption"}
SKIP = {"pre", "script", "style", "svg", "code", "template", "textarea"}
VOID = {"br", "img", "hr", "input", "meta", "link", "wbr", "col", "source", "area", "base", "embed", "param", "track"}
MARK_A, MARK_B = "<!--i18n:start-->", "<!--i18n:end-->"

def words(inner):
    return len(re.sub(r"<[^>]+>", " ", inner).split())

def key(inner):
    norm = re.sub(r"\s+", " ", inner).strip()
    return hashlib.sha1(norm.encode()).hexdigest()[:12]

class Scan(HTMLParser):
    """Finds leaf blocks inside <section class="lesson ..."> and records their source offsets."""
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src; self.lines = [0]
        for m in re.finditer("\n", src): self.lines.append(m.end())
        self.stack = []; self.blocks = []; self.section = None; self.skip = 0
    def off(self):
        ln, col = self.getpos(); return self.lines[ln - 1] + col
    def handle_starttag(self, tag, attrs):
        start = self.off(); end = start + len(self.get_starttag_text())
        a = dict(attrs)
        if tag == "section" and "lesson" in (a.get("class") or ""):
            self.section = a.get("id")
        if tag in VOID: return
        is_leaf = tag in LEAF or (tag == "div" and "oneline" in (a.get("class") or "").split())
        node = {"tag": tag, "start": start, "tag_end": end, "leaf": is_leaf and self.skip == 0 and self.section,
                "has_leaf_child": False, "sec": self.section}
        if node["leaf"]:
            for n in self.stack:
                if n["leaf"]: n["has_leaf_child"] = True
        if tag in SKIP: self.skip += 1
        self.stack.append(node)
    def handle_startendtag(self, tag, attrs): pass
    def handle_endtag(self, tag):
        if tag in VOID: return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                for n in self.stack[i:][::-1]:
                    if n["tag"] in SKIP: self.skip -= 1
                node = self.stack[i]; del self.stack[i:]
                if tag == "section": self.section = None
                if node["leaf"] and not node["has_leaf_child"]:
                    inner = self.src[node["tag_end"]:self.off()]
                    if re.sub(r"<[^>]+>|\s|&nbsp;", "", inner):
                        self.blocks.append({"sec": node["sec"], "start": node["start"], "tag": tag,
                                            "inner": inner, "key": key(inner)})
                return

def scan(src):
    s = Scan(src); s.feed(src); s.close(); return s.blocks

def strip_previous(src):
    src = re.sub(re.escape(MARK_A) + r".*?" + re.escape(MARK_B), "", src, flags=re.S)
    return re.sub(r' data-(?:t|i18n)="[0-9a-f]{12}"', "", src)

def load_te(te_dir):
    d = {}
    for f in sorted(glob.glob(os.path.join(te_dir, "*.json"))):
        d.update(json.load(open(f)))
    return d

CSS = """<style>
.lang-sw{position:fixed;left:12px;bottom:12px;z-index:9999;display:flex;border:1px solid var(--line,#ccc);border-radius:999px;overflow:hidden;
 background:var(--surface,#fff);box-shadow:0 2px 10px rgba(0,0,0,.15);font:600 13px/1 system-ui,sans-serif}
.lang-sw button{border:0;background:transparent;color:var(--ink,#222);padding:9px 13px;cursor:pointer;font:inherit}
.lang-sw button[aria-pressed="true"]{background:var(--accent,#c2410c);color:#fff}
html[lang="te"] [data-i18n]{font-family:"Noto Sans Telugu","Nirmala UI","Gautami",var(--body,system-ui),sans-serif;line-height:1.75}
.te-banner{border:1px dashed var(--accent,#c2410c);border-radius:8px;padding:8px 12px;margin:.6em 0 1em;font:14px/1.6 "Noto Sans Telugu",system-ui,sans-serif}
@media (min-width:1000px){.lang-sw{left:316px}}
@media print{.lang-sw{display:none}}
</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@400;600;700&display=swap">"""

JS = """<div class="lang-sw" role="group" aria-label="Language"><button type="button" data-l="en">English</button><button type="button" data-l="te">తెలుగు</button></div>
<script>
(function(){
  var data={}; try{data=JSON.parse(document.getElementById('te-data').textContent);}catch(e){}
  var KEY='pyint-lang', lang='en';
  try{lang=localStorage.getItem(KEY)||'en';}catch(e){}
  var orig=new WeakMap(), btns=document.querySelectorAll('.lang-sw button');
  function apply(){
    document.querySelectorAll('[data-i18n]').forEach(function(el){
      if(!orig.has(el)) orig.set(el, el.innerHTML);
      var te=data[el.getAttribute('data-i18n')];
      el.innerHTML=(lang==='te'&&te)?te:orig.get(el);
    });
    document.querySelectorAll('section.lesson').forEach(function(sec){
      var els=sec.querySelectorAll('[data-i18n]'), hit=0;
      var tot=0; els.forEach(function(e){ if(e.textContent.trim().split(/\\s+/).length<4) return; tot++; if(data[e.getAttribute('data-i18n')]) hit++; });
      var b=sec.querySelector(':scope > .te-banner');
      var need=lang==='te' && tot && hit<tot*0.6;
      if(need && !b){ b=document.createElement('div'); b.className='te-banner';
        b.textContent='ఈ పాఠం తెలుగు version ఇంకా సిద్ధం కాలేదు. ప్రస్తుతానికి English లో చూపిస్తున్నాం.';
        var h=sec.querySelector('h1'); if(h&&h.parentNode===sec) h.after(b); else sec.prepend(b); }
      if(b) b.hidden=!need;
    });
    document.querySelectorAll('section.lesson').forEach(function(sec){
      var h=sec.querySelector('h1'), a=document.querySelector('#navList a[href="#'+sec.id+'"] .t');
      if(h&&a) a.textContent=h.textContent;
    });
    document.documentElement.lang=lang==='te'?'te':'en';
    btns.forEach(function(x){x.setAttribute('aria-pressed', String(x.dataset.l===lang));});
  }
  btns.forEach(function(x){x.addEventListener('click',function(){
    if(lang===x.dataset.l) return; lang=x.dataset.l; try{localStorage.setItem(KEY,lang);}catch(e){} apply();});});
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',apply); else apply();
})();
</script>"""

def build(page, te_dir, out):
    src = strip_previous(open(page).read())
    blocks = scan(src)
    te = load_te(te_dir)
    for b in sorted(blocks, key=lambda b: -b["start"]):
        i = b["start"] + 1 + len(b["tag"])
        src = src[:i] + f' data-i18n="{b["key"]}"' + src[i:]
    keys = {b["key"] for b in blocks}
    used = {k: v for k, v in te.items() if k in keys}
    payload = json.dumps(used, ensure_ascii=False).replace("</", "<\\/")
    inject = MARK_A + CSS + f'<script type="application/json" id="te-data">{payload}</script>' + JS + MARK_B
    j = src.rfind("</body>")
    src = src[:j] + inject + "\n" + src[j:] if j >= 0 else src + inject
    open(out, "w").write(src)
    secs = {}
    for b in blocks:
        if words(b["inner"]) < 4: continue
        s = secs.setdefault(b["sec"], [0, 0]); s[0] += 1; s[1] += b["key"] in te
    done = sum(1 for v in secs.values() if v[1] >= 0.6 * v[0])
    print(f"blocks {len(blocks)}, translated {sum(v[1] for v in secs.values())}, lessons in Telugu {done}/{len(secs)}, unused te keys {len(te) - len(used)}")

def extract(page, ids, out, te_dir=None):
    src = strip_previous(open(page).read())
    te = load_te(te_dir) if te_dir else {}
    want = ids.split(","); seen = set(); res = []
    for b in scan(src):
        if b["sec"] in want and b["key"] not in te and b["key"] not in seen and words(b["inner"]) >= 4:
            seen.add(b["key"]); res.append({"k": b["key"], "s": b["sec"], "en": re.sub(r"\s+", " ", b["inner"]).strip()})
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=0)
    print(len(res), "blocks,", sum(len(r["en"]) for r in res), "chars")

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "build": build(*sys.argv[2:5])
    else: extract(*sys.argv[2:6])
