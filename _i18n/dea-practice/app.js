(function(){
'use strict';
var DATA = JSON.parse(document.getElementById('qdata').textContent);
var QS = DATA.qs, TOPICS = DATA.topics, TRAPS = DATA.traps, DOMS = DATA.domains;
var QBY = {}; QS.forEach(function(q){ QBY[q.id] = q; });
var SKEY = 'deapx-v1', LKEY = 'deapx-lang';
var lang = 'en';
try { lang = localStorage.getItem(LKEY) || 'en'; } catch(e){}
if (lang !== 'te') lang = 'en';

/* ---------- UI strings ---------- */
var UI = {
 en: {
  lib:'Study library', title:'DEA-C01 Practice Exam by Topic',
  lede:'Scenario questions for the AWS Certified Data Engineer – Associate exam, grouped by the four exam domains. Pick an answer, then see the sentence that decides it, why every option is right or wrong, and the trap the wrong answers set.',
  tTopics:'Practice by topic', tExam:'Mock exam', tReview:'My misses', tMethod:'How to read a question',
  foot:'Questions are written for this page in our own words. Most follow the decisions worked through in the free 14-hour DEA-C01 course on YouTube by sthithapragna; the rest are new and marked “New”. Exam facts follow the DEA-C01 exam guide v1.2 (November 2026). Your answers are saved only in this browser.',
  answered:'answered', correct:'correct', ofQ:'questions', qs:'questions',
  overall:'Your progress', statAns:'Questions answered', statAcc:'Right on last try', statMiss:'Still to fix', statExam:'Best full-exam score',
  practice:'Practice', practiceDomain:'Practice this domain', onlyMissed:'Only my misses', shuffleAll:'Practice everything, shuffled', weight:'of the exam',
  check:'Check answer', next:'Next question', prev:'Back', finish:'See results', pickN:'Choose {n}', pickOne:'Choose one',
  right:'Right', wrong:'Not quite', rightLine:'Right answer.', wrongLine:'Not this time.',
  correctOpt:'Correct', wrongOpt:'Wrong',
  sig:'The sentence that decides it', keys:'Hint words to spot', trap:'Trap the wrong answers set', tip:'Remember',
  whyMiss:'Why did you miss it? (helps your review)', m1:'Didn’t know a fact', m2:'Missed the constraint', m3:'Picked the “production” answer',
  fromVideo:'From the video', newQ:'New', multi:'Choose two',
  setDone:'Set finished', setScore:'{c} of {n} right', again:'Try this set again', backTopics:'Back to topics', reviewMisses:'Review my misses',
  examH:'Practice exams', examP:'Questions are drawn by the exam’s domain weights (34 / 26 / 22 / 18) and answers stay hidden until you submit. The real exam has 65 questions in 130 minutes, 50 of them scored, and you need 720 out of 1000.',
  fullMock:'Full mock exam', fullMockP:'65 questions, like the real exam.', quickMock:'Quick mock', quickMockP:'20 questions for a short session.',
  tNotes:'Quick revision', notesH:'Quick revision notes', notesP:'The facts each topic keeps testing, on one screen. Read them the evening before, then practise the topic.', notes:'Notes', practiceTopic:'Practise this topic', allNotes:'All notes',
  timed:'Timed: {m} minutes', untimed:'No timer', start:'Start exam', flag:'Flag for review', flagged:'Flagged',
  submit:'Submit exam', confirmSubmit:'Submit now? {u} questions are unanswered.', timeUp:'Time is up. Your exam was submitted.',
  resume:'Resume your exam in progress', discard:'Discard it',
  examRes:'Exam result', passLine:'Aim for 75% or more on practice exams before you book; the real exam is scaled, so treat this as a guide, not a pass mark.',
  byDomain:'By domain', allQs:'All questions', history:'Past attempts', noHistory:'No full exams yet.',
  reviewH:'Questions you got wrong last time', reviewNone:'Nothing to review yet. Questions you miss show up here until you get them right.',
  retryMisses:'Retry all my misses', mistakes:'Why you missed them', traps:'Traps you fell for', times:'×',
  reset:'Reset all progress', confirmReset:'Clear every saved answer and exam on this device?',
  of:'of', q:'Question', unanswered:'unanswered', yourAns:'Your answer', none:'No answer',
  saved:'Saved on this device', newBadge:'New question', topicsH:'Topics',
  methodH:'How to read a DEA-C01 question', ok:'Yes', cancel:'Cancel'
 },
 te: {
  lib:'Study library', title:'DEA-C01 Practice Exam — Topic వారీగా',
  lede:'AWS Certified Data Engineer – Associate exam కోసం scenario questions, exam లోని నాలుగు domains వారీగా. ఒక answer ఎంచుకోండి; తర్వాత answer ని నిర్ణయించే sentence, ప్రతి option ఎందుకు సరైనదో లేదా తప్పో, తప్పు answers పెట్టే trap చూడండి.',
  tTopics:'Topic వారీగా practice', tExam:'Mock exam', tReview:'నా తప్పులు', tMethod:'Question ని ఎలా చదవాలి',
  foot:'ఈ page లోని questions అన్నీ మా సొంత మాటల్లో రాసినవి. చాలావరకు sthithapragna గారి ఉచిత 14-గంటల DEA-C01 YouTube course లో చర్చించిన decisions ని అనుసరిస్తాయి; మిగిలినవి కొత్తవి, “New” అని గుర్తు పెట్టాం. Exam facts DEA-C01 exam guide v1.2 (November 2026) ప్రకారం. మీ answers ఈ browser లోనే save అవుతాయి.',
  answered:'answer చేశారు', correct:'సరైనవి', ofQ:'questions', qs:'questions',
  overall:'మీ progress', statAns:'Answer చేసిన questions', statAcc:'చివరి ప్రయత్నంలో సరైనవి', statMiss:'ఇంకా సరిచేయాల్సినవి', statExam:'Full exam లో best score',
  practice:'Practice', practiceDomain:'ఈ domain మొత్తం practice', onlyMissed:'నా తప్పులు మాత్రమే', shuffleAll:'అన్నీ shuffle చేసి practice', weight:'exam లో',
  check:'Answer check చేయండి', next:'తర్వాతి question', prev:'వెనక్కి', finish:'Results చూడండి', pickN:'{n} ఎంచుకోండి', pickOne:'ఒకటి ఎంచుకోండి',
  right:'సరైనది', wrong:'సరైనది కాదు', rightLine:'సరైన answer.', wrongLine:'ఈసారి కాలేదు.',
  correctOpt:'సరైనది', wrongOpt:'తప్పు',
  sig:'Answer ని నిర్ణయించే sentence', keys:'గమనించాల్సిన hint words', trap:'తప్పు answers పెట్టే trap', tip:'గుర్తుంచుకోండి',
  whyMiss:'ఎందుకు miss అయ్యారు? (review కి ఉపయోగపడుతుంది)', m1:'ఒక fact తెలియలేదు', m2:'Constraint ని miss అయ్యాను', m3:'“Production” answer ఎంచుకున్నాను',
  fromVideo:'Video నుంచి', newQ:'New', multi:'రెండు ఎంచుకోండి',
  setDone:'Set పూర్తయింది', setScore:'{n} లో {c} సరైనవి', again:'ఈ set మళ్లీ', backTopics:'Topics కి వెనక్కి', reviewMisses:'నా తప్పులు review',
  examH:'Practice exams', examP:'Exam domain weights (34 / 26 / 22 / 18) ప్రకారం questions తీస్తాం, submit చేసేవరకు answers కనిపించవు. అసలు exam లో 130 నిమిషాల్లో 65 questions, వాటిలో 50 కి score, pass కావాలంటే 1000 కి 720.',
  fullMock:'Full mock exam', fullMockP:'అసలు exam లాగే 65 questions.', quickMock:'Quick mock', quickMockP:'తక్కువ సమయానికి 20 questions.',
  tNotes:'Quick revision', notesH:'Quick revision notes', notesP:'ప్రతి topic లో మళ్లీ మళ్లీ అడిగే facts, ఒకే screen లో. Exam ముందు సాయంత్రం చదివి, తర్వాత ఆ topic practice చేయండి.', notes:'Notes', practiceTopic:'ఈ topic practice', allNotes:'అన్ని notes',
  timed:'Timer తో: {m} నిమిషాలు', untimed:'Timer లేకుండా', start:'Exam start చేయండి', flag:'Review కోసం flag', flagged:'Flag చేశారు',
  submit:'Exam submit చేయండి', confirmSubmit:'ఇప్పుడే submit చేయాలా? {u} questions కి answer ఇవ్వలేదు.', timeUp:'సమయం అయిపోయింది. మీ exam submit అయింది.',
  resume:'మధ్యలో ఆపిన exam ని కొనసాగించండి', discard:'దాన్ని తీసేయండి',
  examRes:'Exam result', passLine:'Exam book చేసే ముందు practice exams లో 75% లేదా ఎక్కువ లక్ష్యంగా పెట్టుకోండి; అసలు exam scaled score, కాబట్టి ఇది ఒక guide మాత్రమే, pass mark కాదు.',
  byDomain:'Domain వారీగా', allQs:'అన్ని questions', history:'గత attempts', noHistory:'ఇంకా full exams రాయలేదు.',
  reviewH:'చివరిసారి తప్పు చేసిన questions', reviewNone:'ఇంకా review చేయాల్సింది ఏమీ లేదు. మీరు miss చేసిన questions సరిగ్గా answer చేసేవరకు ఇక్కడ కనిపిస్తాయి.',
  retryMisses:'నా తప్పులన్నీ మళ్లీ', mistakes:'ఎందుకు miss అయ్యారు', traps:'మీరు పడిన traps', times:'సార్లు',
  reset:'Progress మొత్తం reset', confirmReset:'ఈ device లో save అయిన answers, exams అన్నీ తీసేయాలా?',
  of:'/', q:'Question', unanswered:'answer ఇవ్వలేదు', yourAns:'మీ answer', none:'Answer లేదు',
  saved:'ఈ device లో save అయింది', newBadge:'కొత్త question', topicsH:'Topics',
  methodH:'DEA-C01 question ని ఎలా చదవాలి', ok:'అవును', cancel:'వద్దు'
 }
};
function t(k, vars){ var s = (UI[lang] && UI[lang][k]) || UI.en[k] || k; if (vars) for (var v in vars) s = s.split('{'+v+'}').join(vars[v]); return s; }
function L(o){ return (o && (o[lang] || o.en)) || ''; }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

/* in-page confirm (window.confirm is blocked in some embeds) */
function ask(msg, yes){
  var o = document.createElement('div'); o.className = 'askov';
  o.innerHTML = '<div class="askbox" role="dialog" aria-modal="true"><p>'+esc(msg)+'</p><div class="row" style="justify-content:flex-end"><button type="button" class="btn" data-a="0">'+esc(t('cancel'))+'</button><button type="button" class="btn primary" data-a="1">'+esc(t('ok'))+'</button></div></div>';
  document.body.appendChild(o);
  o.querySelector('[data-a="1"]').focus();
  function close(){ o.remove(); document.removeEventListener('keydown', onKey, true); }
  function onKey(e){ if (e.key==='Escape'){ e.stopPropagation(); close(); } }
  document.addEventListener('keydown', onKey, true);
  o.addEventListener('click', function(e){ var a = e.target.closest('[data-a]'); if (e.target===o) close(); if (!a) return; close(); if (a.dataset.a==='1') yes(); });
}

/* ---------- storage ---------- */
function load(){ try { var s = JSON.parse(localStorage.getItem(SKEY)); if (s && s.a) return s; } catch(e){} return {a:{}, exams:[], cur:null}; }
var S = load();
if (!S.exams) S.exams = [];
function save(){ try { localStorage.setItem(SKEY, JSON.stringify(S)); flash(); } catch(e){} }
var flashT; function flash(){ var el = document.getElementById('saved'); el.textContent = '✓ ' + t('saved'); clearTimeout(flashT); flashT = setTimeout(function(){ el.textContent=''; }, 1600); }
function rec(q, ok, picks){
  var r = S.a[q.id] || {n:0, k:0};
  r.n++; if (ok) r.k++; r.ok = ok; r.p = picks; r.ts = Date.now();
  if (ok) delete r.m;
  S.a[q.id] = r; save();
}

/* ---------- helpers ---------- */
function shuffle(a, seed){
  a = a.slice(); var s = seed || (Math.random()*1e9|0);
  function rnd(){ s = (s*1103515245 + 12345) & 0x7fffffff; return s/0x7fffffff; }
  for (var i=a.length-1;i>0;i--){ var j=Math.floor(rnd()*(i+1)); var x=a[i]; a[i]=a[j]; a[j]=x; }
  return a;
}
function topicOf(id){ for (var i=0;i<TOPICS.length;i++) if (TOPICS[i].id===id) return TOPICS[i]; return null; }
function domOf(d){ return DOMS[d-1]; }
function qsFor(filter){ return QS.filter(filter); }
function statFor(list){
  var a=0,c=0,w=0; list.forEach(function(q){ var r=S.a[q.id]; if(r){ a++; if(r.ok) c++; else w++; } });
  return {n:list.length,a:a,c:c,w:w};
}
function barHTML(st){ var n = st.n || 1; return '<div class="bar" aria-hidden="true"><i class="c" style="width:'+(100*st.c/n)+'%"></i><i class="w" style="width:'+(100*st.w/n)+'%"></i></div>'; }
var app = document.getElementById('app');
function letter(i){ return String.fromCharCode(65+i); }

/* ---------- question card (shared) ---------- */
// order: array of original option indexes, in display order
function qCard(q, order, opts){
  opts = opts || {};
  var T = q[lang] || q.en, E = q.en, dm = 'd'+q.d, tp = topicOf(q.t);
  var h = '<article class="q '+dm+(opts.done?' done':'')+'" data-id="'+q.id+'">';
  h += '<div class="tags"><span class="tag">'+esc(L(domOf(q.d).short))+'</span><span class="tag plain">'+esc(L(tp.name))+'</span>';
  if (q.c.length>1) h += '<span class="tag multi">'+esc(t('multi'))+'</span>';
  h += '<span class="tag plain">'+esc(q.src==='v'?t('fromVideo'):t('newQ'))+'</span></div>';
  h += '<p class="scen">'+T.s+'</p><p class="stem">'+T.q+'</p>';
  h += '<div class="opts" role="group" aria-label="'+esc(q.c.length>1?t('pickN',{n:q.c.length}):t('pickOne'))+'">';
  var picks = opts.picks || [];
  order.forEach(function(oi, di){
    var o = (T.o[oi] || E.o[oi]), isC = q.c.indexOf(oi)>-1, picked = picks.indexOf(oi)>-1, cls='opt';
    if (opts.done){ if (isC) cls += ' right'; else if (picked) cls += ' wrong'; }
    h += '<button type="button" class="'+cls+'" data-oi="'+oi+'" aria-pressed="'+(picked?'true':'false')+'"'+(opts.done?' disabled':'')+'>';
    h += '<span class="lt">'+letter(di)+'</span><span class="tx">'+o[0]+'</span>';
    h += '<span class="why"><span class="verdict'+(isC?'':' x')+'">'+esc(isC?t('correctOpt'):t('wrongOpt'))+'</span>'+o[1]+'</span></button>';
  });
  h += '</div>';
  if (opts.done){
    var ok = sameSet(picks, q.c);
    h += '<div class="result">';
    if (!opts.noVerdict) h += '<div class="verdict-line '+(ok?'ok':'no')+'">'+esc(ok?t('rightLine'):t('wrongLine'))+'</div>';
    h += '<div class="box sig"><p class="lb">'+esc(t('sig'))+'</p><q>'+T.sig+'</q>';
    if (q.k && q.k.length) h += '<div class="kw" aria-label="'+esc(t('keys'))+'">'+q.k.map(function(k){return '<span>'+esc(k)+'</span>';}).join('')+'</div>';
    h += '</div>';
    if (q.trap && TRAPS[q.trap]){ var tr = TRAPS[q.trap][lang] || TRAPS[q.trap].en; h += '<div class="box trap"><p class="lb">'+esc(t('trap'))+': '+esc(tr.n)+'</p>'+tr.d+'</div>'; }
    h += '<div class="box"><p class="lb">'+esc(t('tip'))+'</p>'+T.tip+'</div>';
    if (!ok && opts.askWhy){
      var m = (S.a[q.id]||{}).m;
      h += '<div class="box"><p class="lb">'+esc(t('whyMiss'))+'</p><div class="chips" data-why>';
      ['m1','m2','m3'].forEach(function(k){ h += '<button type="button" data-m="'+k+'" aria-pressed="'+(m===k)+'">'+esc(t(k))+'</button>'; });
      h += '</div></div>';
    }
    h += '</div>';
  }
  return h + '</article>';
}
function sameSet(a, b){ if (a.length!==b.length) return false; for (var i=0;i<a.length;i++) if (b.indexOf(a[i])<0) return false; return true; }
function wireOptions(root, q, onChange){
  var max = q.c.length;
  root.querySelectorAll('.opt').forEach(function(b){
    b.addEventListener('click', function(){
      if (b.disabled) return;
      var on = b.getAttribute('aria-pressed')==='true';
      if (max===1){ root.querySelectorAll('.opt').forEach(function(x){ x.setAttribute('aria-pressed','false'); }); b.setAttribute('aria-pressed','true'); }
      else {
        var cnt = root.querySelectorAll('.opt[aria-pressed="true"]').length;
        if (!on && cnt>=max) return;
        b.setAttribute('aria-pressed', String(!on));
      }
      onChange(picked(root));
    });
  });
}
function picked(root){ return [].map.call(root.querySelectorAll('.opt[aria-pressed="true"]'), function(b){ return +b.dataset.oi; }); }
function wireWhy(root, q){
  var c = root.querySelector('[data-why]'); if (!c) return;
  c.querySelectorAll('button').forEach(function(b){ b.addEventListener('click', function(){
    var r = S.a[q.id]; if (!r) return; r.m = (r.m===b.dataset.m) ? undefined : b.dataset.m; save();
    c.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', String(x.dataset.m===r.m)); });
  }); });
}

/* ---------- views ---------- */
function vTopics(){
  var all = statFor(QS), best = S.exams.reduce(function(m,e){ return Math.max(m, e.pct); }, -1);
  var h = '<div class="stats">';
  h += '<div class="stat"><b>'+all.a+' / '+all.n+'</b><span>'+esc(t('statAns'))+'</span></div>';
  h += '<div class="stat"><b>'+(all.a?Math.round(100*all.c/all.a):0)+'%</b><span>'+esc(t('statAcc'))+'</span></div>';
  h += '<div class="stat"><b>'+all.w+'</b><span>'+esc(t('statMiss'))+'</span></div>';
  h += '<div class="stat"><b>'+(best<0?'–':best+'%')+'</b><span>'+esc(t('statExam'))+'</span></div></div>';
  h += '<div class="row" style="margin:10px 0 22px"><a class="btn primary" href="#run/all">'+esc(t('shuffleAll'))+'</a>';
  if (all.w) h += '<a class="btn" href="#run/missed">'+esc(t('onlyMissed'))+' ('+all.w+')</a>';
  h += '</div>';
  DOMS.forEach(function(D, di){
    var dn = di+1, dq = qsFor(function(q){return q.d===dn;}), ds = statFor(dq);
    h += '<section class="dom d'+dn+'"><div class="dom-h"><div><h3>'+esc(L(D.name))+'</h3><p class="small muted" style="margin:4px 0 8px">'+esc(L(D.desc))+'</p></div>';
    h += '<span class="wt">'+D.w+'% '+esc(t('weight'))+'</span></div>';
    h += '<div class="row small muted" style="margin:0 0 6px">'+ds.n+' '+esc(t('qs'))+' · '+ds.a+' '+esc(t('answered'))+' · '+ds.c+' '+esc(t('correct'))+'</div>'+barHTML(ds);
    h += '<div class="row" style="margin:10px 0 4px"><a class="btn small" href="#run/d'+dn+'">'+esc(t('practiceDomain'))+'</a></div>';
    TOPICS.filter(function(tp){return tp.d===dn;}).forEach(function(tp){
      var tq = qsFor(function(q){return q.t===tp.id;}), st = statFor(tq);
      h += '<div class="topic"><div><div class="nm">'+esc(L(tp.name))+'</div><div class="meta">'+esc(L(tp.desc))+'</div>';
      h += '<div class="meta mono">'+st.n+' '+esc(t('qs'))+' · '+st.a+' '+esc(t('answered'))+' · '+st.c+' '+esc(t('correct'))+'</div></div>';
      h += '<div class="row" style="gap:6px;flex-wrap:nowrap">'+(tp.notes?'<a class="btn small" href="#notes/'+tp.id+'">'+esc(t('notes'))+'</a>':'')+'<a class="btn small" href="#run/t:'+tp.id+'">'+esc(t('practice'))+' →</a></div>'+barHTML(st)+'</div>';
    });
    h += '</section>';
  });
  h += '<div class="row" style="margin-top:20px"><button type="button" class="btn small" id="reset">'+esc(t('reset'))+'</button></div>';
  app.innerHTML = h;
  document.getElementById('reset').addEventListener('click', function(){
    ask(t('confirmReset'), function(){ S = {a:{}, exams:[], cur:null}; save(); route(); });
  });
}

/* practice run */
var RUN = null;
function startRun(key){
  var list;
  if (key==='all') list = QS.slice();
  else if (key==='missed') list = QS.filter(function(q){ var r=S.a[q.id]; return r && !r.ok; });
  else if (/^d\d$/.test(key)) list = QS.filter(function(q){ return 'd'+q.d===key; });
  else if (key.indexOf('t:')===0) list = QS.filter(function(q){ return q.t===key.slice(2); });
  else if (key.indexOf('q:')===0) list = QS.filter(function(q){ return q.id===key.slice(2); });
  else list = [];
  if (key!=='all' && key!=='missed' && key.indexOf('q:')!==0) list = list; else list = shuffle(list);
  RUN = {key:key, ids:list.map(function(q){return q.id;}), i:0, res:{}, picks:{}, orders:{}};
  list.forEach(function(q){ RUN.orders[q.id] = shuffle(q.en.o.map(function(_,i){return i;})); });
}
function runLabel(key){
  if (key==='all') return t('shuffleAll');
  if (key==='missed') return t('onlyMissed');
  if (/^d\d$/.test(key)) return L(domOf(+key[1]).name);
  if (key.indexOf('t:')===0){ var tp = topicOf(key.slice(2)); return tp ? L(domOf(tp.d).short)+' › '+L(tp.name) : ''; }
  return '';
}
function vRun(key){
  if (!RUN || RUN.key!==key) startRun(key);
  if (!RUN.ids.length){ app.innerHTML = '<div class="empty">'+esc(t('reviewNone'))+'</div>'; return; }
  if (RUN.i >= RUN.ids.length) return vRunDone();
  var q = QBY[RUN.ids[RUN.i]], done = RUN.res[q.id]!==undefined;
  var h = '<div class="prog"><span class="crumb">'+esc(runLabel(key))+' · '+esc(t('q'))+' '+(RUN.i+1)+' '+esc(t('of'))+' '+RUN.ids.length+'</span><span class="dots">';
  RUN.ids.forEach(function(id, i){ var r = RUN.res[id]; h += '<i class="'+(r===true?'c':r===false?'w':'')+(i===RUN.i?' cur':'')+'"></i>'; });
  h += '</span></div>';
  h += qCard(q, RUN.orders[q.id], {done:done, picks:RUN.picks[q.id]||[], askWhy:true});
  h += '<div class="act"><button type="button" class="btn" id="prev"'+(RUN.i?'':' disabled')+'>← '+esc(t('prev'))+'</button>';
  if (!done) h += '<button type="button" class="btn primary" id="chk" disabled>'+esc(t('check'))+'</button>';
  else h += '<button type="button" class="btn primary" id="nxt">'+esc(RUN.i===RUN.ids.length-1?t('finish'):t('next'))+' →</button>';
  h += '</div>';
  app.innerHTML = h;
  var card = app.querySelector('.q');
  if (!done){
    var chk = document.getElementById('chk');
    wireOptions(card, q, function(p){ RUN.picks[q.id]=p; chk.disabled = p.length!==q.c.length; });
    chk.addEventListener('click', function(){
      var p = picked(card); if (p.length!==q.c.length) return;
      var ok = sameSet(p, q.c); RUN.res[q.id]=ok; RUN.picks[q.id]=p; rec(q, ok, p);
      vRun(key); var r = app.querySelector('.result'); if (r) r.scrollIntoView({behavior:'smooth', block:'nearest'});
    });
  } else {
    wireWhy(card, q);
    document.getElementById('nxt').addEventListener('click', function(){ RUN.i++; vRun(key); window.scrollTo({top: app.offsetTop-60, behavior:'smooth'}); });
  }
  document.getElementById('prev').addEventListener('click', function(){ if (RUN.i){ RUN.i--; vRun(key); } });
}
function vRunDone(){
  var n = RUN.ids.length, c = RUN.ids.filter(function(id){ return RUN.res[id]===true; }).length;
  var h = '<div class="panel"><h2 style="margin-top:0">'+esc(t('setDone'))+'</h2><p class="verdict-line '+(c/n>=0.75?'ok':'no')+'">'+esc(t('setScore',{c:c,n:n}))+'</p>';
  h += '<div class="row" style="margin-top:12px"><button type="button" class="btn primary" id="again">'+esc(t('again'))+'</button><a class="btn" href="#topics">'+esc(t('backTopics'))+'</a>';
  if (c<n) h += '<a class="btn" href="#review">'+esc(t('reviewMisses'))+'</a>';
  h += '</div></div>';
  app.innerHTML = h;
  document.getElementById('again').addEventListener('click', function(){ var k = RUN.key; RUN = null; vRun(k); });
}

/* full exam */
var MODES = {full:{n:65, w:[22,17,14,12], min:130}, quick:{n:20, w:[7,5,4,4], min:40}};
function newExam(timed, mode){
  var M = MODES[mode] || MODES.full, ids = [];
  [1,2,3,4].forEach(function(d){ ids = ids.concat(shuffle(QS.filter(function(q){return q.d===d;})).slice(0, M.w[d-1]).map(function(q){return q.id;})); });
  ids = shuffle(ids);
  var orders = {}; ids.forEach(function(id){ orders[id] = shuffle(QBY[id].en.o.map(function(_,i){return i;})); });
  S.cur = {ids:ids, orders:orders, picks:{}, flags:{}, i:0, timed:!!timed, mode:mode, end: timed ? Date.now()+M.min*60000 : 0, start:Date.now()};
  save();
}
var timerI = null;
function stopTimer(){ if (timerI){ clearInterval(timerI); timerI=null; } }
function vExam(){
  stopTimer();
  var E = S.cur;
  if (E && E.done) return vExamResult(E);
  if (!E || !E.ids){
    var h = '<div class="panel"><h2 style="margin-top:0">'+esc(t('examH'))+'</h2><p>'+esc(t('examP'))+'</p></div>';
    [['full','fullMock','fullMockP'],['quick','quickMock','quickMockP']].forEach(function(m){
      var M = MODES[m[0]];
      h += '<div class="panel"><h3 style="margin-top:0">'+esc(t(m[1]))+'</h3><p class="small muted">'+esc(t(m[2]))+'</p>';
      h += '<div class="row" style="margin-top:10px"><button type="button" class="btn primary" data-st="'+m[0]+'" data-tm="1">'+esc(t('start'))+' · '+esc(t('timed',{m:M.min}))+'</button>';
      h += '<button type="button" class="btn" data-st="'+m[0]+'" data-tm="0">'+esc(t('start'))+' · '+esc(t('untimed'))+'</button></div></div>';
    });
    h += vHistoryHTML();
    app.innerHTML = h;
    app.querySelectorAll('[data-st]').forEach(function(b){ b.addEventListener('click', function(){ newExam(b.dataset.tm==='1', b.dataset.st); vExam(); }); });
    return;
  }
  if (E.timed && Date.now() >= E.end){ submitExam(true); return; }
  var q = QBY[E.ids[E.i]];
  var h2 = '<div class="prog"><span class="crumb">'+esc(t('q'))+' '+(E.i+1)+' '+esc(t('of'))+' '+E.ids.length+'</span>';
  if (E.timed) h2 += '<span class="timer" id="tm"></span>';
  h2 += '</div>';
  h2 += qCard(q, E.orders[q.id], {picks:E.picks[q.id]||[]});
  h2 += '<div class="act"><button type="button" class="btn" id="prev"'+(E.i?'':' disabled')+'>← '+esc(t('prev'))+'</button>';
  h2 += '<button type="button" class="btn small" id="flag" aria-pressed="'+(!!E.flags[q.id])+'">⚑ '+esc(E.flags[q.id]?t('flagged'):t('flag'))+'</button>';
  if (E.i < E.ids.length-1) h2 += '<button type="button" class="btn primary" id="nxt">'+esc(t('next'))+' →</button>';
  else h2 += '<button type="button" class="btn primary" id="sub">'+esc(t('submit'))+'</button>';
  h2 += '</div><div class="grid-nav" aria-label="Questions">';
  E.ids.forEach(function(id, i){ var cl = (E.picks[id]&&E.picks[id].length?'ans ':'')+(E.flags[id]?'flag ':'')+(i===E.i?'cur':''); h2 += '<button type="button" data-i="'+i+'" class="'+cl+'">'+(i+1)+'</button>'; });
  h2 += '</div><div class="row" style="margin-top:16px;justify-content:space-between"><button type="button" class="btn small" id="sub2">'+esc(t('submit'))+'</button><button type="button" class="btn small" id="disc">'+esc(t('discard'))+'</button></div>';
  app.innerHTML = h2;
  var card = app.querySelector('.q');
  wireOptions(card, q, function(p){ E.picks[q.id]=p; save(); var gb = app.querySelector('.grid-nav button[data-i="'+E.i+'"]'); if (gb) gb.classList.toggle('ans', p.length>0); });
  function go(i){ E.i=i; save(); vExam(); window.scrollTo({top: app.offsetTop-60}); }
  document.getElementById('prev').addEventListener('click', function(){ if (E.i) go(E.i-1); });
  var nx = document.getElementById('nxt'); if (nx) nx.addEventListener('click', function(){ go(E.i+1); });
  document.getElementById('flag').addEventListener('click', function(){ E.flags[q.id] = !E.flags[q.id]; save(); vExam(); });
  app.querySelectorAll('.grid-nav button').forEach(function(b){ b.addEventListener('click', function(){ go(+b.dataset.i); }); });
  function askSubmit(){ var u = E.ids.filter(function(id){ return !(E.picks[id]&&E.picks[id].length===QBY[id].c.length); }).length; if (!u) submitExam(false); else ask(t('confirmSubmit',{u:u}), function(){ submitExam(false); }); }
  var sb = document.getElementById('sub'); if (sb) sb.addEventListener('click', askSubmit);
  document.getElementById('sub2').addEventListener('click', askSubmit);
  document.getElementById('disc').addEventListener('click', function(){ ask(t('discard')+'?', function(){ S.cur=null; save(); vExam(); }); });
  if (E.timed){
    var tm = document.getElementById('tm');
    var tick = function(){ var left = Math.max(0, E.end-Date.now()), m = Math.floor(left/60000), s = Math.floor(left/1000)%60; tm.textContent = '⏱ '+m+':'+(s<10?'0':'')+s; tm.classList.toggle('low', left<5*60000); if (!left){ stopTimer(); submitExam(true); } };
    tick(); timerI = setInterval(tick, 1000);
  }
}
function submitExam(timeUp){
  stopTimer();
  var E = S.cur, by = {1:[0,0],2:[0,0],3:[0,0],4:[0,0]}, c = 0;
  E.ids.forEach(function(id){ var q = QBY[id], p = E.picks[id]||[], ok = p.length===q.c.length && sameSet(p, q.c); by[q.d][1]++; if (ok){ by[q.d][0]++; c++; } if (p.length) rec(q, ok, p); });
  E.done = true; E.c = c; E.by = by; E.timeUp = !!timeUp;
  var pct = Math.round(100*c/E.ids.length);
  S.exams.unshift({ts:Date.now(), c:c, n:E.ids.length, pct:pct, by:by}); S.exams = S.exams.slice(0, 20);
  save(); vExamResult(E);
}
function vExamResult(E){
  var n = E.ids.length, pct = Math.round(100*E.c/n);
  var h = '<div class="panel">';
  if (E.timeUp) h += '<p class="callout">'+esc(t('timeUp'))+'</p>';
  h += '<h2 style="margin-top:0">'+esc(t('examRes'))+'</h2><p class="verdict-line '+(pct>=75?'ok':'no')+'">'+E.c+' / '+n+' · '+pct+'%</p><p class="small muted">'+esc(t('passLine'))+'</p>';
  h += '<h3 style="margin-top:14px">'+esc(t('byDomain'))+'</h3>';
  [1,2,3,4].forEach(function(d){ var b = E.by[d]; h += '<div class="d'+d+'" style="margin:10px 0"><div class="row small" style="justify-content:space-between"><span>'+esc(L(domOf(d).name))+'</span><span class="mono">'+b[0]+' / '+b[1]+'</span></div>'+barHTML({n:b[1],c:b[0],w:b[1]-b[0]})+'</div>'; });
  h += '<div class="row" style="margin-top:14px"><button type="button" class="btn primary" id="newx">'+esc(t('start'))+'</button><a class="btn" href="#review">'+esc(t('reviewMisses'))+'</a></div></div>';
  h += '<h2>'+esc(t('allQs'))+'</h2>';
  E.ids.forEach(function(id, i){
    var q = QBY[id], p = E.picks[id]||[], ok = p.length===q.c.length && sameSet(p, q.c), T = q[lang]||q.en;
    h += '<details class="rv"><summary><span class="mk '+(ok?'c':'w')+'">'+(i+1)+'. '+(ok?'✓':'✗')+'</span><span>'+strip(T.q)+'</span></summary>'+qCard(q, E.orders[id], {done:true, picks:p})+'</details>';
  });
  app.innerHTML = h;
  document.getElementById('newx').addEventListener('click', function(){ S.cur = null; save(); vExam(); });
}
function strip(s){ var d = document.createElement('div'); d.innerHTML = s; return esc(d.textContent); }
function vHistoryHTML(){
  var h = '<h2>'+esc(t('history'))+'</h2>';
  if (!S.exams.length) return h + '<p class="muted">'+esc(t('noHistory'))+'</p>';
  h += '<table class="t"><thead><tr><th>#</th><th>%</th><th>'+esc(t('byDomain'))+'</th></tr></thead><tbody>';
  S.exams.forEach(function(e, i){ var d = new Date(e.ts); h += '<tr><td class="mono">'+d.toLocaleDateString()+'</td><td class="mono"><b>'+e.pct+'%</b> ('+e.c+'/'+e.n+')</td><td class="mono small">'+[1,2,3,4].map(function(k){ return 'D'+k+' '+e.by[k][0]+'/'+e.by[k][1]; }).join(' · ')+'</td></tr>'; });
  return h + '</tbody></table>';
}

/* review */
function vReview(){
  var miss = QS.filter(function(q){ var r=S.a[q.id]; return r && !r.ok; });
  var h = '<h2 style="margin-top:0">'+esc(t('reviewH'))+'</h2>';
  if (!miss.length){ app.innerHTML = h+'<div class="empty">'+esc(t('reviewNone'))+'</div>'; return; }
  var mc = {m1:0,m2:0,m3:0}, tc = {};
  miss.forEach(function(q){ var r = S.a[q.id]; if (r.m) mc[r.m]++; if (q.trap) tc[q.trap]=(tc[q.trap]||0)+1; });
  h += '<div class="row" style="margin:0 0 16px"><a class="btn primary" href="#run/missed">'+esc(t('retryMisses'))+' ('+miss.length+')</a></div>';
  h += '<div class="stats"><div class="stat"><span>'+esc(t('mistakes'))+'</span>';
  ['m1','m2','m3'].forEach(function(k){ h += '<div class="small">'+esc(t(k))+': <b class="mono">'+mc[k]+'</b></div>'; });
  h += '</div><div class="stat"><span>'+esc(t('traps'))+'</span>';
  Object.keys(tc).sort(function(a,b){return tc[b]-tc[a];}).forEach(function(k){ h += '<div class="small">'+esc((TRAPS[k][lang]||TRAPS[k].en).n)+': <b class="mono">'+tc[k]+'</b></div>'; });
  h += '</div></div>';
  [1,2,3,4].forEach(function(d){
    var dm = miss.filter(function(q){return q.d===d;}); if (!dm.length) return;
    h += '<h3 class="d'+d+'" style="margin:22px 0 10px;color:var(--dc)">'+esc(L(domOf(d).name))+' ('+dm.length+')</h3>';
    dm.forEach(function(q){
      var r = S.a[q.id], T = q[lang]||q.en, ord = q.en.o.map(function(_,i){return i;});
      h += '<details class="rv"><summary><span class="mk w">✗</span><span>'+strip(T.q)+' <span class="muted small">· '+esc(L(topicOf(q.t).name))+'</span></span></summary>'+qCard(q, ord, {done:true, picks:r.p||[], askWhy:true})+'</details>';
    });
  });
  app.innerHTML = h;
  app.querySelectorAll('details.rv').forEach(function(dt){ var id = dt.querySelector('.q').dataset.id; wireWhy(dt, QBY[id]); });
}

/* revision notes */
function vNotes(tid){
  var h = '<h2 style="margin-top:0">'+esc(t('notesH'))+'</h2><p class="muted">'+esc(t('notesP'))+'</p>';
  if (tid) h += '<div class="row" style="margin:0 0 14px"><a class="btn small" href="#notes">'+esc(t('allNotes'))+'</a></div>';
  DOMS.forEach(function(D, di){
    var dn = di+1, tps = TOPICS.filter(function(tp){ return tp.d===dn && tp.notes && (!tid || tp.id===tid); });
    if (!tps.length) return;
    h += '<section class="dom d'+dn+'"><div class="dom-h"><div><h3>'+esc(L(D.name))+'</h3></div><span class="wt">'+D.w+'% '+esc(t('weight'))+'</span></div>';
    tps.forEach(function(tp){
      var items = (tp.notes[lang] && tp.notes[lang].length) ? tp.notes[lang] : tp.notes.en;
      h += '<div class="notes" id="n-'+tp.id+'"><h4>'+esc(L(tp.name))+'</h4><ul>'+items.map(function(x){ return '<li>'+x+'</li>'; }).join('')+'</ul>';
      h += '<a class="btn small" href="#run/t:'+tp.id+'">'+esc(t('practiceTopic'))+' →</a></div>';
    });
    h += '</section>';
  });
  app.innerHTML = h;
}

/* method */
function vMethod(){ app.innerHTML = '<div class="method">'+L(DATA.method)+'</div>'; }

/* ---------- routing + language ---------- */
function route(){
  stopTimer();
  var h = (location.hash||'#topics').slice(1), tab = h.split('/')[0];
  if (['topics','exam','review','method','run','notes'].indexOf(tab)<0) tab = 'topics';
  document.querySelectorAll('.tabs a').forEach(function(a){ a.toggleAttribute('aria-current', a.dataset.tab===(tab==='run'?'topics':tab)); if (a.dataset.tab===(tab==='run'?'topics':tab)) a.setAttribute('aria-current','page'); });
  if (tab==='topics') vTopics();
  else if (tab==='exam') vExam();
  else if (tab==='review') vReview();
  else if (tab==='method') vMethod();
  else if (tab==='notes') vNotes(decodeURIComponent(h.slice(6)) || null);
  else if (tab==='run') vRun(decodeURIComponent(h.slice(4)));
}
function applyLang(){
  document.documentElement.lang = lang;
  document.querySelectorAll('[data-ui]').forEach(function(el){ el.textContent = t(el.dataset.ui); });
  document.title = t('title');
  document.querySelectorAll('.lang-sw button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.l===lang)); });
}
document.querySelectorAll('.lang-sw button').forEach(function(b){ b.addEventListener('click', function(){
  if (lang===b.dataset.l) return; lang = b.dataset.l; try{ localStorage.setItem(LKEY, lang); }catch(e){} applyLang(); route();
}); });
window.addEventListener('hashchange', function(){ if (location.hash.indexOf('#run/')!==0) RUN = RUN; route(); });
document.addEventListener('keydown', function(e){
  if (e.target.matches('input,textarea') || e.metaKey || e.ctrlKey || e.altKey || document.querySelector('.askov')) return;
  var opts = app.querySelectorAll('.q:not(.done) .opt');
  if (/^[1-5a-e]$/i.test(e.key) && opts.length){ var i = isNaN(+e.key) ? e.key.toLowerCase().charCodeAt(0)-97 : +e.key-1; if (opts[i]) { opts[i].click(); e.preventDefault(); } }
  else if (e.key==='Enter'){ var b = document.getElementById('chk') || document.getElementById('nxt'); if (b && !b.disabled && document.activeElement && !document.activeElement.matches('a,summary')){ b.click(); e.preventDefault(); } }
});
applyLang(); route();
})();
