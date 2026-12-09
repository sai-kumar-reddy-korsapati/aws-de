from lib import *

G = "Coding: sets &amp; dicts"

P("d-word-count", G, "Word count", "E",
  "Count each word in a text, case-insensitive, ignoring punctuation. Return the top 3. The “hello world” of data engineering.",
  io=[("Input", "'Spark is fast. Python is easy; Spark is everywhere!'"), ("Output", "[('is', 3), ('spark', 2), then one word with count 1 (depends on the tie rule)]")],
  sols=[S("brute", "Plain dict with if/else", '''
import string
text = "Spark is fast. Python is easy; Spark is everywhere!"
counts = {}
for w in text.lower().translate(str.maketrans("", "", string.punctuation)).split():
    if w in counts:
        counts[w] += 1
    else:
        counts[w] = 1
print(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:3])
''', "O(n + k log k)", "O(k)"),
  S("pythonic", "re + Counter", '''
import re
from collections import Counter
text = "Spark is fast. Python is easy; Spark is everywhere!"
c = Counter(re.findall(r"\\w+", text.lower()))
print(c.most_common(3))
''', "O(n + k log k)", "O(k)", why="most_common keeps first-seen order for ties ('fast' before 'python').")],
  say_="“I normalise case and strip punctuation, then count with a dict or Counter in one pass. most_common(k) gives the top k. For a file too big for memory I'd stream it line by line into the Counter; for terabytes I'd do the same group-by in Spark.”",
  fu=[("Count words in a 20 GB file?", "Iterate the file line by line and update a Counter; memory is bounded by the number of distinct words. If even that is too big, hash words into N partitions on disk, count each partition, or use Spark: <code>df.groupBy('word').count()</code>.")])

P("d-sort-by-value", G, "Sort a dict by value (and by key)", "E",
  "Sort a dict of product → sales by value descending; then by key.",
  io=[("Input", "{'tea': 30, 'coffee': 50, 'juice': 30, 'milk': 10}"), ("Output", "{'coffee': 50, 'juice': 30, 'tea': 30, 'milk': 10}")],
  sols=[S("pythonic", "sorted on items()", '''
sales = {"tea": 30, "coffee": 50, "juice": 30, "milk": 10}
print(dict(sorted(sales.items(), key=lambda kv: (-kv[1], kv[0]))))
print(dict(sorted(sales.items())))                 # by key
print(max(sales, key=sales.get), sorted(sales, key=sales.get)[:2])
''', "O(k log k)", "O(k)")],
  say_="“A dict itself isn't sorted, but it keeps insertion order, so I sort its items with a key and rebuild a dict. For value descending with ties by key, the key is (-value, key).”")

P("d-invert", G, "Invert a dict (values may repeat)", "E",
  "Swap keys and values. If several keys share a value, collect them in a list.",
  io=[("Input", "{'a': 1, 'b': 2, 'c': 1}"), ("Output", "{1: ['a', 'c'], 2: ['b']}")],
  sols=[S("brute", "Comprehension (loses keys when values repeat)", '''
d = {"a": 1, "b": 2, "c": 1}
print({v: k for k, v in d.items()})
''', "O(n)", "O(n)"),
  S("optimal", "defaultdict(list)", '''
from collections import defaultdict
d = {"a": 1, "b": 2, "c": 1}
inv = defaultdict(list)
for k, v in d.items():
    inv[v].append(k)
print(dict(inv))
''', "O(n)", "O(n)")])

P("d-from-lists", G, "Build a dict from two lists", "E",
  "Combine a list of column names and a list of values into a dict; then turn a list of rows into a list of dicts.",
  io=[("Input", "['id', 'name'], [7, 'Sai']"), ("Output", "{'id': 7, 'name': 'Sai'}")],
  sols=[S("brute", "Index loop", '''
cols, vals = ["id", "name"], [7, "Sai"]
d = {}
for i in range(len(cols)):
    d[cols[i]] = vals[i]
print(d)
''', "O(n)", "O(n)"),
  S("pythonic", "dict(zip(...))", '''
cols = ["id", "name", "city"]
rows = [(1, "Sai", "HYD"), (2, "Ravi", "KVL")]
print(dict(zip(cols, rows[0])))
print([dict(zip(cols, r)) for r in rows])
print(dict(zip(cols, [1, "Sai"])))                       # zip stops at the shorter list
try:
    dict(zip(cols, [1, "Sai"], strict=True))             # 3.10+: fail loudly instead
except ValueError as e:
    print("ValueError:", e)
''', "O(n)", "O(n)")])

P("d-merge", G, "Merge dicts and add values for common keys", "E",
  "Merge two dicts of counts so common keys add up. Then do a deep merge of nested configs.",
  io=[("Input", "{'a': 1, 'b': 2}, {'b': 3, 'c': 4}"), ("Output", "{'a': 1, 'b': 5, 'c': 4}")],
  sols=[S("brute", "Loop with get", '''
a, b = {"a": 1, "b": 2}, {"b": 3, "c": 4}
out = dict(a)
for k, v in b.items():
    out[k] = out.get(k, 0) + v
print(out, a | b, {**a, **b})              # | and ** keep the RIGHT value, they don't add
''', "O(n + m)", "O(n + m)"),
  S("pythonic", "Counter addition", '''
from collections import Counter
print(dict(Counter({"a": 1, "b": 2}) + Counter({"b": 3, "c": 4})))
''', "O(n + m)", "O(n + m)", why="Counter + drops keys whose total is zero or negative; use <code>c.update(other)</code> to keep them."),
  S("alt", "Deep merge for nested configs", '''
def deep_merge(base, override):
    out = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out
base = {"spark": {"executors": 4, "memory": "8g"}, "env": "dev"}
prod = {"spark": {"executors": 20}, "env": "prod"}
print(deep_merge(base, prod))
''', "O(total keys)", "O(total keys)")])

P("d-top-k", G, "Top-k frequent elements", "M",
  "Return the k most frequent values.",
  io=[("Input", "[1, 1, 1, 2, 2, 3, 4, 4, 4, 4], k = 2"), ("Output", "[4, 1]")],
  sols=[S("better", "Count, then sort", '''
from collections import Counter
nums = [1, 1, 1, 2, 2, 3, 4, 4, 4, 4]
c = Counter(nums)
print([x for x, _ in sorted(c.items(), key=lambda kv: -kv[1])[:2]], [x for x, _ in c.most_common(2)])
''', "O(n + k' log k')", "O(k')", why="k' = distinct values."),
  S("optimal", "Heap of size k, or bucket by count", '''
import heapq
from collections import Counter
nums = [1, 1, 1, 2, 2, 3, 4, 4, 4, 4]
c = Counter(nums)
print(heapq.nlargest(2, c, key=c.get))
buckets = [[] for _ in range(len(nums) + 1)]       # index = frequency
for x, f in c.items(): buckets[f].append(x)
print([x for f in range(len(buckets) - 1, 0, -1) for x in buckets[f]][:2])
''', "O(n log k) / O(n)", "O(n)")])

P("d-group-anagrams", G, "Group anagrams", "M",
  "Group words that are anagrams of each other.",
  io=[("Input", "['eat', 'tea', 'tan', 'ate', 'nat', 'bat']"), ("Output", "[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]")],
  sols=[S("brute", "Compare every pair", '''
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups, used = [], set()
for i, w in enumerate(words):
    if i in used: continue
    g = [w]
    for j in range(i + 1, len(words)):
        if j not in used and sorted(words[j]) == sorted(w):
            g.append(words[j]); used.add(j)
    groups.append(g)
print(groups)
''', "O(n²·m log m)", "O(n)"),
  S("optimal", "Key by sorted letters", '''
from collections import defaultdict
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = defaultdict(list)
for w in words:
    groups["".join(sorted(w))].append(w)
print(list(groups.values()))
''', "O(n·m log m)", "O(n·m)", why="m = word length. A tuple of 26 letter counts as the key makes it O(n·m).")])

P("d-group-by", G, "Group records by key and aggregate (GROUP BY in Python)", "M",
  "Given order records, compute per customer: number of orders, total and average amount, sorted by total descending. No pandas.",
  io=[("Input", "[{'cust': 'Sai', 'amt': 120}, {'cust': 'Ravi', 'amt': 80}, {'cust': 'Sai', 'amt': 40}, ...]"), ("Output", "[('Sai', 3, 260, 86.67), ('Asha', 1, 200, 200.0), ('Ravi', 2, 110, 55.0)]")],
  sols=[S("brute", "Filter the list for each customer", '''
orders = [{"cust": "Sai", "amt": 120}, {"cust": "Ravi", "amt": 80}, {"cust": "Sai", "amt": 40},
          {"cust": "Asha", "amt": 200}, {"cust": "Ravi", "amt": 30}, {"cust": "Sai", "amt": 100}]
out = []
for c in sorted({o["cust"] for o in orders}):
    amts = [o["amt"] for o in orders if o["cust"] == c]      # full scan per customer
    out.append((c, len(amts), sum(amts), round(sum(amts) / len(amts), 2)))
print(sorted(out, key=lambda r: -r[2]))
''', "O(n·k)", "O(n)"),
  S("optimal", "One pass with defaultdict", '''
from collections import defaultdict
orders = [{"cust": "Sai", "amt": 120}, {"cust": "Ravi", "amt": 80}, {"cust": "Sai", "amt": 40},
          {"cust": "Asha", "amt": 200}, {"cust": "Ravi", "amt": 30}, {"cust": "Sai", "amt": 100}]
agg = defaultdict(lambda: [0, 0])          # cust -> [count, total]
for o in orders:
    a = agg[o["cust"]]
    a[0] += 1; a[1] += o["amt"]
result = sorted(((c, n, t, round(t / n, 2)) for c, (n, t) in agg.items()), key=lambda r: -r[2])
print(result)
''', "O(n + k log k)", "O(k)"),
  S("alt", "itertools.groupby (needs sorted input)", '''
from itertools import groupby
from operator import itemgetter
orders = [{"cust": "Sai", "amt": 120}, {"cust": "Ravi", "amt": 80}, {"cust": "Sai", "amt": 40},
          {"cust": "Asha", "amt": 200}, {"cust": "Ravi", "amt": 30}, {"cust": "Sai", "amt": 100}]
for cust, grp in groupby(sorted(orders, key=itemgetter("cust")), key=itemgetter("cust")):
    amts = [g["amt"] for g in grp]
    print(cust, len(amts), sum(amts))
''', "O(n log n)", "O(n)")],
  say_="“This is GROUP BY in plain Python: one pass, a dict keyed by customer holding running count and total, then derive the average and sort. It's O(n) plus sorting the groups. groupby from itertools only groups consecutive rows, so it needs sorted input.”")

P("d-sort-records", G, "Sort records by several keys", "E",
  "Sort employees by department ascending, then salary descending, then name ascending.",
  io=[("Input", "list of dicts"), ("Output", "sorted list")],
  sols=[S("pythonic", "Tuple key with a negated number", '''
emps = [{"name": "Ravi", "dept": "DE", "sal": 90}, {"name": "Asha", "dept": "DS", "sal": 120},
        {"name": "Kiran", "dept": "DE", "sal": 120}, {"name": "Anil", "dept": "DE", "sal": 90}]
for e in sorted(emps, key=lambda e: (e["dept"], -e["sal"], e["name"])):
    print(e["dept"], e["sal"], e["name"])
''', "O(n log n)", "O(n)"),
  S("alt", "Multiple stable sorts (when a key can't be negated, e.g. strings descending)", '''
from operator import itemgetter
emps = [{"name": "Ravi", "dept": "DE"}, {"name": "Asha", "dept": "DS"}, {"name": "Kiran", "dept": "DE"}]
emps.sort(key=itemgetter("name"), reverse=True)    # secondary first: name descending
emps.sort(key=itemgetter("dept"))                  # then primary; stability keeps name order
print([(e["dept"], e["name"]) for e in emps])
''', "O(n log n)", "O(n)")])

P("d-max-value-key", G, "Key(s) with the maximum value", "E",
  "Return the key with the highest value; if several tie, return all of them.",
  io=[("Input", "{'a': 5, 'b': 9, 'c': 9}"), ("Output", "'b'; ['b', 'c']")],
  sols=[S("pythonic", "max with key=d.get", '''
d = {"a": 5, "b": 9, "c": 9}
print(max(d, key=d.get))
top = max(d.values())
print([k for k, v in d.items() if v == top])
''', "O(n)", "O(1)")])

P("d-nested-get", G, "Safely read a nested JSON path", "M",
  "Read <code>'order.customer.address.city'</code> from nested dicts/lists without KeyError, returning a default when any level is missing. Support list indexes like <code>'items.0.sku'</code>.",
  io=[("Input", "path 'order.items.1.sku'"), ("Output", "'B2'")],
  sols=[S("brute", "Chained get (only works for known depth)", '''
doc = {"order": {"customer": {"name": "Sai"}, "items": [{"sku": "A1"}, {"sku": "B2"}]}}
print(doc.get("order", {}).get("customer", {}).get("address", {}).get("city", "N/A"))
''', "O(depth)", "O(1)"),
  S("optimal", "Walk the path", '''
def get_path(doc, path, default=None):
    cur = doc
    for part in path.split("."):
        try:
            cur = cur[int(part)] if isinstance(cur, list) else cur[part]
        except (KeyError, IndexError, ValueError, TypeError):
            return default
    return cur
doc = {"order": {"customer": {"name": "Sai"}, "items": [{"sku": "A1"}, {"sku": "B2"}]}}
print(get_path(doc, "order.items.1.sku"), get_path(doc, "order.customer.address.city", "N/A"),
      get_path(doc, "order.items.9.sku", "N/A"), get_path(doc, "order.customer.name"))
''', "O(depth)", "O(1)")])

P("d-dict-diff", G, "Compare two dicts (what changed?)", "M",
  "Given the old and new versions of a record, report added keys, removed keys and changed values.",
  io=[("Input", "old {'id': 1, 'city': 'KVL', 'phone': 'x'}, new {'id': 1, 'city': 'HYD', 'email': 'y'}"), ("Output", "added ['email'], removed ['phone'], changed {'city': ('KVL', 'HYD')}")],
  sols=[S("optimal", "Key-view set operations", '''
def diff(old, new):
    added = sorted(new.keys() - old.keys())
    removed = sorted(old.keys() - new.keys())
    changed = {k: (old[k], new[k]) for k in old.keys() & new.keys() if old[k] != new[k]}
    return added, removed, changed
print(diff({"id": 1, "city": "KVL", "phone": "x"}, {"id": 1, "city": "HYD", "email": "y"}))
''', "O(n + m)", "O(n + m)")],
  say_="“dict.keys() returns set-like views, so new.keys() - old.keys() gives added keys and the intersection gives keys to compare. This is the core of change detection for CDC or SCD Type 2 at record level.”")

P("d-set-problems", G, "Set operations: students in clubs", "E",
  "Given members of three clubs, find: students in all three, in exactly one, in cricket but not chess, and in at least two.",
  sols=[S("pythonic", "Set algebra and a Counter", '''
from collections import Counter
cricket = {"Sai", "Ravi", "Asha", "Kiran"}
chess = {"Asha", "Kiran", "Meena"}
music = {"Kiran", "Sai", "Meena", "Lata"}
print("all three:", sorted(cricket & chess & music))
print("cricket not chess:", sorted(cricket - chess))
c = Counter([*cricket, *chess, *music])
print("exactly one:", sorted(s for s, n in c.items() if n == 1))
print("at least two:", sorted(s for s, n in c.items() if n >= 2))
print("union size:", len(cricket | chess | music), "| symmetric (cricket ^ chess):", sorted(cricket ^ chess))
''', "O(n)", "O(n)")])

P("d-lru-cache", G, "Implement an LRU cache", "M",
  "Build a cache with a capacity: <code>get(key)</code> returns the value or -1, <code>put(key, value)</code> inserts and evicts the least recently used item when full. Both O(1).",
  io=[("Input", "capacity 2: put(1,1) put(2,2) get(1) put(3,3) get(2) get(3)"), ("Output", "1, -1, 3")],
  sols=[S("brute", "List of keys for recency", '''
class LRU:
    def __init__(self, cap): self.cap, self.d, self.order = cap, {}, []
    def get(self, k):
        if k not in self.d: return -1
        self.order.remove(k); self.order.append(k)      # O(n)
        return self.d[k]
    def put(self, k, v):
        if k in self.d: self.order.remove(k)
        elif len(self.d) == self.cap: del self.d[self.order.pop(0)]
        self.d[k] = v; self.order.append(k)
c = LRU(2); c.put(1, 1); c.put(2, 2); print(c.get(1)); c.put(3, 3); print(c.get(2), c.get(3))
''', "O(n) per op", "O(cap)"),
  S("optimal", "OrderedDict: move_to_end + popitem(last=False)", '''
from collections import OrderedDict
class LRU:
    def __init__(self, cap):
        self.cap, self.d = cap, OrderedDict()
    def get(self, k):
        if k not in self.d: return -1
        self.d.move_to_end(k)                 # mark as most recent
        return self.d[k]
    def put(self, k, v):
        if k in self.d: self.d.move_to_end(k)
        self.d[k] = v
        if len(self.d) > self.cap:
            self.d.popitem(last=False)        # evict least recent
c = LRU(2); c.put(1, 1); c.put(2, 2); print(c.get(1)); c.put(3, 3); print(c.get(2), c.get(3))
''', "O(1) per op", "O(cap)")],
  say_="“OrderedDict keeps keys in order and can move a key to the end or pop from the front in O(1), which is exactly LRU. In production I'd just use functools.lru_cache for function results; this shows I know how it works inside.”")

P("d-char-index", G, "Index of each character / positions of each word", "E",
  "Build a dict from each word to the list of positions where it appears (an inverted index).",
  io=[("Input", "'to be or not to be'"), ("Output", "{'to': [0, 4], 'be': [1, 5], 'or': [2], 'not': [3]}")],
  sols=[S("pythonic", "setdefault or defaultdict", '''
idx = {}
for i, w in enumerate("to be or not to be".split()):
    idx.setdefault(w, []).append(i)
print(idx)
''', "O(n)", "O(n)")])
