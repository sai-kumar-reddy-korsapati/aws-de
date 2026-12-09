(()=>{
 PAGES.push({mod:"exam",id:"drill-w12",title:"Timed drill: 20 mixed questions",ready:true,noDone:true,practice:true,drill:20,quiz:[],
  body:`<p class="lead">20 questions picked at random from every practice bank on this site, with a 40-minute clock: the real exam's pace of 2 minutes per question.</p>
<p>Every visit draws a new set. The clock is a guide; if it runs out you can still finish. At the end you get your score per domain. Aim for 80% or more within the time before moving on.</p>
<div class="drillbar"><span>Time left</span><b id="drillTime">40:00</b><button type="button" class="ab" id="reshuffleTop">New set of questions</button></div>`});
 PAGES.push({mod:"exam",id:"mock",title:"Full mock exam: 65 questions",ready:true,noDone:true,practice:true,drill:65,mock:true,quiz:[],
  body:`<p class="lead">A full-length practice exam: 65 questions in 130 minutes, weighted like the real DEA-C01.</p>
<p>Questions are drawn from every practice bank: about 22 on ingestion and transformation, 17 on data store management, 14 on operations and support and 12 on security and governance. Every attempt is a new mix.</p>
<ul><li>Sit it in one go, without notes, the way you will on exam day.</li><li>Answer every question; the real exam has no penalty for wrong answers.</li><li>This page has no flag button, so decide on each question and move on (on the real exam you can flag questions to revisit), then review all explanations at the end.</li><li>The real exam reports a scaled score where 720 out of 1000 passes. A raw percentage doesn't convert exactly, so treat <b>75% or more here</b>, consistently, as your signal that you're ready to book.</li></ul>
<div class="drillbar"><span>Time left</span><b id="drillTime">130:00</b><button type="button" class="ab" id="reshuffleTop">Start a new mock</button></div>`});
})();
