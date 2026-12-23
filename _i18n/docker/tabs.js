/* Split long lessons into tabs: Understand / Details / Interview */
(function(){
  document.querySelectorAll("section.lesson").forEach(function(l){
    var easy = l.querySelector(":scope > .easy"); if (!easy) return;
    var kids = [].slice.call(l.children), P = {u: [easy], d: [], i: []}, started = false;
    kids.forEach(function(k){
      if (k === easy) { started = true; return; }
      if (!started) return;
      if (k.matches(".say, .remember")) P.i.push(k); else P.d.push(k);
    });
    if (!P.d.length) return;
    var bar = document.createElement("div"); bar.className = "ltabs"; bar.setAttribute("role", "tablist");
    easy.before(bar);
    var names = {u: ["1. Understand", "1. అర్థం"], d: ["2. Details", "2. వివరాలు"], i: ["3. Interview", "3. Interview"]}, panes = {};
    ["u", "d", "i"].forEach(function(key){
      if (!P[key].length) return;
      var pane = document.createElement("div"); pane.className = "lpane"; pane.id = l.id + "--" + key; pane.setAttribute("role", "tabpanel"); pane.hidden = key !== "u";
      l.appendChild(pane); P[key].forEach(function(x){ pane.appendChild(x); }); panes[key] = pane;
      var b = document.createElement("button"); b.type = "button"; b.setAttribute("role", "tab"); b.dataset.k = key;
      b.setAttribute("aria-controls", pane.id); b.setAttribute("aria-selected", key === "u");
      b.innerHTML = '<span class="en">' + names[key][0] + '</span><span class="te" lang="te">' + names[key][1] + "</span>";
      bar.appendChild(b);
    });
    function pick(key, scroll){
      bar.querySelectorAll("button").forEach(function(b){ b.setAttribute("aria-selected", b.dataset.k === key); });
      Object.keys(panes).forEach(function(k){ panes[k].hidden = k !== key; });
      if (scroll) { var y = bar.getBoundingClientRect().top + scrollY - 70; if (scrollY > y) window.scrollTo(0, y); }
    }
    bar.addEventListener("click", function(e){ var b = e.target.closest("button"); if (b) pick(b.dataset.k, true); });
    var order = Object.keys(panes);
    order.forEach(function(key, n){
      if (n === order.length - 1) return;
      var nx = document.createElement("button"); nx.type = "button"; nx.className = "ab nxt"; var t = names[order[n + 1]];
      nx.innerHTML = 'Next: <span class="en">' + t[0].slice(3) + '</span><span class="te" lang="te">' + t[1].slice(3) + "</span> ▶";
      nx.addEventListener("click", function(){ pick(order[n + 1], true); }); panes[key].appendChild(nx);
    });
  });
})();
