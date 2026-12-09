from lib import *

G = "Core Python"

L("t-lists", G, "Lists", f"""
<p class="lede">Ordered, mutable, allows duplicates, can hold mixed types. Know the methods, their cost, copying, and sorting.</p>
<h2>Create, index, slice</h2>
{code('''
nums = [5, 3, 8, 1]
print(nums[0], nums[-1], nums[1:3], nums[::-1])
nums[1:3] = [30, 80, 99]       # slice assignment can change the length
print(nums)
print(list(range(3)), [0] * 4, list("abc"))
''', "Basics")}
<h2>Methods and their cost</h2>
{code('''
a = [3, 1, 2]
a.append(4)            # O(1) at the end
a.insert(0, 9)         # O(n): shifts everything right
a.extend([7, 7])       # adds each item
print(a)
print(a.pop(), a.pop(0), a)    # pop() O(1); pop(0) O(n)
a.remove(7)            # first matching value, O(n); ValueError if missing
print(a, a.index(2), a.count(7))
a.reverse(); print(a)
a.sort(); print(a)
a.clear(); print(a)
''', "append, insert, extend, pop, remove, index, count, sort, reverse")}
{code('''
x = [1, 2]
x.append([3, 4])
y = [1, 2]
y.extend([3, 4])
print(x, y, [1, 2] + [3, 4])
''', "append vs extend vs +")}
<h2>sort() vs sorted()</h2>
{code('''
words = ["banana", "Apple", "cherry", "date"]
print(sorted(words))                        # new list; capitals sort first
print(sorted(words, key=str.lower))
print(sorted(words, key=len, reverse=True))
words.sort(key=lambda w: (len(w), w))      # in place, returns None
print(words)
r = words.sort()
print(r)
''', "Sorting with key")}
{note("dots", "Python's sort is stable and uses Timsort", "Equal keys keep their original order, so you can sort by a secondary key first and then by the primary key. Timsort is O(n log n) worst case and very fast on partly sorted data.")}
<h2>Copying: the classic trap</h2>
{code('''
import copy
a = [[1, 2], [3, 4]]
b = a                  # same list
c = a[:]               # shallow copy (also list(a), a.copy())
d = copy.deepcopy(a)   # copies inner lists too
a[0].append(99)
print(b[0], c[0], d[0])
grid = [[0] * 3] * 3   # three references to ONE inner list
grid[0][0] = 1
print(grid)
good = [[0] * 3 for _ in range(3)]
good[0][0] = 1
print(good)
''', "Assignment, shallow and deep copy")}
<h2>Useful built-ins on lists</h2>
{code('''
nums = [4, 9, 1, 9]
print(len(nums), sum(nums), min(nums), max(nums), sorted(set(nums)))
print(any(n > 8 for n in nums), all(n > 0 for n in nums))
print(list(reversed(nums)), list(enumerate(nums))[:2])
first, *middle, last = nums      # extended unpacking
print(first, middle, last)
''', "len, sum, min, max, any, all, unpacking")}
<h2>Time complexity cheat sheet</h2>
{table([["Operation", "Cost"],
["<code>x[i]</code>, <code>x[i] = v</code>, <code>append</code>, <code>pop()</code>, <code>len</code>", "O(1)"],
["<code>insert(0, v)</code>, <code>pop(0)</code>, <code>remove</code>, <code>v in x</code>, <code>index</code>", "O(n)"],
["<code>x[a:b]</code> (slice copy)", "O(b − a)"],
["<code>sort</code>, <code>sorted</code>", "O(n log n)"],
["Need fast pops from both ends?", "Use <code>collections.deque</code>: O(1) <code>appendleft</code>/<code>popleft</code>"]])}
{say("“A list is a dynamic array of references: ordered, mutable and indexable. Appending and indexing are O(1), but inserting or removing at the front is O(n) and membership checks are O(n), so for lookups I convert to a set and for queues I use a deque. I'm careful with copies: slicing is shallow, so nested lists need deepcopy.”")}
{qa([
("How is a Python list stored?", "As a contiguous array of pointers to objects that over-allocates space, so appends are amortised O(1)."),
("Difference between remove, pop and del?", "<code>remove(v)</code> deletes the first matching value; <code>pop(i)</code> deletes by index and returns the item; <code>del x[i]</code> or <code>del x[a:b]</code> deletes by index or slice and returns nothing."),
("How do you remove duplicates from a list?", "<code>list(set(x))</code> if order doesn't matter; <code>list(dict.fromkeys(x))</code> to keep the first-seen order. See <a href='#l-dedupe'>the problem</a>."),
("Why is [[0]*3]*3 wrong for a grid?", "The outer <code>*3</code> repeats references to one inner list, so changing one row changes all rows. Use a comprehension.")])}
""")

L("t-tuples", G, "Tuples", f"""
<p class="lede">Ordered and immutable. Used for fixed records, dict keys, returning several values, and data that must not change.</p>
{code('''
t = (1, "a", 3.5)
single = (5,)            # the comma makes the tuple, not the brackets
not_tuple = (5)
print(type(single), type(not_tuple))
packed = 1, 2, 3         # packing
a, b, c = packed         # unpacking
a, b = b, a              # swap uses packing/unpacking
print(a, b, c)
print(t.count(1), t.index("a"), t + (4,), t * 2, len(t))
''', "Create, pack, unpack")}
<h2>namedtuple and typing.NamedTuple</h2>
{code('''
from collections import namedtuple
from typing import NamedTuple
Point = namedtuple("Point", ["x", "y"])
p = Point(2, 3)
print(p, p.x, p[1], p._asdict())
class Row(NamedTuple):
    id: int
    city: str = "Hyderabad"
r = Row(7)
print(r, r._replace(city="Kavali"))
''', "Readable tuples")}
<h2>Why use a tuple instead of a list?</h2>
{table([["Reason", "Detail"],
["Immutability", "Safe to share; nobody can change it by accident."],
["Hashable", "Can be a dict key or set member (if its items are hashable): <code>{(lat, lon): 'city'}</code>."],
["Slightly faster and smaller", "Fixed size, so less memory and faster creation."],
["Signals intent", "A tuple says “this is a fixed record”; a list says “a collection that may grow”."]])}
{code('''
import sys
print(sys.getsizeof([1, 2, 3]), sys.getsizeof((1, 2, 3)))
locs = {(17.38, 78.48): "Hyderabad", (14.91, 79.99): "Kavali"}
print(locs[(14.91, 79.99)])
''', "Size and dict keys")}
{say("“A tuple is an immutable, ordered sequence. I use it for fixed records, multiple return values and as dict keys, for example a composite key like (customer_id, date). It's hashable only if everything inside is hashable, and a one-item tuple needs a trailing comma.”")}
{qa([
("Is there a tuple comprehension?", "No. <code>(x for x in data)</code> is a <b>generator expression</b>. Use <code>tuple(x for x in data)</code>."),
("Can a tuple be changed?", "No: you can't reassign or add items. But if it holds a mutable object, that object can still change, as in <code>(1, [2])</code>."),
("How do you return multiple values from a function?", "Return a tuple: <code>return total, count</code>; the caller unpacks with <code>total, count = f()</code>.")])}
""")

L("t-sets", G, "Sets and frozensets", f"""
<p class="lede">Unordered collections of unique, hashable items with O(1) average membership tests. The go-to tool for dedupe and “seen before?” checks.</p>
{code('''
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b, a & b, a - b, a ^ b)          # union, intersection, difference, symmetric
print(a.union(b), a.intersection([4, 9]))  # methods accept any iterable
print({1, 2} <= a, a.issuperset({1}), a.isdisjoint({9}))
empty = set()            # {} is an EMPTY DICT, not a set
print(type({}), type(empty))
''', "Set operations")}
{code('''
s = {3, 1}
s.add(2); s.update([5, 6]); s.discard(99)   # discard: no error if missing
print(sorted(s))
s.remove(99)
''', "add, update, discard vs remove", err=True)}
{code('''
fs = frozenset({"a", "b"})
groups = {fs: "team A"}          # frozenset is hashable
print(groups[frozenset({"b", "a"})])
print(len(set("mississippi")), sorted(set("mississippi")))
''', "frozenset")}
{note("warn", "Sets have no order", "Never rely on the order you see when printing a set of strings; it can change between runs because string hashes are randomised. Sort it when you need stable output.")}
{code('''
import timeit
data_list = list(range(100_000)); data_set = set(data_list)
t_list = timeit.timeit(lambda: 99_999 in data_list, number=200)
t_set = timeit.timeit(lambda: 99_999 in data_set, number=200)
print("set lookup is much faster:", t_set * 50 < t_list)
''', "Why sets: O(1) membership")}
{say("“A set is a hash table of unique keys without values. Membership, add and remove are O(1) on average, so I use sets to dedupe and to check ‘have I seen this ID?’ in pipelines. Items must be hashable, sets are unordered, and frozenset is the immutable version that can itself go in a set or be a dict key.”")}
{qa([
("How do you create an empty set?", "<code>set()</code>. <code>{}</code> creates an empty dict."),
("Why can't a list be in a set?", "Set items must be hashable, and a list's hash would change when it changes. Use a tuple."),
("How do you find common elements of two lists?", "<code>set(a) &amp; set(b)</code>, O(n + m). See <a href='#l-common'>the problem</a>."),
("What is the worst case of a set lookup?", "O(n) if many keys collide, but with Python's hashing that is very rare; the average is O(1).")])}
""")

L("t-dicts", G, "Dictionaries", f"""
<p class="lede">Key-value hash maps. Insertion-ordered since Python 3.7. The most-used structure in data engineering code: records, lookups, counting and grouping.</p>
<h2>Create and access</h2>
{code('''
emp = {"id": 1, "name": "Sai", "skills": ["AWS", "Python"]}
print(emp["name"], emp.get("city"), emp.get("city", "Hyderabad"))
emp["city"] = "Kavali"          # add or update
print(list(emp.keys()), len(emp), "id" in emp)
print(dict(a=1, b=2), dict.fromkeys(["x", "y"], 0), {k: k * 2 for k in "ab"})
''', "Basics")}
{code('''
emp = {"id": 1}
print(emp["salary"])
''', "Missing key with []", err=True)}
<h2>Methods</h2>
{code('''
d = {"a": 1, "b": 2}
print(d.pop("a"), d)
print(d.pop("zz", "no such key"))
d.update({"c": 3, "b": 20}); print(d)
print(d.setdefault("d", []), d)       # inserts default only if missing
print(d.popitem(), d)                 # removes the LAST inserted pair
for k, v in d.items():
    print(k, v)
merged = {"a": 1, "b": 2} | {"b": 3, "c": 4}    # 3.9+: right side wins
print(merged, {**{"x": 1}, **{"y": 2}})
''', "get, pop, update, setdefault, popitem, items, |")}
<h2>Views are live</h2>
{code('''
d = {"a": 1}
keys = d.keys()
d["b"] = 2
print(keys)                     # view sees the new key
print(d.keys() & {"b", "z"})    # key views support set operations
''', "dict views")}
<h2>Counting and grouping: defaultdict and Counter</h2>
{code('''
from collections import defaultdict, Counter
words = "to be or not to be".split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)
groups = defaultdict(list)
for w in words:
    groups[len(w)].append(w)
print(dict(groups))
c = Counter(words)
print(c.most_common(2), c["be"], c["missing"])
''', "Three ways to count and group")}
<h2>Keys must be hashable</h2>
{code('''
ok = {(1, 2): "tuple key", 3.5: "float key", None: "None key"}
print(ok[(1, 2)])
bad = {[1, 2]: "list key"}
''', "Hashable keys only", err=True)}
<h2>Order and iteration safety</h2>
{code('''
d = {"x": 1, "y": 2}
try:
    for k in d:
        d["z"] = 3              # changing size while iterating
except RuntimeError as e:
    print("RuntimeError:", e)
for k in list(d):              # iterate over a copy of the keys
    if d[k] == 1: del d[k]
print(d)
''', "Don't change a dict's size while looping over it")}
{say("“A dict is a hash table: get, set and delete are O(1) on average, keys must be hashable, and since 3.7 iteration follows insertion order. In pipelines I use dicts as lookup tables instead of nested loops, get() with a default for optional fields, defaultdict or Counter for grouping and counting, and the | operator or update() to merge configs.”")}
{qa([
("How does a dict work internally?", "It hashes the key to find a slot in an array. Collisions are resolved by probing other slots. Since 3.6 CPython stores entries in a compact insertion-ordered array plus a sparse index table, which saves memory and keeps order."),
("Are dicts ordered?", "Yes, insertion order is guaranteed from Python 3.7 (it was an implementation detail of CPython 3.6). OrderedDict still adds <code>move_to_end</code> and order-sensitive equality."),
("Difference between d[k] and d.get(k)?", "<code>d[k]</code> raises KeyError if missing; <code>d.get(k, default)</code> returns the default (None if not given)."),
("How do you sort a dict by value?", "<code>dict(sorted(d.items(), key=lambda kv: kv[1], reverse=True))</code>. See <a href='#d-sort-by-value'>the problem</a>."),
("Can two different keys like 1 and 1.0 both exist?", "No. <code>1 == 1.0</code> and they hash the same, so <code>{1: 'a', 1.0: 'b'}</code> is <code>{1: 'b'}</code>. The same goes for True and 1.")])}
""")

L("t-compare-ds", G, "List vs tuple vs set vs dict", f"""
<p class="lede">Asked in almost every Python round. Have this table in your head.</p>
{table([["", "list", "tuple", "set", "dict"],
["Syntax", "<code>[1, 2]</code>", "<code>(1, 2)</code>", "<code>{1, 2}</code>", "<code>{'a': 1}</code>"],
["Ordered", "Yes", "Yes", "No", "Yes (insertion, 3.7+)"],
["Mutable", "Yes", "No", "Yes", "Yes"],
["Duplicates", "Allowed", "Allowed", "No", "Keys unique, values any"],
["Indexing", "By position", "By position", "No", "By key"],
["Membership <code>in</code>", "O(n)", "O(n)", "O(1) avg", "O(1) avg on keys"],
["Hashable (dict key)?", "No", "Yes, if items are", "No (frozenset yes)", "No"],
["Typical use", "Collection that grows, ordered records", "Fixed record, composite key, return values", "Dedupe, seen-before checks, set maths", "Lookups, counting, grouping, JSON records"]])}
{code('''
ids = [101, 102, 101, 103]
print("list:", ids)
print("tuple:", tuple(ids))
print("set:", set(ids))
print("dict:", dict.fromkeys(ids, "active"))
''', "Same data, four shapes")}
{say("“Lists and tuples are ordered sequences; the difference is that a tuple is immutable, so it's hashable and good for fixed records or dict keys. Sets and dicts are hash tables with O(1) lookups: a set stores unique keys only, a dict maps keys to values. I choose based on the operation: lookups and dedupe point to set or dict, order and position point to list or tuple.”")}
""")

L("t-comprehensions", G, "Comprehensions and generator expressions", f"""
<p class="lede">One-line loops that build lists, dicts and sets. Interviewers expect you to use them, and to know when not to.</p>
{code('''
nums = [1, 2, 3, 4, 5, 6]
print([n * n for n in nums])                       # map
print([n for n in nums if n % 2 == 0])             # filter
print(["even" if n % 2 == 0 else "odd" for n in nums])   # if-else goes BEFORE for
print({n: n * n for n in nums if n > 3})           # dict comprehension
print({c.lower() for c in "AaBb"})                  # set comprehension
print(sum(n * n for n in nums))                    # generator expression, no list built
''', "List, dict, set comprehensions and a generator expression")}
{note("dots", "Where the if goes", "<code>[x for x in xs if cond]</code> filters. <code>[a if cond else b for x in xs]</code> chooses a value. Both together: <code>[a if c1 else b for x in xs if c2]</code>.")}
<h2>Nested comprehensions</h2>
{code('''
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [v for row in matrix for v in row]          # read left to right like nested for loops
transposed = [[row[i] for row in matrix] for i in range(3)]
pairs = [(x, y) for x in "ab" for y in (1, 2)]
print(flat, transposed, pairs, sep="\\n")
''', "Nested loops in one line")}
<h2>Dict comprehension patterns</h2>
{code('''
prices = {"apple": 120, "mango": 80, "kiwi": 200}
print({k: v for k, v in prices.items() if v >= 100})
print({v: k for k, v in prices.items()})           # invert (values must be unique)
cols = ["id", "name"]; row = (7, "Sai")
print({c: v for c, v in zip(cols, row)})
''', "Filter, invert, zip")}
<h2>List comprehension vs generator expression</h2>
{code('''
import sys
lst = [i for i in range(1_000_000)]
gen = (i for i in range(1_000_000))
print(sys.getsizeof(lst) > 1_000_000, sys.getsizeof(gen) < 500)
print(next(gen), next(gen), sum(gen))
''', "Memory: a list holds everything; a generator holds its state only")}
{note("warn", "Comprehension variables don't leak, but walrus does", "In Python 3, the loop variable of a comprehension is local to it. A <code>:=</code> target inside a comprehension, however, binds in the enclosing scope.")}
{note("warn", "When not to use one", "Skip comprehensions when the body has side effects (use a for loop), when you need try/except per item, or when nesting goes past two levels. Readability first.")}
{say("“Comprehensions are a concise, usually faster way to build a list, dict or set from an iterable, with an optional filter. For large data I switch the brackets to parentheses to get a generator expression, which is lazy and uses constant memory, for example sum(x.size for x in objects) over millions of S3 objects.”")}
{qa([
("Are list comprehensions faster than loops?", "Usually somewhat faster, because the append is done in optimised bytecode without a method lookup each time. The bigger win is readability."),
("What is the output of [i for i in range(3)] and then print(i)?", "<code>NameError</code> if <code>i</code> was not defined before: the comprehension variable doesn't leak in Python 3."),
("How do you write a comprehension with else but no if-filter?", "Put the conditional expression first: <code>[x if x > 0 else 0 for x in xs]</code>.")])}
""")
