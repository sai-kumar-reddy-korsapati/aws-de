from lib import *

G = "Core Python"

L("t-oop", G, "OOP essentials for interviews", f"""
<p class="lede">Classes, self, instance vs class attributes, the three method types, properties, inheritance, MRO and super(), abstract classes. (The Python Engineering guide on the site goes deeper into SOLID and design patterns.)</p>
<h2>Class, __init__ and self</h2>
{code('''
class Pipeline:
    runs = 0                          # class attribute: shared by all instances
    def __init__(self, name, source):
        self.name = name              # instance attributes: one per object
        self.source = source
    def run(self):                    # instance method: gets the object as self
        Pipeline.runs += 1
        return f"running {self.name} from {self.source}"

p1, p2 = Pipeline("orders", "s3"), Pipeline("users", "rds")
print(p1.run(), p2.run(), Pipeline.runs, sep="\\n")
print(p1.__dict__)
''', "self is just the instance, passed automatically")}
{note("warn", "Class attributes that are mutable are shared", "<code>class A: items = []</code> means every instance appends to the same list. Create per-instance lists in <code>__init__</code>.")}
<h2>instance method vs @classmethod vs @staticmethod</h2>
{code('''
from datetime import date
class Employee:
    raise_pct = 0.10
    def __init__(self, name, dob):
        self.name, self.dob = name, dob
    def age(self):                       # needs the instance
        t = date(2026, 12, 9)
        return t.year - self.dob.year - ((t.month, t.day) < (self.dob.month, self.dob.day))
    @classmethod
    def from_csv(cls, line):             # gets the class: alternative constructor
        name, d = line.split(",")
        return cls(name, date.fromisoformat(d))
    @staticmethod
    def is_valid_name(name):             # gets nothing: a plain function in the namespace
        return name.replace(" ", "").isalpha()

e = Employee.from_csv("Sai,1998-10-12")
print(e.name, e.age(), Employee.is_valid_name("Sai Kumar"))
''', "Three method types")}
<h2>Encapsulation and @property</h2>
{code('''
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance          # _single: "internal, please don't touch"
        self.__pin = 1234                # __double: name-mangled to _Account__pin
    @property
    def balance(self):                   # read like an attribute
        return self._balance
    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("balance cannot be negative")
        self._balance = value

a = Account("Sai", 100)
a.balance = 250
print(a.balance, a._Account__pin)
try:
    a.balance = -5
except ValueError as e:
    print(e)
''', "Validation with property; private by convention")}
<h2>Inheritance, overriding, super() and MRO</h2>
{code('''
class Reader:
    def __init__(self, path): self.path = path
    def read(self): return f"reading {self.path}"
class CsvReader(Reader):
    def __init__(self, path, sep=","):
        super().__init__(path)           # reuse the parent's init
        self.sep = sep
    def read(self):                      # override
        return super().read() + f" with sep {self.sep!r}"
r = CsvReader("a.csv", "|")
print(r.read(), isinstance(r, Reader), issubclass(CsvReader, Reader))

class A:
    def hi(self): return "A"
class B(A):
    def hi(self): return "B>" + super().hi()
class C(A):
    def hi(self): return "C>" + super().hi()
class D(B, C): pass
print(D().hi(), [k.__name__ for k in D.__mro__])
''', "Single and multiple inheritance (the diamond)")}
<h2>Abstract base classes and polymorphism</h2>
{code('''
from abc import ABC, abstractmethod
class Sink(ABC):
    @abstractmethod
    def write(self, rows): ...
class S3Sink(Sink):
    def write(self, rows): return f"{len(rows)} rows -> s3"
class RedshiftSink(Sink):
    def write(self, rows): return f"{len(rows)} rows -> redshift"
for sink in (S3Sink(), RedshiftSink()):       # same call, different behaviour
    print(sink.write([1, 2, 3]))
try:
    Sink()
except TypeError as e:
    print(e)
''', "ABC + abstractmethod")}
{table([["OOP pillar", "In Python"],
["Encapsulation", "Bundle data and methods; hide details with <code>_name</code> conventions and properties (no real private)."],
["Abstraction", "Expose a simple interface; ABCs define the contract."],
["Inheritance", "<code>class Child(Parent)</code>, multiple inheritance with C3 MRO, <code>super()</code>."],
["Polymorphism", "Same method name, different behaviour; plus duck typing: “if it has .read(), I can use it”."]])}
{say("“self is the instance Python passes automatically as the first argument. Instance attributes live in each object's __dict__; class attributes are shared. A classmethod receives the class, so I use it for alternative constructors like from_config; a staticmethod is just a utility function grouped in the class. Python has no true private members: one underscore is a convention and two underscores trigger name-mangling. With multiple inheritance, Python follows the C3 method resolution order, which super() walks.”")}
{qa([
("Is __init__ a constructor?", "It's the initialiser. <code>__new__</code> creates the object and <code>__init__</code> fills it in. You override <code>__new__</code> only for immutables or singletons."),
("What is duck typing?", "Python cares what an object can do, not its type: any object with a read() method works where a file is expected."),
("What is method overloading in Python?", "Not supported by signature; the last def wins. Use default arguments, *args, or functools.singledispatch."),
("What is the MRO?", "The method resolution order: the order classes are searched for an attribute, computed with the C3 algorithm. See it with <code>Class.__mro__</code> or <code>Class.mro()</code>.")])}
""")

L("t-dunder", G, "Magic (dunder) methods and dataclasses", f"""
<p class="lede"><code>__str__</code> vs <code>__repr__</code>, <code>__eq__</code> and <code>__hash__</code>, making objects sortable, iterable and callable, and <code>@dataclass</code>.</p>
{code('''
class Money:
    def __init__(self, amount, cur="INR"):
        self.amount, self.cur = amount, cur
    def __repr__(self):  return f"Money({self.amount!r}, {self.cur!r})"   # for developers
    def __str__(self):   return f"{self.cur} {self.amount:,.2f}"           # for users
    def __add__(self, other): return Money(self.amount + other.amount, self.cur)
    def __eq__(self, other):  return (self.amount, self.cur) == (other.amount, other.cur)
    def __lt__(self, other):  return self.amount < other.amount
    def __hash__(self): return hash((self.amount, self.cur))
    def __bool__(self): return self.amount != 0

a, b = Money(1500), Money(250.5)
print(a + b)            # __add__ then __str__
print([a, b])           # containers use __repr__
print(a == Money(1500), sorted([a, b])[0], bool(Money(0)), len({a, Money(1500)}))
''', "Operators, printing, equality and hashing")}
{note("warn", "__eq__ without __hash__ makes the class unhashable", "If you define <code>__eq__</code>, Python sets <code>__hash__</code> to None unless you define it too. Equal objects must have equal hashes.")}
{code('''
class Batch:
    def __init__(self, rows): self.rows = rows
    def __len__(self): return len(self.rows)
    def __getitem__(self, i): return self.rows[i]       # indexing, slicing and iteration
    def __contains__(self, x): return x in self.rows
    def __call__(self, n): return self.rows[:n]          # instance acts like a function
b = Batch(["r1", "r2", "r3"])
print(len(b), b[0], b[1:], "r2" in b, list(b), b(2))
''', "Container protocol and __call__")}
<h2>@dataclass</h2>
{code('''
from dataclasses import dataclass, field, asdict
@dataclass(frozen=True, order=True)
class Order:
    amount: float
    order_id: int
    tags: tuple = ()
@dataclass
class Batch:
    name: str
    orders: list = field(default_factory=list)    # never a bare [] default
o1, o2 = Order(99.5, 2), Order(10.0, 1)
print(o1, o1 == Order(99.5, 2), sorted([o1, o2])[0].order_id)
print(asdict(o1), hash(o1) == hash(Order(99.5, 2)))
b = Batch("daily"); b.orders.append(o1); print(b)
try:
    o1.amount = 0
except Exception as e:
    print(type(e).__name__)
''', "Records without boilerplate")}
{table([["Dunder", "Triggered by"],
["<code>__init__</code>, <code>__new__</code>", "Creating an object"],
["<code>__repr__</code>, <code>__str__</code>", "<code>repr(x)</code> / the REPL / containers; <code>print(x)</code>, <code>str(x)</code>"],
["<code>__eq__</code>, <code>__lt__</code>, <code>__hash__</code>", "<code>==</code>, <code>&lt;</code> and sorting, set/dict keys"],
["<code>__len__</code>, <code>__getitem__</code>, <code>__contains__</code>, <code>__iter__</code>", "<code>len()</code>, <code>x[i]</code>, <code>in</code>, for loops"],
["<code>__enter__</code>, <code>__exit__</code>", "<code>with</code>"],
["<code>__call__</code>", "<code>x()</code>"],
["<code>__add__</code>, <code>__mul__</code>…", "Operators"],
["<code>__getattr__</code>", "Accessing an attribute that doesn't exist"],
["<code>__slots__</code>", "Not a method: a class attribute that removes <code>__dict__</code> to save memory per instance"]])}
{say("“Dunder methods let my classes plug into Python's syntax. __repr__ is the unambiguous developer view used in logs and containers; __str__ is the friendly one print uses, falling back to __repr__. If I define __eq__ I must also define __hash__ for the object to work in sets and as dict keys. For plain record classes I use @dataclass, frozen=True when they should be immutable and hashable, and field(default_factory=list) for mutable defaults.”")}
{qa([
("If only __repr__ is defined, what does print use?", "__repr__. str() falls back to __repr__, but not the other way round."),
("What does __slots__ do?", "Declares a fixed set of attributes so instances don't get a __dict__, which saves memory when you create millions of small objects. You can't add new attributes."),
("dataclass vs namedtuple vs dict for records?", "dict: flexible, no schema. namedtuple: immutable, tuple-like, light. dataclass: typed fields, defaults, methods, optional frozen and ordering. For validation with types, pydantic.")])}
""")

L("t-memory", G, "Memory: references, copies, is vs ==, garbage collection", f"""
<p class="lede">How CPython manages memory, why <code>a is b</code> can surprise you, and shallow vs deep copy.</p>
<h2>Reference counting and the garbage collector</h2>
{code('''
import sys, gc
a = []
print(sys.getrefcount(a))      # one extra ref from the call itself
b = a
print(sys.getrefcount(a))
del b
print(sys.getrefcount(a))
class Node: pass
x, y = Node(), Node()
x.other, y.other = y, x        # a reference cycle
del x, y                       # refcounts never reach 0 on their own...
print("collected:", gc.collect() >= 2)   # ...the cyclic GC finds and frees them
''', "Refcount + cyclic GC")}
<ul><li><b>Reference counting</b>: every object counts references; at zero it is freed immediately.</li>
<li><b>Generational cyclic GC</b> (module <code>gc</code>): finds groups of objects that only reference each other. Objects that survive collections move to older generations, which are checked less often.</li>
<li><b>Private heap and pymalloc</b>: CPython manages small objects (≤ 512 bytes) in pools for speed.</li></ul>
<h2>is vs == and caching</h2>
{code('''
a = 256; b = 256
print(a is b)                     # small ints -5..256 are cached
x = int("1000"); y = int("1000")
print(x == y, x is y)             # equal values, different objects
s1 = "hello"; s2 = "hello"
print(s1 is s2)                   # identifier-like literals are interned
print(None is None, [] is [])
''', "Never use is for value comparison")}
<h2>Shallow vs deep copy</h2>
{code('''
import copy
config = {"env": "prod", "tables": ["orders", "users"]}
shallow = config.copy()          # also dict(config), copy.copy(config)
deep = copy.deepcopy(config)
shallow["env"] = "dev"           # top level is independent
shallow["tables"].append("events")   # inner list is SHARED
print(config)
print(deep)
''', "copy() copies one level; deepcopy copies everything")}
{table([["Operation", "New outer object?", "Inner objects"],
["<code>b = a</code>", "No (same object)", "Shared"],
["<code>a.copy()</code>, <code>a[:]</code>, <code>list(a)</code>, <code>copy.copy(a)</code>", "Yes", "Shared"],
["<code>copy.deepcopy(a)</code>", "Yes", "Copied recursively (handles cycles)"]])}
{code('''
import sys
print(sys.getsizeof(0), sys.getsizeof(10**30), sys.getsizeof(""), sys.getsizeof("abc"))
print(sys.getsizeof([1, 2, 3]), sys.getsizeof([[1] * 1000]))  # getsizeof is NOT recursive
''', "sys.getsizeof measures the object only")}
{say("“CPython frees most objects through reference counting as soon as the last reference goes away, and a generational cyclic garbage collector cleans up reference cycles. == compares values, is compares identity; small integers and some strings are cached, so is can look like it works for values, but I only use it for None and sentinels. Assignment never copies; .copy() or slicing makes a shallow copy that shares nested objects, and deepcopy copies everything.”")}
{qa([
("How do you find memory leaks in Python?", "tracemalloc to compare snapshots, gc.get_objects / objgraph to find growing types, and look for global caches, unbounded lru_cache and reference cycles with __del__."),
("What is a weak reference?", "A reference (weakref module) that doesn't increase the refcount, so the object can still be freed; used for caches."),
("Does del delete an object?", "No, it deletes a name (one reference). The object is freed when no references remain.")])}
""")

L("t-datetime", G, "Dates and times", f"""
<p class="lede">Every data engineer gets a date question: parsing, formatting, differences, time zones, month ends and epochs.</p>
<h2>The four types</h2>
{code('''
from datetime import date, time, datetime, timedelta
d = date(2026, 12, 9)
t = time(14, 30)
dt = datetime(2026, 12, 9, 14, 30, 15)
print(d, t, dt, sep=" | ")
print(d.year, d.month, d.day, d.weekday(), d.isoweekday(), d.strftime("%A"))
print(datetime.combine(d, t), dt.date(), dt.time())
''', "date, time, datetime, timedelta")}
<h2>Parsing and formatting: strptime and strftime</h2>
{code('''
from datetime import datetime
s = "09/12/2026 18:05"
dt = datetime.strptime(s, "%d/%m/%Y %H:%M")       # string -> datetime (p = parse)
print(dt)
print(dt.strftime("%Y-%m-%d"), dt.strftime("%d-%b-%Y %I:%M %p"), dt.strftime("%j %U"))  # f = format
print(datetime.fromisoformat("2026-12-09T18:05:00+05:30"))
print(dt.isoformat())
''', "strptime parses, strftime formats")}
{table([["Code", "Meaning", "Example"],
["<code>%Y</code> / <code>%y</code>", "4- / 2-digit year", "2026 / 26"],
["<code>%m</code> / <code>%b</code> / <code>%B</code>", "month number / short / full name", "12 / Dec / December"],
["<code>%d</code>", "day of month", "09"],
["<code>%H</code> / <code>%I</code> / <code>%p</code>", "24-hour / 12-hour / AM-PM", "18 / 06 / PM"],
["<code>%M</code> / <code>%S</code> / <code>%f</code>", "minute / second / microsecond", "05 / 00 / 000000"],
["<code>%a</code> / <code>%A</code>", "weekday short / full", "Wed / Wednesday"],
["<code>%j</code>", "day of year", "343"],
["<code>%z</code> / <code>%Z</code>", "UTC offset / zone name", "+0530 / IST"]])}
<h2>Arithmetic with timedelta</h2>
{code('''
from datetime import date, datetime, timedelta
a, b = date(2026, 12, 9), date(2027, 3, 1)
print((b - a).days)
print(a + timedelta(days=30), a - timedelta(weeks=1))
x, y = datetime(2026, 12, 9, 8, 0), datetime(2026, 12, 10, 9, 30)
diff = y - x
print(diff, diff.total_seconds() / 3600, diff.days, diff.seconds)
''', "Differences and shifts")}
{note("warn", "timedelta has no months or years", "Months have different lengths. Use <code>calendar.monthrange</code>, <code>dateutil.relativedelta</code> (third-party), or write the month logic yourself, as in <a href='#dt-month-end'>month end</a>.")}
<h2>Time zones: always store UTC</h2>
{code('''
from datetime import datetime, timezone
from zoneinfo import ZoneInfo          # 3.9+, uses the IANA database
naive = datetime(2026, 12, 9, 18, 0)
print(naive.tzinfo)                     # None: naive, no zone
ist = naive.replace(tzinfo=ZoneInfo("Asia/Kolkata"))   # attach a zone (no conversion)
utc = ist.astimezone(timezone.utc)                     # convert
ny = utc.astimezone(ZoneInfo("America/New_York"))
print(ist, utc, ny, sep="\\n")
print(utc == ist)                       # same instant
''', "naive vs aware, replace vs astimezone")}
<h2>Epoch timestamps</h2>
{code('''
from datetime import datetime, timezone
ts = 1765300000
print(datetime.fromtimestamp(ts, tz=timezone.utc))
print(int(datetime(2026, 1, 1, tzinfo=timezone.utc).timestamp()))
print(datetime.fromtimestamp(1765300000123 / 1000, tz=timezone.utc))   # milliseconds
''', "Unix time is seconds since 1970-01-01 UTC")}
<h2>calendar and useful one-liners</h2>
{code('''
import calendar
from datetime import date, timedelta
print(calendar.monthrange(2028, 2))          # (weekday of day 1, number of days)
print(calendar.isleap(2026), calendar.isleap(2028))
d = date(2026, 12, 9)
print(d.replace(day=1), d.isocalendar())
print(d - timedelta(days=d.weekday()))   # Monday of this week
''', "Month length, leap years, ISO week")}
{say("“I keep timestamps timezone-aware and in UTC inside pipelines and convert to local time only for display. strptime parses a string with a format and strftime formats a datetime; fromisoformat is the fast path for ISO strings. Subtracting datetimes gives a timedelta, which has days and seconds but no months, so month logic uses calendar.monthrange. For time zones I use zoneinfo: replace attaches a zone, astimezone converts.”")}
{qa([
("Naive vs aware datetime?", "Naive has no tzinfo and means “some local time”. Aware has a tzinfo and is an exact instant. Subtracting or ordering (&lt;, &gt;) a naive and an aware datetime raises TypeError; == simply returns False."),
("How do you get the current UTC time?", "<code>datetime.now(timezone.utc)</code>. Avoid <code>datetime.utcnow()</code>: it returns a naive value and is deprecated since 3.12."),
("time.time() vs time.perf_counter()?", "time.time() is wall-clock epoch seconds (can jump if the clock changes). perf_counter() is a monotonic high-resolution clock for measuring durations."),
("How do you convert a column of string dates fast?", "In plain Python: datetime.strptime per row (or fromisoformat, which is much faster). In pandas: <code>pd.to_datetime(col, format=...)</code>; in Spark: <code>to_date</code>/<code>to_timestamp</code>.")])}
""")
