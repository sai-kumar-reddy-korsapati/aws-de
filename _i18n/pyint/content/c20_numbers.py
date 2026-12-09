from lib import *

G = "Coding: numbers &amp; basics"

P("n-swap", G, "Swap two variables", "E",
  "Swap the values of <code>a</code> and <code>b</code>. Then do it without a temporary variable and without tuple unpacking.",
  io=[("Input", "a = 5, b = 9"), ("Output", "a = 9, b = 5")],
  sols=[S("brute", "Temporary variable", '''
a, b = 5, 9
tmp = a
a = b
b = tmp
print(a, b)
''', "O(1)", "O(1)"),
  S("pythonic", "Tuple unpacking", '''
a, b = 5, 9
a, b = b, a          # the right side builds a tuple (9, 5), then unpacks it
print(a, b)
''', "O(1)", "O(1)"),
  S("alt", "Arithmetic and XOR (only for numbers)", '''
a, b = 5, 9
a = a + b; b = a - b; a = a - b
print(a, b)
a, b = 5, 9
a ^= b; b ^= a; a ^= b
print(a, b)
''', "O(1)", "O(1)", why="Asked to test your thinking. In real code always use <code>a, b = b, a</code>.")],
  say_="“In Python I just write a, b = b, a: the right side is packed into a tuple and unpacked into the names. If asked without unpacking, the arithmetic trick works for numbers; Python ints don't overflow, so it's safe here, unlike in C.”")

P("n-even-odd", G, "Even or odd, positive or negative", "E",
  "Write a function that returns <code>'even'</code> or <code>'odd'</code> for an integer, and another that says whether a number is positive, negative or zero.",
  io=[("Input", "7, -4, 0"), ("Output", "odd, even, even | positive, negative, zero")],
  sols=[S("pythonic", "Modulo and a ternary", '''
def parity(n: int) -> str:
    return "even" if n % 2 == 0 else "odd"

def sign(n: float) -> str:
    if n > 0: return "positive"
    if n < 0: return "negative"
    return "zero"

for n in (7, -4, 0):
    print(n, parity(n), sign(n))
print("bitwise:", [("odd" if n & 1 else "even") for n in (7, -4, 0)])
''', "O(1)", "O(1)")],
  say_="“n % 2 == 0 means even; in Python this also works for negatives because % follows the sign of the divisor. n & 1 is the bitwise version.”")

P("n-fizzbuzz", G, "FizzBuzz", "E",
  "Print numbers 1 to n. For multiples of 3 print <code>Fizz</code>, of 5 print <code>Buzz</code>, of both print <code>FizzBuzz</code>.",
  io=[("Input", "n = 15"), ("Output", "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz")],
  trap="Checking 3 before 15 prints “Fizz” for 15. Check the combined case first, or build the string.",
  sols=[S("brute", "if / elif", '''
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0: out.append("FizzBuzz")
        elif i % 3 == 0: out.append("Fizz")
        elif i % 5 == 0: out.append("Buzz")
        else: out.append(str(i))
    return out
print(" ".join(fizzbuzz(15)))
''', "O(n)", "O(n)"),
  S("pythonic", "Build the word (easy to extend with 7 → 'Bazz')", '''
def fizzbuzz(n, rules=((3, "Fizz"), (5, "Buzz"))):
    return [("".join(w for d, w in rules if i % d == 0) or str(i)) for i in range(1, n + 1)]
print(" ".join(fizzbuzz(15)))
print(" ".join(fizzbuzz(21, ((3, "Fizz"), (5, "Buzz"), (7, "Bazz")))[-1:]))
''', "O(n·r)", "O(n)")],
  say_="“I check divisibility for each rule and concatenate the words, falling back to the number; that way adding a new rule is just data, not another elif.”")

P("n-reverse-num", G, "Reverse a number", "E",
  "Reverse the digits of an integer. Keep the sign: <code>-123 → -321</code>. Leading zeros disappear: <code>1200 → 21</code>.",
  io=[("Input", "12345, -120"), ("Output", "54321, -21")],
  sols=[S("pythonic", "Through a string", '''
def reverse_num(n: int) -> int:
    sign = -1 if n < 0 else 1
    return sign * int(str(abs(n))[::-1])
print(reverse_num(12345), reverse_num(-120))
''', "O(d)", "O(d)", why="d = number of digits."),
  S("optimal", "Math only (what they ask “without converting to string”)", '''
def reverse_num(n: int) -> int:
    sign, n = (-1 if n < 0 else 1), abs(n)
    rev = 0
    while n:
        n, digit = divmod(n, 10)
        rev = rev * 10 + digit
    return sign * rev
print(reverse_num(12345), reverse_num(-120), reverse_num(0))
''', "O(d)", "O(1)")],
  fu=[("What changes if the result must fit in a 32-bit int?", "Check the result against -2**31 and 2**31 - 1 and return 0 if it doesn't fit. Python ints never overflow, so the check must be explicit.")])

P("n-palindrome-num", G, "Palindrome number", "E",
  "Check whether an integer reads the same backwards. Negative numbers are not palindromes.",
  io=[("Input", "121, -121, 10"), ("Output", "True, False, False")],
  sols=[S("pythonic", "String compare", '''
def is_pal(n: int) -> bool:
    s = str(n)
    return s == s[::-1]
print([is_pal(x) for x in (121, -121, 10)])
''', "O(d)", "O(d)"),
  S("optimal", "Reverse half the number", '''
def is_pal(n: int) -> bool:
    if n < 0 or (n % 10 == 0 and n != 0):
        return False
    rev = 0
    while n > rev:
        rev = rev * 10 + n % 10
        n //= 10
    return n == rev or n == rev // 10     # odd length: drop the middle digit
print([is_pal(x) for x in (121, -121, 10, 1221, 0)])
''', "O(d)", "O(1)")])

P("n-digits-sum", G, "Sum and count of digits", "E",
  "Return the sum of the digits and the number of digits of a non-negative integer. Then compute the <i>digital root</i> (repeat until one digit).",
  io=[("Input", "9875"), ("Output", "sum 29, digits 4, digital root 2")],
  sols=[S("pythonic", "Strings", '''
n = 9875
print(sum(int(c) for c in str(n)), len(str(n)))
''', "O(d)", "O(d)"),
  S("optimal", "Math, and the O(1) digital root", '''
def digit_sum(n):
    total = 0
    while n:
        total += n % 10
        n //= 10
    return total
def digital_root(n):
    while n >= 10:
        n = digit_sum(n)
    return n
print(digit_sum(9875), digital_root(9875), 1 + (9875 - 1) % 9)   # the formula, for n > 0
''', "O(d)", "O(1)")])

P("n-armstrong", G, "Armstrong number", "E",
  "A number is an Armstrong number if the sum of its digits, each raised to the power of the number of digits, equals the number (153 = 1³ + 5³ + 3³). Check one number, then list all up to 10,000.",
  io=[("Input", "153, 123"), ("Output", "True, False")],
  sols=[S("pythonic", "Generator inside sum", '''
def is_armstrong(n: int) -> bool:
    s = str(n)
    k = len(s)
    return n == sum(int(d) ** k for d in s)
print(is_armstrong(153), is_armstrong(123))
print([n for n in range(1, 10_000) if is_armstrong(n)])
''', "O(d) per number", "O(d)")])

P("n-factorial", G, "Factorial: loop, recursion, built-in", "E",
  "Compute n! for n ≥ 0. Raise an error for negative input.",
  io=[("Input", "5"), ("Output", "120")],
  sols=[S("brute", "Recursion", '''
def fact_rec(n):
    if n < 0: raise ValueError("n must be >= 0")
    return 1 if n <= 1 else n * fact_rec(n - 1)
print(fact_rec(5))
''', "O(n)", "O(n) call stack"),
  S("optimal", "Loop (no recursion limit) and math.factorial", '''
import math
from functools import reduce
from operator import mul
def fact(n):
    if n < 0: raise ValueError("n must be >= 0")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
print(fact(5), fact(0), math.factorial(20) == fact(20), reduce(mul, range(1, 6), 1))
print(len(str(fact(1000))), "digits in 1000!")
''', "O(n)", "O(1)")],
  say_="“Recursion is elegant but Python has a recursion limit of about 1000 and no tail-call optimisation, so for big n I use a loop or math.factorial. Python ints are arbitrary precision, so 1000! is exact.”")

P("n-fibonacci", G, "Fibonacci: recursion, memo, iterative, generator", "E",
  "Return the n-th Fibonacci number (F0 = 0, F1 = 1) and the first n numbers of the series.",
  io=[("Input", "n = 10"), ("Output", "F10 = 55; series 0 1 1 2 3 5 8 13 21 34")],
  sols=[S("brute", "Plain recursion: exponential", '''
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(10))
''', "O(2ⁿ)", "O(n)", why="Recomputes the same values again and again; fib(35) takes seconds."),
  S("better", "Memoised with lru_cache", '''
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(90))
''', "O(n)", "O(n)"),
  S("optimal", "Iterative, and a generator for the series", '''
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
def fib_series(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
print(fib(10), fib(90), list(fib_series(10)))
''', "O(n)", "O(1)")],
  say_="“The naive recursion is O(2ⁿ) because it recomputes subproblems. Adding lru_cache makes it O(n). The best is a loop with two variables, O(n) time and O(1) space, and if they want the series I yield it from a generator.”")

P("n-prime", G, "Prime check and primes up to N", "E",
  "Check if n is prime. Then return all primes ≤ N.",
  io=[("Input", "29; N = 30"), ("Output", "True; [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]")],
  sols=[S("brute", "Try every divisor", '''
def is_prime(n):
    if n < 2: return False
    for d in range(2, n):
        if n % d == 0: return False
    return True
print(is_prime(29), is_prime(1), is_prime(91))
''', "O(n)", "O(1)"),
  S("better", "Only up to √n, skip even numbers", '''
import math
def is_prime(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0: return False
    for d in range(3, math.isqrt(n) + 1, 2):
        if n % d == 0: return False
    return True
print([n for n in range(30) if is_prime(n)])
''', "O(√n)", "O(1)", why="If n = a·b, one of a or b is ≤ √n, so checking beyond √n is wasted work."),
  S("optimal", "Sieve of Eratosthenes for many primes", '''
def primes_upto(n):
    if n < 2: return []
    is_p = [True] * (n + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_p[i]:
            is_p[i*i::i] = [False] * len(range(i*i, n + 1, i))   # cross out multiples
    return [i for i, p in enumerate(is_p) if p]
print(primes_upto(30), len(primes_upto(1_000_000)))
''', "O(n log log n)", "O(n)")])

P("n-gcd-lcm", G, "GCD and LCM", "E",
  "Find the greatest common divisor and least common multiple of two numbers, then of a list.",
  io=[("Input", "12, 18; [4, 6, 8]"), ("Output", "gcd 6, lcm 36; gcd 2, lcm 24")],
  sols=[S("optimal", "Euclid's algorithm, then the library", '''
import math
from functools import reduce
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
def lcm(a, b):
    return a * b // gcd(a, b)
print(gcd(12, 18), lcm(12, 18))
nums = [4, 6, 8]
print(reduce(gcd, nums), reduce(lcm, nums), math.gcd(*nums), math.lcm(*nums))
''', "O(log min(a,b))", "O(1)")])

P("n-leap-year", G, "Leap year", "E",
  "A year is a leap year if divisible by 4, except century years, which must be divisible by 400.",
  io=[("Input", "2024, 1900, 2000, 2026"), ("Output", "True, False, True, False")],
  sols=[S("pythonic", "One boolean expression, checked against calendar", '''
import calendar
def is_leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
years = [2024, 1900, 2000, 2026]
print([is_leap(y) for y in years], [calendar.isleap(y) for y in years])
''', "O(1)", "O(1)")])

P("n-largest-three", G, "Largest of three, and max without max()", "E",
  "Find the largest of three numbers, then the largest and second largest in a list without using <code>max</code> or <code>sort</code>.",
  io=[("Input", "4, 9, 2; [3, 8, 8, 1]"), ("Output", "9; largest 8")],
  sols=[S("brute", "if / elif", '''
def largest3(a, b, c):
    if a >= b and a >= c: return a
    if b >= c: return b
    return c
print(largest3(4, 9, 2), max(4, 9, 2))
''', "O(1)", "O(1)"),
  S("optimal", "One pass", '''
def my_max(nums):
    if not nums: raise ValueError("empty list")
    best = nums[0]
    for n in nums[1:]:
        if n > best:
            best = n
    return best
print(my_max([3, 8, 8, 1]), my_max([-5, -2, -9]))
''', "O(n)", "O(1)", why="Start from the first element, not 0, so all-negative lists work.")])

P("n-number-pattern", G, "Print patterns (triangle, pyramid)", "E",
  "Print a right triangle of stars, a number pyramid, and Floyd's triangle for n = 4. Pattern printing still shows up in screening rounds.",
  sols=[S("pythonic", "String multiplication and center()", '''
n = 4
for i in range(1, n + 1):
    print("*" * i)
for i in range(1, n + 1):
    print(" ".join(str(j) for j in range(1, i + 1)).center(2 * n - 1))
k = 1
for i in range(1, n + 1):
    print(" ".join(str(x) for x in range(k, k + i)))
    k += i
''', "O(n²)", "O(n)")])

P("n-base-convert", G, "Decimal to binary and back", "E",
  "Convert a decimal number to binary without <code>bin()</code>, and binary back to decimal without <code>int(s, 2)</code>.",
  io=[("Input", "13; '1101'"), ("Output", "'1101'; 13")],
  sols=[S("optimal", "Repeated division and Horner's rule", '''
def to_binary(n):
    if n == 0: return "0"
    bits = []
    while n:
        n, r = divmod(n, 2)
        bits.append(str(r))
    return "".join(reversed(bits))
def from_binary(s):
    value = 0
    for ch in s:
        value = value * 2 + int(ch)
    return value
print(to_binary(13), from_binary("1101"), bin(13)[2:], int("1101", 2), format(13, "08b"))
''', "O(log n)", "O(log n)")])
