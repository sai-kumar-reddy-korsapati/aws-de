from lib import *

G = "Coding: lists &amp; tuples"

P("l-second-largest", G, "Second largest number", "E",
  "Return the second largest <b>distinct</b> value in a list, or None if there isn't one.",
  io=[("Input", "[10, 20, 4, 45, 99, 99]"), ("Output", "45")],
  clarify=["Distinct values? For [99, 99] is the answer 99 or None?", "Can the list be empty or have negatives?"],
  trap="<code>sorted(nums)[-2]</code> returns 99 for [..., 99, 99]; duplicates must be removed first.",
  sols=[S("brute", "Sort the distinct values", '''
def second_largest(nums):
    u = sorted(set(nums))
    return u[-2] if len(u) >= 2 else None
print(second_largest([10, 20, 4, 45, 99, 99]), second_largest([5, 5]), second_largest([-3, -1]))
''', "O(n log n)", "O(n)"),
  S("optimal", "One pass with two variables", '''
def second_largest(nums):
    first = second = None
    for n in nums:
        if first is None or n > first:
            first, second = n, first
        elif n != first and (second is None or n > second):
            second = n
    return second
print(second_largest([10, 20, 4, 45, 99, 99]), second_largest([5, 5]), second_largest([-3, -1]), second_largest([]))
''', "O(n)", "O(1)"),
  S("alt", "heapq for the k-th largest", '''
import heapq
nums = [10, 20, 4, 45, 99, 99]
print(heapq.nlargest(2, set(nums))[-1])
''', "O(n log k)", "O(n)")],
  say_="“Sorting the set is the quickest correct answer at O(n log n). The optimal is one pass tracking first and second, skipping values equal to first so duplicates don't count; I use None rather than 0 as the starting value so negative numbers work.”")

P("l-dedupe", G, "Remove duplicates, keep order", "E",
  "Remove duplicates from a list keeping the first occurrence of each value.",
  io=[("Input", "[3, 1, 3, 2, 1, 5]"), ("Output", "[3, 1, 2, 5]")],
  sols=[S("brute", "Check the output list", '''
def dedupe(items):
    out = []
    for x in items:
        if x not in out:       # O(n) scan each time
            out.append(x)
    return out
print(dedupe([3, 1, 3, 2, 1, 5]))
''', "O(n²)", "O(n)"),
  S("optimal", "Seen set", '''
def dedupe(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
print(dedupe([3, 1, 3, 2, 1, 5]))
''', "O(n)", "O(n)"),
  S("pythonic", "dict.fromkeys (insertion-ordered)", '''
nums = [3, 1, 3, 2, 1, 5]
print(list(dict.fromkeys(nums)), sorted(set(nums)))
records = [{"id": 1, "v": "a"}, {"id": 2, "v": "b"}, {"id": 1, "v": "c"}]
first = {}
for r in records:
    first.setdefault(r["id"], r)          # keep the first record per id
print(list(first.values()))
''', "O(n)", "O(n)")],
  fu=[("The items are dicts (unhashable)?", "Dedupe by a key: keep a set of <code>r['id']</code>, or of <code>tuple(sorted(r.items()))</code> for whole-record duplicates."),
      ("Keep the LAST occurrence instead?", "Walk the list backwards with the seen set, then reverse the result; or <code>list({k: v for ...}.values())</code> where later values overwrite earlier ones.")])

P("l-find-dups", G, "Find duplicate elements", "E",
  "Return the values that appear more than once, each only once.",
  io=[("Input", "[1, 2, 3, 2, 4, 1, 1]"), ("Output", "[1, 2] in first-seen order, or [2, 1] in the order they repeat")],
  sols=[S("brute", "count() per element", '''
nums = [1, 2, 3, 2, 4, 1, 1]
out = []
for x in nums:
    if nums.count(x) > 1 and x not in out:
        out.append(x)
print(out)
''', "O(n²)", "O(n)"),
  S("optimal", "Two sets in one pass", '''
def dups(nums):
    seen, dup, out = set(), set(), []
    for x in nums:
        if x in seen and x not in dup:
            dup.add(x); out.append(x)       # order of the SECOND sighting
        seen.add(x)
    return out
print(dups([1, 2, 3, 2, 4, 1, 1]))
from collections import Counter
print([x for x, c in Counter([1, 2, 3, 2, 4, 1, 1]).items() if c > 1])   # order of the FIRST sighting
''', "O(n)", "O(n)")])

P("l-missing", G, "Find the missing number", "E",
  "A list holds distinct numbers from 1 to n with exactly one missing. Find it. Then: find all missing numbers in a range.",
  io=[("Input", "[1, 2, 4, 6, 3, 7, 8]"), ("Output", "5")],
  sols=[S("brute", "Check each candidate", '''
nums = [1, 2, 4, 6, 3, 7, 8]
for i in range(1, len(nums) + 2):
    if i not in nums:            # O(n) each time
        print(i)
''', "O(n²)", "O(1)"),
  S("optimal", "Arithmetic sum (or XOR)", '''
def missing(nums):
    n = len(nums) + 1
    return n * (n + 1) // 2 - sum(nums)
print(missing([1, 2, 4, 6, 3, 7, 8]))
from functools import reduce
from operator import xor
nums = [1, 2, 4, 6, 3, 7, 8]
print(reduce(xor, range(1, len(nums) + 2)) ^ reduce(xor, nums))
''', "O(n)", "O(1)"),
  S("alt", "Many missing: set difference", '''
ids = [101, 103, 104, 108]
print(sorted(set(range(min(ids), max(ids) + 1)) - set(ids)))
''', "O(n)", "O(n)", why="Typical data-engineering version: find gaps in sequence IDs or dates.")])

P("l-flatten", G, "Flatten a nested list", "M",
  "Flatten one level, then arbitrarily deep nesting. Strings must not be split into characters.",
  io=[("Input", "[1, [2, [3, [4, 'ab']]], (5, 6), []]"), ("Output", "[1, 2, 3, 4, 'ab', 5, 6]")],
  sols=[S("pythonic", "One level: comprehension or chain", '''
import itertools
nested = [[1, 2], [3], [], [4, 5]]
print([x for sub in nested for x in sub], list(itertools.chain.from_iterable(nested)), sum(nested, []))
''', "O(n)", "O(n)", why="<code>sum(lists, [])</code> works but is O(n²) because each + copies; avoid it."),
  S("better", "Any depth: recursion", '''
def flatten(items):
    out = []
    for x in items:
        if isinstance(x, (list, tuple)):
            out.extend(flatten(x))
        else:
            out.append(x)
    return out
print(flatten([1, [2, [3, [4, "ab"]]], (5, 6), []]))
''', "O(n)", "O(depth) stack + output"),
  S("optimal", "Any depth: generator with an explicit stack (no recursion limit)", '''
def flatten(items):
    stack = [iter(items)]
    while stack:
        for x in stack[-1]:
            if isinstance(x, (list, tuple)):
                stack.append(iter(x))
                break
            yield x
        else:
            stack.pop()
print(list(flatten([1, [2, [3, [4, "ab"]]], (5, 6), []])))
deep = [0]
for _ in range(5000): deep = [deep]
print(list(flatten(deep)))
''', "O(n)", "O(depth)")],
  say_="“One level is a nested comprehension or chain.from_iterable. For any depth I recurse, checking isinstance list or tuple so strings stay whole. If nesting could be very deep, I use an explicit stack of iterators to avoid Python's recursion limit, and write it as a generator so it streams.”")

P("l-even-odd-split", G, "Split into even and odd, positives and negatives", "E",
  "Split a list into evens and odds in one pass, keeping order.",
  io=[("Input", "[5, 8, 3, 2, 7, 10]"), ("Output", "evens [8, 2, 10], odds [5, 3, 7]")],
  sols=[S("brute", "Two comprehensions (two passes)", '''
nums = [5, 8, 3, 2, 7, 10]
print([n for n in nums if n % 2 == 0], [n for n in nums if n % 2])
''', "O(n)", "O(n)"),
  S("optimal", "One pass into a dict of lists", '''
nums = [5, 8, 3, 2, 7, 10]
groups = {"even": [], "odd": []}
for n in nums:
    groups["odd" if n % 2 else "even"].append(n)
print(groups)
print(sorted(nums, key=lambda n: n % 2))     # evens first, stable sort keeps order
''', "O(n)", "O(n)")])

P("l-chunks", G, "Split a list into batches of size n", "E",
  "Split records into batches of at most n, for example to call an API that accepts 25 items per request (DynamoDB batch_write) or 500 (Firehose put_record_batch).",
  io=[("Input", "list(range(1, 11)), n = 4"), ("Output", "[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10]]")],
  sols=[S("pythonic", "Slicing with a step", '''
def chunks(items, n):
    return [items[i:i + n] for i in range(0, len(items), n)]
print(chunks(list(range(1, 11)), 4))
''', "O(len)", "O(len)"),
  S("optimal", "Generator for any iterable (streams, files)", '''
from itertools import islice
def batched(iterable, n):
    it = iter(iterable)
    while batch := list(islice(it, n)):
        yield batch
print(list(batched(range(1, 11), 4)))
print(sum(1 for _ in batched((x for x in range(1_000_003)), 500)), "batches")
''', "O(len)", "O(n)", why="Works on generators and files that can't be sliced. Python 3.12+ has <code>itertools.batched</code> (returns tuples).")])

P("l-sort-tuples", G, "Sort a list of tuples by the second item", "E",
  "Sort by the second element ascending; then by the second descending and the first ascending for ties. Then do it without <code>sorted</code>.",
  io=[("Input", "[('b', 2), ('a', 3), ('c', 1), ('d', 3)]"), ("Output", "[('c', 1), ('b', 2), ('a', 3), ('d', 3)]")],
  sols=[S("pythonic", "key functions", '''
from operator import itemgetter
data = [("b", 2), ("a", 3), ("c", 1), ("d", 3)]
print(sorted(data, key=lambda t: t[1]))
print(sorted(data, key=itemgetter(1)))
print(sorted(data, key=lambda t: (-t[1], t[0])))
''', "O(n log n)", "O(n)"),
  S("brute", "Bubble sort by hand (when asked “no built-ins”)", '''
def sort_by_second(data):
    a = list(data)
    for i in range(len(a)):
        swapped = False
        for j in range(len(a) - 1 - i):
            if a[j][1] > a[j + 1][1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped: break
    return a
print(sort_by_second([("b", 2), ("a", 3), ("c", 1), ("d", 3)]))
''', "O(n²)", "O(n)")])

P("l-rotate", G, "Rotate a list by k", "E",
  "Rotate right by k steps (k can be larger than the length or negative).",
  io=[("Input", "[1, 2, 3, 4, 5], k = 2"), ("Output", "[4, 5, 1, 2, 3]")],
  sols=[S("brute", "Move one element k times", '''
a = [1, 2, 3, 4, 5]
for _ in range(2):
    a.insert(0, a.pop())        # O(n) each
print(a)
''', "O(n·k)", "O(1)"),
  S("pythonic", "Slicing with k % n, and deque.rotate", '''
from collections import deque
def rotate(a, k):
    if not a: return a
    k %= len(a)
    return a[-k:] + a[:-k]
print(rotate([1, 2, 3, 4, 5], 2), rotate([1, 2, 3, 4, 5], 7), rotate([1, 2, 3, 4, 5], -1))
d = deque([1, 2, 3, 4, 5]); d.rotate(2); print(list(d))
''', "O(n)", "O(n)"),
  S("optimal", "In place with three reversals", '''
def rotate_inplace(a, k):
    n = len(a)
    if n == 0: return
    k %= n
    def rev(i, j):
        while i < j:
            a[i], a[j] = a[j], a[i]; i += 1; j -= 1
    rev(0, n - 1); rev(0, k - 1); rev(k, n - 1)
x = [1, 2, 3, 4, 5]; rotate_inplace(x, 2); print(x)
''', "O(n)", "O(1)")],
  trap="Forgetting <code>k %= len(a)</code> breaks k larger than the list, and an empty list makes <code>k % 0</code> raise ZeroDivisionError. Test k = 0, k = n, k &gt; n, negative k and an empty list.")

P("l-common", G, "Common elements of two or three lists", "E",
  "Return the values present in all lists, keeping the order of the first list and no duplicates.",
  io=[("Input", "[1, 5, 10, 20, 40, 80], [6, 7, 20, 80, 100], [3, 4, 15, 20, 30, 70, 80, 120]"), ("Output", "[20, 80]")],
  sols=[S("brute", "Nested membership on lists", '''
a, b, c = [1, 5, 10, 20, 40, 80], [6, 7, 20, 80, 100], [3, 4, 15, 20, 30, 70, 80, 120]
print([x for x in a if x in b and x in c])
''', "O(n·(m+p))", "O(1)"),
  S("optimal", "Sets", '''
a, b, c = [1, 5, 10, 20, 40, 80], [6, 7, 20, 80, 100], [3, 4, 15, 20, 30, 70, 80, 120]
common = set(b) & set(c)
print([x for x in dict.fromkeys(a) if x in common], sorted(set(a).intersection(b, c)))
''', "O(n + m + p)", "O(m + p)"),
  S("alt", "Already sorted: three pointers, O(1) space", '''
def common_sorted(a, b, c):
    i = j = k = 0; out = []
    while i < len(a) and j < len(b) and k < len(c):
        if a[i] == b[j] == c[k]:
            if not out or out[-1] != a[i]: out.append(a[i])
            i += 1; j += 1; k += 1
        else:
            m = max(a[i], b[j], c[k])
            if a[i] < m: i += 1
            if b[j] < m: j += 1
            if c[k] < m: k += 1
    return out
print(common_sorted([1, 5, 10, 20, 40, 80], [6, 7, 20, 80, 100], [3, 4, 15, 20, 30, 70, 80, 120]))
''', "O(n + m + p)", "O(1)")],
  fu=[("Keep duplicates (multiset intersection)?", "<code>list((Counter(a) &amp; Counter(b)).elements())</code>.")])

P("l-copy-bug", G, "Spot the bug: shallow copy and list multiplication", "M",
  "A teammate builds a 3×3 grid and a per-day config list, and every change shows up everywhere. Explain and fix.",
  sols=[S("brute", "The buggy code", '''
grid = [[0] * 3] * 3
grid[1][1] = 5
print(grid)
base = {"retries": 3, "tags": []}
daily = [base.copy() for _ in range(2)]
daily[0]["tags"].append("urgent")
print(daily)
''', None, None, why="<code>* 3</code> repeats references to one inner list. <code>dict.copy()</code> is shallow, so both copies share the same <code>tags</code> list."),
  S("optimal", "The fix", '''
import copy
grid = [[0] * 3 for _ in range(3)]
grid[1][1] = 5
print(grid)
base = {"retries": 3, "tags": []}
daily = [copy.deepcopy(base) for _ in range(2)]
daily[0]["tags"].append("urgent")
print(daily)
''', None, None)],
  say_="“Both bugs are about references. Multiplying a list of lists repeats the same inner object, and copy() copies only the top level. I create fresh inner lists with a comprehension and use deepcopy when nested mutable values must be independent.”")

P("l-two-sum", G, "Pair with a given sum", "E",
  "Return the indexes of two numbers that add up to a target. Then return all unique value pairs.",
  io=[("Input", "[2, 7, 11, 15, 1, 8], target 9"), ("Output", "(0, 1); all pairs [(1, 8), (2, 7)]")],
  sols=[S("brute", "Every pair", '''
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j
    return None
print(two_sum([2, 7, 11, 15, 1, 8], 9))
''', "O(n²)", "O(1)"),
  S("optimal", "Dict of value → index", '''
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None
def all_pairs(nums, target):
    seen, pairs = set(), set()
    for n in nums:
        if target - n in seen:
            pairs.add((min(n, target - n), max(n, target - n)))
        seen.add(n)
    return sorted(pairs)
print(two_sum([2, 7, 11, 15, 1, 8], 9), all_pairs([2, 7, 11, 15, 1, 8], 9))
''', "O(n)", "O(n)")])

P("l-move-zeros", G, "Move zeros (or NULLs) to the end", "E",
  "Move all zeros to the end keeping the order of the others. Data version: push None values to the end.",
  io=[("Input", "[0, 1, 0, 3, 12]"), ("Output", "[1, 3, 12, 0, 0]")],
  sols=[S("pythonic", "Filter and pad, or a stable sort", '''
a = [0, 1, 0, 3, 12]
print([x for x in a if x != 0] + [0] * a.count(0))
print(sorted(a, key=lambda x: x == 0))
vals = [3, None, 1, None, 2]
print(sorted(vals, key=lambda v: (v is None, v if v is not None else 0)))
''', "O(n) / O(n log n)", "O(n)"),
  S("optimal", "In place with a write pointer", '''
def move_zeros(a):
    w = 0
    for x in a:
        if x != 0:
            a[w] = x; w += 1
    for i in range(w, len(a)):
        a[i] = 0
a = [0, 1, 0, 3, 12]; move_zeros(a); print(a)
''', "O(n)", "O(1)")])

P("l-merge-sorted", G, "Merge two sorted lists", "E",
  "Merge two sorted lists into one sorted list without calling sort.",
  io=[("Input", "[1, 3, 5, 9], [2, 3, 6]"), ("Output", "[1, 2, 3, 3, 5, 6, 9]")],
  sols=[S("brute", "Concatenate and sort", '''
print(sorted([1, 3, 5, 9] + [2, 3, 6]))
''', "O((n+m) log(n+m))", "O(n+m)"),
  S("optimal", "Two pointers (and heapq.merge for streams)", '''
import heapq
def merge(a, b):
    i = j = 0; out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    out.extend(a[i:]); out.extend(b[j:])
    return out
print(merge([1, 3, 5, 9], [2, 3, 6]), list(heapq.merge([1, 3, 5, 9], [2, 3, 6], [0, 10])))
''', "O(n + m)", "O(n + m)", why="<code>heapq.merge</code> lazily merges many sorted inputs, like sorted part files.")])

P("l-cumulative", G, "Running total and moving average", "E",
  "Return the running total of daily sales and a 3-day moving average.",
  io=[("Input", "[10, 20, 30, 40, 50]"), ("Output", "[10, 30, 60, 100, 150]; [20.0, 30.0, 40.0]")],
  sols=[S("brute", "Recompute each window", '''
s = [10, 20, 30, 40, 50]
print([sum(s[:i + 1]) for i in range(len(s))])          # O(n²)
print([sum(s[i:i + 3]) / 3 for i in range(len(s) - 2)])
''', "O(n²) / O(n·k)", "O(n)"),
  S("optimal", "accumulate and a sliding window sum", '''
from itertools import accumulate
s = [10, 20, 30, 40, 50]
print(list(accumulate(s)))
def moving_avg(xs, k):
    window = sum(xs[:k]); out = [window / k]
    for i in range(k, len(xs)):
        window += xs[i] - xs[i - k]          # add the new, drop the old
        out.append(window / k)
    return out
print(moving_avg(s, 3))
''', "O(n)", "O(n)")])

P("l-frequency-sort", G, "Sort by frequency", "M",
  "Sort values by how often they occur (most frequent first); ties by value ascending.",
  io=[("Input", "[4, 6, 2, 6, 4, 4, 9]"), ("Output", "[4, 4, 4, 6, 6, 2, 9]")],
  sols=[S("optimal", "Counter + sort key", '''
from collections import Counter
nums = [4, 6, 2, 6, 4, 4, 9]
c = Counter(nums)
print(sorted(nums, key=lambda x: (-c[x], x)))
print([x for x, _ in c.most_common()])
''', "O(n log n)", "O(n)")])

P("l-transpose-unzip", G, "Transpose a matrix, unzip pairs", "E",
  "Transpose a list of rows into columns, and split a list of pairs into two lists.",
  io=[("Input", "[[1, 2, 3], [4, 5, 6]]; [('a', 1), ('b', 2)]"), ("Output", "[[1, 4], [2, 5], [3, 6]]; ['a', 'b'] [1, 2]")],
  sols=[S("brute", "Index loops", '''
m = [[1, 2, 3], [4, 5, 6]]
t = []
for c in range(len(m[0])):
    t.append([m[r][c] for r in range(len(m))])
print(t)
''', "O(r·c)", "O(r·c)"),
  S("pythonic", "zip(*rows)", '''
m = [[1, 2, 3], [4, 5, 6]]
print([list(col) for col in zip(*m)])
names, nums = zip(*[("a", 1), ("b", 2)])
print(list(names), list(nums))
''', "O(r·c)", "O(r·c)")])

P("l-kth-largest", G, "Top-k values", "M",
  "Return the k largest values (sorted descending) from a large list.",
  io=[("Input", "[3, 2, 1, 5, 6, 4], k = 2"), ("Output", "[6, 5]")],
  sols=[S("brute", "Sort everything", '''
print(sorted([3, 2, 1, 5, 6, 4], reverse=True)[:2])
''', "O(n log n)", "O(n)"),
  S("optimal", "A heap of size k", '''
import heapq
nums = [3, 2, 1, 5, 6, 4]
print(heapq.nlargest(2, nums))
def topk(stream, k):
    h = []
    for x in stream:
        if len(h) < k: heapq.heappush(h, x)
        elif x > h[0]: heapq.heapreplace(h, x)     # keep only the k biggest
    return sorted(h, reverse=True)
print(topk(iter(nums), 2))
''', "O(n log k)", "O(k)", why="Works on a stream that never fits in memory: only k items are kept.")])

P("l-remove-value", G, "Remove all occurrences of a value", "E",
  "Remove every occurrence of a value. Show why removing inside a for loop is a bug.",
  io=[("Input", "[1, 2, 2, 3, 2], remove 2"), ("Output", "[1, 3]")],
  sols=[S("brute", "The buggy way", '''
a = [1, 2, 2, 3, 2]
for x in a:
    if x == 2:
        a.remove(x)       # shifts items left; the loop skips the next one
print(a)
''', None, None),
  S("optimal", "Build a new list, or assign to a slice", '''
a = [1, 2, 2, 3, 2]
print([x for x in a if x != 2])
a[:] = [x for x in a if x != 2]     # changes the same list object in place
print(a)
''', "O(n)", "O(n)")])
