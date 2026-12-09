/* ---------- English / Telugu toggle ---------- */
let LANG="en";try{LANG=localStorage.getItem("dea-lang")==="te"?"te":"en";}catch(e){}
const TE=(()=>{try{return JSON.parse(document.getElementById("te-data").textContent);}catch(e){return {};}})();
const TEQ=(()=>{try{return JSON.parse(document.getElementById("teq-data").textContent);}catch(e){return {};}})();
function hk(s){s=String(s).replace(/\s+/g," ").trim();let h1=0xdeadbeef,h2=0x41c6ce57;for(let i=0;i<s.length;i++){const c=s.charCodeAt(i);h1=Math.imul(h1^c,2654435761);h2=Math.imul(h2^c,1597334677);}
  h1=Math.imul(h1^(h1>>>16),2246822507)^Math.imul(h2^(h2>>>13),3266489909);h2=Math.imul(h2^(h2>>>16),2246822507)^Math.imul(h1^(h1>>>13),3266489909);
  return (4294967296*(2097151&h2)+(h1>>>0)).toString(36);}
const I18N_SEL="h1,h2,h3,h4,p,li,td,th,figcaption,summary,dt,dd,.att,.box > b.l,.learn > b.l,.anat-cap";
function i18nBlocks(root){
  const out=[];root.querySelectorAll(I18N_SEL).forEach(el=>{
    if(el.closest("section.quiz,svg,pre,.foot,.cards,.actl,.drillbar,.crumb,.anat"))return;
    if(el.querySelector(I18N_SEL))return;
    if(!el.textContent.trim())return;
    out.push(el);});
  return out;}
function i18nPage(root){
  const old=root.querySelector(".te-banner");if(old)old.remove();
  if(LANG!=="te")return;
  let tot=0,hit=0;
  i18nBlocks(root).forEach(el=>{const k=hk(el.innerHTML);el.dataset.i18n=k;const big=el.textContent.trim().split(/\s+/).length>=4;
    if(big)tot++;if(TE[k]){el.innerHTML=TE[k];if(big)hit++;}});
  if(tot&&hit<tot*0.6){const b=document.createElement("div");b.className="te-banner";
    b.textContent="ఈ పేజీ తెలుగు version ఇంకా పూర్తిగా సిద్ధం కాలేదు. మిగిలిన భాగాన్ని ప్రస్తుతానికి English లో చూపిస్తున్నాం.";
    const h=root.querySelector("h1");if(h)h.after(b);else root.prepend(b);}
}
function tq(q){if(LANG!=="te")return q;const t=TEQ[hk(q.q)];if(!t)return q;
  return {...q,q:t.q||q.q,o:(t.o&&t.o.length===q.o.length)?t.o:q.o,e:t.e||q.e,w:q.w?((t.w&&t.w.length===q.w.length)?t.w:q.w):undefined};}
function teText(s){return LANG==="te"&&TE[hk(s)]?TE[hk(s)]:s;}
function setLang(l){LANG=l;try{localStorage.setItem("dea-lang",l);}catch(e){}document.documentElement.lang=l==="te"?"te":"en";
  document.querySelectorAll(".lang-sw button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.l===LANG)));render();}

/* ---------- interview question pages ---------- */
const LVL={b:"Basic",i:"Intermediate",s:"Senior"};
function addInterview(mod,id,title,topic,items,beforeId){
  const body=`<p class="lead">${items.length} interview questions on ${topic}, with model answers.</p>
<p>These are the questions data engineering interviewers commonly ask about these services, from basic to senior level. Try to answer each one out loud first, then open the model answer. Each answer ends with what interviewers listen for, which is usually the trade-off or the real-world detail, not the definition.</p>
<div class="iqbar"><button type="button" class="ab" data-iq="open">Open all answers</button><button type="button" class="ab" data-iq="close">Close all</button><span class="iqkey"><span class="lvl lvl-b">Basic</span><span class="lvl lvl-i">Intermediate</span><span class="lvl lvl-s">Senior</span></span></div>`+
  items.map(x=>`<details class="iq"><summary><span class="lvl lvl-${x.l}">${LVL[x.l]}</span> ${x.q}</summary><div class="ans">${x.a}${x.f?`<p class="lf"><b>Interviewers listen for:</b> ${x.f}</p>`:""}</div></details>`).join("");
  const page={mod,id,title,body,quiz:[],ready:true,interview:true};
  let idx;if(beforeId)idx=PAGES.findIndex(p=>p.id===beforeId);else{idx=-1;PAGES.forEach((p,i)=>{if(p.mod===mod)idx=i;});idx++;}
  PAGES.splice(idx,0,page);
}
function wireInterview(){page.querySelectorAll("[data-iq]").forEach(b=>b.onclick=()=>page.querySelectorAll("details.iq").forEach(d=>d.open=b.dataset.iq==="open"));}

/* ---------- full mock exam: 65 questions weighted like the real exam ---------- */
function mockPick(pool){const want={1:22,2:17,3:14,4:12};let out=[];
  [1,2,3,4].forEach(d=>{out=out.concat(shuffleQuiz(pool.filter(q=>q.d===d),want[d]));});
  return shuffleArr(out);}
/* stable option order for lesson quizzes: shuffled once per question, same on every visit */
function stableOpt(q,key){let h=parseInt(hk(key),36)||1;const rnd=()=>{h=(h*1103515245+12345)%2147483648;return h/2147483648;};
  const perm=q.o.map((_,k)=>k);for(let i=perm.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[perm[i],perm[j]]=[perm[j],perm[i]];}
  return {...q,o:perm.map(k=>q.o[k]),w:q.w?perm.map(k=>q.w[k]):undefined,a:q.a.map(k=>perm.indexOf(k)).sort((x,y)=>x-y)};}
