/* English / Telugu toggle for JS-rendered pages.
   Every rendered text block (outermost h1-h4, p, li, td, summary, button… with no controls inside,
   plus loose text nodes) is keyed by a hash of its English HTML. Telugu comes from #te-data.
   A MutationObserver translates whatever the app renders later. */
(function(){
  var CFG=window.TE_CFG||{};
  var TE={}; try{TE=JSON.parse(document.getElementById('te-data').textContent);}catch(e){}
  var RX=(CFG.rx||[]).map(function(r){return [new RegExp(r[0]),r[1]];});
  var KEY=CFG.key||'sql-lang', lang='en';
  try{lang=localStorage.getItem(KEY)||'en';}catch(e){}
  var SEL='h1,h2,h3,h4,h5,p,li,td,th,summary,dt,dd,figcaption,label,button,option,b,strong,small,em,i,caption,legend'+(CFG.extra?','+CFG.extra:'');
  var SKIP={PRE:1,CODE:1,SCRIPT:1,STYLE:1,TEXTAREA:1,TEMPLATE:1,svg:1,SVG:1,INPUT:1,KBD:1,NOSCRIPT:1};
  var NOT=CFG.not||'', SKS=CFG.skip||'';
  var CTRL='button,input,select,textarea,pre,figure.anim,.ex,[data-te-ctrl]';
  function norm(s){return s.replace(/\s+/g,' ').trim();}
  function hash(str){var h1=0xdeadbeef,h2=0x41c6ce57;for(var i=0,ch;i<str.length;i++){ch=str.charCodeAt(i);h1=Math.imul(h1^ch,2654435761);h2=Math.imul(h2^ch,1597334677);}
    h1=Math.imul(h1^(h1>>>16),2246822507)^Math.imul(h2^(h2>>>13),3266489909);h2=Math.imul(h2^(h2>>>16),2246822507)^Math.imul(h1^(h1>>>13),3266489909);
    return (4294967296*(2097151&h2)+(h1>>>0)).toString(36);}
  function hasWords(s){return /[A-Za-z]{2,}/.test(s);}
  var units=[];            // live list is not kept; we walk on demand
  function walk(el,fn){
    if(!el||el.nodeType!==1||SKIP[el.tagName]||el.hasAttribute('data-te-skip')||(SKS&&el.matches(SKS))) return;
    if(el.matches(SEL)&&!(NOT&&el.matches(NOT))&&(el.tagName==='BUTTON'?!el.querySelector('input,select,textarea'):!el.querySelector(CTRL))){fn(el,'e');return;}
    for(var n=el.firstChild;n;n=n.nextSibling){
      if(n.nodeType===1) walk(n,fn);
      else if(n.nodeType===3&&hasWords(n.nodeValue)) fn(n,'t');
    }
  }
  var origE=new WeakMap(), setE=new WeakMap(), origT=new WeakMap();
  function rxTr(s){for(var i=0;i<RX.length;i++){if(RX[i][0].test(s)) return s.replace(RX[i][0],RX[i][1]);}return null;}
  function one(n,kind){
    if(kind==='e'){
      var cur=n.innerHTML;
      if(setE.get(n)!==cur){origE.set(n,cur);}            // app wrote new English content
      var en=origE.get(n), k=hash(norm(en)), te=TE[k];
      if(te==null&&!/</.test(en)) te=rxTr(norm(en));
      var want=(lang==='te'&&te!=null)?te:en;
      if(n.innerHTML!==want){n.innerHTML=want;}
      setE.set(n,n.innerHTML);
      if(lang==='te'&&te!=null) n.setAttribute('data-te','1'); else n.removeAttribute('data-te');
    }else{
      var v=n.nodeValue, o=origT.get(n);
      if(!o||(o.set!==v)){o={en:v,set:v};origT.set(n,o);}
      var t=norm(o.en), te2=TE['t'+hash(t)]; if(te2==null) te2=rxTr(t);
      var w=(lang==='te'&&te2!=null)?o.en.replace(t,te2):o.en;
      if(v!==w) n.nodeValue=w; o.set=w;
    }
  }
  function apply(root){walk(root||document.body,one);}
  /* scanner used by the build tooling */
  window.__teScan=function(){var out=[];walk(document.body,function(n,kind){
    if(kind==='e'){var en=origE.get(n)||n.innerHTML;if(!hasWords(en.replace(/<[^>]+>/g,' '))) return;out.push({k:hash(norm(en)),en:norm(en)});}
    else{var o=origT.get(n);var t=norm(o?o.en:n.nodeValue);out.push({k:'t'+hash(t),en:t});}});return out;};
  var pending=false;
  var mo=new MutationObserver(function(){ if(pending) return; pending=true; (window.requestAnimationFrame||setTimeout)(function(){pending=false; mo.disconnect(); apply(); observe();}); });
  function observe(){mo.observe(document.body,{childList:true,subtree:true,characterData:true});}
  /* switch */
  var sw=document.createElement('div'); sw.className='lang-sw'; sw.setAttribute('role','group'); sw.setAttribute('aria-label','Language'); sw.setAttribute('data-te-skip','');
  sw.innerHTML='<button type="button" data-l="en">English</button><button type="button" data-l="te">తెలుగు</button>';
  function mark(){sw.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.l===lang));});
    document.documentElement.lang=lang==='te'?'te':'en';}
  sw.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||b.dataset.l===lang)return;lang=b.dataset.l;try{localStorage.setItem(KEY,lang);}catch(x){}
    mo.disconnect();mark();apply();observe(); if(window.TE_onSwitch) window.TE_onSwitch(lang);});
  window.TE_lang=function(){return lang;};
  function start(){document.body.appendChild(sw);mark();apply();observe();}
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',start); else start();
})();
