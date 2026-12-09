from lib import *

G = "Coding: files &amp; data engineering"

P("de-log-parse", G, "Parse a web log: status codes, top IPs, slow requests", "M",
  "From access-log lines, count requests per status code, find the top 2 IPs, and list requests slower than 500 ms. Skip malformed lines and count them.",
  io=[("Input", "'10.0.0.1 - - [09/Dec/2026:10:00:01 +0530] \"GET /api/orders HTTP/1.1\" 200 512 120ms' …"), ("Output", "status counts, top IPs, slow paths, bad line count")],
  sols=[S("optimal", "Compiled regex with named groups, one pass", '''
import re, io
from collections import Counter
LOG = io.StringIO("""10.0.0.1 - - [09/Dec/2026:10:00:01 +0530] "GET /api/orders HTTP/1.1" 200 512 120ms
10.0.0.2 - - [09/Dec/2026:10:00:02 +0530] "POST /api/orders HTTP/1.1" 500 128 950ms
10.0.0.1 - - [09/Dec/2026:10:00:03 +0530] "GET /api/users HTTP/1.1" 404 64 15ms
garbage line
10.0.0.3 - - [09/Dec/2026:10:00:04 +0530] "GET /api/orders HTTP/1.1" 200 2048 610ms
10.0.0.1 - - [09/Dec/2026:10:00:05 +0530] "GET /health HTTP/1.1" 200 2 1ms
""")
PAT = re.compile(r'(?P<ip>\\S+) \\S+ \\S+ \\[(?P<ts>[^\\]]+)\\] "(?P<method>\\w+) (?P<path>\\S+) [^"]*" '
                 r'(?P<status>\\d{3}) (?P<bytes>\\d+) (?P<ms>\\d+)ms')
status, ips, slow, bad = Counter(), Counter(), [], 0
for line in LOG:
    m = PAT.match(line)
    if not m:
        bad += 1
        continue
    status[m["status"]] += 1
    ips[m["ip"]] += 1
    if int(m["ms"]) > 500:
        slow.append((m["method"], m["path"], int(m["ms"])))
print(dict(status), ips.most_common(2), slow, "bad lines:", bad)
''', "O(lines)", "O(distinct keys)")],
  say_="“I stream the file line by line, match a compiled regex with named groups, update Counters, and count rather than crash on malformed lines, so I can alert if the bad-line rate jumps. Memory depends only on the number of distinct IPs and statuses, not file size.”")

P("de-csv-agg", G, "CSV group-by without pandas", "M",
  "Read <code>sales.csv</code> (region, product, qty, price) and write <code>summary.csv</code> with revenue per region, sorted by revenue descending. Treat bad numbers as errors to report, not crash.",
  sols=[S("optimal", "csv.DictReader → dict accumulate → csv.writer", '''
import csv
with open("sales.csv", "w", newline="") as f:
    f.write("region,product,qty,price\\nSouth,tea,10,2.5\\nNorth,coffee,5,4\\nSouth,coffee,2,4\\nNorth,tea,x,2.5\\nEast,tea,4,2.5\\n")
revenue, errors = {}, []
with open("sales.csv", newline="") as f:
    for line_no, row in enumerate(csv.DictReader(f), start=2):
        try:
            amt = int(row["qty"]) * float(row["price"])
        except ValueError:
            errors.append(line_no)
            continue
        revenue[row["region"]] = revenue.get(row["region"], 0) + amt
with open("summary.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["region", "revenue"])
    for region, rev in sorted(revenue.items(), key=lambda kv: -kv[1]):
        w.writerow([region, f"{rev:.2f}"])
print(open("summary.csv").read().strip())
print("bad lines:", errors)
''', "O(rows + regions log regions)", "O(regions)")])

P("de-flatten-json", G, "Flatten nested JSON into columns", "M",
  "Flatten nested dicts into dotted keys; lists of scalars become joined strings, lists of dicts get an index. (The pre-step before loading API JSON into a table.)",
  io=[("Input", "{'id': 1, 'customer': {'name': 'Sai', 'address': {'city': 'HYD'}}, 'tags': ['a', 'b'], 'items': [{'sku': 'A1'}, {'sku': 'B2'}]}"), ("Output", "{'id': 1, 'customer.name': 'Sai', 'customer.address.city': 'HYD', 'tags': 'a|b', 'items.0.sku': 'A1', 'items.1.sku': 'B2'}")],
  sols=[S("better", "Recursion", '''
def flatten(obj, parent="", sep="."):
    out = {}
    for k, v in obj.items():
        key = f"{parent}{sep}{k}" if parent else k
        if isinstance(v, dict):
            out.update(flatten(v, key, sep))
        elif isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
            for i, item in enumerate(v):
                out.update(flatten(item, f"{key}{sep}{i}", sep))
        elif isinstance(v, list):
            out[key] = "|".join(map(str, v))
        else:
            out[key] = v
    return out
doc = {"id": 1, "customer": {"name": "Sai", "address": {"city": "HYD"}}, "tags": ["a", "b"],
       "items": [{"sku": "A1"}, {"sku": "B2"}], "meta": {}}
print(flatten(doc))
''', "O(total fields)", "O(depth)"),
  S("alt", "Explode list of items into rows instead (one row per item)", '''
doc = {"order_id": 9, "cust": "Sai", "items": [{"sku": "A1", "qty": 2}, {"sku": "B2", "qty": 1}]}
rows = [{"order_id": doc["order_id"], "cust": doc["cust"], **item} for item in doc.get("items") or [{}]]
print(rows)
''', "O(items)", "O(items)", why="Which shape is right depends on the target table: wide columns for one-to-one fields, one row per item for one-to-many (like Spark's explode).")],
  say_="“I walk the structure recursively building dotted keys. The real design question is lists: arrays of scalars can be joined or kept as an array column, while arrays of objects usually become their own child table or are exploded to one row per element, which is what explode does in Spark.”")

P("de-dedupe-latest", G, "Keep the latest record per key (CDC dedupe)", "M",
  "Change events for the same id arrive several times. Keep only the newest version of each id by <code>updated_at</code>; on equal timestamps keep the later event in the input. Drop ids whose latest op is DELETE.",
  io=[("Input", "events with id, op, updated_at"), ("Output", "latest surviving record per id")],
  sols=[S("brute", "Sort and take the last per key", '''
events = [
    {"id": 1, "op": "I", "name": "Sai",  "updated_at": "2026-12-01T10:00"},
    {"id": 2, "op": "I", "name": "Ravi", "updated_at": "2026-12-01T10:05"},
    {"id": 1, "op": "U", "name": "Sai K", "updated_at": "2026-12-02T09:00"},
    {"id": 3, "op": "I", "name": "Asha", "updated_at": "2026-12-02T09:30"},
    {"id": 2, "op": "D", "name": "Ravi", "updated_at": "2026-12-03T08:00"},
    {"id": 1, "op": "U", "name": "Sai Kumar", "updated_at": "2026-12-02T09:00"},
]
latest = {}
for e in sorted(events, key=lambda e: e["updated_at"]):   # stable: ties keep input order
    latest[e["id"]] = e
print([(e["id"], e["name"]) for e in latest.values() if e["op"] != "D"])
''', "O(n log n)", "O(k)"),
  S("optimal", "One pass, compare timestamps", '''
events = [
    {"id": 1, "op": "I", "name": "Sai",  "updated_at": "2026-12-01T10:00"},
    {"id": 2, "op": "I", "name": "Ravi", "updated_at": "2026-12-01T10:05"},
    {"id": 1, "op": "U", "name": "Sai K", "updated_at": "2026-12-02T09:00"},
    {"id": 3, "op": "I", "name": "Asha", "updated_at": "2026-12-02T09:30"},
    {"id": 2, "op": "D", "name": "Ravi", "updated_at": "2026-12-03T08:00"},
    {"id": 1, "op": "U", "name": "Sai Kumar", "updated_at": "2026-12-02T09:00"},
]
latest = {}
for e in events:
    cur = latest.get(e["id"])
    if cur is None or e["updated_at"] >= cur["updated_at"]:    # >= : later event wins ties
        latest[e["id"]] = e
print(sorted((k, v["name"]) for k, v in latest.items() if v["op"] != "D"))
''', "O(n)", "O(k)", why="ISO-8601 strings in the same format and zone compare correctly as strings; otherwise parse them first.")],
  say_="“It's the Python version of ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC) = 1. One pass with a dict keyed by id, replacing when the event is newer. I decide the tie-break explicitly, ideally with a sequence number from the source like the log position, and apply deletes after picking the latest version.”")

P("de-join", G, "Join two datasets in Python (hash join)", "M",
  "Join orders to customers on <code>customer_id</code>: inner join and left join (missing customers get None). Do it without nested loops.",
  sols=[S("brute", "Nested loop join", '''
customers = [{"id": 1, "name": "Sai"}, {"id": 2, "name": "Ravi"}]
orders = [{"oid": 10, "cid": 1, "amt": 50}, {"oid": 11, "cid": 3, "amt": 20}, {"oid": 12, "cid": 1, "amt": 70}]
inner = [{**o, "name": c["name"]} for o in orders for c in customers if o["cid"] == c["id"]]
print(inner)
''', "O(n·m)", "O(result)"),
  S("optimal", "Build a dict on the smaller side, probe with the bigger", '''
customers = [{"id": 1, "name": "Sai"}, {"id": 2, "name": "Ravi"}]
orders = [{"oid": 10, "cid": 1, "amt": 50}, {"oid": 11, "cid": 3, "amt": 20}, {"oid": 12, "cid": 1, "amt": 70}]
by_id = {c["id"]: c for c in customers}                       # build
inner = [{**o, "name": by_id[o["cid"]]["name"]} for o in orders if o["cid"] in by_id]
left = [{**o, "name": by_id.get(o["cid"], {}).get("name")} for o in orders]
anti = [o["oid"] for o in orders if o["cid"] not in by_id]    # orders with unknown customers
print(inner); print(left); print("orphans:", anti)
''', "O(n + m)", "O(m)", why="Exactly how a database hash join or Spark broadcast join works: hash the small table, stream the big one.")],
  fu=[("Customers can have duplicate ids?", "Map id → list of customers and emit one row per match, like SQL does; or dedupe first if duplicates are a data bug."),
      ("Neither side fits in memory?", "Sort both by key and merge (sort-merge join), or hash-partition both into N files by key and join partition by partition. Or use Spark.")])

P("de-schema-validate", G, "Validate records against a schema", "M",
  "Validate each record against a schema of required fields, types and simple rules. Split into good rows and a reject list with reasons, like a data-quality step before loading.",
  sols=[S("optimal", "Schema as data, one function", '''
SCHEMA = {
    "id":     {"type": int, "required": True},
    "email":  {"type": str, "required": True, "check": lambda v: "@" in v},
    "amount": {"type": (int, float), "required": False, "check": lambda v: v >= 0},
}
def validate(rec):
    errs = []
    for field, rule in SCHEMA.items():
        if field not in rec or rec[field] is None:
            if rule["required"]: errs.append(f"{field}: missing")
            continue
        v = rec[field]
        if not isinstance(v, rule["type"]) or isinstance(v, bool):
            errs.append(f"{field}: bad type {type(v).__name__}")
        elif "check" in rule and not rule["check"](v):
            errs.append(f"{field}: failed check")
    extra = rec.keys() - SCHEMA.keys()
    if extra: errs.append(f"unexpected: {sorted(extra)}")
    return errs
records = [{"id": 1, "email": "a@x.com", "amount": 10.5}, {"id": "2", "email": "bx.com"},
           {"email": "c@x.com", "amount": -1, "debug": True}, {"id": 4, "email": "d@x.com", "amount": None}]
good, bad = [], []
for r in records:
    e = validate(r)
    (bad.append((r, e)) if e else good.append(r))
print(len(good), "good")
for _, errs in bad:
    print(errs)
''', "O(rows·fields)", "O(rows)")],
  say_="“I keep the rules as data so adding a field is one line, collect all errors per record instead of stopping at the first, and route bad rows to a quarantine location with the reasons. In production I'd use pydantic or Great Expectations/Deequ, but the logic is the same.”")

P("de-big-file", G, "Process a file bigger than memory", "M",
  "Compute the total and the number of distinct users from a 50 GB CSV on a machine with 4 GB RAM. Show line streaming, fixed-size chunk reading, and what to do when the distinct set itself is too big.",
  sols=[S("optimal", "Stream lines; keep only aggregates", '''
import csv
with open("events.csv", "w", newline="") as f:           # a small stand-in file
    w = csv.writer(f); w.writerow(["user", "amount"])
    for i in range(100_000): w.writerow([f"u{i % 731}", i % 50])
total, users = 0, set()
with open("events.csv", newline="") as f:
    for row in csv.DictReader(f):                          # one row in memory at a time
        total += int(row["amount"])
        users.add(row["user"])
print(total, len(users))
''', "O(rows)", "O(distinct users)"),
  S("alt", "Binary chunks (no line structure, or to hash/copy files)", '''
import hashlib
def read_chunks(path, size=1024 * 1024):
    with open(path, "rb") as f:
        while chunk := f.read(size):
            yield chunk
h = hashlib.md5()
for c in read_chunks("events.csv"):
    h.update(c)
print(len(h.hexdigest()), "char md5 computed in 1 MB chunks")
''', "O(bytes)", "O(chunk)"),
  S("better", "Distinct set too big: hash-partition to disk, or approximate", '''
import os, zlib
N = 8
os.makedirs("parts", exist_ok=True)
outs = [open(f"parts/p{i}.txt", "w") for i in range(N)]
with open("events.csv") as f:
    next(f)
    for line in f:
        user = line.split(",", 1)[0]
        outs[zlib.crc32(user.encode()) % N].write(user + "\\n")   # same user -> same part
for o in outs: o.close()
print(sum(len(set(open(f"parts/p{i}.txt").read().split())) for i in range(N)))
''', "O(rows)", "O(distinct / N)", why="Each partition fits in memory on its own. For an estimate, HyperLogLog gives distinct counts within about 1–2% using kilobytes.")],
  say_="“Never read() the whole file: iterate line by line, or read fixed-size binary chunks, and keep only aggregates. If an aggregate like a distinct set is too big, I hash-partition keys into files so each part fits, or accept an approximate count. And if this is a regular job, it belongs in Spark or Athena rather than one Python process.”")

P("de-diff", G, "Compare two snapshots: inserts, updates, deletes", "M",
  "Given yesterday's and today's extracts (lists of dicts keyed by id), produce the inserted, updated (with changed columns) and deleted ids. This drives SCD and CDC loads.",
  sols=[S("brute", "Nested lookups in lists", '''
old = [{"id": 1, "city": "KVL", "tier": "A"}, {"id": 2, "city": "HYD", "tier": "B"}, {"id": 3, "city": "BLR", "tier": "A"}]
new = [{"id": 1, "city": "HYD", "tier": "A"}, {"id": 3, "city": "BLR", "tier": "A"}, {"id": 4, "city": "CHN", "tier": "C"}]
ins = [n["id"] for n in new if not any(o["id"] == n["id"] for o in old)]
print(ins)
''', "O(n·m)", "O(1)"),
  S("optimal", "Index both by id, set operations on keys", '''
old = [{"id": 1, "city": "KVL", "tier": "A"}, {"id": 2, "city": "HYD", "tier": "B"}, {"id": 3, "city": "BLR", "tier": "A"}]
new = [{"id": 1, "city": "HYD", "tier": "A"}, {"id": 3, "city": "BLR", "tier": "A"}, {"id": 4, "city": "CHN", "tier": "C"}]
o = {r["id"]: r for r in old}; n = {r["id"]: r for r in new}
inserted = sorted(n.keys() - o.keys())
deleted = sorted(o.keys() - n.keys())
updated = {k: {c: (o[k][c], n[k][c]) for c in n[k] if o[k].get(c) != n[k][c]}
           for k in sorted(o.keys() & n.keys()) if o[k] != n[k]}
print("inserted", inserted, "deleted", deleted, "updated", updated)
''', "O(n + m)", "O(n + m)", why="For wide rows, compare a hash of the non-key columns (e.g. md5 of a canonical JSON) instead of every column.")])

P("de-scd2", G, "Apply SCD Type 2 in plain Python", "H",
  "Maintain a customer dimension with history. For each incoming record: if new, insert as current; if attributes changed, close the current row (end_date = load_date − 1 day, is_current = False) and insert a new current row; if unchanged, do nothing.",
  sols=[S("optimal", "Index current rows by business key", '''
from datetime import date, timedelta
HIGH = date(9999, 12, 31)
dim = [{"sk": 1, "cid": 101, "city": "KVL", "start": date(2026, 1, 1), "end": HIGH, "current": True},
       {"sk": 2, "cid": 102, "city": "HYD", "start": date(2026, 1, 1), "end": HIGH, "current": True}]
incoming = [{"cid": 101, "city": "HYD"}, {"cid": 102, "city": "HYD"}, {"cid": 103, "city": "BLR"}]

def apply_scd2(dim, incoming, load_date, tracked=("city",)):
    current = {r["cid"]: r for r in dim if r["current"]}
    next_sk = max((r["sk"] for r in dim), default=0) + 1
    for rec in incoming:
        cur = current.get(rec["cid"])
        if cur and all(cur[c] == rec[c] for c in tracked):
            continue                                   # no change
        if cur:                                        # close the old version
            cur["end"], cur["current"] = load_date - timedelta(days=1), False
        dim.append({"sk": next_sk, "cid": rec["cid"], **{c: rec[c] for c in tracked},
                    "start": load_date, "end": HIGH, "current": True})
        next_sk += 1
    return dim

for r in apply_scd2(dim, incoming, date(2026, 12, 9)):
    print(r["sk"], r["cid"], r["city"], r["start"], r["end"], r["current"])
''', "O(dim + incoming)", "O(current rows)")],
  say_="“I index the current rows by business key, compare only the tracked attributes, close the old version with end_date the day before the load and insert a new current row with a new surrogate key. Rerunning with the same input changes nothing, so it's idempotent. In the lake I'd do the same with an Iceberg MERGE.”")

P("de-paginate", G, "Paginate an API with a generator", "M",
  "An API returns pages with <code>items</code> and a <code>next_token</code>. Write a generator that yields every item across pages, retries a failed page, and stops cleanly.",
  sols=[S("optimal", "while loop over tokens, yield from each page", '''
import time
PAGES = {None: {"items": [1, 2], "next_token": "t2"},
         "t2": {"items": [3, 4], "next_token": "t3"},
         "t3": {"items": [5], "next_token": None}}
failures = {"t2": 1}                       # page t2 fails once
def fake_api(token):
    if failures.get(token, 0) > 0:
        failures[token] -= 1
        raise TimeoutError("timeout")
    return PAGES[token]

def fetch_all(call, max_retries=3):
    token = None
    while True:
        for attempt in range(max_retries):
            try:
                page = call(token)
                break
            except TimeoutError:
                time.sleep(0.01 * 2 ** attempt)
        else:
            raise RuntimeError(f"page {token} failed {max_retries} times")
        yield from page["items"]
        token = page.get("next_token")
        if not token:
            return
print(list(fetch_all(fake_api)))
''', "O(items)", "O(page)")],
  say_="“A generator hides the paging: callers just loop over items. Each page gets retries with backoff, and the loop ends when there's no next token. boto3 has the same idea built in with paginators, like get_paginator('list_objects_v2').”")

P("de-s3-keys", G, "Parse S3 keys and partition values", "E",
  "From S3 keys like <code>raw/orders/year=2026/month=12/day=09/part-0001.parquet</code>, extract the table, the partition dict and the file name; then list the latest partition.",
  sols=[S("pythonic", "split and a dict comprehension", '''
keys = ["raw/orders/year=2026/month=12/day=09/part-0001.parquet",
        "raw/orders/year=2026/month=12/day=10/part-0000.parquet",
        "raw/orders/year=2026/month=11/day=30/part-0003.parquet"]
def parse(key):
    parts = key.split("/")
    parts_kv = dict(p.split("=", 1) for p in parts if "=" in p)
    return {"table": parts[1], **parts_kv, "file": parts[-1]}
rows = [parse(k) for k in keys]
print(rows[0])
latest = max(rows, key=lambda r: (r["year"], r["month"], r["day"]))
print("latest:", latest["year"], latest["month"], latest["day"])
''', "O(keys)", "O(keys)")],
  trap="Comparing partition values as strings works only when they are zero-padded (<code>month=09</code>, not <code>month=9</code>). Otherwise convert to int.")

P("de-parallel-io", G, "Download many files in parallel", "M",
  "Fetch 20 S3 objects (simulated) concurrently with a thread pool, collect results and failures, and keep the original order of keys.",
  sols=[S("optimal", "ThreadPoolExecutor.map / as_completed", '''
import time, random
from concurrent.futures import ThreadPoolExecutor, as_completed
def get_object(key):
    time.sleep(0.05)                        # network wait
    if key.endswith("13.json"):
        raise IOError("AccessDenied")
    return len(key)
keys = [f"raw/file_{i}.json" for i in range(20)]
t0 = time.perf_counter()
results, errors = {}, {}
with ThreadPoolExecutor(max_workers=10) as pool:
    futures = {pool.submit(get_object, k): k for k in keys}
    for fut in as_completed(futures):
        k = futures[fut]
        try:
            results[k] = fut.result()
        except Exception as e:
            errors[k] = str(e)
ordered = [results.get(k) for k in keys]
print(len(results), "ok,", errors, f"in ~{time.perf_counter() - t0:.1f}s (serial would be ~1.0s)")
''', "O(n / workers) wall time", "O(n)")],
  say_="“S3 downloads are I/O-bound, so threads work despite the GIL. I submit tasks, collect with as_completed so one failure doesn't stop the rest, record errors per key, and restore order by key at the end. boto3 clients are thread-safe, so one client can be shared.”")

P("de-null-report", G, "Data-quality profile: nulls, distinct, min/max per column", "M",
  "For a list of records, report per column: null count, null %, distinct count, min and max (ignoring nulls).",
  sols=[S("optimal", "One pass, per-column accumulators", '''
rows = [{"id": 1, "city": "HYD", "amt": 10.5}, {"id": 2, "city": None, "amt": 3.0},
        {"id": 3, "city": "KVL", "amt": None}, {"id": 4, "city": "HYD", "amt": 7.25}]
cols = {}
for r in rows:
    for c, v in r.items():
        s = cols.setdefault(c, {"nulls": 0, "values": set(), "min": None, "max": None})
        if v is None:
            s["nulls"] += 1
            continue
        s["values"].add(v)
        s["min"] = v if s["min"] is None else min(s["min"], v)
        s["max"] = v if s["max"] is None else max(s["max"], v)
n = len(rows)
print(f"{'column':8}{'nulls':>6}{'null%':>7}{'distinct':>9}  min .. max")
for c, s in cols.items():
    print(f"{c:8}{s['nulls']:>6}{s['nulls'] / n:>7.0%}{len(s['values']):>9}  {s['min']} .. {s['max']}")
''', "O(rows·cols)", "O(distinct values)")])

P("de-sessionize", G, "Sessionise click events (30-minute gap)", "H",
  "Events per user arrive unsorted. A new session starts when the gap from the user's previous event exceeds 30 minutes. Return each user's sessions with start, end and event count.",
  sols=[S("optimal", "Sort by (user, time), then one pass", '''
from datetime import datetime, timedelta
from itertools import groupby
raw = [("u1", "10:00"), ("u2", "10:05"), ("u1", "10:20"), ("u1", "11:10"), ("u2", "10:40"), ("u1", "11:15"), ("u2", "11:20")]
events = sorted((u, datetime.strptime(f"2026-12-09 {t}", "%Y-%m-%d %H:%M")) for u, t in raw)
GAP = timedelta(minutes=30)
for user, evs in groupby(events, key=lambda e: e[0]):
    sessions, prev = [], None
    for _, ts in evs:
        if prev is None or ts - prev > GAP:
            sessions.append([ts, ts, 0])          # start, end, count
        s = sessions[-1]
        s[1], s[2] = ts, s[2] + 1
        prev = ts
    print(user, [(a.strftime("%H:%M"), b.strftime("%H:%M"), n) for a, b, n in sessions])
''', "O(n log n)", "O(n)")],
  say_="“Sort by user and time, then walk each user's events: if the gap from the previous event is over 30 minutes, start a new session. It's the Python version of the lag → flag → running sum pattern from SQL and Spark.”")

P("de-reconcile", G, "Reconcile source and target counts and totals", "M",
  "After a load, compare per-day row counts and amount totals between the source extract and the target table; report missing days and mismatches beyond a tolerance.",
  sols=[S("optimal", "Aggregate both sides into dicts, compare keys", '''
from collections import defaultdict
src = [("2026-12-07", 100.0), ("2026-12-07", 50.0), ("2026-12-08", 20.0), ("2026-12-09", 5.0)]
tgt = [("2026-12-07", 100.0), ("2026-12-07", 50.0), ("2026-12-08", 19.0)]
def agg(rows):
    d = defaultdict(lambda: [0, 0.0])
    for day, amt in rows:
        d[day][0] += 1; d[day][1] += amt
    return d
s, t = agg(src), agg(tgt)
for day in sorted(s.keys() | t.keys()):
    sc, sa = s.get(day, [0, 0.0]); tc, ta = t.get(day, [0, 0.0])
    status = "OK" if sc == tc and abs(sa - ta) < 0.01 else "MISMATCH"
    print(day, f"rows {sc}/{tc}", f"amount {sa}/{ta}", status)
''', "O(n + m)", "O(days)")])

P("de-db-load", G, "Load rows into a database safely (idempotent batch upsert)", "M",
  "Load a batch into a table so that re-running the job doesn't create duplicates: stage, then upsert, in one transaction, with batched inserts and bound parameters. (sqlite3 here; the same pattern applies to PostgreSQL with <code>ON CONFLICT</code> or Redshift <code>MERGE</code>.)",
  sols=[S("brute", "Row-by-row INSERT (slow, duplicates on rerun)", '''
import sqlite3
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE orders (id INTEGER, amount REAL)")
batch = [(1, 10.0), (2, 20.0)]
for _ in range(2):                         # simulate a rerun
    for r in batch:
        conn.execute(f"INSERT INTO orders VALUES ({r[0]}, {r[1]})")   # also injection-prone
    conn.commit()
print(conn.execute("SELECT count(*) FROM orders").fetchone())
''', "O(n) round trips", "O(1)"),
  S("optimal", "executemany into staging + upsert in one transaction", '''
import sqlite3
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, amount REAL, updated TEXT)")
def load(conn, rows, load_ts):
    with conn:                                                   # one transaction
        conn.execute("CREATE TEMP TABLE IF NOT EXISTS stg (id INTEGER, amount REAL)")
        conn.execute("DELETE FROM stg")
        conn.executemany("INSERT INTO stg VALUES (?, ?)", rows)
        conn.execute("""
            INSERT INTO orders (id, amount, updated)
            SELECT id, amount, ? FROM stg WHERE true
            ON CONFLICT(id) DO UPDATE SET amount = excluded.amount, updated = excluded.updated
        """, (load_ts,))
load(conn, [(1, 10.0), (2, 20.0)], "2026-12-09")
load(conn, [(2, 25.0), (3, 30.0)], "2026-12-10")                 # rerun-safe, updates id 2
load(conn, [(2, 25.0), (3, 30.0)], "2026-12-10")
print(conn.execute("SELECT * FROM orders ORDER BY id").fetchall())
''', "O(n)", "O(n)")],
  say_="“I batch with executemany into a staging table and upsert into the target inside one transaction, so the load is atomic and idempotent: reruns update rather than duplicate. Values are always bound parameters. On Redshift the same idea is COPY into staging then MERGE.”")
