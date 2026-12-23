"""Runs the practice snippets. Needs moto, pyyaml and a Docker engine with an image tagged python:3.13-slim."""
import sys, os, json, yaml, subprocess, tempfile, pathlib, signal, time, io, re, datetime as dt
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import practice; C = practice.C
os.environ.update(AWS_ACCESS_KEY_ID="x", AWS_SECRET_ACCESS_KEY="x", AWS_DEFAULT_REGION="us-east-1")
def ns(k): g = {"__name__": "t"}; exec(C[k], g); return g
def ok(n, c): print(("PASS " if c else "FAIL "), n)
import boto3; from moto import mock_aws
for k in C:
    if k.startswith("js_"): json.loads(C[k])
ok("json", 1); y = yaml.safe_load(C["yml_stack"]); ok("yaml", y["services"]["etl"]["depends_on"]["db"]["condition"] == "service_healthy")
W = ns("py_term")["Worker"](); seen = []
def proc(i):
    seen.append(i)
    if i == 2: os.kill(os.getpid(), signal.SIGTERM)
cp = []; ok("sigterm", W.run(range(10), proc, cp.append) == 3 and cp == [3])
m = ns("py_exit")["main"]; import logging; logging.disable(50)
ok("exit", m(lambda: None) == 0 and m(lambda: 1/0) == 1)
f = ns("py_array")["my_files"]; L = [f"f{i}" for i in range(11)]
parts = [f(L, {"AWS_BATCH_JOB_ARRAY_INDEX": str(i), "AWS_BATCH_JOB_ARRAY_SIZE": "4"}) for i in range(4)]
ok("array", sorted(sum(parts, [])) == sorted(L) and f(L, {}) == L)
now = dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)
im = [{"imageDigest": f"d{i}", "imagePushedAt": now - dt.timedelta(days=5*i), "imageTags": ["prod"] if i == 12 else []} for i in range(15)]
ok("old_images", ns("py_old")["old_images"](im, now=now) == ["d10", "d11", "d13", "d14"])
with mock_aws():
    s3 = boto3.client("s3"); s3.create_bucket(Bucket="bkt"); s3.put_object(Bucket="bkt", Key="k", Body="id,amount\n1,2.5\n2,4\n")
    ok("stream", ns("py_stream")["total_amount"]("bkt", "k") == 6.5)
    sqs = boto3.client("sqs"); q = sqs.create_queue(QueueName="q", Attributes={"VisibilityTimeout": "0"})["QueueUrl"]
    for i in (1, 2): sqs.send_message(QueueUrl=q, MessageBody=json.dumps({"entity": "o", "dt": "2026-12-01", "id": i}))
    def fetch(j):
        if j["id"] == 2: raise ValueError("429")
        return j
    n = ns("py_sqs")["poll_once"](sqs, s3, q, "bkt", fetch); left = sqs.receive_message(QueueUrl=q)["Messages"]
    ok("sqs", n == 1 and len(left) == 1 and json.loads(left[0]["Body"])["id"] == 2)
class Ecs:
    def __init__(s, code=0, fail=[]): s.c, s.f = code, fail
    def run_task(s, **k): return {"failures": s.f, "tasks": [] if s.f else [{"taskArn": "arn"}]}
    def get_waiter(s, n): assert n in boto3.client("ecs").waiter_names; return type("W", (), {"wait": lambda *a, **k: None})()
    def describe_tasks(s, **k): return {"tasks": [{"stoppedReason": "r", "containers": [{"name": "etl"} | ({} if s.c is None else {"exitCode": s.c})]}]}
r = ns("py_run")["run_and_wait"]
def raises(e):
    try: r("c", "t", [], [], [], ecs=e)
    except RuntimeError: return True
ok("run_task", r("c", "t", [], [], [], ecs=Ecs()) == "arn" and raises(Ecs(1)) and raises(Ecs(None)) and raises(Ecs(0, [{"reason": "x"}])))

# ---- Docker ----
def sh(c, **k): p = subprocess.run(c, shell=True, capture_output=True, text=True, **k); return p.returncode, (p.stdout + p.stderr).strip()
def build(df, tag, files={}, args=""):
    d = tempfile.mkdtemp()
    for n, t in {"Dockerfile": df.strip() + "\n", **files}.items(): pathlib.Path(d, n).write_text(t)
    return sh(f"docker build --network none --progress=plain {args} -t {tag} {d}")
job = "import sys,os;print('ARGS',sys.argv[1:],'uid',os.getuid())"
F = {"job.py": job, "requirements.txt": ""}
c, o = build(C["df_first"], "t1", F); ok("df_first", c == 0 and "ARGS []" in sh("docker run --rm t1")[1])
c, o = build(C["df_first"], "t1", {**F, "job.py": job + "\n#x"}); ok("df_first cache", re.search(r"RUN pip install.*\n#\d+ CACHED", o) is not None)
build(C["df_args"], "t2", F); ok("df_args", "['--env', 'dev']" in sh("docker run --rm t2")[1] and "['--env', 'prod']" in sh("docker run --rm t2 --env prod")[1])
c, o = build(C["df_nonroot"], "t3", F); ok("df_nonroot", "uid 1000" in sh("docker run --rm t3")[1]);
c, o = build(C["df_multi"], "t4", F); ok("df_multi", c == 0 and "uid 1000" in sh("docker run --rm t4")[1])
os.environ["PIP_TOKEN"] = "s3cr3t-tok"
sec = C["df_secret"].replace("# syntax=docker/dockerfile:1\n", "")   # that line pulls a frontend image from Docker Hub
c, o = build(sec, "t5", F, "--secret id=pip_token,env=PIP_TOKEN"); ok("df_secret", c == 0 and "s3cr3t" not in sh("docker history --no-trunc t5")[1])
E = "FROM python:3.13-slim\nCOPY entrypoint.sh job.py /\nWORKDIR /\nENTRYPOINT [\"sh\",\"/entrypoint.sh\"]"
jb = "import signal,sys,time\nsignal.signal(15,lambda *a:(print('bye',flush=True),sys.exit(0)))\nprint(sys.argv[1:],flush=True)\ntime.sleep(60)"
build(E, "t6", {"entrypoint.sh": C["entry_sh"].lstrip(), "job.py": jb}); c, o = sh("docker run --rm t6"); ok("entry needs RUN_DATE", c != 0 and "RUN_DATE is required" in o)
sh("docker rm -f e6; docker run -d --name e6 -e RUN_DATE=2026-12-01 t6 --x 'a b'"); time.sleep(2); t = time.time(); sh("docker stop e6"); ok("entry signal", time.time()-t < 5 and "bye" in sh("docker logs e6")[1] and "['--x', 'a b']" in sh("docker logs e6")[1])
# predictions
I = "python:3.13-slim"
build(f'FROM {I}\nENTRYPOINT ["echo","A"]\nCMD ["B"]', "p1"); ok("p1 A C", sh("docker run --rm p1 C")[1] == "A C")
build(f'FROM {I}\nCMD ["echo","$HOME"]', "p2"); ok("p2 $HOME", sh("docker run --rm p2")[1] == "$HOME")
ok("p3 exit 3", sh(f'docker run --rm {I} sh -c "exit 3"')[0] == 3); ok("p4 127", sh(f"docker run --rm {I} nosuchcommand")[0] == 127)
sh("docker rm -f job1"); sh(f'docker run --name job1 {I} sh -c "echo hi > /tmp/x"'); ok("p5 no file", "No such file" in sh(f"docker run --rm {I} cat /tmp/x")[1])
build(f"FROM {I}\nRUN echo one > /f\nRUN rm /f", "p6"); d = tempfile.mkdtemp(); sh(f"docker save p6 -o {d}/i.tar && cd {d} && tar xf i.tar"); found = 0
for b in pathlib.Path(d, "blobs/sha256").iterdir():
    if b.stat().st_size < 5000 and "f" in sh(f"tar tf {b}")[1].split(): found = 1
ok("p6 still in layer", found)
for init, lo, hi, code in (("", 9, 14, "137"), ("--init", 0, 5, "143")):
    sh("docker rm -f web"); sh(f'docker run -d {init} --name web {I} python -c "import time; time.sleep(600)"'); time.sleep(1.5); t = time.time(); sh("docker stop web"); el = time.time()-t
    ec = sh("docker inspect -f '{{.State.ExitCode}}' web")[1]; ok(f"p7 {init or 'plain'} {el:.1f}s exit {ec}", lo <= el <= hi and ec == code)
c, o = build(f'ARG VERSION=1\nFROM {I}\nRUN echo "v=$VERSION"', "p8", args="--no-cache"); ok("p8 empty ARG", re.search(r"^#\d+ [\d.]+ v=$", o, re.M) is not None)
os.environ.pop("COLOR", None); ok("p9", sh(f"docker run --rm -e COLOR=red {I} sh -c 'echo $COLOR'")[1] == "red" and sh(f'docker run --rm -e COLOR=red {I} sh -c "echo $COLOR"')[1] == "")
c, _ = sh(f"docker run --name oom --memory 64m --memory-swap 64m {I} python -c \"x=[0]*10**9\""); ok(f"oom exit {c} {sh('docker inspect -f {{.State.OOMKilled}} oom')[1]}", c == 137); sh("docker rm -f oom")
