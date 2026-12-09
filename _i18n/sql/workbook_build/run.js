// Runs every query against PostgreSQL 16 (PGlite) and writes data.json with real outputs.
const fs=require('fs');
const {PGlite}=require('@electric-sql/pglite');
const L=require('./lib');
for(const f of ['q1','q2','q3','concepts']) if(fs.existsSync(__dirname+'/'+f+'.js')) require('./'+f);
const SEED=fs.readFileSync(__dirname+'/seed.sql','utf8');
function fmt(v){
  if(v===null||v===undefined) return null;
  if(v instanceof Date){const iso=v.toISOString();return iso.slice(11,19)==='00:00:00'&&iso.slice(20,23)==='000'?iso.slice(0,10):iso.slice(0,19).replace('T',' ');}
  if(Array.isArray(v)) return '{'+v.map(x=>x===null?'NULL':typeof x==='object'?JSON.stringify(x):String(x)).join(',')+'}';
  if(typeof v==='object') return JSON.stringify(v);
  if(typeof v==='boolean') return v?'true':'false';
  return v;
}
(async()=>{
  const db=await PGlite.create();
  await db.exec(SEED);
  let errs=0, n=0;
  async function run(sql){
    await db.exec('BEGIN');
    try{
      const res=await db.exec(sql,{rowMode:'array'});
      const sets=res.filter(r=>r.fields&&r.fields.length);
      const last=sets[sets.length-1];
      if(!last) return {cols:[],rows:[],note:'(no rows returned)'};
      return {cols:last.fields.map(f=>f.name),rows:last.rows.map(r=>r.map(fmt))};
    } finally { await db.exec('ROLLBACK'); }
  }
  const only=process.argv[2];
  for(const q of L.QUESTIONS){
    if(only && !q.id.startsWith(only)) continue;
    for(const arr of [q.steps,q.alts||[]]) for(const s of arr){
      n++;
      try{ s.out=await run(s[1]); }
      catch(e){ errs++; console.log('ERR',q.id,'|',s[0],'|',e.message); }
    }
  }
  console.log('questions',L.QUESTIONS.length,'queries',n,'errors',errs,'concepts',L.CONCEPTS.length,'patterns',L.PATTERNS.length);
  const seedTables=(await db.query("select table_name, string_agg(column_name||' '||data_type, ', ' order by ordinal_position) cols from information_schema.columns where table_schema='public' group by table_name order by table_name")).rows;
  const preview={};
  for(const t of seedTables){ const r=await run('SELECT * FROM '+t.table_name); preview[t.table_name]=r; }
  fs.writeFileSync(__dirname+'/data.json',JSON.stringify({patterns:L.PATTERNS,questions:L.QUESTIONS.map(q=>Object.assign({},q,{steps:q.steps.map(s=>({label:s[0],sql:s[1],note:s[2],out:s.out})),alts:(q.alts||[]).map(s=>({label:s[0],sql:s[1],note:s[2],out:s.out}))})),concepts:L.CONCEPTS,tables:preview,schema:seedTables}));
  if(process.argv.includes('--show')){
    for(const q of L.QUESTIONS){ if(only && !q.id.startsWith(only)) continue;
      console.log('\n=== '+q.id+' — '+q.t);
      for(const s of q.steps.concat(q.alts||[])){ if(!s.out) continue; console.log('-- '+s[0]); console.log(s.out.cols.join(' | ')); for(const r of s.out.rows.slice(0,14)) console.log(r.map(v=>v===null?'NULL':v).join(' | ')); if(s.out.rows.length>14) console.log('…',s.out.rows.length,'rows'); }
    }
  }
})();
