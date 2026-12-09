from lib import *

G = "Revise"

def bank(id, title, lede, pairs):
    L(id, G, title, f'<p class="lede">{lede}</p>\n' + qa(pairs))

bank("qb-basic", "Question bank: basics (36)", "Short model answers. Say each in one or two sentences, then add an example if asked.", [
("What are Python's key features?", "High-level, interpreted (via bytecode), dynamically and strongly typed, garbage-collected, multi-paradigm (procedural, OOP, functional), with a huge standard library and ecosystem."),
("What are Python's built-in data types?", "Numbers (int, float, complex, bool), str, list, tuple, range, dict, set, frozenset, bytes, bytearray, NoneType."),
("Mutable vs immutable?", "Mutable objects (list, dict, set, bytearray) can change in place; immutable ones (int, float, str, tuple, frozenset, bytes) can't, so 'changing' them creates a new object."),
("List vs tuple?", "Both are ordered sequences. Lists are mutable and for growing collections; tuples are immutable, hashable if their items are, slightly lighter, and used for fixed records and dict keys."),
("Set vs list?", "Sets hold unique hashable items with O(1) average membership and no order; lists keep order and duplicates with O(n) membership."),
("What is a dictionary?", "A hash map of unique hashable keys to values with O(1) average get/set, insertion-ordered since 3.7."),
("What is PEP 8?", "Python's style guide: naming (snake_case, PascalCase for classes), 4-space indents, line length, imports at the top, whitespace rules."),
("What is the difference between = and ==?", "= binds a name to an object; == compares values."),
("is vs ==?", "is checks identity (same object); == checks equality of values. Use is only for None, True/False and sentinels."),
("What is None?", "The single object of NoneType meaning 'no value'; functions without return give None."),
("What does pass do?", "Nothing; it's a placeholder where a statement is syntactically required."),
("break vs continue?", "break exits the loop; continue skips to the next iteration."),
("What is the loop else clause?", "A block that runs when the loop finishes without break."),
("What is the ternary operator in Python?", "<code>a if condition else b</code>."),
("What does range() return?", "A lazy, immutable range object supporting len, indexing, slicing and fast membership."),
("How do you take input and convert it?", "input() always returns a str; convert with int(), float() and handle ValueError."),
("What is type casting?", "Converting between types with constructors like int(), float(), str(), list(), tuple(), set(), dict()."),
("What is slicing?", "seq[start:stop:step] returns a new sequence; bounds are clipped, negative indexes count from the end, step -1 reverses."),
("What are negative indexes?", "Positions counted from the end: -1 is the last item."),
("How do you comment in Python?", "# for line comments; docstrings (triple-quoted strings) document modules, classes and functions and are available as __doc__."),
("What is a docstring?", "The first string literal in a module, function or class; stored in __doc__ and shown by help()."),
("What is indentation used for?", "It defines code blocks; inconsistent indentation is a syntax error."),
("What are f-strings?", "Formatted string literals (3.6+): f'{name} has {count:,} rows'; fastest and most readable formatting."),
("split() vs join()?", "split breaks a string into a list on a separator; join glues an iterable of strings with the string it's called on."),
("append vs extend?", "append adds one object (even a list) as a single item; extend adds each item of an iterable."),
("remove vs pop vs del?", "remove by value, pop by index (returns it), del by index or slice (or deletes a name)."),
("How do you copy a list?", "Shallow: lst.copy(), lst[:], list(lst). Deep: copy.deepcopy(lst)."),
("How do you reverse a list?", "lst.reverse() in place, lst[::-1] or list(reversed(lst)) for a new one."),
("How do you sort a dict by value?", "dict(sorted(d.items(), key=lambda kv: kv[1]))."),
("How do you merge two dicts?", "d1 | d2 (3.9+), {**d1, **d2}, or d1.update(d2) in place; the right side wins."),
("What does enumerate do?", "Yields (index, item) pairs; start= sets the first index."),
("What does zip do?", "Pairs items from several iterables, stopping at the shortest (strict=True raises if lengths differ)."),
("What is a module vs a package?", "A module is a .py file; a package is a directory of modules (usually with __init__.py)."),
("What is __name__ == '__main__'?", "True only when the file is run directly, so code under it doesn't run on import."),
("Python 2 vs Python 3?", "Python 2 reached end of life in 2020. Key changes in 3: print is a function, / is true division, str is Unicode text (bytes separate), range/map/zip are lazy, f-strings, type hints."),
("What is pip and a virtual environment?", "pip installs packages; a venv isolates a project's packages and Python version from others."),
])

bank("qb-mid", "Question bank: intermediate (35)", "The questions most often asked of 4–8 year engineers.", [
("Explain *args and **kwargs.", "*args gathers extra positional arguments into a tuple, **kwargs gathers extra keyword arguments into a dict; at a call site * and ** unpack sequences and dicts."),
("What is a lambda? Limitations?", "An anonymous single-expression function, mostly used as a key or small callback; no statements, no annotations, harder to debug."),
("map, filter, reduce?", "map applies a function to each item, filter keeps items where a function is truthy (both lazy), reduce (functools) folds items into one value."),
("What is a list comprehension? When not to use one?", "A concise expression that builds a list with optional filtering. Avoid for side effects, complex logic, or deep nesting."),
("Generator vs list?", "A generator produces values lazily with constant memory and can be iterated once; a list stores all values and supports indexing and multiple passes."),
("What does yield do?", "Returns a value and pauses the function, keeping its state, until the next next() call."),
("Iterator vs iterable?", "An iterable has __iter__ returning an iterator; an iterator has __next__ and raises StopIteration when done."),
("What is a decorator?", "A callable that takes a function and returns a replacement that adds behaviour; @d above def f means f = d(f)."),
("Why functools.wraps?", "To copy the wrapped function's name, docstring and other metadata to the wrapper."),
("What is a closure?", "An inner function that remembers variables from its enclosing scope after that scope has finished."),
("Explain LEGB.", "Name lookup order: Local, Enclosing, Global, Built-in."),
("global vs nonlocal?", "global rebinds a module-level name; nonlocal rebinds a name in the nearest enclosing function."),
("What is a context manager?", "An object with __enter__/__exit__ used by with to guarantee setup and cleanup; easiest to write with @contextmanager."),
("How does exception handling work?", "try runs code; except handles matching exceptions; else runs when there was no exception; finally always runs."),
("How do you create a custom exception?", "Subclass Exception (or a more specific built-in), add fields if useful, and raise it."),
("What is raise from?", "Exception chaining: raise NewError(...) from e keeps the original as __cause__ in the traceback."),
("Shallow vs deep copy?", "Shallow copies the container but shares nested objects; deep copies everything recursively."),
("How is memory managed?", "Reference counting frees objects immediately at zero references; a generational cyclic GC collects reference cycles; small objects come from pymalloc pools."),
("What is the GIL?", "A lock in CPython allowing one thread to run Python bytecode at a time; it limits CPU-bound threading but not I/O-bound threading."),
("Thread vs process?", "Threads share memory and are good for I/O; processes have separate memory and GILs and are good for CPU-bound work."),
("@staticmethod vs @classmethod?", "staticmethod gets no implicit argument; classmethod gets the class (cls) and is used for alternative constructors."),
("What is self?", "The instance passed automatically as the first argument of instance methods."),
("What is __init__ vs __new__?", "__new__ creates the instance, __init__ initialises it."),
("__str__ vs __repr__?", "__str__ is user-friendly for print; __repr__ is an unambiguous developer view used in containers and the REPL."),
("What is inheritance and MRO?", "A class reuses another's attributes; with multiple inheritance Python searches classes in C3 MRO order, visible in Class.__mro__."),
("What are dunder methods?", "Special methods like __len__, __eq__, __iter__ that hook objects into Python syntax and built-ins."),
("What is a dataclass?", "A decorator that generates __init__, __repr__ and __eq__ (and optionally ordering, immutability, slots) from annotated fields."),
("What is duck typing?", "Using an object by what it can do (its methods) rather than its type."),
("How do you handle missing dict keys?", "d.get(k, default), k in d, setdefault, defaultdict, or try/except KeyError."),
("What is Counter?", "A dict subclass for counting hashable items, with most_common, arithmetic and elements()."),
("How do you read a large file?", "Iterate the file object line by line or read fixed-size chunks in a generator; never read() it all."),
("json.load vs json.loads?", "load reads from a file object; loads parses a string."),
("How do you parse and format dates?", "datetime.strptime(s, fmt) parses; dt.strftime(fmt) formats; fromisoformat for ISO strings."),
("How do you work with time zones?", "zoneinfo.ZoneInfo('Asia/Kolkata'); replace(tzinfo=) to attach, astimezone() to convert; store UTC."),
("What are type hints?", "Optional annotations (int, list[str], X | None) checked by tools like mypy, not at runtime."),
])

bank("qb-adv", "Question bank: advanced (30)", "What separates a senior answer: internals, performance and trade-offs.", [
("How does a dict work internally?", "Open-addressing hash table: hash(key) picks a slot, collisions probe other slots; since 3.6 entries live in a compact array ordered by insertion with a separate index table; it resizes when about two-thirds full."),
("Why must dict keys be immutable?", "The hash must not change while the key is stored; otherwise the entry becomes unreachable."),
("What does __slots__ do?", "Replaces the per-instance __dict__ with fixed slots, saving memory and speeding attribute access, at the cost of not adding new attributes."),
("What is a metaclass?", "The class of a class (type by default); it controls class creation. Rarely needed: decorators or __init_subclass__ usually suffice."),
("What is a descriptor?", "An object with __get__/__set__/__delete__ that controls attribute access on another class; property, classmethod and functions are descriptors."),
("What is monkey patching?", "Changing a module or class at runtime, e.g. replacing a function in tests; mock.patch does it safely and undoes it."),
("How do you profile Python code?", "cProfile/pstats for function-level time, timeit for snippets, tracemalloc for memory, py-spy for sampling running processes."),
("How would you speed up slow Python?", "Better algorithm and data structure first; built-ins and comprehensions; avoid repeated work (caching); vectorise with NumPy/pandas/Polars; multiprocessing for CPU; Spark for scale."),
("What is the difference between asyncio and threads?", "asyncio is single-threaded cooperative multitasking with explicit await points; threads are pre-emptive. asyncio scales to many concurrent I/O tasks with less overhead but needs async libraries."),
("What is free-threaded Python?", "An optional CPython build (experimental in 3.13, supported in 3.14) without the GIL, allowing threads to run Python code in parallel; not the default and some C extensions aren't ready."),
("How does garbage collection handle cycles?", "The cyclic collector tracks container objects in three generations and periodically finds groups reachable only from each other, then frees them."),
("What are weak references?", "References that don't keep an object alive (weakref); used for caches and observer lists."),
("What is the difference between a generator and a coroutine?", "A generator produces values with yield; an async coroutine (async def) is awaited and suspended at await points. Old-style coroutines used send() on generators."),
("What is yield from?", "Delegates iteration to a sub-generator, forwarding send/throw, and returns its return value."),
("How do you make a class iterable?", "Define __iter__ returning an iterator, usually written as a generator method."),
("What is pickling? Risks?", "Serialising objects to bytes with pickle; never unpickle untrusted data because it can execute code. Prefer JSON or Parquet for data exchange."),
("How do you prevent SQL injection?", "Always use parameterised queries with driver placeholders; validate identifiers against an allow-list."),
("What is EAFP?", "'Easier to ask forgiveness than permission': try the operation and handle exceptions instead of pre-checking, which also avoids race conditions."),
("What's the cost of exceptions?", "Setting up try is nearly free since 3.11 (zero-cost); raising is relatively expensive, so don't use exceptions for normal control flow in hot loops."),
("Explain functools.lru_cache trade-offs.", "Speeds repeated pure calls; arguments must be hashable; unbounded caches leak memory; caches on methods hold references to self."),
("How do you write thread-safe code?", "Avoid shared mutable state; use queue.Queue for hand-offs, locks for critical sections, and immutable data."),
("multiprocessing gotchas?", "Data is pickled between processes (cost and picklability), start method spawn needs the main guard, and memory is duplicated."),
("What is a virtual environment really?", "A folder with a Python symlink/copy and its own site-packages; activating it puts its bin first on PATH."),
("How do you package code for Glue and Lambda?", "Glue: --additional-python-modules (pip) or a wheel/zip in S3 with --extra-py-files. Lambda: zip with dependencies, layers, or a container image."),
("What changed in Python 3.11 that matters for performance?", "The Faster CPython work: adaptive specialising interpreter, cheaper frames and zero-cost exceptions, typically 10–60% faster."),
("What is structural pattern matching good for?", "Branching on the shape of data (dicts, sequences, classes) with destructuring, e.g. routing different event types."),
("What is the difference between deepcopy and pickle/unpickle?", "Both make independent copies; deepcopy works in memory and handles cycles, pickle produces bytes you can store or send."),
("How do you handle configuration securely?", "Environment variables or Secrets Manager/SSM Parameter Store, never hard-coded secrets; validate config at startup."),
("How do you test code that calls AWS?", "Unit tests with moto or botocore Stubber, dependency injection of clients, and integration tests against a real sandbox account."),
("How do you design a reusable data pipeline in Python?", "Small pure transform functions, I/O at the edges, configuration-driven, generators for streaming, logging and metrics, idempotent writes, and tests per transform."),
])

bank("qb-scenario", "Scenario questions (15)", "Open questions where they want your reasoning. Structure: clarify → approach → trade-offs → how you'd verify.", [
("Your Python job runs out of memory on a 30 GB file. What do you do?", "Stop loading it all: stream line by line or in chunks, keep only aggregates, use generators. If aggregates are large, partition by key to disk. Read only needed columns (Parquet/pyarrow). If it's recurring and large, move it to Spark or Athena."),
("A Lambda that calls an external API times out intermittently.", "Add timeouts and retries with exponential backoff and jitter for transient errors, reuse HTTP sessions and clients outside the handler, parallelise independent calls with threads or asyncio, send failures to a DLQ, and alarm on error rate."),
("You need to call an API for 1 million IDs.", "Batch IDs if the API allows, run calls concurrently with a bounded thread pool or asyncio semaphore under the rate limit, checkpoint progress so reruns resume, write results incrementally, and track failures for replay."),
("Duplicates appear after a job is rerun.", "Make writes idempotent: stage then MERGE/upsert on a business key, or overwrite by partition; dedupe with the latest-record-per-key logic; add a uniqueness check to data quality."),
("A dict-based lookup in your job is slow.", "Check the key: are you rebuilding the dict per row, using unhashable keys converted on the fly, or doing list lookups instead? Build once, use tuples as composite keys, and profile with cProfile."),
("Your script must process files as they land in S3.", "S3 event notification to SQS or EventBridge, a Lambda (or Glue/ECS for big files) that processes one object idempotently, with a DLQ and retries."),
("How do you make a long-running Python job restartable?", "Checkpoint progress (last processed key or offset) to DynamoDB/S3, make each unit idempotent, and process in deterministic order so restarts resume safely."),
("Floating-point totals don't match the finance report.", "Use Decimal for money with explicit quantize and rounding mode, or integers in paise/cents, and round only at the end."),
("Dates are off by 5:30 hours in reports.", "Naive datetimes interpreted in different zones. Make timestamps timezone-aware, store UTC, convert to IST only for display, and check the source's zone."),
("Code review: a function uses a bare except and print statements.", "Catch specific exceptions, log with logging (logger.exception for tracebacks), and re-raise or route bad records instead of silently passing."),
("Your pipeline must validate 200 columns.", "Rules as configuration (schema, types, ranges, regexes), a generic validator, results aggregated per rule, quarantine of bad rows, and thresholds that fail the job."),
("How would you speed up a CPU-heavy transformation in pure Python?", "Profile first; improve the algorithm; use built-ins and vectorised libraries; multiprocessing for parallel CPU; or push the logic into Spark/SQL."),
("Explain how you'd structure a Python project for Glue jobs.", "src layout with a package of transforms, thin job entry scripts, config per environment, unit tests with pytest and local Spark, CI that builds a wheel and deploys scripts to S3."),
("How do you handle schema drift in incoming JSON?", "Parse defensively (get with defaults), validate known fields, capture unknown fields in a raw column or log, version schemas, and alert on new fields rather than failing silently."),
("Tell me about a Python optimisation you made.", "Use STAR: the slow job, measurement (profiling numbers), the change (e.g., replacing nested loops with a dict join, threading S3 reads), and the result (runtime and cost reduction)."),
])

L("r-cheats", G, "Cheat sheet", f"""
<p class="lede">One page to read the night before.</p>
<h2>Complexity</h2>
{table([["Operation", "list", "dict / set"],
["Index / key lookup", "O(1)", "O(1) avg"],
["<code>x in c</code>", "O(n)", "O(1) avg"],
["Append / add", "O(1) amortised", "O(1) avg"],
["Insert / delete at front", "O(n) (use deque)", "—"],
["Delete by key / value", "O(n)", "O(1) avg"],
["Sort", "O(n log n)", "—"],
["Copy", "O(n)", "O(n)"]])}
<h2>Idioms to reach for</h2>
{table([["Task", "Idiom"],
["Count things", "<code>Counter(items).most_common(k)</code>"],
["Group things", "<code>g = defaultdict(list); g[key].append(x)</code>"],
["Dedupe keeping order", "<code>list(dict.fromkeys(items))</code>"],
["Seen before?", "<code>seen = set()</code>"],
["Lookup instead of nested loops", "<code>idx = {r['id']: r for r in rows}</code>"],
["Sort by several keys", "<code>sorted(rows, key=lambda r: (r['a'], -r['b']))</code>"],
["Top k", "<code>heapq.nlargest(k, items, key=...)</code>"],
["Batches", "<code>[xs[i:i+n] for i in range(0, len(xs), n)]</code> / generator with islice"],
["Pairs / columns", "<code>zip(a, b)</code>, <code>zip(*rows)</code>"],
["Index and item", "<code>for i, x in enumerate(xs, 1)</code>"],
["Swap", "<code>a, b = b, a</code>"],
["Reverse", "<code>s[::-1]</code>"],
["Safe nested get", "<code>d.get('a', {}).get('b')</code>"],
["Timing", "<code>time.perf_counter()</code>"],
["Read big file", "<code>for line in f:</code>"]])}
<h2>Strings</h2>
<p><code>strip lstrip rstrip split rsplit join replace find index count startswith endswith upper lower title capitalize swapcase casefold isalpha isdigit isalnum isspace zfill center ljust rjust partition removeprefix removesuffix splitlines translate maketrans encode format</code></p>
<h2>Lists, dicts, sets</h2>
<p>List: <code>append extend insert pop remove index count sort reverse copy clear</code>. Dict: <code>get setdefault pop popitem update keys values items fromkeys copy clear |</code>. Set: <code>add update discard remove pop union | intersection &amp; difference - symmetric_difference ^ issubset issuperset isdisjoint</code>.</p>
<h2>datetime formats</h2>
<p><code>%Y</code> 2026 · <code>%m</code> 12 · <code>%d</code> 09 · <code>%H</code> 18 · <code>%I</code> 06 · <code>%p</code> PM · <code>%M</code> minutes · <code>%S</code> seconds · <code>%f</code> microseconds · <code>%b</code> Dec · <code>%B</code> December · <code>%a</code> Wed · <code>%A</code> Wednesday · <code>%j</code> day of year · <code>%z</code> +0530 · <code>%Z</code> IST.</p>
<h2>Decorator skeleton</h2>
{code('''
import functools
def deco(arg):                       # drop this level if no arguments
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            # before
            result = fn(*args, **kwargs)
            # after
            return result
        return wrapper
    return decorator
''', "Copy this shape", run=False)}
<h2>Answer formula</h2>
<p>Theory: <b>define → tiny example → where I used it → trade-off</b>. Coding: <b>clarify → example → brute force → optimise → test edge cases → complexity</b>.</p>
""")

MOCKS = [
 ("mock-1", "Mock round 1 (45 minutes)", [
   "Theory (10 min): explain mutable vs immutable with an example of a bug it causes; explain *args/**kwargs.",
   "Coding 1 (8 min): <a href='#s-vowels'>count vowels and consonants</a>.",
   "Coding 2 (10 min): <a href='#l-second-largest'>second largest without sort</a>.",
   "Coding 3 (12 min): <a href='#d-group-by'>group records and aggregate</a>.",
   "Wrap-up (5 min): say the complexity of each, and how each would work on 100 million rows."]),
 ("mock-2", "Mock round 2 (50 minutes)", [
   "Theory (12 min): generators vs lists and a real use; write a decorator on paper and explain wraps; what is the GIL.",
   "Coding 1 (10 min): <a href='#f-retry'>retry decorator with backoff</a>.",
   "Coding 2 (10 min): <a href='#s-compress'>string compression</a>.",
   "Coding 3 (13 min): <a href='#dt-parse-formats'>parse dates in many formats</a>.",
   "Wrap-up (5 min): how you'd test these with pytest."]),
 ("mock-3", "Mock round 3 (60 minutes, senior)", [
   "Theory (15 min): how dicts work internally; threads vs processes vs asyncio for S3 downloads; how you'd make a pipeline idempotent.",
   "Coding 1 (12 min): <a href='#de-dedupe-latest'>latest record per key</a>.",
   "Coding 2 (13 min): <a href='#de-flatten-json'>flatten nested JSON</a>.",
   "Coding 3 (15 min): <a href='#de-scd2'>SCD Type 2 in plain Python</a>.",
   "Wrap-up (5 min): what you'd change to run this daily on 50 GB."]),
]
for id, title, steps in MOCKS:
    L(id, G, title, f"""
<p class="lede">Set a timer, use the <a href="#pad">Practice pad</a> with the solution pages closed, and talk out loud as if an interviewer is listening.</p>
{ol(steps)}
<h2>Score yourself</h2>
{table([["Area", "0", "1", "2"],
["Clarifying questions", "None", "Some", "Inputs, edge cases and scale"],
["Correctness", "Fails examples", "Passes the example", "Passes edge cases too"],
["Approach", "Only brute force", "Optimal but unexplained", "Brute → optimal with reasons"],
["Pythonic code", "Index loops everywhere", "Some idioms", "Comprehensions, built-ins, clear names"],
["Complexity and scale", "Not mentioned", "Big-O only", "Big-O plus what changes at scale"]])}
<p>8–10: ready. 5–7: redo the problems you missed in two days. Below 5: go back to the matching lessons in the <a href="#plan30">30-day plan</a>.</p>
""")
