(function(){
'use strict';
var DATA = JSON.parse(document.getElementById('qdata').textContent);
var QS = DATA.qs, TOPICS = DATA.topics, TRAPS = DATA.traps, DOMS = DATA.domains, CHEATS = DATA.cheats || [];
var QBY = {}; QS.forEach(function(q){ QBY[q.id] = q; });
var SKEY = 'deapx-v1', LKEY = 'deapx-lang', TKEY = 'deapx-theme';
var lang = 'en';
try { lang = localStorage.getItem(LKEY) || 'en'; } catch(e){}
if (lang !== 'te') lang = 'en';
var NV = QS.filter(function(q){ return q.src==='v'; }).length;

/* ---------- UI strings ---------- */
var UI = {
 en: {
  brand:'Practice', title:'DEA-C01 Practice: notes, questions and mock exams',
  home:'Welcome', method:'How to read a question', start:'Start here', practiseH:'Practise', reviseH:'Revise',
  runAll:'Practise everything', mock:'Mock exam', misses:'My misses', cheats:'Which service when', notesAll:'All revision notes',
  filter:'Search topics…', answeredOf:'{a} of {n} answered',
  homeH:'DEA-C01 Practice', homeLede:'Everything for the AWS Certified Data Engineer – Associate exam in one place: plain-words notes and comparison tables for each of the 17 topics, {n} scenario questions with the answer and the reason in a dropdown, mock exams that follow the real weights, and a list of what you got wrong.',
  kQs:'practice questions', kVideo:'from the video course', kTopics:'topics (task statements)', kMock:'question mock exam',
  glance:'The exam at a glance', gQs:'Questions', gQsV:'65 (50 scored, 15 unscored and unmarked)', gTime:'Time', gTimeV:'130 minutes', gPass:'Passing score', gPassV:'720 out of 1000 (scaled)', gGuide:'Exam guide', gGuideV:'Version 1.2, 26 November 2026', gDomains:'Domain weights',
  howH:'How to use this site', how1:'Open a topic in the sidebar and read its <b>Notes</b> tab: a plain-words intro, comparison tables and the facts the exam keeps testing.', how2:'Switch to <b>Practice</b> and answer the topic’s questions one at a time. You see why every option is right or wrong.', how3:'Use <b>All questions</b> to revise fast: read each scenario, decide, then open the dropdown to check.', how4:'When most topics are green, take a <b>Mock exam</b>. Aim for 75% or more.', how5:'Fix weak spots in <b>My misses</b> and the <b>Which service when</b> cheat sheet.',
  progH:'Your progress', statAns:'Questions answered', statAcc:'Right on last try', statMiss:'Still to fix', statExam:'Best mock score', studied:'topics studied',
  continue:'Continue with {t}', domainsH:'Topics by domain', reset:'Reset all progress', confirmReset:'Clear every saved answer, studied mark and exam on this device?',
  weight:'of the exam', qs:'questions', answered:'answered', correct:'right', fromVideoN:'{v} from the video',
  tabNotes:'Notes', tabPractice:'Practice', tabQs:'All questions',
  plain:'In plain words', tests:'What the exam tests', facts:'Key facts to remember', nextStep:'Next step', nextStepP:'Practise the {n} questions on this topic, one at a time.', startPractice:'Start practice',
  markDone:'Mark topic as studied', isDone:'Studied ✓', donePrompt:'Read the notes and practised the questions? Mark it so the sidebar shows your progress.', doneOn:'You marked this topic as studied.',
  showAll:'Show all answers', hideAll:'Hide all answers', showAns:'Show answer and explanation', answerIs:'Answer', allQsP:'Read each scenario, pick your answer in your head, then open the dropdown. Options are in a fixed order here; in Practice they are shuffled.',
  prevP:'Previous', nextP:'Next',
  check:'Check answer', next:'Next question', prev:'Back', finish:'See results', pickN:'Choose {n}', pickOne:'Choose one',
  rightLine:'Right answer.', wrongLine:'Not this time.', correctOpt:'Correct', wrongOpt:'Wrong',
  sig:'The sentence that decides it', keys:'Hint words to spot', trap:'Trap the wrong answers set', tip:'Remember', whyOpts:'Why each option is right or wrong',
  whyMiss:'Why did you miss it? (helps your review)', m1:'Didn’t know a fact', m2:'Missed the constraint', m3:'Picked the “production” answer',
  fromVideo:'From the video', newQ:'New', multi:'Choose two',
  setDone:'Set finished', setScore:'{c} of {n} right', again:'Try this set again', backHome:'Back to the start', reviewMisses:'Review my misses',
  runAllP:'All {n} questions, shuffled. Your answers count towards each topic’s progress.', runMissedH:'Retry my misses', runDom:'Practise this domain', runDomH:'Practise a whole domain',
  examH:'Mock exams', examP:'Questions are drawn by the exam’s domain weights (34 / 26 / 22 / 18) and answers stay hidden until you submit. The real exam has 65 questions in 130 minutes, 50 of them scored, and you need 720 out of 1000.',
  fullMock:'Full mock exam', fullMockP:'65 questions, like the real exam.', quickMock:'Quick mock', quickMockP:'20 questions for a short session.',
  timed:'Timed: {m} minutes', untimed:'No timer', startX:'Start exam', flag:'Flag for review', flagged:'Flagged',
  submit:'Submit exam', confirmSubmit:'Submit now? {u} questions are unanswered.', timeUp:'Time is up. Your exam was submitted.', discard:'Discard this exam',
  examRes:'Exam result', passLine:'Aim for 75% or more on practice exams before you book; the real exam is scaled, so treat this as a guide, not a pass mark.',
  byDomain:'By domain', allQs:'All questions', history:'Past attempts', noHistory:'No mock exams yet.', newExam:'New exam',
  reviewH:'My misses', reviewP:'Questions you got wrong last time. They stay here until you answer them right.', reviewNone:'Nothing to review yet. Questions you miss show up here until you get them right.',
  retryMisses:'Retry all my misses', mistakes:'Why you missed them', traps:'Traps you fell for',
  cheatsP:'Exam questions hide the answer in a phrase such as “least operational overhead” or “replay”. Match the phrase in the left column to the service, and notice the tempting wrong answer on the right.', cheatsFilter:'Filter, for example: replay, Salesforce, PII', noMatch:'Nothing matches that filter.',
  notesAllP:'Every topic’s notes on one page. Good for a last read before the exam, or to print.',
  of:'of', q:'Question', saved:'Saved', ok:'Yes', cancel:'Cancel',
  foot:'Questions are written for this site in our own words. Most of the first {v} follow the decisions worked through in the free 14-hour DEA-C01 course on YouTube by sthithapragna; the rest are new and marked “New”. Exam facts follow the DEA-C01 exam guide v1.2 (November 2026). Your answers are saved only in this browser.'
 },
 te: {
  brand:'Practice', title:'DEA-C01 Practice: notes, questions, mock exams',
  home:'స్వాగతం', method:'Question ని ఎలా చదవాలి', start:'ఇక్కడ మొదలుపెట్టండి', practiseH:'Practice', reviseH:'Revision',
  runAll:'అన్నీ practice', mock:'Mock exam', misses:'నా తప్పులు', cheats:'ఏ service ఎప్పుడు', notesAll:'అన్ని revision notes',
  filter:'Topics వెతకండి…', answeredOf:'{n} లో {a} answer చేశారు',
  homeH:'DEA-C01 Practice', homeLede:'AWS Certified Data Engineer – Associate exam కి కావాల్సినవన్నీ ఒకేచోట: 17 topics ప్రతిదానికి సులభమైన మాటల్లో notes, comparison tables, dropdown లో answer, కారణం ఉన్న {n} scenario questions, అసలు weights ప్రకారం mock exams, మీరు తప్పు చేసిన వాటి జాబితా.',
  kQs:'practice questions', kVideo:'video course నుంచి', kTopics:'topics (task statements)', kMock:'questions mock exam',
  glance:'Exam ఒక్క చూపులో', gQs:'Questions', gQsV:'65 (50 కి score, 15 unscored, గుర్తు లేకుండా)', gTime:'సమయం', gTimeV:'130 నిమిషాలు', gPass:'Pass score', gPassV:'1000 లో 720 (scaled)', gGuide:'Exam guide', gGuideV:'Version 1.2, 26 November 2026', gDomains:'Domain weights',
  howH:'ఈ site ని ఎలా వాడాలి', how1:'Sidebar లో ఒక topic తెరిచి <b>Notes</b> tab చదవండి: సులభమైన intro, comparison tables, exam మళ్లీ మళ్లీ అడిగే facts.', how2:'<b>Practice</b> కి మారి ఆ topic questions ఒక్కొక్కటిగా answer చేయండి. ప్రతి option ఎందుకు సరైనదో లేదా తప్పో చూస్తారు.', how3:'వేగంగా revise చేయడానికి <b>All questions</b>: scenario చదివి, నిర్ణయించి, dropdown తెరిచి check చేయండి.', how4:'చాలా topics ఆకుపచ్చ అయ్యాక <b>Mock exam</b> రాయండి. 75% లేదా ఎక్కువ లక్ష్యం.', how5:'బలహీనమైనవి <b>నా తప్పులు</b>, <b>ఏ service ఎప్పుడు</b> cheat sheet తో సరిచేయండి.',
  progH:'మీ progress', statAns:'Answer చేసిన questions', statAcc:'చివరి ప్రయత్నంలో సరైనవి', statMiss:'ఇంకా సరిచేయాల్సినవి', statExam:'Best mock score', studied:'topics చదివారు',
  continue:'{t} తో కొనసాగించండి', domainsH:'Domain వారీగా topics', reset:'Progress మొత్తం reset', confirmReset:'ఈ device లో save అయిన answers, studied marks, exams అన్నీ తీసేయాలా?',
  weight:'exam లో', qs:'questions', answered:'answer చేశారు', correct:'సరైనవి', fromVideoN:'{v} video నుంచి',
  tabNotes:'Notes', tabPractice:'Practice', tabQs:'అన్ని questions',
  plain:'సులభమైన మాటల్లో', tests:'Exam ఏం test చేస్తుంది', facts:'గుర్తుంచుకోవాల్సిన facts', nextStep:'తర్వాతి step', nextStepP:'ఈ topic లోని {n} questions ఒక్కొక్కటిగా practice చేయండి.', startPractice:'Practice మొదలుపెట్టండి',
  markDone:'Topic చదివినట్టు గుర్తు పెట్టండి', isDone:'చదివారు ✓', donePrompt:'Notes చదివి questions practice చేశారా? గుర్తు పెడితే sidebar మీ progress చూపిస్తుంది.', doneOn:'ఈ topic చదివినట్టు గుర్తు పెట్టారు.',
  showAll:'అన్ని answers చూపించు', hideAll:'అన్ని answers దాచు', showAns:'Answer, వివరణ చూపించు', answerIs:'Answer', allQsP:'ప్రతి scenario చదివి, మనసులో answer ఎంచుకుని, dropdown తెరవండి. ఇక్కడ options స్థిర క్రమంలో ఉంటాయి; Practice లో shuffle అవుతాయి.',
  prevP:'ముందుది', nextP:'తర్వాతిది',
  check:'Answer check చేయండి', next:'తర్వాతి question', prev:'వెనక్కి', finish:'Results చూడండి', pickN:'{n} ఎంచుకోండి', pickOne:'ఒకటి ఎంచుకోండి',
  rightLine:'సరైన answer.', wrongLine:'ఈసారి కాలేదు.', correctOpt:'సరైనది', wrongOpt:'తప్పు',
  sig:'Answer ని నిర్ణయించే sentence', keys:'గమనించాల్సిన hint words', trap:'తప్పు answers పెట్టే trap', tip:'గుర్తుంచుకోండి', whyOpts:'ప్రతి option ఎందుకు సరైనది లేదా తప్పు',
  whyMiss:'ఎందుకు miss అయ్యారు? (review కి ఉపయోగపడుతుంది)', m1:'ఒక fact తెలియలేదు', m2:'Constraint ని miss అయ్యాను', m3:'“Production” answer ఎంచుకున్నాను',
  fromVideo:'Video నుంచి', newQ:'New', multi:'రెండు ఎంచుకోండి',
  setDone:'Set పూర్తయింది', setScore:'{n} లో {c} సరైనవి', again:'ఈ set మళ్లీ', backHome:'మొదటి page కి', reviewMisses:'నా తప్పులు review',
  runAllP:'అన్ని {n} questions, shuffle చేసి. మీ answers ప్రతి topic progress లో లెక్కకు వస్తాయి.', runMissedH:'నా తప్పులు మళ్లీ', runDom:'ఈ domain practice', runDomH:'ఒక domain మొత్తం practice',
  examH:'Mock exams', examP:'Exam domain weights (34 / 26 / 22 / 18) ప్రకారం questions తీస్తాం, submit చేసేవరకు answers కనిపించవు. అసలు exam లో 130 నిమిషాల్లో 65 questions, వాటిలో 50 కి score, pass కావాలంటే 1000 కి 720.',
  fullMock:'Full mock exam', fullMockP:'అసలు exam లాగే 65 questions.', quickMock:'Quick mock', quickMockP:'తక్కువ సమయానికి 20 questions.',
  timed:'Timer తో: {m} నిమిషాలు', untimed:'Timer లేకుండా', startX:'Exam start చేయండి', flag:'Review కోసం flag', flagged:'Flag చేశారు',
  submit:'Exam submit చేయండి', confirmSubmit:'ఇప్పుడే submit చేయాలా? {u} questions కి answer ఇవ్వలేదు.', timeUp:'సమయం అయిపోయింది. మీ exam submit అయింది.', discard:'ఈ exam తీసేయండి',
  examRes:'Exam result', passLine:'Exam book చేసే ముందు practice exams లో 75% లేదా ఎక్కువ లక్ష్యంగా పెట్టుకోండి; అసలు exam scaled score, కాబట్టి ఇది ఒక guide మాత్రమే, pass mark కాదు.',
  byDomain:'Domain వారీగా', allQs:'అన్ని questions', history:'గత attempts', noHistory:'ఇంకా mock exams రాయలేదు.', newExam:'కొత్త exam',
  reviewH:'నా తప్పులు', reviewP:'చివరిసారి తప్పు చేసిన questions. సరిగ్గా answer చేసేవరకు ఇక్కడే ఉంటాయి.', reviewNone:'ఇంకా review చేయాల్సింది ఏమీ లేదు. మీరు miss చేసిన questions సరిగ్గా answer చేసేవరకు ఇక్కడ కనిపిస్తాయి.',
  retryMisses:'నా తప్పులన్నీ మళ్లీ', mistakes:'ఎందుకు miss అయ్యారు', traps:'మీరు పడిన traps',
  cheatsP:'Exam questions answer ని “least operational overhead” లేదా “replay” లాంటి phrase లో దాస్తాయి. ఎడమ column లోని phrase ని service తో సరిపోల్చండి, కుడివైపు ఆకర్షించే తప్పు answer గమనించండి.', cheatsFilter:'Filter, ఉదా: replay, Salesforce, PII', noMatch:'ఆ filter కి ఏదీ సరిపోలేదు.',
  notesAllP:'ప్రతి topic notes ఒకే page లో. Exam ముందు చివరిసారి చదవడానికి లేదా print కి బాగుంటుంది.',
  of:'/', q:'Question', saved:'Save అయింది', ok:'అవును', cancel:'వద్దు',
  foot:'ఈ site లోని questions అన్నీ మా సొంత మాటల్లో రాసినవి. మొదటి {v} లో చాలావరకు sthithapragna గారి ఉచిత 14-గంటల DEA-C01 YouTube course లో చర్చించిన decisions ని అనుసరిస్తాయి; మిగిలినవి కొత్తవి, “New” అని గుర్తు పెట్టాం. Exam facts DEA-C01 exam guide v1.2 (November 2026) ప్రకారం. మీ answers ఈ browser లోనే save అవుతాయి.'
 }
};
function t(k, vars){ var s = (UI[lang] && UI[lang][k]) || UI.en[k] || k; if (vars) for (var v in vars) s = s.split('{'+v+'}').join(vars[v]); return s; }
function L(o){ return (o && (o[lang] || o.en)) || ''; }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
function strip(s){ var d = document.createElement('div'); d.innerHTML = s; return esc(d.textContent); }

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
function blank(){ return {a:{}, exams:[], cur:null, done:{}}; }
function load(){ try { var s = JSON.parse(localStorage.getItem(SKEY)); if (s && s.a) return s; } catch(e){} return blank(); }
var S = load();
if (!S.exams) S.exams = [];
if (!S.done) S.done = {};
function save(){ try { localStorage.setItem(SKEY, JSON.stringify(S)); } catch(e){} flash(); updateMeta(); }
var flashT; function flash(){ var el = document.getElementById('saved'); if (!el) return; el.textContent = '✓ ' + t('saved'); clearTimeout(flashT); flashT = setTimeout(function(){ el.textContent=''; }, 1500); }
function rec(q, ok, picks){
  var r = S.a[q.id] || {n:0, k:0};
  r.n++; if (ok) r.k++; r.ok = ok; r.p = picks; r.ts = Date.now();
  if (ok) delete r.m;
  S.a[q.id] = r; save(); updateSide();
}

/* ---------- helpers ---------- */
function seedOf(str){ var h = 7; for (var i=0;i<str.length;i++) h = (h*31 + str.charCodeAt(i)) & 0x7fffffff; return h || 1; }
function shuffle(a, seed){
  a = a.slice(); var s = seed || (Math.random()*1e9|0) || 1;
  function rnd(){ s = (s*1103515245 + 12345) & 0x7fffffff; return s/0x7fffffff; }
  for (var i=a.length-1;i>0;i--){ var j=Math.floor(rnd()*(i+1)); var x=a[i]; a[i]=a[j]; a[j]=x; }
  return a;
}
function topicOf(id){ for (var i=0;i<TOPICS.length;i++) if (TOPICS[i].id===id) return TOPICS[i]; return null; }
function domOf(d){ return DOMS[d-1]; }
function tqs(tid){ return QS.filter(function(q){ return q.t===tid; }); }
function statFor(list){
  var a=0,c=0,w=0; list.forEach(function(q){ var r=S.a[q.id]; if(r){ a++; if(r.ok) c++; else w++; } });
  return {n:list.length,a:a,c:c,w:w};
}
function barHTML(st){ var n = st.n || 1; return '<div class="bar" aria-hidden="true"><i class="c" style="width:'+(100*st.c/n)+'%"></i><i class="w" style="width:'+(100*st.w/n)+'%"></i></div>'; }
function letter(i){ return String.fromCharCode(65+i); }
function sameSet(a, b){ if (a.length!==b.length) return false; for (var i=0;i<a.length;i++) if (b.indexOf(a[i])<0) return false; return true; }
function tname(tp){ return L(tp.name).replace(/^\d\.\d\s+/, ''); }
function fixedOrder(q){ return shuffle(q.en.o.map(function(_,i){return i;}), seedOf(q.id)); }
var app = document.getElementById('app');
var H = app; // current render host

/* ---------- pages (sidebar order, pager) ---------- */
var PAGES = [{id:'home'},{id:'method'}];
TOPICS.forEach(function(tp){ PAGES.push({id:tp.id, tp:tp}); });
PAGES.push({id:'cheats'},{id:'notes-all'},{id:'run-all'},{id:'mock'},{id:'misses'});
function pageTitle(id){
  var tp = topicOf(id); if (tp) return L(tp.name);
  return t({home:'home', method:'method', cheats:'cheats', 'notes-all':'notesAll', 'run-all':'runAll', mock:'mock', misses:'misses'}[id] || id);
}
function pagerHTML(id){
  var i = -1; PAGES.forEach(function(p, k){ if (p.id===id) i = k; });
  if (i<0) return '';
  var h = '<nav class="pager" aria-label="Pages">';
  if (i>0) h += '<a href="#'+PAGES[i-1].id+'"><small>← '+esc(t('prevP'))+'</small>'+esc(pageTitle(PAGES[i-1].id))+'</a>';
  if (i<PAGES.length-1) h += '<a class="nx" href="#'+PAGES[i+1].id+'"><small>'+esc(t('nextP'))+' →</small>'+esc(pageTitle(PAGES[i+1].id))+'</a>';
  return h + '</nav>';
}
function footHTML(){ return '<p class="foot">'+esc(t('foot',{v:NV}))+'</p>'; }
function crumbs(parts){ return '<div class="crumbs">'+parts.map(function(p){ return p[1] ? '<a href="#'+p[1]+'">'+esc(p[0])+'</a>' : esc(p[0]); }).join(' › ')+'</div>'; }

/* ---------- sidebar ---------- */
var side = document.getElementById('side');
function buildSide(){
  side.innerHTML = '<input id="filter" type="search" autocomplete="off" aria-label="'+esc(t('filter'))+'" placeholder="'+esc(t('filter'))+'"><div id="sidelist"></div>';
  document.getElementById('filter').addEventListener('input', filterSide);
  updateSide();
}
function lk(href, n, tx, extra, cls){ return '<a class="lk'+(cls?' '+cls:'')+'" href="#'+href+'" data-k="'+href+'">'+(n?'<span class="n">'+esc(n)+'</span>':'')+'<span class="tx">'+esc(tx)+'</span>'+(extra||'')+'</a>'; }
function updateSide(){
  var box = document.getElementById('sidelist'); if (!box) return;
  var h = '<h4>'+esc(t('start'))+'</h4>' + lk('home','',t('home')) + lk('method','',t('method'));
  DOMS.forEach(function(D, di){
    var dn = di+1;
    h += '<div class="d'+dn+'"><h4><a href="#d'+dn+'" style="color:inherit;text-decoration:none">'+esc(L(D.short))+'</a><span class="w">'+D.w+'%</span></h4>';
    TOPICS.filter(function(tp){ return tp.d===dn; }).forEach(function(tp){
      var st = statFor(tqs(tp.id));
      var extra = S.done[tp.id] ? '<span class="tick" title="'+esc(t('isDone'))+'">✓</span>' : '<span class="c">'+st.a+'/'+st.n+'</span>';
      h += lk(tp.id, tp.task, tname(tp), extra).replace('<a class="lk"', '<a class="lk" data-s="'+esc((L(tp.desc)+' '+tp.desc.en).toLowerCase())+'"');
    });
    h += '</div>';
  });
  var miss = QS.filter(function(q){ var r=S.a[q.id]; return r && !r.ok; }).length;
  h += '<h4>'+esc(t('practiseH'))+'</h4>' + lk('run-all','',t('runAll'),'<span class="c">'+QS.length+'</span>') + lk('mock','',t('mock')) + lk('misses','',t('misses'), miss?'<span class="c">'+miss+'</span>':'');
  h += '<h4>'+esc(t('reviseH'))+'</h4>' + lk('cheats','',t('cheats')) + lk('notes-all','',t('notesAll'));
  box.innerHTML = h;
  markSide(); filterSide();
}
function markSide(){
  var cur = curPage();
  side.querySelectorAll('a.lk').forEach(function(a){ if (a.dataset.k===cur) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
}
function filterSide(){
  var f = document.getElementById('filter'); if (!f) return; var v = f.value.trim().toLowerCase();
  side.querySelectorAll('a.lk').forEach(function(a){ a.style.display = (!v || (a.textContent+' '+(a.dataset.s||'')).toLowerCase().indexOf(v)>-1) ? '' : 'none'; });
}
function updateMeta(){ var st = statFor(QS), el = document.getElementById('pmeta'); if (el) el.textContent = t('answeredOf',{a:st.a,n:st.n}); }

/* ---------- question card (practice and exam) ---------- */
function tagsHTML(q, num){
  var tp = topicOf(q.t), h = '<div class="tags">';
  if (num) h += '<span class="tag num">'+esc(t('q'))+' '+num+'</span>';
  h += '<span class="tag">'+esc(tp.task)+' '+esc(L(domOf(q.d).short))+'</span>';
  if (q.c.length>1) h += '<span class="tag multi">'+esc(t('multi'))+'</span>';
  h += '<span class="tag plain">'+esc(q.src==='v'?t('fromVideo'):t('newQ'))+'</span></div>';
  return h;
}
function explainHTML(q, order, picks, withOpts){
  var T = q[lang] || q.en, E = q.en, h = '';
  if (withOpts){
    h += '<div class="box ans"><p class="lb">'+esc(t('answerIs'))+'</p><b>'+order.map(function(oi, di){ return q.c.indexOf(oi)>-1 ? letter(di) : null; }).filter(Boolean).join(', ')+'</b></div>';
    h += '<div class="box"><p class="lb">'+esc(t('whyOpts'))+'</p><ul class="wl">';
    order.forEach(function(oi, di){ var o = T.o[oi] || E.o[oi], c = q.c.indexOf(oi)>-1; h += '<li><span class="m '+(c?'c':'x')+'">'+letter(di)+' '+(c?'✓':'✗')+'</span><span>'+o[1]+'</span></li>'; });
    h += '</ul></div>';
  }
  h += '<div class="box sig"><p class="lb">'+esc(t('sig'))+'</p><q>'+T.sig+'</q>';
  if (q.k && q.k.length) h += '<div class="kw" aria-label="'+esc(t('keys'))+'">'+q.k.map(function(k){return '<span>'+esc(k)+'</span>';}).join('')+'</div>';
  h += '</div>';
  if (q.trap && TRAPS[q.trap]){ var tr = TRAPS[q.trap][lang] || TRAPS[q.trap].en; h += '<div class="box trap"><p class="lb">'+esc(t('trap'))+': '+esc(tr.n)+'</p>'+tr.d+'</div>'; }
  h += '<div class="box"><p class="lb">'+esc(t('tip'))+'</p>'+T.tip+'</div>';
  return h;
}
function qCard(q, order, opts){
  opts = opts || {};
  var T = q[lang] || q.en, E = q.en;
  var h = '<article class="q d'+q.d+(opts.done?' done':'')+'" data-id="'+q.id+'">' + tagsHTML(q);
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
    if (!opts.noVerdict) h += '<p class="verdict-line '+(ok?'ok':'no')+'">'+esc(ok?t('rightLine'):t('wrongLine'))+'</p>';
    h += explainHTML(q, order, picks, false);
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
/* static question with a dropdown answer (All questions tab) */
function qStatic(q, num){
  var T = q[lang] || q.en, E = q.en, order = fixedOrder(q);
  var h = '<article class="q d'+q.d+'" id="q-'+q.id+'">' + tagsHTML(q, num);
  h += '<p class="scen">'+T.s+'</p><p class="stem">'+T.q+'</p><ul class="olist">';
  order.forEach(function(oi, di){ var o = T.o[oi] || E.o[oi]; h += '<li><span class="lt">'+letter(di)+'</span><span>'+o[0]+'</span></li>'; });
  h += '</ul><details class="drop"><summary>'+esc(t('showAns'))+'</summary><div class="in">'+explainHTML(q, order, [], true)+'</div></details></article>';
  return h;
}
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

/* ---------- home ---------- */
function vHome(){
  var all = statFor(QS), best = S.exams.reduce(function(m,e){ return Math.max(m, e.pct); }, -1);
  var nDone = TOPICS.filter(function(tp){ return S.done[tp.id]; }).length;
  var h = '<h1>'+esc(t('homeH'))+'</h1><p class="lede">'+esc(t('homeLede',{n:QS.length}))+'</p>';
  var nextTp = TOPICS.filter(function(tp){ return !S.done[tp.id]; })[0];
  if (nextTp) h += '<div class="row"><a class="btn primary" href="#'+nextTp.id+'">'+esc(t('continue',{t:L(nextTp.name)}))+' →</a><a class="btn" href="#mock">'+esc(t('mock'))+'</a></div>';
  h += '<div class="kpis"><div class="kpi"><b>'+QS.length+'</b><span>'+esc(t('kQs'))+'</span></div><div class="kpi"><b>'+NV+'</b><span>'+esc(t('kVideo'))+'</span></div><div class="kpi"><b>'+TOPICS.length+'</b><span>'+esc(t('kTopics'))+'</span></div><div class="kpi"><b>65</b><span>'+esc(t('kMock'))+'</span></div></div>';
  h += '<h2>'+esc(t('glance'))+'</h2><div class="tw"><table><tbody>';
  [['gQs','gQsV'],['gTime','gTimeV'],['gPass','gPassV'],['gGuide','gGuideV']].forEach(function(r){ h += '<tr><td>'+esc(t(r[0]))+'</td><td>'+esc(t(r[1]))+'</td></tr>'; });
  h += '<tr><td>'+esc(t('gDomains'))+'</td><td>'+DOMS.map(function(D){ return esc(L(D.short))+' <b>'+D.w+'%</b>'; }).join('<br>')+'</td></tr></tbody></table></div>';
  h += '<h2>'+esc(t('howH'))+'</h2><ol class="steps">'+['how1','how2','how3','how4','how5'].map(function(k){ return '<li>'+t(k)+'</li>'; }).join('')+'</ol>';
  h += '<h2>'+esc(t('progH'))+'</h2><div class="kpis">';
  h += '<div class="kpi"><b>'+all.a+' / '+all.n+'</b><span>'+esc(t('statAns'))+'</span></div>';
  h += '<div class="kpi"><b>'+(all.a?Math.round(100*all.c/all.a):0)+'%</b><span>'+esc(t('statAcc'))+'</span></div>';
  h += '<div class="kpi"><b>'+all.w+'</b><span>'+esc(t('statMiss'))+'</span></div>';
  h += '<div class="kpi"><b>'+nDone+' / '+TOPICS.length+'</b><span>'+esc(t('studied'))+'</span></div>';
  h += '<div class="kpi"><b>'+(best<0?'–':best+'%')+'</b><span>'+esc(t('statExam'))+'</span></div></div>';
  DOMS.forEach(function(D, di){
    var dn = di+1, st = statFor(QS.filter(function(q){ return q.d===dn; }));
    h += '<div class="dprog d'+dn+'"><div class="row"><b>'+esc(L(D.name))+'</b><span class="mono small">'+st.a+'/'+st.n+' · '+st.c+' '+esc(t('correct'))+'</span></div>'+barHTML(st)+'</div>';
  });
  h += '<h2>'+esc(t('domainsH'))+'</h2>';
  DOMS.forEach(function(D, di){
    var dn = di+1;
    h += '<h3 class="d'+dn+'" style="color:var(--dc)">'+esc(L(D.name))+' · '+D.w+'% '+esc(t('weight'))+'</h3><p class="small muted" style="margin:0">'+esc(L(D.desc))+'</p><div class="cardgrid">';
    TOPICS.filter(function(tp){ return tp.d===dn; }).forEach(function(tp){
      var st = statFor(tqs(tp.id));
      h += '<a class="card d'+dn+'" href="#'+tp.id+'"><p class="h">'+esc(L(tp.name))+(S.done[tp.id]?' <span style="color:var(--ok)">✓</span>':'')+'</p><p>'+esc(L(tp.desc))+'</p><p class="f">'+st.n+' '+esc(t('qs'))+' · '+st.a+' '+esc(t('answered'))+'</p></a>';
    });
    h += '</div>';
  });
  h += '<div class="row" style="margin-top:18px"><button type="button" class="btn small" id="reset">'+esc(t('reset'))+'</button></div>';
  h += pagerHTML('home') + footHTML();
  app.innerHTML = h;
  document.getElementById('reset').addEventListener('click', function(){
    ask(t('confirmReset'), function(){ S = blank(); RUN = null; save(); updateSide(); route(); });
  });
}

/* ---------- domain pages ---------- */
function vDomain(dn){
  var D = domOf(dn), list = QS.filter(function(q){ return q.d===dn; }), st = statFor(list);
  var h = '<div class="d'+dn+'">' + crumbs([[t('home'),'home'],[L(D.short)]]) + '<h1>'+esc(L(D.name))+'</h1><p class="lede">'+esc(L(D.desc))+'</p>';
  h += '<div class="tmeta"><span class="pill d">'+D.w+'% '+esc(t('weight'))+'</span><span class="pill">'+list.length+' '+esc(t('qs'))+'</span><span class="pill">'+st.a+' '+esc(t('answered'))+' · '+st.c+' '+esc(t('correct'))+'</span></div>';
  h += '<div style="margin:10px 0 0;max-width:420px">'+barHTML(st)+'</div><div class="cardgrid">';
  TOPICS.filter(function(tp){ return tp.d===dn; }).forEach(function(tp){
    var s2 = statFor(tqs(tp.id));
    h += '<a class="card d'+dn+'" href="#'+tp.id+'"><p class="h">'+esc(L(tp.name))+(S.done[tp.id]?' <span style="color:var(--ok)">✓</span>':'')+'</p><p>'+esc(L(tp.desc))+'</p><p class="f">'+s2.n+' '+esc(t('qs'))+' · '+s2.a+' '+esc(t('answered'))+'</p></a>';
  });
  h += '</div><div class="row" style="margin-top:16px"><a class="btn primary" href="#run-d'+dn+'">'+esc(t('runDom'))+' ('+list.length+')</a></div></div>' + footHTML();
  app.innerHTML = h;
}

/* ---------- topic pages ---------- */
function tableHTML(title, rows){
  if (!rows || !rows.length) return '';
  var h = '<div class="tw"><table>'+(title?'<caption>'+title+'</caption>':'')+'<thead><tr>'+rows[0].map(function(c){ return '<th>'+c+'</th>'; }).join('')+'</tr></thead><tbody>';
  rows.slice(1).forEach(function(r){ h += '<tr>'+r.map(function(c){ return '<td>'+c+'</td>'; }).join('')+'</tr>'; });
  return h + '</tbody></table></div>';
}
function notesBody(tp, full){
  var n = tp.notes || {}, h = '';
  if (n.intro) h += '<div class="note"><span class="k">'+esc(t('plain'))+'</span>'+(n.intro[lang] || n.intro.en)+'</div>';
  if (full) h += '<h2>'+esc(t('tests'))+'</h2><p>'+esc(L(tp.desc))+'</p>';
  (n.tables || []).forEach(function(tb){ h += tableHTML(tb.title[lang] || tb.title.en, (tb[lang] && tb[lang].length) ? tb[lang] : tb.en); });
  var items = (n[lang] && n[lang].length) ? n[lang] : (n.en || []);
  if (items.length) h += (full?'<h2>':'<h3>')+esc(t('facts'))+(full?'</h2>':'</h3>')+'<ul class="facts">'+items.map(function(x){ return '<li>'+x+'</li>'; }).join('')+'</ul>';
  return h;
}
function vTopic(tid, tab){
  var tp = topicOf(tid), D = domOf(tp.d), list = tqs(tid), st = statFor(list), nv = list.filter(function(q){ return q.src==='v'; }).length;
  var h = '<div class="d'+tp.d+'">' + crumbs([[t('home'),'home'],[L(D.short)],[tp.task]]);
  h += '<h1>'+esc(L(tp.name))+'</h1><p class="lede">'+esc(L(tp.desc))+'</p>';
  h += '<div class="tmeta"><span class="pill d">'+esc(L(D.short))+' · '+D.w+'% '+esc(t('weight'))+'</span><span class="pill">'+list.length+' '+esc(t('qs'))+'</span><span class="pill">'+esc(t('fromVideoN',{v:nv}))+'</span><span class="pill">'+st.a+' '+esc(t('answered'))+' · '+st.c+' '+esc(t('correct'))+'</span></div>';
  h += '<div style="margin:10px 0 0;max-width:420px">'+barHTML(st)+'</div>';
  h += '<nav class="stabs" aria-label="Sections">';
  [['notes','tabNotes',tid],['practice','tabPractice',tid+'-practice'],['questions','tabQs',tid+'-questions']].forEach(function(x){
    h += '<a href="#'+x[2]+'"'+(tab===x[0]?' aria-current="page"':'')+'>'+esc(t(x[1]))+(x[0]!=='notes'?'<span class="c">'+list.length+'</span>':'')+'</a>';
  });
  h += '</nav><div id="tbody"></div>';
  var on = !!S.done[tid];
  h += '<div class="donebar" data-on="'+(on?1:0)+'"><span>'+esc(on?t('doneOn'):t('donePrompt'))+'</span><button type="button" class="btn'+(on?'':' primary')+'" id="markdone" aria-pressed="'+on+'">'+esc(on?t('isDone'):t('markDone'))+'</button></div>';
  h += pagerHTML(tid) + footHTML() + '</div>';
  app.innerHTML = h;
  var body = document.getElementById('tbody');
  document.getElementById('markdone').addEventListener('click', function(){ if (S.done[tid]) delete S.done[tid]; else S.done[tid] = Date.now(); save(); updateSide(); vTopic(tid, tab); });
  if (tab==='notes'){
    body.innerHTML = notesBody(tp, true) + '<div class="note hl"><span class="k">'+esc(t('nextStep'))+'</span>'+esc(t('nextStepP',{n:list.length}))+'<div class="row" style="margin-top:10px"><a class="btn primary" href="#'+tid+'-practice">'+esc(t('startPractice'))+' →</a><a class="btn" href="#'+tid+'-questions">'+esc(t('tabQs'))+'</a></div></div>';
  } else if (tab==='practice'){
    H = body; vRun('t:'+tid);
  } else {
    var qh = '<p class="muted small">'+esc(t('allQsP'))+'</p><div class="toolbar"><div class="row"><button type="button" class="btn small" id="openall">'+esc(t('showAll'))+'</button><button type="button" class="btn small" id="closeall">'+esc(t('hideAll'))+'</button></div></div>';
    list.forEach(function(q, i){ qh += qStatic(q, i+1); });
    body.innerHTML = qh;
    document.getElementById('openall').addEventListener('click', function(){ body.querySelectorAll('details.drop').forEach(function(d){ d.open = true; }); });
    document.getElementById('closeall').addEventListener('click', function(){ body.querySelectorAll('details.drop').forEach(function(d){ d.open = false; }); });
  }
}

/* ---------- practice runs ---------- */
var RUN = null;
function startRun(key){
  var list;
  if (key==='all') list = shuffle(QS);
  else if (key==='missed') list = shuffle(QS.filter(function(q){ var r=S.a[q.id]; return r && !r.ok; }));
  else if (/^d\d$/.test(key)) list = QS.filter(function(q){ return 'd'+q.d===key; });
  else if (key.indexOf('t:')===0) list = tqs(key.slice(2));
  else list = [];
  RUN = {key:key, ids:list.map(function(q){return q.id;}), i:0, res:{}, picks:{}, orders:{}};
  list.forEach(function(q){ RUN.orders[q.id] = shuffle(q.en.o.map(function(_,i){return i;})); });
}
function vRun(key){
  if (!RUN || RUN.key!==key) startRun(key);
  if (!RUN.ids.length){ H.innerHTML = '<div class="empty">'+esc(t('reviewNone'))+'</div>'; return; }
  if (RUN.i >= RUN.ids.length) return vRunDone();
  var q = QBY[RUN.ids[RUN.i]], done = RUN.res[q.id]!==undefined;
  var h = '<div class="prog"><span class="crumb">'+esc(t('q'))+' '+(RUN.i+1)+' '+esc(t('of'))+' '+RUN.ids.length+'</span><span class="dots">';
  RUN.ids.forEach(function(id, i){ var r = RUN.res[id]; h += '<i class="'+(r===true?'c':r===false?'w':'')+(i===RUN.i?' cur':'')+'"></i>'; });
  h += '</span></div>';
  h += qCard(q, RUN.orders[q.id], {done:done, picks:RUN.picks[q.id]||[], askWhy:true});
  h += '<div class="act"><button type="button" class="btn" id="prev"'+(RUN.i?'':' disabled')+'>← '+esc(t('prev'))+'</button>';
  if (!done) h += '<button type="button" class="btn primary" id="chk" disabled>'+esc(t('check'))+'</button>';
  else h += '<button type="button" class="btn primary" id="nxt">'+esc(RUN.i===RUN.ids.length-1?t('finish'):t('next'))+' →</button>';
  h += '</div>';
  var host = H;
  host.innerHTML = h;
  var card = host.querySelector('.q');
  if (!done){
    var chk = document.getElementById('chk');
    wireOptions(card, q, function(p){ RUN.picks[q.id]=p; chk.disabled = p.length!==q.c.length; });
    chk.addEventListener('click', function(){
      var p = picked(card); if (p.length!==q.c.length) return;
      var ok = sameSet(p, q.c); RUN.res[q.id]=ok; RUN.picks[q.id]=p; rec(q, ok, p);
      H = host; vRun(key); var r = host.querySelector('.result'); if (r && r.scrollIntoView) r.scrollIntoView({behavior:'smooth', block:'nearest'});
    });
  } else {
    wireWhy(card, q);
    document.getElementById('nxt').addEventListener('click', function(){ RUN.i++; H = host; vRun(key); if (host.scrollIntoView) host.scrollIntoView({block:'start'}); });
  }
  document.getElementById('prev').addEventListener('click', function(){ if (RUN.i){ RUN.i--; H = host; vRun(key); } });
}
function vRunDone(){
  var n = RUN.ids.length, c = RUN.ids.filter(function(id){ return RUN.res[id]===true; }).length, host = H;
  var h = '<div class="panel"><h2 style="margin-top:0">'+esc(t('setDone'))+'</h2><p class="verdict-line '+(c/n>=0.75?'ok':'no')+'">'+esc(t('setScore',{c:c,n:n}))+'</p>';
  h += '<div class="row" style="margin-top:12px"><button type="button" class="btn primary" id="again">'+esc(t('again'))+'</button><a class="btn" href="#home">'+esc(t('backHome'))+'</a>';
  if (c<n) h += '<a class="btn" href="#misses">'+esc(t('reviewMisses'))+'</a>';
  h += '</div></div>';
  host.innerHTML = h;
  document.getElementById('again').addEventListener('click', function(){ var k = RUN.key; RUN = null; H = host; vRun(k); });
}
function vRunPage(key){
  var title, lede = '';
  if (key==='all'){ title = t('runAll'); lede = t('runAllP',{n:QS.length}); }
  else if (key==='missed'){ title = t('runMissedH'); }
  else { var D = domOf(+key[1]); title = L(D.name); lede = L(D.desc); }
  var h = crumbs([[t('home'),'home'],[t('practiseH')]]) + '<h1>'+esc(title)+'</h1>' + (lede?'<p class="lede">'+esc(lede)+'</p>':'');
  if (key==='all') h += '<div class="row" style="margin:0 0 16px">'+[1,2,3,4].map(function(d){ return '<a class="btn small" href="#run-d'+d+'">'+esc(L(domOf(d).short))+'</a>'; }).join('')+'</div>';
  h += '<div id="rbody"></div>' + (key==='all'?pagerHTML('run-all'):'') + footHTML();
  app.innerHTML = h;
  H = document.getElementById('rbody'); vRun(key);
}

/* ---------- mock exam ---------- */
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
function vMock(){
  app.innerHTML = crumbs([[t('home'),'home'],[t('practiseH')]]) + '<h1>'+esc(t('examH'))+'</h1><div id="xbody"></div>' + pagerHTML('mock') + footHTML();
  H = document.getElementById('xbody'); vExam();
}
function vExam(){
  stopTimer();
  var E = S.cur, host = H;
  if (E && E.done) return vExamResult(E);
  if (!E || !E.ids){
    var h = '<p class="lede">'+esc(t('examP'))+'</p>';
    [['full','fullMock','fullMockP'],['quick','quickMock','quickMockP']].forEach(function(m){
      var M = MODES[m[0]];
      h += '<div class="panel"><h3 style="margin-top:0">'+esc(t(m[1]))+'</h3><p class="small muted">'+esc(t(m[2]))+'</p>';
      h += '<div class="row" style="margin-top:10px"><button type="button" class="btn primary" data-st="'+m[0]+'" data-tm="1">'+esc(t('startX'))+' · '+esc(t('timed',{m:M.min}))+'</button>';
      h += '<button type="button" class="btn" data-st="'+m[0]+'" data-tm="0">'+esc(t('startX'))+' · '+esc(t('untimed'))+'</button></div></div>';
    });
    h += vHistoryHTML();
    host.innerHTML = h;
    host.querySelectorAll('[data-st]').forEach(function(b){ b.addEventListener('click', function(){ newExam(b.dataset.tm==='1', b.dataset.st); H = host; vExam(); }); });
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
  host.innerHTML = h2;
  var card = host.querySelector('.q');
  wireOptions(card, q, function(p){ E.picks[q.id]=p; save(); var gb = host.querySelector('.grid-nav button[data-i="'+E.i+'"]'); if (gb) gb.classList.toggle('ans', p.length>0); });
  function go(i){ E.i=i; save(); H = host; vExam(); if (host.scrollIntoView) host.scrollIntoView({block:'start'}); }
  document.getElementById('prev').addEventListener('click', function(){ if (E.i) go(E.i-1); });
  var nx = document.getElementById('nxt'); if (nx) nx.addEventListener('click', function(){ go(E.i+1); });
  document.getElementById('flag').addEventListener('click', function(){ E.flags[q.id] = !E.flags[q.id]; save(); H = host; vExam(); });
  host.querySelectorAll('.grid-nav button').forEach(function(b){ b.addEventListener('click', function(){ go(+b.dataset.i); }); });
  function askSubmit(){ var u = E.ids.filter(function(id){ return !(E.picks[id]&&E.picks[id].length===QBY[id].c.length); }).length; if (!u) submitExam(false); else ask(t('confirmSubmit',{u:u}), function(){ submitExam(false); }); }
  var sb = document.getElementById('sub'); if (sb) sb.addEventListener('click', askSubmit);
  document.getElementById('sub2').addEventListener('click', askSubmit);
  document.getElementById('disc').addEventListener('click', function(){ ask(t('discard')+'?', function(){ S.cur=null; save(); H = host; vExam(); }); });
  if (E.timed){
    var tm = document.getElementById('tm');
    var tick = function(){ var left = Math.max(0, E.end-Date.now()), m = Math.floor(left/60000), s = Math.floor(left/1000)%60; tm.textContent = '⏱ '+m+':'+(s<10?'0':'')+s; tm.classList.toggle('low', left<5*60000); if (!left){ stopTimer(); submitExam(true); } };
    tick(); timerI = setInterval(tick, 1000);
  }
}
function submitExam(timeUp){
  stopTimer();
  var E = S.cur, by = {1:[0,0],2:[0,0],3:[0,0],4:[0,0]}, c = 0;
  E.ids.forEach(function(id){ var q = QBY[id], p = E.picks[id]||[], ok = p.length===q.c.length && sameSet(p, q.c); by[q.d][1]++; if (ok){ by[q.d][0]++; c++; } if (p.length){ var r = S.a[q.id] || {n:0,k:0}; r.n++; if (ok) r.k++; r.ok = ok; r.p = p; r.ts = Date.now(); if (ok) delete r.m; S.a[q.id] = r; } });
  E.done = true; E.c = c; E.by = by; E.timeUp = !!timeUp;
  var pct = Math.round(100*c/E.ids.length);
  S.exams.unshift({ts:Date.now(), c:c, n:E.ids.length, pct:pct, by:by}); S.exams = S.exams.slice(0, 20);
  save(); updateSide(); vExamResult(E);
}
function vExamResult(E){
  var n = E.ids.length, pct = Math.round(100*E.c/n), host = H;
  var h = '<div class="panel">';
  if (E.timeUp) h += '<p class="callout">'+esc(t('timeUp'))+'</p>';
  h += '<h2 style="margin-top:0">'+esc(t('examRes'))+'</h2><p class="verdict-line '+(pct>=75?'ok':'no')+'">'+E.c+' / '+n+' · '+pct+'%</p><p class="small muted">'+esc(t('passLine'))+'</p>';
  h += '<h3>'+esc(t('byDomain'))+'</h3>';
  [1,2,3,4].forEach(function(d){ var b = E.by[d]; h += '<div class="dprog d'+d+'"><div class="row"><span>'+esc(L(domOf(d).name))+'</span><span class="mono">'+b[0]+' / '+b[1]+'</span></div>'+barHTML({n:b[1],c:b[0],w:b[1]-b[0]})+'</div>'; });
  h += '<div class="row" style="margin-top:14px"><button type="button" class="btn primary" id="newx">'+esc(t('newExam'))+'</button><a class="btn" href="#misses">'+esc(t('reviewMisses'))+'</a></div></div>';
  h += '<h2>'+esc(t('allQs'))+'</h2>';
  E.ids.forEach(function(id, i){
    var q = QBY[id], p = E.picks[id]||[], ok = p.length===q.c.length && sameSet(p, q.c), T = q[lang]||q.en;
    h += '<details class="rv"><summary><span class="mk '+(ok?'c':'w')+'">'+(i+1)+'. '+(ok?'✓':'✗')+'</span><span>'+strip(T.q)+'</span></summary>'+qCard(q, E.orders[id], {done:true, picks:p})+'</details>';
  });
  host.innerHTML = h;
  document.getElementById('newx').addEventListener('click', function(){ S.cur = null; save(); H = host; vExam(); });
}
function vHistoryHTML(){
  var h = '<h2>'+esc(t('history'))+'</h2>';
  if (!S.exams.length) return h + '<p class="muted">'+esc(t('noHistory'))+'</p>';
  h += '<table class="t"><thead><tr><th>#</th><th>%</th><th>'+esc(t('byDomain'))+'</th></tr></thead><tbody>';
  S.exams.forEach(function(e){ var d = new Date(e.ts); h += '<tr><td class="mono">'+d.toLocaleDateString()+'</td><td class="mono"><b>'+e.pct+'%</b> ('+e.c+'/'+e.n+')</td><td class="mono small">'+[1,2,3,4].map(function(k){ return 'D'+k+' '+e.by[k][0]+'/'+e.by[k][1]; }).join(' · ')+'</td></tr>'; });
  return h + '</tbody></table>';
}

/* ---------- misses ---------- */
function vReview(){
  var miss = QS.filter(function(q){ var r=S.a[q.id]; return r && !r.ok; });
  var h = crumbs([[t('home'),'home'],[t('practiseH')]]) + '<h1>'+esc(t('reviewH'))+'</h1><p class="lede">'+esc(t('reviewP'))+'</p>';
  if (!miss.length){ app.innerHTML = h+'<div class="empty">'+esc(t('reviewNone'))+'</div>'+pagerHTML('misses')+footHTML(); return; }
  var mc = {m1:0,m2:0,m3:0}, tc = {};
  miss.forEach(function(q){ var r = S.a[q.id]; if (r.m) mc[r.m]++; if (q.trap) tc[q.trap]=(tc[q.trap]||0)+1; });
  h += '<div class="row" style="margin:0 0 16px"><a class="btn primary" href="#run-missed">'+esc(t('retryMisses'))+' ('+miss.length+')</a></div>';
  h += '<div class="kpis"><div class="kpi"><span>'+esc(t('mistakes'))+'</span>';
  ['m1','m2','m3'].forEach(function(k){ h += '<div class="small">'+esc(t(k))+': <b class="mono">'+mc[k]+'</b></div>'; });
  h += '</div><div class="kpi"><span>'+esc(t('traps'))+'</span>';
  Object.keys(tc).sort(function(a,b){return tc[b]-tc[a];}).forEach(function(k){ h += '<div class="small">'+esc((TRAPS[k][lang]||TRAPS[k].en).n)+': <b class="mono">'+tc[k]+'</b></div>'; });
  h += '</div></div>';
  [1,2,3,4].forEach(function(d){
    var dm = miss.filter(function(q){return q.d===d;}); if (!dm.length) return;
    h += '<h3 class="d'+d+'" style="color:var(--dc)">'+esc(L(domOf(d).name))+' ('+dm.length+')</h3>';
    dm.forEach(function(q){
      var r = S.a[q.id], T = q[lang]||q.en;
      h += '<details class="rv"><summary><span class="mk w">✗</span><span>'+strip(T.q)+' <span class="muted small">· '+esc(L(topicOf(q.t).name))+'</span></span></summary>'+qCard(q, fixedOrder(q), {done:true, picks:r.p||[], askWhy:true})+'</details>';
    });
  });
  app.innerHTML = h + pagerHTML('misses') + footHTML();
  app.querySelectorAll('details.rv').forEach(function(dt){ var id = dt.querySelector('.q').dataset.id; wireWhy(dt, QBY[id]); });
}

/* ---------- revise pages ---------- */
function vCheats(){
  var h = crumbs([[t('home'),'home'],[t('reviseH')]]) + '<h1>'+esc(t('cheats'))+'</h1><p class="lede">'+esc(t('cheatsP'))+'</p>';
  h += '<input id="cf" type="search" autocomplete="off" placeholder="'+esc(t('cheatsFilter'))+'" aria-label="'+esc(t('cheatsFilter'))+'" style="width:100%;max-width:460px;border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:9px;padding:10px 12px;font:inherit;margin:0 0 8px">';
  h += '<div id="cbody">';
  CHEATS.forEach(function(c){ h += '<section class="cs"><h2>'+(c.title[lang]||c.title.en)+'</h2>'+tableHTML('', (c[lang]&&c[lang].length)?c[lang]:c.en)+'</section>'; });
  h += '</div><p class="empty" id="cnone" hidden>'+esc(t('noMatch'))+'</p>' + pagerHTML('cheats') + footHTML();
  app.innerHTML = h;
  var cf = document.getElementById('cf');
  cf.addEventListener('input', function(){
    var v = cf.value.trim().toLowerCase(), any = false;
    app.querySelectorAll('section.cs').forEach(function(s){
      var vis = 0;
      s.querySelectorAll('tbody tr').forEach(function(tr){ var on = !v || tr.textContent.toLowerCase().indexOf(v)>-1; tr.style.display = on?'':'none'; if (on) vis++; });
      s.style.display = vis ? '' : 'none'; if (vis) any = true;
    });
    document.getElementById('cnone').hidden = any;
  });
}
function vNotesAll(){
  var h = crumbs([[t('home'),'home'],[t('reviseH')]]) + '<h1>'+esc(t('notesAll'))+'</h1><p class="lede">'+esc(t('notesAllP'))+'</p>';
  DOMS.forEach(function(D, di){
    var dn = di+1;
    h += '<div class="d'+dn+'"><h2 style="color:var(--dc)">'+esc(L(D.name))+'</h2>';
    TOPICS.filter(function(tp){ return tp.d===dn; }).forEach(function(tp){
      h += '<h3><a href="#'+tp.id+'">'+esc(L(tp.name))+'</a></h3>' + notesBody(tp, false);
    });
    h += '</div>';
  });
  app.innerHTML = h + pagerHTML('notes-all') + footHTML();
}
function vMethod(){ app.innerHTML = crumbs([[t('home'),'home'],[t('start')]]) + '<div class="method">'+L(DATA.method)+'</div>' + pagerHTML('method') + footHTML(); }

/* ---------- routing ---------- */
var LEGACY = {topics:'home', notes:'notes-all', exam:'mock', review:'misses', 'run/all':'run-all', 'run/missed':'run-missed'};
function curPage(){
  var h = (location.hash||'').slice(1);
  var m = /^(t\d\d)(-practice|-questions)?$/.exec(h); if (m) return m[1];
  if (/^run-d\d$/.test(h) || h==='run-missed') return 'run-all';
  if (/^d\d$/.test(h)) return 'none';
  return h || 'home';
}
function route(){
  stopTimer();
  var h = decodeURIComponent((location.hash||'').slice(1)), m, mapped = null;
  if (LEGACY[h]) mapped = LEGACY[h];
  else if ((m = /^notes\/(t\d\d)$/.exec(h))) mapped = m[1];
  else if ((m = /^run\/t:(t\d\d)$/.exec(h))) mapped = m[1]+'-practice';
  else if ((m = /^run\/(d\d)$/.exec(h))) mapped = 'run-'+m[1];
  if (mapped){ try { history.replaceState(null, '', '#'+mapped); } catch(e){} h = mapped; }
  H = app;
  document.body.classList.remove('nav-open'); document.getElementById('menu').setAttribute('aria-expanded','false');
  if ((m = /^(t\d\d)(?:-(practice|questions))?$/.exec(h)) && topicOf(m[1])) vTopic(m[1], m[2] || 'notes');
  else if ((m = /^d([1-4])$/.exec(h))) vDomain(+m[1]);
  else if (h==='method') vMethod();
  else if (h==='cheats') vCheats();
  else if (h==='notes-all') vNotesAll();
  else if (h==='mock') vMock();
  else if (h==='misses') vReview();
  else if (h==='run-all') vRunPage('all');
  else if (h==='run-missed') vRunPage('missed');
  else if ((m = /^run-(d[1-4])$/.exec(h))) vRunPage(m[1]);
  else vHome();
  markSide();
}
function applyLang(){
  document.documentElement.lang = lang;
  document.querySelectorAll('[data-ui]').forEach(function(el){ el.textContent = t(el.dataset.ui); });
  document.title = t('title');
  document.querySelectorAll('.seg [data-l]').forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.l===lang)); });
  buildSide(); updateMeta();
}
document.querySelectorAll('.seg [data-l]').forEach(function(b){ b.addEventListener('click', function(){
  if (lang===b.dataset.l) return; lang = b.dataset.l; try{ localStorage.setItem(LKEY, lang); }catch(e){} applyLang(); route();
}); });
(function(){
  var th = null; try { th = localStorage.getItem(TKEY); } catch(e){}
  if (th) document.documentElement.setAttribute('data-theme', th);
  var btn = document.getElementById('theme');
  function dark(){ var a = document.documentElement.getAttribute('data-theme'); if (a) return a==='dark'; return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches); }
  btn.setAttribute('aria-pressed', String(dark()));
  btn.addEventListener('click', function(){ var nx = dark() ? 'light' : 'dark'; document.documentElement.setAttribute('data-theme', nx); try{ localStorage.setItem(TKEY, nx); }catch(e){} btn.setAttribute('aria-pressed', String(nx==='dark')); });
})();
document.getElementById('menu').addEventListener('click', function(){ var o = document.body.classList.toggle('nav-open'); this.setAttribute('aria-expanded', String(o)); });
document.getElementById('scrim').addEventListener('click', function(){ document.body.classList.remove('nav-open'); });
window.addEventListener('hashchange', function(){ route(); window.scrollTo(0, 0); });
document.addEventListener('keydown', function(e){
  if (e.target.matches('input,textarea') || e.metaKey || e.ctrlKey || e.altKey || document.querySelector('.askov')) return;
  var opts = app.querySelectorAll('.q:not(.done) .opt');
  if (/^[1-5a-e]$/i.test(e.key) && opts.length){ var i = isNaN(+e.key) ? e.key.toLowerCase().charCodeAt(0)-97 : +e.key-1; if (opts[i]) { opts[i].click(); e.preventDefault(); } }
  else if (e.key==='Enter'){ var b = document.getElementById('chk') || document.getElementById('nxt'); if (b && !b.disabled && document.activeElement && !document.activeElement.matches('a,summary,button')){ b.click(); e.preventDefault(); } }
});
applyLang(); route();
})();
