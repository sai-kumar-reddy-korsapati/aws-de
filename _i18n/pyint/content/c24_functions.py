from lib import *

G = "Coding: functions, decorators &amp; generators"

P("f-mutable-default", G, "Find and fix the mutable default bug", "E",
  "This function should start a fresh audit list per call, but entries pile up across calls. Explain the output and fix it.",
  sols=[S("brute", "The bug", '''
def add_audit(event, log=[]):
    log.append(event)
    return log
print(add_audit("start"))
print(add_audit("end"))
print(add_audit.__defaults__)
''', None, None, why="The default list is created once, when <code>def</code> runs, and stored in <code>__defaults__</code>. Every call without <code>log</code> shares it."),
  S("optimal", "Use None as the sentinel", '''
def add_audit(event, log=None):
    if log is None:
        log = []
    log.append(event)
    return log
print(add_audit("start"), add_audit("end"))
''', "O(1)", "O(1)")],
  say_="“Default values are evaluated once at definition time, so a mutable default is shared between calls. I default to None and create the list inside. The same applies to dicts, sets and dataclass fields, where I use field(default_factory=list).”")

P("f-counter-closure", G, "Counter with a closure (and without global)", "E",
  "Write <code>make_counter(start)</code> that returns a function; each call returns the next number. No globals, no classes.",
  io=[("Input", "c = make_counter(10); c(); c(); c()"), ("Output", "11 12 13")],
  sols=[S("optimal", "nonlocal", '''
def make_counter(start=0, step=1):
    count = start
    def nxt():
        nonlocal count
        count += step
        return count
    return nxt
c = make_counter(10)
d = make_counter(step=5)
print(c(), c(), c(), d(), d())          # independent state per closure
''', "O(1)", "O(1)"),
  S("alt", "itertools.count / a generator", '''
from itertools import count
c = count(11)
print(next(c), next(c), next(c))
''', "O(1)", "O(1)")])

P("f-fib-gen", G, "Fibonacci generator (infinite, then take n)", "E",
  "Write an infinite Fibonacci generator and take the first 10 values, and the first value above 1000.",
  io=[("Output", "[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]; 1597")],
  sols=[S("optimal", "while True + yield, consumed with islice", '''
from itertools import islice, dropwhile
def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
print(list(islice(fib(), 10)))
print(next(dropwhile(lambda x: x <= 1000, fib())))
print(next(x for x in fib() if x > 1000))
''', "O(n)", "O(1)")],
  say_="“An infinite generator is fine because it only computes on demand; I limit it with islice or stop with next on a filtered generator. Memory stays O(1).”")

P("f-custom-range", G, "Write your own range()", "M",
  "Implement <code>my_range(start, stop=None, step=1)</code> as a generator, matching <code>range</code> for positive and negative steps. Then as an iterator class.",
  io=[("Input", "my_range(5), my_range(2, 10, 3), my_range(5, 0, -2)"), ("Output", "[0..4], [2, 5, 8], [5, 3, 1]")],
  sols=[S("optimal", "Generator function", '''
def my_range(start, stop=None, step=1):
    if stop is None:
        start, stop = 0, start
    if step == 0:
        raise ValueError("step must not be zero")
    i = start
    while (step > 0 and i < stop) or (step < 0 and i > stop):
        yield i
        i += step
tests = [(5,), (2, 10, 3), (5, 0, -2), (3, 3)]
for t in tests:
    print(list(my_range(*t)), list(my_range(*t)) == list(range(*t)))
''', "O(n)", "O(1)"),
  S("alt", "Iterator class", '''
class MyRange:
    def __init__(self, start, stop, step=1):
        self.i, self.stop, self.step = start, stop, step
    def __iter__(self):
        return self
    def __next__(self):
        if (self.step > 0 and self.i >= self.stop) or (self.step < 0 and self.i <= self.stop):
            raise StopIteration
        v = self.i
        self.i += self.step
        return v
print(list(MyRange(2, 10, 3)), list(MyRange(5, 0, -2)))
''', "O(n)", "O(1)")])

P("f-batch-gen", G, "Read records in batches with a generator", "M",
  "Write a generator that reads a (possibly huge) file and yields lists of up to n parsed rows, skipping blank lines, so each batch can be written to a database or API.",
  sols=[S("optimal", "Lazy batching", '''
import io, csv
def read_batches(f, n):
    batch = []
    for row in csv.DictReader(f):
        if not any(row.values()):
            continue
        batch.append(row)
        if len(batch) == n:
            yield batch
            batch = []
    if batch:                     # the last partial batch
        yield batch
f = io.StringIO("id,amt\\n1,10\\n2,20\\n,\\n3,30\\n4,40\\n5,50\\n")
for b in read_batches(f, 2):
    print([r["id"] for r in b])
''', "O(rows)", "O(n)")],
  say_="“The generator holds at most one batch, so memory is O(n) whatever the file size. I yield when the batch is full and once more at the end for the leftover rows, which is the part people forget.”")

P("f-timer", G, "Write a timing decorator", "E",
  "Write <code>@timer</code> that prints how long a function took and returns its result unchanged. Keep the function's name.",
  sols=[S("optimal", "functools.wraps + perf_counter", '''
import functools, time
def timer(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:                                   # still logs if fn raises
            print(f"{fn.__name__} took {time.perf_counter() - t0:.3f}s")
    return wrapper

@timer
def transform(rows):
    time.sleep(0.02)
    return [r * 2 for r in rows]
print(transform([1, 2, 3]), transform.__name__)
''', "O(1) overhead", "O(1)")],
  say_="“wraps keeps the original name and docstring, perf_counter is the right clock for durations, and the try/finally logs the time even when the function raises. *args and **kwargs let it wrap any function.”")

P("f-retry", G, "Retry decorator with exponential backoff", "M",
  "Write <code>@retry(times=3, base_delay=0.01, exceptions=(ConnectionError,))</code>. Retry only listed exceptions, wait base·2<sup>attempt</sup> with jitter, re-raise after the last attempt.",
  sols=[S("optimal", "Decorator factory (three levels)", '''
import functools, random, time
def retry(times=3, base_delay=0.5, exceptions=(Exception,)):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return fn(*args, **kwargs)
                except exceptions as e:
                    if attempt == times - 1:
                        raise
                    delay = base_delay * 2 ** attempt * random.uniform(0.5, 1.5)
                    print(f"{fn.__name__} failed ({e}); retry {attempt + 1} in {delay:.3f}s")
                    time.sleep(delay)
        return wrapper
    return decorator

state = {"calls": 0}
@retry(times=4, base_delay=0.01, exceptions=(ConnectionError,))
def call_api():
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("503")
    return {"status": 200}
random.seed(1)
print(call_api(), state)

@retry(times=2, base_delay=0.01, exceptions=(ConnectionError,))
def bad_input():
    raise ValueError("not retried")
try:
    bad_input()
except ValueError as e:
    print("ValueError raised immediately:", e)
''', "O(times)", "O(1)")],
  say_="“It's a decorator factory: retry(...) returns the decorator, which returns the wrapper. I retry only transient errors like throttling or timeouts, never validation errors, use exponential backoff with jitter so many workers don't retry in lockstep, and re-raise after the last attempt so failures stay visible. boto3 already retries AWS calls; I add this for custom APIs.”")

P("f-memo", G, "Write a memoisation decorator", "M",
  "Write <code>@memoize</code> that caches results by arguments, then compare with <code>functools.lru_cache</code>.",
  sols=[S("optimal", "Dict keyed by arguments", '''
import functools
def memoize(fn):
    cache = {}
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = fn(*args, **kwargs)
        return cache[key]
    wrapper.cache = cache
    return wrapper

calls = 0
@memoize
def slow_square(n):
    global calls
    calls += 1
    return n * n
print([slow_square(x) for x in [2, 3, 2, 2, 3]], "real calls:", calls)

@functools.lru_cache(maxsize=128)
def lookup(code): return code.upper()
lookup("in"); lookup("in"); lookup("us")
print(lookup.cache_info())
''', "O(1) per hit", "O(distinct calls)")],
  fu=[("When is caching wrong?", "When the function isn't pure (reads time, files, DB) or results are huge. An unbounded cache in a long-running process is a memory leak; set maxsize or a TTL."),
      ("Why must arguments be hashable?", "They become dict keys. Lists or dicts as arguments raise TypeError with lru_cache; convert them to tuples first.")])

P("f-count-calls", G, "Decorator that counts calls and logs arguments", "E",
  "Write <code>@log_calls</code> that logs each call's arguments and return value and counts how many times the function ran.",
  sols=[S("optimal", "State on the wrapper", '''
import functools
def log_calls(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        parts = [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]
        result = fn(*args, **kwargs)
        print(f"call #{wrapper.calls}: {fn.__name__}({', '.join(parts)}) -> {result!r}")
        return result
    wrapper.calls = 0
    return wrapper

@log_calls
def load(table, mode="append"): return f"{table}:{mode}"
load("orders"); load("users", mode="overwrite")
print(load.calls)
''', "O(1)", "O(1)")])

P("f-decorator-args", G, "Decorator with arguments: @repeat(n) and @validate_types", "M",
  "Write <code>@repeat(n)</code> that runs a function n times and returns the list of results, and <code>@validate_types</code> that checks arguments against type hints.",
  sols=[S("optimal", "Three levels for arguments; inspect for hints", '''
import functools, inspect
def repeat(n):
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*a, **k):
            return [fn(*a, **k) for _ in range(n)]
        return wrapper
    return deco

def validate_types(fn):
    sig = inspect.signature(fn)
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        bound = sig.bind(*args, **kwargs)
        for name, value in bound.arguments.items():
            hint = fn.__annotations__.get(name)
            if isinstance(hint, type) and not isinstance(value, hint):
                raise TypeError(f"{name} must be {hint.__name__}, got {type(value).__name__}")
        return fn(*args, **kwargs)
    return wrapper

@repeat(3)
def ping(): return "pong"
@validate_types
def scale(x: int, factor: float = 1.0) -> float: return x * factor
print(ping(), scale(4, 2.5))
try:
    scale("4")
except TypeError as e:
    print(e)
''', "O(n)", "O(n)")])

P("f-ctx-timer", G, "Context manager: timer and temporary directory change", "M",
  "Write a context manager that times a block, and one that changes the working directory and always changes back, once as a class and once with <code>@contextmanager</code>.",
  sols=[S("optimal", "@contextmanager with try/finally", '''
import os, time, tempfile
from contextlib import contextmanager

@contextmanager
def timed(label):
    t0 = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - t0:.2f}s")

@contextmanager
def cd(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(old)              # restored even if the block raises

start = os.getcwd()
with timed("step"), tempfile.TemporaryDirectory() as d, cd(d):
    print(os.getcwd() == os.path.realpath(d))
    time.sleep(0.05)
print(os.getcwd() == start)
''', "O(1)", "O(1)"),
  S("alt", "Class version", '''
import time
class Timed:
    def __init__(self, label): self.label = label
    def __enter__(self):
        self.t0 = time.perf_counter(); return self
    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.t0
        print(f"{self.label}: {'failed' if exc_type else 'ok'}")
        return False                       # don't hide errors
with Timed("load") as t:
    sum(range(10_000))
print(t.elapsed < 1)
''', "O(1)", "O(1)")])

P("f-validate", G, "Validate input and raise custom exceptions", "M",
  "Write <code>parse_order(d)</code> that returns a clean order or raises <code>InvalidOrder</code> listing every problem (not just the first).",
  io=[("Input", "{'id': 'x', 'amount': -5, 'currency': 'INR'}"), ("Output", "InvalidOrder: id: not an integer; amount: must be > 0")],
  sols=[S("optimal", "Collect errors, raise once", '''
class InvalidOrder(ValueError):
    def __init__(self, errors):
        self.errors = errors
        super().__init__("; ".join(errors))

def parse_order(d):
    errors = []
    try:
        oid = int(d.get("id"))
    except (TypeError, ValueError):
        errors.append("id: not an integer")
    amount = d.get("amount")
    if not isinstance(amount, (int, float)) or amount <= 0:
        errors.append("amount: must be > 0")
    if d.get("currency") not in {"INR", "USD"}:
        errors.append("currency: unsupported")
    if errors:
        raise InvalidOrder(errors)
    return {"id": oid, "amount": float(amount), "currency": d["currency"]}

print(parse_order({"id": "7", "amount": 99, "currency": "USD"}))
try:
    parse_order({"id": "x", "amount": -5, "currency": "INR"})
except InvalidOrder as e:
    print("InvalidOrder:", e, "|", len(e.errors), "errors")
''', "O(fields)", "O(fields)")])

P("f-generator-pipeline", G, "Generator pipeline: grep a log stream", "M",
  "Build a lazy pipeline: read lines → keep ERROR lines → extract the service name → count per service. Each stage is a generator.",
  sols=[S("optimal", "Chained generators", '''
import io, re
from collections import Counter
log = io.StringIO("""2026-12-09 10:00 INFO [orders] ok
2026-12-09 10:01 ERROR [orders] timeout
2026-12-09 10:02 ERROR [users] null id
2026-12-09 10:03 ERROR [orders] timeout
""")
def lines(f):
    for line in f:
        yield line.rstrip()
def grep(pattern, rows):
    rx = re.compile(pattern)
    return (r for r in rows if rx.search(r))
def services(rows):
    for r in rows:
        m = re.search(r"\\[(\\w+)\\]", r)
        if m:
            yield m.group(1)
print(Counter(services(grep(r"\\bERROR\\b", lines(log)))))
''', "O(lines)", "O(services)")])

P("f-compose", G, "Compose functions and use partial", "E",
  "Write <code>compose(f, g, h)</code> so <code>compose(f, g, h)(x) == f(g(h(x)))</code>, and build a cleaning pipeline from small functions.",
  sols=[S("pythonic", "reduce over the functions", '''
from functools import reduce, partial
def compose(*fns):
    return reduce(lambda f, g: lambda x: f(g(x)), fns)
strip = str.strip
lower = str.lower
collapse = lambda s: " ".join(s.split())
clean = compose(collapse, lower, strip)
print(repr(clean("  Hello   WORLD  ")))
round2 = partial(round, ndigits=2)
print(round2(3.14159))
''', "O(k)", "O(k)")])
