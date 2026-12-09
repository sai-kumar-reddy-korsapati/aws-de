from lib import *

G = "Start here"

L("start", G, "Welcome &amp; how to use this book", f"""
<p class="lede">The plain-Python interview book for data engineers with 5–8 years of experience. No DSA grind here: this is the <b>Python theory round</b> (decorators, generators, mutability, GIL, scope, OOP, datetime, DB connectivity…) and the <b>Python coding round</b> (strings, lists, tuples, sets, dicts, comprehensions, dates, files and data-engineering style problems).</p>
<h2>What's inside</h2>
{table([["Part", "What you get"],
["Start here", "How to answer theory questions, how to run a coding round (brute force → optimal), and a 30-day plan with ticks that are saved in this browser."],
["Core Python (33 lessons)", "Every topic that gets asked, from data types to decorators, generators, context managers, OOP, memory, datetime, files, regex, JDBC/DB-API, concurrency, the standard library and boto3. Each lesson has real output, traps and a model interview answer."],
["Coding rounds (8 groups)", "Numbers, strings, lists and tuples, sets and dicts, functions/decorators/generators, dates, files and data-engineering problems, OOP. Each problem shows the brute-force answer first, then the optimal or Pythonic one, with time and space cost."],
["Revise", "Predict-the-output puzzles, a rapid-fire question bank, a one-page cheat sheet, timed mock rounds and a practice pad."]])}
<h2>Run any example in your browser</h2>
<p>Every example that ran when the book was built has a <b>▶ Run</b> button (except the few that need boto3 or pandas, which the browser runtime doesn't include). The first click loads Python into the page (about 10 MB, once), then code runs instantly, even offline after that. You can <b>edit the code in the box</b> before running it, so change inputs and try your own version. Boxes on the same page share earlier definitions, like a notebook.</p>
{note("dots", "Every output is real", "<p>Each example was executed with <b>Python 3.13</b> when this book was built, and the output printed under it is exactly what Python printed. The in-browser runner (Pyodide) also uses Python 3.13; memory sizes and timings can differ slightly in the browser. AWS Glue 5.x runs Python 3.11 (Glue 6.0 moves to 3.13) and Lambda offers runtimes up to Python 3.14; where a feature needs a newer version, it is labelled.</p>")}
<h2>How to practise</h2>
<ul><li>For theory: read the lesson, then cover the screen and say the <b>“Say it in the interview”</b> answer out loud in under a minute.</li>
<li>For coding: read the problem, close the solution, write your own in the <a href="#pad">Practice pad</a>, then compare. Give yourself 5 minutes for Easy, 10–12 for Medium and 15–20 for Hard.</li>
<li>Always write the brute force first if the optimal one is not obvious. A working simple answer beats a broken clever one.</li>
<li>Mark lessons complete and problems solved at the bottom of each page; the top bar shows your progress.</li>
<li>Use the filter box on the left to search, like <code>yield</code>, <code>vowel</code>, <code>strptime</code> or <code>defaultdict</code>.</li></ul>
<p data-solved-count></p>
""")

L("how-to-answer", G, "How to answer theory and coding questions", f"""
<p class="lede">With six years of experience, interviewers expect more than definitions. They want a crisp definition, a tiny example, where you used it, and the trade-off.</p>
<h2>Theory answers: the 4-step formula</h2>
{table([["Step", "What you say", "Example (decorator)"],
["1. Define in one line", "What it is, in plain words.", "“A decorator is a function that takes a function and returns a new function that adds behaviour around it.”"],
["2. Show it tiny", "Two or three lines of code or an analogy.", "“@timer above a def is just <code>f = timer(f)</code>.”"],
["3. Real use", "Where you used it at work.", "“In our Glue jobs I used a retry decorator around S3 and API calls with exponential backoff.”"],
["4. Trade-off or gotcha", "One thing that shows depth.", "“Always use functools.wraps, otherwise the name and docstring of the original function are lost, which breaks logging and debugging.”"]])}
{note("iv", "Keep it short", "<p>Aim for 30–60 seconds. Stop after step 4 and let the interviewer ask more. Long answers hide the key point.</p>")}
<h2>Coding round: the 6 steps</h2>
<ol class="steps">
<li><b>Restate and clarify.</b> Inputs, outputs, case sensitivity, spaces, empty input, duplicates, order to keep, size of data.</li>
<li><b>Give one example by hand.</b> Write the expected output for a small input. It catches misunderstandings early.</li>
<li><b>Say the brute force.</b> “The simple way is two loops, that's O(n²).” Code it if the optimal is not clear yet.</li>
<li><b>Optimise.</b> Name the tool: a set for lookups, a dict for counting, sorting, two pointers, a generator for memory.</li>
<li><b>Test out loud.</b> Run your example plus edge cases: empty, one element, all same, negative numbers, mixed case.</li>
<li><b>State complexity.</b> Time and space, and what happens at 100 million rows (stream it, chunk it, or push it to Spark/SQL).</li></ol>
<h2>What they are really checking</h2>
{table([["Signal", "How you show it"],
["You know Python, not just programming", "Use <code>enumerate</code>, <code>zip</code>, comprehensions, <code>collections.Counter</code>, unpacking, f-strings."],
["You can also do it without shortcuts", "When asked “without built-ins”, write the loop version calmly. Many rounds ask both."],
["You think about data size", "Mention generators, chunking and O(1) lookups. Say how it would run on a large file."],
["Clean code", "Clear names, a small function with a docstring, no globals, early returns."],
["Correctness", "Handle edge cases, test, and do not mutate the caller's input unless asked."]])}
{say("“Let me first write the straightforward version so we have a correct answer, then I'll improve it. The brute force compares every pair, which is O(n²). Using a set I can check membership in O(1), so the whole thing becomes O(n) time and O(n) space.”")}
<h2>When you are stuck</h2>
<ul><li>Say what you know: “I need to remember what I've already seen, so I'll keep a set.”</li>
<li>Solve a smaller case by hand and look at what you did.</li>
<li>Ask: “Can I assume the input fits in memory?” or “Is the list sorted?” Interviewers often give hints when you ask good questions.</li></ul>
""")

PLAN = [
 ("Week 1 — Foundations and data structures", None),
 ("Day 1", "<a href='#t-basics'>Python basics</a>, <a href='#t-types'>data types and mutability</a>. Solve: <a href='#n-swap'>swap</a>, <a href='#n-even-odd'>even/odd</a>, <a href='#n-fizzbuzz'>FizzBuzz</a>."),
 ("Day 2", "<a href='#t-operators'>Operators and the ternary operator</a>, <a href='#t-control'>control flow</a>. Solve: <a href='#n-reverse-num'>reverse a number</a>, <a href='#n-palindrome-num'>palindrome number</a>, <a href='#n-digits-sum'>sum of digits</a>, <a href='#n-armstrong'>Armstrong</a>."),
 ("Day 3", "<a href='#t-strings'>Strings</a>. Solve: <a href='#s-reverse'>reverse a string</a>, <a href='#s-vowels'>vowels and consonants</a>, <a href='#s-palindrome'>palindrome</a>, <a href='#s-char-freq'>character frequency</a>."),
 ("Day 4", "Strings practice: <a href='#s-first-unique'>first non-repeating</a>, <a href='#s-anagram'>anagram</a>, <a href='#s-reverse-words'>reverse words</a>, <a href='#s-compress'>compression</a>, <a href='#s-dup-chars'>duplicate characters</a>, <a href='#s-capitalize'>capitalise words</a>."),
 ("Day 5", "<a href='#t-lists'>Lists</a> and <a href='#t-tuples'>tuples</a>. Solve: <a href='#l-second-largest'>second largest</a>, <a href='#l-dedupe'>remove duplicates keeping order</a>, <a href='#l-find-dups'>find duplicates</a>, <a href='#l-missing'>missing number</a>."),
 ("Day 6", "<a href='#t-sets'>Sets</a>, <a href='#t-dicts'>dicts</a>, <a href='#t-compare-ds'>list vs tuple vs set vs dict</a>. Solve: <a href='#d-word-count'>word count</a>, <a href='#d-sort-by-value'>sort dict by value</a>, <a href='#d-invert'>invert a dict</a>."),
 ("Day 7", "Review + <a href='#r-output-1'>output puzzles 1</a>, <a href='#qb-basic'>question bank: basics</a>. Redo any problem you got wrong."),
 ("Week 2 — Functions, comprehensions, iterators, decorators", None),
 ("Day 8", "<a href='#t-comprehensions'>Comprehensions</a>. Solve: <a href='#l-flatten'>flatten a list</a>, <a href='#l-even-odd-split'>split even/odd</a>, <a href='#l-chunks'>chunk a list</a>, <a href='#d-from-lists'>dict from two lists</a>."),
 ("Day 9", "<a href='#t-functions'>Functions, *args, **kwargs</a>, <a href='#t-scope'>scope and closures</a>. Solve: <a href='#f-mutable-default'>mutable default bug</a>, <a href='#f-counter-closure'>counter with a closure</a>."),
 ("Day 10", "<a href='#t-lambda'>lambda, map, filter, reduce, sorted</a>. Solve: <a href='#l-sort-tuples'>sort tuples by second item</a>, <a href='#d-sort-records'>sort records by many keys</a>, <a href='#l-rotate'>rotate a list</a>."),
 ("Day 11", "<a href='#t-iterators'>Iterators</a>, <a href='#t-generators'>generators and yield</a>. Solve: <a href='#f-fib-gen'>Fibonacci generator</a>, <a href='#f-custom-range'>custom range iterator</a>, <a href='#f-batch-gen'>batching generator</a>."),
 ("Day 12", "<a href='#t-decorators'>Decorators</a>. Solve: <a href='#f-timer'>timer</a>, <a href='#f-retry'>retry with backoff</a>, <a href='#f-memo'>memoise</a>, <a href='#f-count-calls'>count calls</a>."),
 ("Day 13", "<a href='#t-context'>Context managers</a>, <a href='#t-exceptions'>exceptions</a>. Solve: <a href='#f-ctx-timer'>timer context manager</a>, <a href='#f-validate'>validate and raise custom errors</a>."),
 ("Day 14", "Review + <a href='#r-output-2'>output puzzles 2</a>, <a href='#qb-mid'>question bank: intermediate</a>. Do <a href='#mock-1'>mock round 1</a> timed."),
 ("Week 3 — OOP, memory, dates, files, DB", None),
 ("Day 15", "<a href='#t-oop'>OOP</a>, <a href='#t-dunder'>magic methods and dataclasses</a>. Solve: <a href='#o-bank'>bank account</a>, <a href='#o-singleton'>singleton</a>, <a href='#o-record'>dataclass record</a>."),
 ("Day 16", "<a href='#t-memory'>Memory, copy, is vs ==, GC</a>. Solve: <a href='#l-copy-bug'>shallow copy bug</a>, <a href='#d-merge'>merge dicts and add values</a>."),
 ("Day 17", "<a href='#t-datetime'>Datetime</a>. Solve: <a href='#dt-days-between'>days between</a>, <a href='#dt-age'>age</a>, <a href='#dt-range'>date range</a>, <a href='#dt-month-end'>month end</a>."),
 ("Day 18", "More dates: <a href='#dt-parse-formats'>parse many formats</a>, <a href='#dt-tz'>time zones</a>, <a href='#dt-business-days'>business days</a>, <a href='#dt-bucket'>hourly buckets</a>."),
 ("Day 19", "<a href='#t-files'>Files, CSV, JSON</a>, <a href='#t-regex'>regex</a>. Solve: <a href='#de-log-parse'>parse a log file</a>, <a href='#de-csv-agg'>CSV group-by without pandas</a>, <a href='#de-flatten-json'>flatten JSON</a>."),
 ("Day 20", "<a href='#t-db'>DB-API, JDBC and ODBC</a>. Solve: <a href='#de-db-load'>load rows to a DB safely</a>, <a href='#de-dedupe-latest'>latest record per key</a>."),
 ("Day 21", "Review + <a href='#r-output-3'>output puzzles 3</a>, <a href='#qb-adv'>question bank: advanced</a>. Do <a href='#mock-2'>mock round 2</a>."),
 ("Week 4 — Senior topics and interview simulation", None),
 ("Day 22", "<a href='#t-concurrency'>GIL, threads, processes, asyncio</a>. Solve: <a href='#de-parallel-io'>parallel downloads with a thread pool</a>."),
 ("Day 23", "<a href='#t-stdlib'>collections, itertools, functools, heapq</a>. Solve: <a href='#d-top-k'>top-k frequent</a>, <a href='#d-group-anagrams'>group anagrams</a>, <a href='#d-group-by'>group records by key</a>."),
 ("Day 24", "<a href='#t-modules'>Modules and packages</a>, <a href='#t-logging-testing'>logging, typing and pytest</a>, <a href='#t-boto3'>boto3 essentials</a>, <a href='#t-new'>what's new in 3.8–3.14</a>."),
 ("Day 25", "Data-engineering coding: <a href='#de-join'>join two datasets</a>, <a href='#de-schema-validate'>validate records</a>, <a href='#de-big-file'>process a big file in chunks</a>, <a href='#de-diff'>compare two snapshots</a>."),
 ("Day 26", "<a href='#t-pandas'>pandas essentials</a>. Redo the hardest five problems you marked."),
 ("Day 27", "<a href='#mock-3'>Mock round 3</a> timed, then <a href='#qb-scenario'>scenario questions</a>."),
 ("Day 28", "All <a href='#r-output-1'>output puzzles</a> again, fast. Aim for 90% right."),
 ("Day 29", "Read the <a href='#r-cheats'>cheat sheet</a>, say every “Say it” box out loud. Practise your project story with Python examples."),
 ("Day 30", "Light day: one mock, sleep well. Prepare questions to ask the interviewer."),
]
h = '<p class="lede">One to two hours a day. Each day mixes a theory lesson with coding problems on the same topic, then a weekly review. Tick a day when done; ticks stay in this browser.</p>\n<p data-plan-count></p>\n<div class="plan">'
n = 0
for k, v in PLAN:
    if v is None:
        h += f'</div><h2>{k}</h2><div class="plan">'
        continue
    n += 1
    cls = " wk" if n % 7 == 0 else ""
    h += f'<label class="day{cls}"><input type="checkbox" data-plan="d{n}"><b>{k}</b><p>{v}</p></label>'
h += "</div>\n"
h = h.replace('<div class="plan"></div>', "", 1)
h += note("dots", "If you have only 10 days", "<p>Days 1, 3, 5, 6, 8, 11, 12, 17, 19 and 27. Skip pandas and concurrency deep dives, but still read the “Say it” boxes for them.</p>")
L("plan30", G, "30-day plan", h)

L("pad", G, "Practice pad", """
<p class="lede">Write and run your own Python here. Your code is saved in this browser. Press <span class="kbd">Ctrl</span>+<span class="kbd">Enter</span> (or <span class="kbd">⌘</span>+<span class="kbd">Enter</span>) to run.</p>
<div class="pad"><textarea spellcheck="false" aria-label="Python code">def count_vowels(s: str) -> int:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in s if ch in vowels)

print(count_vowels("Data Engineer"))</textarea>
<div class="row"><button type="button" class="btn run-pad">▶ Run</button><button type="button" class="btn ghost clear-pad">Clear</button></div></div>
<p>Tips: <code>input()</code> does not work here, so put your test values in the code. The first run downloads Python (about 10 MB).</p>
""")
