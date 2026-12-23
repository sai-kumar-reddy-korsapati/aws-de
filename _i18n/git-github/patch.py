import re,subprocess
import os
W=os.path.dirname(os.path.abspath(__file__))+'/'; R=os.path.dirname(os.path.dirname(W[:-1]))
s=subprocess.check_output(['git','-C',R,'show','2c796cb:git-github/index.html'],text=True)
rd=lambda f:open(W+f,encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    c=s.count(a); assert c>=1 and (n is None or c==n),(c,a[:90]); s=s.replace(a,b)
# --- content facts ---
sub('actions/checkout@v6','actions/checkout@v7',None); sub('<code>checkout@v6</code>','<code>checkout@v7</code>',None)
a=s.index('<tr><td><b>2.56</b> (newest)</td>')
s=s[:a]+'<tr><td><b>2.98</b> (newest)</td><td>21 Dec 2026</td><td>Much faster pushes to very large repositories, and <code>git history squash</code> (experimental). The number jumped from 2.56 to 2.98 on purpose, to signal that Git 3.0 is close.</td></tr>\n'+s[a:]
sub('<b>2.56</b> (newest)</td>','2.56</td>')
sub('The headline change is <b>SHA-256</b> object IDs for new repositories (existing SHA-1 repos keep working), and <code>main</code> as the built-in default branch name. Release timing is still being discussed on the Git mailing list.','New repositories will use <b>SHA-256</b> object IDs, the faster <b>reftable</b> storage for branches, and <code>main</code> as the default branch. Existing repositories keep working. The plan is Git 2.99 first, then 3.0 in spring 2027. A 2.99.1 release will keep the old defaults.')
sub('<li>Newest Git: <b>2.56</b> (Sep 2026). Git 3.0 is planned with SHA-256 for new repos and <code>main</code> as default branch.</li>','<li>Newest Git: <b>2.98</b> (Dec 2026). Git 3.0 is planned for spring 2027 with SHA-256, reftable and <code>main</code> as defaults for new repos.</li>')
sub('<td>2 Dec 2026 (brownouts 9 and 16 Nov)</td><td>Public repos must explicitly allow this risky trigger in an Actions event policy.</td>','<td>In force since 2 Dec 2026</td><td>Public repos must explicitly allow this risky trigger in an Actions event policy.</td></tr>\n<tr><td>Safer checkout</td><td>Jun 2026</td><td><code>actions/checkout@v7</code> refuses to fetch fork pull-request code inside <code>pull_request_target</code> workflows.</td></tr>\n<tr><td>Time zones in schedules</td><td>Mar 2026</td><td>Add <code>timezone: "Asia/Kolkata"</code> next to <code>cron</code>. Without it, cron is still UTC.</td>')
sub('["2.44", "2.50", "2.56", "3.0"], 2, "2.56 shipped Sep 2026; 3.0 is still planned."','["2.50", "2.56", "2.98", "3.0"], 2, "2.98 shipped on 21 Dec 2026, jumping from 2.56. 3.0 is planned for spring 2027."')
sub('newest as of November 2026?','newest as of December 2026?')
sub('What changes for pull_request_target on 2 December 2026?','What changed for pull_request_target on 2 December 2026?')
sub("GitHub's changelog: default block for public repos, brownouts 9 and 16 Nov.","GitHub blocks it by default in public repos to stop pull requests from stealing secrets.")
s,n=re.subn(r'From <b>2 December 2026</b>, GitHub blocks <code>pull_request_target</code> by default in public repositories unless an Actions event policy explicitly allows it[^.]*\.','Since <b>2 December 2026</b>, GitHub blocks <code>pull_request_target</code> by default in public repositories unless an Actions event policy explicitly allows it. Private and internal repos are unaffected.',s); assert n==1
sub('<td>Cron (UTC), shortest every 5 min</td>','<td>Cron, UTC unless you add <code>timezone</code>; shortest every 5 min</td>')
sub('<li>Cron is UTC and default-branch only.</li>','<li>Cron is UTC unless you add <code>timezone</code>, and it runs only from the default branch.</li>')
s=s.replace('git version 2.56.0','git version 2.98.0')
# --- sections ---
h=s.index('<section class="lesson" id="home"'); v=s.index('<section class="lesson" id="versions"')
sec=rd('sections.html'); s=s[:h]+sec+'\n'+s[v:]
sub('data-ch="Start here" data-t="Git and GitHub in late 2026"','data-ch="GitHub platform" data-t="What is new in late 2026"')
v=s.index('<section class="lesson" id="versions"'); ve=s.index('</section>',v)+10; ver=s[v:ve]; s=s[:v]+s[ve:]
g=s.index('</section>',s.index('<section class="lesson" id="gh-advanced"'))+10; s=s[:g]+'\n\n'+ver+s[g:]
# --- head/header ---
i=s.rindex('</style>\n</head>'); s=s[:i]+rd('ui.css')+s[i:]
sub('family=JetBrains+Mono:wght@400;600&display=swap','family=JetBrains+Mono:wght@400;600&family=Noto+Sans+Telugu:wght@400;600&display=swap')
sub('  <button class="tbtn" id="themeBtn"','  <button class="tbtn" id="langBtn" type="button">తెలుగు</button>\n  <button class="tbtn" id="themeBtn"')
sub('placeholder="Search lessons… (press /)"','placeholder="Search lessons"')
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Git and GitHub made easy for AWS data engineers: simple explanations in English and Telugu, moving diagrams, a Git playground with 20 missions, 16 Python coding questions with tests, workflow bug hunts, GitHub Actions with OIDC deploys to AWS, and interview prep.">',s,count=1)
# --- engine ---
e=s.rindex('<script>\n(function(){\n  const store')
eng=s[e:]
def es(a,b):
    global eng
    assert eng.count(a)==1,(eng.count(a),a[:80]); eng=eng.replace(a,b)
es('  function hiSql(src){','  window.__hiPy = hiPy;\n  function hiSql(src){')
es('  const closed = new Set(store.get("gitgh-closed", []));','''  const closed = new Set(store.get("gitgh-closed", []));
  const CORESET = new Set([...CORE, "home", "playground", "coding", "bug-hunt", "scenarios", "question-bank", "quiz", "cheatsheet"]);
  let coreOnly = store.get("gitgh-core", true);
  const vis = id => !coreOnly || CORESET.has(id);
  const seq = () => lessons.filter(l => vis(l.id) || l === current);''')
es('    side.innerHTML = "";\n','''    side.innerHTML = "";
    const st = document.createElement("div"); st.className = "sidetop";
    st.innerHTML = `<button type="button" class="mini-btn">${coreOnly ? "Show all " + (lessons.length - 1) + " pages" : "Show must-know only"}</button><p>${coreOnly ? "Showing the must-know lessons." : "★ marks the must-know lessons."}</p>`;
    st.firstChild.onclick = () => { coreOnly = !coreOnly; store.set("gitgh-core", coreOnly); search.value = ""; buildNav(); relink(); };
    side.appendChild(st);
''')
es('const li = document.createElement("li"); li.dataset.id = l.id;','const li = document.createElement("li"); li.dataset.id = l.id; li.hidden = !vis(l.id);')
es('<span>${l.dataset.t}</span>${l.dataset.lvl &&','<span>${l.dataset.t}${CORE.includes(l.id) ? \' <span class="star" title="Must know">★</span>\' : ""}</span>${l.dataset.lvl &&')
es('const nDone = ch.items.filter(l => done.has(l.id)).length;','const shown = ch.items.filter(l => vis(l.id)); d.hidden = !shown.length; const nDone = shown.filter(l => done.has(l.id)).length;')
es('<span>${nDone}/${ch.items.length}</span>','<span>${nDone}/${shown.length}</span>')
es('document.getElementById("prog").textContent = `${done.size}/${lessons.length - 1} done`;','const pool = lessons.filter(l => l.id !== "home" && vis(l.id)); document.getElementById("prog").textContent = `${pool.filter(l => done.has(l.id)).length}/${pool.length} done`;')
es('const m = !q || q.split(/\\s+/).every(w => texts[li.dataset.id].includes(w));','const m = q ? q.split(/\\s+/).every(w => texts[li.dataset.id].includes(w)) : vis(li.dataset.id);')
es('  let current = null;\n','''  let current = null;
  function relink(){
    if (!current) return; const S = seq(), i = S.indexOf(current), nb = current.querySelector(":scope > .navbtns"), p = S[i-1], n = S[i+1];
    const put = (node, l, cls, txt) => { let a = node; if (!l) { const s = document.createElement("span"); node.replaceWith(s); return; } if (a.tagName !== "A") { a = document.createElement("a"); node.replaceWith(a); } a.className = cls; a.href = "#" + l.id; a.textContent = txt; };
    put(nb.firstElementChild, p, "btn ghost", p ? "← " + p.dataset.t : ""); put(nb.lastElementChild, n, "btn", n ? n.dataset.t + " →" : "");
  }
''')
es('      current = target; markActive(); side.classList.remove("open");','      current = target; markActive(); relink(); side.classList.remove("open"); window.__enter(target.id);')
es('    if (l && l !== target) l.scrollIntoView();','    if (l && l !== target) { window.__reveal(l); l.scrollIntoView(); }')
es('const i = lessons.indexOf(current);\n    if (e.key === "ArrowRight" && lessons[i+1]) location.hash = lessons[i+1].id;\n    if (e.key === "ArrowLeft" && lessons[i-1]) location.hash = lessons[i-1].id;','if (e.target.closest && e.target.closest(".graph,.tabs")) return;\n    const L = seq(), i = L.indexOf(current);\n    if (e.key === "ArrowRight" && L[i+1]) location.hash = L[i+1].id;\n    if (e.key === "ArrowLeft" && L[i-1]) location.hash = L[i-1].id;')
strip=lambda t:re.sub(r'\nif \(typeof module[^\n]*','',t)
js='\n'.join(strip(rd(f)) for f in ['sim.js','levels.js','problems.js','easy.js'])
assert '</script' not in js
# data + UI run before the engine so that copied diagrams and code get the same behaviour
s=s[:e]+'<script>\n'+js+'\n'+rd('ui.js')+'</script>\n'+eng
open(R+'/git-github/index.html','w',encoding='utf-8').write(s); print(len(s), len(re.findall('<section class="lesson"',s)))
