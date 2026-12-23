"""Rebuild search-index.json for the guides whose lessons are drawn by JavaScript.

Run from the repo root after editing one of them:
    pip install playwright && playwright install chromium
    python tools/build_search_index.py            # all of them
    python tools/build_search_index.py sql-de     # just one
"""
import functools, http.server, json, os, re, sys, threading
from playwright.sync_api import sync_playwright

GUIDES = [g for g in sorted(os.listdir(".")) if os.path.exists(f"{g}/index.html")
          and re.search(r"study-tools\.js\" data-index", open(f"{g}/index.html", encoding="utf8").read())]
IDS = """()=>{const s=new Map();document.querySelectorAll('aside a[href^="#"],nav a[href^="#"]').forEach(a=>{
  const h=decodeURIComponent(a.getAttribute('href').slice(1));if(h&&!s.has(h))s.set(h,a.textContent.replace(/\\s+/g,' ').trim())});return [...s]}"""
TEXT = """()=>{const m=document.querySelector('main'),w=document.createTreeWalker(m,4,{acceptNode:n=>/SCRIPT|STYLE/.test(n.parentNode.nodeName)||!n.data.trim()?2:1}),o=[];
  while(w.nextNode())o.push(w.currentNode.data);const h=[...m.querySelectorAll('h1,h2')].find(e=>e.getBoundingClientRect().height>0);
  return [h?h.textContent.replace(/\\s+/g,' ').trim():'',o.join(' ').replace(/\\s+/g,' ').trim()]}"""

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Quiet)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}/"

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME"), args=["--no-sandbox"])
    for g in sys.argv[1:] or GUIDES:
        pg = b.new_page(viewport={"width": 1200, "height": 800})
        pg.route("**/*", lambda r: r.continue_() if "127.0.0.1" in r.request.url else r.abort())
        pg.goto(base + g + "/", wait_until="domcontentloaded"); pg.wait_for_timeout(600)
        rows = {}
        for lang in ("first", "other") if g == "mcp-telugu" else ("first",):
            if lang == "other":                              # this course is written in both languages
                pg.locator("header button", has_text="English").first.click(); pg.wait_for_timeout(300)
            ids = pg.evaluate(IDS)
            if g == "dea-c01-practice":                      # each topic keeps its questions on a page of their own
                ids += [(h + "-questions", "") for h, _ in ids if re.fullmatch(r"t\d\d", h)]
            for h, link in ids:
                pg.evaluate("h=>{location.hash=h}", h); pg.wait_for_timeout(120)
                title, text = pg.evaluate(TEXT)
                if h.endswith("-questions"): title += ": all questions"
                if h in rows: rows[h]["x"] += " " + text
                else: rows[h] = {"h": h, "t": title or link, "x": text}
        json.dump(list(rows.values()), open(f"{g}/search-index.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
        print(g, len(rows), "lessons", os.path.getsize(f"{g}/search-index.json") // 1024, "KB",
              "| distinct texts", len({r["x"] for r in rows.values()}), "| shortest", min(len(r["x"]) for r in rows.values()))
        pg.close()
    b.close()
