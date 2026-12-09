from lib import *

G = "Coding: OOP"

P("o-bank", G, "Bank account class with validation and history", "E",
  "Design <code>BankAccount</code> with deposit, withdraw (no overdraft), a read-only balance, a transaction history, a class-level count of accounts, and a readable repr.",
  sols=[S("optimal", "Encapsulation with property and custom exception", '''
class InsufficientFunds(Exception):
    pass

class BankAccount:
    _count = 0
    def __init__(self, owner, balance=0.0):
        if balance < 0:
            raise ValueError("opening balance must be >= 0")
        self.owner = owner
        self._balance = balance
        self._history = []
        BankAccount._count += 1
    @property
    def balance(self):
        return self._balance
    def deposit(self, amount):
        if amount <= 0: raise ValueError("amount must be > 0")
        self._balance += amount
        self._history.append(("deposit", amount))
        return self
    def withdraw(self, amount):
        if amount <= 0: raise ValueError("amount must be > 0")
        if amount > self._balance:
            raise InsufficientFunds(f"balance {self._balance}, asked {amount}")
        self._balance -= amount
        self._history.append(("withdraw", amount))
        return self
    @classmethod
    def count(cls): return cls._count
    def __repr__(self):
        return f"BankAccount(owner={self.owner!r}, balance={self._balance:.2f})"

a = BankAccount("Sai", 100).deposit(50).withdraw(30)     # methods return self: chaining
print(a, a._history, BankAccount.count())
try:
    a.withdraw(1000)
except InsufficientFunds as e:
    print("InsufficientFunds:", e)
try:
    a.balance = 10**6
except AttributeError as e:
    print("AttributeError:", e)
''', "O(1) per op", "O(transactions)")],
  say_="“Balance is a read-only property over a private-by-convention attribute, all changes go through methods that validate and record history, and business errors use a custom exception so callers can catch them specifically. A classmethod reads class-level state.”")

P("o-singleton", G, "Singleton: three ways (and why a module is usually enough)", "M",
  "Make sure only one config/connection-manager object exists.",
  sols=[S("brute", "Override __new__", '''
class Config:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    def __init__(self, env="dev"):
        self.env = env                # careful: __init__ still runs on every call
a = Config("prod"); b = Config()
print(a is b, a.env)
''', "O(1)", "O(1)", why="Gotcha: <code>__init__</code> runs again on every call, so <code>Config()</code> reset env to 'dev'."),
  S("optimal", "Decorator with a cache, or functools.cache on a factory", '''
import functools
@functools.cache
def get_config(env="prod"):
    print("loading config once")
    return {"env": env, "bucket": f"s3://{env}-data"}
print(get_config() is get_config(), get_config()["bucket"])
''', "O(1)", "O(1)"),
  S("alt", "A module is already a singleton", '''
# settings.py
#   BUCKET = os.environ.get("BUCKET", "dev-data")
# anywhere:
#   import settings; settings.BUCKET
import sys, json
import json as json_again
print(json is json_again, "json" in sys.modules)   # the second import reuses the cached module
''', "O(1)", "O(1)")],
  say_="“The classic way overrides __new__, but __init__ still runs each time, which surprises people. In Python a module is imported once and cached, so module-level objects or a cached factory function are the simplest singletons. In Lambda, objects created outside the handler act as per-container singletons, which is how we reuse boto3 clients and DB connections.”")

P("o-record", G, "Model a record with @dataclass: validation, ordering, immutability", "M",
  "Create an <code>Order</code> record type with typed fields, a default list of tags, validation in <code>__post_init__</code>, sorting by amount, and an immutable (hashable) version usable in a set.",
  sols=[S("optimal", "dataclass features", '''
from dataclasses import dataclass, field, asdict, replace
@dataclass(order=True)
class Order:
    sort_key: float = field(init=False, repr=False)
    order_id: int
    amount: float
    tags: list[str] = field(default_factory=list)
    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("amount must be >= 0")
        self.sort_key = self.amount           # sort by amount only

@dataclass(frozen=True)
class Key:
    customer_id: int
    day: str

orders = [Order(1, 99.5), Order(2, 10.0, ["promo"]), Order(3, 45.0)]
print([o.order_id for o in sorted(orders)])
print(asdict(orders[1]))
print(len({Key(1, "2026-12-09"), Key(1, "2026-12-09"), Key(2, "2026-12-09")}))
k = Key(1, "2026-12-09"); print(replace(k, day="2026-12-10"))
try:
    Order(4, -1)
except ValueError as e:
    print("ValueError:", e)
''', "O(1)", "O(1)")])

P("o-stack-queue", G, "Implement a Stack and a Queue class", "E",
  "Implement <code>Stack</code> (push, pop, peek, is_empty, size) and <code>Queue</code> (enqueue, dequeue) with O(1) operations, raising clear errors on empty.",
  sols=[S("brute", "Queue on a list (pop(0) is O(n))", '''
q = [1, 2, 3]
q.append(4)
print(q.pop(0), q)      # shifts every element
''', "O(n) dequeue", "O(n)"),
  S("optimal", "list for the stack, deque for the queue", '''
from collections import deque
class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self):
        if not self._items: raise IndexError("pop from empty stack")
        return self._items.pop()
    def peek(self): return self._items[-1] if self._items else None
    def __len__(self): return len(self._items)
    def is_empty(self): return not self._items
class Queue:
    def __init__(self): self._items = deque()
    def enqueue(self, x): self._items.append(x)
    def dequeue(self):
        if not self._items: raise IndexError("dequeue from empty queue")
        return self._items.popleft()
    def __len__(self): return len(self._items)
s, q = Stack(), Queue()
for x in "abc":
    s.push(x)
    q.enqueue(x)
print(s.pop(), s.peek(), len(s), "|", q.dequeue(), len(q))
''', "O(1)", "O(n)")])

P("o-shapes", G, "Polymorphism: shapes with an abstract base class", "E",
  "Create an abstract <code>Shape</code> with <code>area()</code> and <code>perimeter()</code>, implement Circle and Rectangle, and sort a mixed list by area.",
  sols=[S("optimal", "ABC + __repr__ + key=", '''
import math
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...
    @abstractmethod
    def perimeter(self): ...
    def __repr__(self): return f"{type(self).__name__}(area={self.area():.2f})"
class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return math.pi * self.r ** 2
    def perimeter(self): return 2 * math.pi * self.r
class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
    def perimeter(self): return 2 * (self.w + self.h)
class Square(Rectangle):
    def __init__(self, s): super().__init__(s, s)
shapes = [Circle(1), Rectangle(2, 3), Square(1.5)]
print(sorted(shapes, key=lambda s: s.area()), round(sum(s.perimeter() for s in shapes), 2))
''', "O(n log n)", "O(n)")])

P("o-plugin-readers", G, "Design: pluggable file readers (factory + registry)", "M",
  "Design classes so new file formats can be added without changing the loader: <code>get_reader('x.csv').read()</code> picks the right reader by extension.",
  sols=[S("optimal", "Registry filled by a class decorator", '''
import csv, io, json
READERS = {}
def reader(ext):
    def deco(cls):
        READERS[ext] = cls
        return cls
    return deco
class BaseReader:
    def __init__(self, text): self.text = text
    def read(self): raise NotImplementedError
@reader(".csv")
class CsvReader(BaseReader):
    def read(self): return list(csv.DictReader(io.StringIO(self.text)))
@reader(".json")
class JsonReader(BaseReader):
    def read(self): return json.loads(self.text)
def get_reader(name, text):
    ext = name[name.rfind("."):]
    try:
        return READERS[ext](text)
    except KeyError:
        raise ValueError(f"no reader for {ext}") from None
print(get_reader("a.csv", "id,v\\n1,x\\n").read(), get_reader("b.json", '[{"id": 2}]').read())
print(sorted(READERS))
''', "O(1) lookup", "O(formats)")],
  say_="“Each reader registers itself with a decorator, and a factory picks one by extension. Adding Parquet means adding one class; the loader doesn't change, which is the open/closed principle.”")
