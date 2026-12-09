"""Build the English page: run every data-run example, embed its real output, wrap in the shell."""
import re, io, sys, os, glob, importlib.util, contextlib, traceback, html, json

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
import lib

for f in sorted(glob.glob("content/c*.py")):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

body = "".join(lib.OUT)

# ---- run examples ----
SCRIPT = re.compile(r'<script type="text/x-python" data-label="([^"]*)"( data-run(?:="err")?)?>\n(.*?)\n</script>\n', re.S)
SECTION = re.compile(r'<section class="lesson" id="([^"]+)"')
WORK = "/tmp/pyint_work"; os.makedirs(WORK, exist_ok=True)

def run(src, ns, expect_err):
    buf = io.StringIO()
    cwd = os.getcwd(); os.chdir(WORK)
    err = None
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            exec(compile(html.unescape(src) if False else src, "<example>", "exec"), ns)
    except BaseException as e:
        err = e
    finally:
        os.chdir(cwd)
    text = buf.getvalue()
    if err is not None:
        if not expect_err:
            raise RuntimeError(f"Example failed: {err!r}\n---\n{src}\n---\n{text}")
        text += "Traceback (most recent call last):\n  ...\n" + "".join(traceback.format_exception_only(type(err), err))
    elif expect_err:
        raise RuntimeError("Expected an error but none:\n" + src)
    return text.rstrip("\n")

pieces, pos, ns, cur, nrun = [], 0, {}, None, 0
events = sorted([(m.start(), "sec", m) for m in SECTION.finditer(body)] + [(m.start(), "code", m) for m in SCRIPT.finditer(body)], key=lambda x: x[0])
for start, kind, m in events:
    if kind == "sec":
        cur = m.group(1); ns = {"__name__": "__main__"}
        continue
    pieces.append(body[pos:m.end()]); pos = m.end()
    if m.group(2):
        src = m.group(3)
        outp = run(src, ns, 'err' in m.group(2)); nrun += 1
        if outp.strip():
            puz = ' data-puz' if m.group(1).startswith('Puzzle') else ''
            pieces.append(f'<script type="text/x-output" data-label="Output (Python 3.13)"{puz}>\n{outp}\n</script>\n')
pieces.append(body[pos:])
body = "".join(pieces)
body, npz = re.subn(r'(<script type="text/x-output"[^>]*) data-puz>(.*?</script>\n)(.*?)<!--ANSWER-->', r'\3\1>\2', body, flags=re.S)
assert "<!--ANSWER-->" not in body and "data-puz" not in body, "unmatched puzzle answer"
# every internal link must point to a section
ids = set(SECTION.findall(body))
bad = sorted({h for h in re.findall(r'href=["\']#([\w-]+)["\']', body) if h not in ids})
assert not bad, f"broken links: {bad}"
assert "</script" not in "".join(p for p in pieces if p.startswith('<script type="text/x-output"') and p.count("</script>") > 1)

head = open("head_src.html").read()
head = head.replace("<title>PySpark Interview Book</title>", "<title>Python Interview Book</title>")
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Plain-Python theory and coding rounds for data engineers: every core topic with real output, 100+ coding problems from brute force to optimal, output puzzles, a question bank and a 30-day plan.">', head)
head = head.replace('<div class="brand">PySpark <b>Interview Book</b></div>', '<div class="brand">Python <b>Interview Book</b></div>')
head = head.replace("</style>\n\n<header", open("extra.css").read() + "</style>\n\n<header", 1)

tail = open("tail_src.html").read()
tail = tail.replace("pysparkbook-done", "pyintbook-done")
tail = tail.replace("box.className = 'ex' + (isOut ? ' out' : '');", "box.className = 'ex' + (isOut ? ' out' : ''); if (s.hasAttribute('data-run')) box.dataset.run = '1';")
assert "box.dataset.run" in tail
tail = tail.replace("'PySpark Interview Book' : target.dataset.title + ' · PySpark Book'", "'Python Interview Book' : target.dataset.title + ' · Python Book'")
tail = tail.replace("</script>\n\n<a href=\"../\"", open("extra.js").read() + "</script>\n\n<a href=\"../\"", 1)
assert "pyintbook-done" in tail and "Python Book" in tail

page = head + '<main id="main">\n' + body + tail + "\n</body></html>\n"
open("en.html", "w").write(page)
nsec = len(SECTION.findall(body)); nprob = body.count('data-kind="problem"')
print(f"sections {nsec}, problems {nprob}, examples run {nrun}, size {len(page)//1024} KB")
