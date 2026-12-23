
(function(){
  const store = {
    get(k, d){ try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch(e){ return d; } },
    set(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  };
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const lessons = [...document.querySelectorAll("section.lesson")];
  const side = document.getElementById("side");
  let done = new Set(store.get("airflow3-done", []));
  const LV = {B: "Beginner", I: "Intermediate", A: "Advanced", R: "Reference"};

  /* ---------- eyebrows ---------- */
  lessons.forEach(l => {
    if (l.id === "home") return;
    const e = document.createElement("p"); e.className = "eyebrow";
    e.innerHTML = `<span>${l.dataset.ch}</span>` + (l.dataset.lvl ? `<span class="lvl">${LV[l.dataset.lvl]}</span>` : l.dataset.p ? `<span class="lvl ${l.dataset.p}">${AFX.LVN[l.dataset.p]}</span>` : "") + (l.dataset.min ? `<span class="mins">~${l.dataset.min} min</span>` : "");
    l.insertBefore(e, l.firstElementChild);
  });

  /* ---------- syntax highlight + copy ---------- */
  const KW = new Set("from import as def return if else elif for in while not and or is None True False lambda with class try except finally raise pass yield assert async await".split(" "));
  const SQLKW = /^(SELECT|FROM|WHERE|GROUP|BY|ORDER|JOIN|LEFT|RIGHT|INNER|OUTER|FULL|ON|USING|AS|AND|OR|NOT|CASE|WHEN|THEN|ELSE|END|MERGE|INTO|MATCHED|UPDATE|SET|INSERT|DELETE|VALUES|TABLE|CREATE|REPLACE|IF|EXISTS|PARTITIONED|TBLPROPERTIES|OVER|PARTITION|DESC|ASC|UNION|ALL|NULL|TIMESTAMP|CALL|ALTER|WRITE|ORDERED|LIMIT|HAVING|DISTINCT|VERSION|OF|WITH|IN|IS|USE|SHOW|DESCRIBE|EXPLAIN|FORMATTED|BRANCH|TAG|ADD|COLUMN|RENAME|TO|DROP|FIELD|TYPE|INTERVAL|COUNT|SUM|MAX|MIN|AVG|ROW_NUMBER|RANK|DATE|SOURCE|TARGET|BETWEEN|LIKE|ANALYZE|COMPUTE|STATISTICS|FOR|COLUMNS|CACHE|UNCACHE|REFRESH|SYSTEM_TIME)$/;
  const esc = s => s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  const sqlify = t => t.replace(/\b([A-Z_]{2,})\b/g, w => SQLKW.test(w) ? '<span class="kw">'+w+'</span>' : w);
  function hiPy(src){
    const re = /("""[\s\S]*?"""|'''[\s\S]*?'''|[rfb]?"(?:\\.|[^"\\\n])*"|[rfb]?'(?:\\.|[^'\\\n])*'|#[^\n]*|\b\d[\d_]*(?:\.\d+)?\b|[A-Za-z_][A-Za-z0-9_]*)/g;
    let out = "", last = 0, m;
    while ((m = re.exec(src))) {
      out += esc(src.slice(last, m.index));
      const t = m[0];
      if (t.startsWith("#")) out += '<span class="cm">' + esc(t) + "</span>";
      else if (/^[rfb]?["']/.test(t)) out += '<span class="st">' + (t.length > 40 ? sqlify(esc(t)) : esc(t)) + "</span>";
      else if (/^\d/.test(t)) out += '<span class="nm">' + t + "</span>";
      else if (KW.has(t)) out += '<span class="kw">' + t + "</span>";
      else if (src[re.lastIndex] === "(") out += '<span class="fnc">' + t + "</span>";
      else out += t;
      last = re.lastIndex;
    }
    return out + esc(src.slice(last));
  }
  window.AFhi = hiPy; document.querySelectorAll("section.lesson").forEach(l => l._paint && l._paint());
  function hiSql(src){
    return src.split("\n").map(line => {
      const i = line.indexOf("--");
      const code = i >= 0 ? line.slice(0, i) : line, cm = i >= 0 ? line.slice(i) : "";
      let h = esc(code).replace(/('[^']*')/g, '<span class="st">$1</span>');
      h = h.replace(/(^|[^\w"'])([A-Za-z_]+)(?=[^\w]|$)/g, (all, pre, w) => SQLKW.test(w.toUpperCase()) && w === w.toUpperCase() ? pre + '<span class="kw">' + w + '</span>' : all);
      return h + (cm ? '<span class="cm">' + esc(cm) + '</span>' : "");
    }).join("\n");
  }
  function hiTxt(src){
    return esc(src).replace(/(^|\n)(\s*#[^\n]*)/g, '$1<span class="cm">$2</span>')
      .replace(/\b(ERROR|WARNING|WARN|Exception|SIGKILL|Traceback|AccessDeniedException|ThrottlingException|ModuleNotFoundError|CommitFailedException|UndefinedError|FAILED|AIR301|AIR302|killed|failed)\b/g, '<span class="hl">$1</span>');
  }
  document.querySelectorAll("pre > code:not(.live)").forEach(c => {
    const src = c.textContent;
    if (c.classList.contains("py")) c.innerHTML = hiPy(src);
    else if (c.classList.contains("sql")) c.innerHTML = hiSql(src);
    else if (!c.classList.contains("raw")) c.innerHTML = hiTxt(src);
    const pre = c.parentElement;
    if (pre.classList.contains("out")) return;
    const b = document.createElement("button");
    b.className = "cpy"; b.type = "button"; b.textContent = "Copy";
    b.addEventListener("click", () => {
      const ok = () => { b.textContent = "Copied"; setTimeout(() => b.textContent = "Copy", 1200); };
      const fallback = () => { const r = document.createRange(); r.selectNodeContents(c); const s = getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = "Selected — press Ctrl+C"; setTimeout(() => b.textContent = "Copy", 1800); };
      try { navigator.clipboard.writeText(src).then(ok, fallback); } catch(e){ fallback(); }
    });
    pre.appendChild(b);
  });

  /* ---------- animated step diagrams ---------- */
  document.querySelectorAll("figure.anim").forEach(fig => {
    const steps = [...fig.querySelectorAll("ol.asteps > li")];
    const n = steps.length; let cur = 1, timer = null;
    const svg = fig.querySelector("svg");
    const ctl = document.createElement("div"); ctl.className = "actl";
    ctl.innerHTML = '<button type="button" class="ab prev">◀ Back</button><button type="button" class="ab play">▶ Play</button><button type="button" class="ab next">Next ▶</button><button type="button" class="ab rst">↺ Restart</button><span class="acount"></span>';
    fig.querySelector(".stage").after(ctl);
    const [bPrev, bPlay, bNext, bRst] = ctl.querySelectorAll("button"), cnt = ctl.querySelector(".acount");
    const nums = v => (v || "").split(/[\s,]+/).filter(Boolean).map(Number);
    function render(){
      fig.querySelectorAll("[data-s]").forEach(el => el.classList.toggle("off", cur < +el.dataset.s));
      fig.querySelectorAll("[data-only]").forEach(el => el.classList.toggle("gone", !nums(el.dataset.only).includes(cur)));
      fig.querySelectorAll("[data-hi]").forEach(el => el.classList.toggle("hi", nums(el.dataset.hi).includes(cur)));
      steps.forEach((li, i) => { li.classList.toggle("cur", i + 1 === cur); li.classList.toggle("past", i + 1 < cur); });
      cnt.textContent = `Step ${cur} / ${n}`;
      bPrev.disabled = cur === 1; bNext.disabled = cur === n;
    }
    function stop(){ clearInterval(timer); timer = null; bPlay.textContent = "▶ Play"; }
    bPrev.onclick = () => { stop(); if (cur > 1) { cur--; render(); } };
    bNext.onclick = () => { stop(); if (cur < n) { cur++; render(); } };
    bRst.onclick = () => { stop(); cur = 1; render(); };
    bPlay.onclick = () => {
      if (timer) return stop();
      if (cur === n) cur = 1;
      bPlay.textContent = "❚❚ Pause"; render();
      timer = setInterval(() => { if (cur < n) { cur++; render(); } else stop(); }, reduce ? 4000 : 3200);
    };
    steps.forEach((li, i) => li.addEventListener("click", () => { stop(); cur = i + 1; render(); }));
    if (svg && reduce && svg.pauseAnimations) svg.pauseAnimations();
    render();
  });
  if (reduce) document.querySelectorAll("figure.dg svg").forEach(s => s.pauseAnimations && s.pauseAnimations());


  /* ---------- nav: must-know route or everything ---------- */
  const id = i => document.getElementById(i), P = i => "p-" + i;
  const STOPS = [
    ["The idea", "What Airflow does, its words, its parts", ["orchestration", "vocab", "architecture"], []],
    ["Write a DAG", "Tasks, order, passing values", ["dag-anatomy", "operators", "taskflow", "dependencies", "xcom"], ["first-dag", "fan-out", "pass-data"]],
    ["Run it every day", "Dates, schedules, old runs", ["schedule-basics", "logical-date", "templating", "catchup"], ["ist-schedule", "yesterday", "window"]],
    ["Make it survive the night", "Retries, waits, safe reruns", ["lifecycle", "retries", "deferrable", "best-practices"], ["retries", "fail-fast", "idempotent"]],
    ["Real patterns", "Branches, one task per file, data that starts DAGs", ["branching", "mapping", "assets"], ["branch-join", "map-tables", "assets"]],
    ["On AWS", "Glue, MWAA, deploys", ["op-glue", "mwaa-what", "mwaa-deploy", "mwaa-iam"], ["sensor-glue", "glue-athena-sns", "redshift-pool"]],
    ["Interview ready", "A full project, debugging, design", ["project-1", "debugging", "system-design", "iq-intermediate", "scenarios"], ["fix-dag", "topo-sort", "capstone"]]
  ];
  // the shared study tools read lesson links from <nav>; list every lesson there, also in must-know mode
  const every = document.createElement("nav"); every.hidden = true; every.setAttribute("aria-hidden", "true"); lessons.forEach(l => { const a = document.createElement("a"); a.href = "#" + l.id; a.textContent = l.dataset.t; every.append(a); }); document.body.prepend(every);
  const all = [], must = [];
  lessons.forEach(l => { let c = all.find(c => c.name === l.dataset.ch); if (!c) all.push(c = {name: l.dataset.ch, items: []}); c.items.push(l); });
  STOPS.forEach(([n, , ls, ps], i) => must.push({name: `${i + 1}. ${n}`, items: [...ls, ...ps.map(P)].map(id)}));
  must.unshift({name: "Start here", items: [id("home"), id("coding-round")]});
  let mode = store.get("airflow3-mode", "must"), open = null, current = null;
  const sets = () => mode === "must" ? must : all, flat = () => sets().flatMap(c => c.items);
  const chOf = l => (sets().find(c => c.items.includes(l)) || {}).name;
  function buildNav(){
    side.innerHTML = `<div class="seg" role="group" aria-label="Lesson list"><button type="button" data-m="must" aria-pressed="${mode === "must"}">Must-know route</button><button type="button" data-m="all" aria-pressed="${mode === "all"}">All ${lessons.length - 1}</button></div>`;
    side.querySelectorAll(".seg button").forEach(b => b.onclick = () => { mode = b.dataset.m; store.set("airflow3-mode", mode); open = null; buildNav(); pager(); if (search.value) search.dispatchEvent(new Event("input")); });
    if (open === null) open = chOf(current);
    sets().forEach(ch => {
      const d = document.createElement("div"), cl = open !== ch.name && ch.name !== "Start here"; d.className = "chap" + (cl ? " closed" : ""); d.dataset.n = ch.name;
      const b = document.createElement("button"); b.type = "button"; b.innerHTML = `<span>${ch.name}</span><span>${ch.items.filter(l => done.has(l.id)).length}/${ch.items.filter(l => l.id !== "home").length}</span>`; b.setAttribute("aria-expanded", !cl);
      b.onclick = () => { open = open === ch.name ? "" : ch.name; side.querySelectorAll(".chap").forEach(x => { const c = x.dataset.n !== open && x.dataset.n !== "Start here"; x.classList.toggle("closed", c); x.querySelector("button").setAttribute("aria-expanded", !c); }); };
      const ul = document.createElement("ul");
      ch.items.forEach(l => { const li = document.createElement("li"); li.dataset.id = l.id; li.innerHTML = `<a href="#${l.id}"><span class="ck">${done.has(l.id) ? "✓" : ""}</span><span>${l.dataset.t}</span>${l.dataset.p ? `<span class="lv" title="Coding problem">code</span>` : ""}</a>`; ul.appendChild(li); });
      d.append(b, ul); side.appendChild(d);
    });
    const nr = document.createElement("div"); nr.id = "noRes"; nr.hidden = true; nr.textContent = "No lessons match. Try a shorter word."; side.appendChild(nr);
    const m = must.flatMap(c => c.items).filter(l => l.id !== "home"); id("prog").textContent = `${m.filter(l => done.has(l.id)).length}/${m.length} must-know done`;
    markActive(); home();
  }
  function home(){
    const r = id("route"); if (!r) return;
    r.innerHTML = STOPS.map(([n, d, ls, ps], i) => { const its = [...ls, ...ps.map(P)], ok = its.every(x => done.has(x)); return `<li class="${ok ? "dn" : ""}"><span class="stn">${ok ? "✓" : i + 1}</span><h3>${n}</h3><p>${d}</p><div class="lk">${ls.map(x => `<a class="${done.has(x) ? "v" : ""}" href="#${x}">${id(x).dataset.t}</a>`).join("")}${ps.map(x => `<a class="cd ${done.has(P(x)) ? "v" : ""}" href="#p-${x}">Code: ${id(P(x)).dataset.t}</a>`).join("")}</div></li>`; }).join("");
    const nx = must.flatMap(c => c.items).find(l => l.id !== "home" && l.id !== "coding-round" && !done.has(l.id)), g = id("goNext"); if (nx) { g.href = "#" + nx.id; g.textContent = (done.size ? "Continue: " : "Start: ") + nx.dataset.t + " →"; }
    id("labs").innerHTML = Object.values(AFX.LN).map(([l, n, t]) => `<a href="#${l}" data-try="1"><b>${n}</b><span>${t}</span></a>`).join("");
    id("homeGrid").innerHTML = all.filter(c => c.name !== "Start here").map(ch => `<a href="#${ch.items[0].id}"><em>${ch.items.length} ${ch.name.startsWith("Code") ? "problems" : "lessons"}</em><b>${ch.name}</b><span>${ch.items.slice(0, 3).map(l => l.dataset.t).join(" · ")}${ch.items.length > 3 ? " …" : ""}</span></a>`).join("");
    id("board").innerHTML = all.filter(c => c.name.startsWith("Code")).map(c => `<h3>${c.name.slice(6)}</h3><table class="board">${c.items.filter(l => l.dataset.p).map(l => `<tr><td>${done.has(l.id) ? "✓" : ""}</td><td><a href="#${l.id}">${l.dataset.t}</a></td><td class="lv l${l.dataset.p}">${AFX.LVN[l.dataset.p]}</td><td class="mi">${l.dataset.min} min</td></tr>`).join("")}</table>`).join("");
  }
  id("home").addEventListener("click", e => { const a = e.target.closest("[data-try]"); if (a) setTimeout(() => { const s = document.querySelector(a.getAttribute("href")); s._tab && s._tab(1); }, 60); });
  const nb = document.createElement("div"); nb.className = "navbtns";
  function pager(){
    let f = flat(); let i = f.indexOf(current); if (i < 0) { f = lessons; i = f.indexOf(current); } const p = f[i - 1], n = f[i + 1];
    nb.innerHTML = (p ? `<a class="btn ghost" href="#${p.id}">← ${p.dataset.t}</a>` : "<span></span>") + (current.id !== "home" ? `<button class="btn ghost markdone" type="button" data-id="${current.id}"></button>` : "") + (n && current.id !== "home" ? `<a class="btn" href="#${n.id}">${n.dataset.t} →</a>` : "<span></span>"); current.appendChild(nb); paintDone();
  }
  function paintDone(){ const b = nb.querySelector(".markdone"); if (!b) return; const on = done.has(b.dataset.id); b.textContent = on ? "✓ Done" : "Mark as done"; b.classList.toggle("done", on); b.classList.toggle("ghost", !on); }
  const save = () => { store.set("airflow3-done", [...done]); paintDone(); buildNav(); };
  document.addEventListener("click", e => { const b = e.target.closest(".markdone"); if (b) { done.has(b.dataset.id) ? done.delete(b.dataset.id) : done.add(b.dataset.id); save(); } });
  document.addEventListener("solved", e => { done.add(e.detail); save(); });
  function markActive(){ side.querySelectorAll("li a").forEach(a => a.classList.toggle("on", !!current && a.getAttribute("href") === "#" + current.id)); }
  function show(){
    const h = decodeURIComponent((location.hash || "#home").slice(1)), l = id(h), target = l && l.classList.contains("lesson") ? l : (l ? l.closest("section.lesson") : null) || lessons[0];
    if (current !== target) {
      lessons.forEach(x => x.classList.toggle("show", x === target)); current = target; side.classList.remove("open"); search.value = ""; open = null; buildNav(); pager(); window.scrollTo(0, 0);
      const on = side.querySelector("a.on"); if (on) on.scrollIntoView({block: "nearest"}); window.scrollTo(0, 0);
      document.title = target.id === "home" ? "Apache Airflow 3 & MWAA for AWS Data Engineers" : target.dataset.t + " · Airflow·DE";
    }
    if (l && l !== target) l.scrollIntoView();
  }
  window.addEventListener("hashchange", show);
  window.addEventListener("load", () => setTimeout(() => { if (current && (location.hash || "#home") === "#" + current.id) window.scrollTo(0, 0); }, 0));
  const search = id("search"), texts = Object.fromEntries(lessons.map(l => [l.id, (l.dataset.t + " " + l.dataset.ch + " " + l.textContent).toLowerCase()]));
  search.addEventListener("input", () => {
    const q = search.value.trim().toLowerCase(); let any = false;
    if (q && mode === "must") { mode = "all"; buildNav(); }
    side.querySelectorAll(".chap").forEach(ch => { let vis = 0; ch.querySelectorAll("li").forEach(li => { const m = !q || q.split(/\s+/).every(w => texts[li.dataset.id].includes(w)); li.hidden = !m; if (m) vis++; }); ch.hidden = vis === 0; ch.classList.toggle("closed", q ? false : ch.dataset.n !== open && ch.dataset.n !== "Start here"); if (vis) any = true; });
    id("noRes").hidden = any; if (!q) { mode = store.get("airflow3-mode", "must"); buildNav(); } else side.classList.add("open");
  });
  document.addEventListener("keydown", e => {
    const t = document.activeElement, typing = /INPUT|TEXTAREA|SELECT/.test(t.tagName) || t.getAttribute("role") === "tab";
    if (e.key === "/" && !typing) { e.preventDefault(); search.focus(); }
    if (typing || e.altKey || e.ctrlKey || e.metaKey) return; const f = flat(), i = f.indexOf(current);
    if (e.key === "ArrowRight" && i >= 0 && f[i + 1]) location.hash = f[i + 1].id; if (e.key === "ArrowLeft" && i > 0) location.hash = f[i - 1].id;
  });
  id("menuBtn").addEventListener("click", () => side.classList.toggle("open"));
  id("themeBtn").addEventListener("click", () => { const root = document.documentElement, dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; root.dataset.theme = dark ? "light" : "dark"; store.set("airflow3-theme", root.dataset.theme); });
  const th = store.get("airflow3-theme", null); if (th) document.documentElement.dataset.theme = th;
  const lang = l => { document.documentElement.lang = l; store.set("airflow3-lang", l); document.querySelectorAll(".lng button").forEach(b => b.setAttribute("aria-pressed", b.dataset.l === l)); };
  document.querySelectorAll(".lng button").forEach(b => b.onclick = () => lang(b.dataset.l)); lang(store.get("airflow3-lang", "en"));

  /* ---------- quiz ---------- */
  const box = document.getElementById("quizBox");
  if (box && window.QUIZ) {
    let score = 0, answered = 0;
    window.QUIZ.forEach((q, qi) => {
      const d = document.createElement("div"); d.className = "qq";
      d.innerHTML = `<p>${qi+1}. ${q[0]}</p>` + q[1].map((o, oi) => `<label><input type="radio" name="q${qi}" id="q${qi}o${oi}" value="${oi}"> ${o}</label>`).join("") + `<div class="why" hidden></div>`;
      d.addEventListener("change", e => {
        if (d.dataset.done) return; d.dataset.done = 1; answered++;
        const pick = +e.target.value, ok = pick === q[2]; if (ok) score++;
        d.querySelectorAll("label").forEach((lb, i) => { if (i === q[2]) lb.classList.add("good"); else if (i === pick) lb.classList.add("bad"); lb.querySelector("input").disabled = true; });
        const w = d.querySelector(".why"); w.hidden = false; w.innerHTML = (ok ? "<b>Correct.</b> " : "<b>Not quite.</b> ") + q[3];
        document.getElementById("quizScore").textContent = `Score: ${score}/${answered}` + (answered === window.QUIZ.length ? (score >= Math.ceil(window.QUIZ.length * .85) ? " — you are ready." : " — revisit the lessons behind the ones you missed.") : "");
      });
      box.appendChild(d);
    });
  }
  show();
})();
