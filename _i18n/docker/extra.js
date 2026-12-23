(function(){
  "use strict";
  var ls = {get: function(k, d){ try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch(e){ return d; } },
            set: function(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }};
  /* language */
  var lb = document.getElementById("langBtn");
  function setLang(te){ document.body.classList.toggle("telugu", te); lb.textContent = te ? "English" : "తెలుగు"; }
  setLang(ls.get("dock-lang", "en") === "te");
  lb.addEventListener("click", function(){ var te = !document.body.classList.contains("telugu"); setLang(te); ls.set("dock-lang", te ? "te" : "en"); });

  /* play an animation once, the first time it is in view */
  if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var io = new IntersectionObserver(function(es){ es.forEach(function(x){
      if (x.isIntersecting) { io.unobserve(x.target); var b = x.target.closest("figure").querySelector(".ab.play"); if (b && /Play/.test(b.textContent)) b.click(); }
    }); }, {threshold: .7});
    document.querySelectorAll("figure.anim.ph .stage").forEach(function(f){ io.observe(f); });
  }

  /* quick checks */
  document.querySelectorAll(".mqq").forEach(function(q){
    var btns = [].slice.call(q.querySelectorAll("button")), a = +q.dataset.a, why = q.querySelector(".why");
    btns.forEach(function(b, i){ b.addEventListener("click", function(){
      btns.forEach(function(x, j){ x.disabled = true; if (j === a) x.classList.add("good"); else if (j === i) x.classList.add("bad"); });
      why.hidden = false; why.innerHTML = (i === a ? "<b>Correct.</b> " : "<b>Not quite.</b> ") + why.innerHTML;
    }); });
  });

  /* typing drills */
  var box = document.getElementById("drillBox"), D = window.DRILLS || [];
  if (!box || !D.length) return;
  var groups = D.map(function(d){ return d.g; }).filter(function(g, i, a){ return a.indexOf(g) === i; });
  var done = new Set(ls.get("dock-drills", [])), list = D.map(function(d, i){ return i; }), pos = 0;
  function esc(s){ return s.replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  function norm(s){ return s.trim().replace(/^\$\s*/, "").replace(/[“”]/g, '"').replace(/[‘’]/g, "'").replace(/—/g, "--").replace(/\s+/g, " "); }
  window.checkDrill = function(d, v){ v = norm(v); return d.must.filter(function(m){ return !new RegExp(m[0]).test(v); }).map(function(m){ return m[1]; }); };
  box.innerHTML = '<div class="dtop"><label for="dgrp">Set</label><select id="dgrp"><option value="">All ' + D.length + ' drills</option>' + groups.map(function(g){ return "<option>" + g + "</option>"; }).join("") +
    '</select><span class="dcount"></span></div><div class="dq"></div><div class="dline"><span>$</span><input class="din" type="text" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Type the command"></div>' +
    '<div class="dbtn"><button type="button" class="ab play" data-a="check">Check</button><button type="button" class="ab" data-a="hint">Hint</button><button type="button" class="ab" data-a="show">Answer</button><button type="button" class="ab" data-a="prev">◀ Back</button><button type="button" class="ab" data-a="next">Next ▶</button></div><div class="dres" aria-live="polite" hidden></div>';
  function $(s){ return box.querySelector(s); }
  var inp = $(".din"), res = $(".dres");
  function paint(){ $(".dq").textContent = D[list[pos]].q; $(".dcount").textContent = (pos + 1) + " / " + list.length + " · " + list.filter(function(i){ return done.has(D[i].q); }).length + " done"; }
  function go(k){ pos = (k + list.length) % list.length; inp.value = ""; res.hidden = true; paint(); }
  function say(c, h){ res.className = "dres " + c; res.innerHTML = h; res.hidden = false; }
  function check(){
    var d = D[list[pos]]; if (!inp.value.trim()) return say("hint", "Type the command first, then press Check or Enter.");
    var miss = window.checkDrill(d, inp.value);
    if (miss.length) return say("no", "<b>Not yet.</b> Look at: " + miss.map(esc).join("; ") + ".");
    done.add(d.q); ls.set("dock-drills", Array.from(done)); paint(); say("ok", "<b>Correct.</b> " + esc(d.why));
  }
  box.addEventListener("click", function(ev){
    var a = ev.target.dataset.a, d = D[list[pos]];
    if (a === "check") check(); else if (a === "hint") say("hint", "<b>Hint:</b> " + esc(d.hint));
    else if (a === "show") say("hint", "<b>One correct answer:</b><pre>" + esc(d.ans) + "</pre>" + esc(d.why));
    else if (a === "next") go(pos + 1); else if (a === "prev") go(pos - 1);
  });
  inp.addEventListener("keydown", function(ev){ ev.stopPropagation(); if (ev.key === "Enter") { ev.preventDefault(); check(); } });
  $("#dgrp").addEventListener("change", function(ev){ var g = ev.target.value; list = D.map(function(d, i){ return i; }).filter(function(i){ return !g || D[i].g === g; }); go(0); });
  paint();
})();
