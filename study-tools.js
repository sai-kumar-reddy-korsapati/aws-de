/* Shared by every guide: Home, Search inside lessons, Text size and "continue where you left off".
   Usage, just before </body>:  <script defer src="../study-tools.js"></script>
   data-index  = lessons are drawn by script, so read search-index.json (made by tools/build_search_index.py)
   data-scroll = the guide is one long page, so remember the scroll position instead of a lesson */
(function(){
  'use strict';
  var me=document.currentScript,INDEX=me.hasAttribute('data-index'),SCROLL=me.hasAttribute('data-scroll');
  var guide=location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop()||'guide';
  var get=function(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v;}catch(e){return d;}};
  var set=function(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}};
  var calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  var clean=function(s){return (s||'').replace(/\s+/g,' ').trim();};
  var visible=function(e){var r=e.getBoundingClientRect();return r.width>0&&r.height>0;};
  var mainEl=function(){return document.querySelector('main')||document.querySelector('.wrap')||document.body;};

  function texts(root){ // readable text nodes only
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
      var p=n.parentNode&&n.parentNode.nodeName;return p==='SCRIPT'||p==='STYLE'||!n.data.trim()?2:1;}}),out=[],n;
    while((n=w.nextNode()))out.push(n);return out;
  }
  function lessonIds(){
    var seen={},ids=[];
    [].forEach.call(document.querySelectorAll('aside a[href^="#"],nav a[href^="#"]'),function(a){
      var h=decodeURIComponent(a.getAttribute('href').slice(1));if(h&&!seen[h]){seen[h]=a;ids.push(h);}});
    return {ids:ids,link:seen};
  }
  function heading(){
    var m=mainEl(),hs=[].filter.call(m.querySelectorAll('h1'),visible);
    if(!hs.length)hs=[].filter.call(m.querySelectorAll('h2'),visible);
    return hs.length?clean(hs[0].textContent):'';
  }

  /* ---------- the button bar ---------- */
  var home=document.querySelector('a[href="../"][aria-label="All courses"]')||document.querySelector('body>a[href="../"]');
  var left=home&&home.getBoundingClientRect().left<innerWidth/2,z=(home&&+getComputedStyle(home).zIndex)||55;
  var host=document.createElement('div');host.id='study-tools';
  var root=host.attachShadow({mode:'open'});
  root.innerHTML='<style>'+
   ':host{all:initial}*{box-sizing:border-box}[hidden]{display:none!important}'+
   '.bar{position:fixed;z-index:'+z+';'+(left?'left:max(14px,env(safe-area-inset-left,0px))':'right:max(14px,env(safe-area-inset-right,0px))')+';bottom:calc(14px + env(safe-area-inset-bottom,0px));display:flex;background:#0a7560;border-radius:22px;box-shadow:0 2px 10px rgba(0,0,0,.28);font:700 13px system-ui,sans-serif}'+
   '.bar>*{all:unset;box-sizing:border-box;color:#fff;cursor:pointer;min-height:44px;min-width:42px;padding:0 11px;display:flex;align-items:center;justify-content:center;gap:5px;font:700 13px system-ui,sans-serif;white-space:nowrap}'+
   '.bar>*+*{border-left:1px solid #ffffff40}.bar>:focus-visible{outline:3px solid #ffd166;outline-offset:-3px;border-radius:22px}'+
   '.bar svg{width:17px;height:17px;fill:none;stroke:#fff;stroke-width:2.4;stroke-linecap:round}.n{display:none}'+
   '@media(max-width:520px){.w{display:none}.n{display:inline}.bar>*{padding:0 9px;min-width:40px}}'+
   '.back{position:fixed;z-index:'+z+';left:max(14px,env(safe-area-inset-left,0px));right:max(14px,env(safe-area-inset-right,0px));bottom:calc(70px + env(safe-area-inset-bottom,0px));max-width:440px;margin-'+(left?'right':'left')+':auto;background:var(--b);color:var(--i);border:2px solid #0a7560;border-radius:14px;padding:12px 14px;box-shadow:0 6px 24px rgba(0,0,0,.25);font:15px/1.4 system-ui,"Noto Sans Telugu",sans-serif}'+
   '.back p{margin:0 0 10px}.back div{display:flex;gap:8px}button.p,button.s{font:600 15px system-ui,sans-serif;min-height:44px;border-radius:10px;padding:0 16px;cursor:pointer;border:1.5px solid #0a7560;background:#0a7560;color:#fff}button.s{background:none;color:inherit;border-color:#8a9b95}'+
   'dialog{border:0;padding:0;margin:0 auto;top:max(12px,env(safe-area-inset-top,0px));width:min(680px,calc(100vw - 20px));max-height:calc(100dvh - 24px);border-radius:16px;background:var(--b);color:var(--i);font:16px/1.45 system-ui,"Noto Sans Telugu",sans-serif;box-shadow:0 12px 50px rgba(0,0,0,.4)}dialog[open]{display:flex;flex-direction:column}dialog::backdrop{background:rgba(0,0,0,.5)}'+
   '.top{display:flex;gap:8px;padding:12px}.top input{flex:1;min-width:0;font:16px system-ui,sans-serif;min-height:46px;padding:0 14px;border-radius:10px;border:1.5px solid #8a9b95;background:transparent;color:inherit}.top input:focus{outline:3px solid #0a7560;border-color:transparent}'+
   '.st{margin:0;padding:0 16px 10px;font-size:14px;opacity:.8}ul{list-style:none;margin:0;padding:0 8px 10px;overflow-y:auto;overscroll-behavior:contain}'+
   'li a{display:block;padding:11px 10px;border-radius:10px;text-decoration:none;color:inherit;border-top:1px solid #8a9b9540}li a:hover,li a:focus-visible{background:#0a756022;outline:none}li b{display:block}li span{font-size:14px;opacity:.85;overflow-wrap:anywhere}mark{background:#ffd166;color:#1a1a1a;border-radius:3px;padding:0 1px}'+
   '</style><div class="back" role="region" aria-label="Continue where you left off" hidden><p>You were on <b></b></p><div><button class="p" type="button">Continue</button><button class="s" type="button">Not now</button></div></div>'+
   '<nav class="bar" aria-label="Study tools"><a href="../" aria-label="Home: all courses">⌂ <span class="w">All courses</span><span class="n">Home</span></a>'+
   '<button type="button" id="find" aria-label="Search inside this guide"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg><span class="w">Search</span></button><button type="button" id="size"></button></nav>'+
   '<dialog aria-label="Search inside this guide"><div class="top"><input type="search" placeholder="Search all lessons" aria-label="Search all lessons" autocomplete="off" enterkeyhint="search"><button class="s" type="button">Close</button></div><p class="st" aria-live="polite"></p><ul></ul></dialog>';
  document.body.appendChild(host);if(home)home.style.display='none';
  var $=function(q){return root.querySelector(q);};
  function paint(){ // take the guide's own light or dark colours
    var c=getComputedStyle(document.body),b=c.backgroundColor;if(/, 0\)$|transparent/.test(b))b=getComputedStyle(document.documentElement).backgroundColor;
    if(/, 0\)$|transparent/.test(b))b='#fff';host.style.setProperty('--b',b);host.style.setProperty('--i',c.color);
  }

  /* ---------- text size, shared by all guides ---------- */
  var sizes=[1,1.12,1.25],names=['normal','large','extra large'],at=get('awsde-size',0)%3;
  function size(){mainEl().style.zoom=at?sizes[at]:'';mainEl().style.overflowWrap=at?'anywhere':'';$('#size').textContent=['A','A+','A++'][at];$('#size').setAttribute('aria-label','Text size: '+names[at]+'. Tap to change');}
  $('#size').onclick=function(){at=(at+1)%3;set('awsde-size',at);size();};size();

  /* ---------- continue where you left off ---------- */
  var KEY='awsde-last:'+guide,back=$('.back'),hide=function(){back.hidden=true;};
  function offer(title,go){paint();$('.back b').textContent=title;back.hidden=false;
    $('.back .p').onclick=function(){hide();go();};$('.back .s').onclick=hide;}
  var last=get(KEY,null);
  if(SCROLL){
    if(!location.hash&&last&&last.y>innerHeight)offer(last.t||'this page',function(){window.scrollTo({top:last.y*document.documentElement.scrollHeight/last.h,behavior:calm?'auto':'smooth'});});
    var wait;addEventListener('scroll',function(){clearTimeout(wait);wait=setTimeout(function(){
      if(!back.hidden){if(scrollY>innerHeight*2)hide();else return;}
      var t='';[].forEach.call(mainEl().querySelectorAll('h2,h3'),function(h){if(h.getBoundingClientRect().top<innerHeight*.4&&visible(h))t=clean(h.textContent);});
      if(scrollY>innerHeight)set(KEY,{y:scrollY,h:document.documentElement.scrollHeight,t:t.slice(0,90)});},400);},{passive:true});
  }else{
    var save=function(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;hide();
      setTimeout(function(){var L=lessonIds(),k=L.link[h]?h:h.replace(/-(practice|questions)$/,'');if(!L.link[k]||decodeURIComponent(location.hash.slice(1))!==h)return;
        if(h===L.ids[0]){try{localStorage.removeItem(KEY);}catch(e){}return;}
        set(KEY,{hash:h,t:(heading()||clean(L.link[k].textContent)).slice(0,90)});},350);};
    addEventListener('hashchange',save);
    if(location.hash)save();
    else if(last&&last.hash)offer(last.t,function(){location.hash=last.hash;});
  }

  /* ---------- search inside every lesson ---------- */
  var data=null,box=$('dialog'),inp=$('dialog input'),list=$('ul'),st=$('.st');
  function load(){
    if(data)return data;
    if(INDEX)data=fetch('search-index.json').then(function(r){if(!r.ok)throw 0;return r.json();}).catch(function(){data=null;throw 0;});
    else{
      var L=lessonIds(),m=mainEl(),rows=[];
      if(SCROLL&&!L.ids.length){[].forEach.call(m.querySelectorAll('h2,h3'),function(h,i){
        var t=h.textContent,n=h.nextElementSibling;while(n&&!/^H[23]$/.test(n.nodeName)&&!n.querySelector('h2,h3')){t+=' '+texts(n).map(function(x){return x.data;}).join(' ');n=n.nextElementSibling;}
        if(!n&&h.parentNode!==m&&h.parentNode.querySelectorAll('h2,h3').length===1)t=texts(h.parentNode).map(function(x){return x.data;}).join(' ');
        rows.push({el:h,t:clean(h.textContent),x:clean(t)});});}
      else L.ids.forEach(function(h){var e=document.getElementById(h);if(!e)return;
        var hd=e.querySelector('h1,h2');rows.push({h:h,t:clean(hd?hd.textContent:L.link[h].textContent),x:clean(texts(e).map(function(x){return x.data;}).join(' '))});});
      data=Promise.resolve(rows);
    }
    return data;
  }
  function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function hl(s,ws){var re=new RegExp('('+ws.map(function(w){return w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}).sort(function(a,b){return b.length-a.length;}).join('|')+')','gi');
    return s.split(re).map(function(p,i){return i%2?'<mark>'+esc(p)+'</mark>':esc(p);}).join('');}
  var turn=0;
  function run(){
    var q=clean(inp.value).toLowerCase(),ws=q.split(' ').filter(Boolean),my=++turn;list.innerHTML='';
    if(q.length<2){st.textContent='Type at least 2 letters. This looks inside every lesson, not only the titles.';return;}
    st.textContent='Searching…';
    load().then(function(rows){if(my!==turn)return;
      var hits=[];rows.forEach(function(r){if(!r.lx)r.x=r.x.replace(/❮ Previous|Next ❯/g,'').replace(/\s+/g,' ').trim();r.lt=r.lt||r.t.toLowerCase();r.lx=r.lx||r.x.toLowerCase();
        if(!ws.every(function(w){return r.lx.indexOf(w)>-1||r.lt.indexOf(w)>-1;}))return;
        var p=r.lx.indexOf(q),n=0,i=-1;while(n<30&&(i=r.lx.indexOf(ws[0],i+1))>-1)n++;
        hits.push({r:r,p:p>-1?p:r.lx.indexOf(ws[0]),s:(ws.every(function(w){return r.lt.indexOf(w)>-1;})?1000:0)+(p>-1?100:0)+n});});
      hits.sort(function(a,b){return b.s-a.s;});
      st.textContent=hits.length?hits.length+(hits.length>1?' lessons match':' lesson matches')+(hits.length>40?', showing the best 40':''):'Nothing found. Try a shorter or different word.';
      hits.slice(0,40).forEach(function(h){var li=document.createElement('li'),a=document.createElement('a'),s=Math.max(0,h.p-45);
        a.href=h.r.h?'#'+h.r.h:'#';a.innerHTML='<b>'+hl(h.r.t,ws)+'</b><span>'+(s?'…':'')+hl(h.r.x.slice(s,h.p+95),ws)+'…</span>';
        a.onclick=function(e){e.preventDefault();box.close();hide();
          if(h.r.el)h.r.el.scrollIntoView({behavior:calm?'auto':'smooth'});
          else{location.hash=h.r.h;setTimeout(function(){jump(q,ws,h.r.h);},450);}};
        li.appendChild(a);list.appendChild(li);});
    }).catch(function(){if(my===turn)st.textContent='Search could not load. Check your connection and try again.';});
  }
  function jump(q,ws,id){ // scroll to the first place the word is on the lesson
    var m=mainEl(),e=document.getElementById(id);if(e&&m.contains(e)&&e.textContent.length>300)m=e;
    var ns=texts(m),find=function(w,tabs){for(var i=0;i<ns.length;i++){var k=ns[i].data.toLowerCase().indexOf(w);if(k<0)continue;
      var d=ns[i].parentElement;while(d&&d!==m){if(d.nodeName==='DETAILS'&&!d.open)d.open=true;
        if(tabs&&d.hidden&&d.classList.contains('lpane')){var tb=document.querySelector('[aria-controls="'+d.id+'"]');if(tb)tb.click();}d=d.parentElement;}
      if(!visible(ns[i].parentElement))continue;var r=document.createRange();r.setStart(ns[i],k);r.setEnd(ns[i],k+w.length);return r;}return null;};
    var r=find(q)||find(q,1)||find(ws[0])||find(ws[0],1);if(!r)return;
    r.startContainer.parentElement.scrollIntoView({block:'center',behavior:calm?'auto':'smooth'});
    if(window.Highlight&&CSS.highlights){CSS.highlights.set('study-hit',new Highlight(r));setTimeout(function(){CSS.highlights.delete('study-hit');},6000);}
  }
  var sh=document.createElement('style');sh.textContent='::highlight(study-hit){background:#ffd166;color:#1a1a1a}';document.head.appendChild(sh);
  $('#find').onclick=function(){paint();box.showModal();inp.select();run();};
  $('.top .s').onclick=function(){box.close();};
  box.onclick=function(e){if(e.target===box)box.close();};
  var tm;inp.oninput=function(){clearTimeout(tm);tm=setTimeout(run,120);};
  inp.onkeydown=function(e){if(e.key==='Enter'){clearTimeout(tm);run();setTimeout(function(){var a=$('li a');a&&a.click();},60);}};
  // typing in the box must not trigger a guide's own keyboard shortcuts
  ['keydown','keyup','keypress'].forEach(function(t){box.addEventListener(t,function(e){if(e.key!=='Escape')e.stopPropagation();});});
})();
