from lib import *

G = "Core Python"

L("t-files", G, "Files, CSV, JSON and pathlib", f"""
<p class="lede">Reading and writing files the right way, the csv and json modules, and pathlib.</p>
<h2>open() modes</h2>
{table([["Mode", "Meaning"],
["<code>'r'</code>", "Read text (default). Error if the file doesn't exist."],
["<code>'w'</code>", "Write text, <b>truncating</b> the file (creates it if missing)."],
["<code>'a'</code>", "Append to the end."],
["<code>'x'</code>", "Create; error if it already exists."],
["<code>'b'</code>", "Binary, added to others: <code>'rb'</code>, <code>'wb'</code>."],
["<code>'+'</code>", "Read and write: <code>'r+'</code>, <code>'w+'</code>."]])}
{code('''
with open("people.txt", "w", encoding="utf-8") as f:
    f.write("Sai,Hyderabad\\nRavi,Kavali\\n")
    f.writelines(["Asha,Chennai\\n"])
with open("people.txt", encoding="utf-8") as f:
    print(f.readline().strip())     # one line
    print(f.read().splitlines())    # the rest
with open("people.txt", encoding="utf-8") as f:
    for line_no, line in enumerate(f, 1):   # lazy: one line at a time
        print(line_no, line.rstrip("\\n").split(","))
''', "Write, read, iterate lines")}
{note("warn", "Always pass encoding", "The default encoding depends on the OS (cp1252 on some Windows machines). Use <code>encoding='utf-8'</code> to make jobs portable. For files with a BOM use <code>'utf-8-sig'</code>.")}
<h2>csv module</h2>
{code('''
import csv
rows = [{"id": 1, "name": "Sai, K", "amount": 120.5}, {"id": 2, "name": 'Ravi "R"', "amount": 80}]
with open("orders.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "name", "amount"])
    w.writeheader(); w.writerows(rows)
print(open("orders.csv").read())
with open("orders.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        print(r["name"], float(r["amount"]))     # csv gives strings: convert yourself
''', "DictWriter quotes commas and quotes for you")}
<p>Never split CSV lines with <code>line.split(',')</code>: quoted fields may contain commas. Use <code>newline=''</code> when opening CSV files so the module controls line endings.</p>
<h2>json module</h2>
{code('''
import json
from datetime import date
record = {"id": 7, "tags": ["a", "b"], "active": True, "score": None}
s = json.dumps(record)                  # Python -> JSON string
print(s, type(s))
print(json.loads(s)["tags"])            # JSON string -> Python
print(json.dumps(record, indent=2, sort_keys=True))
with open("r.json", "w") as f: json.dump(record, f)    # file versions: dump / load
with open("r.json") as f: print(json.load(f) == record)
print(json.dumps({"d": date(2026, 12, 9)}, default=str))   # non-JSON types need default
''', "dumps/loads (strings) vs dump/load (files)")}
{table([["Python", "JSON"],
["dict", "object"], ["list, tuple", "array"], ["str", "string"], ["int, float", "number"], ["True / False", "true / false"], ["None", "null"]])}
{code('''
import json
lines = ['{"id": 1, "v": 10}', '{"id": 2, "v": 20}']   # JSON Lines: one object per line
with open("events.jsonl", "w") as f:
    f.write("\\n".join(lines))
with open("events.jsonl") as f:
    print(sum(json.loads(l)["v"] for l in f))
''', "JSON Lines (common in S3 and Firehose)")}
<h2>pathlib</h2>
{code('''
from pathlib import Path
base = Path("data") / "raw" / "2026-12-09"
base.mkdir(parents=True, exist_ok=True)
(base / "a.csv").write_text("x\\n1\\n")
(base / "b.json").write_text("{}")
for p in sorted(base.glob("*.csv")):
    print(p, p.name, p.stem, p.suffix, p.parent.name, p.exists())
print(Path("s3_key/part-0001.snappy.parquet").suffixes)
''', "Paths as objects")}
{say("“I always open files with a with block and an explicit encoding, iterate line by line for big files, and use the csv module rather than split because of quoted commas. json.loads and json.dumps work with strings, load and dump with files, and non-JSON types like dates need a default handler. For paths I use pathlib; for S3 I use boto3 and stream the body instead of downloading everything.”")}
{qa([
("Difference between read(), readline() and readlines()?", "read() returns the whole file as one string; readline() one line; readlines() a list of all lines (all in memory). For big files, iterate the file object directly."),
("How do you read a file from S3 in Python?", "<code>boto3.client('s3').get_object(Bucket=..., Key=...)['Body']</code> is a stream; use <code>.iter_lines()</code> or <code>.read()</code> for small objects. For CSV/Parquet at scale, use pandas/pyarrow with s3fs, awswrangler, or Spark."),
("What is the difference between w and a?", "w truncates the file first; a keeps it and appends.")])}
""")

L("t-regex", G, "Regular expressions", f"""
<p class="lede">Enough regex to extract, validate and clean text in a coding round.</p>
{code('''
import re
log = "2026-12-09 10:15:02 ERROR [orders] id=123 took 250ms; 2026-12-09 10:16:40 INFO [users] id=9 took 30ms"
print(re.findall(r"\\d{4}-\\d{2}-\\d{2}", log))           # all dates
print(re.findall(r"id=(\\d+)", log))                      # groups: only the captured part
m = re.search(r"(\\w+) \\[(\\w+)\\]", log)                  # first match anywhere
print(m.group(0), m.group(1), m.group(2))
print(re.match(r"ERROR", log), bool(re.match(r"\\d{4}", log)))   # match: only at the start
print(re.sub(r"\\d+ms", "<t>", log)[:60])
print(re.split(r"[;,]\\s*", "a, b;c"))
''', "findall, search, match, sub, split")}
{code('''
import re
p = re.compile(r"(?P<level>ERROR|WARN|INFO) \\[(?P<svc>\\w+)\\]")
for m in p.finditer("ERROR [orders] x INFO [users] y"):
    print(m["level"], m["svc"], m.span())
email = re.compile(r"^[\\w.+-]+@[\\w-]+\\.[\\w.-]+$")
print([bool(email.match(e)) for e in ["sai@citius.tech", "bad@", "a.b+c@x.co.in"]])
print(re.findall(r"<.+>", "<a><b>"), re.findall(r"<.+?>", "<a><b>"))   # greedy vs lazy
print(re.sub(r"[^A-Za-z0-9 ]", "", "Hello, World! #2026"))
print(re.findall(r"\\bcat\\b", "cat concat cat."), re.IGNORECASE == re.I)
''', "Named groups, compile, greedy vs lazy, word boundaries")}
{table([["Pattern", "Matches"],
["<code>.</code>", "Any character except newline"],
["<code>\\d \\w \\s</code>", "Digit, word char [A-Za-z0-9_], whitespace (capitals negate: \\D \\W \\S)"],
["<code>* + ? {m,n}</code>", "0+, 1+, 0 or 1, between m and n (add ? for lazy)"],
["<code>^ $ \\b</code>", "Start, end, word boundary"],
["<code>[abc] [^abc] (a|b)</code>", "Set, negated set, alternation"],
["<code>( ) (?P&lt;name&gt; ) (?: )</code>", "Capture, named capture, non-capturing group"]])}
{say("“I use raw strings for patterns, re.search to find a match anywhere, re.match only at the start, and re.fullmatch to validate a whole string. findall returns just the groups when the pattern has groups. I compile patterns used in loops, prefer named groups for readability, and remember quantifiers are greedy unless I add a question mark.”")}
{qa([
("search vs match vs fullmatch?", "match checks only at the beginning, search scans the whole string, fullmatch requires the entire string to match."),
("Why use r'' raw strings for regex?", "So backslashes reach the regex engine unchanged: '\\\\b' vs r'\\b'. In a normal string '\\b' is a backspace character."),
("Is regex the right tool to parse JSON or CSV?", "No; use json and csv modules. Regex is for patterns inside text fields and logs.")])}
""")

L("t-db", G, "Databases from Python: DB-API, JDBC and ODBC", f"""
<p class="lede">How Python talks to databases, what JDBC and ODBC are, parameterised queries, transactions, batching, pooling, and how it looks in Glue and Spark.</p>
<h2>The three names</h2>
{table([["Term", "What it is", "In Python"],
["<b>DB-API 2.0 (PEP 249)</b>", "Python's standard interface for database drivers: <code>connect()</code>, <code>cursor()</code>, <code>execute()</code>, <code>fetch*()</code>, <code>commit()</code>, <code>rollback()</code>, <code>close()</code>.", "sqlite3 (built in), psycopg2/psycopg 3 (PostgreSQL), redshift_connector, pymysql, oracledb, pyodbc"],
["<b>JDBC</b>", "Java Database Connectivity: the Java API for databases. Drivers are .jar files; URLs look like <code>jdbc:postgresql://host:5432/db</code>.", "Used by Spark and Glue (JVM). From plain Python via JayDeBeApi + JPype (rare)."],
["<b>ODBC</b>", "Open Database Connectivity: a language-neutral C API with OS-level drivers (DSNs).", "pyodbc, turbodbc; common for SQL Server, Snowflake, Athena ODBC."]])}
<h2>DB-API in practice (runs here with sqlite3)</h2>
{code('''
import sqlite3
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT, amount REAL)")
rows = [(1, "Sai", 120.0), (2, "Ravi", 80.5), (3, "Sai", 40.0)]
cur.executemany("INSERT INTO orders VALUES (?, ?, ?)", rows)     # batched insert
conn.commit()
cur.execute("SELECT customer, SUM(amount) FROM orders WHERE amount > ? GROUP BY customer ORDER BY 1", (50,))
print(cur.fetchall())
print([d[0] for d in cur.description])          # column names
cur.execute("SELECT * FROM orders ORDER BY id")
print(cur.fetchone(), cur.fetchmany(2))
conn.close()
''', "connect → cursor → execute → fetch → commit → close")}
<h2>Parameterised queries stop SQL injection</h2>
{code('''
import sqlite3
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (name TEXT)"); conn.execute("INSERT INTO users VALUES ('sai'), ('ravi')")
evil = "x' OR '1'='1"
unsafe = f"SELECT count(*) FROM users WHERE name = '{evil}'"     # NEVER build SQL with f-strings
print("unsafe:", conn.execute(unsafe).fetchone())
print("safe:  ", conn.execute("SELECT count(*) FROM users WHERE name = ?", (evil,)).fetchone())
''', "Let the driver bind values")}
{table([["Driver", "Placeholder style (paramstyle)"],
["sqlite3", "<code>?</code> (qmark) or <code>:name</code>"],
["psycopg2 / psycopg 3, redshift_connector, pymysql", "<code>%s</code> or <code>%(name)s</code> (format / pyformat)"],
["oracledb", "<code>:1</code> or <code>:name</code>"],
["pyodbc", "<code>?</code>"]])}
<p>Table and column names can't be parameters. If they come from input, check them against an allow-list (or use <code>psycopg2.sql.Identifier</code>).</p>
<h2>Transactions and context managers</h2>
{code('''
import sqlite3
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY)")
try:
    with conn:                                   # commits on success, rolls back on exception
        conn.execute("INSERT INTO t VALUES (1)")
        conn.execute("INSERT INTO t VALUES (1)")   # duplicate key
except sqlite3.IntegrityError as e:
    print("rolled back:", e)
print(conn.execute("SELECT count(*) FROM t").fetchone())
''', "All or nothing")}
<h2>PostgreSQL / Redshift from Python (pattern, not run here)</h2>
{code('''
import json, boto3, psycopg2
from psycopg2.extras import execute_values

secret = json.loads(boto3.client("secretsmanager").get_secret_value(SecretId="prod/pg")["SecretString"])
with psycopg2.connect(host=secret["host"], dbname="sales", user=secret["username"],
                      password=secret["password"], connect_timeout=10) as conn:
    with conn.cursor() as cur:
        execute_values(cur, "INSERT INTO stage.orders (id, amount) VALUES %s", rows, page_size=1000)
        cur.execute("SELECT count(*) FROM stage.orders WHERE load_dt = %s", (load_dt,))
        print(cur.fetchone()[0])
# the with block on a psycopg2 connection commits or rolls back; it does NOT close it
conn.close()

# server-side cursor: stream a huge result without loading it all
with psycopg2.connect(dsn) as conn, conn.cursor(name="big") as cur:
    cur.itersize = 10_000
    cur.execute("SELECT * FROM events")
    for row in cur:
        process(row)
''', "psycopg2 with Secrets Manager, batching and streaming", run=False)}
{note("dots", "Bulk loads: don't INSERT millions of rows", "For Redshift, write files to S3 and run <code>COPY</code>; for PostgreSQL, use <code>COPY FROM STDIN</code> (<code>cursor.copy_expert</code>). Row-by-row inserts are slow and costly. The Redshift Data API (<code>boto3.client('redshift-data')</code>) runs SQL without managing connections, which suits Lambda.")}
<h2>JDBC in Spark and Glue</h2>
{code('''
df = (spark.read.format("jdbc")
      .option("url", "jdbc:postgresql://pg.internal:5432/sales")
      .option("dbtable", "public.orders")              # or .option("query", "select ...")
      .option("user", user).option("password", pwd)
      .option("driver", "org.postgresql.Driver")
      .option("partitionColumn", "id").option("lowerBound", 1)
      .option("upperBound", 10_000_000).option("numPartitions", 8)   # 8 parallel queries
      .option("fetchsize", 10_000)
      .load())
(df.write.format("jdbc").option("url", url).option("dbtable", "public.orders_copy")
   .option("batchsize", 5000).mode("append").save())

# Glue: use a Glue connection (VPC, secret) and parallel reads with hashfield/hashpartitions
dyf = glueContext.create_dynamic_frame.from_catalog(
    database="sales_db", table_name="public_orders",
    additional_options={"hashfield": "id", "hashpartitions": "8"})
''', "spark.read.format('jdbc') and Glue connections", run=False)}
{note("warn", "lowerBound and upperBound don't filter rows", "They only decide the partition ranges. Rows outside them still land in the first or last partition, which can create skew.")}
<h2>Connection pooling</h2>
<p>Opening a connection costs a network round trip, TLS and authentication. Long-running services keep a pool: <code>psycopg2.pool.SimpleConnectionPool</code>, SQLAlchemy's engine (pools by default), or a server-side pooler like <b>RDS Proxy</b> or PgBouncer. In Lambda, create the connection <b>outside the handler</b> so warm invocations reuse it, and use RDS Proxy to avoid exhausting database connections.</p>
{say("“Python database drivers follow DB-API 2.0: connect, get a cursor, execute with bound parameters, fetch, then commit or roll back. I never format values into SQL strings because of injection; the driver binds them. JDBC is Java's equivalent, which is what Spark and Glue use: I set partitionColumn, bounds and numPartitions for parallel reads and fetchsize to cut round trips. ODBC is the language-neutral C version that pyodbc uses. For bulk loads I stage to S3 and COPY instead of inserting rows, keep credentials in Secrets Manager, and reuse or pool connections.”")}
{qa([
("What is a cursor?", "An object that executes statements and walks through results. Client-side cursors fetch the whole result; named (server-side) cursors stream it in batches."),
("fetchone vs fetchmany vs fetchall?", "One row (or None), up to n rows, all remaining rows. fetchall on a huge table can run out of memory."),
("How do you connect Python to a JDBC-only database?", "Prefer a native Python driver. If only a JDBC driver exists, JayDeBeApi with JPype loads the .jar into a JVM from Python; in Spark/Glue use the JDBC data source."),
("What is autocommit?", "Each statement commits immediately. DB-API connections start a transaction implicitly, so you must commit() unless autocommit is on. DDL like VACUUM in PostgreSQL needs autocommit."),
("How do you make loads idempotent?", "Load into a staging table, then MERGE or delete-and-insert by key or partition inside one transaction, so reruns don't duplicate rows.")])}
""")

L("t-concurrency", G, "Concurrency: GIL, threads, processes and asyncio", f"""
<p class="lede">A favourite senior question: what the GIL is, and which tool to pick for I/O-bound vs CPU-bound work.</p>
<h2>The GIL in one paragraph</h2>
<p>In standard CPython, the <b>Global Interpreter Lock</b> lets only one thread execute Python bytecode at a time. Threads still help for <b>I/O-bound</b> work (network, S3, databases, files), because the GIL is released while waiting. For <b>CPU-bound</b> pure-Python work, threads don't speed things up; use processes, or libraries that release the GIL (NumPy, pandas internals, Spark). Python 3.13 added an experimental <b>free-threaded</b> build without the GIL, and 3.14 made it officially supported, but it is a separate build and not the default (Lambda's 3.14 runtime does not enable it).</p>
{table([["Tool", "Best for", "Notes"],
["<code>threading</code> / <code>ThreadPoolExecutor</code>", "I/O-bound: many S3 GETs, API calls, DB queries", "Shared memory, cheap; protect shared state with locks"],
["<code>multiprocessing</code> / <code>ProcessPoolExecutor</code>", "CPU-bound: parsing, hashing, compression in pure Python", "Separate interpreters, each with its own GIL; data is pickled between processes"],
["<code>asyncio</code>", "Thousands of concurrent network calls", "Single thread, cooperative; needs async libraries (aiohttp, aiobotocore)"],
["Spark / Glue / EMR", "Data that doesn't fit one machine", "Scale out instead of up"]])}
{code('''
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch(key):
    time.sleep(0.2)              # stands in for an S3 or API call (I/O wait)
    return key, len(key)

keys = [f"raw/file_{i}.json" for i in range(8)]
t0 = time.perf_counter()
serial = [fetch(k) for k in keys]
t1 = time.perf_counter()
with ThreadPoolExecutor(max_workers=8) as pool:
    futures = [pool.submit(fetch, k) for k in keys]
    results = [f.result() for f in as_completed(futures)]
t2 = time.perf_counter()
print(f"serial {t1 - t0:.1f}s, threads {t2 - t1:.1f}s, same results: {sorted(results) == sorted(serial)}")
''', "Threads overlap I/O waits")}
{code('''
from concurrent.futures import ProcessPoolExecutor

def cpu_heavy(n):
    return sum(i * i for i in range(n))

if __name__ == "__main__":                 # required with processes on Windows/macOS (spawn)
    with ProcessPoolExecutor() as pool:
        print(list(pool.map(cpu_heavy, [5_000_000] * 4)))
''', "Processes for CPU-bound work (run as a script)", run=False)}
{code('''
import asyncio, time
async def call_api(i):
    await asyncio.sleep(0.2)                # non-blocking wait
    return i * 10
async def main():
    return await asyncio.gather(*(call_api(i) for i in range(10)))
t0 = time.perf_counter()
print(asyncio.run(main()), f"{time.perf_counter() - t0:.1f}s")
''', "asyncio: 10 waits overlap on one thread")}
{code('''
import threading
counter = 0
lock = threading.Lock()
def add():
    global counter
    for _ in range(100_000):
        with lock:                 # without the lock, += is not atomic
            counter += 1
threads = [threading.Thread(target=add) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print(counter)
''', "Race conditions and locks")}
{say("“The GIL means one thread runs Python bytecode at a time in CPython, so threads help with I/O-bound work, where they mostly wait, but not with CPU-bound Python code. For I/O like listing and downloading thousands of S3 objects I use a ThreadPoolExecutor or asyncio; for CPU-heavy pure-Python work I use a ProcessPoolExecutor; and when the data outgrows one machine I move it to Spark. Shared mutable state between threads needs a Lock or, better, a Queue.”")}
{qa([
("Is the GIL removed in Python 3.13?", "Only in the optional free-threaded build (python3.13t), which was experimental. 3.14 made that build officially supported. The default CPython still has the GIL."),
("Process vs thread?", "A process has its own memory and interpreter; a thread shares memory with others in its process. Processes are isolated and parallel but cost more to start and communicate."),
("What is a race condition?", "When the result depends on the timing of threads touching shared data, like two threads doing counter += 1 (read, add, write) at once."),
("How many threads for I/O work?", "Measure. For S3 or HTTP calls, 8–64 workers is a common start. boto3 clients are thread-safe and can be shared by the threads; boto3 sessions are not, so don't share a session.")])}
""")

L("t-stdlib", G, "Standard library power tools", f"""
<p class="lede">collections, itertools, functools, heapq, bisect and operator: knowing these turns 15 lines into 2.</p>
<h2>collections</h2>
{code('''
from collections import Counter, defaultdict, deque, OrderedDict, ChainMap, namedtuple
c = Counter("banana")
print(c, c.most_common(1), c + Counter("an"), list(c.elements())[:4])
dd = defaultdict(int); dd["x"] += 1; print(dict(dd))
q = deque([1, 2, 3], maxlen=3); q.append(4); q.appendleft(0); q.rotate(1); print(q)
od = OrderedDict(a=1, b=2); od.move_to_end("a"); print(list(od))
defaults = {"env": "dev", "retries": 3}; overrides = {"env": "prod"}
print(ChainMap(overrides, defaults)["env"], ChainMap(overrides, defaults)["retries"])
''', "Counter, defaultdict, deque, OrderedDict, ChainMap")}
<h2>itertools</h2>
{code('''
import itertools as it
print(list(it.chain([1, 2], (3,), "ab")))
print(list(it.islice(it.count(10, 5), 4)))              # lazy slice of an infinite iterator
print(list(it.accumulate([1, 2, 3, 4])))                 # running total
print(list(it.combinations("abc", 2)), len(list(it.permutations("abc"))))
print(list(it.product([0, 1], repeat=2)))
print(list(it.zip_longest("ab", [1, 2, 3], fillvalue="-")))
data = sorted(["apple", "avocado", "banana", "blueberry", "cherry"], key=lambda w: w[0])
print({k: list(g) for k, g in it.groupby(data, key=lambda w: w[0])})   # input must be sorted by the key
print(list(it.batched(range(7), 3)))                     # 3.12+
''', "chain, islice, count, accumulate, combinations, product, groupby, batched")}
{note("warn", "groupby only groups consecutive items", "Sort by the same key first, or use a defaultdict(list) when you don't want to sort.")}
<h2>functools and operator</h2>
{code('''
from functools import partial, reduce, cmp_to_key, total_ordering, lru_cache
from operator import itemgetter, attrgetter, mul
int_from_bin = partial(int, base=2)
print(int_from_bin("1011"), reduce(mul, [1, 2, 3, 4]))
nums = [3, 30, 34, 5, 9]                       # largest number by concatenation
print("".join(sorted(map(str, nums), key=cmp_to_key(lambda a, b: (b + a > a + b) - (b + a < a + b)))))
rows = [{"n": "b", "v": 2}, {"n": "a", "v": 2}, {"n": "c", "v": 1}]
print([r["n"] for r in sorted(rows, key=itemgetter("v", "n"))])
''', "partial, reduce, cmp_to_key, itemgetter")}
<h2>heapq and bisect</h2>
{code('''
import heapq, bisect
scores = [40, 10, 95, 60, 75]
print(heapq.nlargest(2, scores), heapq.nsmallest(2, scores))
h = []
for s in scores: heapq.heappush(h, s)
print(heapq.heappop(h), h[0])                  # min-heap
sorted_ts = [10, 20, 30, 40]
print(bisect.bisect_left(sorted_ts, 25), bisect.bisect_right(sorted_ts, 30))
bisect.insort(sorted_ts, 25); print(sorted_ts)
''', "Top-k and binary search")}
{say("“For counting I reach for Counter, for grouping defaultdict(list), for queues deque, and for top-k heapq.nlargest, which is O(n log k) instead of sorting everything. itertools gives me lazy building blocks like chain, islice and groupby, remembering that groupby needs sorted input. functools gives lru_cache for memoising, partial for pre-filling arguments and cmp_to_key when a sort needs a comparison function.”")}
""")

L("t-modules", G, "Modules, packages, imports and environments", f"""
<p class="lede">What happens on import, <code>if __name__ == "__main__"</code>, packages, and virtual environments. (The Python Engineering guide on the site covers packaging, uv and Poetry in depth.)</p>
{code('''
import math                     # module
from math import sqrt, pi       # names from a module
import datetime as dt           # alias
from collections import *       # avoid: pollutes the namespace
print(sqrt(16), round(pi, 2), dt.date(2026, 1, 1).year, Counter("aa"))
import sys
print(type(sys.modules["math"]), "math" in sys.modules)   # modules are cached after the first import
''', "Import forms")}
<h2>__name__ == "__main__"</h2>
{code('''
# etl.py
def run(date):
    print("running for", date)

if __name__ == "__main__":      # true only when run as a script: python etl.py
    run("2026-12-09")           # not executed when another module does `import etl`
''', "Script vs importable module", run=False)}
{table([["Term", "Meaning"],
["Module", "One .py file."],
["Package", "A folder of modules, usually with <code>__init__.py</code> (runs on import, can expose a public API)."],
["Absolute vs relative import", "<code>from mypkg.utils import x</code> vs <code>from .utils import x</code> (relative works only inside packages)."],
["<code>sys.path</code>", "Where Python looks for imports: the script's folder, PYTHONPATH, site-packages."],
["Circular import", "a imports b and b imports a; fix by moving shared code to a third module or importing inside a function."],
["Virtual environment", "<code>python -m venv .venv</code>: an isolated set of packages per project. Pin versions in requirements.txt or a lock file (uv.lock, poetry.lock)."],
["<code>__all__</code>", "List of names exported by <code>from module import *</code>."]])}
{say("“A module is a file, a package is a folder of modules with an __init__.py. Imports are cached in sys.modules, so module code runs once. I guard script entry points with if __name__ == '__main__' so the file can also be imported in tests. Each project gets its own virtual environment with pinned dependencies; for Glue I ship extra packages with --additional-python-modules or a wheel, and for Lambda as a layer or container image.”")}
""")

L("t-logging-testing", G, "Logging, type hints and testing", f"""
<p class="lede">Production habits that interviewers probe for at the 6-year level.</p>
<h2>logging instead of print</h2>
{code('''
import logging, sys
logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                    format="%(levelname)s %(name)s: %(message)s", force=True)
log = logging.getLogger("orders_job")
log.debug("hidden: below INFO")
log.info("loaded %d rows from %s", 1200, "s3://raw/orders")    # lazy % formatting
try:
    1 / 0
except ZeroDivisionError:
    log.exception("transform failed")       # ERROR + traceback
''', "Levels: DEBUG < INFO < WARNING < ERROR < CRITICAL")}
<h2>Type hints</h2>
{code('''
from typing import Optional, Callable, TypedDict, Iterator, Any
class Order(TypedDict):
    id: int
    amount: float
def total(orders: list[Order], fx: Optional[float] = None) -> float:
    return sum(o["amount"] for o in orders) * (fx or 1.0)
def read(path: str | None = None) -> Iterator[str]:          # X | Y needs 3.10+
    yield from ["a", "b"]
handler: Callable[[dict[str, Any]], bool] = lambda e: "id" in e
print(total([{"id": 1, "amount": 2.5}], fx=2), list(read()), handler({"id": 1}))
''', "Optional, Union with |, TypedDict, Callable, Iterator")}
<h2>pytest in two minutes</h2>
{code('''
# transform.py
def clean_amount(s: str) -> float:
    return round(float(s.replace(",", "").strip() or 0), 2)

# test_transform.py
import pytest
from transform import clean_amount

@pytest.mark.parametrize("raw, expected", [("1,234.567", 1234.57), (" 5 ", 5.0), ("", 0.0)])
def test_clean_amount(raw, expected):
    assert clean_amount(raw) == expected

def test_bad_value():
    with pytest.raises(ValueError):
        clean_amount("abc")

@pytest.fixture
def sample_rows(tmp_path):
    p = tmp_path / "in.csv"; p.write_text("id,amount\\n1,10\\n")
    return p
''', "Plain asserts, parametrize, raises, fixtures (run with: pytest -q)", run=False)}
{code('''
from unittest.mock import patch, MagicMock
import json
def get_config(client, key):
    return json.loads(client.get_object(Bucket="cfg", Key=key)["Body"].read())
fake = MagicMock()
fake.get_object.return_value = {"Body": MagicMock(read=lambda: b'{"env": "test"}')}
print(get_config(fake, "app.json"))
fake.get_object.assert_called_once_with(Bucket="cfg", Key="app.json")
print("mock verified")
''', "Mocking an S3 client")}
{say("“In jobs I log with the logging module, never print, so levels and formats are configurable and CloudWatch gets structured lines; log.exception inside except keeps the traceback. I add type hints and run mypy or pyright in CI, and test transforms with pytest using parametrize for edge cases, fixtures for sample files and unittest.mock or moto to fake AWS calls.”")}
""")

L("t-pandas", G, "pandas essentials asked in Python rounds", f"""
<p class="lede">Some “Python” rounds allow pandas. Know the core operations, and know that a vanilla-Python round usually means no pandas.</p>
{code('''
import io
import pandas as pd
csv = io.StringIO("""order_id,customer,city,amount,order_date
1,Sai,Hyderabad,120.5,2026-12-01
2,Ravi,Kavali,80,2026-12-01
3,Sai,Hyderabad,,2026-12-02
4,Asha,Chennai,200,2026-12-03
4,Asha,Chennai,200,2026-12-03
""")
df = pd.read_csv(csv, parse_dates=["order_date"])
print(df.shape, list(df.dtypes.astype(str)))
df = df.drop_duplicates()
df["amount"] = df["amount"].fillna(0)
print(df[df["amount"] > 100][["order_id", "customer"]].to_string(index=False))
print(df.groupby("customer", as_index=False)["amount"].sum().sort_values("amount", ascending=False).to_string(index=False))
''', "read_csv, drop_duplicates, fillna, filter, groupby")}
{code('''
import pandas as pd
orders = pd.DataFrame({"cid": [1, 2, 2, 3], "amt": [10, 20, 5, 7]})
cust = pd.DataFrame({"cid": [1, 2, 4], "name": ["Sai", "Ravi", "Kiran"]})
print(orders.merge(cust, on="cid", how="left").to_string(index=False))
orders["rank"] = orders.groupby("cid")["amt"].rank(method="dense", ascending=False).astype(int)
print(orders.to_string(index=False))
print(orders.assign(big=lambda d: d["amt"] > 8).pivot_table(index="cid", columns="big", values="amt", aggfunc="sum", fill_value=0).to_string())
''', "merge, groupby rank, pivot_table")}
{table([["Question", "Answer"],
["apply vs vectorised?", "Vectorised column operations run in C and are 10–100× faster than <code>apply</code> with a Python function. Use <code>np.where</code>, <code>.str</code>, <code>.dt</code> accessors."],
["Big CSV?", "<code>pd.read_csv(path, chunksize=100_000)</code> returns an iterator of DataFrames; or use pyarrow/Polars, or Spark."],
["loc vs iloc?", "<code>loc</code> selects by labels/boolean masks; <code>iloc</code> by integer positions."],
["SettingWithCopyWarning?", "Writing to a slice that may be a copy. pandas 3 makes Copy-on-Write the default, so chained assignment no longer modifies the original; use <code>df.loc[mask, 'col'] = v</code>."],
["pandas in Glue/Lambda?", "Fine for small data; awswrangler (AWS SDK for pandas) reads/writes S3, Athena and Redshift. For large data use Spark."]])}
{note("dots", "Version note", "Outputs here come from pandas 3.0. pandas 2.x prints the same values; dtype names for strings may differ (object vs str).")}
{say("“If pandas is allowed, I read with explicit dtypes and parse_dates, use vectorised operations instead of apply, groupby with agg for aggregations and merge for joins, and chunksize for files that don't fit in memory. But in a pure-Python round I solve the same group-by with a defaultdict, which is what pandas does conceptually.”")}
""")

L("t-new", G, "What's new in Python 3.8 to 3.14", f"""
<p class="lede">Interviewers like “what's new in recent Python?”. Name a few features per version, and know which runtime your platform uses.</p>
{table([["Version", "Headline features"],
["3.8", "Walrus <code>:=</code>, positional-only params <code>/</code>, <code>f'{x=}'</code> debugging"],
["3.9", "Dict merge <code>|</code> and <code>|=</code>, <code>str.removeprefix/removesuffix</code>, <code>zoneinfo</code>, <code>list[int]</code> generics without typing"],
["3.10", "<code>match</code>/<code>case</code>, <code>int | None</code> type unions, parenthesised context managers, <code>zip(strict=True)</code>, much better error messages"],
["3.11", "10–60% faster CPython, <code>ExceptionGroup</code> and <code>except*</code>, <code>tomllib</code>, fine-grained error locations, <code>Self</code> type"],
["3.12", "f-strings can nest any quotes (PEP 701), <code>type</code> alias statement, <code>itertools.batched</code>, <code>datetime.utcnow()</code> deprecated"],
["3.13", "New interactive REPL, experimental free-threaded build (no GIL) and experimental JIT, <code>copy.replace()</code>"],
["3.14", "Free-threaded build officially supported, template strings <code>t'...'</code>, deferred evaluation of annotations, <code>compression.zstd</code>, multiple interpreters in the stdlib"]])}
{code('''
print(f"{2 + 3=}")
cfg = {"a": 1} | {"b": 2}
print(cfg, "report.csv".removesuffix(".csv"))
for a, b in zip([1, 2], "xy", strict=True): print(a, b)
from itertools import batched
print(list(batched("abcdefg", 3)))
import copy
from dataclasses import dataclass
@dataclass(frozen=True)
class Cfg: env: str; retries: int
print(copy.replace(Cfg("dev", 3), env="prod"))         # 3.13+
''', "A few of them running")}
{table([["Platform", "Python version"],
["AWS Glue 5.0 / 5.1", "3.11"],
["AWS Glue 6.0", "3.13"],
["AWS Glue 4.0", "3.10"],
["AWS Lambda", "Managed runtimes up to 3.14 (free-threading not enabled)"],
["EMR 7.x", "3.9 by default on Amazon Linux 2023 images; others can be installed"]])}
{say("“Recent versions brought structural pattern matching in 3.10, a big speed-up plus exception groups in 3.11, more flexible f-strings and itertools.batched in 3.12, and an optional free-threaded build in 3.13 that became officially supported in 3.14. Our Glue 5 jobs run 3.11, so I can use match and except* there, but not batched, which needs 3.12.”")}
""")
