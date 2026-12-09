from lib import *

G = "Core Python"

L("t-functions", G, "Functions: arguments, *args, **kwargs, defaults", f"""
<p class="lede">Every kind of parameter, how arguments are passed, the mutable-default trap and type hints.</p>
<h2>Parameter kinds</h2>
{code('''
def f(a, b=2, *args, c, d=4, **kwargs):
    print(f"a={a} b={b} args={args} c={c} d={d} kwargs={kwargs}")

f(1, c=3)
f(1, 20, 30, 40, c=3, e=5, g=6)
''', "positional, default, *args, keyword-only, **kwargs")}
{table([["Kind", "Syntax", "Meaning"],
["Positional or keyword", "<code>def f(a, b)</code>", "Pass as <code>f(1, 2)</code> or <code>f(a=1, b=2)</code>."],
["Default", "<code>b=2</code>", "Optional; defaults are evaluated <b>once</b>, when the def runs."],
["<code>*args</code>", "<code>def f(*args)</code>", "Extra positional arguments collected into a <b>tuple</b>."],
["Keyword-only", "params after <code>*</code> or <code>*args</code>", "Must be passed by name: <code>def f(*, dry_run)</code>."],
["<code>**kwargs</code>", "<code>def f(**kw)</code>", "Extra keyword arguments collected into a <b>dict</b>."],
["Positional-only (3.8+)", "params before <code>/</code>", "<code>def f(x, /)</code>: cannot be passed by name."]])}
<h2>Unpacking when calling</h2>
{code('''
def connect(host, port, user):
    return f"{user}@{host}:{port}"
cfg = {"host": "db.local", "port": 5432, "user": "etl"}
args = ("db.local", 5432, "etl")
print(connect(**cfg), connect(*args))
def total(*nums): return sum(nums)
print(total(*[1, 2, 3]), total())
''', "* and ** at the call site")}
<h2>The mutable default argument trap</h2>
{code('''
def add_item(item, bucket=[]):      # BUG: one list shared by every call
    bucket.append(item)
    return bucket
print(add_item("a"), add_item("b"))

def add_item_fixed(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
print(add_item_fixed("a"), add_item_fixed("b"))
''', "Defaults are evaluated once")}
<h2>Pass-by-object-reference</h2>
{code('''
def mutate(lst):
    lst.append(99)        # changes the caller's object
def rebind(lst):
    lst = [0]             # only changes the local name
data = [1]
mutate(data); rebind(data)
print(data)
''', "Mutating vs rebinding")}
<h2>Return values, docstrings and type hints</h2>
{code('''
def stats(values: list[float]) -> tuple[float, float]:
    """Return (mean, max) of a non-empty list."""
    return sum(values) / len(values), max(values)
mean, top = stats([3, 5, 10])
print(mean, top, stats.__doc__)
print(stats.__annotations__)
def nothing(): pass
print(nothing())
''', "Multiple returns, docstring, annotations")}
{note("dots", "Type hints are not enforced at runtime", "They help IDEs, readers and tools like mypy. <code>stats(['a'])</code> still runs until it fails inside.")}
<h2>Functions are first-class objects</h2>
{code('''
def shout(s): return s.upper()
def whisper(s): return s.lower()
def apply(fn, text): return fn(text)
ops = {"loud": shout, "quiet": whisper}
print(apply(ops["loud"], "Hi"), apply(whisper, "Hi"), shout.__name__)
''', "Pass functions around, store them in dicts")}
<h2>Recursion</h2>
{code('''
import sys
def fact(n): return 1 if n <= 1 else n * fact(n - 1)
print(fact(5), sys.getrecursionlimit())
''', "Recursion limit is about 1000 by default")}
{say("“Python passes object references. *args collects extra positional arguments into a tuple and **kwargs collects extra keyword arguments into a dict; I use them for wrappers and decorators that forward arguments. Defaults are evaluated once at definition time, so I never use a mutable default; I default to None and create the list inside.”")}
{qa([
("What are *args and **kwargs?", "Conventions for collecting a variable number of positional arguments (tuple) and keyword arguments (dict). The names are just conventions; the stars matter."),
("What is the order of parameters in a def?", "positional-only, /, normal, *args (or *), keyword-only, **kwargs."),
("What does a function return without a return statement?", "<code>None</code>."),
("What is a keyword-only argument and why use one?", "A parameter after <code>*</code> that must be named, like <code>delete(path, *, force=False)</code>, so a dangerous flag can't be passed by position by mistake.")])}
""")

L("t-scope", G, "Scope (LEGB), global, nonlocal and closures", f"""
<p class="lede">How Python finds a name, why <code>UnboundLocalError</code> happens, and how closures remember values.</p>
<h2>LEGB: Local → Enclosing → Global → Built-in</h2>
{code('''
x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)
    inner(); print(x)
outer(); print(x)
print(len)          # built-in scope
''', "Lookup order")}
<h2>Assignment makes a name local</h2>
{code('''
count = 0
def bump():
    count += 1       # assignment => count is local here, but has no value yet
bump()
''', "UnboundLocalError", err=True)}
{code('''
count = 0
def bump():
    global count
    count += 1
bump(); bump(); print(count)

def make_counter():
    n = 0
    def inc():
        nonlocal n       # rebind the enclosing variable
        n += 1
        return n
    return inc
c = make_counter()
print(c(), c(), c())
''', "global and nonlocal")}
<h2>Closures</h2>
<p>A closure is an inner function that remembers variables from the enclosing function even after that function has returned. They are the basis of decorators and function factories.</p>
{code('''
def multiplier(k):
    def mul(x):
        return x * k
    return mul
double, triple = multiplier(2), multiplier(3)
print(double(5), triple(5))
print(double.__closure__[0].cell_contents)
''', "A function factory")}
<h2>The late-binding trap</h2>
{code('''
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])          # all see the final i
funcs = [lambda i=i: i for i in range(3)]   # bind now with a default
print([f() for f in funcs])
''', "Closures capture variables, not values")}
{say("“Python resolves names in LEGB order: local, enclosing, global, built-in. Any assignment inside a function makes that name local unless I declare it global or nonlocal. A closure is an inner function that keeps a reference to variables of its enclosing scope; decorators rely on that. One gotcha is late binding: lambdas created in a loop all see the loop variable's final value unless I bind it with a default argument.”")}
{qa([
("Difference between global and nonlocal?", "global rebinds a module-level name; nonlocal rebinds a name in the nearest enclosing function scope."),
("Is using global a good idea?", "Rarely. It makes code hard to test. Prefer return values, a class, or a closure."),
("Does an if or for block create a new scope?", "No. Only modules, functions, classes (and comprehensions) create scopes. A variable set in an if block is visible after it.")])}
""")

L("t-lambda", G, "lambda, map, filter, reduce, zip, enumerate, any, all", f"""
<p class="lede">The functional toolbox. Know them, and know when a comprehension reads better.</p>
{code('''
from functools import reduce
nums = [1, 2, 3, 4, 5]
square = lambda x: x * x
print(square(4))
print(list(map(square, nums)))
print(list(filter(lambda n: n % 2, nums)))
print(reduce(lambda acc, n: acc * n, nums, 1))
print(list(map(lambda a, b: a + b, [1, 2], [10, 20])))
''', "lambda, map, filter, reduce")}
{code('''
emps = [("Ravi", 32, 90000), ("Asha", 28, 120000), ("Kiran", 32, 75000)]
print(sorted(emps, key=lambda e: e[2], reverse=True)[0])
print(sorted(emps, key=lambda e: (-e[1], e[0])))     # age desc, name asc
print(max(emps, key=lambda e: e[1]), min(emps, key=lambda e: e[2]))
from operator import itemgetter
print(sorted(emps, key=itemgetter(1, 0)))
''', "key functions with sorted, max, min")}
{code('''
names = ["a", "b", "c"]; scores = [90, 75, 88]
for i, (n, s) in enumerate(zip(names, scores), 1):
    print(i, n, s)
print(list(zip(*[(1, "x"), (2, "y")])))     # unzip
print(any(s > 85 for s in scores), all(s > 70 for s in scores))
print(any([]), all([]))
''', "zip, enumerate, any, all")}
{table([["Use", "Prefer"],
["Transform each item", "<code>[f(x) for x in xs]</code> (or <code>map</code> with an existing function)"],
["Keep some items", "<code>[x for x in xs if cond]</code>"],
["Combine all into one value", "<code>sum</code>, <code>max</code>, <code>''.join</code>; <code>reduce</code> only when nothing simpler fits"],
["Sort or pick by a field", "<code>key=lambda r: r['amount']</code> or <code>operator.itemgetter</code>"]])}
{say("“A lambda is a small anonymous function limited to one expression, so I use it mainly as a key for sorted, max or min. map and filter are lazy in Python 3 and return iterators; I usually write comprehensions instead because they read better. reduce lives in functools now; I use it only when there's no built-in like sum or max.”")}
{qa([
("Can a lambda have multiple statements?", "No, only one expression. No assignments (except :=), no return keyword."),
("Do map and filter return lists?", "No, lazy iterators in Python 3. Wrap with <code>list()</code> to see the values; they can be consumed only once."),
("What do any([]) and all([]) return?", "<code>False</code> and <code>True</code>: all() of nothing is vacuously true.")])}
""")

L("t-iterators", G, "Iterables and iterators", f"""
<p class="lede">The protocol behind every for loop: <code>__iter__</code> and <code>__next__</code>. Interviewers ask the difference and ask you to write a custom iterator.</p>
{table([["Term", "Meaning", "Examples"],
["Iterable", "Anything you can loop over: it has <code>__iter__()</code> that returns an iterator.", "list, tuple, str, dict, set, file, range"],
["Iterator", "An object with <code>__next__()</code> that returns the next item or raises <code>StopIteration</code>; its <code>__iter__</code> returns itself.", "<code>iter([1,2])</code>, file objects, generators, map, zip"]])}
{code('''
nums = [10, 20]
it = iter(nums)          # calls nums.__iter__()
print(next(it), next(it))
print(next(it, "done"))  # default instead of StopIteration
it2 = iter(nums)
for n in it2: pass
print(list(it2))         # an iterator is exhausted after one pass
print(list(nums))        # the list (iterable) can be looped again
''', "iter() and next()")}
<h2>What a for loop really does</h2>
{code('''
items = ["a", "b"]
it = iter(items)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
''', "for x in items, by hand")}
<h2>A custom iterator class</h2>
{code('''
class Countdown:
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1
print(list(Countdown(3)))
''', "__iter__ + __next__")}
<h2>Reusable iterable vs one-shot iterator</h2>
{code('''
class Batches:
    """Iterable: each loop gets a fresh iterator (a generator here)."""
    def __init__(self, data, size):
        self.data, self.size = data, size
    def __iter__(self):
        for i in range(0, len(self.data), self.size):
            yield self.data[i:i + self.size]
b = Batches(list(range(5)), 2)
print(list(b), list(b))
''', "__iter__ written as a generator")}
{say("“An iterable is anything with __iter__, like a list or a file. An iterator is the object that actually produces values with __next__ and raises StopIteration at the end; it's single-use. A for loop calls iter() once and next() until StopIteration. Generators are the easy way to write iterators, which is why I rarely write __next__ by hand.”")}
{qa([
("Is a list an iterator?", "No, it's an iterable. <code>next([1,2])</code> raises TypeError. <code>iter(list)</code> gives a list_iterator."),
("Why can a file object be looped only once?", "A file is its own iterator; after reading to the end it's exhausted. Use <code>f.seek(0)</code> or reopen it."),
("What is itertools for?", "Fast building blocks for iterators: chain, islice, groupby, product, combinations, count, cycle, accumulate. See <a href='#t-stdlib'>Standard library</a>.")])}
""")

L("t-generators", G, "Generators and yield", f"""
<p class="lede">The most important theory topic for data engineers after decorators: lazy evaluation, constant memory and streaming pipelines.</p>
<h2>yield pauses the function</h2>
{code('''
def gen():
    print("start")
    yield 1
    print("after 1")
    yield 2
    print("end")
g = gen()                 # nothing runs yet
print(type(g))
print(next(g))
print(next(g))
print(next(g, "exhausted"))
''', "Each next() runs to the next yield")}
<h2>Generator vs list: memory</h2>
{code('''
import sys
def squares_list(n): return [i * i for i in range(n)]
def squares_gen(n):
    for i in range(n):
        yield i * i
print(sys.getsizeof(squares_list(100_000)), sys.getsizeof(squares_gen(100_000)))
print(sum(squares_gen(100_000)) == sum(squares_list(100_000)))
''', "A generator keeps only its current state")}
<h2>Pipelines of generators (the data-engineering use)</h2>
{code('''
import io
raw = io.StringIO("id,amount\\n1,100\\n2,abc\\n3,250\\n4,\\n")   # stands in for a huge file

def read_lines(f):
    for line in f:
        yield line.rstrip("\\n")

def parse(lines):
    header = next(lines).split(",")
    for line in lines:
        yield dict(zip(header, line.split(",")))

def valid(rows):
    for r in rows:
        if r["amount"].isdigit():
            yield {"id": int(r["id"]), "amount": int(r["amount"])}

pipeline = valid(parse(read_lines(raw)))
print(list(pipeline))
''', "read → parse → validate, one row at a time")}
<p>Nothing is read until the final <code>list()</code> pulls rows through. Each stage holds one row, so the same code works on a 50 GB file.</p>
<h2>yield from, send and return</h2>
{code('''
def inner():
    yield 1; yield 2
    return "inner done"
def outer():
    result = yield from inner()       # delegate, and receive inner's return value
    yield result
print(list(outer()))

def running_avg():
    total = count = 0
    avg = None
    while True:
        x = yield avg                 # receives the value passed to send()
        total += x; count += 1
        avg = total / count
ra = running_avg(); next(ra)          # prime it
print(ra.send(10), ra.send(20), ra.send(60))
''', "Delegation and coroutine-style send")}
<h2>Generator expressions</h2>
{code('''
lines = ["ERROR a", "INFO b", "ERROR c"]
errors = (l for l in lines if l.startswith("ERROR"))
print(type(errors).__name__)
print(sum(1 for _ in errors))
print(sum(1 for _ in errors))      # exhausted: 0
''', "(expr for x in it): lazy, single-use")}
{note("warn", "Generators are single-use", "Once exhausted they yield nothing. If you need the data twice, recreate the generator or store a list.")}
{say("“A generator is a function with yield. Calling it returns a generator object; each next() runs the body until the next yield and pauses there, keeping local state. Because values are produced lazily, memory stays constant, so I use generators to stream large files or paginated API results and chain them into read, parse and validate stages. They're single-use, and yield from delegates to a sub-generator.”")}
{qa([
("Difference between return and yield?", "return ends the function and sends back one value. yield produces a value and pauses; the function resumes on the next next(). A return inside a generator stops it (raises StopIteration with that value)."),
("Difference between a generator and an iterator?", "Every generator is an iterator. A generator is the easy way to make one: Python writes __iter__ and __next__ for you."),
("When would you not use a generator?", "When you need random access, len(), multiple passes, or the data is small and a list is clearer."),
("How do you read a huge file in Python?", "Iterate over the file object line by line (it is itself a lazy iterator), or read fixed-size chunks with <code>f.read(size)</code> in a generator. See <a href='#de-big-file'>the problem</a>.")])}
""")
