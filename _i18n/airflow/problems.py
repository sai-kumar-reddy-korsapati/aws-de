P = []
def p(id, grp, lvl, mins, title, ask, te, starter, hints, sol, checks, say, follow, run="", real=True):
    P.append(dict(id=id, grp=grp, lvl=lvl, mins=mins, title=title, ask=ask, te=te, starter=starter.strip("\n"), hints=hints, sol=sol.strip("\n"),
        checks=[[y.strip() for y in (x.split(" :: ") + [""])[:3]] for x in checks.strip().split("\n")], say=say, follow=follow, run=run, real=real))
W, A, C, S, X = "Code: warm-up", "Code: AWS pipelines", "Code: control flow", "Code: scheduling and data", "Code: senior round"
HEAD = "import pendulum\nfrom airflow.sdk import dag, task\n"

p("first-dag", W, "E", 5, "Your first DAG: extract → transform → load",
"Write a DAG called <code>daily_orders</code> that runs once a day. It has three <code>@task</code> functions that run one after another: <code>extract</code>, <code>transform</code>, <code>load</code>. Past days must not be created when you switch it on.",
"<code>daily_orders</code> అనే DAG రాయండి, రోజుకు ఒకసారి run అవ్వాలి. <code>extract</code> → <code>transform</code> → <code>load</code> అనే మూడు tasks ఒకదాని తర్వాత ఒకటి run అవ్వాలి. DAG on చేసినప్పుడు పాత రోజుల runs create అవ్వకూడదు.",
HEAD + '''

@dag(
    # 1. schedule, start_date and catchup go here
)
def daily_orders():

    @task
    def extract():
        print("extracting")

    # 2. add transform and load

    # 3. set the order


daily_orders()   # do not forget this call''',
["The DAG takes its name from the function name.", "Use <code>schedule=\"@daily\"</code>, a fixed <code>start_date</code> and <code>catchup=False</code>.", "Call the tasks when you set the order: <code>extract() >> transform() >> load()</code>."],
HEAD + '''

@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def daily_orders():

    @task
    def extract():
        print("extracting")

    @task
    def transform():
        print("transforming")

    @task
    def load():
        print("loading")

    extract() >> transform() >> load()


daily_orders()''',
'''A DAG named daily_orders exists :: "daily_orders" in dags :: Did you call daily_orders() on the last line?
It has extract, transform and load :: {"extract","transform","load"} <= set(dag.tasks) :: Each step needs its own @task function, and each one must be called.
It runs once a day :: cron(dag.schedule).endswith("* * *") and len(cron(dag.schedule).split()) == 5 and "," not in cron(dag.schedule) and "/" not in cron(dag.schedule) :: Use schedule="@daily" or a cron such as "0 2 * * *".
start_date is set :: dag.start_date is not None :: Use a fixed date, never now().
Past days are not created :: dag.catchup is False :: Set catchup=False.
The order is extract, transform, load :: up("transform") == {"extract"} and up("load") == {"transform"} :: Chain them with >>''',
"I define the DAG with a fixed start date and catchup off so switching it on doesn't create old runs. Each step is its own task, so a failed load can be retried without extracting again.",
["What changes if <code>catchup=True</code>?", "Why is <code>start_date=pendulum.now()</code> a bug?", "What happens if you forget the last line, <code>daily_orders()</code>? (The DAG never appears, and there is no error.)"])

p("fan-out", W, "E", 5, "Run two checks in parallel, then join",
"In a DAG called <code>quality_gate</code>, after <code>load</code> finishes, run <code>check_nulls</code> and <code>check_duplicates</code> at the same time. When both are done, run <code>publish</code>.",
"<code>load</code> అయ్యాక <code>check_nulls</code>, <code>check_duplicates</code> రెండూ ఒకేసారి run అవ్వాలి. రెండూ అయ్యాకే <code>publish</code> run అవ్వాలి.",
HEAD + '''from airflow.providers.standard.operators.empty import EmptyOperator


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def quality_gate():
    load = EmptyOperator(task_id="load")
    check_nulls = EmptyOperator(task_id="check_nulls")
    check_duplicates = EmptyOperator(task_id="check_duplicates")
    publish = EmptyOperator(task_id="publish")

    # set the order here


quality_gate()''',
["A Python list on one side of <code>>></code> means \"all of these\".", "<code>a >> [b, c] >> d</code>"],
HEAD + '''from airflow.providers.standard.operators.empty import EmptyOperator


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def quality_gate():
    load = EmptyOperator(task_id="load")
    check_nulls = EmptyOperator(task_id="check_nulls")
    check_duplicates = EmptyOperator(task_id="check_duplicates")
    publish = EmptyOperator(task_id="publish")

    load >> [check_nulls, check_duplicates] >> publish


quality_gate()''',
'''Both checks wait only for load :: up("check_nulls") == {"load"} and up("check_duplicates") == {"load"} :: The checks must not depend on each other, or they will not run in parallel.
publish waits for both checks :: up("publish") == {"check_nulls","check_duplicates"} :: Put the two checks in a list.
A failed check blocks publish :: run(fail={"check_nulls":"always"}).st["publish"] == "upstream_failed" :: Keep the default trigger rule on publish.''',
"The list gives me a fan-out and a fan-in. The two checks run in parallel, and publish keeps the default all_success rule, so bad data is never published.",
["Can you write <code>[a, b] >> [c, d]</code>? (No, Python lists don't support it. Use <code>cross_downstream</code> or <code>chain</code>.)", "How would you make both checks fail or pass independently of retries?"])

p("pass-data", W, "E", 6, "Pass values between tasks (XCom)",
"DAG <code>sales_total</code>: <code>get_sales</code> returns the list <code>[120, 80, 50]</code>, <code>add_up</code> receives the list and returns the total, <code>report</code> prints <code>Total: 250</code>. Do not use <code>>></code>.",
"<code>get_sales</code> ఒక list return చేస్తుంది, <code>add_up</code> దాని total return చేస్తుంది, <code>report</code> దాన్ని print చేస్తుంది. <code>>></code> వాడకుండా రాయండి: ఒక task output ని ఇంకో task కి pass చేస్తే order తానే set అవుతుంది.",
HEAD + '''

@dag(schedule=None)
def sales_total():

    @task
    def get_sales() -> list[int]:
        return [120, 80, 50]

    # write add_up and report, then connect them


sales_total()''',
["Calling a task gives you a handle to its future result, not the value itself.", "<code>report(add_up(get_sales()))</code> passes the values and sets the order."],
HEAD + '''

@dag(schedule=None)
def sales_total():

    @task
    def get_sales() -> list[int]:
        return [120, 80, 50]

    @task
    def add_up(sales: list[int]) -> int:
        return sum(sales)

    @task
    def report(total: int):
        print(f"Total: {total}")

    report(add_up(get_sales()))


sales_total()''',
'''The three tasks exist :: {"get_sales","add_up","report"} <= set(dag.tasks)
The order comes from passing data :: up("add_up") == {"get_sales"} and up("report") == {"add_up"} and ">>" not in src :: Pass one task's result into the next one.
add_up returns 250 :: run().xcom["add_up"] == 250 :: Return the sum, do not only print it.
The total is not worked out while the file is parsed :: run().state == "success"''',
"Return values travel through XCom, which is a small row in the metadata database. So I pass small things like counts, dates and S3 paths, never a DataFrame.",
["Why does <code>sum(get_sales())</code> fail inside the DAG function? (The value does not exist yet when the file is parsed.)", "How do you pass a 2 GB result? (Write it to S3 and pass the path.)"])

p("retries", W, "E", 5, "Retries with growing waits",
"Every task in <code>api_pull</code> must retry <b>3 times</b>. The first wait is <b>2 minutes</b>, the waits must grow, and never go above <b>20 minutes</b>. A single try may run for at most <b>30 minutes</b>. Set it in one place for all tasks.",
"<code>api_pull</code> లో ప్రతి task fail అయితే 3 సార్లు retry అవ్వాలి. మొదటి wait 2 నిమిషాలు, తర్వాత పెరుగుతూ పోవాలి, కానీ 20 నిమిషాలు దాటకూడదు. ఒక్క try 30 నిమిషాల కంటే ఎక్కువ run అవ్వకూడదు. అన్ని tasks కి ఒకే చోట set చేయండి.",
'''from datetime import timedelta
''' + HEAD + '''
default_args = {
    # fill this in
}


@dag(schedule="@hourly", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False,
     default_args=default_args)
def api_pull():
    @task
    def pull():
        ...

    @task
    def save():
        ...

    pull() >> save()


api_pull()''',
["<code>default_args</code> is applied to every task.", "Four retry keys: <code>retries</code>, <code>retry_delay</code>, <code>retry_exponential_backoff</code>, <code>max_retry_delay</code>.", "The limit for one try is <code>execution_timeout</code>."],
'''from datetime import timedelta
''' + HEAD + '''
default_args = {
    "retries": 3,
    "retry_delay": timedelta(minutes=2),
    "retry_exponential_backoff": True,
    "max_retry_delay": timedelta(minutes=20),
    "execution_timeout": timedelta(minutes=30),
}


@dag(schedule="@hourly", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False,
     default_args=default_args)
def api_pull():
    @task
    def pull():
        ...

    @task
    def save():
        ...

    pull() >> save()


api_pull()''',
'''Every task retries 3 times :: all(t.retries == 3 for t in dag.tasks.values()) :: retries=3 means 1 first try + 3 retries = 4 tries.
The first wait is 2 minutes :: all(t.retry_delay == td(minutes=2) for t in dag.tasks.values())
The waits grow :: all(t.retry_exponential_backoff for t in dag.tasks.values()) :: Turn on retry_exponential_backoff.
The wait is capped at 20 minutes :: all(t.max_retry_delay == td(minutes=20) for t in dag.tasks.values())
One try is limited to 30 minutes :: all(t.execution_timeout == td(minutes=30) for t in dag.tasks.values()) :: Use execution_timeout, not dagrun_timeout.
Two failures still end in success :: run(fail={"pull":2}).st["pull"] == "success"''',
"Exponential backoff gives a throttled API time to recover. The cap stops the wait getting silly, and the execution timeout stops a hung call from holding a worker slot forever.",
["How many tries happen in total?", "Which errors should never be retried? (Bad schema, wrong password: raise <code>AirflowFailException</code>.)"], 'dict(fail={"pull": 2})')

p("ist-schedule", W, "E", 5, "Weekdays at 06:30 India time",
"DAG <code>sales_report</code> must run <b>Monday to Friday at 06:30 IST</b>. MWAA runs in UTC. Do not convert the time by hand.",
"<code>sales_report</code> సోమవారం నుండి శుక్రవారం వరకు ఉదయం 6:30 IST కి run అవ్వాలి. MWAA UTC లో ఉంటుంది, కానీ time ని చేత్తో convert చేయకూడదు: timezone ఇవ్వండి.",
HEAD + '''

@dag(schedule=None)      # change this line
def sales_report():
    @task
    def build():
        ...

    build()


sales_report()''',
["Cron fields: minute, hour, day of month, month, day of week.", "06:30 on weekdays is <code>30 6 * * 1-5</code>.", "Give the start date a time zone: <code>tz=\"Asia/Kolkata\"</code>. The cron then follows that zone."],
HEAD + '''

@dag(
    schedule="30 6 * * 1-5",
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
)
def sales_report():
    @task
    def build():
        ...

    build()


sales_report()''',
'''Runs at 06:30 :: cron(dag.schedule).split()[:2] == ["30","6"] :: The minute comes first, then the hour.
Only Monday to Friday :: cron(dag.schedule).split()[4].upper() in ("1-5","MON-FRI")
The time zone is India :: tz(dag) in ("Asia/Kolkata","Asia/Calcutta") :: Put tz="Asia/Kolkata" on start_date or on the timetable.''',
"A plain cron string follows the time zone of the start date, so I make the start date time-zone aware. Hand-converting to 01:00 UTC breaks in zones with daylight saving.",
["Same job for New York: what happens on daylight-saving days?", "How do you write the same thing with <code>CronTriggerTimetable</code>?"])

p("sensor-glue", A, "M", 8, "Wait for a file in S3, then run a Glue job",
"DAG <code>orders_ingest</code>, daily at 02:00 UTC. Wait for <code>s3://acme-landing/orders/dt=&lt;run date&gt;/_SUCCESS</code>. Give up after <b>2 hours</b>. Then start the Glue job <code>orders_to_silver</code> with <code>--run_date</code>. Neither wait may hold a worker slot. Task ids: <code>wait_for_file</code>, <code>run_glue</code>.",
"S3 లో <code>_SUCCESS</code> file వచ్చేవరకు wait చేయాలి (గరిష్ఠంగా 2 గంటలు), తర్వాత Glue job ని run date తో start చేయాలి. Wait చేసేటప్పుడు worker slot ని పట్టుకోకూడదు, అంటే <code>deferrable=True</code>.",
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator


@dag(schedule="0 2 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def orders_ingest():
    wait_for_file = S3KeySensor(
        task_id="wait_for_file",
        # ...
    )

    run_glue = GlueJobOperator(
        task_id="run_glue",
        # ...
    )

    wait_for_file >> run_glue


orders_ingest()''',
["<code>{{ ds }}</code> becomes the run date, for example 2026-12-24.", "The sensor needs <code>bucket_name</code>, <code>bucket_key</code>, <code>timeout</code> (in seconds) and <code>deferrable=True</code>.", "Glue arguments go in <code>script_args</code> and the keys start with <code>--</code>."],
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator


@dag(schedule="0 2 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def orders_ingest():
    wait_for_file = S3KeySensor(
        task_id="wait_for_file",
        bucket_name="acme-landing",
        bucket_key="orders/dt={{ ds }}/_SUCCESS",
        poke_interval=60,
        timeout=2 * 60 * 60,
        deferrable=True,
    )

    run_glue = GlueJobOperator(
        task_id="run_glue",
        job_name="orders_to_silver",
        script_args={"--run_date": "{{ ds }}"},
        deferrable=True,
    )

    wait_for_file >> run_glue


orders_ingest()''',
'''The sensor finds the file of the run date :: run(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"]).st["wait_for_file"] == "success" :: Look at the key in the log. Did you use {{ ds }}?
Glue does not start without the file :: run(s3=[]).st["run_glue"] == "upstream_failed"
Glue gets the run date :: run(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"]).calls[0]["args"]["--run_date"] == "2026-12-24" :: The argument name must start with two dashes.
The right Glue job runs :: T("run_glue").job_name == "orders_to_silver"
It gives up after 2 hours :: T("wait_for_file").timeout in (7200, td(hours=2)) :: The default timeout is 7 days.
Neither wait holds a worker slot :: T("wait_for_file").deferrable and T("run_glue").deferrable :: Set deferrable=True on both.''',
"Both waits are deferrable, so they sit in the triggerer and cost no worker slot. The success marker tells me the upload is complete, and I set the timeout because the default is seven days.",
["Why wait for <code>_SUCCESS</code> and not for the data files?", "When would you use an SQS asset watcher instead of a sensor?", "What if the Glue job is already running?"], 'dict(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"])')

p("glue-athena-sns", A, "M", 9, "Glue → Athena → SNS, with a failure alert",
"DAG <code>silver_orders</code>: run Glue job <code>orders_to_silver</code> (<code>transform</code>), then an Athena query that counts the rows of <code>silver.orders</code> for the run date (<code>count_rows</code>), then publish to SNS (<code>notify</code>). If <b>any</b> task fails, send an SNS alert that contains the task id.",
"Glue job → Athena count query → SNS message, ఈ order లో run అవ్వాలి. ఏ task fail అయినా, task id తో SNS alert రావాలి. Alert ని <code>default_args</code> లో <code>on_failure_callback</code> గా పెట్టండి.",
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.providers.amazon.aws.operators.athena import AthenaOperator
from airflow.providers.amazon.aws.operators.sns import SnsPublishOperator
from airflow.providers.amazon.aws.notifications.sns import SnsNotifier

TOPIC = "arn:aws:sns:us-east-1:123456789012:data-alerts"

# write the alert, the DAG and the three tasks
''',
["Create <code>alert = SnsNotifier(target_arn=TOPIC, message=\"...{{ ti.task_id }}...\")</code>.", "Put <code>on_failure_callback</code> in <code>default_args</code> so every task has it.", "<code>AthenaOperator</code> needs <code>query</code>, <code>database</code> and an <code>output_location</code>."],
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.providers.amazon.aws.operators.athena import AthenaOperator
from airflow.providers.amazon.aws.operators.sns import SnsPublishOperator
from airflow.providers.amazon.aws.notifications.sns import SnsNotifier

TOPIC = "arn:aws:sns:us-east-1:123456789012:data-alerts"

alert = SnsNotifier(
    target_arn=TOPIC,
    subject="Airflow failure",
    message="Task {{ ti.task_id }} failed in run {{ run_id }}",
)


@dag(
    schedule="0 3 * * *",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=False,
    default_args={"retries": 2, "on_failure_callback": alert},
)
def silver_orders():
    transform = GlueJobOperator(
        task_id="transform",
        job_name="orders_to_silver",
        script_args={"--run_date": "{{ ds }}"},
        deferrable=True,
    )
    count_rows = AthenaOperator(
        task_id="count_rows",
        query="SELECT count(*) FROM silver.orders WHERE order_date = DATE '{{ ds }}'",
        database="silver",
        output_location="s3://acme-athena-results/orders/",
        deferrable=True,
    )
    notify = SnsPublishOperator(
        task_id="notify",
        target_arn=TOPIC,
        message="silver.orders is ready for {{ ds }}",
    )

    transform >> count_rows >> notify


silver_orders()''',
'''The order is transform, count_rows, notify :: up("count_rows") == {"transform"} and up("notify") == {"count_rows"}
The query filters on the run date :: "2026-12-24" in [c for c in run().calls if c["svc"]=="athena"][0]["sql"] :: Use {{ ds }} inside the query.
Athena results have an output location :: bool(T("count_rows").output_location)
A Glue failure sends an alert with the task id :: any(m["via"]=="notifier" and "transform" in m["message"] for m in run(fail={"transform":"always"}).sent) :: Put {{ ti.task_id }} in the message.
An Athena failure alerts too :: any(m["via"]=="notifier" and "count_rows" in m["message"] for m in run(fail={"count_rows":"always"}).sent) :: default_args covers every task.
No alert on a good run :: not any(m["via"]=="notifier" for m in run().sent)''',
"The alert lives in default_args, so a new task cannot be added without one. It fires only after the last retry has failed, so people are not paged for a blip that fixes itself.",
["How do you alert once per DAG run and not per task?", "Does <code>on_failure_callback</code> run for <code>upstream_failed</code> tasks? (No, they never ran.)"])

p("yesterday", A, "M", 7, "Process yesterday's partition",
"DAG <code>nightly_sales</code> runs at 01:00 UTC with a plain cron string and must process <b>yesterday's</b> data. Start Glue job <code>sales_daily</code> (task <code>run_glue</code>) with <code>--dt</code> = yesterday, and <code>--path</code> = <code>s3://acme-raw/sales/year=YYYY/month=MM/day=DD/</code> for yesterday. Use templates, not <code>datetime.now()</code>.",
"ప్రతి రాత్రి 01:00 కి run అయ్యి <b>నిన్నటి</b> data process చేయాలి. Airflow 3 లో cron run కి <code>ds</code> = ఈ రోజు date. కాబట్టి ఒక రోజు వెనక్కి వెళ్ళాలి: <code>macros.ds_add(ds, -1)</code>.",
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.operators.glue import GlueJobOperator


@dag(schedule="0 1 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def nightly_sales():
    GlueJobOperator(
        task_id="run_glue",
        job_name="sales_daily",
        script_args={
            "--dt": "",      # yesterday, 2026-12-23 when the run is on 2026-12-24
            "--path": "",
        },
    )


nightly_sales()''',
["In Airflow 3 a cron run on 24 Dec has <code>ds = 2026-12-24</code>.", "<code>{{ macros.ds_add(ds, -1) }}</code> gives the day before as text.", "For the path, <code>logical_date.subtract(days=1)</code> is a date object, so you can call <code>.strftime('year=%Y/month=%m/day=%d')</code> on it."],
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.operators.glue import GlueJobOperator

YESTERDAY_PATH = "{{ logical_date.subtract(days=1).strftime('year=%Y/month=%m/day=%d') }}"


@dag(schedule="0 1 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def nightly_sales():
    GlueJobOperator(
        task_id="run_glue",
        job_name="sales_daily",
        script_args={
            "--dt": "{{ macros.ds_add(ds, -1) }}",
            "--path": f"s3://acme-raw/sales/{YESTERDAY_PATH}/",
        },
    )


nightly_sales()''',
'''--dt is yesterday :: run().calls[0]["args"]["--dt"] == "2026-12-23"
--path points to yesterday's partition :: run().calls[0]["args"]["--path"] == "s3://acme-raw/sales/year=2026/month=12/day=23/"
It works across a year change :: run(date="2027-01-01T01:00:00").calls[0]["args"]["--path"] == "s3://acme-raw/sales/year=2026/month=12/day=31/" :: Subtract a day from the date, do not subtract 1 from the day number.
A rerun of an old day gives the old day :: run(date="2026-11-10T01:00:00").calls[0]["args"]["--dt"] == "2026-11-09" :: Never use the real clock.''',
"Everything comes from the run's own date, not from the clock. So if I rerun last Tuesday, it processes last Tuesday's partition again.",
["What is <code>ds</code> for the same DAG in Airflow 2? (Already yesterday, because the default there was the interval style.)", "How would you make a cron DAG behave like Airflow 2?"])

p("idempotent", A, "M", 8, "Make the load safe to run twice",
"The task <code>load_day(table, rows, ds)</code> loads one day into a table (here a Python list of dicts, each with <code>order_id</code>, <code>dt</code>, <code>amount</code>). Today a retry doubles the revenue. Rewrite it so that running it any number of times for the same day gives the same table, and other days are untouched.",
"ఇప్పుడు retry అయితే data రెండుసార్లు load అవుతుంది, revenue double అవుతుంది. ఒకే రోజుకి ఎన్నిసార్లు run చేసినా table అలాగే ఉండేలా రాయండి. Idea: ముందు ఆ రోజు rows delete చేసి, తర్వాత insert చేయండి.",
'''def load_day(table: list, rows: list, ds: str) -> None:
    # today: a plain append. A retry loads everything again.
    table.extend(rows)
''',
["This is <code>DELETE WHERE dt = ds</code>, then <code>INSERT</code>.", "Change the same list object: <code>table[:] = ...</code>", "Incoming rows can also hold a duplicate <code>order_id</code>. Keep the last one."],
'''def load_day(table: list, rows: list, ds: str) -> None:
    # 1. keep the last version of each order in the incoming rows
    latest = {r["order_id"]: r for r in rows if r["dt"] == ds}
    # 2. overwrite the partition: drop the day, then put the new rows in
    table[:] = [r for r in table if r["dt"] != ds] + list(latest.values())
''',
'''One run loads the rows :: (lambda t: (ns["load_day"](t,[{"order_id":1,"dt":"2026-12-24","amount":10},{"order_id":2,"dt":"2026-12-24","amount":5}],"2026-12-24"), sum(r["amount"] for r in t)==15)[1])([])
Three runs give the same result :: (lambda t: ([ns["load_day"](t,[{"order_id":1,"dt":"2026-12-24","amount":10}],"2026-12-24") for _ in range(3)], len(t)==1)[1])([]) :: Delete the day before you insert it.
Other days are untouched :: (lambda t: (ns["load_day"](t,[{"order_id":9,"dt":"2026-12-24","amount":1}],"2026-12-24"), len(t)==2)[1])([{"order_id":7,"dt":"2026-12-23","amount":3}]) :: Only remove rows of this day.
A rerun with fewer rows removes the old ones :: (lambda t: (ns["load_day"](t,[{"order_id":1,"dt":"2026-12-24","amount":10}],"2026-12-24"), len(t)==1)[1])([{"order_id":1,"dt":"2026-12-24","amount":10},{"order_id":2,"dt":"2026-12-24","amount":5}]) :: Replace the whole partition, do not only add missing ids.
Duplicate order ids are loaded once :: (lambda t: (ns["load_day"](t,[{"order_id":1,"dt":"2026-12-24","amount":10},{"order_id":1,"dt":"2026-12-24","amount":12}],"2026-12-24"), len(t)==1 and t[0]["amount"]==12)[1])([]) :: Keep the last row of each order_id.''',
"Airflow promises to retry, not to run exactly once. So I make the write repeatable: overwrite the partition or MERGE on the key. Then retries, clears and backfills are all safe.",
["Write the same thing in SQL for Redshift (DELETE + INSERT in one transaction) and for Iceberg (MERGE or INSERT OVERWRITE).", "When is MERGE better than overwriting the partition?"], real=False)

p("redshift-pool", A, "M", 7, "Load three tables without choking Redshift",
"DAG <code>redshift_load</code> loads <code>orders</code>, <code>customers</code> and <code>payments</code> into the <code>stage</code> schema with COPY through the Redshift Data API (workgroup <code>analytics</code>, database <code>dev</code>). Task ids: <code>copy_orders</code> and so on. They can run in parallel, but together with all other DAGs they must respect the pool <code>redshift_loads</code>. <code>orders</code> matters most, so it goes first when slots are short.",
"మూడు tables ని Redshift లోకి COPY చేయాలి. Parallel గా run అవ్వొచ్చు, కానీ <code>redshift_loads</code> pool వాడాలి, అప్పుడు అన్ని DAGs కలిపి Redshift మీద load limit లో ఉంటుంది. Slots తక్కువ ఉంటే <code>orders</code> ముందు run అవ్వాలి (<code>priority_weight</code>).",
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.operators.redshift_data import RedshiftDataOperator

TABLES = ["orders", "customers", "payments"]
ROLE = "arn:aws:iam::123456789012:role/redshift-copy"


@dag(schedule="0 4 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def redshift_load():
    for table in TABLES:
        ...


redshift_load()''',
["A <code>for</code> loop at parse time is fine here: the list is fixed in the code.", "Every operator accepts <code>pool</code> and <code>priority_weight</code>.", "<code>COPY stage.orders FROM 's3://…' IAM_ROLE '…' FORMAT AS PARQUET</code>"],
HEAD.replace(", task", "") + '''from airflow.providers.amazon.aws.operators.redshift_data import RedshiftDataOperator

TABLES = ["orders", "customers", "payments"]
ROLE = "arn:aws:iam::123456789012:role/redshift-copy"


@dag(schedule="0 4 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def redshift_load():
    for table in TABLES:
        RedshiftDataOperator(
            task_id=f"copy_{table}",
            workgroup_name="analytics",
            database="dev",
            sql=[
                f"TRUNCATE stage.{table}",
                f"COPY stage.{table} FROM 's3://acme-gold/{table}/dt={{{{ ds }}}}/' "
                f"IAM_ROLE '{ROLE}' FORMAT AS PARQUET",
            ],
            pool="redshift_loads",
            priority_weight=10 if table == "orders" else 1,
            wait_for_completion=True,
        )


redshift_load()''',
'''There is one COPY task per table :: {"copy_orders","copy_customers","copy_payments"} <= set(dag.tasks)
Each one copies its own table :: all(("stage."+x) in str(c["sql"]) and "COPY" in str(c["sql"]).upper() for x in ("orders","customers","payments") for c in run().calls if c["task"]=="copy_"+x)
They all use the pool :: all(t.pool == "redshift_loads" for t in ops("RedshiftDataOperator"))
orders has the highest priority :: T("copy_orders").priority_weight > max(T("copy_customers").priority_weight, T("copy_payments").priority_weight)
They run in parallel :: all(not t.upstream for t in dag.tasks.values()) :: Do not chain them.
They use the serverless workgroup :: all(t.workgroup_name == "analytics" for t in ops("RedshiftDataOperator"))''',
"The pool is shared by every DAG, so it protects the warehouse itself, which max_active_tasks can't do. Priority only matters when tasks are waiting for a slot.",
["Pool vs <code>max_active_tasks</code> vs <code>parallelism</code>?", "Why four curly braces in an f-string?", "Is TRUNCATE + COPY safe on retry? What about readers in the middle?"])

p("skip-empty", C, "E", 6, "Stop quietly when there is no new data",
"In <code>vendor_load</code>, task <code>has_files</code> looks for files under <code>vendor/dt=&lt;run date&gt;/</code> in bucket <code>acme-landing</code>. If there are none, <code>transform</code> and <code>load</code> must be <b>skipped</b>, not failed.",
"ఆ రోజు files లేకపోతే <code>transform</code>, <code>load</code> fail అవ్వకూడదు, <b>skip</b> అవ్వాలి. <code>@task.short_circuit</code> False return చేస్తే తర్వాతి tasks అన్నీ skip అవుతాయి.",
HEAD + '''from airflow.providers.amazon.aws.hooks.s3 import S3Hook


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def vendor_load():

    # write has_files

    @task
    def transform():
        ...

    @task
    def load():
        ...

    transform() >> load()


vendor_load()''',
["<code>@task.short_circuit</code>: return False and everything after it is skipped.", "<code>S3Hook().list_keys(bucket_name=..., prefix=...)</code> returns the keys, or an empty result.", "Add <code>ds=None</code> to the function to receive the run date."],
HEAD + '''from airflow.providers.amazon.aws.hooks.s3 import S3Hook


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def vendor_load():

    @task.short_circuit
    def has_files(ds=None) -> bool:
        keys = S3Hook().list_keys(bucket_name="acme-landing", prefix=f"vendor/dt={ds}/")
        return bool(keys)

    @task
    def transform():
        ...

    @task
    def load():
        ...

    has_files() >> transform() >> load()


vendor_load()''',
'''No files: both tasks are skipped :: (lambda r: r.st["transform"]=="skipped" and r.st["load"]=="skipped")(run(s3=[]))
No files: the run is still green :: run(s3=[]).state == "success" :: Do not raise an error.
With files: everything runs :: run(s3=["s3://acme-landing/vendor/dt=2026-12-24/a.csv"]).st["load"] == "success"
Files of another day do not count :: run(s3=["s3://acme-landing/vendor/dt=2026-12-23/a.csv"]).st["load"] == "skipped" :: Put the run date in the prefix.''',
"No data is a normal day for some vendors, so I skip instead of failing, and nobody gets paged. If the data was expected, I would fail or use a deadline alert instead.",
["Short circuit vs branch vs <code>AirflowSkipException</code>?", "A cleanup task after <code>load</code> must still run. What do you change? (<code>ignore_downstream_trigger_rules=False</code> and a trigger rule on the cleanup.)"])

p("branch-join", C, "M", 8, "Full load on Sunday, incremental on other days",
"DAG <code>customer_sync</code>: <code>choose</code> picks <code>full_load</code> when the run date is a Sunday and <code>incremental_load</code> otherwise. Then <code>publish</code> must run in <b>both</b> cases, but not when the chosen load failed.",
"ఆదివారం అయితే <code>full_load</code>, మిగతా రోజుల్లో <code>incremental_load</code>. రెండు సందర్భాల్లోనూ <code>publish</code> run అవ్వాలి. జాగ్రత్త: default rule ఉంటే, ఒక branch skip అయినందుకు <code>publish</code> కూడా skip అవుతుంది!",
HEAD + '''from airflow.providers.standard.operators.empty import EmptyOperator


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def customer_sync():

    # write choose

    full_load = EmptyOperator(task_id="full_load")
    incremental_load = EmptyOperator(task_id="incremental_load")
    publish = EmptyOperator(task_id="publish")

    # set the order


customer_sync()''',
["<code>@task.branch</code> returns the task_id to follow, as a string.", "<code>logical_date.weekday()</code> is 6 on Sunday (Monday is 0).", "One branch is always skipped, so <code>publish</code> needs <code>trigger_rule=\"none_failed_min_one_success\"</code>."],
HEAD + '''from airflow.providers.standard.operators.empty import EmptyOperator


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def customer_sync():

    @task.branch
    def choose(logical_date=None) -> str:
        return "full_load" if logical_date.weekday() == 6 else "incremental_load"

    full_load = EmptyOperator(task_id="full_load")
    incremental_load = EmptyOperator(task_id="incremental_load")
    publish = EmptyOperator(task_id="publish", trigger_rule="none_failed_min_one_success")

    choose() >> [full_load, incremental_load] >> publish


customer_sync()''',
'''Thursday takes the incremental path :: (lambda r: r.st["incremental_load"]=="success" and r.st["full_load"]=="skipped")(run(date="2026-12-24T00:00:00"))
Sunday takes the full path :: (lambda r: r.st["full_load"]=="success" and r.st["incremental_load"]=="skipped")(run(date="2026-12-27T00:00:00")) :: weekday() is 0 for Monday and 6 for Sunday.
publish runs on both days :: run(date="2026-12-24T00:00:00").st["publish"]=="success" and run(date="2026-12-27T00:00:00").st["publish"]=="success" :: The default rule all_success is not met when one branch is skipped.
publish does not run when the load failed :: run(date="2026-12-24T00:00:00", fail={"incremental_load":"always"}).st["publish"] != "success" :: all_done and always are too loose here.''',
"The branch returns a task id and the other path is skipped. The classic bug is the join: with all_success it gets skipped as well, so I use none_failed_min_one_success.",
["Why not <code>all_done</code> on the join?", "Can a branch return two task ids, or none?"])

p("map-tables", C, "M", 8, "One Glue run per table, decided at run time",
"In <code>multi_ingest</code>, task <code>list_tables</code> returns the tables to load today. Start the Glue job <code>generic_ingest</code> once per table (task <code>ingest</code>, argument <code>--table</code>), at most <b>4 at a time</b>. The number of tables can change every day.",
"ఈ రోజు ఎన్ని tables ఉన్నాయో run time లోనే తెలుస్తుంది. ప్రతి table కి ఒక Glue run start అవ్వాలి, ఒకేసారి గరిష్ఠంగా 4 మాత్రమే. దీనికి <code>.partial(...).expand(...)</code> వాడాలి, <code>for</code> loop కాదు.",
HEAD + '''from airflow.providers.amazon.aws.operators.glue import GlueJobOperator


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def multi_ingest():

    @task
    def list_tables() -> list[str]:
        return ["orders", "customers", "payments", "refunds", "stores"]

    # build the arguments and map the Glue job over them


multi_ingest()''',
["A <code>for</code> loop cannot work: the list does not exist when the file is parsed.", "Write a small task that turns the table names into a list of <code>{\"--table\": name}</code> dicts.", "<code>GlueJobOperator.partial(task_id=..., job_name=...).expand(script_args=args)</code>", "The limit inside one run is <code>max_active_tis_per_dagrun</code>."],
HEAD + '''from airflow.providers.amazon.aws.operators.glue import GlueJobOperator


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def multi_ingest():

    @task
    def list_tables() -> list[str]:
        return ["orders", "customers", "payments", "refunds", "stores"]

    @task
    def build_args(tables: list[str]) -> list[dict]:
        return [{"--table": t} for t in tables]

    GlueJobOperator.partial(
        task_id="ingest",
        job_name="generic_ingest",
        deferrable=True,
        max_active_tis_per_dagrun=4,
    ).expand(script_args=build_args(list_tables()))


multi_ingest()''',
'''ingest is a mapped task :: bool(T("ingest").mapped) :: Use .partial(...).expand(...).
Five tables start five Glue runs :: len([c for c in run().calls if c["svc"]=="glue"]) == 5
Each run gets its own table :: sorted(c["args"]["--table"] for c in run().calls if c["svc"]=="glue") == ["customers","orders","payments","refunds","stores"]
At most 4 at a time :: T("ingest").max_active_tis_per_dagrun == 4 or T("ingest").max_active_tis_per_dag == 4
They all use generic_ingest :: all(c["job"]=="generic_ingest" for c in run().calls if c["svc"]=="glue")''',
"partial holds what is the same for every copy, expand holds what changes. Each copy has its own log and retries, so one bad table doesn't rerun the other four.",
["<code>for</code> loop vs <code>expand</code>: when is the loop fine?", "50,000 files arrive. Do you map over all of them?"])

p("map-reduce", C, "M", 7, "Count rows per file, then add them up",
"DAG <code>row_audit</code>: <code>list_files</code> returns file names, <code>count_rows</code> runs <b>once per file</b>, and <code>total</code> runs <b>once</b> and returns the sum. Use the given <code>FAKE_COUNTS</code>.",
"ప్రతి file కి ఒకసారి <code>count_rows</code> run అవ్వాలి (map), తర్వాత <code>total</code> ఒక్కసారే run అయ్యి మొత్తం sum ఇవ్వాలి (reduce). Mapped task output ని మామూలు task కి pass చేస్తే దానికి మొత్తం list వస్తుంది.",
HEAD + '''
FAKE_COUNTS = {"a.csv": 100, "b.csv": 250, "c.csv": 50}


@dag(schedule=None)
def row_audit():

    @task
    def list_files() -> list[str]:
        return list(FAKE_COUNTS)

    # map count_rows over the files, then total


row_audit()''',
["<code>counts = count_rows.expand(name=list_files())</code>", "Pass the mapped result to a normal task: it receives the whole list."],
HEAD + '''
FAKE_COUNTS = {"a.csv": 100, "b.csv": 250, "c.csv": 50}


@dag(schedule=None)
def row_audit():

    @task
    def list_files() -> list[str]:
        return list(FAKE_COUNTS)

    @task
    def count_rows(name: str) -> int:
        return FAKE_COUNTS[name]

    @task
    def total(counts: list[int]) -> int:
        return sum(counts)

    total(count_rows.expand(name=list_files()))


row_audit()''',
'''count_rows runs once per file :: run().maps.get("count_rows") == 3 :: Use count_rows.expand(...).
total runs once :: not T("total").mapped
The total is 400 :: run().xcom["total"] == 400''',
"This is map and reduce inside Airflow. It suits tens or hundreds of items. For real data volumes I do the counting in Spark or Athena and only orchestrate it here.",
["One count fails. What does <code>total</code> do? How do you let it add up the rest?", "What does <code>expand(x=[1,2], y=[\"a\",\"b\"])</code> create? (Four copies.)"])

p("groups", C, "M", 7, "Same three steps for every source",
"DAG <code>multi_source</code>: for each of <code>salesforce</code>, <code>sap</code> and <code>shopify</code>, run <code>extract → validate → load</code> inside a task group named after the source. The groups run in parallel. When all are done, run <code>build_mart</code>.",
"మూడు sources కి ఒకే రకమైన steps ఉన్నాయి. ప్రతి source కి ఒక <code>TaskGroup</code> పెట్టండి, లోపల <code>extract → validate → load</code>. అన్ని groups అయ్యాక <code>build_mart</code> run అవ్వాలి. Task id ఇలా వస్తుంది: <code>sap.extract</code>.",
'''import pendulum
from airflow.sdk import dag, TaskGroup
from airflow.providers.standard.operators.empty import EmptyOperator

SOURCES = ["salesforce", "sap", "shopify"]


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def multi_source():
    build_mart = EmptyOperator(task_id="build_mart")

    for source in SOURCES:
        ...


multi_source()''',
["<code>with TaskGroup(group_id=source) as group:</code>", "Inside a group, <code>task_id=\"extract\"</code> becomes <code>sap.extract</code>.", "A group works with <code>>></code> like a task: <code>group >> build_mart</code>."],
'''import pendulum
from airflow.sdk import dag, TaskGroup
from airflow.providers.standard.operators.empty import EmptyOperator

SOURCES = ["salesforce", "sap", "shopify"]


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def multi_source():
    build_mart = EmptyOperator(task_id="build_mart")

    for source in SOURCES:
        with TaskGroup(group_id=source) as group:
            extract = EmptyOperator(task_id="extract")
            validate = EmptyOperator(task_id="validate")
            load = EmptyOperator(task_id="load")
            extract >> validate >> load

        group >> build_mart


multi_source()''',
'''Each source has its three steps :: all(f"{s}.{x}" in dag.tasks for s in ("salesforce","sap","shopify") for x in ("extract","validate","load")) :: Create the tasks inside "with TaskGroup(...)".
The steps are in order :: all(up(f"{s}.validate")=={f"{s}.extract"} and up(f"{s}.load")=={f"{s}.validate"} for s in ("salesforce","sap","shopify"))
The sources run in parallel :: all(not up(f"{s}.extract") for s in ("salesforce","sap","shopify"))
build_mart waits for all three loads :: up("build_mart") == {"salesforce.load","sap.load","shopify.load"}''',
"A task group is only for grouping: it adds a prefix and folds in the UI, and there is no extra scheduling. It replaced SubDAGs, which Airflow 3 removed.",
["TaskGroup vs separate DAGs?", "How do you map a whole group over a list decided at run time?"])

p("teardown", C, "S", 8, "Always delete the temporary table, and still show the failure",
"DAG <code>temp_table_job</code>: <code>create_temp</code>, then <code>load</code>, then <code>drop_temp</code>. <code>drop_temp</code> must run even when <code>load</code> fails, and the DAG run must still be marked <b>failed</b> in that case.",
"<code>load</code> fail అయినా <code>drop_temp</code> run అవ్వాలి, కానీ DAG run మాత్రం <b>failed</b> గానే కనిపించాలి. కేవలం <code>trigger_rule=\"all_done\"</code> పెడితే run green గా కనిపిస్తుంది, అది bug. సరైన పద్ధతి: setup / teardown.",
HEAD + '''

@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def temp_table_job():

    @task
    def create_temp():
        print("CREATE TABLE stage.tmp_orders ...")

    @task
    def load():
        print("INSERT INTO ...")

    @task
    def drop_temp():
        print("DROP TABLE stage.tmp_orders")

    create_temp() >> load() >> drop_temp()


temp_table_job()''',
["With <code>all_done</code>, <code>drop_temp</code> is the last task and it succeeds, so the run turns green and hides the failure.", "Mark it as a teardown: <code>drop_temp().as_teardown(setups=created)</code>.", "Keep the result of <code>create_temp()</code> in a variable."],
HEAD + '''

@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def temp_table_job():

    @task
    def create_temp():
        print("CREATE TABLE stage.tmp_orders ...")

    @task
    def load():
        print("INSERT INTO ...")

    @task
    def drop_temp():
        print("DROP TABLE stage.tmp_orders")

    created = create_temp()
    created >> load() >> drop_temp().as_teardown(setups=created)


temp_table_job()''',
'''A good run drops the table :: run().st["drop_temp"] == "success" and run().state == "success"
load fails: the table is still dropped :: run(fail={"load":"always"}).st["drop_temp"] == "success"
load fails: the run is marked failed :: run(fail={"load":"always"}).state == "failed" :: A plain all_done task at the end hides the failure. Use as_teardown.
create fails: nothing to drop :: run(fail={"create_temp":"always"}).st["drop_temp"] != "success" :: Tell the teardown which task is its setup.''',
"A run's state comes from its last tasks. A cleanup task with all_done succeeds and turns the run green, so the failure is hidden. A teardown is ignored for the run state, and it only runs if its setup ran.",
["You clear <code>load</code> in the UI. What else runs again? (The setup and the teardown.)", "Where do you use this on AWS? (EMR cluster on EC2, Redshift staging tables, locks.)"], 'dict(fail={"load": "always"})')

p("fail-fast", C, "M", 7, "Retry throttling, never retry bad data",
"The task <code>validate</code> has <code>retries=4</code>. It calls <code>check(file)</code>, which raises <code>TimeoutError</code> (worth retrying) or <code>ValueError</code> (wrong schema, retrying is pointless). Make the task fail <b>at once</b> on <code>ValueError</code>, and be <b>skipped</b> when <code>file</code> is empty.",
"<code>TimeoutError</code> వస్తే retry చేయాలి. Schema తప్పు (<code>ValueError</code>) అయితే retry వల్ల లాభం లేదు, వెంటనే fail అవ్వాలి: <code>AirflowFailException</code>. File ఖాళీ అయితే skip: <code>AirflowSkipException</code>.",
'''from airflow.sdk import dag, task
from airflow.sdk.exceptions import AirflowFailException, AirflowSkipException


def check(file: str):
    if file.endswith(".xls"):
        raise ValueError("expected csv")
    if file.startswith("slow"):
        raise TimeoutError("S3 is slow")


@dag(schedule=None, params={"file": "orders.csv"})
def validate_files():

    @task(retries=4)
    def validate(params=None):
        check(params["file"])      # change this

    validate()


validate_files()''',
["Catch only <code>ValueError</code>. Let <code>TimeoutError</code> pass through, and Airflow retries it.", "<code>raise AirflowFailException(...) from e</code> keeps the original error in the log."],
'''from airflow.sdk import dag, task
from airflow.sdk.exceptions import AirflowFailException, AirflowSkipException


def check(file: str):
    if file.endswith(".xls"):
        raise ValueError("expected csv")
    if file.startswith("slow"):
        raise TimeoutError("S3 is slow")


@dag(schedule=None, params={"file": "orders.csv"})
def validate_files():

    @task(retries=4)
    def validate(params=None):
        file = params["file"]
        if not file:
            raise AirflowSkipException("nothing to validate")
        try:
            check(file)
        except ValueError as e:
            raise AirflowFailException(f"{file}: {e}") from e

    validate()


validate_files()''',
'''A good file passes :: run().st["validate"] == "success"
A wrong schema fails on the first try :: (lambda r: r.st["validate"]=="failed" and r.tries["validate"]==1)(run(params={"file":"orders.xls"})) :: Raise AirflowFailException.
A timeout uses all the retries :: run(params={"file":"slow.csv"}).tries["validate"] == 5 :: Do not catch TimeoutError.
An empty name is skipped :: run(params={"file":""}).st["validate"] == "skipped" :: Raise AirflowSkipException.''',
"Retries are for problems that can fix themselves, like throttling. Bad data stays bad, so I fail at once and alert sooner instead of burning an hour of backoff.",
["How would you do this for all tasks in Airflow 3.3? (A retry policy.)", "Which boto3 errors are worth retrying?"], 'dict(params={"file": "slow.csv"})')

p("custom-sensor", C, "M", 7, "Write your own sensor",
"The vendor API returns a job status: <code>PENDING</code>, then <code>DONE</code> with a file path. Write <code>wait_for_export</code> as a Python sensor that checks every <b>60 seconds</b>, gives up after <b>1 hour</b>, frees the worker between checks, and hands the path to <code>load</code>.",
"Vendor job <code>DONE</code> అయ్యేవరకు ప్రతి 60 సెకన్లకు check చేసే sensor రాయండి. Checks మధ్యలో worker ఖాళీ అవ్వాలి: <code>mode=\"reschedule\"</code>. Path ని <code>PokeReturnValue</code> తో తర్వాతి task కి ఇవ్వండి.",
'''from airflow.sdk import dag, task, PokeReturnValue

_answers = iter([{"status": "PENDING"}, {"status": "PENDING"},
                 {"status": "DONE", "path": "s3://acme-landing/export/2026.csv"}])


def vendor_status() -> dict:            # pretend API call
    return next(_answers, {"status": "DONE", "path": "s3://acme-landing/export/2026.csv"})


@dag(schedule=None)
def vendor_export():

    # write wait_for_export

    @task
    def load(path: str):
        print("loading", path)


vendor_export()''',
["<code>@task.sensor(poke_interval=60, timeout=3600, mode=\"reschedule\")</code>", "Return <code>PokeReturnValue(is_done=..., xcom_value=...)</code>.", "<code>load(wait_for_export())</code>"],
'''from airflow.sdk import dag, task, PokeReturnValue

_answers = iter([{"status": "PENDING"}, {"status": "PENDING"},
                 {"status": "DONE", "path": "s3://acme-landing/export/2026.csv"}])


def vendor_status() -> dict:            # pretend API call
    return next(_answers, {"status": "DONE", "path": "s3://acme-landing/export/2026.csv"})


@dag(schedule=None)
def vendor_export():

    @task.sensor(poke_interval=60, timeout=3600, mode="reschedule")
    def wait_for_export() -> PokeReturnValue:
        r = vendor_status()
        return PokeReturnValue(is_done=r["status"] == "DONE", xcom_value=r.get("path"))

    @task
    def load(path: str):
        print("loading", path)

    load(wait_for_export())


vendor_export()''',
'''wait_for_export is a sensor :: type(T("wait_for_export")).__name__ == "_DSensor" :: Use @task.sensor.
Checks every 60 seconds, gives up after 1 hour :: T("wait_for_export").poke_interval == 60 and T("wait_for_export").timeout == 3600
Frees the worker between checks :: T("wait_for_export").mode == "reschedule"
load gets the path :: run().xcom["wait_for_export"] == "s3://acme-landing/export/2026.csv" and up("load") == {"wait_for_export"} :: Put the path in xcom_value.''',
"Reschedule mode gives the slot back between checks, which is fine for a one-minute interval. For hundreds of long waits I would write a deferrable operator with a trigger.",
["poke vs reschedule vs deferrable?", "Why is reschedule a poor choice for a 5-second interval?"])

p("assets", S, "M", 8, "Start the mart when both tables are fresh",
"Two DAGs, <code>ingest_orders</code> (hourly) and <code>ingest_customers</code> (daily), each with one task that updates an asset: <code>silver_orders</code> and <code>silver_customers</code>. A third DAG, <code>sales_mart</code>, must run when <b>both</b> have been updated. No sensors, no clock.",
"రెండు DAGs data ని update చేస్తాయి. మూడో DAG <code>sales_mart</code> టైమ్ ప్రకారం కాదు, <b>రెండు</b> data updates వచ్చాకే run అవ్వాలి. Producer లో <code>outlets=[...]</code>, consumer లో <code>schedule=(a & b)</code>.",
'''import pendulum
from airflow.sdk import dag, task, Asset

orders = Asset("silver_orders", uri="s3://acme-lake/silver/orders/")
customers = Asset("silver_customers", uri="s3://acme-lake/silver/customers/")

START = pendulum.datetime(2026, 12, 1, tz="UTC")

# write the three DAGs
''',
["A producer lists the asset on its task: <code>@task(outlets=[orders])</code>.", "The consumer uses the asset as its schedule.", "<code>(orders & customers)</code> means both. <code>|</code> means either one."],
'''import pendulum
from airflow.sdk import dag, task, Asset

orders = Asset("silver_orders", uri="s3://acme-lake/silver/orders/")
customers = Asset("silver_customers", uri="s3://acme-lake/silver/customers/")

START = pendulum.datetime(2026, 12, 1, tz="UTC")


@dag(schedule="@hourly", start_date=START, catchup=False)
def ingest_orders():
    @task(outlets=[orders])
    def write_orders():
        ...

    write_orders()


@dag(schedule="@daily", start_date=START, catchup=False)
def ingest_customers():
    @task(outlets=[customers])
    def write_customers():
        ...

    write_customers()


@dag(schedule=(orders & customers), start_date=START, catchup=False)
def sales_mart():
    @task
    def build():
        ...

    build()


ingest_orders()
ingest_customers()
sales_mart()''',
'''The three DAGs exist :: {"ingest_orders","ingest_customers","sales_mart"} <= set(dags)
ingest_orders updates silver_orders :: "silver_orders" in run(dags["ingest_orders"]).assets :: Add outlets=[orders] to the task.
ingest_customers updates silver_customers :: "silver_customers" in run(dags["ingest_customers"]).assets
One update is not enough for sales_mart :: not (all(a.name=="silver_orders" for a in dags["sales_mart"].schedule) if isinstance(dags["sales_mart"].schedule,(list,tuple)) and len(dags["sales_mart"].schedule)<2 else (False if isinstance(dags["sales_mart"].schedule,(list,tuple)) else dags["sales_mart"].schedule.ready({"silver_orders"}))) :: Use & (and), not | (or).
Both updates start sales_mart :: ({a.name for a in dags["sales_mart"].schedule}=={"silver_orders","silver_customers"}) if isinstance(dags["sales_mart"].schedule,(list,tuple)) else dags["sales_mart"].schedule.ready({"silver_orders","silver_customers"})
A failed load does not announce new data :: not run(dags["ingest_orders"], fail={"write_orders":"always"}).assets''',
"The producers don't know who reads their data. They only say it changed. That removes the guess of scheduling the mart an hour later and hoping the load is done.",
["Orders updates 5 times before customers updates once. How many mart runs? (One.)", "Does Airflow watch the S3 path? (No. Only a successful task, the API or a watcher creates the event.)", "Asset vs <code>TriggerDagRunOperator</code> vs <code>ExternalTaskSensor</code>?"])

p("window", S, "S", 9, "Hourly incremental load with no gaps",
"DAG <code>cdc_orders</code> runs at 5 minutes past every hour. Each run must own exactly the hour before it. Task <code>build_sql</code> returns this query: <code>SELECT * FROM orders WHERE updated_at &gt;= '&lt;start&gt;' AND updated_at &lt; '&lt;end&gt;'</code> with times like <code>2026-12-24 01:05:00</code>. If Airflow was down for 3 hours, the missed hours must be loaded automatically.",
"ప్రతి run కి ఒక గంట window సొంతం: start నుండి end వరకు, gap లేకుండా, overlap లేకుండా. దీనికి <code>CronDataIntervalTimetable</code> వాడాలి. Airflow 3 గంటలు down అయితే, <code>catchup=True</code> వల్ల ఆ missed runs తానే వస్తాయి.",
HEAD + '''from airflow.timetables.interval import CronDataIntervalTimetable


# schedule: 5 minutes past every hour, each run owns a window
def cdc_orders():

    @task
    def build_sql(data_interval_start=None, data_interval_end=None) -> str:
        ...

    build_sql()


cdc_orders()''',
["A plain cron string gives a window of zero length in Airflow 3.", "<code>CronDataIntervalTimetable(\"5 * * * *\", timezone=\"UTC\")</code>", "Use <code>>=</code> for the start and <code><</code> for the end, so no row is read twice."],
HEAD + '''from airflow.timetables.interval import CronDataIntervalTimetable


@dag(
    schedule=CronDataIntervalTimetable("5 * * * *", timezone="UTC"),
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=True,
    max_active_runs=1,
)
def cdc_orders():

    @task
    def build_sql(data_interval_start=None, data_interval_end=None) -> str:
        fmt = "%Y-%m-%d %H:%M:%S"
        return (
            "SELECT * FROM orders "
            f"WHERE updated_at >= '{data_interval_start.strftime(fmt)}' "
            f"AND updated_at < '{data_interval_end.strftime(fmt)}'"
        )

    build_sql()


cdc_orders()''',
'''Runs at minute 5 of every hour :: cron(dag.schedule) == "5 * * * *"
Each run owns a window :: getattr(dag.schedule, "interval", False) :: Use CronDataIntervalTimetable, a plain cron string has a zero-length window.
The window starts one hour before the run :: ">= '2026-12-24 01:05:00'" in run(date="2026-12-24T02:05:00").xcom["build_sql"]
The end is not included :: "< '2026-12-24 02:05:00'" in run(date="2026-12-24T02:05:00").xcom["build_sql"] and "<=" not in run(date="2026-12-24T02:05:00").xcom["build_sql"] :: Use < for the end, or a row on the boundary is loaded twice.
Missed hours are loaded later :: dag.catchup is True''',
"Interval semantics give every run its own window, closed at the start and open at the end. Windows touch but never overlap, and catchup fills an outage without any extra code.",
["A row is committed late with an old <code>updated_at</code>. How do you catch it?", "Why <code>max_active_runs=1</code>?"], 'dict(date="2026-12-24T02:05:00")')

p("params", S, "M", 8, "Reprocess any date range from the UI",
"DAG <code>reprocess</code>, manual only. Inputs: <code>table</code> (only orders, customers or payments), <code>start</code> and <code>end</code> dates. Task <code>days</code> returns every date from start to end (both included). Task <code>rebuild</code> runs once per date, at most <b>2 at a time</b>. Fail with a clear error if start is after end.",
"Manual గా run చేసే DAG. UI form లో table, start, end ఇస్తారు. <code>days</code> task ఆ రెండు dates మధ్య ఉన్న అన్ని రోజుల list ఇవ్వాలి, <code>rebuild</code> ప్రతి రోజుకి ఒకసారి run అవ్వాలి (ఒకేసారి 2 మాత్రమే).",
'''from datetime import date, timedelta
from airflow.sdk import dag, task, Param


@dag(
    schedule=None,
    params={
        "table": "orders",             # allow only the three tables
        "start": "2026-12-01",
        "end": "2026-12-03",
    },
)
def reprocess():

    @task
    def days(params=None) -> list[str]:
        ...

    # rebuild: one run per day


reprocess()''',
["<code>Param(\"orders\", type=\"string\", enum=[...])</code> gives a dropdown and rejects anything else.", "<code>date.fromisoformat(params[\"start\"])</code>, then add <code>timedelta(days=i)</code>.", "<code>rebuild.expand(day=days())</code>"],
'''from datetime import date, timedelta
from airflow.sdk import dag, task, Param


@dag(
    schedule=None,
    params={
        "table": Param("orders", type="string", enum=["orders", "customers", "payments"]),
        "start": Param("2026-12-01", type="string", format="date"),
        "end": Param("2026-12-03", type="string", format="date"),
    },
)
def reprocess():

    @task
    def days(params=None) -> list[str]:
        start, end = date.fromisoformat(params["start"]), date.fromisoformat(params["end"])
        if start > end:
            raise ValueError(f"start {start} is after end {end}")
        return [(start + timedelta(days=i)).isoformat() for i in range((end - start).days + 1)]

    @task(max_active_tis_per_dagrun=2)
    def rebuild(day: str, params=None):
        print(f"rebuilding {params['table']} for {day}")

    rebuild.expand(day=days())


reprocess()''',
'''It is manual only :: dag.schedule is None
Both end dates are included :: run().xcom["days"] == ["2026-12-01","2026-12-02","2026-12-03"] :: range((end - start).days + 1)
It works across months :: run(params={"start":"2026-11-29","end":"2026-12-02"}).xcom["days"] == ["2026-11-29","2026-11-30","2026-12-01","2026-12-02"]
rebuild runs once per day, 2 at a time :: run().maps.get("rebuild") == 3 and T("rebuild").max_active_tis_per_dagrun == 2
start after end fails :: run(params={"start":"2026-12-05","end":"2026-12-01"}).st["days"] == "failed" :: An empty list would skip everything and look fine.
An unknown table is rejected :: dag.params["table"].schema.get("enum") is not None and set(dag.params["table"].schema["enum"]) == {"orders","customers","payments"}''',
"Typed params give the support team a form instead of a code change. The enum also protects me: the table name goes into SQL, so I never accept free text there.",
["Backfill or a reprocess DAG: when do you use which?", "How do you trigger it on MWAA from a Lambda?"])

p("lookback", S, "M", 7, "Late data: rebuild the last 3 days every night",
"Orders can arrive up to 3 days late. DAG <code>late_orders</code> runs at 02:00 UTC. Task <code>partitions</code> returns the last 3 full days before the run date, oldest first. Task <code>rebuild</code> then overwrites each partition, <b>one at a time</b>.",
"Data 3 రోజుల వరకు late గా రావచ్చు. కాబట్టి ప్రతి రాత్రి గత 3 రోజుల partitions ని మళ్ళీ build చేయాలి, పాతది ముందు, ఒక్కొక్కటిగా. Iceberg commit conflict రాకుండా ఒకేసారి ఒకటే run అవ్వాలి.",
HEAD + '''

@dag(schedule="0 2 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def late_orders():

    @task
    def partitions(logical_date=None) -> list[str]:
        ...

    @task
    def rebuild(dt: str):
        print(f"INSERT OVERWRITE silver.orders PARTITION (dt='{dt}') ...")


late_orders()''',
["For the run on 24 Dec the answer is 21, 22, 23 Dec.", "<code>logical_date.subtract(days=n).to_date_string()</code>", "One at a time: <code>max_active_tis_per_dagrun=1</code>."],
HEAD + '''

@dag(schedule="0 2 * * *", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False,
     max_active_runs=1)
def late_orders():

    @task
    def partitions(logical_date=None) -> list[str]:
        return [logical_date.subtract(days=n).to_date_string() for n in (3, 2, 1)]

    @task(max_active_tis_per_dagrun=1)
    def rebuild(dt: str):
        print(f"INSERT OVERWRITE silver.orders PARTITION (dt='{dt}') ...")

    rebuild.expand(dt=partitions())


late_orders()''',
'''The last 3 full days, oldest first :: run().xcom["partitions"] == ["2026-12-21","2026-12-22","2026-12-23"]
It works across a month change :: run(date="2027-01-02T02:00:00").xcom["partitions"] == ["2026-12-30","2026-12-31","2027-01-01"]
rebuild runs for each day :: run().maps.get("rebuild") == 3
One partition at a time :: T("rebuild").max_active_tis_per_dagrun == 1 or T("rebuild").max_active_tis_per_dag == 1''',
"A small rolling window handles late rows without special logic, as long as each rebuild overwrites its partition. I choose the window from how late the data really is.",
["The window is 90 days. What now? (MERGE only the changed keys.)", "How do you tell downstream which partitions changed?"])

p("factory", X, "S", 9, "One factory, many DAGs",
"Given the <code>CONFIG</code> below, create one DAG per table: <code>ingest_orders</code>, <code>ingest_customers</code>, and so on, each with its own schedule and one Glue task <code>ingest</code> that passes <code>--table</code> and <code>--keys</code> (joined with commas). Tables with <code>enabled: False</code> get no DAG. Tag every DAG with <code>generated</code>.",
"Config లో ఉన్న ప్రతి table కి ఒక DAG తానే create అవ్వాలి. <code>enabled: False</code> అయితే DAG అవసరం లేదు. 200 tables ఉన్నా ఒకే file సరిపోతుంది. Config repo లోనే ఉండాలి, parse time లో S3 నుండి చదవకూడదు.",
'''import pendulum
from airflow.sdk import DAG
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator

CONFIG = [
    {"table": "orders", "schedule": "0 1 * * *", "keys": ["order_id"], "enabled": True},
    {"table": "order_items", "schedule": "0 2 * * *", "keys": ["order_id", "line_no"], "enabled": True},
    {"table": "customers", "schedule": "@hourly", "keys": ["customer_id"], "enabled": True},
    {"table": "legacy", "schedule": "@daily", "keys": ["id"], "enabled": False},
]

# create the DAGs
''',
["A plain <code>for</code> loop with <code>with DAG(...)</code> inside is enough.", "Skip a table with <code>continue</code>.", "<code>\",\".join(cfg[\"keys\"])</code>"],
'''import pendulum
from airflow.sdk import DAG
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator

CONFIG = [
    {"table": "orders", "schedule": "0 1 * * *", "keys": ["order_id"], "enabled": True},
    {"table": "order_items", "schedule": "0 2 * * *", "keys": ["order_id", "line_no"], "enabled": True},
    {"table": "customers", "schedule": "@hourly", "keys": ["customer_id"], "enabled": True},
    {"table": "legacy", "schedule": "@daily", "keys": ["id"], "enabled": False},
]


def build_dag(cfg: dict) -> DAG:
    with DAG(
        dag_id=f"ingest_{cfg['table']}",
        schedule=cfg["schedule"],
        start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
        catchup=False,
        tags=["generated"],
    ) as dag:
        GlueJobOperator(
            task_id="ingest",
            job_name="generic_ingest",
            script_args={"--table": cfg["table"], "--keys": ",".join(cfg["keys"])},
            deferrable=True,
        )
    return dag


for cfg in CONFIG:
    if cfg["enabled"]:
        globals()[f"ingest_{cfg['table']}"] = build_dag(cfg)''',
'''There are three DAGs, none for legacy :: set(dags) == {"ingest_orders","ingest_order_items","ingest_customers"}
Each has its own schedule :: cron(dags["ingest_orders"].schedule)=="0 1 * * *" and cron(dags["ingest_customers"].schedule)=="0 * * * *"
Glue gets the right table in every DAG :: all(run(dags["ingest_"+x]).calls[0]["args"]["--table"]==x for x in ("orders","order_items","customers")) :: If all DAGs use the last table, a function is reading the loop variable too late.
Keys are joined with commas :: run(dags["ingest_order_items"]).calls[0]["args"]["--keys"] == "order_id,line_no"
All are tagged generated :: all("generated" in x.tags for x in dags.values())''',
"One tested factory replaces hundreds of copies. The config sits in Git beside the code, so parsing stays fast and a new table is a one-line pull request.",
["Why not read the config from S3 or DynamoDB at the top of the file?", "One bad entry breaks every generated DAG. How do you limit that?", "Factory of DAGs or one DAG with mapping?"])

p("operator", X, "S", 9, "Write a custom operator",
"Write <code>S3MinFilesOperator(bucket, prefix, min_files=1)</code>. It counts the objects under <code>prefix</code>, fails <b>without retrying</b> when there are fewer than <code>min_files</code>, and returns the count. <code>prefix</code> must accept templates like <code>{{ ds }}</code>. Use it in DAG <code>file_check</code>, task <code>check_files</code>, with prefix <code>orders/dt={{ ds }}/</code> and at least 2 files.",
"మీ సొంత operator రాయండి. మూడు విషయాలు ముఖ్యం: <code>super().__init__(**kwargs)</code>, <code>execute(self, context)</code>, ఇంకా <code>template_fields</code>. <code>template_fields</code> లో పెట్టకపోతే <code>{{ ds }}</code> అలాగే text గా ఉండిపోతుంది.",
'''import pendulum
from airflow.sdk import dag, BaseOperator
from airflow.sdk.exceptions import AirflowFailException
from airflow.providers.amazon.aws.hooks.s3 import S3Hook


class S3MinFilesOperator(BaseOperator):
    ...


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def file_check():
    ...


file_check()''',
["<code>template_fields = (\"prefix\",)</code>. The comma matters: without it you have a string, not a tuple.", "Give each template field an attribute with the same name in <code>__init__</code>.", "<code>S3Hook().list_keys(bucket_name=..., prefix=...)</code>"],
'''import pendulum
from airflow.sdk import dag, BaseOperator
from airflow.sdk.exceptions import AirflowFailException
from airflow.providers.amazon.aws.hooks.s3 import S3Hook


class S3MinFilesOperator(BaseOperator):
    template_fields = ("prefix",)

    def __init__(self, *, bucket: str, prefix: str, min_files: int = 1, aws_conn_id: str = "aws_default", **kwargs):
        super().__init__(**kwargs)
        self.bucket = bucket
        self.prefix = prefix
        self.min_files = min_files
        self.aws_conn_id = aws_conn_id

    def execute(self, context) -> int:
        hook = S3Hook(aws_conn_id=self.aws_conn_id)      # created here, not in __init__
        keys = hook.list_keys(bucket_name=self.bucket, prefix=self.prefix) or []
        self.log.info("found %s files under %s", len(keys), self.prefix)
        if len(keys) < self.min_files:
            raise AirflowFailException(f"expected {self.min_files} files, found {len(keys)}")
        return len(keys)


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def file_check():
    S3MinFilesOperator(
        task_id="check_files",
        bucket="acme-landing",
        prefix="orders/dt={{ ds }}/",
        min_files=2,
        retries=3,
    )


file_check()''',
'''The prefix is a template field :: "prefix" in T("check_files").template_fields and isinstance(T("check_files").template_fields,(tuple,list))
Two files pass and the count is returned :: run(s3=["s3://acme-landing/orders/dt=2026-12-24/a","s3://acme-landing/orders/dt=2026-12-24/b"]).xcom["check_files"] == 2 :: Is {{ ds }} rendered? Look at the log.
One file fails :: run(s3=["s3://acme-landing/orders/dt=2026-12-24/a"]).st["check_files"] == "failed"
It does not retry :: run(s3=[]).tries["check_files"] == 1 :: Raise AirflowFailException.
S3 is not called in __init__ :: "S3Hook(" not in src.split("def execute")[0].split("class S3MinFilesOperator")[1] :: __init__ runs on every parse. Create the hook in execute.''',
"__init__ runs every time the file is parsed, so it only stores values. Real work belongs in execute. template_fields is what makes the prefix accept the run date.",
["Operator vs a plain <code>@task</code>: when is a class worth it?", "How would you make this operator deferrable?", "How do you unit test it without AWS?"], 'dict(s3=["s3://acme-landing/orders/dt=2026-12-24/a","s3://acme-landing/orders/dt=2026-12-24/b"])')

p("fix-dag", X, "S", 10, "Debug round: fix this DAG",
"This DAG was rejected in code review. It has <b>six</b> problems: some stop it from loading in Airflow 3, others give wrong data or slow the platform down. Fix them all. Keep the task ids <code>extract</code> and <code>load</code>.",
"ఈ DAG లో <b>ఆరు</b> తప్పులు ఉన్నాయి. కొన్ని Airflow 3 లో load అవ్వనివ్వవు, కొన్ని తప్పు data ఇస్తాయి. అన్నీ fix చేయండి. చూడాల్సినవి: schedule argument, start_date, top-level code, now(), append, dependency.",
'''import datetime
import pendulum
from airflow.sdk import dag, task, Variable

BUCKET = Variable.get("bucket", default="acme-raw")


@dag(schedule_interval="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=True)
def broken():

    @task
    def extract() -> str:
        today = datetime.date.today().isoformat()
        return f"s3://{BUCKET}/orders/dt={today}/"

    @task(retries=0)
    def load(path: str) -> str:
        return f"INSERT INTO silver.orders SELECT * FROM '{path}'"

    extract()
    load("s3://acme-raw/orders/")


broken()''',
["Airflow 3 removed <code>schedule_interval</code>.", "<code>Variable.get</code> at the top of the file runs on every parse. Read it inside the task.", "<code>date.today()</code> is wrong for reruns. Use the run's <code>ds</code>.", "A blind INSERT doubles the rows on retry. Delete the day first, or MERGE.", "<code>load</code> does not use the result of <code>extract</code>, so there is no dependency."],
'''import pendulum
from airflow.sdk import dag, task, Variable


@dag(schedule="@daily", start_date=pendulum.datetime(2026, 12, 1, tz="UTC"), catchup=False)
def broken():

    @task(retries=2)
    def extract(ds=None) -> str:
        bucket = Variable.get("bucket", default="acme-raw")
        return f"s3://{bucket}/orders/dt={ds}/"

    @task(retries=2)
    def load(path: str, ds=None) -> str:
        return (
            f"DELETE FROM silver.orders WHERE dt = '{ds}'; "
            f"INSERT INTO silver.orders SELECT * FROM '{path}'"
        )

    load(extract())


broken()''',
'''1. It loads in Airflow 3 and runs daily :: dag is not None and cron(dag.schedule) is not None :: schedule_interval is now schedule.
2. No Variable.get while the file is parsed :: not world.parse_var :: Move Variable.get inside extract.
3. A rerun of an old day reads that day :: "2026-12-05" in run(date="2026-12-05T00:00:00").xcom["extract"] :: Use ds.
4. load waits for extract and uses its path :: up("load") == {"extract"} and "dt=2026-12-24" in run().xcom["load"] :: load(extract())
5. The load is safe to repeat :: any(w in run().xcom["load"].upper() for w in ("DELETE","MERGE","OVERWRITE")) :: Remove the day before you insert, or use MERGE.
6. Old days are not created and load can retry :: dag.catchup is False and T("load").retries >= 1''',
"I read a DAG in this order: does it load, is parsing cheap, is every date taken from the run, are the dependencies real, and is each write safe to repeat.",
["Which of these would <code>ruff --select AIR3</code> find? (Only the first.)", "Write a pytest that would have caught the missing dependency."])

p("pagination", X, "S", 9, "Pull a paged API without losing your place",
"Write <code>pull_all(fetch, save, max_retries=3)</code>. <code>fetch(cursor)</code> returns <code>{\"rows\": [...], \"next\": cursor or None}</code> and can raise <code>TimeoutError</code>. Save each page with <code>save(page_no, rows)</code> (page numbers start at 0), skip empty pages, retry a failed page up to <code>max_retries</code> times without starting over, and return the total number of rows.",
"API లో data pages గా వస్తుంది. ప్రతి page ని save చేస్తూ, <code>next</code> cursor తో ముందుకి వెళ్ళాలి. ఒక page fail అయితే ఆ page మాత్రమే retry చేయాలి, మొదటి నుండి కాదు. చివరికి మొత్తం rows count return చేయాలి.",
'''def pull_all(fetch, save, max_retries=3) -> int:
    ...
''',
["Loop until <code>next</code> is <code>None</code>. The first cursor is <code>None</code> too.", "Put the retry loop around the <code>fetch</code> call only.", "After the last allowed retry, raise the error again so Airflow sees a failure."],
'''def pull_all(fetch, save, max_retries=3) -> int:
    cursor, page_no, total = None, 0, 0
    while True:
        for attempt in range(max_retries + 1):
            try:
                body = fetch(cursor)
                break
            except TimeoutError:
                if attempt == max_retries:
                    raise                      # let Airflow mark the try as failed
                # in real code: time.sleep(2 ** attempt)
        if body["rows"]:
            save(page_no, body["rows"])
            page_no += 1
            total += len(body["rows"])
        cursor = body["next"]
        if cursor is None:
            return total
''',
'''It reads every page :: (lambda out: ns["pull_all"](lambda c: {None:{"rows":[1,2],"next":"a"},"a":{"rows":[3],"next":"b"},"b":{"rows":[4,5],"next":None}}[c], lambda n,r: out.append((n,r)))==5 and out==[(0,[1,2]),(1,[3]),(2,[4,5])])([])
An empty page is not saved :: (lambda out: ns["pull_all"](lambda c: {None:{"rows":[],"next":"a"},"a":{"rows":[3],"next":None}}[c], lambda n,r: out.append(n))==1 and len(out)==1)([])
A failed page is retried, not the whole pull :: (lambda seen,out: (ns["pull_all"](lambda c: (seen.append(c), (_ for _ in ()).throw(TimeoutError()) if c=="a" and seen.count("a")<3 else {None:{"rows":[1],"next":"a"},"a":{"rows":[2],"next":None}}[c])[1], lambda n,r: out.append(n)), seen.count(None)==1 and out==[0,1])[1])([],[]) :: Retry only the fetch of the current cursor.
It gives up after max_retries :: (lambda n: (lambda f: f)(None) is None and (lambda calls: ([exec("try:\\n    F(lambda c: (calls.append(1), (_ for _ in ()).throw(TimeoutError()))[1], lambda n, r: None, max_retries=2)\\nexcept TimeoutError:\\n    calls.append('raised')", {"F": ns["pull_all"], "calls": calls})], calls==[1,1,1,"raised"])[1])([]))(0) :: 1 first try + max_retries, then raise.''',
"Retrying inside the loop keeps my place, so a timeout on page 90 doesn't cost me 89 pages. If it still fails I raise, and Airflow's own retry takes over.",
["The task dies on page 90. How do you resume from there? (Save the cursor: in S3, or in the 3.3 task state store.)", "Where does the pool fit in?"], real=False)

p("topo-sort", X, "S", 10, "Plain Python: order the tasks, find a cycle",
"A favourite question at senior level: build a tiny scheduler. Write <code>run_order(deps)</code>. <code>deps</code> maps each task to the list of tasks it waits for. Return the tasks in <b>waves</b>: each wave holds everything that can run at the same time, sorted by name. Raise <code>ValueError</code> if there is a cycle.",
"చిన్న scheduler రాయండి. ప్రతి task దేని కోసం wait చేస్తుందో ఇస్తారు. ఒకేసారి run అవ్వగల tasks ని ఒక <b>wave</b> గా ఇవ్వండి. ఏ task కూడా run అవ్వలేని పరిస్థితి వస్తే cycle ఉన్నట్టు, <code>ValueError</code> ఇవ్వండి. (Kahn's algorithm)",
'''def run_order(deps: dict[str, list[str]]) -> list[list[str]]:
    # run_order({"load": ["clean"], "clean": ["extract"], "extract": []})
    # -> [["extract"], ["clean"], ["load"]]
    ...
''',
["A task is ready when everything it waits for is done.", "Repeat: collect all ready tasks, add them as a wave, mark them done.", "If nothing is ready but tasks are left, there is a cycle.", "A task can appear only inside a list. Add it with no dependencies."],
'''def run_order(deps: dict[str, list[str]]) -> list[list[str]]:
    waiting = {t: set(ups) for t, ups in deps.items()}
    for ups in deps.values():
        for u in ups:
            waiting.setdefault(u, set())       # tasks named only as an upstream

    done, waves = set(), []
    while waiting:
        ready = sorted(t for t, ups in waiting.items() if ups <= done)
        if not ready:
            raise ValueError(f"cycle between: {sorted(waiting)}")
        waves.append(ready)
        done.update(ready)
        for t in ready:
            del waiting[t]
    return waves
''',
'''A simple chain :: ns["run_order"]({"load":["clean"],"clean":["extract"],"extract":[]}) == [["extract"],["clean"],["load"]]
Parallel tasks share a wave :: ns["run_order"]({"a":[],"b":["a"],"c":["a"],"d":["b","c"]}) == [["a"],["b","c"],["d"]]
A task named only as an upstream :: ns["run_order"]({"b":["a"]}) == [["a"],["b"]] :: Add missing tasks with no dependencies.
An empty DAG :: ns["run_order"]({}) == []
A cycle raises ValueError :: (lambda g: ([exec("try:\\n    F({'a':['b'],'b':['a']})\\nexcept ValueError:\\n    g.append(1)", {"F": ns["run_order"], "g": g})], g==[1])[1])([])''',
"It is Kahn's algorithm: take everything with no open dependency, mark it done, repeat. If nothing is ready and tasks are left, there's a cycle. Airflow does the same check when it loads a DAG.",
["What is the time complexity? How do you get to O(V + E)?", "Add a limit of N tasks per wave (that is <code>parallelism</code>)."], real=False)

p("capstone", X, "S", 20, "Mini project: the full lakehouse pipeline",
"Build <code>orders_lakehouse</code>, daily at 02:00 UTC, no old runs, one run at a time:<br>1. <code>wait</code>: the <code>_SUCCESS</code> marker at <code>s3://acme-landing/orders/dt=&lt;run date&gt;/_SUCCESS</code><br>2. <code>to_silver</code>: Glue job <code>orders_to_silver</code> with <code>--run_date</code><br>3. <code>dq_check</code>: a Python task that receives the row count from <code>get_count</code> and fails at once, without a retry, when it is 0<br>4. <code>to_gold</code>: Athena MERGE into <code>gold.orders_daily</code>; its success updates the asset <code>gold_orders</code><br>5. <code>optimize</code>: Athena OPTIMIZE of <code>silver.orders</code>, after the silver load, in parallel with the check<br>All tasks retry twice, and a failure sends an SNS alert.",
"మొత్తం pipeline ఒకే DAG లో: file కోసం wait → Glue → row count check → Athena MERGE → asset update. <code>optimize</code> parallel గా run అవ్వాలి. ఇది interview లో అడిగే పూర్తి design question, ముందు మీరే రాసి చూడండి.",
'''import pendulum
from airflow.sdk import dag, task, Asset
from airflow.sdk.exceptions import AirflowFailException
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.providers.amazon.aws.operators.athena import AthenaOperator
from airflow.providers.amazon.aws.notifications.sns import SnsNotifier

TOPIC = "arn:aws:sns:us-east-1:123456789012:data-alerts"


def orders_lakehouse():

    @task
    def get_count() -> int:
        return 1840          # pretend this comes from Athena

    ...


orders_lakehouse()''',
["Start with the DAG arguments and <code>default_args</code>, then one task at a time. Press Check often.", "<code>dq_check(get_count())</code> sets that dependency. You still need <code>to_silver >> count</code>.", "Operators take <code>outlets=[Asset(\"gold_orders\")]</code> too.", "A clean ending: <code>wait >> to_silver >> [count, optimize]</code> and <code>checked >> to_gold</code>."],
'''import pendulum
from airflow.sdk import dag, task, Asset
from airflow.sdk.exceptions import AirflowFailException
from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.providers.amazon.aws.operators.athena import AthenaOperator
from airflow.providers.amazon.aws.notifications.sns import SnsNotifier

TOPIC = "arn:aws:sns:us-east-1:123456789012:data-alerts"
alert = SnsNotifier(target_arn=TOPIC, message="{{ ti.dag_id }}.{{ ti.task_id }} failed: {{ ti.log_url }}")
ATHENA = {"output_location": "s3://acme-athena-results/", "deferrable": True}


@dag(
    schedule="0 2 * * *",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=False,
    max_active_runs=1,
    default_args={"retries": 2, "on_failure_callback": alert},
    tags=["lakehouse", "orders"],
)
def orders_lakehouse():
    wait = S3KeySensor(
        task_id="wait",
        bucket_name="acme-landing",
        bucket_key="orders/dt={{ ds }}/_SUCCESS",
        timeout=4 * 3600,
        deferrable=True,
    )
    to_silver = GlueJobOperator(
        task_id="to_silver",
        job_name="orders_to_silver",
        script_args={"--run_date": "{{ ds }}"},
        deferrable=True,
    )

    @task
    def get_count() -> int:
        return 1840          # pretend this comes from Athena

    @task
    def dq_check(rows: int):
        if rows == 0:
            raise AirflowFailException("no rows in silver.orders")

    to_gold = AthenaOperator(
        task_id="to_gold",
        database="gold",
        query="""
            MERGE INTO gold.orders_daily t
            USING (SELECT order_date, sum(amount) AS revenue FROM silver.orders
                   WHERE order_date = DATE '{{ ds }}' GROUP BY order_date) s
            ON t.order_date = s.order_date
            WHEN MATCHED THEN UPDATE SET revenue = s.revenue
            WHEN NOT MATCHED THEN INSERT (order_date, revenue) VALUES (s.order_date, s.revenue)
        """,
        outlets=[Asset("gold_orders")],
        **ATHENA,
    )
    optimize = AthenaOperator(
        task_id="optimize",
        database="silver",
        query="OPTIMIZE silver.orders REWRITE DATA USING BIN_PACK WHERE order_date = DATE '{{ ds }}'",
        **ATHENA,
    )

    count = get_count()
    checked = dq_check(count)
    wait >> to_silver >> [count, optimize]
    checked >> to_gold


orders_lakehouse()''',
'''DAG settings: 02:00, no catchup, one run at a time :: cron(dag.schedule)=="0 2 * * *" and dag.catchup is False and dag.max_active_runs==1
All six tasks exist :: {"wait","to_silver","get_count","dq_check","to_gold","optimize"} <= set(dag.tasks)
Glue waits for the marker of the run date :: run(s3=[]).st["to_silver"]=="upstream_failed" and run(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"]).st["to_silver"]=="success"
The count is taken after the silver load :: "to_silver" in up("get_count") :: Without this the count can run before the data exists.
Zero rows stop the pipeline at once :: ns.__class__ is dict and up("dq_check")=={"get_count"} and "AirflowFailException" in src.split("def dq_check")[1]
gold runs only after the check :: "dq_check" in up("to_gold")
optimize is parallel to the check :: up("optimize")=={"to_silver"}
gold uses MERGE and the run date :: (lambda q: "MERGE" in q.upper() and "2026-12-24" in q)([c for c in run(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"]).calls if c["task"]=="to_gold"][0]["sql"])
gold announces its asset :: "gold_orders" in run(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"]).assets
Two retries and an alert everywhere :: all(t.retries==2 and t.on_failure_callback for t in dag.tasks.values())
Waits do not hold workers :: T("wait").deferrable and T("to_silver").deferrable''',
"I'd say it as a story: wait for a marker, transform in Glue, stop bad data at a gate, MERGE into gold so reruns are safe, then announce the asset so the marts start by themselves. Airflow only gives orders. Glue and Athena do the work.",
["OPTIMIZE and a second writer touch the same Iceberg table. What can go wrong?", "The file is 5 hours late. Walk me through what happens.", "How do you deploy this to MWAA?"], 'dict(s3=["s3://acme-landing/orders/dt=2026-12-24/_SUCCESS"])')
