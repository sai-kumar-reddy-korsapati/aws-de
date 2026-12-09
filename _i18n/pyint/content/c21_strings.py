from lib import *

G = "Coding: strings"

P("s-reverse", G, "Reverse a string (5 ways)", "E",
  "Reverse a string. Interviewers often add “without slicing” or “without built-ins”.",
  io=[("Input", "'python'"), ("Output", "'nohtyp'")],
  sols=[S("brute", "Loop, prepending (what not to do at scale)", '''
def rev(s):
    out = ""
    for ch in s:
        out = ch + out          # builds a new string every time: O(n²)
    return out
print(rev("python"))
''', "O(n²)", "O(n)"),
  S("better", "Loop backwards into a list, then join", '''
def rev(s):
    chars = []
    for i in range(len(s) - 1, -1, -1):
        chars.append(s[i])
    return "".join(chars)
print(rev("python"))
''', "O(n)", "O(n)"),
  S("alt", "Two pointers on a list (in-place style)", '''
def rev(s):
    a = list(s)
    i, j = 0, len(a) - 1
    while i < j:
        a[i], a[j] = a[j], a[i]
        i += 1; j -= 1
    return "".join(a)
print(rev("python"), rev(""), rev("a"))
''', "O(n)", "O(n)"),
  S("pythonic", "Slicing and reversed()", '''
s = "python"
print(s[::-1], "".join(reversed(s)))
''', "O(n)", "O(n)")],
  say_="“In Python I'd write s[::-1]. Without slicing, I walk backwards and collect characters in a list, then join once; I avoid out = ch + out in a loop because strings are immutable and that's quadratic.”",
  fu=[("Reverse a string with recursion?", "<code>def rev(s): return s if len(s) &lt;= 1 else rev(s[1:]) + s[0]</code>. It's O(n²) and hits the recursion limit near 1000 characters, so only for demonstration."),
      ("Reverse only the letters, keeping other characters in place?", "Two pointers that skip non-letters: move i forward and j backward until both are letters, then swap.")])

P("s-vowels", G, "Count vowels and consonants", "E",
  "Count the vowels and consonants in a string. Ignore case; spaces, digits and punctuation are neither.",
  io=[("Input", "'Data Engineer 2026!'"), ("Output", "(6, 6): vowels a a E i e e, consonants D t n g n r")],
  clarify=["Is <code>y</code> a vowel? (Usually no.)", "Count only English letters? What about accented letters?", "Return counts, or the vowels themselves?"],
  sols=[S("brute", "Loop with if / elif", '''
def count_vc(s):
    vowels = consonants = 0
    for ch in s.lower():
        if ch in "aeiou":
            vowels += 1
        elif "a" <= ch <= "z":
            consonants += 1
    return vowels, consonants
print(count_vc("Data Engineer 2026!"))
''', "O(n)", "O(1)"),
  S("pythonic", "Set membership and sum()", '''
VOWELS = set("aeiouAEIOU")
def count_vc(s):
    letters = [c for c in s if c.isascii() and c.isalpha()]
    v = sum(c in VOWELS for c in letters)          # True counts as 1
    return v, len(letters) - v
print(count_vc("Data Engineer 2026!"))
from collections import Counter
print(Counter(c for c in "Data Engineer".lower() if c in "aeiou"))   # which vowels, how many
''', "O(n)", "O(1)")],
  say_="“I lowercase once, keep a set of vowels for O(1) checks, and count letters only, so digits and punctuation are skipped. If they want each vowel's count, Counter over the filtered characters.”",
  fu=[("Return the string without vowels?", "<code>''.join(c for c in s if c.lower() not in 'aeiou')</code> or <code>s.translate(str.maketrans('', '', 'aeiouAEIOU'))</code>."),
      ("Count vowels in each word of a sentence?", "<code>{w: sum(c in 'aeiou' for c in w.lower()) for w in s.split()}</code>.")])

P("s-palindrome", G, "Palindrome string (ignoring case and punctuation)", "E",
  "Check if a string is a palindrome considering only letters and digits, ignoring case.",
  io=[("Input", "'A man, a plan, a canal: Panama'"), ("Output", "True")],
  sols=[S("pythonic", "Clean, then compare with the reverse", '''
def is_pal(s):
    t = [c.lower() for c in s if c.isalnum()]
    return t == t[::-1]
print(is_pal("A man, a plan, a canal: Panama"), is_pal("race a car"), is_pal(""))
''', "O(n)", "O(n)"),
  S("optimal", "Two pointers, no extra string", '''
def is_pal(s):
    i, j = 0, len(s) - 1
    while i < j:
        if not s[i].isalnum(): i += 1; continue
        if not s[j].isalnum(): j -= 1; continue
        if s[i].lower() != s[j].lower():
            return False
        i += 1; j -= 1
    return True
print(is_pal("A man, a plan, a canal: Panama"), is_pal("race a car"))
''', "O(n)", "O(1)")],
  fu=[("Can it become a palindrome by deleting at most one character?", "Two pointers; at the first mismatch, check whether s[i+1:j+1] or s[i:j] is a palindrome. O(n)."),
      ("Can the letters be rearranged into a palindrome?", "At most one character may have an odd count: <code>sum(v % 2 for v in Counter(s).values()) &lt;= 1</code>.")])

P("s-char-freq", G, "Character frequency", "E",
  "Count how many times each character appears, in first-seen order.",
  io=[("Input", "'mississippi'"), ("Output", "{'m': 1, 'i': 4, 's': 4, 'p': 2}")],
  sols=[S("brute", "count() for every character", '''
s = "mississippi"
print({c: s.count(c) for c in s})        # O(n²): count scans the whole string each time
''', "O(n²)", "O(k)"),
  S("optimal", "One pass with a dict", '''
def freq(s):
    d = {}
    for c in s:
        d[c] = d.get(c, 0) + 1
    return d
print(freq("mississippi"))
''', "O(n)", "O(k)", why="k = number of distinct characters."),
  S("pythonic", "collections.Counter", '''
from collections import Counter
c = Counter("mississippi")
print(dict(c), c.most_common(2))
''', "O(n)", "O(k)")],
  say_="“A dict with get(c, 0) + 1 in one pass is O(n). In real code I'd use Counter, which does the same and adds most_common. I avoid s.count inside a loop because that's quadratic.”")

P("s-first-unique", G, "First non-repeating character", "E",
  "Return the first character that appears exactly once, or <code>None</code>.",
  io=[("Input", "'swiss', 'aabb'"), ("Output", "'w', None")],
  sols=[S("brute", "count() for each position", '''
def first_unique(s):
    for c in s:
        if s.count(c) == 1:
            return c
    return None
print(first_unique("swiss"), first_unique("aabb"))
''', "O(n²)", "O(1)"),
  S("optimal", "Count first, then scan in order", '''
from collections import Counter
def first_unique(s):
    counts = Counter(s)
    return next((c for c in s if counts[c] == 1), None)
print(first_unique("swiss"), first_unique("aabb"), first_unique("Data Engineer"))
''', "O(n)", "O(k)")],
  fu=[("And the first repeating character?", "One pass with a set: return the first character already in the set. <code>seen = set(); for c in s: if c in seen: return c; seen.add(c)</code>."),
      ("Characters arrive as an endless stream?", "Keep counts plus an insertion-ordered dict (or a deque) of candidates; drop a candidate when its count passes 1.")])

P("s-anagram", G, "Check two strings are anagrams", "E",
  "Two strings are anagrams if they contain the same characters with the same counts. Ignore case and spaces.",
  io=[("Input", "'Listen', 'Silent'"), ("Output", "True")],
  sols=[S("better", "Sort both", '''
def is_anagram(a, b):
    norm = lambda s: sorted(s.replace(" ", "").lower())
    return norm(a) == norm(b)
print(is_anagram("Listen", "Silent"), is_anagram("Dormitory", "dirty room"), is_anagram("ab", "aab"))
''', "O(n log n)", "O(n)"),
  S("optimal", "Count characters", '''
from collections import Counter
def is_anagram(a, b):
    clean = lambda s: s.replace(" ", "").lower()
    a, b = clean(a), clean(b)
    return len(a) == len(b) and Counter(a) == Counter(b)
print(is_anagram("Listen", "Silent"), is_anagram("ab", "aab"))
''', "O(n)", "O(k)")],
  fu=[("Group a list of words into anagram groups?", "See <a href='#d-group-anagrams'>Group anagrams</a>: key each word by its sorted letters in a defaultdict(list).")])

P("s-reverse-words", G, "Reverse the words in a sentence", "E",
  "Reverse the order of words, and separately reverse each word in place. Collapse extra spaces.",
  io=[("Input", "'  data   engineers love python '"), ("Output", "'python love engineers data' | 'atad sreenigne evol nohtyp'")],
  sols=[S("pythonic", "split, reverse, join", '''
s = "  data   engineers love python "
print(repr(" ".join(s.split()[::-1])))
print(repr(" ".join(w[::-1] for w in s.split())))
''', "O(n)", "O(n)"),
  S("brute", "Without split(): scan characters", '''
def words(s):
    out, cur = [], []
    for ch in s:
        if ch == " ":
            if cur: out.append("".join(cur)); cur = []
        else:
            cur.append(ch)
    if cur: out.append("".join(cur))
    return out
w = words("  data   engineers love python ")
print(" ".join(w[i] for i in range(len(w) - 1, -1, -1)))
''', "O(n)", "O(n)")])

P("s-compress", G, "String compression (run-length encoding)", "M",
  "Compress consecutive repeats: <code>aaabbc → a3b2c1</code>. Return the original if the result isn't shorter. Then write the decoder.",
  io=[("Input", "'aaabbcccca'"), ("Output", "'a3b2c4a1'")],
  trap="Forgetting to add the last run after the loop ends.",
  sols=[S("optimal", "One pass with a counter", '''
def compress(s):
    if not s: return s
    out, count = [], 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            out.append(f"{s[i - 1]}{count}")
            count = 1
    out.append(f"{s[-1]}{count}")            # the last run
    res = "".join(out)
    return res if len(res) < len(s) else s
print(compress("aaabbcccca"), compress("abc"), compress(""))
''', "O(n)", "O(n)"),
  S("pythonic", "itertools.groupby, and decode with a regex", '''
from itertools import groupby
import re
enc = "".join(f"{k}{len(list(g))}" for k, g in groupby("aaabbcccca"))
print(enc)
dec = "".join(ch * int(n) for ch, n in re.findall(r"(\\D)(\\d+)", "a3b2c12"))
print(dec, len(dec))
''', "O(n)", "O(n)")])

P("s-dup-chars", G, "Find duplicate characters", "E",
  "Return the characters that appear more than once, in first-seen order, with their counts.",
  io=[("Input", "'programming'"), ("Output", "{'r': 2, 'g': 2, 'm': 2}")],
  sols=[S("brute", "Nested loops", '''
s = "programming"
dups = []
for i in range(len(s)):
    for j in range(i + 1, len(s)):
        if s[i] == s[j] and s[i] not in dups:
            dups.append(s[i])
print(dups)
''', "O(n²)", "O(k)"),
  S("optimal", "Counter", '''
from collections import Counter
c = Counter("programming")
print({ch: n for ch, n in c.items() if n > 1})
''', "O(n)", "O(k)")])

P("s-capitalize", G, "Capitalise each word, title case, swap case", "E",
  "Capitalise the first letter of every word without changing the rest. Show why <code>str.title()</code> can be wrong.",
  io=[("Input", "\"o'neil works at aws-glue\""), ("Output", "\"O'neil Works At Aws-glue\"")],
  sols=[S("pythonic", "split on spaces, capitalise first char", '''
s = "o'neil works at aws-glue"
print(s.title())                                      # capitalises after ' and -
print(" ".join(w[:1].upper() + w[1:] for w in s.split(" ")))
import string
print(string.capwords(s))
print("PyThOn".swapcase(), "".join(c.lower() if c.isupper() else c.upper() for c in "PyThOn"))
''', "O(n)", "O(n)")],
  say_="“title() treats any non-letter as a word boundary, so o'neil becomes O'Neil and aws-glue becomes Aws-Glue. If the requirement is ‘first letter of each space-separated word’, I uppercase w[:1] and keep w[1:], which also handles empty words safely.”")

P("s-remove-dups", G, "Remove duplicate characters, keep order", "E",
  "Remove repeated characters keeping the first occurrence.",
  io=[("Input", "'bananas'"), ("Output", "'bans'")],
  sols=[S("brute", "Check the result string", '''
def dedupe(s):
    out = ""
    for c in s:
        if c not in out:          # O(n) scan each time
            out += c
    return out
print(dedupe("bananas"))
''', "O(n²)", "O(n)"),
  S("optimal", "Seen set, or dict.fromkeys", '''
def dedupe(s):
    seen, out = set(), []
    for c in s:
        if c not in seen:
            seen.add(c); out.append(c)
    return "".join(out)
print(dedupe("bananas"), "".join(dict.fromkeys("bananas")))
print("".join(sorted(set("bananas"))), "(sorted, loses original order)")
''', "O(n)", "O(k)")])

P("s-count-words", G, "Count words, longest word, most frequent word", "E",
  "For a paragraph, return the number of words, the longest word, and the most frequent word (case-insensitive, ignore punctuation).",
  io=[("Input", "'The job ran. The job failed; the retry worked!'"), ("Output", "9 words, longest 'failed', most common 'the' (3)")],
  sols=[S("pythonic", "Normalise with a regex, then Counter", '''
import re
from collections import Counter
text = "The job ran. The job failed; the retry worked!"
words = re.findall(r"[a-z']+", text.lower())
print(len(words), max(words, key=len), Counter(words).most_common(1))
print(sorted(set(words), key=lambda w: (-len(w), w))[:3])   # longest first, ties alphabetical
''', "O(n)", "O(n)")],
  fu=[("max(words, key=len) with ties?", "It returns the first longest word. If you need all of them: <code>m = max(map(len, words)); [w for w in words if len(w) == m]</code>.")])

P("s-rotation", G, "Is one string a rotation of another?", "E",
  "Check if <code>b</code> can be obtained by rotating <code>a</code> (moving characters from the front to the back).",
  io=[("Input", "'waterbottle', 'erbottlewat'"), ("Output", "True")],
  sols=[S("brute", "Try every rotation", '''
def is_rot(a, b):
    if len(a) != len(b): return False
    return any(a[i:] + a[:i] == b for i in range(len(a) or 1))
print(is_rot("waterbottle", "erbottlewat"), is_rot("abc", "acb"))
''', "O(n²)", "O(n)"),
  S("optimal", "b must be inside a + a", '''
def is_rot(a, b):
    return len(a) == len(b) and b in a + a
print(is_rot("waterbottle", "erbottlewat"), is_rot("abc", "acb"), is_rot("", ""))
''', "O(n) average", "O(n)")])

P("s-pangram", G, "Pangram and missing letters", "E",
  "Check whether a sentence contains every letter a–z, and list the missing letters.",
  io=[("Input", "'The quick brown fox jumps over the lazy dog'"), ("Output", "True, []")],
  sols=[S("pythonic", "Set difference", '''
import string
def missing(s):
    return sorted(set(string.ascii_lowercase) - set(s.lower()))
s = "The quick brown fox jumps over the lazy dog"
print(not missing(s), missing(s), missing("hello world"))
''', "O(n)", "O(1)")])

P("s-remove-special", G, "Remove special characters, keep letters, digits and spaces", "E",
  "Clean a string so it contains only letters, digits and single spaces. A common data-cleaning task.",
  io=[("Input", "'  Hello!!  World #2026 @AWS  '"), ("Output", "'Hello World 2026 AWS'")],
  sols=[S("brute", "Loop with isalnum", '''
s = "  Hello!!  World #2026 @AWS  "
kept = "".join(c for c in s if c.isalnum() or c == " ")
print(repr(" ".join(kept.split())))
''', "O(n)", "O(n)"),
  S("pythonic", "Regex and str.translate", '''
import re, string
s = "  Hello!!  World #2026 @AWS  "
print(repr(re.sub(r"\\s+", " ", re.sub(r"[^A-Za-z0-9\\s]", "", s)).strip()))
print(repr(" ".join(s.translate(str.maketrans("", "", string.punctuation)).split())))
''', "O(n)", "O(n)")])

P("s-camel-snake", G, "camelCase ↔ snake_case column names", "M",
  "Convert API field names like <code>orderID</code>, <code>customerFirstName</code> and <code>HTTPStatusCode</code> to snake_case for a warehouse table, and back.",
  io=[("Input", "['customerFirstName', 'orderID', 'HTTPStatusCode', 'already_snake']"), ("Output", "['customer_first_name', 'order_id', 'http_status_code', 'already_snake']")],
  sols=[S("brute", "Character loop (handles the simple case)", '''
def to_snake_simple(name):
    out = []
    for i, c in enumerate(name):
        if c.isupper() and i > 0:
            out.append("_")
        out.append(c.lower())
    return "".join(out)
print([to_snake_simple(n) for n in ["customerFirstName", "orderID"]])   # orderID breaks
''', "O(n)", "O(n)"),
  S("optimal", "Two regex passes that respect acronyms", '''
import re
def to_snake(name):
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\\1_\\2", name)        # aB c -> a_Bc
    s = re.sub(r"([a-z0-9])([A-Z])", r"\\1_\\2", s)          # aB -> a_B
    return s.lower()
def to_camel(name):
    first, *rest = name.split("_")
    return first + "".join(w.title() for w in rest)
names = ["customerFirstName", "orderID", "HTTPStatusCode", "already_snake"]
print([to_snake(n) for n in names])
print([to_camel(to_snake(n)) for n in names])
''', "O(n)", "O(n)")],
  say_="“The naive loop puts an underscore before every capital, so orderID becomes order_i_d. Two regex passes treat a run of capitals as one word: first split before a capital that starts a lowercase word, then between a lowercase letter or digit and a capital.”")

P("s-mask", G, "Mask PII: email and phone", "E",
  "Mask an email to keep the first character and the domain, and a phone number to show only the last 4 digits.",
  io=[("Input", "'sai.kumar@example.com', '+91 98765-43210'"), ("Output", "'s********@example.com', '********3210'")],
  sols=[S("pythonic", "partition and a digit filter", '''
def mask_email(e):
    user, at, domain = e.partition("@")
    if not at: raise ValueError("not an email")
    return user[:1] + "*" * (len(user) - 1) + "@" + domain
def mask_phone(p):
    digits = [c for c in p if c.isdigit()]
    return "*" * (len(digits) - 4) + "".join(digits[-4:])
print(mask_email("sai.kumar@example.com"), mask_phone("+91 98765-43210"))
''', "O(n)", "O(n)")],
  fu=[("Hash instead of mask, so joins still work?", "Use a keyed hash: <code>hmac.new(secret, value.encode(), 'sha256').hexdigest()</code>. A plain unsalted hash of an email or phone can be reversed by brute force.")])

P("s-valid-parentheses", G, "Valid brackets", "M",
  "Check that brackets <code>()[]{}</code> are balanced and properly nested. Asked even in non-DSA rounds (for example, validating SQL or JSON snippets).",
  io=[("Input", "'{[()]}', '([)]', '(('"), ("Output", "True, False, False")],
  sols=[S("brute", "Counting only (wrong for nesting)", '''
def naive(s):
    return s.count("(") == s.count(")") and s.count("[") == s.count("]")
print(naive("([)]"))     # True, but it's invalid
''', "O(n)", "O(1)", why="Counts can match while the order is wrong; this is why a stack is needed."),
  S("optimal", "A list used as a stack", '''
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)
        elif c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False
    return not stack
print([is_valid(x) for x in ["{[()]}", "([)]", "((", "f(a[1]) + {x}", ""]])
''', "O(n)", "O(n)")])

P("s-longest-unique-substring", G, "Longest substring without repeating characters", "M",
  "Return the length (and the substring) of the longest run with all-distinct characters. A sliding-window classic that also appears in Python rounds.",
  io=[("Input", "'abcabcbb', 'pwwkew'"), ("Output", "3 'abc', 3 'wke'")],
  sols=[S("brute", "Check every substring", '''
def longest(s):
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            sub = s[i:j]
            if len(set(sub)) == len(sub) and len(sub) > len(best):
                best = sub
    return len(best), best
print(longest("abcabcbb"), longest("pwwkew"))
''', "O(n³)", "O(n)"),
  S("optimal", "Sliding window with last-seen positions", '''
def longest(s):
    last, start, best = {}, 0, (0, 0)
    for i, c in enumerate(s):
        if c in last and last[c] >= start:
            start = last[c] + 1            # jump past the previous copy
        last[c] = i
        if i - start + 1 > best[1] - best[0]:
            best = (start, i + 1)
    return best[1] - best[0], s[best[0]:best[1]]
print(longest("abcabcbb"), longest("pwwkew"), longest(""), longest("bbbb"))
''', "O(n)", "O(k)")],
  say_="“I keep a window [start, i] with no repeats and a dict of each character's last index. When I see a character already inside the window, I move start just past its last position. Each index enters and leaves the window once, so it's O(n).”")

P("s-common-prefix", G, "Longest common prefix", "E",
  "Find the longest common prefix of a list of strings, for example S3 keys.",
  io=[("Input", "['raw/orders/2026/12/01', 'raw/orders/2026/11/30', 'raw/orders/2025/01/01']"), ("Output", "'raw/orders/202'")],
  sols=[S("brute", "Shrink the first string", '''
def lcp(strs):
    if not strs: return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
    return prefix
print(lcp(["raw/orders/2026/12/01", "raw/orders/2026/11/30", "raw/orders/2025/01/01"]))
''', "O(n·m)", "O(m)"),
  S("pythonic", "zip(*strs) or min/max", '''
import os
def lcp(strs):
    out = []
    for chars in zip(*strs):
        if len(set(chars)) != 1: break
        out.append(chars[0])
    return "".join(out)
keys = ["raw/orders/2026/12/01", "raw/orders/2026/11/30", "raw/orders/2025/01/01"]
lo, hi = min(keys), max(keys)            # only the extremes can differ earliest
print(lcp(keys), os.path.commonprefix([lo, hi]))
''', "O(n·m)", "O(1) extra")])

P("s-count-substring", G, "Count occurrences of a substring (with overlaps)", "E",
  "Count how many times <code>'ana'</code> appears in <code>'banana'</code>, counting overlaps.",
  io=[("Input", "'banana', 'ana'"), ("Output", "count() gives 1, with overlaps 2")],
  sols=[S("pythonic", "count() vs a sliding check", '''
s, sub = "banana", "ana"
print(s.count(sub))                                         # non-overlapping
print(sum(1 for i in range(len(s) - len(sub) + 1) if s[i:i + len(sub)] == sub))
import re
print(len(re.findall(f"(?={re.escape(sub)})", s)))          # lookahead counts overlaps
''', "O(n·m)", "O(1)")])

P("s-upper-lower-digits", G, "Count uppercase, lowercase, digits and spaces", "E",
  "Classify every character of a string.",
  io=[("Input", "'Glue 5.1 Runs Python 3.11'"), ("Output", "{'upper': 3, 'lower': 11, 'digit': 5, 'space': 4, 'other': 2}")],
  sols=[S("pythonic", "One pass with a dict", '''
def classify(s):
    out = {"upper": 0, "lower": 0, "digit": 0, "space": 0, "other": 0}
    for c in s:
        key = ("upper" if c.isupper() else "lower" if c.islower() else
               "digit" if c.isdigit() else "space" if c.isspace() else "other")
        out[key] += 1
    return out
print(classify("Glue 5.1 Runs Python 3.11"))
''', "O(n)", "O(1)")])

P("s-isomorphic", G, "Isomorphic strings / word pattern", "M",
  "Check whether the characters of <code>a</code> can be replaced to get <code>b</code> with a one-to-one mapping (<code>egg → add</code> yes, <code>foo → bar</code> no). Same idea: does <code>'abba'</code> match <code>'dog cat cat dog'</code>?",
  io=[("Input", "('egg','add'), ('foo','bar'), ('abba','dog cat cat dog')"), ("Output", "True, False, True")],
  sols=[S("optimal", "Two dicts, or compare the shapes", '''
def iso(a, b):
    if len(a) != len(b): return False
    f, r = {}, {}
    for x, y in zip(a, b):
        if f.setdefault(x, y) != y or r.setdefault(y, x) != x:
            return False
    return True
def shape(seq):                       # 'egg' -> [0, 1, 1]
    first = {}
    return [first.setdefault(x, len(first)) for x in seq]
print(iso("egg", "add"), iso("foo", "bar"), shape("abba") == shape("dog cat cat dog".split()))
''', "O(n)", "O(k)")])
