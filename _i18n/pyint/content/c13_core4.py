from lib import *

G = "Core Python"

L("t-decorators", G, "Decorators", f"""
<p class="lede">The single most asked “advanced” Python question. Be ready to explain it, write one from scratch, add arguments, and use <code>functools.wraps</code>.</p>
<h2>Step 1: functions can take and return functions</h2>
{code('''
def shout(fn):
    def wrapper():
        return fn().upper() + "!"
    return wrapper
def hello(): return "hello"
hello = shout(hello)          # this is all a decorator is
print(hello())
''', "Wrapping by hand")}
<h2>Step 2: the @ syntax</h2>
{code('''
import functools, time

def timer(fn):
    @functools.wraps(fn)                  # keep fn's name and docstring
    def wrapper(*args, **kwargs):         # accept any arguments
        start = time.perf_counter()
        result = fn(*args, **kwargs)      # call the original
        ms = (time.perf_counter() - start) * 1000
        print(f"{fn.__name__} took {ms:.0f} ms")   # your timing will differ
        return result                     # don't lose the return value
    return wrapper

@timer
def load(rows):
    """Pretend to load rows."""
    time.sleep(0.05)
    return rows * 2

print(load(10), load.__name__, load.__doc__)
''', "@timer == load = timer(load)")}
{note("warn", "Three things beginners forget", "<p>1. <code>*args, **kwargs</code> in the wrapper, so any function fits. 2. <code>return result</code>, or the decorated function returns None. 3. <code>@functools.wraps(fn)</code>, or <code>__name__</code> becomes 'wrapper', which breaks logging, debugging and tools that rely on names.</p>")}
{code('''
def no_wraps(fn):
    def wrapper(*a, **k): return fn(*a, **k)
    return wrapper
@no_wraps
def report(): "Daily report"
print(report.__name__, report.__doc__)
''', "Without wraps")}
<h2>Decorators with arguments: three levels</h2>
{code('''
import functools, time, random

def retry(times=3, delay=0.01, exceptions=(Exception,)):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except exceptions as e:
                    print(f"attempt {attempt} failed: {e}")
                    if attempt == times:
                        raise
                    time.sleep(delay * 2 ** (attempt - 1))   # exponential backoff
        return wrapper
    return decorator

calls = {"n": 0}
@retry(times=3, exceptions=(ConnectionError,))
def fetch():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("timeout")
    return "200 OK"
print(fetch())
''', "@retry(times=3) == fetch = retry(times=3)(fetch)")}
<h2>Stacking order</h2>
{code('''
def bold(fn):
    def w(): return "<b>" + fn() + "</b>"
    return w
def italic(fn):
    def w(): return "<i>" + fn() + "</i>"
    return w
@bold
@italic
def text(): return "hi"
print(text())       # bold(italic(text)): the decorator nearest the def is applied first
''', "Bottom one wraps first, top one runs first")}
<h2>Decorators that keep state, and class-based decorators</h2>
{code('''
import functools
def count_calls(fn):
    @functools.wraps(fn)
    def wrapper(*a, **k):
        wrapper.calls += 1
        return fn(*a, **k)
    wrapper.calls = 0
    return wrapper

class CountCalls:
    def __init__(self, fn):
        functools.update_wrapper(self, fn)
        self.fn, self.calls = fn, 0
    def __call__(self, *a, **k):
        self.calls += 1
        return self.fn(*a, **k)

@count_calls
def a(): pass
@CountCalls
def b(): pass
a(); a(); b()
print(a.calls, b.calls)
''', "Function attribute vs class with __call__")}
<h2>Built-in decorators you should name</h2>
{table([["Decorator", "Use"],
["<code>@functools.lru_cache</code> / <code>@functools.cache</code>", "Memoise results of a pure function (arguments must be hashable)."],
["<code>@property</code>, <code>@x.setter</code>", "Computed or validated attributes in classes."],
["<code>@staticmethod</code>, <code>@classmethod</code>", "Methods that don't need the instance, or that get the class (factories)."],
["<code>@dataclass</code>", "Generates <code>__init__</code>, <code>__repr__</code>, <code>__eq__</code> for record classes."],
["<code>@contextlib.contextmanager</code>", "Turns a generator into a context manager."],
["<code>@abstractmethod</code>", "Forces subclasses to implement a method."],
["Framework ones", "Airflow <code>@task</code>/<code>@dag</code>, FastAPI <code>@app.get</code>, pytest <code>@pytest.fixture</code>, Flask routes."]])}
{code('''
import functools
@functools.lru_cache(maxsize=None)
def fib(n): return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(80), fib.cache_info())
''', "lru_cache turns exponential fib into linear")}
<h2>Decorating a class</h2>
{code('''
registry = {}
def register(cls):
    registry[cls.__name__] = cls
    return cls
@register
class CsvReader: pass
@register
class JsonReader: pass
print(sorted(registry))
''', "A plugin registry")}
{say("“A decorator is a function that takes a function and returns a new one that adds behaviour before or after it, without changing its code; @timer above a def is just load = timer(load). I write the wrapper with *args and **kwargs, return the result, and use functools.wraps to keep the name and docstring. For arguments like @retry(times=3) I add one more outer level. In my jobs I've used decorators for retries with backoff around S3 and API calls, timing and logging of pipeline steps, and caching lookups with lru_cache.”")}
{qa([
("When is a decorator executed?", "At definition time, when the module is imported and the def runs. The wrapper runs at each call."),
("Can a decorator change the arguments or the return value?", "Yes, the wrapper controls both; that's how validation, caching and retry decorators work."),
("How do you decorate a method?", "The same way; self is just the first positional argument in *args."),
("What does functools.wraps actually do?", "Copies __name__, __qualname__, __doc__, __module__ and __dict__ from the original, and sets __wrapped__ so tools can reach the original function.")])}
""")

L("t-context", G, "Context managers and the with statement", f"""
<p class="lede">Guaranteed setup and cleanup: files, DB connections, locks, temporary settings and timers.</p>
{code('''
with open("demo.txt", "w") as f:
    f.write("hello")
print(f.closed)          # closed automatically, even if an error had happened
''', "The classic: files")}
<h2>Writing one with a class</h2>
{code('''
class Timer:
    def __enter__(self):
        import time
        self.t0 = time.perf_counter()
        print("enter")
        return self                 # bound to the name after 'as'
    def __exit__(self, exc_type, exc, tb):
        print("exit, error:", exc_type.__name__ if exc_type else None)
        return False                # False: don't swallow the exception

with Timer() as t:
    print("working")
try:
    with Timer():
        1 / 0
except ZeroDivisionError:
    print("error still raised")
''', "__enter__ and __exit__")}
<h2>Writing one with contextlib</h2>
{code('''
from contextlib import contextmanager

@contextmanager
def db_transaction(conn_name):
    print(f"BEGIN on {conn_name}")
    try:
        yield conn_name            # the body of the with block runs here
        print("COMMIT")
    except Exception as e:
        print(f"ROLLBACK because {e!r}")
        raise
    finally:
        print("close connection")

with db_transaction("redshift"):
    print("insert rows")
try:
    with db_transaction("redshift"):
        raise ValueError("bad row")
except ValueError:
    pass
''', "@contextmanager: code before yield = enter, after = exit")}
<h2>Handy ones from the standard library</h2>
{code('''
from contextlib import suppress, ExitStack
import os, tempfile
with suppress(FileNotFoundError):
    os.remove("no_such_file.txt")
print("no crash")
with tempfile.TemporaryDirectory() as d, open(os.path.join(d, "a.txt"), "w") as f:
    f.write("x"); print(os.path.exists(d))
print(os.path.exists(d))
with ExitStack() as stack:
    files = [stack.enter_context(open(n, "w")) for n in ("p1.txt", "p2.txt")]
    print(len(files), "files open")
print(all(f.closed for f in files))
''', "suppress, several managers, ExitStack")}
{say("“A context manager guarantees cleanup. with calls __enter__ at the start and __exit__ at the end even if an exception happens; __exit__ gets the exception details and can suppress it by returning True. I write them either as a class or, more often, as a generator with @contextmanager, for example to wrap a database transaction with commit on success and rollback on error, or to time a pipeline step.”")}
{qa([
("What happens if an exception occurs inside with?", "__exit__ is called with the exception type, value and traceback. If it returns a truthy value, the exception is suppressed; otherwise it propagates."),
("Why use with open() instead of open() and close()?", "It closes the file even if an exception happens in between, and it's shorter. Without it you need try/finally."),
("Name some context managers you've used.", "open(), threading.Lock, tempfile.TemporaryDirectory, a DB connection (psycopg2 and sqlite3 connections commit or roll back in with), pytest.raises, and custom ones like a step timer or a transaction wrapper.")])}
""")

L("t-exceptions", G, "Exceptions and error handling", f"""
<p class="lede">try/except/else/finally, the exception hierarchy, custom exceptions, chaining with <code>from</code>, and EAFP vs LBYL.</p>
{code('''
def parse_amount(s):
    try:
        value = float(s)
    except (TypeError, ValueError) as e:
        print("bad input:", repr(s), "->", type(e).__name__)
        return None
    else:
        print("parsed ok")          # runs only if no exception
        return value
    finally:
        print("finally always runs")
print(parse_amount("12.5")); print(parse_amount("abc"))
''', "try / except / else / finally")}
{code('''
def f():
    try:
        return "from try"
    finally:
        print("cleanup before returning")
print(f())
''', "finally runs even after return")}
<h2>Hierarchy (the part you need)</h2>
<pre style="font:400 .85rem/1.5 var(--mono);background:var(--code-bg);padding:12px 14px;border-radius:8px;overflow-x:auto">BaseException
 ├── SystemExit, KeyboardInterrupt, GeneratorExit
 └── Exception
      ├── ArithmeticError → ZeroDivisionError, OverflowError
      ├── LookupError → IndexError, KeyError
      ├── ValueError → UnicodeDecodeError
      ├── TypeError, NameError → UnboundLocalError, AttributeError
      ├── OSError → FileNotFoundError, PermissionError, TimeoutError, ConnectionError
      ├── ImportError → ModuleNotFoundError
      ├── RuntimeError → RecursionError, NotImplementedError
      └── StopIteration</pre>
{note("warn", "Never write a bare except:", "<code>except:</code> also catches KeyboardInterrupt and SystemExit, so Ctrl+C can't stop your job. Catch <code>Exception</code> at most, and preferably the specific errors you expect.")}
<h2>Raising, re-raising and custom exceptions</h2>
{code('''
class DataQualityError(Exception):
    """Raised when a batch fails validation."""
    def __init__(self, table, bad_rows):
        super().__init__(f"{table}: {bad_rows} bad rows")
        self.table, self.bad_rows = table, bad_rows

def validate(table, rows):
    bad = sum(1 for r in rows if r.get("id") is None)
    if bad:
        raise DataQualityError(table, bad)

try:
    validate("orders", [{"id": 1}, {"id": None}])
except DataQualityError as e:
    print("caught:", e, "| bad rows =", e.bad_rows)
''', "A custom exception with extra fields")}
{code('''
import json
def load_config(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError("config is not valid JSON") from e
try:
    load_config("{bad json")
except ValueError as e:
    print(e, "| caused by:", type(e.__cause__).__name__)
''', "raise ... from ... keeps the original cause")}
<h2>EAFP vs LBYL</h2>
{code('''
d = {"a": 1}
# LBYL: Look Before You Leap
if "b" in d: v = d["b"]
else: v = 0
# EAFP: Easier to Ask Forgiveness than Permission (more Pythonic, and race-free for files)
try: v = d["b"]
except KeyError: v = 0
print(v)
''', "Two styles")}
<h2>assert and ExceptionGroup</h2>
{code('''
def avg(xs):
    assert xs, "list must not be empty"   # removed when Python runs with -O: not for validation
    return sum(xs) / len(xs)
print(avg([2, 4]))
try:
    raise ExceptionGroup("batch failed", [ValueError("row 3"), KeyError("id")])
except* ValueError as eg:
    print("value errors:", eg.exceptions)
except* KeyError as eg:
    print("key errors:", eg.exceptions)
''', "assert, and except* (Python 3.11+)")}
{say("“I catch specific exceptions as close as possible to where I can handle them, use else for the success path and finally or a context manager for cleanup. I never use a bare except. For pipelines I define custom exceptions like DataQualityError with useful fields, and I re-raise with raise ... from e so the original traceback isn't lost. I prefer EAFP, try first and handle KeyError or FileNotFoundError, which is more Pythonic and avoids race conditions.”")}
{qa([
("Difference between an error and an exception?", "Syntax errors are found before the code runs and can't be caught in that same file. Exceptions happen at runtime and can be caught."),
("What does raise with no argument do?", "Inside an except block, it re-raises the current exception with its original traceback."),
("Should finally contain return?", "No. A return in finally swallows any exception and overrides the try's return. Python 3.14 warns about it."),
("How do you log an exception with its traceback?", "<code>logger.exception('msg')</code> inside the except block, which logs at ERROR level with the traceback.")])}
""")
