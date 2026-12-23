(function(){
  const $ = (s,r) => (r||document).querySelector(s), el = (t,c,h) => { const e = document.createElement(t); if (c) e.className = c; if (h !== undefined) e.innerHTML = h; return e; };
  const esc = s => String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  const mem = { get(k,d){ try { const v = localStorage.getItem("gitgh-"+k); return v === null ? d : JSON.parse(v); } catch(e){ return d; } }, set(k,v){ try { localStorage.setItem("gitgh-"+k, JSON.stringify(v)); } catch(e){} } };
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const bi = (en,te) => '<span class="en">' + en + '</span><span class="te" lang="te">' + te + '</span>';
  const NS = "http://www.w3.org/2000/svg", sv = (t,a) => { const e = document.createElementNS(NS,t); for (const k in a) e.setAttribute(k,a[k]); return e; };

  /* ---------- language ---------- */
  const lb = $("#langBtn");
  function lang(on){ document.body.classList.toggle("telugu",on); lb.textContent = on ? "English" : "తెలుగు"; lb.setAttribute("lang", on ? "en" : "te"); mem.set("te",on); }
  lang(mem.get("te",false)); lb.onclick = () => lang(!document.body.classList.contains("telugu"));

  /* ---------- commit graph ---------- */
  function Graph(box){
    box.classList.add("graph"); box.tabIndex = 0; box.setAttribute("role","img");
    const svg = sv("svg",{height:130,width:300}), gE = sv("g"), gN = sv("g"), gL = sv("g"); svg.append(gE,gN,gL); box.append(svg);
    let nodes = {}, edges = {}, labels = {}, empty = null;
    return function draw(g, reset){
      const S = g.S;
      if (reset) { [gE,gN,gL].forEach(x => x.textContent = ""); nodes = {}; edges = {}; labels = {}; }
      const ids = S.order.filter(id => S.known.has(id)), live = new Set();
      [g.headId(),...Object.values(S.branches),...Object.values(S.tracking),...Object.values(S.tags)].forEach(id => id && g.anc(id).forEach(x => live.add(x)));
      const refs = {}, add = (id,n,k) => { if (id) (refs[id] = refs[id] || []).push([n,k]); };
      if (S.head.b === undefined) add(S.head.c,"HEAD","cur");
      Object.keys(S.branches).forEach(b => add(S.branches[b], b === S.head.b ? "● " + b : b, b === S.head.b ? "cur" : "loc"));
      Object.keys(S.tracking).forEach(b => add(S.tracking[b],b,"rem")); Object.keys(S.tags).forEach(b => add(S.tags[b],"🏷 " + b,"tag"));
      const rows = [...new Set(ids.map(id => S.commits[id].lane))].sort((a,b) => a-b), stack = Math.max(1,...Object.values(refs).map(r => r.length));
      const RH = 62 + stack*23, X = i => 66 + i*104, Y = id => 34 + stack*23 + rows.indexOf(S.commits[id].lane)*RH, pos = {}; ids.forEach((id,i) => pos[id] = [X(i),Y(id)]);
      const W = Math.max(300, X(ids.length-1) + 74), H = Math.max(120, 34 + stack*23 + (rows.length-1)*RH + 50);
      svg.setAttribute("width",W); svg.setAttribute("height",H); svg.setAttribute("viewBox","0 0 "+W+" "+H);
      if (empty) { empty.remove(); empty = null; }
      if (!ids.length) { empty = sv("text",{x:20,y:66,class:"gempty"}); empty.textContent = "No commits yet. The first one appears here."; svg.append(empty); }
      const seenE = {};
      ids.forEach(id => S.commits[id].parents.forEach((p,k) => {
        if (!pos[p]) return; const key = id+p; seenE[key] = 1; const [x1,y1] = pos[p], [x2,y2] = pos[id], m = (x1+x2)/2;
        const ln = k ? S.commits[p].lane : S.commits[id].lane;
        if (!edges[key]) { edges[key] = sv("path",{}); gE.append(edges[key]); edges[key].dataset.n = 1; }
        edges[key].setAttribute("class","ed l"+(ln%5)+(live.has(id)?"":" old")+(edges[key].dataset.n?" new":"")); delete edges[key].dataset.n;
        edges[key].setAttribute("d", y1 === y2 ? `M${x1} ${y1}L${x2} ${y2}` : `M${x1} ${y1}C${m} ${y1} ${m} ${y2} ${x2} ${y2}`);
      }));
      for (const k in edges) if (!seenE[k]) { edges[k].remove(); delete edges[k]; }
      ids.forEach(id => {
        const c = S.commits[id]; let n = nodes[id];
        if (!n) { n = nodes[id] = sv("g",{}); const ci = sv("circle",{r:21}), h = sv("text",{y:3.5,class:"hh"}), t = sv("text",{y:37}); h.textContent = id.slice(0,4); t.textContent = c.msg.length > 16 ? c.msg.slice(0,15)+"…" : c.msg; const ti = sv("title",{}); ti.textContent = id + " " + c.msg; ci.setAttribute("class","n"+(c.lane%5)); n.append(ti,ci,h,t); n.style.transform = `translate(${pos[id][0]}px,${pos[id][1]}px)`; gN.append(n); n.dataset.n = 1; }
        n.setAttribute("class","nd"+(live.has(id)?"":" old")+(n.dataset.n?" new":"")); delete n.dataset.n; n.style.transform = `translate(${pos[id][0]}px,${pos[id][1]}px)`;
      });
      for (const k in nodes) if (!pos[k]) { nodes[k].remove(); delete nodes[k]; }
      const seenL = {};
      for (const id in refs) if (pos[id]) refs[id].forEach(([n,k],i) => {
        const key = n.replace("● ",""); seenL[key] = 1; let l = labels[key]; const w = Math.max(40, n.length*7+14), x = pos[id][0], y = pos[id][1] - 37 - i*23;
        if (!l) { l = labels[key] = sv("g",{}); l.append(sv("rect",{y:-10,height:19}), sv("text",{y:3.5})); l.style.transform = `translate(${x}px,${y}px)`; gL.append(l); }
        l.setAttribute("class","lb "+k); l.firstChild.setAttribute("x",-w/2); l.firstChild.setAttribute("width",w); l.lastChild.textContent = n; l.style.transform = `translate(${x}px,${y}px)`;
      });
      for (const k in labels) if (!seenL[k]) { labels[k].remove(); delete labels[k]; }
      box.setAttribute("aria-label", ids.length + " commits. " + Object.keys(S.branches).map(b => b + " points to \"" + S.commits[S.branches[b]].msg + "\"").join(". "));
      const h = g.headId(); if (h && pos[h]) { const to = Math.max(0, pos[h][0] - box.clientWidth + 90); box.scrollTo({left:to, behavior: still || reset ? "auto" : "smooth"}); }
    };
  }
  function areas(box,g){
    const S = g.S, code = a => a.length ? a.map(x => "<code>" + esc(x) + "</code>").join("") : "<em>" + "empty" + "</em>", w = {A:"new",M:"changed",D:"deleted"};
    const conf = S.op ? S.op.conf : [];
    box.innerHTML = '<div class="a1"><b>Working folder</b>' + code([...conf.map(f => "⚠ " + f + " (conflict)"),...g.unstaged().filter(x => !conf.includes(x[1])).map(x => x[1] + " (" + w[x[0]] + ")"),...g.untracked().map(f => f + " (untracked)")]).replace("empty","nothing changed") + '</div><div class="a2"><b>Staging</b>' + code(g.staged().filter(x => !conf.includes(x[1])).map(x => x[1] + " (" + w[x[0]] + ")")) +
      '</div><div class="a3"><b>Last commit has</b>' + code(Object.keys(g.treeOf(g.headId()))) + '</div><div class="a4"><b>GitHub</b>' + (S.remote ? code([...Object.keys(S.server).map(b => b + ": " + S.commits[S.server[b]].msg),...Object.keys(S.serverTags).map(t => "tag " + t)]) : "<em>not connected</em>") + (S.stash.length ? "<b style='margin-top:6px'>Stash</b><code>" + S.stash.length + " saved</code>" : "") + "</div>";
  }

  /* ---------- watch player ---------- */
  function Watch(box, script){
    const [setup,steps] = script; box.classList.add("watch");
    const gr = el("div"), ar = el("div","areas"), cmd = el("div","cmd"), cap = el("p","cap"), out = el("pre","wout"), ctl = el("div","row");
    ctl.innerHTML = '<button type="button" class="mini-btn">Back</button><button type="button" class="mini-btn go">Play</button><button type="button" class="mini-btn">Next</button><span class="prog" style="display:inline"></span>';
    box.append(cmd,cap,gr,ar,ctl,out); const draw = Graph(gr), [b,p,n] = ctl.children, cnt = ctl.lastChild; let k = 0, timer = null, drawn = false;
    function show(reset){
      const g = GitSim(); setup.forEach(c => g.run(c)); let r = null; for (let i=0;i<k;i++) r = g.run(steps[i][0]);
      draw(g,reset); areas(ar,g); cmd.textContent = k ? "$ " + steps[k-1][0] : "Press Next or Play"; cap.textContent = k ? steps[k-1][1] : "This is the starting point."; out.textContent = r ? r.out : "";
      cnt.textContent = "Step " + k + " of " + steps.length; b.disabled = k === 0; n.disabled = k === steps.length;
    }
    const stop = () => { clearInterval(timer); timer = null; p.textContent = "Play"; };
    b.onclick = () => { stop(); k--; show(); }; n.onclick = () => { stop(); k++; show(); };
    p.onclick = () => { if (timer) return stop(); if (k === steps.length) k = 0; else k++; show(); p.textContent = "Pause"; timer = setInterval(() => { if (k < steps.length) { k++; show(); } if (k === steps.length) stop(); }, 3000); };
    return { start(){ if (!drawn) { drawn = true; show(true); } }, stop };
  }

  /* ---------- flow strip ---------- */
  function Flow(steps){
    const f = el("div","fl"); steps.forEach((s,i) => { if (i) f.append(el("i")); f.append(el("span","",esc(s))); });
    const sp = [...f.querySelectorAll("span")], ar = [...f.querySelectorAll("i")]; let t = null, k = -1;
    function paint(){ sp.forEach((x,i) => { x.classList.toggle("on",i===k); x.classList.toggle("was",i<k); }); ar.forEach((x,i) => x.classList.toggle("was",i<k)); }
    return {node:f, start(){ if (still) { k = sp.length; paint(); return; } clearInterval(t); k = 0; paint(); t = setInterval(() => { k++; if (k > sp.length + 1) k = 0; paint(); }, 1100); }, stop(){ clearInterval(t); }};
  }

  /* ---------- tabs on every lesson ---------- */
  const live = {}, solvedM = new Set(mem.get("missions",[])), solvedP = new Set(mem.get("problems",[]));
  function tabs(names, onpick){
    const t = el("div","tabs"); t.setAttribute("role","tablist");
    names.forEach((n,i) => { const b = el("button","",n); b.type = "button"; b.setAttribute("role","tab"); b.onclick = () => pick(i); t.append(b); });
    function pick(i){ [...t.children].forEach((b,j) => b.setAttribute("aria-selected", i===j)); onpick(i); }
    return {node:t, pick};
  }
  document.querySelectorAll("section.lesson").forEach(sec => {
    const e = EASY[sec.id]; if (!e) return;
    const h1 = $("h1",sec), full = el("div"); while (h1.nextSibling) full.append(h1.nextSibling);
    const easy = el("div"), prac = el("div"), flow = Flow(e[2]); let w = null;
    easy.append(el("div","simple","<p>" + bi(e[0],e[1]) + "</p>"), el("h3","easyh",bi("The flow","క్రమం")), flow.node);
    const fig = $("figure.anim,figure.dg",full);
    if (WATCH[sec.id]) { easy.append(el("h3","easyh",bi("Watch it happen","జరిగేది చూడండి"))); const b = el("div"); easy.append(b); w = Watch(b,WATCH[sec.id]); }
    if (fig) { easy.append(el("h3","easyh",bi("See the picture","బొమ్మలో చూడండి")), fig.cloneNode(true)); }
    const an = $(".analogy",full); if (an) easy.append(an.cloneNode(true));
    const say = $(".say",full); if (say) { const d = el("details","iq"); d.append(el("summary","",bi("How to say it in an interview","Interview లో ఎలా చెప్పాలి"))); [...say.children].forEach(c => d.append(c.cloneNode(true))); easy.append(d); }
    const rem = $(".remember",full); if (rem) easy.append(rem.cloneNode(true));
    const more = el("button","mini-btn",bi("Read the full lesson","పూర్తి పాఠం చదవండి")); more.type = "button"; easy.append(more);
    const ms = LEVELS.map((x,i) => [x,i]).filter(x => x[0].l === sec.id), ps = PROBLEMS.map((x,i) => [x,i]).filter(x => x[0].l === sec.id), bs = BUGS.map((x,i) => [x,i]).filter(x => x[0].l === sec.id), n = ms.length+ps.length+bs.length;
    if (n) prac.append(el("p","",bi("Try these now. They use exactly what this lesson teaches.","ఇప్పుడే ఇవి ప్రయత్నించండి. ఈ పాఠంలో నేర్చుకున్నవే వాడతాయి.")), el("div","bigs",
      ms.map(([x,i]) => `<a href="#playground" data-go="m${i}"><b>${x.t}</b>Git mission ${i+1}</a>`).join("") + ps.map(([x,i]) => `<a href="#coding" data-go="p${i}"><b>${x.t}</b>Python, ${x.d}</a>`).join("") + bs.map(([x,i]) => `<a href="#bug-hunt" data-go="b${i}"><b>${x.t}</b>Workflow bug hunt</a>`).join("")));
    const panes = n ? [easy,full,prac] : [easy,full], T = tabs([bi("Easy","సులభంగా"),bi("Full lesson","పూర్తి పాఠం"),...(n ? [bi("Practice","సాధన") + " (" + n + ")"] : [])], i => { panes.forEach((p,j) => p.hidden = i!==j); if (i) { flow.stop(); w && w.stop(); } else { flow.start(); w && w.start(); } });
    more.onclick = () => { T.pick(1); window.scrollTo(0,0); };
    h1.after(T.node,...panes);
    live[sec.id] = { on(){ T.pick(0); }, off(){ flow.stop(); w && w.stop(); }, full(){ T.pick(1); }, fullEl:full };
    panes.forEach((p,j) => p.hidden = j !== 0); [...T.node.children].forEach((b,j) => b.setAttribute("aria-selected", j===0));
  });

  /* ---------- playground ---------- */
  (function(){
    const root = $("#pgRoot"), modes = tabs([bi("Missions","Missions"),bi("Free play","స్వేచ్ఛగా")], i => { free = i===1; load(cur); });
    const pills = el("div","pills"), card = el("div","mission"), gr = el("div"), ar = el("div","areas"), term = el("div","term"), log = el("div","tlog"), form = el("form"), quick = el("div","quick"), win = el("div");
    form.innerHTML = '<span class="c">$</span><input aria-label="Type a git command" placeholder="git status" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go"><button>Run</button>'; term.append(log,quick,form); log.setAttribute("aria-live","polite");
    root.append(modes.node,pills,card,gr,win,term,ar); const inp = $("input",form), draw = Graph(gr); let g, cur = mem.get("mission",0), free = false, hist = [], hi = 0, hn = 0, won = false;
    ['git status','git add .','git commit -m "…"','git log --oneline --all','git diff','git switch ','git merge ','git reflog'].forEach(q => { const b = el("button","",esc(q)); b.type = "button"; b.onclick = () => { if (/ $|…/.test(q)) { inp.value = q.replace("…",""); inp.focus(); if (q.includes("…")) inp.setSelectionRange(inp.value.length-1,inp.value.length-1); } else exec(q); }; quick.append(b); });
    function paintP(){ pills.innerHTML = ""; pills.hidden = free; LEVELS.forEach((L,i) => { const b = el("button",solvedM.has(i)?"ok":"",(i+1) + (solvedM.has(i)?" ✓":"")); b.type = "button"; b.title = L.t; b.setAttribute("aria-label","Mission "+(i+1)+": "+L.t+(solvedM.has(i)?", solved":"")); b.setAttribute("aria-pressed",i===cur); b.onclick = () => load(i); pills.append(b); }); }
    function print(t,c){ const d = el("div",c||""); d.textContent = t; log.append(d); log.scrollTop = 1e6; }
    function load(i){
      cur = i; mem.set("mission",i); hn = 0; hist = []; hi = 0; won = false; g = GitSim(); log.textContent = ""; win.innerHTML = ""; paintP(); const L = LEVELS[i];
      if (free) { ['git init','echo "# Orders pipeline" > README.md','git add .','git commit -m "Initial commit"','git remote add origin x','git push -u origin main'].forEach(c => g.run(c));
        card.innerHTML = "<h3>" + bi("Free play","స్వేచ్ఛగా ఆడండి") + "</h3><p>" + bi('Try anything. Nothing can break. Make a file with <code>echo "text" &gt; file.py</code>. To act as a teammate who pushes to GitHub, type <code>teammate main "message" file.py "text"</code>.','ఏదైనా ప్రయత్నించండి, ఏదీ పాడవదు. File తయారుచేయడానికి <code>echo "text" &gt; file.py</code>. Teammate push చేసినట్టు చూడటానికి <code>teammate main "message" file.py "text"</code>.') + "</p>"; const r = el("button","mini-btn","Start again"); r.onclick = () => load(cur); card.append(r); }
      else { L.setup.forEach(c => g.run(c)); card.innerHTML = `<span class="chip">${L.lv}</span><h3>${i+1}. ${L.t}</h3><p>${bi(L.en,L.te)}</p>`; const hb = el("div"), r = el("div","row"), bh = el("button","mini-btn",bi("Hint","సూచన")), bs = el("button","mini-btn",bi("Show solution","జవాబు చూపు")), br = el("button","mini-btn",bi("Reset","మళ్లీ మొదలు")), le = el("a","","Open the lesson"); le.href = "#"+L.l;
        [bh,bs,br].forEach(b => b.type = "button"); bh.onclick = () => { if (hn < L.hints.length) hb.append(el("div","hintbox",esc(L.hints[hn++]))); if (hn === L.hints.length) bh.disabled = true; };
        bs.onclick = () => { hb.append(el("div","hintbox",L.sol.map(x => "<code>"+esc(x)+"</code>").join("<br>") + "<p>" + esc(L.why) + "</p>")); bs.disabled = true; }; br.onclick = () => load(cur); r.append(bh,bs,br,le); card.append(r,hb); }
      draw(g,true); areas(ar,g); print("Type a command and press Run.");
    }
    function exec(line){
      line = line.replace(/[“”]/g,'"').replace(/[‘’]/g,"'").replace(/—/g,"--").trim(); if (!line) return; hist.push(line); hi = hist.length; print("$ "+line,"c");
      if (line === "clear") { log.textContent = ""; return; } if (line === "help") { print("Try: git status, add, commit, log, diff, branch, switch, merge, rebase, reset, revert, restore, cherry-pick, stash, tag, fetch, pull, push, reflog. Also: echo, cat, ls, rm, touch, clear."); return; }
      const r = g.run(line); if (r.out) print(r.out, r.ok ? "" : "e"); draw(g); areas(ar,g);
      if (!free && !won) { let ok = false; try { ok = LEVELS[cur].ck(g,hist); } catch(e){} if (ok) { won = true; solvedM.add(cur); mem.set("missions",[...solvedM]); paintP(); win.innerHTML = '<div class="win"><p><b>' + bi("Mission complete","Mission పూర్తయింది") + '</b></p><p>' + esc(LEVELS[cur].why) + '</p></div>'; if (cur+1 < LEVELS.length) { const b = el("button","mini-btn go",bi("Next mission","తర్వాతి mission")); b.onclick = () => load(cur+1); win.firstChild.append(b); } } }
    }
    form.onsubmit = e => { e.preventDefault(); const v = inp.value; inp.value = ""; exec(v); };
    inp.onkeydown = e => { if (e.key === "ArrowUp" && hi > 0) { inp.value = hist[--hi]; e.preventDefault(); } if (e.key === "ArrowDown") { hi = Math.min(hist.length,hi+1); inp.value = hist[hi] || ""; e.preventDefault(); } };
    window.__pg = {load(i){ free = false; cur = i; modes.pick(0); }, exec};
    live.playground = {on(){ if (!g) modes.pick(0); else draw(g,true); }, off(){}};
  })();

  /* ---------- Python practice ---------- */
  (function(){
    const root = $("#pyRoot"), PYO = "https://cdn.jsdelivr.net/npm/pyodide@0.29.3/"; let cur = mem.get("problem",0), wk = null, ready = false, job = null;
    const HARN = 'import json, io, sys, traceback\ndef _go(src, helper, tests):\n    buf = io.StringIO(); old = sys.stdout; sys.stdout = buf\n    out = []; err = None\n    try:\n        g = {"__name__": "__main__"}\n        exec(helper, g)\n        try: exec(compile(src, "<your code>", "exec"), g)\n        except BaseException: err = traceback.format_exc(limit=-2)\n        if err is None:\n            for c, e in json.loads(tests):\n                try:\n                    want = eval(e, g); got = eval(c, g)\n                    out.append([c, got == want, repr(got), repr(want), ""])\n                except BaseException: out.append([c, False, "", e, traceback.format_exc(limit=-2)])\n    finally: sys.stdout = old\n    return json.dumps({"err": err, "tests": out, "print": buf.getvalue()[:4000]})\n';
    function worker(){ const src = 'const P="'+PYO+'";let py;const boot=(async()=>{importScripts(P+"pyodide.js");py=await loadPyodide({indexURL:P});py.runPython('+JSON.stringify(HARN)+');postMessage({up:1})})().catch(e=>postMessage({fail:String(e)}));onmessage=async m=>{await boot;try{const f=py.globals.get("_go");postMessage({res:JSON.parse(f(...m.data))});f.destroy()}catch(e){postMessage({fail:String(e)})}}'; return new Worker(URL.createObjectURL(new Blob([src],{type:"text/javascript"}))); }
    function run(args,btn,cb){
      if (job) return; if (!wk) { wk = worker(); ready = false; wk.onmessage = m => { if (m.data.up) { ready = true; if (job) { job.btn.textContent = "Running…"; arm(); } return; } const j = job; job = null; if (!j) { wk = null; return; } clearTimeout(j.t); j.btn.disabled = false; j.btn.textContent = "Run tests"; if (m.data.fail) wk = null; j.cb(m.data); }; wk.onerror = () => { const j = job; job = null; wk = null; if (j) { j.btn.disabled = false; j.btn.textContent = "Run tests"; j.cb({fail:"load"}); } }; }
      const arm = () => { job.t = setTimeout(() => { wk.terminate(); wk = null; const j = job; job = null; j.btn.disabled = false; j.btn.textContent = "Run tests"; j.cb({slow:1}); }, 8000); };
      job = {btn,cb}; btn.disabled = true; btn.textContent = ready ? "Running…" : "Loading Python…"; if (ready) arm(); wk.postMessage(args);
    }
    const pills = el("div","pills"), box = el("div"); root.append(pills,box);
    function paint(){ pills.innerHTML = ""; PROBLEMS.forEach((p,i) => { const b = el("button",solvedP.has(p.id)?"ok":"",(i+1)+(solvedP.has(p.id)?" ✓":"")); b.type = "button"; b.title = p.t; b.setAttribute("aria-label","Problem "+(i+1)+": "+p.t+(solvedP.has(p.id)?", solved":"")); b.setAttribute("aria-pressed",i===cur); b.onclick = () => load(i); pills.append(b); }); }
    function load(i){
      cur = i; mem.set("problem",i); paint(); const p = PROBLEMS[i]; box.innerHTML = "";
      const card = el("div","mission",`<span class="chip ${p.d}">${p.d}</span><h3>${i+1}. ${p.t}</h3><p>${bi(p.en,p.te)}</p><p><b>${bi("Example","ఉదాహరణ")}</b><br><code>${esc(p.tests[0][0])}</code><br>→ <code>${esc(p.tests[0][1])}</code></p>`);
      const code = el("div"), hints = el("div"), sol = el("div"), ta = el("textarea","pyed"), r = el("div","row"), go = el("button","mini-btn go","Run tests"), rs = el("button","mini-btn","Reset code"), res = el("div"); ta.value = mem.get("code-"+p.id,p.start); ta.spellcheck = false; ta.setAttribute("autocapitalize","off"); ta.setAttribute("autocorrect","off"); ta.setAttribute("aria-label","Your Python code"); go.type = rs.type = "button"; res.setAttribute("aria-live","polite");
      ta.oninput = () => mem.set("code-"+p.id,ta.value);
      ta.onkeydown = e => { const s = ta.selectionStart, v = ta.value, put = t => { e.preventDefault(); ta.setRangeText(t,s,ta.selectionEnd,"end"); ta.oninput(); }; if (e.key === "Tab" && !e.shiftKey) put("    "); if (e.key === "Enter") { if (e.ctrlKey || e.metaKey) { e.preventDefault(); go.click(); return; } const line = v.slice(v.lastIndexOf("\n",s-1)+1,s); put("\n" + line.match(/^ */)[0] + (/:\s*$/.test(line) ? "    " : "")); } };
      rs.onclick = () => { ta.value = p.start; ta.oninput(); res.innerHTML = ""; };
      go.onclick = () => { res.innerHTML = ""; run([ta.value.replace(/[“”]/g,'"').replace(/[‘’]/g,"'"),PY_HELP,JSON.stringify(p.tests)],go,d => {
        if (d.slow) return res.append(el("div","tres no","Stopped after 8 seconds. Look for a loop that never ends.")); if (d.fail) return res.append(el("div","tres no","Python could not load. Check your internet connection and press Run tests again."));
        const o = d.res; if (o.err) return res.append(el("div","tres no","<b>Your code has an error</b><pre>" + esc(o.err) + "</pre>")); const good = o.tests.filter(t => t[1]).length;
        res.append(el("p","","<b>" + good + " of " + o.tests.length + " tests pass</b>")); o.tests.forEach(t => res.append(el("div","tres "+(t[1]?"ok":"no"), (t[1]?"✓ ":"✗ ") + "<code>" + esc(t[0]) + "</code>" + (t[1] ? "" : t[4] ? "<pre>" + esc(t[4]) + "</pre>" : "<br>Got <code>" + esc(t[2]) + "</code><br>Expected <code>" + esc(t[3]) + "</code>")))); if (o.print) res.append(el("div","tres","<b>Printed</b><pre>" + esc(o.print) + "</pre>"));
        if (good === o.tests.length) { solvedP.add(p.id); mem.set("problems",[...solvedP]); paint(); const w = el("div","win","<p><b>" + bi("Solved","పూర్తయింది") + "</b></p><p>" + esc(p.say) + "</p>"); if (i+1 < PROBLEMS.length) { const b = el("button","mini-btn go",bi("Next problem","తర్వాతి problem")); b.onclick = () => { load(i+1); root.scrollIntoView(); }; w.append(b); } res.append(w); }
      }); };
      r.append(go,rs); code.append(ta,r,res);
      p.hints.forEach((h,k) => { const d = el("details","iq"); d.append(el("summary","","Hint "+(k+1)),el("p","",esc(h))); hints.append(d); }); hints.append(el("p","",`<a href="#${p.l}">Open the related lesson</a>`));
      sol.append(el("div","ex",'<div class="exh">Solution<span class="tag">Python</span></div><pre><code></code></pre>'),el("p","","<b>Cost:</b> " + esc(p.cx)),el("div","say","<p>" + esc(p.say) + "</p>")); $("code",sol).textContent = p.sol; if (window.__hiPy) $("code",sol).innerHTML = window.__hiPy(p.sol);
      const ps = [code,hints,sol], T = tabs([bi("Code","Code"),bi("Hints","సూచనలు"),bi("Solution","జవాబు")], k => ps.forEach((x,j) => x.hidden = j!==k)); box.append(card,T.node,...ps); T.pick(0);
    }
    window.__py = {load}; live.coding = {on(){ if (!box.firstChild) load(cur); }, off(){}};
  })();

  /* ---------- bug hunts ---------- */
  BUGS.forEach((b,i) => { const c = el("div","mission",`<h3>${i+1}. ${b.t}</h3><p>${bi(b.en,b.te)}</p><div class="ex bad"><div class="exh">Find the bug<span class="tag">Broken</span></div><pre><code class="yml">${esc(b.bad)}</code></pre></div>`), d = el("details","iq"); c.id = "bug"+i; d.innerHTML = `<summary>${bi("Show the fix","సరిచేసినది చూపు")}</summary><div class="ex good"><div class="exh">Fixed<span class="tag">Fix</span></div><pre><code class="yml">${esc(b.good)}</code></pre></div><p>${b.why} <a href="#${b.l}">Open the lesson</a></p>`; c.append(d); $("#bugRoot").append(c); });

  /* jump from a lesson's practice tab to the exact exercise */
  document.addEventListener("click", e => { const a = e.target.closest("[data-go]"); if (!a) return; const k = a.dataset.go[0], i = +a.dataset.go.slice(1); if (k === "m") setTimeout(() => window.__pg.load(i),30); if (k === "p") setTimeout(() => window.__py.load(i),30); if (k === "b") setTimeout(() => $("#bug"+i).scrollIntoView(),60); });
  let on = null; window.__enter = id => { document.body.dataset.page = id; if (on && live[on]) live[on].off(); on = id; if (live[id]) live[id].on(); };
  window.__reveal = node => { const s = node.closest("section.lesson"), L = s && live[s.id]; if (L && L.fullEl && L.fullEl.contains(node)) L.full(); };
})();
