"""Plain-language explanations shown behind the i buttons. Loaded first, so L() and P() can pick them up."""
from lib import SIMPLE, FACTX, ex

# ---------------- Core lessons ----------------
SIMPLE.update({
"t-types": ex(
 "Every value in Python has a <b>type</b> (number, text, list…). Some types can be <b>changed after they are made</b> (mutable: list, dict, set). Others <b>can never change</b> (immutable: int, str, tuple); “changing” them really makes a brand-new value.",
 "A whiteboard (mutable) can be erased and rewritten. A printed page (immutable) can't; to change it you print a new page.",
 "nums = [1, 2]; nums.append(3)   # same list, changed\ns = 'hi';  s = s + '!'           # new string made",
 "Mutable = edit in place (list, dict, set). Immutable = make new (int, str, tuple). Only immutables can be dict keys."),
"t-operators": ex(
 "Operators are the symbols that do work on values: <code>+ - * /</code> for maths, <code>== &lt; &gt;</code> to compare, <code>and or not</code> for logic, <code>in</code> to check membership, <code>is</code> to check “same object”. The <b>ternary operator</b> is just an if-else squeezed into one line that gives back a value.",
 "Ternary is like a one-line instruction to a shopkeeper: “give me tea if it's morning, else coffee”.",
 "drink = 'tea' if hour &lt; 12 else 'coffee'\n7 // 2  -> 3   (whole-number division)\n7 % 2   -> 1   (remainder)",
 "<code>X if condition else Y</code>. // gives the floor, % gives the remainder, is checks identity, == checks value."),
"t-control": ex(
 "Control flow decides <b>which lines run and how many times</b>. <code>if</code> chooses a path, <code>for</code> repeats over items, <code>while</code> repeats until a condition is false, <code>break</code> stops the loop, <code>continue</code> skips to the next round, and a loop's <code>else</code> runs only if the loop was never broken.",
 "Checking parcels on a belt: <i>for</i> each parcel look at it; <i>continue</i> if it's not yours; <i>break</i> when you find yours; <i>else</i> (belt ended, never broke) means “mine never came”.",
 None,
 "break = leave the loop, continue = skip this one, pass = do nothing, loop-else = “not found”."),
"t-strings": ex(
 "A string is <b>text</b>: a sequence of characters in quotes. You can read characters by position (<code>s[0]</code>), cut pieces (<code>s[2:5]</code>) and use methods like <code>upper()</code>, <code>split()</code>, <code>replace()</code>. Strings <b>never change</b>; every method gives you a new string.",
 "A string is like a necklace of letter beads that is glued shut: you can look at any bead or copy a part, but to change it you make a new necklace.",
 "s = 'python'\ns[0] -> 'p'   s[-1] -> 'n'   s[::-1] -> 'nohtyp'\ns.upper() -> 'PYTHON'   (s itself is still 'python')",
 "Index from 0, slice [start:stop:step], methods return new strings, join lists with ''.join()."),
"t-lists": ex(
 "A list is an <b>ordered, changeable collection</b> in square brackets. It can grow, shrink, hold duplicates and mixed types. Adding at the end is fast; adding or removing at the front is slow because everything shifts.",
 "A list is like a train: you can add coaches at the end easily, but adding one right behind the engine means shuffling every coach.",
 "items = [3, 1, 2]\nitems.append(5)    # [3, 1, 2, 5]\nitems.sort()       # [1, 2, 3, 5]  (sorts in place)\nsorted(items)      # returns a NEW sorted list",
 "List = ordered + mutable. append O(1), insert(0)/pop(0) O(n), x in list O(n)."),
"t-tuples": ex(
 "A tuple is like a list that is <b>locked</b>: ordered, but you cannot add, remove or change items. Because it's locked, it can be used as a dictionary key and is safe to share.",
 "A tuple is a sealed envelope with a fixed set of papers: latitude and longitude, (customer_id, date). A list is an open folder you keep adding to.",
 "point = (17.38, 78.48)\nlat, lon = point          # unpacking\nsingle = (5,)            # one-item tuple needs the comma",
 "Tuple = ordered + immutable + hashable. Use for fixed records and composite keys."),
"t-sets": ex(
 "A set is a bag of <b>unique</b> items with <b>no order</b>. Checking “is this item in the set?” is instant even with millions of items. Sets also do maths: union (|), intersection (&amp;), difference (-).",
 "A guest list at a wedding gate: each name appears once, and the guard can check a name instantly without reading the whole list.",
 "seen = {101, 102}\n103 in seen        -> False (fast)\n{1, 2} | {2, 3}    -> {1, 2, 3}\n{1, 2} &amp; {2, 3}    -> {2}",
 "Set = unique + unordered + fast lookup. Empty set is set(), not {}."),
"t-dicts": ex(
 "A dictionary stores <b>key → value</b> pairs. You look up a value by its key instantly, instead of searching. Keys are unique and must be unchangeable (str, int, tuple). Since Python 3.7 it remembers the order you inserted keys.",
 "A phone's contacts app: you type a name (key) and get the number (value) immediately; two contacts can't have the exact same name.",
 "emp = {'id': 7, 'city': 'Hyderabad'}\nemp['city']            -> 'Hyderabad'\nemp.get('salary', 0)   -> 0  (no error if missing)",
 "Dict = key → value, O(1) lookup, keys hashable, get() for safe reads."),
"t-compare-ds": ex(
 "Pick the structure by the <b>question you ask most</b>: “what's at position 3?” → list/tuple. “Have I seen this?” → set. “What's the value for this key?” → dict. “Must it never change?” → tuple.",
 "List = queue of people, tuple = printed ticket, set = guest list, dict = contact book.",
 None,
 "Order → list/tuple. Unique + fast check → set. Lookup by key → dict. Locked → tuple."),
"t-comprehensions": ex(
 "A comprehension is a <b>short way to build a new list, dict or set from another collection</b> in one line, optionally filtering items. With round brackets it becomes a generator, which makes items one at a time instead of storing them all.",
 "Like telling an assistant in one sentence: “from this basket, give me the squares of all the even numbers.”",
 "[n * n for n in nums if n % 2 == 0]       # list\n{w: len(w) for w in words}                # dict\nsum(n * n for n in nums)                  # generator, no list stored",
 "[result for item in collection if condition]. Square brackets store everything; round brackets stream."),
"t-functions": ex(
 "A function is a <b>named, reusable block of code</b> that takes inputs (parameters) and gives back an output (return). <code>*args</code> collects any number of extra positional inputs into a tuple; <code>**kwargs</code> collects extra named inputs into a dict.",
 "A function is a juice machine: put fruits in (arguments), get juice out (return value). *args is “any number of fruits”, **kwargs is “extra options like sugar=False”.",
 "def total(*args, **kwargs):\n    return sum(args), kwargs\ntotal(1, 2, 3, tax=True)   -> (6, {'tax': True})",
 "*args = tuple of extra positionals, **kwargs = dict of extra named ones. Never use a mutable default like []."),
"t-scope": ex(
 "<b>Scope</b> means “where can this variable be seen?”. Python looks for a name in four places, in order: <b>L</b>ocal (inside this function), <b>E</b>nclosing (the outer function), <b>G</b>lobal (the file), <b>B</b>uilt-in (like len). A <b>closure</b> is an inner function that remembers variables from its outer function even after the outer one finished.",
 "Looking for your keys: first your pocket (local), then your bag (enclosing), then the house (global), then the building's lost-and-found (built-in).",
 "def make_counter():\n    n = 0\n    def inc():\n        nonlocal n; n += 1; return n\n    return inc      # inc remembers n: a closure",
 "LEGB order. Assigning inside a function makes the name local unless you say global/nonlocal."),
"t-lambda": ex(
 "<b>lambda</b> makes a tiny one-line function without a name. <b>map</b> applies a function to every item, <b>filter</b> keeps items that pass a test, <b>reduce</b> combines all items into one value. <b>zip</b> pairs items from lists; <b>enumerate</b> gives index and item together.",
 "map = stamp every letter, filter = keep only letters for Hyderabad, reduce = add up all the postage, zip = pair each letter with its envelope.",
 "sorted(emps, key=lambda e: e['salary'])\nlist(zip(['a', 'b'], [1, 2]))   -> [('a', 1), ('b', 2)]\nfor i, x in enumerate(['p', 'q']): ...   # 0 p, 1 q",
 "lambda is mostly used as a sort key. Comprehensions usually read better than map/filter."),
"t-iterators": ex(
 "An <b>iterable</b> is anything you can loop over (list, string, file). An <b>iterator</b> is the object that hands you the next item each time you ask (<code>next()</code>) and says “done” with StopIteration. A for loop quietly creates an iterator and keeps calling next().",
 "An iterable is a book; an iterator is your bookmark that moves forward one page each time. You can start many bookmarks in one book, but a bookmark only moves forward.",
 "it = iter([10, 20])\nnext(it) -> 10\nnext(it) -> 20\nnext(it) -> StopIteration (finished)",
 "Iterable has __iter__; iterator has __next__ and is single-use."),
"t-generators": ex(
 "A generator is a function that uses <b>yield</b> instead of return. Each time you ask for a value, it runs until the next yield, hands over one value and <b>pauses</b>, remembering where it stopped. So it produces items one at a time and uses almost no memory.",
 "A list is a full water tank: everything stored up front. A generator is a tap: water comes only when you open it, one glass at a time.",
 "def read_rows(path):\n    with open(path) as f:\n        for line in f:\n            yield line.strip()   # one line at a time, 50 GB file is fine",
 "yield = give one value and pause. Generators are lazy, memory-light and single-use."),
"t-decorators": ex(
 "A decorator is a function that <b>wraps another function to add extra behaviour</b> (timing, logging, retry) <b>without changing its code</b>. Writing <code>@timer</code> above a function is the same as saying <code>func = timer(func)</code>.",
 "A gift wrapper: the gift (your function) stays the same, but the wrapping adds something around it, like a card that says how long it took to open.",
 "@timer\ndef load(): ...\n# same as: load = timer(load)\n# calling load() now runs timer's wrapper, which calls the real load",
 "Decorator = function in, wrapped function out. Use *args, **kwargs, return the result, and functools.wraps."),
"t-context": ex(
 "A context manager handles <b>setup and cleanup automatically</b> with the <code>with</code> statement. Whatever happens inside the block, even an error, the cleanup (close the file, release the lock, commit or rollback) is guaranteed to run.",
 "A hotel room key card: entering turns the lights on (setup), and when you leave the lights go off by themselves (cleanup), even if you leave in a hurry.",
 "with open('data.csv') as f:\n    rows = f.read()\n# file is closed here automatically, even if read() failed",
 "with = guaranteed cleanup. Write your own with __enter__/__exit__ or @contextmanager."),
"t-exceptions": ex(
 "An exception is Python's way of saying “something went wrong here”. <code>try</code> runs risky code, <code>except</code> handles a specific problem, <code>else</code> runs only if nothing went wrong, and <code>finally</code> always runs (good for cleanup).",
 "A cricket fielder: try to catch the ball; except if dropped, do the backup plan; else celebrate the catch; finally walk back to your position either way.",
 "try:\n    amt = float(text)\nexcept ValueError:\n    amt = 0.0        # handle the bad input\nfinally:\n    print('checked')",
 "Catch specific exceptions, never bare except. raise ... from e keeps the original cause."),
"t-oop": ex(
 "<b>Object-oriented programming</b> groups data and the functions that use it into a <b>class</b> (the blueprint). Each <b>object</b> made from it has its own data. <code>self</code> means “this particular object”. Inheritance lets a new class reuse an existing one and change only what's different.",
 "A class is a house blueprint; objects are the actual houses built from it; each house has its own paint colour (instance data) but the same design (methods).",
 "class Account:\n    def __init__(self, owner):\n        self.owner = owner      # data of THIS object\n    def greet(self):\n        return 'Hi ' + self.owner",
 "Class = blueprint, object = thing built, self = this object, inheritance = reuse and change."),
"t-dunder": ex(
 "<b>Dunder</b> (double-underscore) methods like <code>__init__</code>, <code>__str__</code>, <code>__len__</code>, <code>__eq__</code> are special names Python calls for you behind the scenes, so your objects work with <code>print</code>, <code>len()</code>, <code>==</code>, <code>+</code> and loops. A <b>dataclass</b> writes the common ones for you.",
 "Dunder methods are like a device's standard plugs: if your gadget has a USB socket (__len__), any charger (len()) works with it.",
 "len(obj)   -> calls obj.__len__()\nprint(obj) -> calls obj.__str__()\na == b     -> calls a.__eq__(b)",
 "Dunders connect your class to Python syntax. @dataclass writes __init__, __repr__, __eq__."),
"t-memory": ex(
 "Python keeps every value as an object in memory and counts how many names point to it. When the count drops to zero, the memory is freed. <code>==</code> asks “same value?”, <code>is</code> asks “same object?”. A <b>shallow copy</b> copies the outer box only; a <b>deep copy</b> copies everything inside too.",
 "Shallow copy is photocopying the cover page of a file but sharing the same papers inside; deep copy photocopies every paper.",
 "a = [[1]]; b = a.copy(); b[0].append(2)\na -> [[1, 2]]   # inner list was shared (shallow)",
 "== value, is identity. copy() is shallow; deepcopy() copies nested data."),
"t-datetime": ex(
 "The <code>datetime</code> module gives you <b>date</b> (day), <b>time</b> (clock), <b>datetime</b> (both) and <b>timedelta</b> (a duration). <b>strptime</b> turns text into a datetime (p = parse); <b>strftime</b> turns a datetime into text (f = format). Store times in UTC and convert for display.",
 "strptime is reading a date written on paper into your calendar; strftime is writing a calendar date back onto paper in the style you want.",
 "datetime.strptime('09/12/2026', '%d/%m/%Y')   -> datetime(2026, 12, 9)\ndt.strftime('%Y-%m-%d')                        -> '2026-12-09'\ndate(2026, 12, 9) + timedelta(days=30)",
 "p = parse (text → date), f = format (date → text). timedelta has days, not months."),
"t-files": ex(
 "Open a file with <code>with open(path, mode, encoding='utf-8')</code>, read or write it, and it closes itself. Use the <b>csv</b> module for CSV (it handles commas inside quotes) and <b>json</b> for JSON: <code>loads/dumps</code> work with strings, <code>load/dump</code> with files.",
 "json.dumps packs a Python dict into a parcel (text); json.loads unpacks the parcel back into a dict.",
 "with open('a.json') as f:\n    data = json.load(f)        # file -> dict\ntext = json.dumps(data)        # dict -> string",
 "Always with + encoding. Big file: loop line by line. s = string versions (loads/dumps)."),
"t-regex": ex(
 "A regular expression is a <b>search pattern for text</b>: “a 4-digit number, a dash, 2 digits…”. <code>re.search</code> finds the first match anywhere, <code>re.findall</code> returns all matches, <code>re.sub</code> replaces matches.",
 "Like a stencil: you slide it over the text and it lights up wherever the shape fits.",
 "re.findall(r'\\d+', 'id=12 qty=5')   -> ['12', '5']\n\\d digit  \\w letter/digit/_  \\s space  + one or more  * zero or more",
 "Use raw strings r'...'. search = anywhere, match = start only, findall = all."),
"t-db": ex(
 "Python talks to databases through <b>drivers</b> that follow one standard (DB-API): connect → cursor → execute SQL → fetch rows → commit → close. <b>JDBC</b> is the Java version of this idea (used by Spark and Glue); <b>ODBC</b> is a language-neutral version used through pyodbc.",
 "The driver is a translator between Python and the database. JDBC is the same translator service but for Java-world tools like Spark.",
 "conn = psycopg2.connect(...)\ncur = conn.cursor()\ncur.execute('SELECT * FROM t WHERE id = %s', (7,))   # bound parameter\nrows = cur.fetchall(); conn.commit()",
 "Never put values into SQL with f-strings: pass them as parameters. Bulk loads: S3 + COPY."),
"t-concurrency": ex(
 "<b>Concurrency</b> = doing many tasks in overlapping time. In normal Python, the <b>GIL</b> lets only one thread run Python code at a time. So <b>threads</b> help when tasks mostly <i>wait</i> (S3, APIs, DB), <b>processes</b> help when tasks mostly <i>calculate</i>, and <b>asyncio</b> handles thousands of waiting tasks on one thread.",
 "One cook (GIL) in a kitchen: while rice boils (waiting = I/O), the cook can chop vegetables for another dish (threads help). But if every dish needs constant chopping (CPU work), you need more kitchens (processes).",
 None,
 "Waiting work → threads/asyncio. Calculating work → processes. Too big for one machine → Spark."),
"t-stdlib": ex(
 "Python ships with ready-made tools so you don't write common logic yourself: <b>Counter</b> counts, <b>defaultdict</b> groups, <b>deque</b> is a fast queue, <b>itertools</b> chains and slices iterators, <b>heapq</b> finds top-k, <b>functools</b> caches results.",
 "A well-stocked toolbox: instead of building a screwdriver every time, you pick the right one off the shelf.",
 "Counter('banana').most_common(1)     -> [('a', 3)]\nd = defaultdict(list); d['x'].append(1)\nheapq.nlargest(3, scores)",
 "Count → Counter, group → defaultdict(list), queue → deque, top-k → heapq."),
"t-modules": ex(
 "A <b>module</b> is one .py file; a <b>package</b> is a folder of modules. <code>import</code> loads them once and caches them. Code under <code>if __name__ == '__main__':</code> runs only when you run that file directly, not when another file imports it. A <b>virtual environment</b> gives each project its own set of installed packages.",
 "A module is one book, a package is a shelf of books, a virtual environment is a separate library room for each project so their books don't get mixed.",
 None,
 "File = module, folder = package, __main__ guard = 'only when run directly', venv = per-project packages."),
"t-logging-testing": ex(
 "<b>logging</b> records what your program is doing with levels (DEBUG, INFO, WARNING, ERROR) instead of print. <b>Type hints</b> label what types functions expect, so tools can catch mistakes. <b>pytest</b> runs small checks (<code>assert</code>) to prove your code does what you expect.",
 "Logging is a ship's logbook, type hints are labels on boxes, tests are the quality inspector who checks every box before it leaves.",
 "def add(a: int, b: int) -> int: return a + b\ndef test_add(): assert add(2, 3) == 5",
 "log, don't print. Hints help tools. Tests prove behaviour."),
"t-pandas": ex(
 "pandas works with <b>tables in memory</b> (DataFrames): read a CSV, filter rows, group and sum, join two tables, like SQL inside Python. It's great for small to medium data; for very large data use Spark.",
 "A DataFrame is an Excel sheet you control with code.",
 "df = pd.read_csv('sales.csv')\ndf[df.amount &gt; 100].groupby('city')['amount'].sum()",
 "pandas = SQL-like tables in memory. Vectorise instead of apply. Big data → Spark."),
"t-new": ex(
 "Each Python version adds features. The ones interviewers like: <b>3.8</b> walrus <code>:=</code>; <b>3.9</b> dict merge <code>|</code>; <b>3.10</b> <code>match</code>; <b>3.11</b> big speed-up; <b>3.12</b> better f-strings and <code>itertools.batched</code>; <b>3.13–3.14</b> optional no-GIL build. Always check which version your platform (Glue, Lambda) runs.",
 "Like phone OS updates: new features only work if your phone runs that version.",
 None,
 "Glue 5 = Python 3.11, Glue 6 = 3.13. Don't use a feature newer than your runtime."),
"t-boto3": ex(
 "<b>boto3</b> is the Python library for calling AWS services. A <b>client</b> sends requests (list S3 objects, read a file). List calls return at most 1000 items per call, so use a <b>paginator</b> to get all pages. Errors arrive as <b>ClientError</b> with a code like NoSuchKey.",
 "A paginator is like asking a librarian for all books on a topic: she brings 1000 at a time and keeps bringing until none are left.",
 "s3 = boto3.client('s3')\nfor page in s3.get_paginator('list_objects_v2').paginate(Bucket='b'):\n    for obj in page.get('Contents', []): print(obj['Key'])",
 "Client + paginator + ClientError. Credentials come from the IAM role, never hard-coded."),
"t-basics": None,
})
SIMPLE.pop("t-basics")
