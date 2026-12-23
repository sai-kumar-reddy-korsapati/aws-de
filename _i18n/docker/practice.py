from kit import *
BEFORE = "design1"      # insert the chapter before System design
CH = "Coding practice"
C = {}                  # named snippets, exercised by test_practice.py

# ---------------------------------------------------------------- Dockerfiles
C["df_first"] = '''
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY job.py .
CMD ["python", "job.py"]
'''
C["df_args"] = '''
FROM python:3.13-slim
WORKDIR /app
COPY job.py .
ENTRYPOINT ["python", "job.py"]
CMD ["--env", "dev"]
'''
C["df_nonroot"] = '''
FROM python:3.13-slim
RUN useradd --uid 1000 --create-home app
WORKDIR /app
COPY --chown=app:app job.py .
USER app
CMD ["python", "job.py"]
'''
C["df_multi"] = '''
FROM python:3.13-slim AS builder
WORKDIR /app
RUN python -m venv /app/.venv
COPY requirements.txt .
RUN /app/.venv/bin/pip install --no-cache-dir -r requirements.txt

FROM python:3.13-slim
WORKDIR /app
COPY --from=builder /app/.venv /app/.venv
COPY job.py .
ENV PATH="/app/.venv/bin:$PATH"
USER 1000
CMD ["python", "job.py"]
'''
C["df_secret"] = '''
# syntax=docker/dockerfile:1
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=secret,id=pip_token,env=PIP_TOKEN \\
    pip install --no-cache-dir -r requirements.txt \\
      --extra-index-url "https://aws:${PIP_TOKEN}@pypi.example.com/simple/"
COPY job.py .
CMD ["python", "job.py"]
'''
C["df_lambda"] = '''
FROM public.ecr.aws/lambda/python:3.13
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY handler.py ${LAMBDA_TASK_ROOT}
CMD ["handler.lambda_handler"]
'''
C["entry_sh"] = '''
#!/bin/sh
set -eu
: "${RUN_DATE:?RUN_DATE is required}"
echo "run date: $RUN_DATE"
exec python job.py "$@"
'''
dk = lambda t, k, **kw: code(t, "dk", C[k], **kw)
p = lambda s: f"<p>{s}</p>"
ul = lambda *a: "<ul>" + "".join(f"<li>{x}</li>" for x in a) + "</ul>"

DF = [
 task("Containerise a simple job", "Easy", p("You have <code>job.py</code> and <code>requirements.txt</code>. Write a Dockerfile so that changing <code>job.py</code> does <b>not</b> reinstall the packages."),
  "Copy the file that changes least first.", dk("Dockerfile", "df_first") + ul("The package list is copied alone, so pip runs again only when that file changes.", "<b>Say it:</b> “I order the file from least to most frequently changed.”")),
 task("Default arguments that can be replaced", "Easy", p("<code>docker run etl</code> should run <code>python job.py --env dev</code>. <code>docker run etl --env prod</code> should run <code>python job.py --env prod</code>."),
  "One instruction holds the program, the other holds the defaults.", dk("Dockerfile", "df_args") + p("In ECS the same override is <code>\"command\": [\"--env\", \"prod\"]</code>.")),
 task("Do not run as root", "Easy", p("Change a Python image so the process runs as user 1000 and owns its files."),
  "Create the user before COPY, switch with USER after it.", dk("Dockerfile", "df_nonroot") + p("Check with <code>docker run --rm IMAGE id</code>. It should print uid=1000.")),
 task("Shrink the image", "Medium", p("The build needs tools you do not want in production. Use two stages and ship only the installed packages and the code."),
  "Install into a virtual environment, then COPY --from the first stage.", dk("Dockerfile", "df_multi") + ul("Both stages use the same base, so the venv keeps working.", "Putting the venv on PATH means <code>python</code> finds the packages.")),
 task("Private package without leaking the token", "Hard", p("One package lives on a private index that needs a token. The token must not be in any layer or in <code>docker history</code>."),
  "BuildKit can mount a secret for one RUN instruction.", dk("Dockerfile", "df_secret") + code("Build it", "sh", "$ export PIP_TOKEN=...            # for example from CodeArtifact\n$ docker build --secret id=pip_token,env=PIP_TOKEN -t etl .") + p("<b>Follow-up they ask:</b> why not ARG? Because build arguments used in a RUN can be read back from the image history.")),
 task("Package a Lambda function", "Medium", p("<code>handler.py</code> has <code>lambda_handler</code> and needs pyarrow. Write the Dockerfile."),
  "Start from the AWS Lambda base image. CMD is the handler name, not a shell command.", dk("Dockerfile", "df_lambda") + code("Test it locally", "sh", '$ docker build -t validator .\n$ docker run --rm -p 9000:8080 validator\n$ curl -XPOST http://localhost:9000/2015-03-31/functions/function/invocations -d \'{}\'')),
 task("Entrypoint script that checks its input", "Medium", p("Write <code>entrypoint.sh</code>. It must stop with an error if <code>RUN_DATE</code> is missing, pass extra arguments to <code>job.py</code>, and let Python receive the stop signal."),
  "Look up the shell form ${VAR:?message}, and the exec keyword.", code("entrypoint.sh", "sh", C["entry_sh"]) + ul("<code>set -eu</code> stops on errors and unset variables.", "<code>exec</code> replaces the shell, so Python becomes PID 1 and gets SIGTERM.", "<code>\"$@\"</code> passes every argument through unchanged.")),
]

# ---------------------------------------------------------------- Python
C["py_term"] = '''
import signal

class Worker:
    def __init__(self):
        self.running = True
        signal.signal(signal.SIGTERM, self._stop)

    def _stop(self, signum, frame):
        self.running = False            # do not exit here: finish the current item

    def run(self, items, process, save_checkpoint):
        done = 0
        for item in items:
            if not self.running:
                break
            process(item)
            done += 1
        save_checkpoint(done)
        return done
'''
C["py_exit"] = '''
import logging, sys

def main(run_job):
    try:
        run_job()
    except Exception:
        logging.exception("job failed")
        return 1
    return 0

if __name__ == "__main__":
    from job import run_job
    sys.exit(main(run_job))
'''
C["py_run"] = '''
import boto3

def run_and_wait(cluster, task_def, subnets, sgs, command, container="etl", ecs=None):
    ecs = ecs or boto3.client("ecs")
    resp = ecs.run_task(
        cluster=cluster, taskDefinition=task_def, launchType="FARGATE",
        networkConfiguration={"awsvpcConfiguration": {
            "subnets": subnets, "securityGroups": sgs, "assignPublicIp": "DISABLED"}},
        overrides={"containerOverrides": [{"name": container, "command": command}]},
    )
    if resp["failures"]:                                   # run_task does not raise for these
        raise RuntimeError(f"could not start: {resp['failures']}")
    arn = resp["tasks"][0]["taskArn"]

    ecs.get_waiter("tasks_stopped").wait(
        cluster=cluster, tasks=[arn], WaiterConfig={"Delay": 15, "MaxAttempts": 240})

    task = ecs.describe_tasks(cluster=cluster, tasks=[arn])["tasks"][0]
    c = next(c for c in task["containers"] if c["name"] == container)
    if c.get("exitCode") != 0:                             # missing when it never started
        raise RuntimeError(f"exit={c.get('exitCode')} reason={task.get('stoppedReason')}")
    return arn
'''
C["py_sqs"] = '''
import json

def poll_once(sqs, s3, queue_url, bucket, fetch):
    resp = sqs.receive_message(QueueUrl=queue_url, MaxNumberOfMessages=10, WaitTimeSeconds=20)
    ok = 0
    for m in resp.get("Messages", []):
        try:
            job = json.loads(m["Body"])
            key = f"bronze/{job['entity']}/dt={job['dt']}/{job['id']}.json"
            s3.put_object(Bucket=bucket, Key=key, Body=json.dumps(fetch(job)))
        except Exception as e:
            print(f"will retry {m['MessageId']}: {e}")     # not deleted: SQS shows it again
            continue
        sqs.delete_message(QueueUrl=queue_url, ReceiptHandle=m["ReceiptHandle"])
        ok += 1
    return ok
'''
C["py_array"] = '''
import os

def my_files(manifest, env=os.environ):
    """One array child handles every Nth file."""
    index = int(env.get("AWS_BATCH_JOB_ARRAY_INDEX", 0))
    size = int(env.get("AWS_BATCH_JOB_ARRAY_SIZE", 1))
    return [f for i, f in enumerate(manifest) if i % size == index]
'''
C["py_stream"] = '''
import csv, io, boto3

def total_amount(bucket, key, s3=None):
    s3 = s3 or boto3.client("s3")
    body = s3.get_object(Bucket=bucket, Key=key)["Body"]
    lines = io.TextIOWrapper(body, encoding="utf-8", newline="")
    return sum(float(row["amount"]) for row in csv.DictReader(lines))
'''
C["py_old"] = '''
from datetime import datetime, timedelta, timezone

def old_images(images, keep=10, days=30, now=None):
    """images: imageDetails from ECR. Return digests safe to delete."""
    now = now or datetime.now(timezone.utc)
    newest = sorted(images, key=lambda i: i["imagePushedAt"], reverse=True)
    cutoff = now - timedelta(days=days)
    return [i["imageDigest"] for i in newest[keep:]
            if i["imagePushedAt"] < cutoff and "prod" not in i.get("imageTags", [])]
'''
py = lambda t, k, **kw: code(t, "py", C[k], **kw)
PY = [
 task("Return the right exit code", "Easy", p("Step Functions says your job succeeded, but the log shows an exception. Write a <code>main</code> that logs the error and makes the task fail."),
  "The only thing ECS sees is the exit code.", py("main.py", "py_exit") + p("<b>Say it:</b> “The exit code is the contract between my container and the orchestrator.”")),
 task("Stop cleanly on SIGTERM", "Medium", p("Fargate Spot gives a 2-minute warning. Write a worker that finishes the current item, saves a checkpoint and stops."),
  "Set a flag in the signal handler. Check it between items.", py("worker.py", "py_term") + ul("Never do long work inside the handler.", "Set <code>stopTimeout</code> to 120 in the task definition so there is time to finish.")),
 task("Start a Fargate task and wait for the result", "Medium", p("Using boto3, run a task with a custom command, wait for it, and raise an error if it failed."),
  "run_task can return failures without raising. A task that never started has no exitCode.", py("run_task.py", "py_run") + ul("Waiting costs money if this runs in Lambda. In a pipeline, use Step Functions <code>.sync</code>.", "<b>Follow-up:</b> what is the longest it waits? 240 × 15 seconds = 1 hour.")),
 task("SQS worker that never loses a message", "Medium", p("Read up to 10 messages, fetch data for each, write it to S3. A message that fails must be retried. Processing one twice must be harmless."),
  "Delete only after success. Build the S3 key from the message, not from the time.", py("poll.py", "py_sqs") + ul("Same message, same key: a repeat overwrites itself.", "A dead-letter queue catches messages that keep failing.")),
 task("Split files across an array job", "Easy", p("An AWS Batch array job of size N gets a list of files. Each child must process its share, with no overlap and nothing missed. It should also run on your laptop."),
  "Use the index with the modulo operator.", py("split.py", "py_array") + p("The defaults make it handle every file when the variables are not set.")),
 task("Sum a column of a 20 GB CSV in a 2 GB container", "Hard", p("The file is in S3. Reading it all gives exit code 137. Compute the total of <code>amount</code>."),
  "The S3 body is a stream. Read it line by line.", py("stream.py", "py_stream") + ul("Memory stays flat because one row is held at a time.", "<b>Better in real life:</b> store Parquet and read one column, or use Athena.")),
 task("Clean up old images", "Medium", p("Given <code>imageDetails</code> from ECR, return the digests to delete: older than 30 days, never the newest 10, never one tagged <code>prod</code>."),
  "Sort by push time, skip the first 10, then filter.", py("cleanup.py", "py_old") + p("<b>Say it too:</b> “For the normal case I would use an ECR lifecycle policy. I would only write code for rules it cannot express.”")),
]

# ---------------------------------------------------------------- YAML / JSON / shell
C["yml_stack"] = '''
services:
  db:
    image: postgres:17
    environment:
      POSTGRES_PASSWORD: dev
    volumes: ["pgdata:/var/lib/postgresql/data"]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10
  etl:
    build: .
    environment:
      DB_HOST: db
    depends_on:
      db:
        condition: service_healthy
volumes:
  pgdata:
'''
C["js_taskrole"] = '''
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::acme-raw",
      "Condition": {"StringLike": {"s3:prefix": "sales/*"}}
    },
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::acme-raw/sales/*"
    },
    {
      "Effect": "Allow",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::acme-curated/sales/*"
    }
  ]
}
'''
C["js_trust"] = '''
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {"Service": "ecs-tasks.amazonaws.com"},
      "Action": "sts:AssumeRole"
    }
  ]
}
'''
C["js_rule"] = '''
{
  "source": ["aws.ecs"],
  "detail-type": ["ECS Task State Change"],
  "detail": {
    "lastStatus": ["STOPPED"],
    "group": ["family:sales-etl"],
    "containers": {"exitCode": [{"anything-but": 0}]}
  }
}
'''
C["js_sfn"] = '''
{
  "StartAt": "Curate",
  "States": {
    "Curate": {
      "Type": "Task",
      "Resource": "arn:aws:states:::ecs:runTask.sync",
      "Parameters": {
        "Cluster": "data-prod",
        "TaskDefinition": "sales-etl",
        "LaunchType": "FARGATE",
        "NetworkConfiguration": {"AwsvpcConfiguration": {
          "Subnets": ["subnet-0a1b"], "SecurityGroups": ["sg-0e3f"], "AssignPublicIp": "DISABLED"}},
        "Overrides": {"ContainerOverrides": [
          {"Name": "etl", "Command.$": "States.Array('--run-date', $.run_date)"}]}
      },
      "Retry": [{"ErrorEquals": ["States.TaskFailed"], "IntervalSeconds": 60, "MaxAttempts": 2, "BackoffRate": 2}],
      "Catch": [{"ErrorEquals": ["States.ALL"], "Next": "Alert"}],
      "End": true
    },
    "Alert": {
      "Type": "Task",
      "Resource": "arn:aws:states:::sns:publish",
      "Parameters": {"TopicArn": "arn:aws:sns:us-east-1:123456789012:data-alerts", "Message.$": "$.Cause"},
      "Next": "Failed"
    },
    "Failed": {"Type": "Fail"}
  }
}
'''
C["sh_push"] = '''
#!/bin/bash
set -euo pipefail
REGION=us-east-1
REPO=data/sales-etl
ACCOUNT=$(aws sts get-caller-identity --query Account --output text)
REGISTRY="$ACCOUNT.dkr.ecr.$REGION.amazonaws.com"
TAG=$(git rev-parse --short HEAD)

aws ecr get-login-password --region "$REGION" | docker login --username AWS --password-stdin "$REGISTRY"
docker build --platform linux/arm64 -t "$REGISTRY/$REPO:$TAG" .
docker push "$REGISTRY/$REPO:$TAG"
echo "pushed $REGISTRY/$REPO:$TAG"
'''
CFG = [
 task("Compose file: job and database", "Easy", p("Write a Compose file with Postgres and an ETL built from the current folder. The ETL starts only when the database accepts connections. Data survives <code>docker compose down</code>."),
  "You need a healthcheck, a depends_on condition and a named volume.", code("compose.yaml", "yml", C["yml_stack"]) + p("The ETL connects to host <code>db</code>, the service name, on port 5432.")),
 task("Least-privilege task role", "Medium", p("The job reads <code>s3://acme-raw/sales/</code> and writes <code>s3://acme-curated/sales/</code>. Write the policy."),
  "ListBucket applies to the bucket. GetObject and PutObject apply to the objects.", code("task-role-policy.json", "json", C["js_taskrole"]) + p("If the buckets use a KMS key, add <code>kms:Decrypt</code> and <code>kms:GenerateDataKey</code> on that key.")),
 task("Trust policy for an ECS role", "Easy", p("ECS cannot assume your new role. Write the trust policy. Which service principal is it?"),
  "It is neither ecs.amazonaws.com nor ec2.amazonaws.com.", code("trust.json", "json", C["js_trust"]) + p("Both the task role and the execution role use this principal.")),
 task("Alert when a task fails", "Medium", p("Write an EventBridge pattern that matches only <code>sales-etl</code> tasks that stopped with a non-zero exit code."),
  "The group is family:NAME for standalone tasks.", code("pattern.json", "json", C["js_rule"]) + p("A task that never started has no exitCode, so this rule misses it. Add a second rule on <code>stopCode: TaskFailedToStart</code>.")),
 task("Run the task from Step Functions", "Hard", p("Write a state machine: run the Fargate task with a date from the input, wait for it, retry twice, then send an SNS alert and mark the run as failed."),
  "Use the .sync integration. After the alert, end in a Fail state or the run will look green.", code("state-machine.json", "json", C["js_sfn"])),
 task("Build and push script", "Medium", p("Write a script that logs in to ECR, builds for Graviton, tags with the git commit and pushes. It must stop at the first error."),
  "Begin with set -euo pipefail. Get the account ID from STS.", code("push.sh", "sh", C["sh_push"]) + p("<code>pipefail</code> matters here: without it, a failed <code>aws</code> call before the pipe would go unnoticed.")),
]

# ---------------------------------------------------------------- bugs
def bug(title, lvl, src, lang, symptom, hint, fix):
    return task(title, lvl, p("<b>What happens:</b> " + symptom) + code("Find the bug", lang, src, var="bad"), hint, fix)
BUGS = [
 bug("Every build is slow", "Easy", 'FROM python:3.13-slim\nWORKDIR /app\nCOPY . .\nRUN pip install -r requirements.txt\nCMD ["python", "job.py"]', "dk", "changing one line of code reinstalls all packages.", "Which layer changes when job.py changes?", p("<code>COPY . .</code> comes first, so any change breaks the cache for pip. Copy <code>requirements.txt</code>, install, then copy the code.")),
 bug("The job never stops cleanly", "Medium", 'FROM python:3.13-slim\nCOPY worker.py entrypoint.sh /\nCMD ["/bin/sh", "/entrypoint.sh"]\n\n# entrypoint.sh\n# echo starting\n# python /worker.py', "dk", "ECS always waits the full 30 seconds, then exit code 137. The SIGTERM handler in worker.py never runs.", "Which process is PID 1?", p("The shell is PID 1 and does not pass the signal on. Write <code>exec python /worker.py</code> in the script.")),
 bug("cd does nothing", "Easy", 'FROM python:3.13-slim\nCOPY . /app\nRUN cd /app\nCMD ["python", "job.py"]', "dk", "can't open file '/job.py': No such file or directory.", "Each RUN is a new shell.", p("The <code>cd</code> ends with that RUN. Use <code>WORKDIR /app</code>.")),
 bug("API is healthy inside, dead outside", "Medium", 'FROM python:3.13-slim\nRUN pip install fastapi uvicorn\nCOPY app.py .\nCMD ["uvicorn", "app:app", "--host", "127.0.0.1", "--port", "8080"]', "dk", "the load balancer marks every task unhealthy.", "Who can reach 127.0.0.1?", p("Only the container itself. Use <code>--host 0.0.0.0</code>.")),
 bug("The secret is in the image", "Medium", 'FROM python:3.13-slim\nCOPY .env .\nRUN ./install_private.sh && rm .env\nCMD ["python", "job.py"]', "dk", "the security scan still finds the password.", "Layers are never edited afterwards.", p("<code>rm</code> adds a new layer that hides the file. The COPY layer still has it. Use a secret mount, add <code>.env</code> to <code>.dockerignore</code>, and rotate the password.")),
 bug("ETL cannot find the database", "Easy", 'services:\n  db:\n    image: postgres:17\n  etl:\n    build: .\n    environment:\n      DB_HOST: localhost', "yml", "connection refused on localhost:5432.", "Whose localhost is it?", p("It is the ETL container itself. Use <code>DB_HOST: db</code>.")),
 bug("Task definition is rejected", "Medium", '{\n  "family": "etl",\n  "requiresCompatibilities": ["FARGATE"],\n  "networkMode": "bridge",\n  "cpu": "1024",\n  "memory": "16384",\n  "containerDefinitions": []\n}', "json", "register-task-definition returns a ClientException.", "There are three problems.", ul("Fargate needs <code>awsvpc</code>.", "1 vCPU allows 2 to 8 GB, not 16. Use 2 vCPU for 16 GB.", "At least one container is required.")),
 bug("Image will not pull in a private subnet", "Hard", 'VPC endpoints:\n  com.amazonaws.us-east-1.ecr.api   (interface)\n  com.amazonaws.us-east-1.ecr.dkr   (interface)\n  com.amazonaws.us-east-1.logs      (interface)\nNAT gateway: none', "txt", "CannotPullContainerError: i/o timeout.", "Where does ECR keep the layers?", p("In S3. Add the S3 <b>gateway</b> endpoint to the subnet's route table. Also check that the endpoints' security group allows port 443 from the task.")),
]

# ---------------------------------------------------------------- predict the output (checked against a real engine)
def pq(src, q, opts, a, why):
    return (f"<pre><code>{e(src)}</code></pre>{q}", opts, a, why)
PRED = [
 pq('FROM python:3.13-slim\nENTRYPOINT ["echo", "A"]\nCMD ["B"]\n\n$ docker run img C', "What is printed?", ["A B", "A C", "A B C", "C"], 1, "C replaces the whole CMD."),
 pq('CMD ["echo", "$HOME"]', "What is printed?", ["/root", "$HOME", "An empty line"], 1, "The JSON form has no shell, so nothing expands the variable."),
 pq('$ docker run img sh -c "exit 3"\n$ echo $?', "What is printed by the second command?", ["0", "1", "3"], 2, "docker run returns the container's exit code."),
 pq('$ docker run img nosuchcommand\n$ echo $?', "What is the exit code?", ["1", "126", "127"], 2, "127 means command not found."),
 pq('$ docker run --name job1 img sh -c "echo hi > /tmp/x"\n$ docker run --rm img cat /tmp/x', "What happens?", ["Prints hi", "No such file or directory"], 1, "The second run is a new container with its own writable layer."),
 pq('FROM python:3.13-slim\nRUN echo one > /f\nRUN rm /f', "Is the text “one” still inside the image?", ["No, it was removed", "Yes, in the earlier layer"], 1, "rm only hides it. Clean up in the same RUN."),
 pq('$ docker run -d --name web img python -c "import time; time.sleep(600)"\n$ time docker stop web', "Python has no signal handler. How long does stop take, and what is the exit code?", ["Instant, 143", "About 10 seconds, 137", "600 seconds, 0"], 1, "As PID 1, a process with no handler ignores SIGTERM. Docker waits 10 seconds, then kills it. Add a handler, or run with --init."),
 pq('ARG VERSION=1\nFROM python:3.13-slim\nRUN echo "v=$VERSION"', "What does the build print?", ["v=1", "v="], 1, "An ARG before FROM is only for the FROM lines. Declare ARG VERSION again after FROM to use it."),
 pq('$ docker run --rm -e COLOR=red img sh -c \'echo $COLOR\'\n$ docker run --rm -e COLOR=red img sh -c "echo $COLOR"', "COLOR is not set on your laptop. What do the two commands print?", ["red, red", "red, then an empty line", "Two empty lines"], 1, "With double quotes your own shell expands the variable before Docker sees it."),
]

# ---------------------------------------------------------------- lessons
intro = lambda en, te: f'<div class="plain"><p class="en">{en}</p><p class="te" lang="te">{te}</p></div>'
LABS = "".join([
 "<h2>Lab 1: your first image (30 minutes)</h2>", '<ol>',
 "<li>Make a folder with this <code>job.py</code> and an empty <code>requirements.txt</code>.</li></ol>",
 code("job.py", "py", 'import argparse, sys\na = argparse.ArgumentParser(); a.add_argument("--n", type=int, default=5)\nn = a.parse_args().n\nif n < 0:\n    print("n must not be negative"); sys.exit(1)\nprint("sum:", sum(range(n + 1)))'),
 "<ol start='2'><li>Write the Dockerfile yourself, so that <code>docker run --rm lab1 --n 10</code> prints <code>sum: 55</code>.</li><li>Run it with <code>--n -1</code> and check that <code>echo $?</code> prints 1.</li><li>Change the text in <code>job.py</code>, rebuild, and find the word CACHED in the output.</li></ol>",
 "<h2>Lab 2: job and database (45 minutes)</h2><ol><li>Take the Compose file from “Config files and scripts”.</li><li>Add <code>psycopg[binary]</code> and make the job create a table and insert three rows.</li><li>Run <code>docker compose up --build</code>, then read the rows with <code>docker compose exec db psql -U postgres -c \"select * from …\"</code>.</li><li>Run <code>docker compose down</code> and <code>up</code> again. The rows should still be there. Then try <code>down -v</code>.</li></ol>",
 "<h2>Lab 3: break it on purpose (30 minutes)</h2><ol><li>Run a container with <code>--memory 64m</code> that builds a very large list. See exit code 137, then check <code>docker inspect</code> for <code>OOMKilled</code>.</li><li>Change <code>DB_HOST</code> to <code>localhost</code> and read the error.</li><li>Start a container that sleeps and time <code>docker stop</code>. Add <code>--init</code> and time it again.</li></ol>",
 "<h2>Lab 4: the same image on AWS (60 minutes)</h2>",
 '<div class="box warn"><b class="lbl">Cost</b><p>A small Fargate task for a few minutes costs very little, but a NAT gateway or load balancer bills every hour. Use a public subnet with a public IP for this lab, and delete everything at the end.</p></div>',
 "<ol><li>Create an ECR repository and push the Lab 1 image with a git tag. Match the platform to the task.</li><li>Create the execution role and register a task definition with 0.25 vCPU and 0.5 GB.</li><li>Run it with <code>aws ecs run-task</code> and find <code>sum: 55</code> in CloudWatch.</li><li>Pass <code>--n -1</code> with <code>--overrides</code> and read the exit code with <code>describe-tasks</code>.</li><li>Clean up: ECR repository, log group, cluster, roles.</li></ol>",
 '<div class="box tip"><b class="lbl">Tell it as a story</b><p>After Lab 4 you can answer “have you deployed a container?” from your own hands-on work. Say that it was your own lab.</p></div>'])

MOCK = "".join([
 "<h2>0 to 10 minutes: warm-up, out loud</h2>", ul("What is the difference between an image and a container?", "CMD and ENTRYPOINT: what does each do?", "Task role and execution role: which one pulls the image?"),
 "<h2>10 to 30 minutes: write it</h2>", p("On paper or in an empty editor, with no search:"), ul("A Dockerfile for a Python job with pinned packages, a non-root user and overridable arguments.", "A Python entry point that returns the right exit code and handles SIGTERM."),
 "<h2>30 to 40 minutes: debug it</h2>", p("“The task stays in PENDING for two minutes and then stops. There are no logs.” Say what you check, in order."),
 '<details class="sol"><summary>A good order</summary><div class="solb"><ol><li>Read <code>stoppedReason</code> with <code>describe-tasks</code>.</li><li>Pull error: does the tag exist, is there a route to ECR and S3, does the execution role allow it?</li><li>Secrets error: ARN, execution role, KMS, endpoint.</li><li>No logs is expected here, because the code never started.</li></ol></div></details>',
 "<h2>40 to 45 minutes: design it</h2>", p("“A 25 GB file arrives daily and must be in the lake by 6 am. Which compute, and why?”"),
 "<h2>Score yourself</h2>", '<div class="tw"><table class="t"><tr><th>Skill</th><th>Good</th><th>Senior</th></tr><tr><td>Dockerfile</td><td>It builds</td><td>Cached well, small, non-root, no secrets</td></tr><tr><td>Python</td><td>It works</td><td>Exit codes, SIGTERM, safe to retry</td></tr><tr><td>Debugging</td><td>Lists ideas</td><td>Starts from the error and removes causes in order</td></tr><tr><td>Design</td><td>Names a service</td><td>Gives numbers, cost and what would change the choice</td></tr></table></div>'])

LESSONS = [
 lesson("pr-start", CH, "How to practise", "B", 5, intro("You remember commands by typing them and files by writing them, not by reading. This chapter is for doing. Try each task first, open the hint if you are stuck, and only then the solution.", "Commands ని type చేస్తేనే, files ని రాస్తేనే గుర్తుంటాయి, చదివితే కాదు. ఈ chapter practice కోసమే. ముందు మీరే ప్రయత్నించండి, ఆగిపోతే hint చూడండి, ఆ తర్వాతే solution.")
  + '<h2>What a data engineer is usually asked to write</h2><div class="tw"><table class="t"><tr><th>Asked to write</th><th>Practise here</th></tr><tr><td>A Dockerfile for a Python or PySpark job</td><td><a href="#pr-docker">Write the Dockerfile</a></td></tr><tr><td>What is wrong with this file?</td><td><a href="#pr-bugs">Find the bug</a></td></tr><tr><td>What does this print?</td><td><a href="#pr-predict">Predict the output</a></td></tr><tr><td>Python that runs well in a container</td><td><a href="#pr-python">Python for containers</a></td></tr><tr><td>IAM policy, Compose file, state machine</td><td><a href="#pr-config">Config files and scripts</a></td></tr></table></div>'
  + '<h2>A 14-day plan, about 45 minutes a day</h2><div class="tw"><table class="t"><tr><th>Days</th><th>Read (Understand tab)</th><th>Do</th></tr><tr><td>1–2</td><td>Foundations, Docker CLI</td><td>Drills: First commands, Look inside</td></tr><tr><td>3–4</td><td>Dockerfiles</td><td>Dockerfile tasks 1–4, Lab 1</td></tr><tr><td>5–6</td><td>Volumes, networks, Compose</td><td>Drills: Build and share. Lab 2</td></tr><tr><td>7</td><td>Exit codes</td><td>Predict the output, Lab 3</td></tr><tr><td>8–9</td><td>ECR, choosing compute, ECS basics</td><td>Drills: AWS. Config tasks 1–4</td></tr><tr><td>10</td><td>Roles, Fargate, networking</td><td>Lab 4</td></tr><tr><td>11</td><td>Lambda, AgentCore, Batch</td><td>Python tasks 1–4</td></tr><tr><td>12</td><td>Security, CI/CD</td><td>Python tasks 5–7, Dockerfile tasks 5–7</td></tr><tr><td>13</td><td>Troubleshooting</td><td>Find the bug, question banks</td></tr><tr><td>14</td><td>System design</td><td>45-minute mock, final quiz</td></tr></table></div>'),
 lesson("pr-drills", CH, "Typing drills", "B", 20, intro("Read the task, type the command, press Enter. The order of options does not matter. Nothing runs, so you cannot break anything.", "Task చదివి, command type చేసి, Enter నొక్కండి. Options order ముఖ్యం కాదు. ఏదీ నిజంగా run అవ్వదు, కాబట్టి ఏమీ పాడవదు.") + '<div class="drill" id="drillBox"></div>'),
 lesson("pr-docker", CH, "Write the Dockerfile", "I", 40, intro("Seven files, from a first job to private packages. Write each one in your editor before you open the solution.", "మొదటి job నుంచి private packages వరకు ఏడు files. Solution తెరవకముందు ప్రతిదాన్ని మీ editor లో రాయండి.") + "".join(DF)),
 lesson("pr-bugs", CH, "Find the bug", "I", 30, intro("Each snippet is something that really goes wrong at work. Say the cause out loud before you look.", "ప్రతి snippet office లో నిజంగా జరిగే తప్పే. చూడకముందు కారణం బయటకు చెప్పండి.") + "".join(BUGS)),
 lesson("pr-predict", CH, "Predict the output", "I", 15, intro("Interviewers like these because they show whether you understand, not whether you memorised. In each question, <code>img</code> is an image with Python and a shell.", "బట్టీ పట్టారా, అర్థం చేసుకున్నారా అనేది ఇవి చూపిస్తాయి, అందుకే interviewers కి ఇష్టం. ప్రతి ప్రశ్నలో <code>img</code> అంటే Python, shell ఉన్న image.") + checks(PRED)),
 lesson("pr-python", CH, "Python for containers", "A", 45, intro("The Python you write inside containers: exit codes, stop signals, SQS, S3, Batch and starting tasks with boto3.", "Containers లోపల రాసే Python: exit codes, stop signals, SQS, S3, Batch, boto3 తో tasks start చేయడం.") + "".join(PY)),
 lesson("pr-config", CH, "Config files and scripts", "I", 40, intro("Compose, IAM, EventBridge, Step Functions and a push script. These are the files around the container.", "Compose, IAM, EventBridge, Step Functions, push script. Container చుట్టూ ఉండే files ఇవి.") + "".join(CFG)),
 lesson("pr-labs", CH, "Hands-on labs", "I", 165, intro("Three labs run free on your laptop. The fourth uses a small amount of AWS.", "మూడు labs మీ laptop లో ఉచితంగా run అవుతాయి. నాలుగోది AWS ని కొంచెం వాడుతుంది.") + LABS),
 lesson("pr-mock", CH, "45-minute mock interview", "A", 45, intro("Set a timer and do it in one sitting, speaking your answers. Record yourself if you can.", "Timer పెట్టి, ఒకేసారి కూర్చుని, సమాధానాలు బయటకు చెబుతూ చేయండి. వీలైతే record చేసుకోండి.") + MOCK),
]
