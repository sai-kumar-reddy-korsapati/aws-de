from lib import *

G = "Revise"

PUZ = [
# page 1: basics, types, strings, lists
[
("Mutable default argument", '''
def add(x, items=[]):
    items.append(x)
    return items
print(add(1), add(2), add(3, []))
''', "The default list is created once and shared, so the first two calls append to the same list (both print the same object, so both show [1, 2]). The third call passes its own list."),
("Floor division and modulo with negatives", '''
print(-7 // 2, -7 % 2, 7 // -2, int(-7 / 2))
''', "<code>//</code> floors toward negative infinity; <code>%</code> takes the sign of the divisor; <code>int()</code> truncates toward zero."),
("Booleans are integers", '''
print(True + True, True * 3, sum([True, False, True]), len({1, 1.0, True}))
''', "bool is a subclass of int. 1, 1.0 and True are equal and hash the same, so the set has one element."),
("Dict keys that are equal", '''
d = {True: "a", 1: "b", 1.0: "c"}
print(d)
''', "All three keys are equal, so they're one key. The first key object (True) is kept; the last value ('c') wins."),
("Float precision and round()", '''
print(0.1 + 0.2 == 0.3, round(2.5), round(3.5), round(-0.5))
''', "Binary floats can't store 0.1 exactly. round() uses banker's rounding: ties go to the even number, so 2.5 → 2, 3.5 → 4 and -0.5 → 0."),
("Slicing never raises", '''
s = "hello"
print(repr(s[10:]), s[-100:2], s[::-2], s[1:-1:2])
''', "Out-of-range slice bounds are clipped. <code>[::-2]</code> walks backwards from the end taking every second character."),
("Strings are immutable", '''
s = "data"
s.upper()
s.replace("d", "D")
print(s)
''', "String methods return new strings; without assigning the result, s is unchanged."),
("sort() returns None", '''
nums = [3, 1, 2]
print(nums.sort(), nums, sorted("bca"))
''', "list.sort() sorts in place and returns None. sorted() returns a new list, even for a string."),
("Removing while iterating", '''
lst = [1, 2, 3, 4]
for x in lst:
    lst.remove(x)
print(lst)
''', "Removing shifts elements left, so the loop skips every other item."),
("List multiplication shares inner lists", '''
x = [[]] * 3
x[0].append(1)
print(x)
''', "<code>* 3</code> copies the reference three times; there is one inner list."),
("+= on a list is in place, + is not", '''
a = [1, 2]
b = a
b += [3]
b = b + [4]
print(a, b)
''', "<code>+=</code> calls extend on the same object, so a sees 3. <code>b = b + [4]</code> builds a new list and rebinds b only."),
("Implicit string concatenation", '''
cols = ["id" "name", "city"]
print(cols, len(cols))
''', "Adjacent string literals are joined, so a missing comma silently merges two column names. A real bug in column lists."),
("String comparison is lexicographic", '''
print("10" > "9", 10 > 9, "apple" < "Apple", sorted(["b", "A", "a", "B"]))
''', "Strings compare character by character by code point: '1' < '9', and uppercase letters (65–90) sort before lowercase (97–122)."),
("Tuple with one element", '''
print(type(()), type((1)), type((1,)), type(1,))
''', "The comma makes a tuple, except an empty tuple <code>()</code>. <code>(1)</code> is just 1 in brackets; <code>type(1,)</code> is a call with a trailing comma."),
("Extended unpacking", '''
a, *b, c = [1, 2]
first, *rest = "hey"
print(a, b, c, first, rest)
''', "The starred name takes whatever is left, possibly an empty list. Unpacking a string gives characters."),
],
# page 2: functions, scope, comprehensions, generators
[
("Late binding in closures", '''
fs = [lambda: i * 10 for i in range(3)]
print([f() for f in fs])
''', "The lambdas look up i when called, after the loop finished with i = 2. Bind early with <code>lambda i=i: i * 10</code>."),
("UnboundLocalError", '''
x = 10
def f():
    try:
        print(x)
        x = 5
    except UnboundLocalError as e:
        print("UnboundLocalError")
f()
''', "Because x is assigned somewhere in f, it's local in the whole function, so reading it before assignment fails."),
("Generators are single-use", '''
g = (x * x for x in range(3))
print(list(g), list(g), sum(x for x in range(4)))
''', "The first list() consumes the generator; the second gets nothing."),
("Dict comprehension with repeated keys", '''
print({x % 2: x for x in range(5)})
''', "Later values overwrite earlier ones for the same key: 0 → 4 and 1 → 3, in first-insertion order of the keys."),
("*args collects a tuple", '''
def f(*args, **kwargs):
    return args, kwargs
print(f(), f(1, [2]), f(a=1))
''', "args is always a tuple (empty when nothing is passed); kwargs is a dict."),
("return in finally wins", '''
def f():
    try:
        return "try"
    finally:
        return "finally"
print(f())
''', "finally runs last and its return replaces the try's return (and would swallow exceptions). Don't do this; Python 3.14 warns about it."),
("Generator return value", '''
def gen():
    yield 1
    return 2
print(list(gen()))
g = gen(); next(g)
try:
    next(g)
except StopIteration as e:
    print("StopIteration value:", e.value)
''', "A generator's return value isn't yielded; it travels inside StopIteration (and is what <code>yield from</code> returns)."),
("Class attribute shared by instances", '''
class A:
    items = []
    n = 0
a, b = A(), A()
a.items.append(1)
a.n += 1
print(b.items, b.n, a.n, A.n)
''', "a.items.append mutates the shared class list. <code>a.n += 1</code> reads A.n then creates an instance attribute on a, so b.n and A.n stay 0."),
("Ternary and nested comprehension", '''
print([x if x % 2 else -x for x in range(5)], [y for x in [[1, 2], [3]] for y in x])
''', "The if-else before for picks a value; nested for clauses read left to right like nested loops."),
("any() and all() on empty input", '''
print(any([]), all([]), any([0, "", None]), all([1, "a", [0]]))
''', "all of nothing is True (no counterexample), any of nothing is False. [0] is a non-empty list, so it's truthy."),
("is vs == on new lists and None", '''
a = [1]; b = [1]
print(a == b, a is b, None is None, a is not None)
''', "Equal values, different objects. None is a singleton, so <code>is None</code> is the right check."),
("map is lazy", '''
m = map(lambda x: print("calc", x) or x * 2, [1, 2])
print("before")
print(list(m))
''', "map returns an iterator; the function runs only when values are pulled by list()."),
("Keyword-only argument", '''
def load(table, *, mode="append"):
    return table, mode
print(load("t", mode="overwrite"))
try:
    load("t", "overwrite")
except TypeError as e:
    print("TypeError")
''', "Parameters after * must be passed by name."),
("Decorator order", '''
def a(f): return lambda: "a(" + f() + ")"
def b(f): return lambda: "b(" + f() + ")"
@a
@b
def g(): return "g"
print(g())
''', "The decorator nearest the function wraps first: g = a(b(g)). The outer one runs first at call time."),
("Exceptions: else and finally order", '''
def f(x):
    try:
        r = 10 / x
    except ZeroDivisionError:
        print("except", end=" ")
    else:
        print("else", end=" ")
    finally:
        print("finally")
f(2); f(0)
''', "else runs only when no exception happened; finally always runs."),
],
# page 3: dicts, sets, OOP, misc
[
("Dict insertion order after update", '''
d = {"a": 1}
d["b"] = 2
d["a"] = 3
del d["b"]; d["b"] = 4
print(list(d.items()))
''', "Updating an existing key keeps its position; deleting and re-adding moves the key to the end."),
("setdefault and get", '''
d = {}
d.setdefault("k", []).append(1)
d.setdefault("k", []).append(2)
print(d, d.get("x"), d.get("x", 0))
''', "setdefault inserts the default only if the key is missing and returns the stored value."),
("Set ordering of small ints", '''
print({3, 1, 2}, {-1, 5, 2}, set("aaa"))
''', "Small ints hash to themselves, so they often print sorted, but sets have no guaranteed order. Strings sets change order between runs."),
("Copy vs deepcopy", '''
import copy
a = {"x": [1]}
b = a.copy(); c = copy.deepcopy(a)
a["x"].append(2)
print(b, c)
''', "copy() is shallow: b shares the inner list."),
("__str__ vs __repr__", '''
class P:
    def __repr__(self): return "P()"
class Q(P):
    def __str__(self): return "a Q"
print(P(), [P()], Q(), [Q()])
''', "print uses __str__, falling back to __repr__; containers always show items with __repr__."),
("__eq__ makes a class unhashable", '''
class K:
    def __init__(self, v): self.v = v
    def __eq__(self, o): return self.v == o.v
try:
    {K(1)}
except TypeError as e:
    print("TypeError:", e)
''', "Defining __eq__ sets __hash__ to None unless you define __hash__ too."),
("super() and the MRO", '''
class A:
    def who(self): return "A"
class B(A):
    def who(self): return "B" + super().who()
class C(A):
    def who(self): return "C" + super().who()
class D(B, C): pass
print(D().who())
''', "MRO is D, B, C, A: super() in B goes to C, not A."),
("int() parsing", '''
print(int("  42  "), int("4_2"), int("0x1f", 16), int(-3.9))
''', "int() strips whitespace, accepts underscores between digits and the 0x prefix with base 16, and truncates floats toward zero."),
("Chained comparison", '''
print(1 < 2 < 3, 3 > 2 > 1 == 1, (3 > 2) > 1, 1 == 1.0 == True)
''', "a < b < c means a < b and b < c. But (3 > 2) > 1 is True > 1, which is 1 > 1: False."),
("zip and enumerate", '''
print(list(zip("ab", "xyz")), list(enumerate("ab", 1)), dict(zip("ab", range(9))))
''', "zip stops at the shortest input."),
("max/min with key and default", '''
print(max(["apple", "fig", "banana"], key=len), min([], default="empty"), max([3, -5], key=abs))
''', "key changes what is compared, not what is returned; default avoids ValueError on empty input."),
("Walrus in a comprehension", '''
data = [1, 5, 8]
print([y for x in data if (y := x * 2) > 4], y)
''', "The walrus target leaks into the enclosing scope: y holds the last value assigned (16)."),
("Integer caching (don't rely on it)", '''
a = int("256"); b = int("256")
c = int("257"); d = int("257")
print(a is b, c is d, c == d)
''', "CPython caches ints from -5 to 256, so a and b are the same object, while 257 is created twice. Always compare values with ==."),
("Truthiness of containers", '''
print(bool([0]), bool({}), bool(" "), bool(0.0), bool("False"), bool(None))
''', "Non-empty containers and non-empty strings are truthy, whatever they contain."),
("Exception variable is deleted after except", '''
try:
    1 / 0
except ZeroDivisionError as err:
    pass
print("err" in dir())
''', "Python deletes the <code>as</code> name at the end of the except block (to avoid reference cycles). Save it to another variable if you need it later."),
],
]

for pi, page in enumerate(PUZ, 1):
    rng = f"{(pi - 1) * 15 + 1}–{(pi - 1) * 15 + len(page)}"
    h = f"<p class=\"lede\">Predict the output before you open the answer. These are the “what does this print?” questions that appear in screening tests and theory rounds.</p>\n"
    for i, (title, src, why) in enumerate(page, 1):
        n = (pi - 1) * 15 + i
        h += f'<div class="puz"><h3>{n}. {title}</h3>\n'
        h += code(src, f"Puzzle {n}: what does this print?")
        h += f'<details class="fu"><summary>Show answer</summary><!--ANSWER--><p>{why}</p></details></div>\n'
    L(f"r-output-{pi}", G, f"Predict the output ({rng})", h)
