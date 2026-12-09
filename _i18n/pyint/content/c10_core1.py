from lib import *

G = "Core Python"

L("t-basics", G, "Python basics: how Python runs your code", f"""
<p class="lede">The first five minutes of many theory rounds: what Python is, how it runs, and what “everything is an object” means.</p>
<h2>Key facts</h2>
<p>Tap the <b class="ibtn-l">i</b> button on any row for a simple explanation, an everyday example and a one-line way to remember it.</p>
{facts(["Question", "Short answer"], [
("Compiled or interpreted?", "Both. CPython compiles source to <b>bytecode</b> (<code>.pyc</code> files in <code>__pycache__</code>), then the <b>Python virtual machine</b> interprets the bytecode. There is no separate compile step for you.",
 """<p><b>Compile</b> means translating your whole program, before it runs, into a simpler language the machine side understands. <b>Interpret</b> means reading instructions one at a time and doing each one immediately.</p>
<p class="an">Think of a recipe written in English for a cook who only reads short kitchen codes. A <b>compiler</b> first rewrites the whole recipe into kitchen codes. An <b>interpreter</b> is the cook who reads those codes one line at a time and cooks as he reads.</p>
<p>Python does both, automatically, every time you run <code>python job.py</code>:</p>
<pre>job.py  --(1) compile-->  bytecode (.pyc)  --(2) interpret-->  result
         whole file,                      Python virtual machine runs
         checks syntax                    one bytecode instruction at a time</pre>
<p>Proof of step 1: a syntax error anywhere in the file stops it before even the first line runs. Proof of step 2: a <code>NameError</code> on line 50 happens only when line 50 is reached, after lines 1–49 already ran.</p>
<p>Compare: C and Java compile ahead of time into machine code or JVM bytecode in a separate build step; Python does its compile step silently and keeps the bytecode in <code>__pycache__</code> to save time on the next import.</p>
<p class="rem">Remember: “Python compiles to bytecode, then interprets the bytecode.” Both, never only one.</p>"""),
("Dynamically typed?", "Yes. Types belong to <b>objects</b>, not variables. A name can point to an int now and a str later.",
 """<p><b>Type</b> = what kind of value something is: number, text, list. <b>Dynamic</b> = the type is checked while the program runs, not written by you in advance.</p>
<p class="an">A variable is like a sticky note. You can stick the note “x” on a number today and move it to a word tomorrow. The note has no type; the thing it is stuck on has the type.</p>
<pre>x = 10        # x points to an int
x = "ten"     # now x points to a str, no error
# Java would need: int x = 10;  and could never hold text</pre>
<p>Benefit: fast to write, flexible. Cost: type mistakes show up only when that line runs, which is why we add type hints and run mypy.</p>
<p class="rem">Remember: “Dynamic = decided at runtime; the value has the type, the name doesn't.”</p>"""),
("Strongly typed?", "Yes. Python will not silently mix types: <code>'3' + 4</code> raises <code>TypeError</code>. (JavaScript would give <code>'34'</code>.)",
 """<p><b>Strong</b> typing means Python refuses to secretly convert one type into another for you. Strong vs weak is a different question from dynamic vs static.</p>
<p class="an">A strict bank cashier will not add a cheque written in dollars to your rupee account until you convert it yourself. A loose cashier would guess and do it silently, sometimes wrongly.</p>
<pre>"3" + 4          # TypeError: you must decide
int("3") + 4     # 7   you converted to number
"3" + str(4)     # '34' you converted to text</pre>
<p>Small exceptions are deliberate and safe: <code>3 + 4.5</code> (int and float mix) and <code>True + 1</code> (bool is an int).</p>
<p class="rem">Remember the grid: Python = dynamic + strong. JavaScript = dynamic + weak. Java = static + strong.</p>"""),
("What is a variable?", "A <b>name bound to an object</b> (a label on a box, not the box). Assignment never copies data.",
 """<p>In Python a variable does not hold the data inside it. The data lives in an <b>object</b> in memory; the variable is only a <b>name</b> that points to it.</p>
<p class="an">Your house is the object; “Sai's house” and “the house in Kavali” are two names for the same house. Painting it through one name changes it for both names.</p>
<pre>a = [1, 2]
b = a          # no copy: b is a second name for the same list
b.append(3)
print(a)       # [1, 2, 3]   a sees the change
b = [9]        # now b points to a new list; a is untouched</pre>
<p>That is why we say “bind a name”, and why you use <code>.copy()</code> or <code>copy.deepcopy()</code> when you really need a separate copy.</p>
<p class="rem">Remember: “Names point, objects hold. = never copies.”</p>"""),
("Everything is an object?", "Yes: ints, functions, classes and modules all have a type, an id and a value.",
 """<p>Every value in Python, even a plain number or a function, is an <b>object</b>: a thing in memory with three properties: <b>type</b> (what kind), <b>id</b> (its address/identity) and <b>value</b> (its data). Objects can also have methods.</p>
<p class="an">Like every item in a warehouse having a tag with category, serial number and contents, whether it is a big machine or a single screw.</p>
<pre>(5).bit_length()       # 3   even an int has methods
def f(): pass
f.__name__             # 'f' a function has attributes
ops = {"go": f}        # functions can be stored, passed, returned</pre>
<p>This is why decorators work: a function is an object, so you can pass it to another function and get a new one back.</p>
<p class="rem">Remember: “Every value has a type, an id and a value.”</p>"""),
("CPython, PyPy, Jython?", "CPython (written in C) is the standard one. PyPy has a JIT compiler and is faster for long loops. Jython runs on the JVM.",
 """<p>“Python” is the <b>language</b> (the rules). An <b>implementation</b> is the actual program that runs your code. Several exist.</p>
<p class="an">Python is like a song; CPython, PyPy and Jython are different singers performing the same song, each with their own strengths.</p>
<p><b>CPython</b>: the official one from python.org, written in C. It is what Glue, Lambda and your laptop use, and the one that has the GIL. When people say “Python”, they mean CPython.</p>
<p><b>PyPy</b>: uses a <b>JIT</b> (just-in-time) compiler that turns hot loops into machine code while running, so long pure-Python loops can be several times faster. Some C-based libraries don't work with it.</p>
<p><b>Jython</b> runs on the Java virtual machine (old, Python 2 only); <b>IronPython</b> on .NET; <b>MicroPython</b> on tiny devices.</p>
<p class="rem">Remember: “Language vs engine. Default engine = CPython.”</p>"""),
("PEP 8?", "The official style guide: 4-space indent, snake_case for functions and variables, PascalCase for classes, UPPER_CASE for constants, max ~79–99 characters per line.",
 """<p>A <b>PEP</b> is a Python Enhancement Proposal, a numbered design document. <b>PEP 8</b> is the one that describes how Python code should <i>look</i>, so everyone's code reads the same way.</p>
<p class="an">Like a company's email format: it doesn't change what you say, but everyone can read every email quickly.</p>
<pre>MAX_RETRIES = 3                      # constant: UPPER_CASE
class OrderLoader:                   # class: PascalCase
    def load_orders(self, run_date): # function, variable: snake_case
        return run_date</pre>
<p>In practice tools enforce it: <code>ruff</code> or <code>flake8</code> to check, <code>black</code> or <code>ruff format</code> to auto-format, usually in CI and pre-commit hooks.</p>
<p class="rem">Remember: “PEP 8 = how code looks; ruff/black do it for you.”</p>"""),
])}
{code('''
x = 10
print(type(x), id(x) > 0)
x = "now a string"          # same name, new object: dynamic typing
print(type(x))

def greet(): return "hi"
print(type(greet), greet.__name__)   # functions are objects too
''', "Dynamic typing and objects")}
{code('''
print("3" + 4)
''', "Strong typing", err=True)}
<h2>Seeing the bytecode</h2>
{code('''
import dis
def add(a, b):
    return a + b
dis.dis(add)
''', "dis shows the bytecode the VM runs")}
{note("dots", "Indentation is syntax", "Blocks are defined by indentation, not braces. Mixing tabs and spaces raises <code>TabError</code>. Use 4 spaces.")}
{say("“Python is a high-level, dynamically but strongly typed language. CPython compiles my code to bytecode and the Python virtual machine interprets it. Variables are just names bound to objects, so assignment never copies data. That matters in data pipelines because two names can point to the same mutable list or dict.”")}
{qa([
("Is Python pass-by-value or pass-by-reference?", "Neither, exactly: it is <b>pass-by-object-reference</b> (also called call-by-sharing). The function gets a reference to the same object. If the object is mutable (list, dict) and you change it in place, the caller sees the change. If you rebind the parameter to a new object, the caller does not see it. See <a href='#t-functions'>Functions</a>."),
("What is the difference between a .py and a .pyc file?", "<code>.py</code> is source code. <code>.pyc</code> is cached bytecode that CPython writes to <code>__pycache__</code> so the next import can skip compiling."),
("What is PYTHONPATH?", "An environment variable listing extra folders to search for imports. Python searches <code>sys.path</code>: the script's folder, PYTHONPATH, then site-packages."),
("What are the main uses of Python in data engineering?", "Glue and EMR jobs (PySpark), Lambda functions, Airflow DAGs, API ingestion, file processing, data validation, automation with boto3 and testing with pytest.")])}
""")

L("t-types", G, "Data types, mutability and type conversion", f"""
<p class="lede">The most-asked basic question: mutable vs immutable. Know the list of types, truthiness and conversions.</p>
<h2>Built-in types</h2>
{table([["Category", "Types", "Mutable?"],
["Numbers", "<code>int</code>, <code>float</code>, <code>complex</code>, <code>bool</code> (a subclass of int)", "No"],
["Text", "<code>str</code>", "No"],
["Sequences", "<code>list</code>, <code>tuple</code>, <code>range</code>", "list yes; tuple and range no"],
["Sets", "<code>set</code>, <code>frozenset</code>", "set yes; frozenset no"],
["Mapping", "<code>dict</code>", "Yes"],
["Binary", "<code>bytes</code>, <code>bytearray</code>", "bytes no; bytearray yes"],
["None", "<code>NoneType</code> (only value: <code>None</code>)", "No"]])}
<h2>Mutable vs immutable in action</h2>
{code('''
s = "data"
before = id(s)
s += "!"              # creates a NEW string object
print(s, id(s) == before)      # False: a different object

nums = [1, 2]
before = id(nums)
nums.append(3)        # changes the SAME list in place
print(nums, id(nums) == before)  # True: same object
''', "Immutable strings get replaced; mutable lists change in place")}
{code('''
t = (1, 2, [3, 4])
t[2].append(5)        # the list inside the tuple can still change
print(t)
t[0] = 99
''', "A tuple is immutable, but what it holds may not be", err=True)}
{note("warn", "Only immutable (hashable) objects can be dict keys or set members", "<code>{[1, 2]: 'x'}</code> raises <code>TypeError: unhashable type: 'list'</code>. Use a tuple instead. A tuple that contains a list is also unhashable.")}
<h2>Truthiness</h2>
<p>In <code>if x:</code>, these are False: <code>None</code>, <code>False</code>, <code>0</code>, <code>0.0</code>, <code>''</code>, <code>[]</code>, <code>()</code>, <code>{{}}</code>, <code>set()</code>, <code>range(0)</code>. Everything else is True.</p>
{code('''
for v in [0, 0.0, "", " ", [], [0], {}, None, "False"]:
    print(repr(v), bool(v))
''', "What counts as False")}
<h2>Type conversion (casting)</h2>
{code('''
print(int("42"), int(3.99), int("101", 2), int("ff", 16))
print(float("1e3"), str(3.5), bool("0"))
print(list("abc"), tuple([1, 2]), set([1, 1, 2]))
print(dict([("a", 1), ("b", 2)]), dict(zip("xy", [1, 2])))
print(round(2.5), round(3.5), round(2.675, 2))
''', "Conversions")}
{note("warn", "round() uses banker's rounding", "<code>round(2.5)</code> is 2 and <code>round(3.5)</code> is 4: ties go to the even number. <code>round(2.675, 2)</code> gives 2.67 because 2.675 cannot be stored exactly in binary. For money, use <code>decimal.Decimal</code>.")}
{code('''
from decimal import Decimal, ROUND_HALF_UP
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
import math
print(math.isclose(0.1 + 0.2, 0.3))
''', "Float precision and Decimal")}
<h2>type() vs isinstance()</h2>
{code('''
print(type(True) == int, isinstance(True, int))
print(isinstance(3, (int, float)))
''', "Prefer isinstance: it respects inheritance")}
{say("“Immutable objects like int, str and tuple can't change after creation; any ‘change’ creates a new object. Mutable ones like list, dict and set change in place. It matters for three things: only hashable immutables can be dict keys or set members, mutable default arguments are shared between calls, and passing a list to a function lets the function change the caller's data.”")}
{qa([
("Is a string mutable? How do you change one character?", "No. Build a new string: <code>s[:i] + 'X' + s[i+1:]</code>, or convert to a list, change it and <code>''.join</code> it."),
("Why is bool a subclass of int?", "History: <code>True == 1</code> and <code>False == 0</code>, so <code>sum([True, True, False])</code> is 2. It is handy for counting matches."),
("What is None?", "A singleton object meaning “no value”. Compare with <code>is None</code>, not <code>== None</code>, because a class can override <code>==</code>."),
("Difference between int('3.5') and int(float('3.5'))?", "<code>int('3.5')</code> raises ValueError; the string must look like an integer. <code>int(float('3.5'))</code> is 3 (truncates toward zero)."),
("How big can an int be?", "Unlimited: Python ints grow as needed (arbitrary precision). Floats are 64-bit IEEE 754 doubles.")])}
""")

L("t-operators", G, "Operators and the ternary operator", f"""
<p class="lede">Floor division with negatives, chained comparisons, <code>and</code>/<code>or</code> returning operands, <code>is</code> vs <code>==</code>, the walrus operator and the one-line if-else.</p>
<h2>Arithmetic</h2>
{code('''
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)
print(-7 // 2, -7 % 2)     # floor division rounds DOWN, toward -infinity
print(divmod(17, 5))
print(int(-7 / 2))          # truncation toward zero is different
''', "/, //, %, **")}
{note("warn", "Floor division with negative numbers", "<code>-7 // 2</code> is <b>-4</b>, not -3, because <code>//</code> floors. And <code>-7 % 2</code> is <b>1</b>: the result of <code>%</code> takes the sign of the divisor.")}
<h2>Comparison and chaining</h2>
{code('''
x = 5
print(1 < x < 10, 1 < x > 3)     # chaining: means (1 < x) and (x > 3)
print("apple" < "banana", "Z" < "a")   # compares Unicode code points
print([1, 2] == [1, 2], [1, 2] is [1, 2])
''', "Chained comparisons")}
<h2>Logical operators return one of the operands</h2>
{code('''
print(0 or "default", "" or None, "a" and "b", 0 and 1/0)
name = None
print(name or "unknown")       # common default trick
''', "and / or short-circuit")}
<p><code>or</code> returns the first truthy operand (or the last one). <code>and</code> returns the first falsy operand (or the last one). They stop early, so <code>0 and 1/0</code> never divides.</p>
<h2>Identity and membership</h2>
{code('''
a = [1, 2]; b = a; c = [1, 2]
print(a == c, a is c, a is b)
print(3 in [1, 2, 3], "ka" in "kavali", "x" not in {"x": 1})
''', "is vs ==, in")}
<h2>Bitwise</h2>
{code('''
print(5 & 3, 5 | 3, 5 ^ 3, ~5, 5 << 1, 5 >> 1)
print(bin(5), 8 & 7 == 0)   # n & (n-1) == 0 checks a power of two
''', "&, |, ^, ~, <<, >>")}
<h2>Ternary (conditional) operator</h2>
{code('''
age = 20
status = "adult" if age >= 18 else "minor"
print(status)
n = 0
print("positive" if n > 0 else "zero" if n == 0 else "negative")   # nested: keep it rare
print([("even" if i % 2 == 0 else "odd") for i in range(4)])
''', "value_if_true if condition else value_if_false")}
{note("dots", "Order matters", "Python's ternary is <code>A if cond else B</code>, not C's <code>cond ? A : B</code>. The condition is evaluated first, then only one of A or B.")}
<h2>Walrus operator := (3.8+)</h2>
{code('''
data = [3, 8, 1, 9]
if (n := len(data)) > 3:
    print(f"list is long ({n} items)")
print([y for x in data if (y := x * 10) > 30])
''', "Assign inside an expression")}
<h2>Precedence (high to low, short version)</h2>
<p><code>**</code> → unary <code>-</code> → <code>* / // %</code> → <code>+ -</code> → shifts → <code>&amp;</code> → <code>^</code> → <code>|</code> → comparisons, <code>in</code>, <code>is</code> → <code>not</code> → <code>and</code> → <code>or</code> → <code>if-else</code> → <code>:=</code>. Note <code>-2 ** 2</code> is <b>-4</b>, because <code>**</code> binds tighter than the minus sign.</p>
{code('''
print(-2 ** 2, (-2) ** 2, 2 ** 3 ** 2)   # ** is right-associative: 2 ** 9
print(not True == False)                 # not (True == False)
''', "Precedence surprises")}
{say("“Python's ternary is <code>x if condition else y</code>. I use it for simple value choices, like a default or a label in a comprehension, but if it needs nesting I switch to a normal if-elif for readability.”")}
{qa([
("What is the difference between / and //?", "<code>/</code> always returns a float (true division). <code>//</code> is floor division: it rounds down to the nearest integer, so <code>-7 // 2 == -4</code>."),
("What is the difference between is and ==?", "<code>==</code> compares values (calls <code>__eq__</code>). <code>is</code> compares identity: are both names the same object in memory. Use <code>is</code> only for None, True/False and sentinels."),
("What does 'a' or 'b' return?", "<code>'a'</code>: <code>or</code> returns the first truthy operand, not a bool."),
("Does Python have ++ or switch?", "No <code>++</code>; use <code>x += 1</code>. Since 3.10 there is <code>match</code>/<code>case</code> (structural pattern matching), which is more powerful than switch; before that people used if-elif or a dict of functions.")])}
""")

L("t-control", G, "Control flow: if, loops, break, else, match", f"""
<p class="lede">Loops with <code>else</code>, <code>break</code> vs <code>continue</code> vs <code>pass</code>, <code>range</code>, and the 3.10 <code>match</code> statement.</p>
<h2>for, while, break, continue, pass</h2>
{code('''
for i in range(10):
    if i == 2: continue     # skip this iteration
    if i == 5: break        # leave the loop
    print(i, end=" ")
print()
def todo():
    pass                    # placeholder, does nothing
n = 3
while n > 0:
    n -= 1
print("n =", n)
''', "Loop control")}
<h2>The loop else clause</h2>
<p>The <code>else</code> block of a <code>for</code> or <code>while</code> runs only if the loop finished <b>without</b> <code>break</code>. Great for “search and report not found”.</p>
{code('''
def find(items, target):
    for i, v in enumerate(items):
        if v == target:
            print("found at", i)
            break
    else:
        print("not found")
find([4, 7, 9], 7)
find([4, 7, 9], 5)
''', "for ... else")}
<h2>range</h2>
{code('''
print(list(range(5)), list(range(2, 10, 3)), list(range(5, 0, -1)))
r = range(0, 10**12)
print(len(r), 999 in r)     # range is lazy: no list of a trillion numbers
''', "range(start, stop, step)")}
<h2>enumerate and zip instead of index loops</h2>
{code('''
cols = ["id", "name", "city"]
vals = [1, "Sai", "Kavali"]
for i, c in enumerate(cols, start=1):
    print(i, c)
print(dict(zip(cols, vals)))
print(list(zip([1, 2, 3], "ab")))   # zip stops at the shortest
''', "Pythonic loops")}
<h2>match / case (Python 3.10+)</h2>
{code('''
def handle(event):
    match event:
        case {"type": "click", "x": x, "y": y}:
            return f"click at {x},{y}"
        case {"type": "key", "key": "q" | "Q"}:
            return "quit"
        case [first, *rest]:
            return f"list starting with {first}, {len(rest)} more"
        case str() as s if s.isdigit():
            return f"numeric string {s}"
        case _:
            return "unknown"
for e in [{"type": "click", "x": 1, "y": 2}, {"type": "key", "key": "Q"}, [9, 8, 7], "42", 3.14]:
    print(handle(e))
''', "Structural pattern matching")}
{note("warn", "Check the runtime before using newer syntax", "match needs Python 3.10+. Glue 4.0 (Python 3.10) and Glue 5.x (Python 3.11) support it; Glue 3.0 (Python 3.7) does not. All current Lambda Python runtimes support it.")}
{say("“A loop's else runs only when the loop wasn't broken out of, so it's a clean way to handle the not-found case without a flag variable. break exits the loop, continue skips to the next iteration, and pass is just an empty placeholder.”")}
{qa([
("What is the difference between break, continue and pass?", "break leaves the loop; continue jumps to the next iteration; pass does nothing (used where a statement is required syntactically)."),
("How do you loop over a dict?", "<code>for k in d</code> (keys), <code>for v in d.values()</code>, <code>for k, v in d.items()</code>."),
("Can you change a list while looping over it?", "Don't: removing items while iterating skips elements. Loop over a copy (<code>for x in items[:]</code>) or build a new list with a comprehension."),
("What does range return in Python 3?", "A lazy <code>range</code> object (an immutable sequence), not a list. It supports <code>len</code>, indexing, slicing and fast <code>in</code> checks.")])}
""")

L("t-strings", G, "Strings", f"""
<p class="lede">Strings appear in almost every coding round. Know slicing, the main methods, f-string formatting, and why building strings with <code>+=</code> in a loop is slow.</p>
<h2>Indexing and slicing</h2>
{code('''
s = "DataEngineer"
print(s[0], s[-1], s[0:4], s[4:], s[:-3])
print(s[::2], s[::-1])          # every 2nd char, reversed
print(s[100:])                  # slicing never raises IndexError
print(len(s))
''', "s[start:stop:step]")}
<h2>Common methods (all return NEW strings)</h2>
{code('''
s = "  Hello, World  "
print(repr(s.strip()), repr(s.lstrip()), repr(s.rstrip()))
t = "hello world python"
print(t.upper(), t.title(), t.capitalize(), "PyThOn".swapcase(), "ß".casefold())
print(t.split(), "a,b,,c".split(","), "a b".split(" ", 1))
print("-".join(["2026", "12", "09"]))
print(t.replace("o", "0", 1), t.find("o"), t.find("z"), t.count("o"))
print(t.startswith("hell"), t.endswith(("on", "ab")))
print("abc123".isalnum(), "123".isdigit(), "abc".isalpha(), " ".isspace(), "Abc".islower())
print("7".zfill(3), "hi".center(8, "*"), "hi".ljust(5, "."), "hi".rjust(5))
print("data.csv".removesuffix(".csv"), "s3://bkt".removeprefix("s3://"))
''', "String methods")}
{note("warn", "find vs index", "<code>s.find('z')</code> returns -1 when missing; <code>s.index('z')</code> raises ValueError.")}
<h2>Formatting</h2>
{code('''
name, amt, pct = "Sai", 1234567.891, 0.4567
print(f"{name:>6}|{name:<6}|{name:^7}|")
print(f"{amt:,.2f}  {pct:.1%}  {42:05d}  {255:x}  {255:b}")
print(f"{amt=}")                    # 3.8+: shows the expression too
print("%s scored %d" % (name, 95))  # old style
print("{} scored {:.1f}".format(name, 95.25))
''', "f-strings (preferred), format(), %")}
<h2>Building strings efficiently</h2>
{code('''
def plus(n):
    s = ""
    for i in range(n): s += str(i)    # may copy the whole string each time
    return s
def join(n):
    return "".join(str(i) for i in range(n))   # one pass, one final copy
print(plus(12) == join(12), join(12))
''', "Use ''.join for many pieces")}
<p>Because strings are immutable, <code>s += x</code> may copy the whole string each time, which is O(n²) in the worst case. CPython sometimes optimises it in place, but you cannot rely on that. <code>''.join(parts)</code> is always O(n).</p>
<h2>Characters, Unicode and bytes</h2>
{code('''
print(ord("A"), chr(97), ord("అ"))
b = "తెలుగు".encode("utf-8")
print(len("తెలుగు"), len(b), b.decode("utf-8"))
print(r"C:\\new\\table", "C:\\\\new")    # raw string keeps backslashes
import string
print(string.ascii_lowercase, string.digits, string.punctuation[:10])
''', "ord, chr, encode, raw strings")}
<h2>Multi-line strings and docstrings</h2>
{code('''
sql = """
SELECT id, amount
FROM orders
WHERE dt = '2026-12-01'
"""
print(sql.strip().splitlines())
''', "Triple quotes")}
{say("“Strings are immutable sequences of Unicode characters, so every method returns a new string. I slice with start:stop:step, use f-strings for formatting, and join lists of pieces with ''.join because repeated += can be quadratic. For bytes from files or S3 I decode with the right encoding, usually UTF-8.”")}
{qa([
("How do you reverse a string?", "<code>s[::-1]</code>. Other ways: <code>''.join(reversed(s))</code>, or a loop. See <a href='#s-reverse'>Reverse a string</a>."),
("Difference between str() and repr()?", "<code>str()</code> is the readable form for users; <code>repr()</code> is the unambiguous form for developers, ideally valid Python: <code>repr('a')</code> is <code>\"'a'\"</code>."),
("Difference between split() and split(' ')?", "<code>split()</code> splits on any run of whitespace and drops empty strings. <code>split(' ')</code> splits on each single space, so double spaces give empty strings."),
("isdigit vs isnumeric vs isdecimal?", "All true for '123'. isdecimal is the strictest (decimal digits only); isdigit also accepts superscripts like '²'; isnumeric also accepts fractions like '½'. None accepts '-5' or '3.5'; to validate numbers, try <code>float(s)</code> in a try/except."),
("What is string interning?", "CPython reuses one object for some strings (identifier-like literals, and anything passed to <code>sys.intern</code>) so comparisons are fast. Never rely on it: compare strings with ==.")])}
""")
