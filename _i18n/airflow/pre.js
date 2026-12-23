/* Builds tabs, labs, scenes and coding pages. Runs before the main script. */
(function(){
const D = window.AF, $ = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h !== undefined) e.innerHTML = h; return e; };
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches, NS = "http://www.w3.org/2000/svg";
const esc = s => String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
const sv = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const ICON = {ok:"✓", no:"✕", sk:"⤼", rt:"↻", df:"⏳"};

/* ---------- scene player ---------- */
const seen = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { seen.unobserve(e.target); e.target._go && e.target._go(); } }), {threshold: .45});
function Scene(host, spec, opt){
  opt = opt || {};
  const box = $("div", "scene"), stage = $("div", "st"), cap = $("p", "cap"), bar = $("div", "bar"); cap.setAttribute("aria-live", "polite");
  bar.innerHTML = '<button type="button" class="ab b">◀ Back</button><button type="button" class="ab play">▶ Play</button><button type="button" class="ab n">Next ▶</button><span class="dots"></span>';
  box.append(stage, cap, bar); host.appendChild(box);
  const N = spec.nodes, S = spec.steps, n = S.length, dots = bar.querySelector(".dots"), [bB, bP, bN] = bar.querySelectorAll("button");
  if (n <= 24) S.forEach((_, i) => { const d = $("i"); d.onclick = () => { stop(); go(i, true); }; dots.appendChild(d); }); else dots.textContent = "";
  const states = []; let acc = {}; S.forEach(s => { acc = Object.assign({}, acc, s.st); states.push(acc); });
  let cur = -1, timer = null, el = {}, eg = {}, flip = null, raf = 0;
  const cols = Math.max(...N.map(x => x.c)) + 1, rows = Math.max(...N.map(x => x.r)) + 1;
  function draw(){
    const w = stage.clientWidth || 700, f = cols * 176 * .74 > w && rows < cols + 2; if (f === flip) return; flip = f;
    stage.innerHTML = ""; el = {}; eg = {};
    const C = f ? rows : cols, R = f ? cols : rows, W = 148, H = 56, GX = f ? 30 : 46, GY = 34, long = spec.edges.some(([a, b]) => { const p = N.find(x => x.id === a), q = N.find(x => x.id === b); return f ? p.r === q.r && Math.abs(p.c - q.c) > 1 : p.c === q.c && Math.abs(p.r - q.r) > 1; }), vw = C * W + (C - 1) * GX + (long ? 48 : 12), top = spec.edges.some(([a, b]) => { const p = N.find(x => x.id === a), q = N.find(x => x.id === b); return f ? p.c === q.c && Math.abs(p.r - q.r) > 1 : p.r === q.r && Math.abs(p.c - q.c) > 1; }) ? 22 : 0, vh = R * H + (R - 1) * GY + 12 + top;
    const svg = sv("svg", {viewBox: `0 0 ${vw} ${vh}`, role: "img", "aria-label": "Diagram: " + N.map(x => x.l).join(", ")}, stage); svg.style.maxWidth = Math.round(vw * 1.25) + "px"; svg.style.margin = "0 auto";
    const P = {}; N.forEach(x => { const c = f ? x.r : x.c, r = f ? x.c : x.r; P[x.id] = {x: 6 + c * (W + GX), y: 6 + top + r * (H + GY), c, r}; });
    spec.edges.forEach(([a, b]) => {
      const p = P[a], q = P[b]; if (!p || !q) return; let d;
      const cx = p.x + W / 2, qx = q.x + W / 2, cy = p.y + H / 2, qy = q.y + H / 2;
      if (p.r === q.r) { const s = q.x > p.x ? 1 : -1, x1 = s > 0 ? p.x + W : p.x, x2 = s > 0 ? q.x : q.x + W; d = Math.abs(p.c - q.c) > 1 ? `M${cx},${p.y} C${cx},${p.y - 26} ${qx},${q.y - 26} ${qx},${q.y}` : `M${x1},${cy} L${x2},${qy}`; }
      else if (p.c === q.c) { const s = q.y > p.y; if (Math.abs(p.r - q.r) > 1) d = `M${p.x + W},${cy} C${p.x + W + 34},${cy} ${q.x + W + 34},${qy} ${q.x + W},${qy}`; else d = `M${cx},${s ? p.y + H : p.y} L${qx},${s ? q.y : q.y + H}`; }
      else if (f) { const s = q.y > p.y, y1 = s ? p.y + H : p.y, y2 = s ? q.y : q.y + H, m = (y1 + y2) / 2; d = `M${cx},${y1} C${cx},${m} ${qx},${m} ${qx},${y2}`; }
      else { const s = q.x > p.x, x1 = s ? p.x + W : p.x, x2 = s ? q.x : q.x + W, m = (x1 + x2) / 2; d = `M${x1},${cy} C${m},${cy} ${m},${qy} ${x2},${qy}`; }
      eg[a + ">" + b] = sv("path", {d, class: "eg", "marker-end": "url(#arrS)"}, svg);
    });
    N.forEach(x => {
      const p = P[x.id], g = sv("g", {class: "nd", transform: `translate(${p.x},${p.y})`}, svg);
      sv("rect", {width: W, height: H, rx: 9}, g);
      const lab = x.l.length > 19 ? x.l.slice(0, 18) + "…" : x.l, small = x.l.length > 15;
      const t = sv("text", {x: 10, y: x.s ? 24 : 33, "font-weight": 600}, g); t.style.fontSize = small ? "12px" : "14px"; t.textContent = lab;
      if (x.s) { const u = sv("text", {x: 10, y: 43, class: "s"}, g); u.textContent = x.s.length > 24 ? x.s.slice(0, 23) + "…" : x.s; }
      sv("circle", {cx: W - 13, cy: 14, r: 7, class: "spin"}, g);
      const ic = sv("text", {x: W - 13, y: 19, class: "ic"}, g); if (x.m) { sv("rect", {x: 5, y: 5, width: W, height: H, rx: 9, opacity: .35}, g); g.insertBefore(g.lastChild, g.firstChild); }
      const ti = sv("title", {}, g); ti.textContent = x.l; el[x.id] = {g, ic};
    });
    el.svg = svg; if (cur >= 0) paint(cur);
  }
  function paint(i){ const s = states[i]; N.forEach(x => { const v = s[x.id] || ""; el[x.id].g.setAttribute("class", "nd " + v); el[x.id].ic.textContent = ICON[v] || ""; }); }
  function send(list){
    cancelAnimationFrame(raf); el.svg.querySelectorAll(".pk").forEach(x => x.remove()); Object.values(eg).forEach(e => e.classList.remove("on"));
    const it = list.map(([k, label]) => { const p = eg[k]; if (!p) return null; p.classList.add("on"); const g = sv("g", {class: "pk"}, el.svg); if (label) { const w = label.length * 7.4 + 14; sv("rect", {x: -w / 2, y: -11, width: w, height: 22, rx: 11}, g); const t = sv("text", {y: 4}, g); t.textContent = label; } else sv("circle", {r: 7}, g); return {p, g, L: p.getTotalLength()}; }).filter(Boolean);
    if (!it.length) return; const t0 = performance.now(), T = reduce ? 1 : 1100;
    (function f(t){ const k = Math.max(0, Math.min(1, (t - t0) / T)), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; it.forEach(x => { const q = x.p.getPointAtLength(x.L * (reduce ? .5 : e)); x.g.setAttribute("transform", `translate(${q.x},${q.y})`); }); if (k < 1) raf = requestAnimationFrame(f); else if (!reduce) setTimeout(() => it.forEach(x => x.g.remove()), 350); })(t0);
  }
  function go(i, jump){ draw(); cur = i; cap.innerHTML = `<b>${i + 1}.</b> ` + S[i].cap; paint(i); send(S[i].pk || []); [...dots.children].forEach((d, k) => d.className = k === i ? "c" : k < i ? "p" : ""); bB.disabled = i === 0; bN.disabled = i === n - 1; }
  function stop(){ clearInterval(timer); timer = null; bP.textContent = cur === n - 1 ? "↺ Replay" : "▶ Play"; }
  function play(){ if (timer) return stop(); if (cur === n - 1) go(0); bP.textContent = "❚❚ Pause"; timer = setInterval(() => { if (!box.isConnected || !box.offsetParent) return stop(); if (cur < n - 1) { go(cur + 1); if (cur === n - 1) stop(); } else stop(); }, opt.speed || 3300); }
  bB.onclick = () => { stop(); if (cur > 0) go(cur - 1); }; bN.onclick = () => { stop(); if (cur < n - 1) go(cur + 1); stop(); }; bP.onclick = play;
  new ResizeObserver(() => { if (stage.clientWidth) draw(); }).observe(stage);
  box._go = () => { go(0); if (!reduce) play(); }; seen.observe(box); cap.innerHTML = S[0].cap;
  return box;
}
function parseScene(a){
  const nodes = a[0].split(";").map(x => { const [id, r] = [x.slice(0, x.indexOf(":")), x.slice(x.indexOf(":") + 1)], at = r.lastIndexOf("@"), [l, s] = r.slice(0, at).split("|"), [c, w] = r.slice(at + 1).split(","); return {id, l, s, c: +c, r: +w}; });
  const steps = a[2].map(s => { const p = s.split("|").map(y => y.trim()), pk = []; const re = /(\w+>\w+)(?::((?:(?!\s\w+>\w+).)+))?/g; let m; while ((m = re.exec(p[2]))) pk.push([m[1], m[2]]); return {cap: p[0], st: Object.fromEntries(p[1].split(/\s+/).filter(Boolean).map(y => y.split("="))), pk}; });
  return {nodes, edges: a[1].split(";").map(e => e.split(">")), steps};
}

/* ---------- quick check ---------- */
function quick(host, q){
  const d = $("div", "qc"); d.append($("p", "", q[0])); const y = $("p", "y"); y.hidden = true;
  const bs = q[1].map((o, i) => { const b = $("button", "o", o); b.type = "button"; b.onclick = () => { bs.forEach((x, k) => { x.disabled = true; if (k === q[2]) x.classList.add("g"); }); if (i !== q[2]) b.classList.add("b"); y.hidden = false; y.innerHTML = (i === q[2] ? "<b>Right.</b> " : "<b>Not quite.</b> ") + q[3]; }; d.append(b); return b; });
  d.append(y); host.append(d);
}

/* ---------- labs ---------- */
const LAB = {};
const pad = x => String(x).padStart(2, "0"), dd = d => `${d.getUTCDate()} ${["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][d.getUTCMonth()]}`, iso = d => d.toISOString().slice(0, 10);
LAB.schedule = h => {
  h.innerHTML = `<h3>Schedule lab: which runs are created, and what is ds?</h3><p class="do">The DAG runs daily at 02:00 UTC. Its start date is 7 December. Choose when you switch it on.</p>
  <div class="ctl"><label>Style<select class="a"><option value="t">Airflow 3 default (plain cron)</option><option value="i">Interval style (Airflow 2 default)</option></select></label>
  <label>Switched on: <output></output><input type="range" class="b" min="8" max="14" value="12"></label><label class="ck"><input type="checkbox" class="c"> catchup=True</label></div><div class="runs"></div><p class="say2"></p>`;
  const [a, b, c] = ["a", "b", "c"].map(x => h.querySelector("." + x)), o = h.querySelector("output"), r = h.querySelector(".runs"), s = h.querySelector(".say2");
  const run = () => {
    const iv = a.value === "i", on = +b.value; o.textContent = `${on} Dec, 12:00`; const first = iv ? 8 : 7; let made = 0, html = "";
    for (let d = first; d <= on + 1; d++) { const due = d <= on, yes = due && (c.checked || d === on), ds = `2026-12-${pad(iv ? d - 1 : d)}`; if (yes) made++;
      html += `<div class="${yes ? "" : due ? "x" : "f"}"><b>${due ? yes ? "Created" : "Not created" : "Next run"}</b>due ${pad(d)} Dec 02:00<br>ds = ${ds}<br>${iv ? `covers ${pad(d - 1)} → ${pad(d)} Dec` : "no window"}</div>`; }
    r.innerHTML = html; s.innerHTML = `<b>${made} run${made > 1 ? "s" : ""} start${made > 1 ? "" : "s"} at once.</b> ` + (c.checked ? "Catchup creates every run that was missed since the start date." : "Without catchup only the latest due run is created.") + (iv ? ` The run due on ${on} Dec is labelled <b>${on - 1} Dec</b>, because it covers the day before.` : ` The run due on ${on} Dec is labelled <b>${on} Dec</b>. For yesterday's data use <code>{{ macros.ds_add(ds, -1) }}</code>.`);
  }; h.addEventListener("input", run); run();
};
LAB.rules = h => {
  h.innerHTML = `<h3>Trigger rule lab: will my task run?</h3><p class="do">Three tasks run before yours. Tap each one to change how it ended.</p><div class="ups"></div><div class="rules"></div><p class="say2"></p>`;
  const st = ["ok", "ok", "ok"], nm = {ok: "✓ success", no: "✕ failed", sk: "⤼ skipped"}, u = h.querySelector(".ups"), r = h.querySelector(".rules"), s = h.querySelector(".say2");
  const R = {all_success: (o, n, k) => o === 3 ? 1 : n ? 2 : 0, none_failed_min_one_success: (o, n, k) => n ? 2 : o ? 1 : 0, all_done: () => 1, one_failed: (o, n) => n ? 1 : 0, one_success: (o, n) => o ? 1 : n ? 2 : 0, none_failed: (o, n) => n ? 2 : 1, all_failed: (o, n) => n === 3 ? 1 : 0, always: () => 1};
  const use = {all_success: "normal steps (default)", none_failed_min_one_success: "join after a branch", all_done: "cleanup", one_failed: "alert"};
  st.forEach((_, i) => { const b = $("button", "chip"); b.type = "button"; b.onclick = () => { st[i] = {ok: "no", no: "sk", sk: "ok"}[st[i]]; run(); }; u.append(b); });
  const run = () => { [...u.children].forEach((b, i) => { b.className = "chip " + st[i]; b.textContent = `task ${i + 1}: ${nm[st[i]]}`; }); const c = x => st.filter(y => y === x).length;
    r.innerHTML = Object.keys(R).map(k => { const v = R[k](c("ok"), c("no"), c("sk")); return `<div class="${["sk", "run", "uf"][v]}"><span>${k}</span><b>${["skipped", "runs", "upstream failed"][v]}</b></div>`; }).join("");
    s.innerHTML = c("sk") && !c("no") && c("ok") ? "This is what a branch looks like. <b>all_success is skipped</b>, and none_failed_min_one_success runs." : c("no") ? "Something failed: the normal step is blocked, while cleanup (all_done) and alert (one_failed) run." : "All good. Now make one of them \"skipped\", as after a branch."; }; run();
};
LAB.slots = h => {
  h.innerHTML = `<h3>Worker slot lab: who is only waiting?</h3><p class="do">Eight Glue tasks, four worker slots. Each task works for a moment, then waits for Glue. Press Start for each style.</p>
  <div class="ctl"><label>Style<select><option value="p">Normal (holds the slot)</option><option value="d">deferrable=True</option></select></label><button type="button" class="btn">▶ Start</button></div>
  <p class="lbl2">Worker slots</p><div class="slots a"></div><p class="lbl2">Triggerer (costs no slot)</p><div class="slots tr b"></div><p class="say2">Pick a style and press Start.</p>`;
  const A = h.querySelector(".a"), B = h.querySelector(".b"), sel = h.querySelector("select"), go = h.querySelector(".btn"), s = h.querySelector(".say2"); let tm;
  const paint = (w, t) => { A.innerHTML = [0,1,2,3].map(i => w[i] ? `<div class="${w[i].wait ? "i" : "u"}">glue ${w[i].id}<br>${w[i].wait ? "waiting…" : "working"}</div>` : "<div>free</div>").join(""); B.innerHTML = t.length ? t.map(x => `<div class="u">glue ${x.id}</div>`).join("") : "<div>nothing</div>"; }; paint([], []);
  const hist = {};
  go.onclick = () => { clearInterval(tm); const d = sel.value === "d", q = [1,2,3,4,5,6,7,8].map(id => ({id, ph: 0, t: 0})); let w = [], tr = [], done = 0, min = 0;
    const step = () => { min += 5; w.forEach(x => { x.t += 5; if (x.ph === 0 && x.t >= 5) { x.ph = 1; x.t = 0; if (d) { x.out = 1; tr.push(x); } else x.wait = 1; } else if (x.ph === 1 && !d && x.t >= 40) { x.ph = 2; x.t = 0; x.wait = 0; } else if (x.ph === 2 && x.t >= 5) { x.out = 1; x.fin = 1; done++; } });
      w = w.filter(x => !x.out); tr.forEach(x => { x.g = (x.g || 0) + 5; }); tr = tr.filter(x => { if (x.g > 40) { x.out = 0; x.ph = 2; x.t = 0; q.unshift(x); return false; } return true; });
      while (w.length < 4 && q.length) w.push(q.shift()); paint(w, tr);
      s.innerHTML = `Minute ${min}: ${done} of 8 done, ${w.filter(x => x.wait).length} slots only waiting, ${4 - w.length} free.`;
      if (done === 8) { clearInterval(tm); hist[d ? "d" : "p"] = min; s.innerHTML = `<b>All 8 done after ${min} minutes.</b> ` + (hist.p && hist.d ? `Normal: ${hist.p} minutes. Deferrable: ${hist.d} minutes, with the same four slots.` : d ? "While Glue worked, the slots were free for other DAGs. Now try Normal." : "Slots were blocked by tasks that did nothing. Now try deferrable."); } };
    while (w.length < 4) w.push(q.shift()); paint(w, tr); tm = setInterval(step, reduce ? 350 : 550); };
};
LAB.retry = h => {
  h.innerHTML = `<h3>Retry lab: how long until the alert?</h3><p class="do">Change the settings. Red is a failed try, yellow is the wait before the next one.</p>
  <div class="ctl"><label>retries<input type="number" class="r" min="0" max="8" value="4"></label><label>retry_delay (min)<input type="number" class="d" min="1" max="60" value="2"></label><label>max_retry_delay (min)<input type="number" class="m" min="1" max="240" value="20"></label><label class="ck"><input type="checkbox" class="e" checked> exponential backoff</label></div><div class="wt"></div><p class="say2"></p>`;
  const v = x => h.querySelector("." + x), run = () => { const n = Math.max(0, Math.min(8, +v("r").value || 0)), d = Math.max(1, +v("d").value || 1), m = Math.max(1, +v("m").value || 1), w = []; for (let i = 0; i < n; i++) w.push(Math.min(m, v("e").checked ? d * 2 ** i : d));
    const tot = w.reduce((a, b) => a + b, 0); h.querySelector(".wt").innerHTML = '<i class="t">✕</i>' + w.map(x => `<i class="w" style="flex:${x} 1 0">${x}m</i><i class="t">✕</i>`).join("");
    v("say2").innerHTML = `<b>${n + 1} tries.</b> If all fail, the alert comes after about <b>${tot} minutes</b> of waiting. ` + (tot > 60 ? "Too long for a report that is due in an hour." : tot < 5 ? "Short: a throttled API may still be busy." : "Enough time for throttling to pass.") + " Real waits vary a little, because Airflow adds some randomness."; }; h.addEventListener("input", run); run();
};
LAB.asset = h => {
  h.innerHTML = `<h3>Asset lab: when does the mart start?</h3><p class="do">Press the buttons as if the two ingest DAGs just finished.</p><div class="ctl"><label>sales_mart schedule<select><option value="and">orders &amp; customers (both)</option><option value="or">orders | customers (either)</option></select></label></div>
  <div class="ups"><button type="button" class="chip o">Update orders</button><button type="button" class="chip c">Update customers</button><button type="button" class="chip z">Start again</button></div><div class="res3"><div><h4>orders</h4><span class="n1 n">0</span> waiting</div><div><h4>customers</h4><span class="n2 n">0</span> waiting</div><div class="good"><h4>sales_mart runs</h4><span class="n3 n">0</span></div></div><p class="say2">Nothing has happened yet.</p>`;
  let a = 0, b = 0, m = 0; const sel = h.querySelector("select"), s = h.querySelector(".say2"), up = t => { h.querySelector(".n1").textContent = a; h.querySelector(".n2").textContent = b; h.querySelector(".n3").textContent = m; s.innerHTML = t; };
  const ev = k => { k === "o" ? a++ : b++; const go = sel.value === "and" ? a && b : a || b; if (go) { const t = `<b>The mart starts</b> and uses up ${a} orders update${a === 1 ? "" : "s"} and ${b} customers update${b === 1 ? "" : "s"} in one run.`; a = b = 0; m++; up(t); } else up(`Still waiting for ${a ? "customers" : "orders"}. ${a + b > 1 ? "More updates of the same asset don't start it." : ""}`); };
  h.querySelector(".o").onclick = () => ev("o"); h.querySelector(".c").onclick = () => ev("c"); const z = () => { a = b = m = 0; up("Nothing has happened yet."); }; h.querySelector(".z").onclick = z; sel.onchange = z;
};
LAB.idem = h => {
  h.innerHTML = `<h3>Run-it-twice lab: which load is safe?</h3><p class="do">The real revenue of 24 December is 300. Press Run once, then press it again, as a retry would.</p><div class="ctl"><button type="button" class="btn go">▶ Run the load</button><button type="button" class="btn ghost z">Empty the tables</button></div><div class="res3"></div><p class="say2"></p>`;
  let n = 0; const inc = [[1, 100], [2, 200]], g = h.querySelector(".res3"), s = h.querySelector(".say2");
  const paint = () => { g.innerHTML = [["INSERT (append)", 0], ["DELETE day + INSERT", 1], ["MERGE by order_id", 1]].map(([t, safe]) => { const rows = n ? safe ? inc : Array.from({length: n}, () => inc).flat() : [], sum = rows.reduce((a, r) => a + r[1], 0); return `<div class="${!n ? "" : sum === 300 ? "good" : "badc"}"><h4>${t}</h4><span class="n">${sum}</span><table>${rows.slice(0, 8).map((r, i) => `<tr class="${i > 1 ? "dup" : ""}"><td>order ${r[0]}</td><td>${r[1]}</td></tr>`).join("")}</table></div>`; }).join(""); s.innerHTML = n === 0 ? "Empty tables." : n === 1 ? "After one run all three look fine. That is why this bug gets through testing." : `<b>After ${n} runs append shows ${300 * n}.</b> The other two still say 300. They are idempotent.`; };
  h.querySelector(".go").onclick = () => { n = Math.min(n + 1, 4); paint(); }; h.querySelector(".z").onclick = () => { n = 0; paint(); }; paint();
};
LAB.brk = h => {
  h.innerHTML = `<h3>Break-it lab: what turns red?</h3><p class="do">Choose the task that fails and how many retries it has. Then watch the states.</p><div class="ctl"><label>Task that fails<select class="t"><option value="g">to_silver</option><option value="q">quality_check</option><option value="w">wait_file</option><option value="">none</option></select></label><label>It fails this many times<select class="k"><option>1</option><option selected>2</option><option>9</option></select></label><label>retries<select class="r"><option>0</option><option>1</option><option selected>2</option></select></label></div><div class="out"></div><p class="say2"></p>`;
  const v = x => h.querySelector("." + x), NM = {w: "wait_file", g: "to_silver", q: "quality_check", o: "to_gold", a: "alert", c: "cleanup"};
  const run = () => { const bad = v("t").value, k = +v("k").value, R = +v("r").value, ed = [["w","g"],["g","q"],["q","o"],["g","a"],["q","a"],["o","c"]], steps = [], S = {}; let down = false;
    for (const x of ["w", "g", "q", "o"]) { if (down) { S[x] = "no"; steps.push({cap: `<b>${NM[x]}</b>: upstream_failed. It never started.`, st: {[x]: "no"}, pk: []}); continue; } let i = 1; for (;; i++) { steps.push({cap: `<b>${NM[x]}</b> is running, try ${i}.`, st: {[x]: "r"}, pk: []}); if (x === bad && i <= k) { if (i <= R) { steps.push({cap: `Failed, but ${R - i + 1} ${R - i ? "retries are" : "retry is"} left: up_for_retry.`, st: {[x]: "rt"}, pk: []}); continue; } steps.push({cap: `Failed, and no retries are left: <b>failed</b>.`, st: {[x]: "no"}, pk: []}); down = true; } else steps.push({cap: `<b>${NM[x]}</b> succeeded.`, st: {[x]: "ok"}, pk: []}); break; } }
    steps.push(down && bad !== "w" ? {cap: "<b>alert</b> has the rule one_failed, so it runs.", st: {a: "ok"}, pk: []} : {cap: `<b>alert</b> (one_failed) is ${bad === "w" && down ? "started too, because to_silver counts as upstream_failed" : "skipped: nothing failed"}.`, st: {a: down ? "ok" : "sk"}, pk: []});
    steps.push({cap: "<b>cleanup</b> has the rule all_done, so it runs in every case.", st: {c: "ok"}, pk: []}); const o = v("out"); o.innerHTML = "";
    Scene(o, {nodes: [{id:"w",l:"wait_file",c:0,r:0},{id:"g",l:"to_silver",s:"retries="+R,c:1,r:0},{id:"q",l:"quality_check",c:2,r:0},{id:"o",l:"to_gold",c:3,r:0},{id:"a",l:"alert",s:"one_failed",c:2,r:1},{id:"c",l:"cleanup",s:"all_done",c:3,r:1}], edges: ed, steps}, {speed: 1500});
    v("say2").innerHTML = down ? "The tasks after the failure are red as well, but they never ran. Always look for the <b>first</b> red task." : "The retries were enough. The run ends green and nobody is paged."; };
  h.querySelectorAll("select").forEach(x => x.onchange = run); run();
};
const LABS = {"schedule-basics": "schedule", "logical-date": "schedule", catchup: "schedule", dependencies: "rules", branching: "rules", deferrable: "slots", "mwaa-scaling": "slots", retries: "retry", assets: "asset", "cross-dag": "asset", "best-practices": "idem", lifecycle: "brk", debugging: "brk"};
const LN = {schedule: ["logical-date", "Schedule lab", "which runs are created, and what ds is"], rules: ["dependencies", "Trigger rule lab", "will my task run?"], slots: ["deferrable", "Worker slot lab", "normal and deferrable side by side"], retry: ["retries", "Retry lab", "how long until the alert"], asset: ["assets", "Asset lab", "when the consumer starts"], idem: ["best-practices", "Run-it-twice lab", "append, overwrite, MERGE"], brk: ["lifecycle", "Break-it lab", "fail a task and watch the states"]};
const CODE = {"dag-anatomy": ["first-dag", "fix-dag"], taskflow: ["first-dag", "pass-data"], xcom: ["pass-data"], dependencies: ["fan-out", "topo-sort"], lifecycle: ["retries"], templating: ["yesterday"], "logical-date": ["yesterday", "window"], "schedule-basics": ["ist-schedule"], timetables: ["window"], catchup: ["window", "params"], retries: ["retries", "fail-fast"], branching: ["skip-empty", "branch-join"], mapping: ["map-tables", "map-reduce"], taskgroups: ["groups"], pools: ["redshift-pool"], "setup-teardown": ["teardown"], params: ["params"], "custom-operator": ["operator"], "dynamic-dags": ["factory"], operators: ["sensor-glue", "custom-sensor"], deferrable: ["sensor-glue"], assets: ["assets"], "op-glue": ["sensor-glue", "glue-athena-sns"], "op-athena": ["glue-athena-sns"], "op-redshift": ["redshift-pool"], "op-notify": ["glue-athena-sns"], "best-practices": ["idempotent", "lookback"], "project-1": ["capstone"], "project-4": ["window", "pagination"], debugging: ["fix-dag"], partitions: ["lookback"], migration: ["fix-dag"]};
const byId = Object.fromEntries(D.P.map(p => [p.id, p])), LVN = {E: "Easy", M: "Medium", S: "Senior"};
window.AFX = {LN, LVN, byId, CODE};

/* ---------- tabs on each lesson ---------- */
function tabs(sec, list){
  const bar = $("div", "tabs"); bar.setAttribute("role", "tablist"); const ps = [];
  list.forEach(([name, panel], i) => { const b = $("button", "", name); b.type = "button"; b.setAttribute("role", "tab"); b.setAttribute("aria-selected", i === 0); panel.setAttribute("role", "tabpanel"); panel.hidden = i !== 0; ps.push(panel);
    b.onclick = () => { [...bar.children].forEach(x => x.setAttribute("aria-selected", x === b)); ps.forEach(x => x.hidden = x !== panel); }; bar.append(b); });
  sec._tab = i => bar.children[i] && bar.children[i].click(); return bar;
}
const links = ids => `<div class="lk">${ids.map(i => `<a class="cd" href="#p-${i}">${byId[i].title} · ${LVN[byId[i].lvl]}</a>`).join("")}</div>`;
document.querySelectorAll("section.lesson").forEach(sec => {
  const e = D.E[sec.id]; if (!e) return;
  const h1 = sec.querySelector("h1"), full = $("div", "full"), easy = $("div", "easy"), list = [["Easy version", easy]];
  [...sec.childNodes].forEach(n => { if (n !== h1) full.append(n); });
  easy.innerHTML = `<p class="idea">${e.idea}</p>`; if (e.scene) Scene(easy, parseScene(e.scene));
  easy.append($("div", "has-te", `<p class="story en">${e.story}</p><p class="story te" lang="te">${e.te}</p>`));
  if (e.trap) easy.append($("p", "trap", '<b class="l">Common mistake:</b> ' + e.trap));
  quick(easy, e.q);
  const lab = LABS[sec.id], code = CODE[sec.id], more = $("div", "more");
  if (lab || code) { const t = $("div", "try"); if (lab) { const L = $("div", "lab"); t.append(L); LAB[lab](L); } if (code) t.append($("div", "", `<h2 style="border:0;padding:0;margin:.4em 0">Now write it yourself</h2>${links(code)}`)); list.push(["Try it", t]); const b = $("button", "btn", lab ? "Try the lab →" : "Practise the code →"); b.type = "button"; b.onclick = () => { sec._tab(1); scrollTo(0, 0); }; more.append(b); }
  list.push(["Full lesson", full]); full.prepend($("p", "teonly te", "పూర్తి lesson English లో ఉంది. సులభమైన వివరణ \"Easy version\" tab లో తెలుగులో ఉంది."));
  const b2 = $("button", "btn ghost", "Read the full lesson →"); b2.type = "button"; b2.onclick = () => { sec._tab(list.length - 1); scrollTo(0, 0); }; more.append(b2); easy.append(more);
  sec.append(tabs(sec, list), ...list.map(x => x[1]));
});

/* ---------- Python in a worker ---------- */
const PYO = "https://cdn.jsdelivr.net/pyodide/v0.29.3/full/"; let wk = null, pend = null, ready = false;
const WSRC = `let py;const boot=(async()=>{importScripts("${PYO}pyodide.js");py=await loadPyodide({indexURL:"${PYO}"});await py.loadPackage(["jinja2","tzdata"],{messageCallback(){}});})();
onmessage=async e=>{try{await boot;if(e.data.shim)py.runPython(e.data.shim);if(e.data.warm){postMessage({ready:1});return;}py.globals.set("_s",e.data.src);py.globals.set("_c",JSON.stringify(e.data.checks));py.globals.set("_r",e.data.run||"");postMessage({res:py.runPython("practice(_s, json.loads(_c), _r)")});}catch(x){postMessage({err:String(x&&x.message||x)});}};`;
function start(){ if (wk) return; wk = new Worker(URL.createObjectURL(new Blob([WSRC], {type: "text/javascript"}))); ready = false; wk.onmessage = e => { if (e.data.ready) { ready = true; return; } const p = pend; pend = null; if (p) { clearTimeout(p.t); e.data.res ? p.ok(JSON.parse(e.data.res)) : p.no(new Error(e.data.err)); } }; wk.onerror = e => { const p = pend; pend = null; kill(); p && p.no(new Error(e.message || "The Python engine could not start.")); }; wk.postMessage({shim: document.getElementById("shim").textContent, warm: 1}); }
function kill(){ if (wk) wk.terminate(); wk = null; ready = false; }
function py(src, p){ start(); return new Promise((ok, no) => { if (pend) return no(new Error("Still running. Wait a moment.")); const arm = () => { pend.t = setTimeout(() => { if (!ready) { arm(); return; } pend = null; kill(); no(new Error("Stopped after 20 seconds. Is there an endless loop?")); }, 20000); }; pend = {ok, no}; arm(); wk.postMessage({src, checks: p.checks, run: p.run}); }); }

/* ---------- draw a graph from a run ---------- */
const TO = {running: "r", success: "ok", failed: "no", upstream_failed: "no", skipped: "sk", up_for_retry: "rt"};
function graph(host, g){
  const dep = {}, up = {}; g.nodes.forEach(n => up[n[0]] = []); g.edges.forEach(([a, b]) => up[b].push(a)); const D1 = x => dep[x] !== undefined ? dep[x] : (dep[x] = 0, dep[x] = up[x].length ? Math.max(...up[x].map(D1)) + 1 : 0); const cnt = {};
  const nodes = g.nodes.map(([id, ty, m]) => { const c = D1(id), r = cnt[c] = (cnt[c] ?? -1) + 1; return {id, l: id, s: ty + (m && g.maps[id] ? ` ×${g.maps[id]}` : ""), c, r, m}; });
  const steps = g.timeline.map(([id, s, n]) => ({cap: `<b>${esc(id)}</b>: ${s === "running" ? `running (try ${n})` : s === "up_for_retry" ? "failed, will retry" : s === "upstream_failed" ? "upstream_failed, it never ran" : s}`, st: {[id]: TO[s]}, pk: s === "running" ? up[id].map(u => [u + ">" + id]) : []}));
  if (!steps.length) return; steps.push({cap: `The run ended as <b>${g.state}</b>.`, st: {}, pk: []}); if (host) { host.append($("p", "lbl2", `DAG: ${esc(g.id)}`)); Scene(host, {nodes, edges: g.edges, steps}, {speed: 850}); }
}
const FIX = {NameError: "That name does not exist. Check the spelling and the import at the top.", ModuleNotFoundError: "The simulator has only the modules that the exercises use. Compare the import with the starter code.", ImportError: "Check the import line. The simulator has only what the exercises use.", IndentationError: "Look at the spaces at the start of the line.", SyntaxError: "Look for a missing bracket, quote, comma or colon on this line or the one above.", TypeError: "", AirflowException: ""};

/* ---------- coding pages ---------- */
const anchor = document.getElementById("iq-basics"), store = {get(k){ try { return localStorage.getItem(k); } catch(e){ return null; } }, set(k, v){ try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch(e){} }};
D.P.forEach((p, pi) => {
  const s = $("section", "lesson"); s.id = "p-" + p.id; s.dataset.ch = p.grp; s.dataset.t = p.title; s.dataset.p = p.lvl; s.dataset.min = p.mins;
  s.innerHTML = `<h1>${p.title}</h1><div class="has-te"><p class="story en" style="margin-top:0">${p.ask}</p><p class="story te" lang="te" style="margin-top:0">${p.te}</p></div>
  <div class="ed"><div class="sc"><div class="no" aria-hidden="true"></div><div class="in"><pre aria-hidden="true"><code class="raw live"></code></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" aria-label="Your code"></textarea></div></div></div>
  <div class="runb"><button type="button" class="btn go">▶ Check my code</button><button type="button" class="btn ghost rs">Start over</button></div><div class="out" aria-live="polite"></div>`;
  const ta = s.querySelector("textarea"), code = s.querySelector("code.live"), no = s.querySelector(".no"), out = s.querySelector(".out"), go = s.querySelector(".go"), key = "airflow3-code-" + p.id; let bad = 0;
  const paint = () => { code.innerHTML = window.AFhi(ta.value) + "\n"; no.innerHTML = ta.value.split("\n").map((_, i) => i + 1 === bad ? `<b>${i + 1}</b>` : i + 1).join("\n"); };
  ta.value = store.get(key) || p.starter; s._paint = paint;
  ta.addEventListener("input", () => { bad = 0; paint(); store.set(key, ta.value); });
  let esc1 = false; ta.addEventListener("keydown", e => {
    if (e.key === "Escape") { esc1 = true; return; }
    if (e.key === "Tab" && !esc1 && !e.shiftKey) { e.preventDefault(); ta.setRangeText("    ", ta.selectionStart, ta.selectionEnd, "end"); ta.dispatchEvent(new Event("input")); }
    else if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); go.click(); }
    else if (e.key === "Enter") { e.preventDefault(); const l = ta.value.slice(0, ta.selectionStart).split("\n").pop(), ind = l.match(/^ */)[0] + (/[:(\[{]\s*$/.test(l) ? "    " : ""); ta.setRangeText("\n" + ind, ta.selectionStart, ta.selectionEnd, "end"); ta.dispatchEvent(new Event("input")); }
    esc1 = false; });
  s.querySelector(".rs").onclick = () => { ta.value = p.starter; store.set(key, null); bad = 0; paint(); out.innerHTML = ""; };
  go.onclick = async () => {
    go.disabled = true; out.innerHTML = ""; out.append($("p", "msg", ready ? "Running…" : "Starting Python in your browser. The first time takes some seconds."));
    try { const r = await py(ta.value, p); out.innerHTML = ""; bad = 0;
      if (r.err) { bad = r.err.line || 0; out.append($("div", "msg b", `<b>${bad ? "Line " + bad + ": " : ""}${esc(r.err.type)}</b><pre>${esc(r.err.msg)}</pre>${FIX[r.err.type] || ""}`)); }
      else { const ok = r.checks.filter(c => c[1]).length; out.append($("p", "msg " + (r.ok ? "g" : ""), r.ok ? "<b>All checks pass.</b> Now say your answer out loud, then open “In the interview”." : `<b>${ok} of ${r.checks.length} checks pass.</b>`));
        const ul = $("ul", "chk"); r.checks.forEach(c => ul.append($("li", c[1] ? "y" : "n", `<b>${c[1] ? "✓" : "✕"}</b><span>${esc(c[0])}${c[1] ? "" : `<small>${esc(c[2])}${c[3] ? `${c[2] ? "<br>" : ""}${esc(c[3])}` : ""}</small>`}</span>`))); out.append(ul); if (r.ok) document.dispatchEvent(new CustomEvent("solved", {detail: s.id})); }
      r.graphs.forEach(g => graph(out, g)); const lg = r.graphs.map(g => g.log).filter(Boolean).join("\n\n"); if (lg || r.out) out.append($("details", "logd", `<summary>Show the task log</summary><pre>${esc(lg || r.out)}</pre>`)); paint();
    } catch (x) { out.innerHTML = ""; out.append($("div", "msg b", `<b>Could not run it.</b><pre>${esc(x.message)}</pre>${/loop|Still/.test(x.message) ? "" : "If you are offline, connect and try again. You can still use the hints and the solution."}`)); if (!ready) kill(); }
    go.disabled = false; };
  const H = $("div", "", p.hints.map((h, i) => `<details class="hint"><summary>Hint ${i + 1}</summary><p>${h}</p></details>`).join("")), So = $("div", "", `<div class="ex good"><div class="exh">One good solution<span class="tag">Python</span></div><pre><code class="py">${esc(p.sol)}</code></pre></div>`), I = $("div", "", `<div class="say"><p>${p.say}</p></div><h3>They may ask next</h3><ul>${p.follow.map(f => `<li>${f}</li>`).join("")}</ul>`);
  const w = $("div"); w.append(tabs(s, [["Hints", H], ["Solution", So], ["In the interview", I]]), H, So, I); w.style.marginTop = "26px"; s.append(w); s.addEventListener("focusin", start, {once: true});
  anchor.before(s);
});

/* ---------- practice board ---------- */
const bd = document.getElementById("coding-round");
bd.dataset.t = "Practice board and mock round"; bd.dataset.ch = "Code: warm-up"; delete bd.dataset.lvl; delete bd.dataset.min;
bd.innerHTML = `<h1>Coding practice</h1><p class="lede">${D.P.length} problems of the kind asked in Airflow rounds. Write the DAG here in the browser, press Check, and watch it run.</p>
<div class="mock"><span class="clock" id="clock">45:00</span><button type="button" class="btn" id="mk">Start a mock round</button><span id="mkl">One easy, one medium and one senior problem in 45 minutes.</span></div><div id="board"></div>
<div class="box note"><b class="lbl">What runs here</b><p>A small practice simulator with fake AWS services, not a full Airflow. It covers what the exercises use. The DAG solutions were also loaded in real Airflow 3.3.1.</p></div>`;
document.getElementById("p-first-dag").before(bd);
let left = 0, tk = null; const mk = bd.querySelector("#mk"), ck = bd.querySelector("#clock"), ml = bd.querySelector("#mkl");
mk.onclick = () => { if (tk) { clearInterval(tk); tk = null; mk.textContent = "Start a mock round"; ck.textContent = "45:00"; return; } const pick = l => { const a = D.P.filter(p => p.lvl === l); return a[Math.floor(Math.random() * a.length)].id; }; ml.innerHTML = links(["E", "M", "S"].map(pick)); left = 2700; mk.textContent = "Stop"; tk = setInterval(() => { left--; ck.textContent = `${pad(Math.floor(left / 60))}:${pad(left % 60)}`; if (left <= 0) { clearInterval(tk); tk = null; ck.textContent = "Time"; mk.textContent = "Start a mock round"; } }, 1000); };
})();
