// ---- Run Python in the browser (Pyodide, loaded on first use) ----
(function(){
  var PYO = 'https://cdn.jsdelivr.net/npm/pyodide@0.29.3/';
  var ready = null;
  var WRAP = [
    'import sys, io, traceback',
    'def _pyint_run(prev, src):',
    '    g = {"__name__": "__main__"}',
    '    so, se = sys.stdout, sys.stderr',
    '    try:',
    '        sys.stdout = sys.stderr = io.StringIO()',
    '        for p in prev:',
    '            try: exec(p, g)',
    '            except BaseException: pass',
    '        buf = io.StringIO(); sys.stdout = sys.stderr = buf',
    '        try: exec(compile(src, "<you>", "exec"), g)',
    '        except BaseException: traceback.print_exc(file=buf)',
    '        return buf.getvalue()',
    '    finally:',
    '        sys.stdout, sys.stderr = so, se'
  ].join('\n');
  function load(){
    if (ready) return ready;
    ready = new Promise(function(res, rej){
      var s = document.createElement('script'); s.src = PYO + 'pyodide.js';
      s.onload = function(){ loadPyodide({indexURL: PYO}).then(function(py){ py.runPython(WRAP); res(py); }, rej); };
      s.onerror = function(){ ready = null; rej(new Error('Could not load the Python runtime. Check your connection and try again.')); };
      document.head.appendChild(s);
    });
    return ready;
  }
  function runCode(src, prev, btn, after){
    var old = btn.textContent; btn.disabled = true; btn.textContent = ready ? 'Running…' : 'Loading Python…';
    var box = after.nextElementSibling && after.nextElementSibling.classList.contains('live') ? after.nextElementSibling : null;
    if (!box) {
      box = document.createElement('div'); box.className = 'ex out live';
      box.innerHTML = '<div class="lbl"><span>Your output</span></div><pre><code></code></pre>';
      after.after(box);
    }
    var outEl = box.querySelector('code');
    load().then(function(py){
      var fn = py.globals.get('_pyint_run');
      var r = fn(py.toPy(prev), src); fn.destroy();
      outEl.textContent = r.trim() ? r.replace(/\s+$/,'') : '(no output)';
      box.classList.toggle('bad', /Traceback \(most recent call last\)/.test(r));
    }, function(e){ outEl.textContent = String(e.message || e); box.classList.add('bad'); })
    .then(function(){ btn.disabled = false; btn.textContent = old; });
  }
  document.querySelectorAll('section.lesson').forEach(function(sec){
    var boxes = Array.prototype.slice.call(sec.querySelectorAll('.ex:not(.out)'));
    boxes.forEach(function(box, i){
      var code = box.querySelector('code.language-python'); if (!code || !box.dataset.run) return;
      if (/\b(import|from) (boto3|botocore|moto|pandas)\b/.test(code.textContent)) return;   // not available in the browser runtime
      var lbl = box.querySelector('.lbl'), cp = lbl.querySelector('.copy');
      var acts = document.createElement('div'); acts.className = 'acts';
      var b = document.createElement('button'); b.type = 'button'; b.className = 'run'; b.textContent = '▶ Run';
      b.title = 'Run this code in your browser. You can edit the code first.';
      lbl.appendChild(acts); acts.appendChild(b); if (cp) acts.appendChild(cp);
      try { code.contentEditable = 'plaintext-only'; if (code.contentEditable !== 'plaintext-only') code.contentEditable = 'true'; } catch(e){ code.contentEditable = 'true'; }
      code.spellcheck = false;
      b.addEventListener('click', function(){
        var prev = boxes.slice(0, i).filter(function(x){ return x.dataset.run; }).map(function(x){ return x.querySelector('code').innerText; });
        var after = box.nextElementSibling && box.nextElementSibling.classList.contains('out') && !box.nextElementSibling.classList.contains('live') ? box.nextElementSibling : box;
        runCode(code.innerText, prev, b, after);
      });
    });
  });
  document.querySelectorAll('.pad').forEach(function(pad){
    var ta = pad.querySelector('textarea'), btn = pad.querySelector('.run-pad'), clr = pad.querySelector('.clear-pad'), KEY = 'pyint-pad';
    try { var v = localStorage.getItem(KEY); if (v) ta.value = v; } catch(e){}
    ta.addEventListener('input', function(){ try { localStorage.setItem(KEY, ta.value); } catch(e){} });
    ta.addEventListener('keydown', function(e){
      if (e.key === 'Tab') { e.preventDefault(); var s = ta.selectionStart; ta.setRangeText('    ', s, ta.selectionEnd, 'end'); }
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); btn.click(); }
    });
    btn.addEventListener('click', function(){ runCode(ta.value, [], btn, pad.querySelector('.row')); });
    if (clr) clr.addEventListener('click', function(){ ta.value = ''; try { localStorage.removeItem(KEY); } catch(e){} });
  });
  // 30-day plan ticks
  var PK = 'pyint-plan', plan = {};
  try { plan = JSON.parse(localStorage.getItem(PK)) || {}; } catch(e){}
  document.querySelectorAll('input[data-plan]').forEach(function(cb){
    cb.checked = !!plan[cb.dataset.plan];
    cb.addEventListener('change', function(){ plan[cb.dataset.plan] = cb.checked; try { localStorage.setItem(PK, JSON.stringify(plan)); } catch(e){}; paintPlan(); });
  });
  function paintPlan(){
    var all = document.querySelectorAll('input[data-plan]'), n = 0;
    all.forEach(function(c){ if (c.checked) n++; });
    document.querySelectorAll('[data-plan-count]').forEach(function(el){ el.textContent = n + ' of ' + all.length + ' days done'; });
  }
  paintPlan();
})();
// ⓘ explain buttons (delegated: the language switch re-renders table cells)
document.addEventListener('click', function(e){
  var b = e.target.closest && e.target.closest('.ibtn'); if (!b) return;
  var row = document.getElementById(b.getAttribute('aria-controls')); if (!row) return;
  var open = row.hidden;
  row.hidden = !open;
  document.querySelectorAll('.ibtn[aria-controls="' + row.id + '"]').forEach(function(x){ x.setAttribute('aria-expanded', open ? 'true' : 'false'); });
});
