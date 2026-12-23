/* ===== GitSim: a small in-page Git model. Simplification: merges compare whole files, not lines. ===== */
function GitSim(){
  const S = {
    init:false, commits:{}, order:[], branches:{}, tracking:{}, server:{}, serverTags:{}, tags:{}, known:new Set(),
    head:{b:"main"}, index:{}, work:{}, stash:[], reflog:[], op:null, lanes:{main:0}, orig:null, remote:false, seen:{}, n:0, ignore:[]
  };
  const has = (o,k) => Object.prototype.hasOwnProperty.call(o,k);
  const cp = o => Object.assign({}, o);
  const err = m => { const e = new Error(m); e.git = true; throw e; };
  function hash(s){
    let a = 2166136261, b = 5381;
    for (let i=0;i<s.length;i++){ a ^= s.charCodeAt(i); a = Math.imul(a,16777619)>>>0; b = (Math.imul(b,33) ^ s.charCodeAt(i))>>>0; }
    return ((a>>>0).toString(16).padStart(8,"0") + (b>>>0).toString(16).padStart(8,"0")).slice(1,8);
  }
  const headId = () => S.head.b !== undefined ? (S.branches[S.head.b] || null) : S.head.c;
  const treeOf = id => id ? S.commits[id].tree : {};
  const headName = () => S.head.b !== undefined ? S.head.b : "HEAD detached at " + S.head.c;
  function lane(){
    if (S.head.b !== undefined) {
      if (!has(S.lanes,S.head.b)) S.lanes[S.head.b] = Math.max(-1,...Object.values(S.lanes)) + 1;
      return S.lanes[S.head.b];
    }
    if (!has(S.lanes,"(detached)")) S.lanes["(detached)"] = Math.max(-1,...Object.values(S.lanes)) + 1;
    return S.lanes["(detached)"];
  }
  function mk(msg, parents, tree, ln, copyOf){
    const id = hash(msg + parents.join() + JSON.stringify(Object.entries(tree).sort()) + (++S.n));
    S.commits[id] = {id, msg, parents, tree:cp(tree), lane: ln, copyOf: copyOf || null};
    S.order.push(id); return id;
  }
  function move(id, why){
    if (S.head.b !== undefined) S.branches[S.head.b] = id; else S.head = {c:id};
    S.reflog.unshift({id, why}); S.known.add(id);
  }
  function anc(id){
    const out = new Set(), q = [id];
    while (q.length) { const x = q.pop(); if (!x || out.has(x)) continue; out.add(x); q.push(...S.commits[x].parents); }
    return out;
  }
  const isAnc = (a,b) => !a || anc(b).has(a);
  function base(a,b){
    const A = anc(a); const common = [...anc(b)].filter(x => A.has(x));
    return common.filter(x => !common.some(y => y !== x && anc(y).has(x)))[0] || null;
  }
  function resolve(ref){
    if (ref === undefined) err("fatal: missing revision");
    let m = ref.match(/^(.+?)((?:~\d*|\^\d*)*)$/), name = m[1], suf = m[2] || "", id = null, r;
    if ((r = name.match(/^(?:HEAD)?@\{(\d+)\}$/))) { const e = S.reflog[+r[1]]; if (!e) err("fatal: log for 'HEAD' only has " + S.reflog.length + " entries"); id = e.id; }
    else if (name === "HEAD" || name === "@") id = headId();
    else if (name === "ORIG_HEAD") id = S.orig;
    else if (has(S.branches,name)) id = S.branches[name];
    else if (has(S.tracking,name)) id = S.tracking[name];
    else if (has(S.tags,name)) id = S.tags[name];
    else if (name.length >= 4) id = S.order.find(x => x.startsWith(name) && S.known.has(x)) || null;
    if (!id) err("fatal: ambiguous argument '" + ref + "': unknown revision or path not in the working tree.");
    (suf.match(/~\d*|\^\d*/g) || []).forEach(t => {
      const n = t.length > 1 ? +t.slice(1) : 1;
      if (t[0] === "~") for (let i=0;i<n;i++) id = id && S.commits[id].parents[0];
      else id = id && S.commits[id].parents[n-1];
      if (!id) err("fatal: ambiguous argument '" + ref + "': unknown revision (you went past the first commit)");
    });
    return id;
  }
  const ignored = f => S.ignore.length && S.ignore.some(p => p === f || (p.startsWith("*.") && f.endsWith(p.slice(1))) || (p.endsWith("/") && f.startsWith(p)));
  function readIgnore(){ S.ignore = (S.work[".gitignore"] || "").split("\n").map(x => x.trim()).filter(x => x && x[0] !== "#"); }
  function diffTree(a,b){
    const out = [];
    [...new Set([...Object.keys(a),...Object.keys(b)])].sort().forEach(f => {
      if (!has(a,f)) out.push(["A",f]); else if (!has(b,f)) out.push(["D",f]); else if (a[f] !== b[f]) out.push(["M",f]);
    });
    return out;
  }
  const staged = () => diffTree(treeOf(headId()), S.index);
  const unstaged = () => diffTree(S.index, S.work).filter(x => x[0] !== "A");
  const untracked = () => Object.keys(S.work).filter(f => !has(S.index,f) && !ignored(f)).sort();
  const dirty = () => staged().length + unstaged().length > 0;
  function guard(target){
    const cur = treeOf(headId()), bad = [];
    [...staged(),...unstaged()].forEach(([,f]) => { if (cur[f] !== target[f]) bad.push(f); });
    untracked().forEach(f => { if (has(target,f) && target[f] !== S.work[f]) bad.push(f); });
    if (bad.length) err("error: Your local changes to the following files would be overwritten:\n\t" + [...new Set(bad)].join("\n\t") + "\nPlease commit your changes or stash them before you switch branches.\nAborting");
  }
  function checkoutTree(target){
    const cur = treeOf(headId());
    Object.keys(cur).forEach(f => { if (!has(target,f) && S.work[f] === cur[f]) { delete S.work[f]; delete S.index[f]; } });
    Object.keys(target).forEach(f => { if (cur[f] !== target[f]) { S.work[f] = target[f]; S.index[f] = target[f]; } });
    readIgnore();
  }
  function hardTo(tree){
    const tracked = new Set([...Object.keys(S.index),...Object.keys(treeOf(headId()))]);
    tracked.forEach(f => { if (!has(tree,f)) delete S.work[f]; });
    S.index = cp(tree); Object.assign(S.work, tree); readIgnore();
  }
  function three(b,o,t,label){
    const tree = {}, conf = [];
    new Set([...Object.keys(b),...Object.keys(o),...Object.keys(t)]).forEach(f => {
      const B = b[f], O = o[f], T = t[f]; let v;
      if (O === T) v = O; else if (O === B) v = T; else if (T === B) v = O;
      else { conf.push(f); v = "<<<<<<< HEAD\n" + (O === undefined ? "" : O + "\n") + "=======\n" + (T === undefined ? "" : T + "\n") + ">>>>>>> " + label; }
      if (v !== undefined) tree[f] = v;
    });
    return {tree, conf};
  }
  const shortStat = (a,b) => { const n = diffTree(a,b).length; return " " + n + " file" + (n === 1 ? "" : "s") + " changed"; };

  /* apply one commit's change on top of HEAD (cherry-pick, revert, rebase) */
  function applyPick(id, reverse){
    const c = S.commits[id], p = treeOf(c.parents[0]);
    return three(reverse ? c.tree : p, treeOf(headId()), reverse ? p : c.tree, id + " (" + c.msg + ")");
  }
  function pickNext(){
    const op = S.op;
    while (op.queue.length) {
      const id = op.queue[0], c = S.commits[id], r = applyPick(id, op.kind === "revert");
      if (r.conf.length) {
        S.index = cp(r.tree); Object.assign(S.work, r.tree); op.conf = r.conf;
        return r.conf.map(f => "CONFLICT (content): Merge conflict in " + f).join("\n") + "\nerror: could not apply " + id + "... " + c.msg +
          "\nhint: fix the file, then \"git add <file>\" and \"git " + op.kind + " --continue\". To give up: \"git " + op.kind + " --abort\".";
      }
      finishPick(r.tree);
    }
    return donePick();
  }
  function finishPick(tree){
    const op = S.op, id = op.queue.shift(), c = S.commits[id];
    const msg = op.kind === "revert" ? 'Revert "' + c.msg + '"' : c.msg;
    if (!diffTree(treeOf(headId()), tree).length) return;
    const ln = op.kind === "rebase" ? op.lane : lane();
    const nid = mk(msg, [headId()], tree, ln, op.kind === "revert" ? null : id);
    hardTo(tree); move(nid, op.kind + ": " + msg);
  }
  function donePick(){
    const op = S.op; S.op = null;
    if (op.kind === "rebase") {
      const tip = headId(); S.branches[op.branch] = tip; S.head = {b:op.branch};
      S.reflog.unshift({id:tip, why:"rebase (finish): returning to refs/heads/" + op.branch});
      return "Successfully rebased and updated refs/heads/" + op.branch + ".";
    }
    return "[" + headName() + " " + headId() + "] " + S.commits[headId()].msg;
  }
  function rebase(onto, name){
    if (dirty()) err("error: cannot rebase: You have unstaged changes.\nerror: Please commit or stash them.");
    if (S.head.b === undefined) err("fatal: switch to a branch before rebasing (simulator limit)");
    const tip = headId(), branch = S.head.b;
    if (isAnc(onto,tip)) return "Current branch " + branch + " is up to date.";
    if (isAnc(tip,onto)) { guard(treeOf(onto)); hardTo(treeOf(onto)); move(onto,"rebase: fast-forward"); return "Successfully rebased and updated refs/heads/" + branch + "."; }
    const A = anc(onto), q = []; let x = tip;
    while (x && !A.has(x)) { if (S.commits[x].parents.length < 2) q.unshift(x); x = S.commits[x].parents[0]; }
    S.orig = tip; const ln = lane();
    hardTo(treeOf(onto)); S.head = {c:onto}; S.reflog.unshift({id:onto, why:"rebase (start): checkout " + name});
    S.op = {kind:"rebase", queue:q, branch, orig:tip, lane:ln, conf:[]};
    return pickNext();
  }
  function merge(id, name, o){
    o = o || {};
    if (S.op) err("fatal: You have not concluded your " + S.op.kind + ".");
    const h = headId();
    if (isAnc(id,h)) return "Already up to date.";
    guard(treeOf(id));
    if (isAnc(h,id) && !o.noff && !o.squash) {
      S.orig = h; const out = "Updating " + h + ".." + id + "\nFast-forward\n" + shortStat(treeOf(h),treeOf(id));
      checkoutTree(treeOf(id)); move(id, "merge " + name + ": Fast-forward"); return out;
    }
    if (o.ffonly) err("fatal: Not possible to fast-forward, aborting.");
    const r = three(treeOf(base(h,id)), treeOf(h), treeOf(id), name);
    S.orig = h;
    if (r.conf.length) {
      S.index = cp(r.tree); Object.assign(S.work, r.tree);
      S.op = {kind:"merge", other:id, name, conf:r.conf, orig:h, squash:o.squash};
      return r.conf.map(f => "Auto-merging " + f + "\nCONFLICT (content): Merge conflict in " + f).join("\n") + "\nAutomatic merge failed; fix conflicts and then commit the result.";
    }
    if (o.squash) { S.index = cp(r.tree); Object.assign(S.work, r.tree); return "Squash commit -- not updating HEAD\nAutomatic merge went well; stopped before committing as requested"; }
    const st = shortStat(treeOf(h), r.tree), nid = mk("Merge branch '" + name + "'" + (S.head.b && S.head.b !== "main" ? " into " + S.head.b : ""), [h,id], r.tree, lane());
    checkoutTree(r.tree); move(nid, "merge " + name + ": Merge made by the 'ort' strategy."); return "Merge made by the 'ort' strategy.\n" + st;
  }
  function lcsDiff(a,b){
    const A = a === undefined ? [] : a.split("\n"), B = b === undefined ? [] : b.split("\n"), n = A.length, m = B.length;
    const L = Array.from({length:n+1}, () => new Array(m+1).fill(0));
    for (let i=n-1;i>=0;i--) for (let j=m-1;j>=0;j--) L[i][j] = A[i] === B[j] ? L[i+1][j+1]+1 : Math.max(L[i+1][j],L[i][j+1]);
    let i=0,j=0; const out=[];
    while (i<n||j<m) { if (i<n&&j<m&&A[i]===B[j]) { out.push(" "+A[i]); i++; j++; } else if (i<n&&(j>=m||L[i+1][j]>=L[i][j+1])) out.push("-"+A[i++]); else out.push("+"+B[j++]); }
    return "@@ -" + (n?1:0) + "," + n + " +" + (m?1:0) + "," + m + " @@\n" + out.join("\n");
  }
  function showDiff(a,b,stat){
    const d = diffTree(a,b); if (!d.length) return "";
    if (stat === "stat") return d.map(([k,f]) => " " + f + " | " + ({A:"new",D:"deleted",M:"changed"})[k]).join("\n") + "\n " + d.length + " file(s) changed";
    if (stat === "name") return d.map(x => x[1]).join("\n");
    return d.map(([k,f]) => "diff --git a/" + f + " b/" + f + "\n" + (k==="A"?"new file mode 100644\n":k==="D"?"deleted file mode 100644\n":"") + "--- " + (k==="A"?"/dev/null":"a/"+f) + "\n+++ " + (k==="D"?"/dev/null":"b/"+f) + "\n" + lcsDiff(a[f],b[f])).join("\n");
  }
  function status(short){
    const st = staged(), un = unstaged(), ut = untracked(), conf = S.op && S.op.conf || [];
    const up = S.tracking["origin/" + S.head.b]; let ab = "";
    if (up && headId()) { const A = anc(headId()), U = anc(up); const ah = [...A].filter(x => !U.has(x)).length, be = [...U].filter(x => !A.has(x)).length; ab = {ah,be}; }
    if (short) {
      const m = {}; st.forEach(([k,f]) => m[f] = [k," "]); un.forEach(([k,f]) => { m[f] = m[f] || [" "," "]; m[f][1] = k; }); conf.forEach(f => m[f] = ["U","U"]);
      let h = "## " + headName(); if (ab) { h += "...origin/" + S.head.b; const p = []; if (ab.ah) p.push("ahead " + ab.ah); if (ab.be) p.push("behind " + ab.be); if (p.length) h += " [" + p.join(", ") + "]"; }
      return [h,...Object.keys(m).sort().map(f => m[f].join("") + " " + f),...ut.map(f => "?? " + f)].join("\n");
    }
    const w = {A:"new file:   ",M:"modified:   ",D:"deleted:    "}, o = [S.head.b !== undefined ? "On branch " + S.head.b : headName()];
    if (ab) o.push(ab.ah && ab.be ? "Your branch and 'origin/" + S.head.b + "' have diverged,\nand have " + ab.ah + " and " + ab.be + " different commits each, respectively." : ab.ah ? "Your branch is ahead of 'origin/" + S.head.b + "' by " + ab.ah + " commit(s)." : ab.be ? "Your branch is behind 'origin/" + S.head.b + "' by " + ab.be + " commit(s)." : "Your branch is up to date with 'origin/" + S.head.b + "'.");
    if (S.op) o.push(S.op.kind === "merge" ? (conf.length ? "You have unmerged paths.\n  (fix conflicts and run \"git commit\")" : "All conflicts fixed but you are still merging.\n  (use \"git commit\" to conclude merge)") : S.op.kind + " in progress");
    const s2 = st.filter(x => !conf.includes(x[1])), u2 = un.filter(x => !conf.includes(x[1]));
    if (s2.length) o.push("\nChanges to be committed:", ...s2.map(([k,f]) => "\t" + w[k] + f));
    if (conf.length) o.push("\nUnmerged paths:", ...conf.map(f => "\tboth modified:   " + f));
    if (u2.length) o.push("\nChanges not staged for commit:", ...u2.map(([k,f]) => "\t" + w[k] + f));
    if (ut.length) o.push("\nUntracked files:", ...ut.map(f => "\t" + f));
    if (!st.length && !un.length && !conf.length) o.push(ut.length ? "\nnothing added to commit but untracked files present (use \"git add\" to track)" : "nothing to commit, working tree clean");
    return o.join("\n");
  }
  function decor(id){
    const d = []; if (headId() === id) d.push(S.head.b !== undefined ? "HEAD -> " + S.head.b : "HEAD");
    Object.keys(S.tags).forEach(t => S.tags[t] === id && d.push("tag: " + t));
    Object.keys(S.tracking).forEach(t => S.tracking[t] === id && d.push(t));
    Object.keys(S.branches).forEach(t => S.branches[t] === id && t !== S.head.b && d.push(t));
    return d.length ? "(" + d.join(", ") + ") " : "";
  }
  function setIndexFrom(f){
    if (has(S.work,f)) S.index[f] = S.work[f]; else delete S.index[f];
    if (S.op && S.op.conf) S.op.conf = S.op.conf.filter(x => x !== f);
  }
  const need = () => { if (!headId()) err("fatal: your current branch '" + S.head.b + "' does not have any commits yet"); };
  const tick = () => { S.seen = {}; };

  const G = {
    init(){ S.init = true; return "Initialized empty Git repository in /home/you/orders-pipeline/.git/"; },
    status(a){ return status(a.some(x => /^-s|^-sb|--short/.test(x))); },
    add(a){
      const names = a.filter(x => x[0] !== "-");
      if (a.some(x => x === "-p")) err("simulator: \"git add -p\" needs real files. Here, add whole files by name.");
      if (!a.length) err("Nothing specified, nothing added.");
      if (names.includes(".") || a.includes("-A") || a.includes("--all")) { [...new Set([...untracked(),...unstaged().map(x => x[1]),...(S.op && S.op.conf || [])])].forEach(chk); return ""; }
      if (a.includes("-u")) { unstaged().forEach(x => chk(x[1])); return ""; }
      function chk(f){ if (S.op && (S.work[f]||"").includes("<<<<<<<")) err("simulator: " + f + " still has conflict markers. Write the final content first, e.g.  echo \"final text\" > " + f); setIndexFrom(f); }
      names.forEach(f => {
        if (f.endsWith("/")) { const m = Object.keys(S.work).filter(x => x.startsWith(f) && !ignored(x)); if (!m.length) err("fatal: pathspec '" + f + "' did not match any files"); return m.forEach(chk); }
        if (!has(S.work,f) && !has(S.index,f)) err("fatal: pathspec '" + f + "' did not match any files");
        if (ignored(f) && !has(S.index,f)) err("The following paths are ignored by one of your .gitignore files:\n" + f + "\nhint: Use -f if you really want to add them.");
        chk(f);
      });
      return "";
    },
    commit(a){
      let msg = null, amend = a.includes("--amend"), noedit = a.includes("--no-edit");
      for (let i=0;i<a.length;i++) { if (/^-[a-z]*m$/.test(a[i]) || a[i] === "--message") msg = a[i+1]; }
      if (a.some(x => /^-[a-z]*a[a-z]*$/.test(x)) || a.includes("--all")) unstaged().forEach(x => setIndexFrom(x[1]));
      if (S.op && S.op.conf.length) err("error: Committing is not possible because you have unmerged files.\nhint: fix them, then use 'git add <file>'.");
      if (S.op && S.op.kind !== "merge") err("hint: use \"git " + S.op.kind + " --continue\"");
      if (S.op && S.op.kind === "merge") {
        const op = S.op, sq = op.squash; msg = msg || (sq ? "Squashed " + op.name : "Merge branch '" + op.name + "'");
        const id = mk(msg, sq ? [headId()] : [headId(),op.other], S.index, lane()); S.op = null; move(id,"commit (merge): " + msg); return "[" + headName() + " " + id + "] " + msg;
      }
      if (amend) {
        need(); const o = S.commits[headId()]; msg = msg || (noedit || true ? o.msg : ""); S.orig = o.id;
        const id = mk(msg, o.parents, S.index, o.lane, o.id); move(id,"commit (amend): " + msg); return "[" + headName() + " " + id + "] " + msg;
      }
      if (msg === null || msg === undefined) err("simulator: give a message with -m \"...\"");
      if (!msg.trim()) err("Aborting commit due to empty commit message.");
      const st = staged(); if (!st.length) err(status());
      const h = headId(), id = mk(msg, h ? [h] : [], S.index, lane()); move(id, (h ? "commit: " : "commit (initial): ") + msg);
      return "[" + headName() + (h ? "" : " (root-commit)") + " " + id + "] " + msg + "\n " + st.length + " file" + (st.length === 1 ? "" : "s") + " changed";
    },
    log(a){
      need(); const all = a.includes("--all"), one = a.includes("--oneline"); let lim = 99, starts = [], ex = new Set();
      a.forEach((x,i) => { let m; if ((m = x.match(/^-(\d+)$/))) lim = +m[1]; else if (x === "-n") lim = +a[i+1]; else if (x[0] !== "-" && a[i-1] !== "-n") { if ((m = x.match(/^(.+?)\.\.(.+)$/)) && !x.includes("...")) { starts.push(resolve(m[2])); ex = anc(resolve(m[1])); } else starts.push(resolve(x)); } });
      if (!starts.length) starts = all ? [headId(),...Object.values(S.branches),...Object.values(S.tracking),...Object.values(S.tags)] : [headId()];
      const seen = new Set(); starts.forEach(s => anc(s).forEach(x => ex.has(x) || seen.add(x)));
      return S.order.filter(x => seen.has(x)).reverse().slice(0,lim).map(id => { const c = S.commits[id]; return one || a.includes("--graph") ? "* " + id + " " + decor(id) + c.msg : "commit " + id + " " + decor(id) + "\nAuthor: You <you@example.com>\n\n    " + c.msg + "\n"; }).join("\n");
    },
    reflog(){ return S.reflog.map((e,i) => e.id + " HEAD@{" + i + "}: " + e.why).join("\n"); },
    show(a){ need(); const id = resolve(a.find(x => x[0] !== "-") || "HEAD"), c = S.commits[id]; return "commit " + id + " " + decor(id) + "\n\n    " + c.msg + "\n\n" + showDiff(treeOf(c.parents[0]), c.tree, a.includes("--stat") ? "stat" : ""); },
    diff(a){
      const stat = a.includes("--stat") ? "stat" : a.includes("--name-only") ? "name" : "", r = a.filter(x => x[0] !== "-"); let m;
      if (a.includes("--staged") || a.includes("--cached")) return showDiff(treeOf(headId()), S.index, stat);
      if (!r.length) { const w = {}; Object.keys(S.index).forEach(f => { if (has(S.work,f)) w[f] = S.work[f]; }); return showDiff(S.index, w, stat); }
      if ((m = r[0].match(/^(.+?)\.\.\.(.+)$/))) { const x = resolve(m[1]), y = resolve(m[2]); return showDiff(treeOf(base(x,y)), treeOf(y), stat); }
      if ((m = r[0].match(/^(.+?)\.\.(.+)$/))) return showDiff(treeOf(resolve(m[1])), treeOf(resolve(m[2])), stat);
      if (r.length === 2) return showDiff(treeOf(resolve(r[0])), treeOf(resolve(r[1])), stat);
      if (has(S.work,r[0]) || has(S.index,r[0])) return showDiff({[r[0]]:S.index[r[0]]}, {[r[0]]:S.work[r[0]]}, stat);
      const w = {}; Object.keys(S.index).forEach(f => { if (has(S.work,f)) w[f] = S.work[f]; }); return showDiff(treeOf(resolve(r[0])), w, stat);
    },
    branch(a){
      const n = a.filter(x => x[0] !== "-");
      if (a.some(x => /^(-d|-D|--delete)$/.test(x))) {
        return n.map(b => { if (!has(S.branches,b)) err("error: branch '" + b + "' not found"); if (b === S.head.b) err("error: cannot delete branch '" + b + "' used by worktree at '/home/you/orders-pipeline'");
          if (!a.includes("-D") && !isAnc(S.branches[b],headId())) err("error: the branch '" + b + "' is not fully merged\nhint: If you are sure you want to delete it, run 'git branch -D " + b + "'"); const i = S.branches[b]; delete S.branches[b]; return "Deleted branch " + b + " (was " + i + ")."; }).join("\n");
      }
      if (a.some(x => /^-m|-M$/.test(x))) { const o = n.length === 2 ? n[0] : S.head.b, t = n[n.length-1]; S.branches[t] = S.branches[o]; if (t !== o) delete S.branches[o]; S.lanes[t] = S.lanes[o]; if (S.head.b === o) S.head = {b:t}; return ""; }
      if (n.length) { need(); if (has(S.branches,n[0]) && !a.includes("-f")) err("fatal: a branch named '" + n[0] + "' already exists"); const at = resolve(n[1] || "HEAD"); S.branches[n[0]] = at; if (!has(S.lanes,n[0])) S.lanes[n[0]] = Math.max(...Object.values(S.lanes)) + 1; return ""; }
      const l = Object.keys(S.branches).sort().map(b => (b === S.head.b ? "* " : "  ") + b); if (S.head.b === undefined) l.unshift("* (HEAD detached at " + S.head.c + ")");
      if (a.includes("-a")) l.push(...Object.keys(S.tracking).map(t => "  remotes/" + t)); return l.join("\n");
    },
    switch(a){
      if (S.op) err("fatal: cannot switch branch while " + S.op.kind + " is in progress");
      const mkb = a.some(x => /^(-c|-C|-b|-B|--create)$/.test(x)), n = a.filter(x => x[0] !== "-"), det = a.includes("--detach"), from = headName();
      if (a[0] === "-") { if (!S.prev) err("fatal: invalid reference: -"); n[0] = S.prev; }
      if (!n.length) err("fatal: missing branch or commit argument");
      if (mkb) {
        if (has(S.branches,n[0])) err("fatal: a branch named '" + n[0] + "' already exists");
        const at = n[1] ? resolve(n[1]) : headId(); if (at && at !== headId()) { guard(treeOf(at)); checkoutTree(treeOf(at)); }
        S.prev = S.head.b; if (at) S.branches[n[0]] = at; if (!has(S.lanes,n[0])) S.lanes[n[0]] = Math.max(...Object.values(S.lanes)) + 1; S.head = {b:n[0]};
        S.reflog.unshift({id:at, why:"checkout: moving from " + from + " to " + n[0]}); return "Switched to a new branch '" + n[0] + "'";
      }
      if (!has(S.branches,n[0]) && !det && has(S.tracking,"origin/" + n[0])) { S.branches[n[0]] = S.tracking["origin/" + n[0]]; if (!has(S.lanes,n[0])) S.lanes[n[0]] = Math.max(...Object.values(S.lanes)) + 1; }
      if (has(S.branches,n[0]) && !det) {
        if (S.head.b === n[0]) return "Already on '" + n[0] + "'";
        guard(treeOf(S.branches[n[0]])); checkoutTree(treeOf(S.branches[n[0]])); S.prev = S.head.b; S.head = {b:n[0]};
        S.reflog.unshift({id:headId(), why:"checkout: moving from " + from + " to " + n[0]}); return "Switched to branch '" + n[0] + "'";
      }
      const id = resolve(n[0]); if (!det && !a._co) err("fatal: a branch is expected, got commit '" + n[0] + "'\nhint: If you want to detach HEAD at the commit, try again with the --detach option.");
      guard(treeOf(id)); checkoutTree(treeOf(id)); S.prev = S.head.b; S.head = {c:id}; S.reflog.unshift({id, why:"checkout: moving from " + from + " to " + n[0]});
      return "HEAD is now at " + id + " " + S.commits[id].msg + "\n(detached HEAD: no branch will remember new commits)";
    },
    checkout(a){
      const i = a.indexOf("--"); if (i >= 0) return G.restore([...(i > 0 ? ["--source=" + a[0]] : []),...a.slice(i+1)]);
      if (S.op && /^--(ours|theirs)$/.test(a[0])) { const id = a[0] === "--ours" ? headId() : (S.op.other || S.op.queue[0]); a.slice(1).forEach(f => S.work[f] = treeOf(id)[f]); return "Updated " + (a.length-1) + " path from the index"; }
      const b = a.slice(); b._co = true; return G.switch(b);
    },
    restore(a){
      let src = null; const n = []; for (let i=0;i<a.length;i++) { if (a[i].startsWith("--source=")) src = a[i].slice(9); else if (a[i] === "--source" || a[i] === "-s") src = a[++i]; else if (a[i][0] !== "-") n.push(a[i]); }
      const st = a.includes("--staged") || a.includes("-S"), wt = !st || a.includes("--worktree") || a.includes("-W"); if (!n.length) err("fatal: you must specify path(s) to restore");
      const T = src ? treeOf(resolve(src)) : st ? treeOf(headId()) : S.index;
      (n.includes(".") ? [...new Set([...staged(),...unstaged()].map(x => x[1]))] : n).forEach(f => {
        if (!has(T,f) && !has(S.index,f)) err("error: pathspec '" + f + "' did not match any file(s) known to git");
        if (st) { if (has(T,f)) S.index[f] = T[f]; else delete S.index[f]; } if (wt) { if (has(T,f)) S.work[f] = T[f]; else delete S.work[f]; }
      }); readIgnore(); return "";
    },
    reset(a){
      need(); const mode = a.includes("--soft") ? "soft" : a.includes("--hard") ? "hard" : "mixed", n = a.filter(x => x[0] !== "-");
      if (n.length && (has(S.index,n[n.length-1]) || has(S.work,n[n.length-1])) && !has(S.branches,n[0]) ) return G.restore(["--staged",n[n.length-1]]);
      const id = resolve(n[0] || "HEAD"); S.orig = headId();
      if (mode === "hard") hardTo(treeOf(id)); else if (mode === "mixed") S.index = cp(treeOf(id));
      S.op = null; move(id, "reset: moving to " + (n[0] || "HEAD"));
      return mode === "hard" ? "HEAD is now at " + id + " " + S.commits[id].msg : mode === "mixed" && unstaged().length ? "Unstaged changes after reset:\n" + unstaged().map(x => x[0] + "\t" + x[1]).join("\n") : "";
    },
    revert(a){ return seq("revert", a); },
    "cherry-pick"(a){ return seq("cherry-pick", a); },
    merge(a){
      if (a.includes("--abort")) { if (!S.op || S.op.kind !== "merge") err("fatal: There is no merge to abort (MERGE_HEAD missing)."); hardTo(treeOf(headId())); S.op = null; return ""; }
      if (a.includes("--continue")) return G.commit([]);
      const n = a.find(x => x[0] !== "-"); if (!n) err("fatal: No commit specified"); need();
      return merge(resolve(n), n, {noff:a.includes("--no-ff"), ffonly:a.includes("--ff-only"), squash:a.includes("--squash")});
    },
    rebase(a){
      if (a.includes("--abort")) { if (!S.op || S.op.kind !== "rebase") err("fatal: no rebase in progress"); const o = S.op; hardTo(treeOf(o.orig)); S.op = null; S.head = {b:o.branch}; S.branches[o.branch] = o.orig; return ""; }
      if (a.includes("--continue")) { if (!S.op || S.op.kind !== "rebase") err("fatal: no rebase in progress"); return cont(); }
      if (a.some(x => x === "-i" || x === "--interactive")) err("simulator: the interactive editor is not available here. To squash, use  git reset --soft HEAD~N  then commit.");
      const n = a.find(x => x[0] !== "-"); if (!n) err("fatal: name the branch to rebase onto, e.g. git rebase main"); need(); return rebase(resolve(n), n);
    },
    stash(a){
      const sub = a[0] && a[0][0] !== "-" ? a[0] : "push";
      if (sub === "list") return S.stash.map((s,i) => "stash@{" + i + "}: On " + s.b + ": " + s.msg).join("\n");
      if (sub === "drop") { if (!S.stash.length) err("No stash entries found."); S.stash.shift(); return "Dropped stash@{0}"; }
      if (sub === "pop" || sub === "apply") {
        if (!S.stash.length) err("No stash entries found."); const s = S.stash[0];
        const r = three(s.base, S.work, s.work, "Stashed changes"); S.work = r.tree; readIgnore(); if (sub === "pop" && !r.conf.length) S.stash.shift();
        return (r.conf.length ? "CONFLICT (content): Merge conflict in " + r.conf.join(", ") + "\nThe stash entry is kept in case you need it again." : status() + (sub === "pop" ? "\nDropped refs/stash@{0}" : ""));
      }
      need(); const u = a.some(x => /^-[a-z]*u/.test(x)); if (!dirty() && !(u && untracked().length)) return "No local changes to save";
      const mi = a.findIndex(x => /^-[a-z]*m$/.test(x)), msg = mi >= 0 ? a[mi+1] : S.commits[headId()].msg, w = cp(S.work), ut = untracked(), b = cp(treeOf(headId()));
      if (!u) ut.forEach(f => delete w[f]);
      S.stash.unshift({b:headName(), msg, base:b, work:w}); hardTo(treeOf(headId())); if (u) ut.forEach(f => delete S.work[f]); return "Saved working directory and index state On " + headName() + ": " + msg;
    },
    tag(a){
      const n = []; let i = 0; const del = a.includes("-d"); while (i < a.length) { if (a[i] === "-m") i += 2; else { if (a[i][0] !== "-") n.push(a[i]); i++; } }
      if (del) { delete S.tags[n[0]]; return "Deleted tag '" + n[0] + "'"; } if (!n.length) return Object.keys(S.tags).join("\n");
      if (has(S.tags,n[0])) err("fatal: tag '" + n[0] + "' already exists"); S.tags[n[0]] = resolve(n[1] || "HEAD"); return "";
    },
    rm(a){ a.filter(x => x[0] !== "-").forEach(f => { if (!has(S.index,f)) err("fatal: pathspec '" + f + "' did not match any files"); delete S.index[f]; if (!a.includes("--cached")) delete S.work[f]; }); return a.filter(x => x[0] !== "-").map(f => "rm '" + f + "'").join("\n"); },
    mv(a){ if (!has(S.work,a[0])) err("fatal: bad source, source=" + a[0]); S.work[a[1]] = S.work[a[0]]; S.index[a[1]] = S.index[a[0]]; delete S.work[a[0]]; delete S.index[a[0]]; return ""; },
    remote(a){ if (a[0] === "add") { S.remote = true; return ""; } return S.remote ? "origin\tgit@github.com:acme/orders-pipeline.git (fetch)\norigin\tgit@github.com:acme/orders-pipeline.git (push)" : ""; },
    fetch(){
      if (!S.remote) err("fatal: 'origin' does not appear to be a git repository"); const o = [];
      Object.keys(S.server).forEach(b => { const k = "origin/" + b, was = S.tracking[k]; if (was !== S.server[b]) { S.tracking[k] = S.server[b]; anc(S.server[b]).forEach(x => S.known.add(x)); o.push(was ? "   " + was + ".." + S.server[b] + "  " + b + " -> " + k : " * [new branch]      " + b + " -> " + k); } });
      return o.length ? "From github.com:acme/orders-pipeline\n" + o.join("\n") : "";
    },
    pull(a){
      const f = G.fetch(), b = S.head.b, t = S.tracking["origin/" + b]; if (!t) err("There is no tracking information for the current branch.");
      const r = a.includes("--rebase") || a.includes("-r") ? rebase(t,"origin/" + b) : merge(t,"origin/" + b,{ffonly:a.includes("--ff-only")}); return [f,r].filter(Boolean).join("\n");
    },
    push(a){
      if (!S.remote) err("fatal: No configured push destination."); const n = a.filter(x => x[0] !== "-"), lease = a.some(x => x.startsWith("--force-with-lease")), force = a.includes("--force") || a.includes("-f"), to = "To github.com:acme/orders-pipeline.git\n";
      if (a.includes("--delete") || a.includes("-d")) { delete S.server[n[1]]; delete S.tracking["origin/" + n[1]]; return to + " - [deleted]         " + n[1]; }
      if (a.includes("--tags") || (n[1] && has(S.tags,n[1]))) { const ts = a.includes("--tags") ? Object.keys(S.tags) : [n[1]]; ts.forEach(t => S.serverTags[t] = S.tags[t]); return to + ts.map(t => " * [new tag]         " + t + " -> " + t).join("\n"); }
      const b = n[1] && n[1] !== "HEAD" ? n[1] : S.head.b; if (!has(S.branches,b)) err("error: src refspec " + b + " does not match any");
      const L = S.branches[b], R = S.server[b];
      if (R === L) return "Everything up-to-date";
      if (R && !isAnc(R,L)) {
        if (lease && S.tracking["origin/" + b] !== R) err(to + " ! [rejected]        " + b + " -> " + b + " (stale info)\nerror: failed to push some refs\nhint: a teammate pushed since your last fetch. Fetch and look first.");
        if (!lease && !force) err(to + " ! [rejected]        " + b + " -> " + b + (S.known.has(R) ? " (non-fast-forward)" : " (fetch first)") + "\nerror: failed to push some refs\nhint: Updates were rejected because the remote contains work that you do not have locally.");
      }
      S.server[b] = L; S.tracking["origin/" + b] = L; return to + (!R ? " * [new branch]      " : !isAnc(R,L) ? " + " + R + "..." + L + " " : "   " + R + ".." + L + "  ") + b + " -> " + b + (R && !isAnc(R,L) ? " (forced update)" : "");
    },
    config(){ return ""; }
  };
  function cont(){ if (S.op.conf.length) err("error: you must resolve all conflicts first, then mark them with git add <file>"); finishPick(cp(S.index)); return pickNext(); }
  function seq(kind,a){
    if (a.includes("--abort")) { if (!S.op) err("error: no " + kind + " in progress"); hardTo(treeOf(headId())); S.op = null; return ""; }
    if (a.includes("--continue")) { if (!S.op || S.op.kind !== kind) err("error: no " + kind + " in progress"); return cont(); }
    if (dirty()) err("error: your local changes would be overwritten by " + kind + ".\nhint: commit your changes or stash them to proceed.");
    const n = []; for (let i=0;i<a.length;i++) { if (a[i] === "-m") i++; else if (a[i][0] !== "-") n.push(a[i]); }
    const ids = n.flatMap(x => { const m = x.match(/^(.+?)\.\.(.+)$/); if (!m) return [resolve(x)]; const A = anc(resolve(m[1])); const l = S.order.filter(y => anc(resolve(m[2])).has(y) && !A.has(y)); return kind === "revert" ? l.reverse() : l; });
    if (!ids.length) err("fatal: empty commit set passed");
    ids.forEach(id => { if (S.commits[id].parents.length > 1 && !a.includes("-m")) err("error: commit " + id + " is a merge but no -m option was given.\nfatal: " + kind + " failed"); });
    S.op = {kind, queue:ids, conf:[]}; return pickNext();
  }
  function tok(s){ const o = []; const re = /"((?:\\.|[^"\\])*)"|'([^']*)'|([^\s"']+)/g; let m, last = -1; while ((m = re.exec(s))) { const v = m[1] !== undefined ? m[1].replace(/\\n/g,"\n").replace(/\\(.)/g,"$1") : m[2] !== undefined ? m[2] : m[3]; if (m.index === last && o.length) o[o.length-1] += v; else o.push(v); last = re.lastIndex; } return o; }
  function one(line){
    line = line.replace(/^\s*\$\s+/,"").trim(); if (!line || line[0] === "#") return "";
    let m;
    if ((m = line.match(/^echo\s+(.*?)\s*(>>?)\s*(\S+)$/))) { const t = tok(m[1]).join(" "), f = m[3]; S.work[f] = m[2] === ">>" && has(S.work,f) && S.work[f] !== "" ? S.work[f] + "\n" + t : t; readIgnore(); return ""; }
    const t = tok(line), c = t[0], a = t.slice(1);
    if (c === "echo") return a.join(" ");
    if (c === "touch") { a.forEach(f => { if (!has(S.work,f)) S.work[f] = ""; }); return ""; }
    if (c === "rm") { a.filter(x => x[0] !== "-").forEach(f => { if (!has(S.work,f)) err("rm: " + f + ": No such file or directory"); delete S.work[f]; }); return ""; }
    if (c === "cat") return a.map(f => has(S.work,f) ? S.work[f] : err("cat: " + f + ": No such file or directory")).join("\n");
    if (c === "ls") return Object.keys(S.work).filter(f => a.some(x => x.includes("a")) || f[0] !== ".").sort().join("  ");
    if (c === "teammate") { /* teammate <branch> "<message>" <file> "<content>": someone else pushes to GitHub */
      const b = a[0], p = S.server[b], tr = cp(treeOf(p)); tr[a[2]] = a[3]; S.server[b] = mk(a[1], p ? [p] : [], tr, S.lanes[b] || 0); return "(a teammate pushed \"" + a[1] + "\" to GitHub " + b + ")"; }
    if (c !== "git") err(c + ": command not found. Try git commands, echo, cat, ls, rm or touch.");
    if (!a.length) err("usage: git <command>, for example: git status");
    if (a[0] === "--version") return "git version 2.98.0 (simulated)";
    if (!has(G,a[0])) err("git: '" + a[0] + "' is not available in this simulator.");
    if (!S.init && a[0] !== "init" && a[0] !== "config") err("fatal: not a git repository (or any of the parent directories): .git");
    return G[a[0]](a.slice(1));
  }
  function run(line){
    const out = []; let ok = true;
    for (const part of line.split(/\s*&&\s*/)) { try { const r = one(part); if (r) out.push(r); } catch(e){ if (!e.git) throw e; out.push(e.message); ok = false; break; } }
    return {out:out.join("\n"), ok};
  }
  return {S, run, resolve, anc, isAnc, base, staged, unstaged, untracked, headId, treeOf, status};
}
