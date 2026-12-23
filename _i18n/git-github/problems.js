const R = String.raw;
const PROBLEMS = [
{id:"changed-jobs", t:"Which Glue jobs changed in this PR?", d:"Easy", l:"matrix",
 en:"CI gives you the file paths from <code>git diff --name-only</code>. Return the sorted, unique job names. A job is the folder directly under <code>jobs/</code>. Ignore everything else.",
 te:"CI మీకు <code>git diff --name-only</code> నుంచి file paths ఇస్తుంది. <code>jobs/</code> కింద ఉన్న folder పేరే job. Duplicate లేకుండా, sort చేసిన job names return చేయండి. మిగతావి వదిలేయండి.",
 start:R`def changed_jobs(paths):
    # paths: ["jobs/orders/etl.py", "README.md"]
    pass`,
 hints:["Split each path on /","A set removes duplicates. Check there are at least 3 parts, so jobs/README.md is not a job."],
 sol:R`def changed_jobs(paths):
    jobs = set()
    for p in paths:
        parts = p.split("/")
        if len(parts) >= 3 and parts[0] == "jobs":
            jobs.add(parts[1])
    return sorted(jobs)`,
 tests:[['changed_jobs(["jobs/orders/etl.py","jobs/orders/config.yaml","README.md","jobs/customers/etl.py"])','["customers","orders"]'],['changed_jobs(["jobs/README.md","dags/daily.py"])','[]'],['changed_jobs([])','[]']],
 cx:"O(n log n) time for the sort, O(n) space.", say:"I use this to build a dynamic matrix, so CI tests only the jobs that changed."},
{id:"parse-log", t:"Commits per author from git log", d:"Easy", l:"log",
 en:"Each line looks like <code>hash|author|message</code> (from <code>git log --format='%h|%an|%s'</code>). Return a list of <code>(author, count)</code>, most commits first, then by name. The message may contain <code>|</code>. Skip blank lines.",
 te:"ప్రతి line <code>hash|author|message</code> రూపంలో ఉంటుంది. <code>(author, count)</code> list return చేయండి: ఎక్కువ commits ఉన్నవారు ముందు, సమానమైతే పేరు క్రమం. Message లో కూడా <code>|</code> ఉండవచ్చు. ఖాళీ lines వదిలేయండి.",
 start:R`def commits_per_author(text):
    pass`,
 hints:["Use split('|', 2) so that only the first two bars split.","Sort with key=lambda x: (-x[1], x[0])"],
 sol:R`from collections import Counter

def commits_per_author(text):
    counts = Counter()
    for line in text.splitlines():
        if line.strip():
            _, author, _ = line.split("|", 2)
            counts[author] += 1
    return sorted(counts.items(), key=lambda x: (-x[1], x[0]))`,
 tests:[['commits_per_author("a1|Sai|fix a|b\\nb2|Priya|add\\nc3|Sai|docs\\n")','[("Sai",2),("Priya",1)]'],['commits_per_author("a1|Zed|x\\n\\nb2|Amy|y")','[("Amy",1),("Zed",1)]'],['commits_per_author("")','[]']],
 cx:"O(n + k log k), where k is the number of authors.", say:"The trap is a delimiter inside the message, so I limit the split."},
{id:"commit-lint", t:"Validate commit messages", d:"Easy", l:"hooks",
 en:"Write the check for a <code>commit-msg</code> hook. Valid: <code>type(scope): text</code>. Type is one of feat, fix, docs, refactor, test, chore, ci. The scope is optional (lowercase letters, digits, hyphens). Text is 1 to 72 characters. Return True or False.",
 te:"<code>commit-msg</code> hook కోసం check రాయండి. సరైన format: <code>type(scope): text</code>. Type: feat, fix, docs, refactor, test, chore, ci లో ఒకటి. Scope ఉండకపోయినా సరే. Text 1 నుంచి 72 characters. True లేదా False return చేయండి.",
 start:R`import re

def valid_message(msg):
    pass`,
 hints:["A regex with fullmatch is shortest.","Optional scope: (\\([a-z0-9-]+\\))?"],
 sol:R`import re

PATTERN = re.compile(r"(feat|fix|docs|refactor|test|chore|ci)(\([a-z0-9-]+\))?: .{1,72}")

def valid_message(msg):
    return PATTERN.fullmatch(msg) is not None`,
 tests:[['valid_message("fix(orders): handle null currency")','True'],['valid_message("feat: add SCD2")','True'],['valid_message("fixed stuff")','False'],['valid_message("fix(Orders): x")','False'],['valid_message("fix: " + "a"*73)','False'],['valid_message("feat:missing space")','False']],
 cx:"O(n) in the message length.", say:"I use fullmatch, not match, so that extra text at the end is rejected."},
{id:"next-version", t:"Next version from commit messages", d:"Medium", l:"tags",
 en:"Given the current version and the commit messages since the last tag, return the next version. A <code>!</code> before the colon or the text <code>BREAKING CHANGE</code> bumps major. <code>feat</code> bumps minor. <code>fix</code> bumps patch. Anything else: no change. The biggest bump wins, and smaller parts reset to 0.",
 te:"ప్రస్తుత version, చివరి tag తర్వాత వచ్చిన commit messages ఇస్తారు. తర్వాతి version return చేయండి. Colon ముందు <code>!</code> లేదా <code>BREAKING CHANGE</code> ఉంటే major, <code>feat</code> కి minor, <code>fix</code> కి patch పెరుగుతుంది. వేరేవి ఉంటే మార్పు లేదు. అన్నిటికంటే పెద్ద bump గెలుస్తుంది.",
 start:R`def next_version(version, commits):
    pass`,
 hints:["Keep a level: 0 none, 1 patch, 2 minor, 3 major. Take the max.","head = msg.split(':', 1)[0] gives the type part."],
 sol:R`def next_version(version, commits):
    major, minor, patch = map(int, version.lstrip("v").split("."))
    level = 0
    for msg in commits:
        head = msg.split(":", 1)[0]
        kind = head.rstrip("!").split("(")[0]
        if head.endswith("!") or "BREAKING CHANGE" in msg:
            level = max(level, 3)
        elif kind == "feat":
            level = max(level, 2)
        elif kind == "fix":
            level = max(level, 1)
    if level == 3:
        major, minor, patch = major + 1, 0, 0
    elif level == 2:
        minor, patch = minor + 1, 0
    elif level == 1:
        patch += 1
    return f"v{major}.{minor}.{patch}"`,
 tests:[['next_version("v1.4.2", ["fix: null", "feat(glue): scd2"])','"v1.5.0"'],['next_version("v1.4.2", ["fix: null"])','"v1.4.3"'],['next_version("v1.4.2", ["feat!: drop column", "fix: x"])','"v2.0.0"'],['next_version("v1.4.2", ["feat(api)!: x"])','"v2.0.0"'],['next_version("v1.4.2", ["docs: readme"])','"v1.4.2"']],
 cx:"O(total message length).", say:"This is what release-please and semantic-release do."},
{id:"sort-versions", t:"Find the latest release tag", d:"Easy", l:"tags",
 en:"Return the newest tag of the form <code>vMAJOR.MINOR.PATCH</code>. Ignore other tags such as <code>v2.0.0-rc1</code> or <code>latest</code>. Return None if there is none. Plain string sorting is wrong, because <code>v1.10.0</code> is newer than <code>v1.9.0</code>.",
 te:"<code>vMAJOR.MINOR.PATCH</code> రూపంలో ఉన్న tags లో కొత్తదాన్ని return చేయండి. <code>v2.0.0-rc1</code>, <code>latest</code> లాంటివి వదిలేయండి. ఏదీ లేకపోతే None. String sort తప్పు: <code>v1.10.0</code> అనేది <code>v1.9.0</code> కంటే కొత్తది.",
 start:R`def latest_tag(tags):
    pass`,
 hints:["Compare tuples of ints: (1, 10, 0) > (1, 9, 0)","Filter with a regex first."],
 sol:R`import re

def latest_tag(tags):
    good = [t for t in tags if re.fullmatch(r"v\d+\.\d+\.\d+", t)]
    return max(good, key=lambda t: tuple(map(int, t[1:].split("."))), default=None)`,
 tests:[['latest_tag(["v1.9.0","v1.10.0","v1.2.30"])','"v1.10.0"'],['latest_tag(["v2.0.0-rc1","latest","v1.0.0"])','"v1.0.0"'],['latest_tag(["latest"])','None']],
 cx:"O(n) time, because max needs no sort.", say:"Tuples compare element by element, so numeric order comes for free."},
{id:"codeowners", t:"Who must review this file?", d:"Medium", l:"codeowners",
 en:"Given CODEOWNERS rules in order and a path, return the owners. The <b>last</b> matching rule wins. Support three patterns: <code>*</code> (everything), <code>*.ext</code>, and <code>/folder/</code> (that folder at the root). Return [] if nothing matches.",
 te:"CODEOWNERS rules (క్రమంలో), ఒక path ఇస్తారు. Owners ని return చేయండి. Match అయిన వాటిలో <b>చివరి</b> rule గెలుస్తుంది. మూడు patterns: <code>*</code>, <code>*.ext</code>, <code>/folder/</code>. ఏదీ match కాకపోతే [].",
 start:R`def owners_for(rules, path):
    # rules: [("*", ["@data"]), ("/infra/", ["@platform"])]
    pass`,
 hints:["Loop through all rules and keep overwriting the answer.","Or loop in reverse and return at the first match."],
 sol:R`def matches(pattern, path):
    if pattern == "*":
        return True
    if pattern.startswith("*."):
        return path.endswith(pattern[1:])
    return path.startswith(pattern.lstrip("/"))

def owners_for(rules, path):
    for pattern, owners in reversed(rules):
        if matches(pattern, path):
            return owners
    return []`,
 tests:[['owners_for([("*",["@data"]),("/infra/",["@platform"]),("*.tf",["@cloud"])], "infra/main.tf")','["@cloud"]'],['owners_for([("*",["@data"]),("/infra/",["@platform"])], "infra/iam.json")','["@platform"]'],['owners_for([("*",["@data"]),("/infra/",["@platform"])], "jobs/a.py")','["@data"]'],['owners_for([("/infra/",["@platform"])], "docs/a.md")','[]']],
 cx:"O(rules) per file.", say:"Reversing lets me stop at the first hit, because the last match wins."},
{id:"secret-scan", t:"Find leaked AWS keys in a diff", d:"Medium", l:"gitignore",
 en:"Scan unified diff text. Return <code>(file, key)</code> pairs for AWS access key IDs (<code>AKIA</code> plus 16 uppercase letters or digits) on <b>added</b> lines only. The file name comes from the <code>+++ b/...</code> line.",
 te:"Diff text ని scan చేయండి. <b>కొత్తగా add అయిన</b> lines లో మాత్రమే AWS access key ID (<code>AKIA</code> + 16 uppercase letters లేదా digits) వెతికి, <code>(file, key)</code> pairs return చేయండి. File పేరు <code>+++ b/...</code> line లో ఉంటుంది.",
 start:R`import re

def leaked_keys(diff):
    pass`,
 hints:["Remember the current file as you go.","Check for +++ before you check for +"],
 sol:R`import re

KEY = re.compile(r"\bAKIA[A-Z0-9]{16}\b")

def leaked_keys(diff):
    found, current = [], None
    for line in diff.splitlines():
        if line.startswith("+++ "):
            current = line[4:].removeprefix("b/")
        elif line.startswith("+"):
            found += [(current, k) for k in KEY.findall(line)]
    return found`,
 tests:[['leaked_keys("+++ b/config.py\\n+KEY = \'AKIAIOSFODNN7EXAMPLE\'\\n-OLD = \'AKIAAAAAAAAAAAAAAAAA\'")','[("config.py","AKIAIOSFODNN7EXAMPLE")]'],['leaked_keys("+++ b/a.py\\n+x = 1\\n+++ b/b.py\\n+k=\'AKIAIOSFODNN7EXAMPLE\'")','[("b.py","AKIAIOSFODNN7EXAMPLE")]'],['leaked_keys("")','[]']],
 cx:"O(n) in the diff size, one pass.", say:"Only added lines matter. A removed key is already in history, which is a separate problem."},
{id:"diff-stat", t:"Build git diff --stat", d:"Medium", l:"diff-read",
 en:"From unified diff text, return a dict of <code>file: (added, removed)</code>. Count <code>+</code> and <code>-</code> lines, but not the <code>+++</code> and <code>---</code> headers. Assume no code line itself starts with <code>++</code> or <code>--</code>.",
 te:"Diff text నుంచి <code>file: (added, removed)</code> dict return చేయండి. <code>+</code>, <code>-</code> lines లెక్కించండి, కానీ <code>+++</code>, <code>---</code> header lines లెక్కించవద్దు.",
 start:R`def diff_stat(diff):
    pass`,
 hints:["+++ b/file starts a new file.","Test for the longer prefix first."],
 sol:R`def diff_stat(diff):
    stats, current = {}, None
    for line in diff.splitlines():
        if line.startswith("+++ "):
            current = line[4:].removeprefix("b/")
            stats[current] = [0, 0]
        elif line.startswith("--- "):
            continue
        elif line.startswith("+"):
            stats[current][0] += 1
        elif line.startswith("-"):
            stats[current][1] += 1
    return {f: tuple(c) for f, c in stats.items()}`,
 tests:[['diff_stat("--- a/x.py\\n+++ b/x.py\\n@@ -1,2 +1,3 @@\\n a\\n-b\\n+c\\n+d\\n--- a/y.sql\\n+++ b/y.sql\\n@@ -1 +1 @@\\n-q")','{"x.py":(2,1),"y.sql":(0,1)}'],['diff_stat("")','{}']],
 cx:"O(n) time, O(files) space.", say:"It's a small state machine: the current file is the state."},
{id:"merge-base", t:"Find the merge base of two branches", d:"Hard", l:"diff-ranges",
 en:"The history is a dict of <code>commit: [parents]</code>. Return the best common ancestor of commits <code>a</code> and <code>b</code>: a common ancestor that is not itself an ancestor of another common one. Assume there is exactly one, or return None if they share nothing.",
 te:"History ఒక dict: <code>commit: [parents]</code>. <code>a</code>, <code>b</code> commits కి దగ్గరి common ancestor ని return చేయండి. అంటే, వేరే common ancestor కి ancestor కానిది. ఏదీ లేకపోతే None.",
 start:R`def merge_base(parents, a, b):
    pass`,
 hints:["Walk back from a and collect every ancestor, including a. Do the same for b.","Intersect the two sets, then drop any that is an ancestor of another."],
 sol:R`def ancestors(parents, start):
    seen, stack = set(), [start]
    while stack:
        c = stack.pop()
        if c not in seen:
            seen.add(c)
            stack.extend(parents.get(c, []))
    return seen

def merge_base(parents, a, b):
    common = ancestors(parents, a) & ancestors(parents, b)
    older = set()
    for c in common:
        older |= ancestors(parents, c) - {c}
    best = common - older
    return min(best) if best else None`,
 tests:[['merge_base({"A":[],"B":["A"],"C":["B"],"D":["C"],"E":["B"],"F":["E"]}, "D", "F")','"B"'],['merge_base({"A":[],"B":["A"],"C":["B"]}, "C", "B")','"B"'],['merge_base({"A":[],"X":[]}, "A", "X")','None'],['merge_base({"A":[],"B":["A"],"C":["A"],"M":["B","C"],"D":["C"]}, "M", "D")','"C"']],
 cx:"O(V × (V + E)) here. Real Git walks both sides by date and stops early.", say:"This is the B in main...feature, and the base of every three-way merge."},
{id:"topo-log", t:"Order commits like git log", d:"Hard", l:"internals",
 en:"Given <code>commit: [parents]</code>, return all commits so that every commit comes <b>before</b> its parents. When several are possible, choose the alphabetically largest first.",
 te:"<code>commit: [parents]</code> ఇస్తారు. ప్రతి commit తన parents కంటే <b>ముందు</b> వచ్చేలా order return చేయండి. ఒకటి కంటే ఎక్కువ choices ఉంటే, alphabet లో పెద్దది ముందు.",
 start:R`def topo_log(parents):
    pass`,
 hints:["This is topological sort. Count how many children each commit has.","Start with commits that have no children. After you output one, reduce its parents' counts."],
 sol:R`def topo_log(parents):
    children = {c: 0 for c in parents}
    for ps in parents.values():
        for p in ps:
            children[p] += 1
    ready = [c for c, n in children.items() if n == 0]
    out = []
    while ready:
        c = max(ready)
        ready.remove(c)
        out.append(c)
        for p in parents[c]:
            children[p] -= 1
            if children[p] == 0:
                ready.append(p)
    return out`,
 tests:[['topo_log({"A":[],"B":["A"],"C":["A"],"D":["B","C"]})','["D","C","B","A"]'],['topo_log({"A":[],"B":["A"]})','["B","A"]'],['topo_log({})','[]']],
 cx:"O(V² + E) as written. A heap for ready gives O((V + E) log V).", say:"It's the same algorithm as ordering Airflow tasks or Actions jobs."},
{id:"job-waves", t:"Which Actions jobs run together?", d:"Medium", l:"job-outputs",
 en:"Given <code>job: [needs]</code>, return waves: lists of jobs that can start at the same time, each sorted by name. Raise <code>ValueError</code> if there is a cycle.",
 te:"<code>job: [needs]</code> ఇస్తారు. ఒకేసారి start అయ్యే jobs ని waves గా (lists) return చేయండి, ప్రతి wave పేరు క్రమంలో. Cycle ఉంటే <code>ValueError</code> raise చేయండి.",
 start:R`def job_waves(needs):
    pass`,
 hints:["A job is ready when all its needs are done.","If nothing is ready but jobs remain, there is a cycle."],
 sol:R`def job_waves(needs):
    done, waves = set(), []
    left = dict(needs)
    while left:
        wave = sorted(j for j, n in left.items() if set(n) <= done)
        if not wave:
            raise ValueError("cycle")
        waves.append(wave)
        done.update(wave)
        for j in wave:
            del left[j]
    return waves`,
 tests:[['job_waves({"lint":[],"test":[],"build":["lint","test"],"deploy":["build"]})','[["lint","test"],["build"],["deploy"]]'],['job_waves({})','[]'],['_raises(lambda: job_waves({"a":["b"],"b":["a"]}))','"ValueError"']],
 cx:"O(waves × jobs). Kahn's algorithm gives O(V + E).", say:"needs builds a DAG. This also shows which jobs can run in parallel."},
{id:"matrix", t:"Expand an Actions matrix", d:"Medium", l:"matrix",
 en:"Given a matrix dict and an <code>exclude</code> list, return every combination as a list of dicts. Later keys vary fastest. Drop a combination when all the key/value pairs of any exclude entry match it.",
 te:"Matrix dict, <code>exclude</code> list ఇస్తారు. అన్ని combinations ని dicts list గా return చేయండి (చివరి key ముందుగా మారుతుంది). ఏదైనా exclude entry లోని అన్ని pairs match అయితే ఆ combination తీసేయండి.",
 start:R`def expand(matrix, exclude=()):
    pass`,
 hints:["itertools.product gives every combination.","Rebuild a dict with dict(zip(keys, values))."],
 sol:R`from itertools import product

def expand(matrix, exclude=()):
    keys = list(matrix)
    out = []
    for values in product(*matrix.values()):
        combo = dict(zip(keys, values))
        if not any(all(combo.get(k) == v for k, v in ex.items()) for ex in exclude):
            out.append(combo)
    return out`,
 tests:[['expand({"py":["3.10","3.11"],"spark":["3.5","4.0"]}, [{"py":"3.10","spark":"4.0"}])','[{"py":"3.10","spark":"3.5"},{"py":"3.11","spark":"3.5"},{"py":"3.11","spark":"4.0"}]'],['len(expand({"a":[1,2,3],"b":[1,2]}))','6'],['expand({"py":["3.11"]}, [{"py":"3.11"}])','[]']],
 cx:"O(product of sizes). This is why GitHub limits a matrix to 256 jobs.", say:"The number of jobs multiplies fast, so I check it before adding a dimension."},
{id:"webhook", t:"Verify a GitHub webhook signature", d:"Medium", l:"gh-api",
 en:"Your Lambda receives the raw body (bytes), the <code>X-Hub-Signature-256</code> header and the secret. The header is <code>sha256=</code> plus the HMAC-SHA256 hex digest. Return True only if it's valid. Return False when the header is None.",
 te:"మీ Lambda కి raw body (bytes), <code>X-Hub-Signature-256</code> header, secret వస్తాయి. Header అంటే <code>sha256=</code> + HMAC-SHA256 hex digest. సరైనదైతేనే True return చేయండి. Header None అయితే False.",
 start:R`import hmac, hashlib

def is_valid(body, header, secret):
    pass`,
 hints:["hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()","Compare with hmac.compare_digest, not =="],
 sol:R`import hmac, hashlib

def is_valid(body, header, secret):
    if not header:
        return False
    digest = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest("sha256=" + digest, header)`,
 tests:[['is_valid(b"Hello, World!", "sha256=757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17", "It\'s a Secret to Everybody")','True'],['is_valid(b"tampered", "sha256=757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17", "It\'s a Secret to Everybody")','False'],['is_valid(b"x", None, "s")','False']],
 cx:"O(body length).", say:"compare_digest takes constant time, so an attacker can't guess the signature from response times. I also hash the raw body, never re-dumped JSON."},
{id:"paginate", t:"Fetch every page with retries", d:"Medium", l:"gh-api",
 en:"<code>get(page)</code> returns <code>(status, items)</code>. Collect items from page 1 until a page comes back empty. On status 429 or 5xx, retry the same page, up to 3 tries in total, then raise <code>RuntimeError</code>. Raise it at once on any other non-200 status. No sleeping is needed here.",
 te:"<code>get(page)</code> అనేది <code>(status, items)</code> return చేస్తుంది. Page 1 నుంచి ఖాళీ page వచ్చేవరకు items సేకరించండి. 429 లేదా 5xx వస్తే అదే page ని మొత్తం 3 సార్ల వరకు ప్రయత్నించి, తర్వాత <code>RuntimeError</code> raise చేయండి. వేరే error అయితే వెంటనే raise చేయండి.",
 start:R`def fetch_all(get):
    pass`,
 hints:["An outer while loop for pages, an inner for loop for tries.","for ... else runs the else part only if there was no break."],
 sol:R`def fetch_all(get):
    out, page = [], 1
    while True:
        for attempt in range(3):
            status, items = get(page)
            if status == 200:
                break
            if status != 429 and status < 500:
                raise RuntimeError(f"HTTP {status}")
        else:
            raise RuntimeError("gave up after 3 tries")
        if not items:
            return out
        out.extend(items)
        page += 1`,
 tests:[['fetch_all(_fake([(200,[1,2]),(429,None),(200,[3]),(200,[])]))','[1,2,3]'],['_raises(lambda: fetch_all(_fake([(500,None)]*3)))','"RuntimeError"'],['_raises(lambda: fetch_all(_fake([(404,None),(200,[1]),(200,[])])))','"RuntimeError"']],
 cx:"O(pages) calls.", say:"In production I'd add exponential backoff with jitter and respect the Retry-After header."},
{id:"lcs-diff", t:"Write a mini git diff", d:"Hard", l:"diff-basics",
 en:"Given two lists of lines, return a line diff: <code>' x'</code> for unchanged, <code>'-x'</code> for removed, <code>'+x'</code> for added. Keep as many lines unchanged as possible. When there is a choice, show removals first.",
 te:"రెండు lists of lines ఇస్తారు. Diff return చేయండి: మారనిది <code>' x'</code>, తీసేసింది <code>'-x'</code>, కొత్తది <code>'+x'</code>. వీలైనన్ని lines మారకుండా ఉంచండి. Choice ఉంటే removal ముందు చూపండి.",
 start:R`def line_diff(old, new):
    pass`,
 hints:["This is Longest Common Subsequence.","L[i][j] = the LCS length of old[i:] and new[j:]. Fill it from the end, then walk from (0, 0)."],
 sol:R`def line_diff(old, new):
    n, m = len(old), len(new)
    L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            if old[i] == new[j]:
                L[i][j] = L[i + 1][j + 1] + 1
            else:
                L[i][j] = max(L[i + 1][j], L[i][j + 1])
    out, i, j = [], 0, 0
    while i < n or j < m:
        if i < n and j < m and old[i] == new[j]:
            out.append(" " + old[i]); i += 1; j += 1
        elif i < n and (j == m or L[i + 1][j] >= L[i][j + 1]):
            out.append("-" + old[i]); i += 1
        else:
            out.append("+" + new[j]); j += 1
    return out`,
 tests:[['line_diff(["a","b","c"],["a","x","c"])','[" a","-b","+x"," c"]'],['line_diff([],["a"])','["+a"]'],['line_diff(["a","b"],["b"])','["-a"," b"]'],['line_diff(["a"],["a"])','[" a"]']],
 cx:"O(n × m) time and space. Git's Myers algorithm is O((n + m) × d), which is fast when the files are similar.", say:"Diff is LCS. Lines in the LCS are context, and everything else is a plus or a minus."},
{id:"three-way", t:"Three-way merge of config keys", d:"Hard", l:"conflicts",
 en:"Merge two edited copies of a flat config dict using their common <code>base</code>. If only one side changed a key, take that side. If both made the same change, take it. If they differ, it's a conflict. Deleting a key is also a change. Return <code>(merged, sorted_conflict_keys)</code>. Leave conflicting keys out of <code>merged</code>.",
 te:"ఒకే <code>base</code> నుంచి మార్చిన రెండు config dicts ని merge చేయండి. ఒక వైపు మాత్రమే మారితే దాన్ని తీసుకోండి. రెండూ ఒకేలా మారితే సరే. వేరుగా మారితే conflict. Key delete చేయడం కూడా మార్పే. <code>(merged, sorted_conflict_keys)</code> return చేయండి.",
 start:R`def merge3(base, ours, theirs):
    pass`,
 hints:["Use a special MISSING object, so a missing key differs from None.","Four cases: o == t, o == b, t == b, else conflict."],
 sol:R`MISSING = object()

def merge3(base, ours, theirs):
    merged, conflicts = {}, []
    for k in base.keys() | ours.keys() | theirs.keys():
        b, o, t = (d.get(k, MISSING) for d in (base, ours, theirs))
        if o == t or t == b:
            value = o
        elif o == b:
            value = t
        else:
            conflicts.append(k)
            continue
        if value is not MISSING:
            merged[k] = value
    return merged, sorted(conflicts)`,
 tests:[['merge3({"w":5,"t":60},{"w":10,"t":60},{"w":5,"t":90})','({"w":10,"t":90},[])'],['merge3({"w":5},{"w":10},{"w":20})','({},["w"])'],['merge3({"a":1,"b":2},{"b":2},{"a":1,"b":2,"c":3})','({"b":2,"c":3},[])'],['merge3({"a":None},{},{"a":None})','({},[])'],['merge3({"a":1},{"a":2},{})','({},["a"])']],
 cx:"O(number of keys).", say:"This is exactly how Git merges. Without the base you can't tell who changed what."}
];

/* ===== workflow bug hunts ===== */
const BUGS = [
{t:"The AWS login fails", l:"oidc-aws", en:"The job stops with <i>Credentials could not be loaded</i>. What is missing?", te:"Job <i>Credentials could not be loaded</i> అని ఆగిపోతుంది. ఏమి మిస్ అయింది?",
 bad:R`permissions:
  contents: read
jobs:
  deploy:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/deploy
          aws-region: us-east-1`,
 good:R`permissions:
  contents: read
  id-token: write      # lets the job ask GitHub for an OIDC token`, why:"Without <code>id-token: write</code>, GitHub won't give the job an OIDC token, so AWS has nothing to check."},
{t:"The deploy runs before the tests finish", l:"job-outputs", en:"Broken code reached the dev bucket. Why?", te:"పాడైన code dev bucket కి వెళ్లిపోయింది. ఎందుకు?",
 bad:R`jobs:
  test:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - run: pytest -q
  deploy:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - run: aws s3 sync jobs/ s3://acme-glue-dev/`,
 good:R`  deploy:
    needs: test        # wait for test, and skip if it fails
    runs-on: ubuntu-24.04`, why:"Jobs run in parallel unless <code>needs</code> connects them."},
{t:"The file is missing in the second job", l:"cache-artifacts", en:"<code>deploy</code> says <i>dist/job.zip: No such file</i>, but <code>build</code> created it. Why?", te:"<code>build</code> job లో file తయారైంది, కానీ <code>deploy</code> లో <i>No such file</i> వస్తుంది. ఎందుకు?",
 bad:R`jobs:
  build:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - run: mkdir dist && zip -r dist/job.zip jobs/
  deploy:
    needs: build
    runs-on: ubuntu-24.04
    steps:
      - run: aws s3 cp dist/job.zip s3://acme-glue-dev/`,
 good:R`  # last step of build
      - uses: actions/upload-artifact@v7
        with: { name: pkg, path: dist/ }
  # first step of deploy
      - uses: actions/download-artifact@v8
        with: { name: pkg, path: dist/ }`, why:"Every job gets a brand-new machine. Pass files between jobs as artifacts."},
{t:"The changed-files check always fails", l:"diff-ranges", en:"<code>git diff origin/main...HEAD</code> fails with <i>no merge base</i>. Why?", te:"<code>git diff origin/main...HEAD</code> లో <i>no merge base</i> error వస్తుంది. ఎందుకు?",
 bad:R`steps:
  - uses: actions/checkout@v7
  - run: git diff --name-only origin/main...HEAD`,
 good:R`steps:
  - uses: actions/checkout@v7
    with:
      fetch-depth: 0     # full history, so the merge base exists`, why:"checkout downloads only the latest commit by default. Three-dot diff needs the shared history."},
{t:"A PR title can run commands", l:"actions-security", en:"This step works, but a security review rejected it. Why?", te:"ఈ step పనిచేస్తుంది, కానీ security review reject చేసింది. ఎందుకు?",
 bad:R`on: pull_request
jobs:
  title:
    runs-on: ubuntu-24.04
    steps:
      - run: echo "PR title is \${{ github.event.pull_request.title }}"`,
 good:R`      - env:
          TITLE: \${{ github.event.pull_request.title }}
        run: echo "PR title is $TITLE"`, why:"The title is pasted into the script as code. Someone can put a shell command in a PR title. Passing it through <code>env</code> keeps it as plain text."},
{t:"The nightly run never starts", l:"triggers", en:"The workflow is on branch <code>feature/dq</code> and should run at 6:30 AM India time. It never runs. Find two problems.", te:"Workflow <code>feature/dq</code> branch లో ఉంది, India time ఉదయం 6:30 కి run కావాలి. కానీ run అవ్వడం లేదు. రెండు తప్పులు కనుక్కోండి.",
 bad:R`# file lives only on feature/dq
on:
  schedule:
    - cron: "30 6 * * *"`,
 good:R`# 1. merge the file into the default branch (main)
# 2. cron is in UTC unless you add a timezone
on:
  schedule:
    - cron: "30 6 * * *"
      timezone: "Asia/Kolkata"`, why:"Schedules run only from the default branch. A cron time is UTC unless you add <code>timezone</code> (new in March 2026). Without it, write 01:00 UTC for 6:30 AM IST."},
{t:"Two deploys collide", l:"token-concurrency", en:"Two merges, one minute apart, ran Terraform apply at the same time. How do you stop that?", te:"ఒక నిమిషం తేడాతో జరిగిన రెండు merges వల్ల Terraform apply ఒకేసారి run అయింది. దీన్ని ఎలా ఆపాలి?",
 bad:R`jobs:
  apply:
    runs-on: ubuntu-24.04
    environment: prod
    steps:
      - run: terraform apply -auto-approve`,
 good:R`  apply:
    runs-on: ubuntu-24.04
    environment: prod
    concurrency:
      group: tf-prod
      cancel-in-progress: false   # queue, never kill an apply halfway`, why:"A concurrency group allows one run at a time. Don't cancel a running apply, because it can leave the state half changed."},
{t:"Any repo can use the prod role", l:"oidc-aws", en:"This IAM trust policy condition works. Why is it dangerous?", te:"ఈ IAM trust policy పనిచేస్తుంది. కానీ ఎందుకు ప్రమాదం?",
 bad:R`"Condition": {
  "StringLike": {
    "token.actions.githubusercontent.com:sub": "repo:*"
  }
}`,
 good:R`"Condition": {
  "StringEquals": {
    "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
    "token.actions.githubusercontent.com:sub": "repo:acme/orders-pipeline:environment:prod"
  }
}`, why:"<code>repo:*</code> trusts every repository on GitHub, including a stranger's. Name the exact repo and environment, and check <code>aud</code> too."}
];
BUGS.forEach(b => { b.bad = b.bad.replace(/\\\$/g,"$"); b.good = b.good.replace(/\\\$/g,"$"); });
const PY_HELP = R`
def _raises(f):
    try:
        f()
    except Exception as e:
        return type(e).__name__
    return "no error"
def _fake(replies):
    it = iter(replies)
    state = {"page": 0, "ok": True}
    def get(page):
        r = next(it)
        want = state["page"] + 1 if state["ok"] else state["page"]
        assert page == want, f"expected page {want}, got {page}"
        state["page"], state["ok"] = page, r[0] == 200
        return r
    return get
`;
if (typeof module !== "undefined") module.exports = {PROBLEMS, BUGS, PY_HELP};
