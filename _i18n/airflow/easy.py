# Easy version of each lesson: idea, story, Telugu, one check question, and an animated scene.
# scene = (nodes, edges, steps). nodes "id:Label|small text@col,row"; edges "a>b"; steps "caption | id=state ... | a>b:label"
# states: w waiting, q queued, r running, ok, no failed, sk skipped, rt retry, df deferred, hi highlight
E = {}
def L(id, idea, story, te, q, scene=None, trap=None): E[id] = dict(idea=idea, story=story, te=te, q=q, scene=scene, trap=trap)

L("versions", "Learn Airflow 3. Run 3.3.1 on MWAA. Know what changed from 2.x.",
"Many companies still run Airflow 2.x, so interviewers ask both \"what is new in 3\" and \"how would you migrate\". Amazon MWAA is always a little behind the open-source release, so the version you can use at work is MWAA's version, not the newest one.",
"Airflow 3 నేర్చుకోండి. MWAA లో ఇప్పుడు 3.3.1 ఉంది. చాలా companies ఇంకా 2.x వాడుతున్నాయి, అందుకే interview లో \"3 లో కొత్తగా ఏముంది\", \"ఎలా migrate చేస్తారు\" అని రెండూ అడుగుతారు.",
("Open source has a newer Airflow than MWAA. Which one do you develop on at work?", ["The newest open-source one", "The version your MWAA environment runs", "2.7, to be safe"], 1, "Code that uses a newer feature will not load on MWAA."))

L("orchestration", "An orchestrator decides <b>what runs, in what order, when, and what to do when it fails</b>. It does not process the data.",
"You already do this by hand when you write a Step Functions state machine: file arrives, then Glue, then Athena, then an SNS message. Airflow does the same job for hundreds of pipelines, with schedules, retries, reruns of old days and one screen to see it all.",
"Orchestrator అంటే పని చేసేవాడు కాదు, పని చేయించేవాడు: ఏది, ఏ order లో, ఎప్పుడు run అవ్వాలి, fail అయితే ఏం చేయాలి. మీరు Step Functions లో file → Glue → Athena → SNS అని రాస్తారు కదా, Airflow అదే పని వందల pipelines కి చేస్తుంది.",
("Who transforms 500 GB of orders in a good Airflow pipeline?", ["An Airflow worker", "Glue or EMR, started by Airflow", "The scheduler"], 1, "Airflow gives the order and waits. The heavy work runs in Glue, EMR, Athena or Redshift."),
("a:Airflow|the planner@0,1;s:S3 file|has it arrived?@1,0;g:Glue|transform@1,1;t:Athena|check@1,2;n:SNS|tell people@2,1", "a>s;a>g;a>t;a>n",
["At 02:00 Airflow wakes up. It owns no data. | a=hi |", "It asks S3: is the file there? | s=r | a>s:file?", "Yes. Now it tells Glue to start the job, and waits. | s=ok g=r | a>g:start job", "Glue did the heavy work. Airflow only sees \"succeeded\". | g=ok | ", "Next it asks Athena to check the row count. | t=r | a>t:run SQL", "All good, so it sends the message. If a step had failed, it would retry that step only. | t=ok n=ok | a>n:done"]))

L("why-airflow", "Airflow = your pipeline written as <b>a Python file</b>.",
"Before Airflow, pipelines lived in cron, in XML or in a drag-and-drop tool. As Python they live in Git: you can review them, test them, and create 200 similar pipelines with a loop. Airbnb built it in 2014 and it is now an Apache project.",
"Airflow లో pipeline అంటే ఒక Python file. కాబట్టి Git లో పెట్టొచ్చు, review చేయొచ్చు, test చేయొచ్చు, ఒక loop తో 200 pipelines తయారు చేయొచ్చు. Airbnb 2014 లో మొదలుపెట్టింది.",
("What does \"workflows as code\" give you that a drag-and-drop tool doesn't?", ["Faster Spark jobs", "Review, tests and loops", "Cheaper S3"], 1, "The pipeline is a file in Git, so normal software practice applies."))

L("who-uses", "It is the orchestrator most job descriptions name, and every big cloud sells a managed version.",
"The same tool runs ETL, dbt, machine learning and now document pipelines for GenAI. For you the useful part is this: the skill moves with you between MWAA, Google's managed Airflow and self-hosted setups.",
"చాలా job descriptions లో Airflow ఉంటుంది. AWS లో MWAA, Google లో కూడా managed Airflow ఉంది. కాబట్టి ఒకసారి నేర్చుకుంటే ఏ company లోనైనా పనికొస్తుంది.",
("Which of these is NOT a normal Airflow job?", ["Nightly lakehouse load", "Refreshing documents for a RAG system", "Fraud check within 50 ms of a card swipe"], 2, "Airflow starts tasks in seconds. Millisecond work belongs to streaming systems."))

L("pros-cons", "Great for scheduled batch work with many steps. Wrong for streaming, and wasteful for one tiny job.",
"In an interview, never give only benefits. Say one real pain and how you handle it: a provisioned MWAA environment costs money while idle, so for two small workflows you would pick Step Functions or MWAA Serverless.",
"Interview లో కేవలం మంచి మాత్రమే చెప్పకండి. ఒక drawback చెప్పి, దాన్ని ఎలా handle చేస్తారో చెప్పండి. ఉదాహరణ: MWAA environment idle గా ఉన్నా bill వస్తుంది, చిన్న పనికి Step Functions లేదా MWAA Serverless సరిపోతుంది.",
("Two small AWS-only workflows run once a day. The cheapest sensible choice?", ["A large MWAA environment", "Step Functions or MWAA Serverless", "Airflow on EC2"], 1, "Both cost nothing while idle."))

L("alternatives", "Step Functions reacts to <b>events</b>. Airflow owns <b>schedules, history and reruns</b>.",
"You use Step Functions at work, so compare from there. An API call that starts four Lambdas: Step Functions. Three hundred nightly pipelines where someone will ask \"rerun last week\": Airflow. Many teams use both, and Airflow starts the state machine as one task.",
"మీకు Step Functions తెలుసు. Event వస్తే వెంటనే run అవ్వాల్సినవి: Step Functions. రోజూ schedule లో run అయ్యి, \"గత వారం మళ్ళీ run చెయ్యి\" అని అడిగేవి: Airflow. రెండూ కలిపి కూడా వాడొచ్చు.",
("\"Rerun the last 30 days\" is one command in…", ["Step Functions", "Airflow", "Glue Workflows"], 1, "Backfill is built into Airflow. In Step Functions you script 30 executions yourself."))

L("vocab", "DAG = the recipe. DAG run = cooking it on one day. Task = a step. Task instance = that step on that day.",
"Step Functions words map almost one to one: state machine → DAG, execution → DAG run, state → task. <b>Operator</b> is the type of step (run Glue, run SQL), <b>sensor</b> is a step that waits, <b>hook</b> is the client that talks to a service.",
"DAG = వంట recipe. DAG run = ఒక రోజు ఆ వంట చేయడం. Task = ఒక step. Task instance = ఆ రోజు ఆ step. Step Functions తో పోలిస్తే: state machine → DAG, execution → DAG run, state → task.",
("<code>run_glue</code> failed on 7 November but passed on 8 November. What failed?", ["The DAG", "One task instance", "The operator"], 1, "The task is the definition. The task instance is one execution of it."),
("d:DAG|daily_sales@0,1;r1:Run 7 Nov|@1,0;r2:Run 8 Nov|@1,2;t1:run_glue|7 Nov@2,0;t2:run_glue|8 Nov@2,2", "d>r1;d>r2;r1>t1;r2>t2",
["The DAG is only the recipe. Nothing is cooked yet. | d=hi |", "On 7 Nov the scheduler makes a DAG run from it. | r1=r | d>r1", "Inside it, run_glue becomes a task instance. It fails. | r1=no t1=no | r1>t1", "On 8 Nov the same recipe makes a new run. | r2=r | d>r2", "Its own task instance succeeds. Same task, two instances, two logs. | r2=ok t2=ok | r2>t2"]))

L("architecture", "Six parts. The <b>scheduler</b> decides, <b>workers</b> do, the <b>database</b> remembers, the <b>API server</b> connects them.",
"Think of a restaurant. The DAG processor reads the recipes. The scheduler is the manager who says \"table 5, now\". The queue is the order rail. Workers are the cooks. The metadata database is the order book. The triggerer is one person who watches all the ovens, so the cooks don't stand and wait.",
"Restaurant అనుకోండి. DAG processor recipes చదువుతుంది. Scheduler = manager, ఏది ఎప్పుడు చేయాలో చెప్తాడు. Queue = order slips. Workers = cooks. Metadata DB = order book. Triggerer = అన్ని ovens ని చూసే ఒక వ్యక్తి, కాబట్టి cooks ఖాళీగా నిలబడక్కర్లేదు.",
("In Airflow 3, how does a worker save \"I succeeded\"?", ["It writes to the database directly", "It calls the API server", "It writes a file to S3"], 1, "Workers never touch the database in Airflow 3. That is the biggest design change."),
("p:DAG processor|reads files@0,0;d:Metadata DB|remembers@1,0;s:Scheduler|decides@0,1;q:Queue|SQS on MWAA@1,1;w:Worker|runs the task@2,1;a:API server|UI + reports@2,0;t:Triggerer|watches waits@2,2", "p>d;s>d;s>q;q>w;w>a;a>d;w>t",
["You save a DAG file. The DAG processor reads it. | p=r | ", "It stores the parsed DAG in the database. | p=ok d=hi | p>d:DAG", "It is 02:00. The scheduler sees that a run is due and a task is ready. | s=r | s>d:due?", "It puts the task on the queue. The task is now \"queued\". | s=ok q=q | s>q:task", "A free worker picks it up: \"running\". | q=ok w=r | q>w:task", "Long wait for Glue? The worker hands the wait to the triggerer and is free again. | w=df t=r | w>t:wait", "Done. The worker reports to the API server, never to the database directly. | w=ok t=ok a=r | w>a:success", "The API server saves it and the UI turns green. | a=ok | a>d:success"]))

L("dag-anatomy", "A DAG file has four parts: <b>imports, settings, tasks, order</b>. The file is read again and again, so keep the top of it light.",
"Airflow reads your file every few minutes, all day, only to learn the shape of the DAG. Anything at the top of the file runs each time. If you call an API there, you call it thousands of times a day. Put real work inside a task.",
"DAG file లో 4 భాగాలు: imports, settings, tasks, order. Airflow ఈ file ని కొన్ని నిమిషాలకోసారి మళ్ళీ మళ్ళీ చదువుతుంది. కాబట్టి file పైభాగంలో API calls, S3 reads పెట్టకండి, task లోపల పెట్టండి.",
("You put <code>requests.get(...)</code> at the top of a DAG file. When does it run?", ["Once a day with the DAG", "Every time the file is parsed", "Never"], 1, "Top-level code runs on every parse, even when the DAG is paused."),
("f:DAG file|top level@0,0;k:Inside a task|def extract()@0,1;p:DAG processor|every few minutes@1,0;w:Worker|once per run@1,1;x:Vendor API|@2,0", "p>f;w>k;p>x;w>x",
["The DAG processor reads the file to learn its shape. | p=r f=hi | p>f:read", "A few minutes later it reads it again. And again. All day. | | p>f:read", "If the API call is at the top of the file, every read calls the vendor. | x=no | p>x:call!", "Move the call inside a task. | p=ok f=ok x=w k=hi | ", "Now it runs once per DAG run, on a worker. | w=r x=ok | w>x:1 call"]),
"<code>start_date=datetime.now()</code> moves on every parse, so the schedule never settles. Use a fixed date.")

L("operators", "Operators <b>do</b>. Sensors <b>wait</b>. Hooks <b>connect</b>.",
"<code>GlueJobOperator</code> is a ready-made step: give it a job name and it starts the job and waits. <code>S3KeySensor</code> waits for a file. Both use a hook inside, which is a small wrapper around boto3 with your connection. When no operator fits, use the hook in your own <code>@task</code>.",
"Operator = పని చేస్తుంది (Glue job start). Sensor = wait చేస్తుంది (S3 file కోసం). Hook = service తో connect అవుతుంది (boto3 లాగా). మీకు కావాల్సిన operator లేకపోతే, <code>@task</code> లో hook వాడండి.",
("You need to call a boto3 method that has no operator. What do you write?", ["A new Airflow release", "A <code>@task</code> that uses a hook", "A sensor"], 1, "<code>S3Hook().get_conn()</code> gives you the boto3 client with Airflow's credentials."))

L("lifecycle", "A task moves through states: scheduled → queued → running → success. The state tells you <b>where to look</b> when something is stuck.",
"Learn it as three questions. Stuck in <b>scheduled</b>: a limit is full (pool, max active tasks). Stuck in <b>queued</b>: no free worker. <b>Upstream failed</b>: it never ran, so look at the task before it.",
"State చూస్తే problem ఎక్కడుందో తెలుస్తుంది. <b>scheduled</b> లో ఆగితే: pool లేదా limit నిండింది. <b>queued</b> లో ఆగితే: worker ఖాళీ లేదు. <b>upstream_failed</b>: ఇది run అవ్వలేదు, దీని ముందు task చూడండి.",
("Forty tasks sit in \"queued\" on MWAA for 20 minutes. First guess?", ["A bug in the DAG", "Workers are full or at the maximum", "Wrong cron"], 1, "Queued means the scheduler is done and nobody has picked the task up."),
("a:scheduled|ready to go@0,0;b:queued|on the queue@1,0;c:running|on a worker@2,0;d:up for retry|waiting 5 min@1,1;e:success|@3,0;f:failed|retries used up@2,1", "a>b;b>c;c>e;c>d;d>a;c>f",
["All tasks before it are done, so it is scheduled. | a=hi | ", "A slot is free. It goes on the queue. | a=ok b=q | a>b", "A worker picks it up. | b=ok c=r | b>c", "Glue was throttled. The try fails, but retries are left. | c=no d=rt | c>d", "After the delay it goes round again. | d=ok a=hi b=w c=w | d>a", "Second try. | a=ok b=ok c=r | b>c", "This time it works. | c=ok e=ok | c>e"]))

L("dependencies", "<code>a >> b</code> means \"b waits for a\". A <b>trigger rule</b> says what b does when a fails or is skipped.",
"The default rule is <code>all_success</code>: run only if everything before me succeeded. Three others cover almost everything: <code>all_done</code> (cleanup), <code>one_failed</code> (alert) and <code>none_failed_min_one_success</code> (join after a branch). Play with them in Try it.",
"<code>a >> b</code> అంటే a అయ్యాక b. Trigger rule అంటే ముందు tasks fail/skip అయితే ఏం చేయాలి అని. Default: <code>all_success</code>. ముఖ్యమైనవి మూడు: cleanup కి <code>all_done</code>, alert కి <code>one_failed</code>, branch తర్వాత join కి <code>none_failed_min_one_success</code>.",
("One branch was skipped, the other succeeded. The join task has the default rule. What happens to it?", ["It runs", "It is skipped", "It fails"], 1, "all_success needs every upstream task to succeed, and skipped is not success."))

L("xcom", "XCom is a <b>sticky note</b> between tasks. Write the address of the data on it, not the data.",
"Two tasks can run on two different machines, so they can't share a variable. The return value of a task is saved as a small row in the database and the next task reads it. A path like <code>s3://…/dt=2026-12-24/</code> is perfect. A DataFrame is not.",
"రెండు tasks వేరే వేరే machines లో run అవ్వొచ్చు, కాబట్టి variable share చేయలేరు. XCom అంటే చిన్న sticky note: దాని మీద data కాదు, data ఉన్న <b>S3 path</b> రాయండి.",
("Task A creates a 3 GB Parquet result. What does it return?", ["The DataFrame", "The S3 path", "Nothing, task B guesses"], 1, "XCom lives in the metadata database. Keep it to a few kilobytes."),
("a:extract|worker 1@0,0;x:XCom|row in the database@1,0;b:transform|worker 2@2,0;s:S3|3 GB of Parquet@1,1", "a>x;x>b;a>s;s>b",
["extract finished 3 GB of data on worker 1. | a=hi | ", "Wrong way: push all of it through XCom. The database chokes. | x=no | a>x:3 GB", "Right way: the data goes to S3. | x=w s=hi | a>s:3 GB", "Only the path goes into XCom: a few bytes. | s=ok x=ok a=ok | a>x:path", "transform reads the note… | b=r | x>b:path", "…and gets the data from S3. | b=ok | s>b:3 GB"]))

L("connections", "Code says <b>which</b> connection. Secrets Manager holds the password.",
"Your DAG only contains a name such as <code>redshift_default</code>. Airflow looks it up: first the secrets backend, then environment variables, then its own database. So the same DAG runs in dev and prod with no change, and no password is ever in Git.",
"Code లో password ఉండకూడదు, connection పేరు మాత్రమే ఉంటుంది: <code>redshift_default</code>. Airflow దాన్ని ముందు Secrets Manager లో, తర్వాత environment variables లో, చివరికి తన database లో వెతుకుతుంది.",
("In which order does Airflow look for a connection?", ["Database, variables, secrets backend", "Secrets backend, environment variables, database", "Only the UI"], 1, "The secrets backend wins, so a value in Secrets Manager hides one in the UI."))

L("templating", "<code>{{ ds }}</code> is a blank that Airflow fills in <b>when the task runs</b>.",
"One DAG file must handle every day. So instead of a date you write a blank: <code>s3://raw/dt={{ ds }}/</code>. For the run of 24 December it becomes <code>dt=2026-12-24</code>. When you rerun an old day, the old date goes in. That is why you never use <code>datetime.now()</code>.",
"<code>{{ ds }}</code> అంటే ఖాళీ blank. Task run అయ్యేటప్పుడు Airflow ఆ run date ని నింపుతుంది. పాత రోజు rerun చేస్తే పాత date వస్తుంది. అందుకే <code>datetime.now()</code> వాడకూడదు.",
("You rerun the 1 December run on 24 December. What is <code>{{ ds }}</code>?", ["2026-12-24", "2026-12-01", "Empty"], 1, "It belongs to the run, not to the clock."),
("t:dt={{ ds }}|in your code@0,1;r1:Run 23 Dec|@1,0;r2:Run 24 Dec|@1,1;r3:Rerun 1 Dec|today@1,2;p1:dt=2026-12-23|@2,0;p2:dt=2026-12-24|@2,1;p3:dt=2026-12-01|@2,2", "t>r1;t>r2;t>r3;r1>p1;r2>p2;r3>p3",
["Your code has a blank, not a date. | t=hi | ", "The run of 23 Dec fills in its own date. | r1=r p1=ok | t>r1 r1>p1", "The run of 24 Dec does the same. | r1=ok r2=r p2=ok | t>r2 r2>p2", "Today you rerun 1 Dec. The blank becomes 1 Dec, not today. | r2=ok r3=r p3=ok | t>r3 r3>p3"]))

L("whats-new-3", "Four words: <b>API, assets, versions, backfills</b>.",
"Workers now talk to an API and not to the database. Datasets became assets, and a queue message can start a DAG. Every change to a DAG is kept as a version. Backfills are run by the scheduler. If you can explain these four, you have answered \"what is new in Airflow 3\".",
"Airflow 3 లో కొత్తవి నాలుగు మాటల్లో: <b>API</b> (workers database ని ముట్టవు), <b>assets</b> (data వస్తే DAG start), <b>versions</b> (పాత code కూడా కనిపిస్తుంది), <b>backfills</b> (scheduler నడుపుతుంది).",
("Which was removed in Airflow 3?", ["TaskGroups", "SubDAGs and SLAs", "Sensors"], 1, "Use task groups in place of SubDAGs and deadline alerts in place of SLAs."))

L("versioning", "Airflow 3 remembers <b>which code</b> each run used.",
"You renamed a task last week. In Airflow 2 the old runs then looked broken in the UI. Now each run is shown with the version of the DAG it really ran with. A bundle is the place the code comes from: a folder, a Git repository or S3.",
"ప్రతి run ఏ code తో run అయ్యిందో Airflow 3 గుర్తుపెట్టుకుంటుంది. గత వారం task పేరు మార్చినా, పాత runs సరిగ్గానే కనిపిస్తాయి. Bundle = code ఎక్కడి నుండి వస్తుంది (folder, Git, S3).",
("Why does an auditor like DAG versions?", ["They are faster", "They show what code produced last month's data", "They save money"], 1, "You can open an old run and see the graph as it was."))

L("migration", "Fix on 2.11, let a tool find the changes, then move to a <b>new</b> environment.",
"MWAA can't turn a 2.x environment into 3.x. So you build a 3.x environment next to the old one and move DAGs over in groups: pause in the old one, unpause in the new one. <code>ruff check --select AIR3</code> finds most of the code to change.",
"MWAA లో 2.x నుండి 3.x కి అదే environment ని upgrade చేయలేరు. కొత్త 3.x environment తయారు చేసి, DAGs ని కొంచెం కొంచెంగా మార్చాలి: పాతదాంట్లో pause, కొత్తదాంట్లో unpause. Code మార్పులు <code>ruff --select AIR3</code> చూపిస్తుంది.",
("Both environments run the same DAG for one night. What protects you?", ["Luck", "Idempotent tasks and pausing one side", "Bigger workers"], 1, "Pause first, unpause second. And if it still runs twice, an idempotent load does no harm."),
("o:MWAA 2.11|old@0,0;n:MWAA 3.3.1|new@2,0;c:Ruff AIR3|find changes@1,1;s:Secrets Manager|shared@1,0", "s>o;s>n;o>c;c>n",
["The old environment runs everything. | o=r | ", "First fix all warnings on 2.11 and run Ruff on the DAGs. | c=r | o>c:DAGs", "Build a new 3.3.1 environment beside it. All DAGs are paused there. | c=ok n=hi | c>n:fixed DAGs", "Connections are in Secrets Manager, so there is nothing to copy. | s=ok | s>n", "Move one group: pause in the old, unpause in the new. Watch it for a day. | n=r | o>c c>n", "When everything is moved, delete the old one so you stop paying twice. | o=sk n=ok | "]))

L("taskflow", "Put <code>@task</code> on a function and it is a task. Pass its result on and the order is set.",
"This is the modern way to write Python steps. <code>load(transform(extract()))</code> looks like normal Python, but nothing runs while the file is read. Each call only says \"this will happen later\", and Airflow draws the graph from it.",
"Function మీద <code>@task</code> పెడితే అది task అవుతుంది. <code>load(transform(extract()))</code> అని రాస్తే order తానే set అవుతుంది. File చదివేటప్పుడు ఏదీ run అవ్వదు, graph మాత్రమే తయారవుతుంది.",
("In the DAG function you write <code>x = extract()</code>, then <code>if x > 5:</code>. What is wrong?", ["Nothing", "<code>x</code> is not a value yet, it is a promise", "Missing return"], 1, "The value exists only when the task runs. Decide inside a task, or use a branch."))

L("mapping", "<code>expand()</code> makes one copy of a task per item, <b>decided at run time</b>.",
"Today 3 files arrive, tomorrow 30. With a <code>for</code> loop you must know the number when the file is read. With <code>expand</code> Airflow looks at the list during the run and makes that many copies, each with its own log and retry.",
"ఈ రోజు 3 files, రేపు 30 files రావచ్చు. <code>for</code> loop కి ముందే సంఖ్య తెలియాలి. <code>expand()</code> అయితే run time లో list చూసి అన్ని copies తయారు చేస్తుంది. ప్రతి copy కి సొంత log, retry ఉంటాయి.",
("Copy 7 of 30 fails. What do you rerun?", ["All 30", "Only copy 7", "The whole DAG"], 1, "Each mapped copy is its own task instance."),
("l:list_files|returns 3 names@0,1;a:load [0]|a.csv@1,0;b:load [1]|b.csv@1,1;c:load [2]|c.csv@1,2;t:total|gets all results@2,1", "l>a;l>b;l>c;a>t;b>t;c>t",
["While the file is read, Airflow knows only one task: load. | | ", "list_files runs and returns three names. | l=ok | ", "Airflow now makes three copies, one per name. | a=r b=r c=r | l>a:a.csv l>b:b.csv l>c:c.csv", "b.csv is broken. Only that copy fails and retries. | a=ok b=rt c=ok | ", "The retry works. | b=ok | ", "total gets the list of all three results. | t=ok | a>t b>t c>t"]))

L("taskgroups", "A task group is a <b>folder</b> for tasks in the graph.",
"Three sources, each with extract, validate and load, make nine boxes. Group them by source and you see three. The group also gives the names a prefix, such as <code>sap.extract</code>. It changes how the graph looks, not how it runs.",
"Task group అంటే tasks కి folder లాంటిది. 9 boxes బదులు 3 groups కనిపిస్తాయి. Task పేరు <code>sap.extract</code> అవుతుంది. Run అయ్యే విధానం ఏమీ మారదు.",
("What did task groups replace?", ["Pools", "SubDAGs", "XCom"], 1, "SubDAGs were removed in Airflow 3."))

L("branching", "A branch task <b>returns the name</b> of the path to take. The other path is skipped.",
"Full load on Sunday, small load on other days. The branch decides, the other road turns pink (skipped). Then comes the part everyone gets wrong: the task where the roads meet again. With the default rule it is skipped too.",
"Branch task ఏ దారిలో వెళ్ళాలో ఆ task పేరు return చేస్తుంది. మిగతా దారి skip అవుతుంది. అందరూ చేసే తప్పు: రెండు దారులు కలిసే చోట default rule ఉంచడం. అప్పుడు ఆ task కూడా skip అవుతుంది.",
("Which rule goes on the task where the branches meet?", ["all_success", "none_failed_min_one_success", "all_failed"], 1, "Skipped is fine, failed is not, and at least one must have run."),
("c:choose|which day?@0,1;f:full_load|Sunday@1,0;i:incremental|other days@1,2;p:publish|@2,1", "c>f;c>i;f>p;i>p",
["It is Thursday. choose returns \"incremental\". | c=ok | ", "That path runs. The other one is skipped. | f=sk i=r | c>i", "Incremental succeeds. | i=ok | ", "With the default rule publish sees a skipped task before it, and is skipped as well. This is the classic bug. | p=sk | f>p i>p", "With none_failed_min_one_success it runs. | p=ok | i>p"]))

L("retries", "Retry what can fix itself. Fail fast on what can't. Always set a time limit.",
"Throttling and network errors go away in a minute, so wait and try again, and wait longer each time. A wrong column name will still be wrong in an hour. <code>AirflowFailException</code> skips the retries, and the alert goes out only after the last try.",
"Network, throttling errors కొద్దిసేపటికి తామే పోతాయి, కాబట్టి retry చేయండి, ప్రతిసారి wait పెంచండి. Schema తప్పు అయితే retry దండగ: <code>AirflowFailException</code> తో వెంటనే fail చేయండి.",
("<code>retries=3</code>. How many times can the task run in total?", ["3", "4", "1"], 1, "The first try plus three retries."))

L("pools", "A pool is a <b>parking lot</b> with a fixed number of places, shared by all DAGs.",
"Redshift slows down if 20 loads hit it at once. Make a pool <code>redshift_loads</code> with 4 slots and put every load task in it, from any DAG. The fifth load waits. A DAG's own limits can't do that, because they only see that one DAG.",
"Pool అంటే parking lot లాంటిది: 4 slots ఉంటే ఒకేసారి 4 tasks మాత్రమే. అన్ని DAGs కలిపి లెక్క. Redshift, vendor API లాంటి వాటిని కాపాడడానికి వాడతారు. DAG limit ఒక్క DAG కే పనిచేస్తుంది.",
("A vendor allows 3 calls at once. Five DAGs call it. What do you use?", ["max_active_tasks=3 on each DAG", "One pool with 3 slots", "3 workers"], 1, "max_active_tasks would allow 5 × 3 = 15 calls."),
("a:DAG A load|@0,0;b:DAG B load|@0,1;c:DAG C load|@0,2;p:Pool|2 slots@1,1;r:Redshift|@2,1", "a>p;b>p;c>p;p>r",
["Three DAGs want to load into Redshift at the same moment. | a=q b=q c=q | ", "The pool has two places. A and B get them. | a=r b=r p=hi | a>p b>p", "C has to wait, although a worker is free. | c=q | p>r p>r", "A is done and gives its place back. | a=ok | ", "C moves in. Redshift never sees more than two loads. | c=r | c>p p>r"]))

L("setup-teardown", "Teardown always cleans up, and <b>never hides a failure</b>.",
"You start an EMR cluster, run Spark, and must stop the cluster even when Spark fails. A plain last task with <code>all_done</code> does stop it, but the run then looks green because the last task was fine. A teardown is ignored when Airflow decides the colour of the run.",
"EMR cluster start చేశాక, Spark fail అయినా cluster ఆపాలి. మామూలుగా <code>all_done</code> పెడితే cleanup అవుతుంది, కానీ run green గా కనిపిస్తుంది, failure దాగిపోతుంది. Teardown వాడితే cleanup అవుతుంది, run red గానే ఉంటుంది.",
("Spark fails, the teardown succeeds. The run is…", ["Success", "Failed", "Skipped"], 1, "The teardown does not count, so the real failure shows."),
("s:create cluster|setup@0,0;w:run Spark|@1,0;t:stop cluster|teardown@2,0;r:DAG run|@1,1", "s>w;w>t;w>r",
["The setup creates the cluster. | s=ok | ", "Spark runs and fails. | w=no | s>w", "The teardown still runs and stops the cluster. No surprise bill. | t=ok | w>t", "The run is marked failed, because the teardown is not counted. | r=no | w>r"]))

L("params", "Params turn a DAG into a <b>form</b>.",
"Someone asks you to rebuild <code>payments</code> for 1 to 7 October. You open the DAG, choose the table and the dates in a form, and press Trigger. No code change. Types and lists of allowed values stop wrong input before anything runs.",
"Params ఉంటే DAG trigger చేసేటప్పుడు ఒక form వస్తుంది: table, start date, end date. Code మార్చక్కర్లేదు. Type, enum ఇస్తే తప్పు input ని ముందే ఆపుతుంది.",
("Why use <code>enum</code> for a table name that goes into SQL?", ["It looks better", "Only known names are accepted", "It is faster"], 1, "Free text in SQL is an injection risk and a typo risk."))

L("custom-operator", "Same code in five DAGs? Make it an operator.",
"An operator is a class with two parts: <code>__init__</code> stores the settings, <code>execute</code> does the work. <code>__init__</code> runs on every parse, so nothing slow goes there. <code>template_fields</code> lists the settings that may contain <code>{{ ds }}</code>.",
"ఒకే code ఐదు DAGs లో ఉంటే, operator గా మార్చండి. <code>__init__</code> settings దాచుకుంటుంది, <code>execute</code> పని చేస్తుంది. <code>__init__</code> ప్రతి parse కి run అవుతుంది కాబట్టి అక్కడ AWS calls పెట్టకండి.",
("<code>{{ ds }}</code> reaches your operator as plain text. Why?", ["Airflow bug", "The field is not in <code>template_fields</code>", "Wrong quotes"], 1, "Only the listed fields are filled in."))

L("deferrable", "Don't pay a cook to <b>watch the oven</b>.",
"A Glue job runs for 40 minutes. A normal operator keeps a worker slot the whole time just to ask \"done yet?\". With <code>deferrable=True</code> it starts the job, hands the waiting to the triggerer and leaves. The triggerer can watch thousands of jobs at once. On MWAA this means fewer workers and a smaller bill.",
"Glue job 40 నిమిషాలు run అవుతుంది. మామూలు operator అంతసేపు worker ని పట్టుకుని \"అయ్యిందా?\" అని అడుగుతూ ఉంటుంది. <code>deferrable=True</code> పెడితే wait ని triggerer కి ఇచ్చి worker ఖాళీ అవుతుంది. MWAA bill తగ్గుతుంది.",
("50 Glue jobs of 1 hour, all deferrable. How many worker slots are busy while they run?", ["50", "About 0", "25"], 1, "The waiting sits in the triggerer. Workers are needed only at the start and at the end."),
("w:Worker slot|@0,0;g:Glue job|40 minutes@2,0;t:Triggerer|watches many jobs@1,1;o:Other task|@0,1", "w>g;w>t;t>g;t>w;o>w",
["The worker starts the Glue job. That takes seconds. | w=r g=r | w>g:start", "It hands the wait to the triggerer. | w=w t=r | w>t:watch this", "The slot is free, so another task uses it. | o=r | o>w", "The triggerer checks now and then. It can watch thousands of jobs. | | t>g:done?", "Glue is finished. | g=ok | t>g:done?", "The task gets a slot for a few seconds to finish up. | t=ok o=ok w=ok | t>w:finish"]))

L("dynamic-dags", "One file with a loop can create 200 DAGs.",
"If 200 tables need the same steps, put the differences in a YAML file (name, schedule, key) and let one Python file read it. A new table is then one line in a pull request. Keep that YAML in the repo: reading it from S3 slows down every parse.",
"200 tables కి ఒకే రకమైన steps అయితే 200 files రాయొద్దు. తేడాలు YAML లో పెట్టి, ఒక Python file loop తో అన్ని DAGs తయారు చేస్తుంది. YAML repo లోనే ఉండాలి, S3 నుండి చదవొద్దు.",
("Where does the config file belong?", ["In S3, read at parse time", "In the repo next to the DAG", "In a DynamoDB table"], 1, "Parsing happens all day. A local file is fast and is reviewed in Git."))

L("hitl", "A task can stop and <b>ask a person</b>.",
"Month-end numbers need a yes from finance before they are published. The approval task shows a form in the UI and waits without using a worker. Yes: go on. No: the rest is skipped. It is also the usual way to check LLM output before it goes out.",
"Publish చేసే ముందు ఒక మనిషి approve చేయాలి అంటే HITL task. UI లో form వస్తుంది, worker వాడకుండా wait చేస్తుంది. Yes అంటే ముందుకి, No అంటే మిగతావి skip.",
("Finance clicks Reject. What happens to publish?", ["It fails", "It is skipped", "It retries"], 1, "Reject behaves like a short circuit."))

L("schedule-basics", "A schedule is a <b>time</b> (cron), a <b>gap</b> (every 30 minutes), <b>data</b> (assets) or <b>nothing</b> (manual).",
"In Airflow 3 the default is nothing, so a DAG without a schedule never starts by itself. Cron reads minute, hour, day, month, weekday. Give the start date a time zone, and <code>30 6 * * 1-5</code> really means 06:30 in India.",
"Schedule నాలుగు రకాలు: cron time, ప్రతి 30 నిమిషాలు లాంటి gap, data వచ్చినప్పుడు (assets), లేదా manual. Airflow 3 లో default = manual. Start date కి timezone ఇస్తే <code>30 6 * * 1-5</code> అంటే నిజంగా IST 6:30.",
("Read this: <code>0 2 * * 1</code>", ["2 minutes past midnight daily", "Monday 02:00", "The 1st of the month, 02:00"], 1, "Minute 0, hour 2, any day, any month, weekday 1 = Monday."))

L("logical-date", "Every run has a <b>date label</b>. In Airflow 3 it is the time the run was due. In Airflow 2 it was one step earlier.",
"A newspaper printed on Monday night carries Tuesday's date: the label and the printing time are two things. Airflow 3 with plain cron labels the run of 24 December \"24 December\". The older interval style labels it \"23 December\", because it covers the 23rd. Move the sliders in Try it until this feels natural.",
"ప్రతి run కి ఒక date label ఉంటుంది. Airflow 3 లో cron run Dec 24 02:00 కి వస్తే <code>ds</code> = Dec 24. Airflow 2 (interval style) లో అదే run కి <code>ds</code> = Dec 23, ఎందుకంటే అది Dec 23 data కోసం. Interview లో చాలా ఎక్కువగా అడిగే ప్రశ్న ఇది.",
("Plain cron <code>0 2 * * *</code> in Airflow 3, run on 24 Dec. How do you get yesterday's partition?", ["<code>{{ ds }}</code>", "<code>{{ macros.ds_add(ds, -1) }}</code>", "<code>datetime.now()</code>"], 1, "ds is already the 24th, so step back one day."),
("c:24 Dec 02:00|the clock@1,1;a:Airflow 3 cron|label = due time@0,0;b:Interval style|label = window start@2,0;x:ds = 2026-12-24|no window@0,2;y:ds = 2026-12-23|window: 23 → 24 Dec@2,2", "c>a;c>b;a>x;b>y",
["It is 24 December, 02:00. A run is due. | c=hi | ", "Airflow 3 with plain cron: the label is the time it was due. | a=ok | c>a", "So ds is 24 December. | x=hi | a>x", "Interval style, the Airflow 2 default: this run owns the day that just ended. | b=ok x=w | c>b", "So ds is 23 December, the start of that window. Same clock, other label. | y=hi | b>y"]))

L("timetables", "A timetable is a schedule written as an <b>object</b>, for the cases cron can't say.",
"Cron can't say \"working days except company holidays\" or \"06:00 on weekdays and 10:00 on weekends\". Airflow has ready-made timetables for several crons or for a list of dates. Write your own class only when none of them fits.",
"Cron తో \"సెలవులు తప్ప working days\" అని చెప్పలేం. అలాంటప్పుడు timetable object వాడతారు. Airflow లో చాలా ready-made ఉన్నాయి, ఏదీ సరిపోకపోతేనే సొంతంగా రాయండి.",
("Each run must own exactly one hour of data. Which one?", ["CronTriggerTimetable", "CronDataIntervalTimetable", "EventsTimetable"], 1, "It gives each run a start and an end."))

L("catchup", "<b>Catchup</b> fills missed runs by itself. <b>Backfill</b> is you asking for old runs. <b>Clear</b> means do this one again.",
"The first trap of every beginner: start date of last January, catchup on, unpause, and 350 runs start at once. In Airflow 3 catchup is off by default. When you do need the past, start a backfill with a range and a limit.",
"Catchup = miss అయిన runs ని Airflow తానే run చేస్తుంది. Backfill = పాత రోజులు కావాలని మీరు అడగడం. Clear = ఈ ఒక్క run మళ్ళీ చెయ్యి. జాగ్రత్త: పాత start date + catchup on అంటే వందల runs ఒకేసారి మొదలవుతాయి.",
("You fixed a bug that hit the last 30 days. What do you use?", ["Set catchup=True", "A backfill for 30 days", "Trigger the DAG once"], 1, "Those runs already exist, so catchup does nothing. Backfill with reprocessing of completed runs."))

L("assets", "Don't guess when the data is ready. <b>Let the data say so.</b>",
"\"Ingest usually ends at 03:00, so start the mart at 04:00\" breaks on the first slow night. With assets the ingest task says \"silver_orders is updated\", and every DAG that uses it as a schedule starts then. The producer does not need to know who listens.",
"\"Ingest 3 కి అవుతుంది, mart ని 4 కి పెడదాం\" అనేది ఒక రోజు break అవుతుంది. Assets తో ingest task \"data update అయ్యింది\" అని చెప్తుంది, అప్పుడే mart start అవుతుంది. ఎవరు వింటున్నారో producer కి తెలియక్కర్లేదు.",
("Someone uploads a file to the S3 path by hand. Does the consumer DAG start?", ["Yes, Airflow watches S3", "No, only a successful task, the API or a watcher creates the event", "After an hour"], 1, "The URI is just a name. Airflow never looks at the bucket."),
("o:ingest_orders|DAG@0,0;c:ingest_customers|DAG@0,2;ao:orders|asset@1,0;ac:customers|asset@1,2;m:sales_mart|schedule = both@2,1", "o>ao;c>ac;ao>m;ac>m",
["Two DAGs load data. The mart waits for both. | o=r c=r m=w | ", "Orders is done first. Its asset gets an update. | o=ok ao=hi | o>ao", "The mart sees one of two. It keeps waiting. | | ao>m", "Customers is slow tonight: 40 minutes late. A fixed schedule would have used old data. | c=r | ", "Now it is done, and its asset is updated too. | c=ok ac=hi | c>ac", "Both are fresh, so the mart starts by itself. | m=r | ac>m", "Done, with the right data. | m=ok | "]))

L("event-driven", "A message in SQS can start a DAG in seconds. No sensor.",
"You know the pattern S3 → EventBridge → SQS → Lambda. Here Airflow takes Lambda's place. The triggerer listens to the queue, and each message becomes an asset update that starts the DAG. If Airflow is down for ten minutes, the messages wait in SQS.",
"మీకు తెలిసిన pattern: S3 → EventBridge → SQS → Lambda. ఇక్కడ Lambda బదులు Airflow. Triggerer queue ని వింటుంది, message రాగానే DAG start అవుతుంది. Airflow down అయినా messages SQS లో భద్రంగా ఉంటాయి.",
("Files come at random times, 200 a day. Best start signal?", ["A sensor all day long", "An SQS asset watcher", "Cron every minute"], 1, "Only one cheap listener, and each file starts work within seconds."),
("s:S3|vendor uploads@0,0;e:EventBridge|@1,0;q:SQS queue|keeps messages safe@2,0;t:Triggerer|asset watcher@2,1;d:DAG run|@1,1", "s>e;e>q;q>t;t>d",
["A vendor uploads a file at 14:07. | s=hi | ", "S3 sends an event. | e=ok | s>e", "The message waits in SQS. | q=q | e>q", "The watcher in the triggerer reads it. | q=ok t=r | q>t", "It marks the asset as updated and the DAG starts, a few seconds after the upload. | t=ok d=r | t>d", "Done. No sensor held a worker all day. | d=ok | "]))

L("partitions", "Not just \"orders changed\" but \"<b>orders for 14:00</b> changed\".",
"Your lake tables are partitioned by date or hour. With asset partitions the update carries that key. The hourly job runs once per hour key, and a daily job can wait until all 24 hours have arrived. A late 14:00 file rebuilds only 14:00.",
"మామూలు asset \"orders మారింది\" అని మాత్రమే చెప్తుంది. Partition asset \"14:00 గంట orders మారింది\" అని చెప్తుంది. Late file వస్తే ఆ గంట మాత్రమే మళ్ళీ build అవుతుంది. Daily job 24 గంటలూ వచ్చేదాకా wait చేయగలదు.",
("The 14:00 data arrives again at 18:00. What should run?", ["The whole day", "Only the 14:00 run downstream", "Nothing"], 1, "The partition key tells the consumer exactly which slice changed."))

L("cross-dag", "One DAG needs another: use <b>assets</b> first, a trigger if you must pass settings, a sensor if you have no choice.",
"Asset: \"my data is ready, whoever cares\". <code>TriggerDagRunOperator</code>: \"you, start now, with these settings\". <code>ExternalTaskSensor</code>: \"I'll stand at your door until you're done\". The sensor works only when both DAGs have the same date label, and that is where it usually hangs.",
"Asset: \"నా data ready\" అని అందరికీ చెప్తుంది. TriggerDagRun: \"నువ్వు ఇప్పుడే start అవ్వు\". ExternalTaskSensor: \"నువ్వు అయ్యేదాకా wait చేస్తా\". Sensor కి రెండు DAGs dates match అవ్వాలి, లేకపోతే ఎప్పటికీ wait చేస్తూనే ఉంటుంది.",
("An ExternalTaskSensor hangs although the other DAG is green. Usual reason?", ["Slow network", "The two runs have different logical dates", "Missing retries"], 1, "By default it looks for a run with exactly the same date."))

L("deadlines", "A deadline alert says \"<b>this is late</b>\" while the run is still going.",
"A failure alert is no help when the task is not failing, only slow. If the report must be ready by 07:00, set a deadline: Airflow calls your alert the moment it is missed. It replaced the old SLA feature.",
"Task fail అవ్వకుండా slow గా ఉంటే failure alert రాదు. Deadline పెడితే, time దాటిన వెంటనే alert వస్తుంది, run ఇంకా నడుస్తున్నా కూడా. పాత SLA feature బదులు ఇది వచ్చింది.",
("The Glue job hangs for 3 hours. Which alert helps?", ["on_failure_callback", "A deadline alert", "on_success_callback"], 1, "Nothing has failed yet, but the deadline has passed."))

L("local-options", "Never develop on MWAA. Run Airflow on your Mac: <b>uv</b> to learn, <b>Docker</b> to match production.",
"Uploading to MWAA for every small change is slow, and everyone sees your mistakes. Start with uv: five minutes, no Docker. Before you change requirements at work, test them in the MWAA image.",
"ప్రతి చిన్న మార్పుకి MWAA కి upload చేయడం slow. Mac లోనే run చేయండి: నేర్చుకోవడానికి <b>uv</b> (Docker అక్కర్లేదు), production లాగా కావాలంటే <b>Docker</b>.",
("You added a library to requirements.txt. Where do you test it first?", ["In production", "In the local MWAA Docker image", "Nowhere"], 1, "It uses the same image and constraints, so you find a conflict in minutes."))

L("mac-uv", "Four commands and you have Airflow at <code>localhost:8080</code>.",
"<code>uv venv</code>, install with the constraints file, <code>airflow standalone</code>, open the browser. The constraints file matters: it pins every library to a version that was tested with that Airflow release. For quick tests, <code>airflow dags test my_dag</code> runs a whole DAG without a scheduler.",
"నాలుగు commands తో Mac లో Airflow వస్తుంది: <code>uv venv</code>, constraints file తో install, <code>airflow standalone</code>, browser లో <code>localhost:8080</code>. ఒక DAG test చేయడానికి: <code>airflow dags test my_dag</code>.",
("Your new DAG does not show up. First command?", ["Restart the Mac", "<code>airflow dags list-import-errors</code>", "<code>airflow db reset</code>"], 1, "Nine times out of ten it is an import error."))

L("docker-compose", "One file starts <b>every part</b> of Airflow, each in its own container.",
"This is the closest free picture of MWAA: scheduler, worker, triggerer, API server and Postgres running separately. Your <code>dags/</code> folder is shared with the containers, so you save a file on the Mac and Airflow sees it. Give Docker at least 4 GB of memory.",
"ఒక <code>docker-compose.yaml</code> file తో Airflow భాగాలన్నీ వేరే వేరే containers లో start అవుతాయి, MWAA లాగే. Mac లో DAG file save చేస్తే containers కి వెంటనే కనిపిస్తుంది. Docker కి కనీసం 4 GB memory ఇవ్వండి.",
("A container keeps dying with exit code 137. What is it?", ["A wrong password", "Out of memory", "A port conflict"], 1, "Give Docker Desktop more memory."))

L("astro-cli", "The same Docker setup, but <code>astro dev start</code> does it for you.",
"It is free for local use and needs no account. It creates a tidy project folder, checks that all DAGs load (<code>astro dev parse</code>) and runs your tests inside the container. Choose the version that matches your MWAA environment.",
"Docker setup ని మీరు రాయక్కర్లేదు, <code>astro dev start</code> అన్నీ చేస్తుంది. Local గా free. <code>astro dev parse</code> తో DAGs load అవుతున్నాయో లేదో చూడొచ్చు.",
("Do you need a paid Astronomer account for this?", ["Yes", "No"], 1, "The CLI is free for local development."))

L("mwaa-local", "AWS publishes the <b>same container image MWAA runs</b>. Use it to test requirements, plugins and the startup script.",
"An MWAA update that fails takes a long time and then rolls back. The image tells you the same thing on your Mac in a few minutes. Use the repository <code>amazon-mwaa-docker-images</code>. The older <code>aws-mwaa-local-runner</code> is archived.",
"MWAA లో వాడే container image నే AWS అందరికీ ఇస్తుంది. <code>requirements.txt</code> install అవుతుందో లేదో Mac లోనే test చేయండి, MWAA update fail అయ్యేదాకా ఆగక్కర్లేదు.",
("What is this image best for?", ["Learning Python", "Checking that requirements install", "Running production"], 1, "Conflicts show up here, not in a failed environment update."))

L("local-aws", "Same DAG in both places. <b>Your login</b> on the Mac, the <b>execution role</b> on MWAA.",
"Always write <code>aws_conn_id=\"aws_default\"</code> and no keys. On the Mac it uses your SSO profile, on MWAA the role of the environment. For unit tests use <code>moto</code>, which fakes AWS, so no account is needed.",
"DAG లో keys రాయకండి, <code>aws_default</code> మాత్రమే. Mac లో మీ SSO login వాడుతుంది, MWAA లో execution role వాడుతుంది. Tests కి <code>moto</code> వాడితే AWS account కూడా అక్కర్లేదు.",
("It works on your Mac and gets AccessDenied on MWAA. Why?", ["MWAA is broken", "The execution role misses a permission that your login has", "Wrong region"], 1, "Your own role usually has far more rights than the execution role."))

L("testing", "Three checks: does it <b>load</b>, is the <b>logic</b> right, does the whole DAG <b>run</b>?",
"One small test loads every DAG file and fails if there is an import error. It catches most broken deploys. Then test the function inside a task like any Python function, and use <code>dag.test()</code> for a full run on your laptop.",
"మూడు tests: DAG load అవుతుందా, task లోపల logic సరైందా, మొత్తం DAG run అవుతుందా. మొదటి test ఒక్కటి CI లో పెడితే చాలా broken deploys ఆగిపోతాయి.",
("Which single test gives the most for the least work?", ["Load all DAGs and check for import errors", "Browser tests of the UI", "A load test"], 0, "Ten lines, and it stops a broken file from reaching production."))

L("local-trouble", "Most local problems are one of four: import error, port 8080, Docker memory, expired AWS login.",
"Check them in that order. If a deferrable task never finishes, the triggerer is not running. If times look wrong, remember that Airflow shows UTC until you change the time zone in the UI.",
"Local problems లో ఎక్కువ భాగం నాలుగే: import error, port 8080 వేరే app వాడుతోంది, Docker memory తక్కువ, AWS login expire అయ్యింది. ఈ order లో చూడండి.",
("A deferrable task stays \"deferred\" forever on your Mac. Why?", ["The triggerer is not running", "Wrong cron", "Too much memory"], 0, "Nobody is watching the wait."))

L("amazon-provider", "One package holds the ready-made steps for <b>every AWS service you use</b>.",
"Learn one operator and you know them all: <code>aws_conn_id</code>, <code>wait_for_completion</code> and <code>deferrable</code> mean the same thing in each. When Airflow starts a job that runs as another role, it also needs <code>iam:PassRole</code>.",
"అన్ని AWS services కి ready-made operators ఒకే package లో ఉంటాయి. <code>aws_conn_id</code>, <code>wait_for_completion</code>, <code>deferrable</code> అన్నింట్లో ఒకే అర్థం. వేరే role తో job start చేయాలంటే <code>iam:PassRole</code> కావాలి.",
("Airflow may start Glue jobs but gets \"not authorized to perform iam:PassRole\". Fix?", ["Give Airflow admin rights", "Allow PassRole for that one Glue role", "Retry"], 1, "Allow exactly the job role and nothing more."))

L("op-glue", "Airflow presses the button. Glue does the work.",
"Your Glue job stays as it is. Airflow passes the date in <code>script_args</code> and your script reads it with <code>getResolvedOptions</code>. Two settings to remember: <code>deferrable=True</code>, and <code>stop_job_run_on_kill=True</code> so a killed task does not leave the job running.",
"మీ Glue job అలాగే ఉంటుంది. Airflow button నొక్కుతుంది: date ని <code>script_args</code> లో పంపుతుంది, script లో <code>getResolvedOptions</code> తో చదువుతారు. <code>deferrable=True</code> మర్చిపోకండి.",
("How does the Glue script learn which day to process?", ["<code>datetime.now()</code>", "From <code>--run_date</code> in script_args", "It scans everything"], 1, "The date belongs to the run, so reruns work."),
("a:GlueJobOperator|@0,0;g:Glue job run|your PySpark@1,0;i:Iceberg table|silver.orders@2,0;t:Triggerer|waits@0,1", "a>g;g>i;a>t;t>g",
["The operator starts the job and sends the date. | a=r | a>g:--run_date", "The wait moves to the triggerer. The slot is free. | a=df t=r g=r | a>t", "Your PySpark code runs in Glue and MERGEs into Iceberg. | i=r | g>i:MERGE", "The triggerer sees SUCCEEDED. | g=ok i=ok | t>g:done?", "The task turns green. | t=ok a=ok | "]))

L("op-athena", "One <code>AthenaOperator</code> = one SQL statement.",
"A normal Iceberg evening: MERGE the new rows, OPTIMIZE the small files, VACUUM the old snapshots. Three statements, three tasks, one after the other. If two of them write to the same table at the same time, one can fail with a commit conflict.",
"ఒక <code>AthenaOperator</code> = ఒక SQL statement. Iceberg కి: MERGE → OPTIMIZE → VACUUM, ఒకదాని తర్వాత ఒకటి. ఒకే table మీద రెండు writes ఒకేసారి జరిగితే commit conflict వస్తుంది.",
("Why not run MERGE and OPTIMIZE on the same table in parallel?", ["Too expensive", "Both commit to the table and one may fail", "Athena forbids two queries"], 1, "Iceberg writers use optimistic commits: the loser has to retry or fail."),
("m:MERGE|new rows@0,0;o:OPTIMIZE|join small files@1,0;v:VACUUM|drop old snapshots@2,0;t:silver.orders|Iceberg@1,1", "m>o;o>v;m>t;o>t;v>t",
["MERGE updates changed orders and adds new ones. | m=r | m>t", "It left many small files behind. | m=ok t=hi | ", "OPTIMIZE rewrites them into a few big ones. Queries get faster. | o=r | m>o o>t", "VACUUM removes snapshots nobody needs. Storage gets cheaper. | o=ok v=r | o>v v>t", "One after the other, so no two writers meet. | v=ok t=ok | "]))

L("op-redshift", "COPY into a <b>staging</b> table, MERGE into the real one, through the Data API.",
"The Data API is an HTTPS call with IAM, so there is no driver and no open port. Staging first means that readers never see a half-loaded table. Put every load into one pool so Airflow does not block the dashboards.",
"ముందు staging table కి COPY, తర్వాత అసలు table కి MERGE. Data API వాడితే JDBC driver, port అక్కర్లేదు, IAM చాలు. Loads అన్నీ ఒక pool లో పెట్టండి, dashboards slow అవ్వవు.",
("Why load a staging table first?", ["It is a Redshift rule", "Readers never see half the data, and a retry is safe", "It is cheaper"], 1, "TRUNCATE + COPY staging can run again without harm. MERGE is the one step that changes the real table."))

L("op-emr", "Glue is enough for most jobs. EMR is for more <b>control or bigger</b> Spark.",
"EMR Serverless feels like Glue: one operator, submit and wait. With EMR on EC2 you create the cluster, add steps and stop the cluster. Make the stop a teardown, or one failed job leaves a cluster running all weekend.",
"ఎక్కువ jobs కి Glue చాలు. Spark మీద ఎక్కువ control కావాలంటే EMR. EMR Serverless సులభం: submit చేసి wait. EC2 cluster అయితే ఆపే task ని <b>teardown</b> గా పెట్టండి, లేకపోతే bill పెరుగుతుంది.",
("Your EMR step failed on Friday night and the bill is huge on Monday. What was missing?", ["Retries", "A teardown that stops the cluster", "A bigger cluster"], 1, "Cleanup must run even when the work fails."))

L("op-compute", "Keep workers light. Send code to the place that <b>fits its size</b>.",
"Short and small: Lambda. A container such as dbt: ECS Fargate. Thousands of containers: Batch. A flow you already have in Step Functions: start it as one task. The Airflow worker only makes the call.",
"Worker మీద బరువైన code run చేయకండి. చిన్నది: Lambda. dbt లాంటి container: ECS Fargate. వేల containers: Batch. ఇప్పటికే ఉన్న Step Functions flow: ఒక task గా start చేయండి.",
("Where does dbt usually run in an MWAA setup?", ["On the worker with everything else", "In its own ECS container", "In Lambda"], 1, "Its dependencies clash easily with Airflow's, and the container keeps them apart."))

L("op-notify", "SNS for people and fan-out, SQS for other systems, SES for email.",
"A \"the mart is ready\" message is a normal task at the end. A failure alert is not a task, it is a callback in <code>default_args</code>. A task at the end never runs when something before it fails.",
"\"Data ready\" message ని చివరి task గా పెట్టొచ్చు. కానీ failure alert ని task గా పెట్టకండి, ముందు task fail అయితే అది run అవ్వదు. దాన్ని <code>on_failure_callback</code> గా <code>default_args</code> లో పెట్టండి.",
("Why put the failure alert in <code>default_args</code>?", ["It looks tidy", "Every task gets it, new ones as well", "It is faster"], 1, "Nobody can forget it."))

L("op-bedrock", "A RAG refresh is just another DAG: <b>files in, chunks, embeddings, check, publish</b>.",
"You build agents already, so this will look familiar. New documents land in S3, a task converts them, Bedrock syncs the knowledge base, and a small test set checks the answers. If quality drops, a person decides. Use a pool sized to your Bedrock quota.",
"RAG refresh కూడా ఒక DAG మాత్రమే: documents S3 లోకి → convert → Bedrock knowledge base sync → test questions తో quality check → publish. Quality తగ్గితే మనిషి decide చేస్తాడు. Bedrock quota కి తగ్గ pool పెట్టండి.",
("Bedrock starts throttling your 200 mapped tasks. First fix?", ["More workers", "A pool the size of the quota", "Remove retries"], 1, "More workers would only throttle faster."),
("s:New docs|S3@0,0;c:Convert|ECS@1,0;k:Knowledge base|Bedrock sync@2,0;e:Quality check|20 questions@2,1;h:Person|approve?@1,1;p:Publish|@0,1", "s>c;c>k;k>e;e>h;h>p",
["New documents land in S3 and start the DAG. | s=hi | ", "A container turns PDF into clean text. | c=ok s=ok | s>c", "Bedrock chunks and embeds them into the knowledge base. | k=ok | c>k", "Twenty known questions check that search still finds the right page. | e=r | k>e", "The score fell to 78%. The DAG stops and asks. | e=ok h=df | e>h", "Approved, so the new index goes live. | h=ok p=ok | h>p"]))

L("mwaa-what", "MWAA = Airflow where <b>AWS runs the servers</b> and you bring DAGs, network and permissions.",
"You put files in an S3 bucket. AWS runs the schedulers, the workers, the database and the web page, and adds workers when the queue grows. The containers run inside your VPC, so they can reach your private Redshift.",
"MWAA అంటే Airflow servers ని AWS చూసుకుంటుంది. మీరు DAGs (S3 లో), VPC, IAM role ఇస్తారు. Workers ని AWS తానే పెంచుతుంది, తగ్గిస్తుంది. Containers మీ VPC లోనే run అవుతాయి కాబట్టి private Redshift కి connect అవ్వగలవు.",
("Which one is yours to manage on MWAA?", ["The metadata database", "The execution role's permissions", "Scheduler patches"], 1, "AWS runs the platform. Code, network and permissions are yours."),
("b:S3 bucket|dags/@0,0;s:Schedulers|@1,0;q:SQS|queue@2,0;w:Workers|Fargate, 1 to 25@2,1;g:Glue, Redshift|your services@1,1;c:CloudWatch|logs@0,1", "b>s;s>q;q>w;w>g;w>c",
["You copy a DAG to S3. | b=hi | ", "MWAA picks it up in about a minute. | s=ok | b>s:DAG", "At 02:00 tasks go to an SQS queue that AWS runs for you. | q=q | s>q", "The queue grows, so MWAA adds workers up to your maximum. | w=r | q>w q>w", "Workers use the execution role to call your services. | g=r | w>g", "Logs go to CloudWatch. When it is quiet, workers are removed again. | q=ok g=ok w=ok c=hi | w>c"]))

L("mwaa-create", "Before you click Create you need four things: <b>bucket, network, role, size</b>.",
"A versioned bucket with public access blocked, two private subnets in different zones, an execution role, and a class with worker limits. Creation takes about half an hour. The network can't be changed later, so get it right first.",
"Create నొక్కే ముందు నాలుగు కావాలి: S3 bucket (versioning on), రెండు private subnets, execution role, size. Network ని తర్వాత మార్చలేరు, కాబట్టి ముందే సరిగ్గా ఆలోచించండి.",
("Creation fails after 30 minutes. Where do you look first?", ["The DAG code", "The network: route to AWS services, security group", "The browser"], 1, "Most failed creations are a missing NAT gateway, endpoint or self-referencing rule."))

L("mwaa-deploy", "DAG files: <b>just copy</b>. Requirements and plugins: copy <b>and update the environment</b>.",
"A new DAG is live in about a minute. A new library changes the containers, so MWAA must restart them, which takes much longer. Deploy the library first and the DAG that needs it second, or the DAG shows an import error.",
"DAG file ని S3 కి copy చేస్తే చాలు, నిమిషంలో వస్తుంది. కానీ <code>requirements.txt</code>, <code>plugins.zip</code> మారితే environment update చేయాలి, దానికి ఎక్కువ time పడుతుంది. ముందు library, తర్వాత దాన్ని వాడే DAG.",
("You copied a new requirements.txt to S3 and nothing changed. Why?", ["S3 is slow", "The environment still points to the old object version", "Wrong bucket"], 1, "Update the environment with the new version id."),
("g:Git|merge to main@0,0;s:S3 bucket|@1,0;d:DAG files|live in ~1 min@2,0;r:requirements|needs an update@2,1;e:Environment|restarts@1,1", "g>s;s>d;s>r;r>e",
["You merge a pull request. CI copies the files to S3. | g=ok s=r | g>s", "DAG files are picked up without a restart. | s=ok d=ok | s>d", "A changed requirements.txt just sits there. | r=hi | s>r", "You tell MWAA to use the new version. | e=r | r>e:update", "If the install fails, MWAA goes back to the old version by itself. | r=ok e=ok | "]))

L("mwaa-iam", "Two doors. The <b>execution role</b> is what Airflow may do. The <b>user policy</b> is what a person may do in the UI.",
"The execution role may start Glue jobs and read secrets. It should not read your lake data: that right belongs to the Glue job's own role. For people, the end of the ARN decides their role: <code>/Viewer</code>, <code>/User</code>, <code>/Op</code> or <code>/Admin</code>.",
"రెండు వేరే విషయాలు: <b>execution role</b> = Airflow AWS లో ఏం చేయగలదు. <b>User policy</b> = మనిషి UI లో ఏం చేయగలడు (Viewer, User, Op, Admin). Data చదివే permission Airflow కి కాదు, Glue job role కి ఇవ్వండి.",
("An analyst should only look. Which ARN ending?", ["/Admin", "/Op", "/Viewer"], 2, "CreateWebLoginToken on the /Viewer role gives read-only access."),
("p:Person|SSO login@0,0;u:Airflow UI|as Viewer or Op@1,0;a:Airflow|execution role@1,1;g:Glue job|its own role@2,1;d:Lake data|S3@2,0", "p>u;u>a;a>g;g>d",
["A person signs in. The policy says /Viewer, so buttons are hidden. | p=hi u=ok | p>u", "Airflow has its own identity, the execution role. | a=hi | ", "It may start the Glue job and pass one role to it. | g=r | a>g:PassRole", "Glue reads the data with the job role. Airflow itself never needs that right. | d=ok g=ok | g>d"]))

L("mwaa-network", "Workers live in <b>private</b> subnets. They need a way out: a NAT gateway or VPC endpoints.",
"With NAT they can also reach the internet, for example PyPI or a vendor API. Without NAT you add an endpoint for each AWS service that you call, and you ship Python packages yourself in <code>plugins.zip</code>.",
"Workers private subnets లో ఉంటాయి. బయటకి వెళ్ళడానికి NAT gateway కావాలి, లేదా ప్రతి AWS service కి VPC endpoint. NAT లేకపోతే PyPI నుండి packages రావు, wheels ని <code>plugins.zip</code> లో పెట్టాలి.",
("No NAT, and a task hangs when it calls Glue. What is missing?", ["A Glue VPC endpoint", "A bigger worker", "More retries"], 0, "Without a route the call waits until it times out."))

L("mwaa-config", "You can't edit <code>airflow.cfg</code>. You set <b>key = value</b> options on the environment.",
"Three are worth knowing: the Secrets Manager backend, <code>operators.default_deferrable = True</code>, and <code>celery.worker_autoscale</code> for tasks per worker.",
"MWAA లో <code>airflow.cfg</code> file edit చేయలేరు, options గా ఇస్తారు. ముఖ్యమైనవి మూడు: Secrets Manager backend, <code>default_deferrable = True</code>, <code>celery.worker_autoscale</code>.",
("Which option makes operators deferrable by default?", ["core.parallelism", "operators.default_deferrable", "celery.worker_autoscale"], 1, "One line, and most waits stop using worker slots."))

L("mwaa-monitoring", "Watch three things: is the scheduler <b>alive</b>, is the queue <b>growing</b>, do all DAGs <b>load</b>?",
"A failed task alerts by itself through your callback. A dead scheduler does not: nothing fails because nothing runs. So put a CloudWatch alarm on the scheduler heartbeat, on queued tasks and on import errors.",
"Task fail అయితే callback alert వస్తుంది. కానీ scheduler ఆగిపోతే ఏదీ fail అవ్వదు, ఏదీ run అవ్వదు! అందుకే CloudWatch alarms: scheduler heartbeat, queued tasks, import errors.",
("Nothing failed last night, yet no data arrived. Which alarm would have told you?", ["Task failure", "Scheduler heartbeat", "S3 size"], 1, "No scheduler means no runs, and so no failures."))

L("mwaa-scaling", "First remove the waiting, then spread the start times, <b>then</b> buy capacity.",
"If everything starts at 02:00 and waits for Glue in worker slots, MWAA adds workers that only wait. Make the waits deferrable and move half of the DAGs to 02:20. Often the smaller class is enough.",
"అన్ని DAGs 2:00 కే start అయ్యి worker slots లో Glue కోసం wait చేస్తే, ఎక్కువ workers కి డబ్బు దండగ. ముందు deferrable చేయండి, తర్వాత start times ని విడగొట్టండి, చివరికి మాత్రమే పెద్ద size కొనండి.",
("300 tasks at 02:00, 90% are waits for Glue. First step?", ["Maximum workers = 25", "Make them deferrable", "A larger class"], 1, "Then only about 30 tasks need a slot."))

L("mwaa-api", "One AWS call starts a DAG from anywhere: <code>invoke-rest-api</code>.",
"You know Lambda and boto3, so it is short: <code>boto3.client('mwaa').invoke_rest_api(...)</code> with the DAG id and a <code>conf</code>. IAM does the login. Use it when another system must pass settings to the DAG.",
"Lambda నుండి DAG start చేయాలంటే boto3 లో ఒక call: <code>invoke_rest_api</code>. DAG id, <code>conf</code> పంపండి. Login ని IAM చూసుకుంటుంది.",
("What does the Lambda role need?", ["airflow:InvokeRestApi on the environment role", "A password", "SSH"], 0, "No tokens and no passwords, only IAM."),
("l:Lambda|boto3@0,0;m:MWAA API|IAM check@1,0;s:Scheduler|@1,1;d:DAG run|with your conf@2,1", "l>m;m>s;s>d",
["Something happens and your Lambda runs. | l=r | ", "It calls invoke_rest_api with the DAG id and a conf. | l=ok m=r | l>m:conf", "IAM says yes, and a DAG run is created. | m=ok s=r | m>s", "The tasks read the values from params. | s=ok d=r | s>d", "The Lambda is long gone. The DAG goes on alone. | d=ok | "]))

L("mwaa-cicd", "Nobody uploads by hand. <b>Merge = deploy.</b>",
"A pull request runs the checks. A merge copies the DAGs to dev, and after an approval to prod. GitHub gets a short-lived AWS role through OIDC, so no keys are stored. After each deploy the pipeline asks MWAA whether there are import errors.",
"చేత్తో S3 కి upload చేయకండి. PR → tests, merge → dev, approve → prod. GitHub లో AWS keys పెట్టకండి, OIDC role వాడండి. Deploy తర్వాత import errors ఉన్నాయా అని check చేయండి.",
("Why OIDC and not an access key in GitHub?", ["It is faster", "There is no long-lived secret to leak", "It is free"], 1, "The role is handed out for minutes and only to your repository."),
("p:Pull request|@0,0;t:Tests|load all DAGs@1,0;d:Dev MWAA|@2,0;a:Approval|@2,1;r:Prod MWAA|@1,1", "p>t;t>d;d>a;a>r",
["You open a pull request. | p=hi | ", "CI loads every DAG and runs the tests. | p=ok t=r | p>t", "Merged. CI syncs dags/ to the dev bucket. | t=ok d=r | t>d", "Import errors: 0. Someone approves. | d=ok a=ok | d>a", "The same files go to prod. | r=ok | a>r"]))

L("mwaa-iac", "Terraform builds the <b>house</b>. CI moves the <b>furniture</b>.",
"The environment, bucket, role and network change rarely, so they live in Terraform. DAGs change every day, so CI copies them. If both were in Terraform, a one-line DAG fix would need an infrastructure review.",
"Environment, bucket, role, network = Terraform. DAG files = CI. రెండూ కలిపితే చిన్న DAG fix కి కూడా infrastructure plan కావాల్సి వస్తుంది.",
("Where do DAG files belong?", ["In Terraform", "In the CI pipeline", "In the console"], 1, "Different speed, different pipeline."))

L("mwaa-cost", "You pay <b>by the hour</b> even when nothing runs, plus extra workers, plus logs.",
"Four levers, best first: deferrable waits, a smaller class, fewer environments, lower log levels. For a small team with two DAGs, MWAA Serverless or Step Functions costs a fraction.",
"ఏదీ run అవ్వకపోయినా గంటకి bill వస్తుంది. తగ్గించే మార్గాలు: deferrable, చిన్న class, తక్కువ environments, తక్కువ logs. రెండు DAGs మాత్రమే ఉంటే MWAA Serverless లేదా Step Functions చాలు.",
("Your environment sits idle 20 hours a day. What do you pay for those hours?", ["Nothing", "The environment and its minimum workers", "Only S3"], 1, "That is why right-sizing and consolidating matter."))

L("mwaa-upgrade", "3.2 → 3.3: <b>in place</b>. 2.x → 3.x: <b>new environment</b>.",
"A minor upgrade is one command, and MWAA goes back if it fails. Do dev first, wait a few days, then prod. AWS supports each version for at least 12 months, so plan about one upgrade a year.",
"3.2 → 3.3 ఒకే environment లో upgrade చేయొచ్చు. 2.x → 3.x కి కొత్త environment కావాలి. ముందు dev, కొన్ని రోజులు చూసి తర్వాత prod.",
("What do you change together with the version?", ["The VPC", "The constraints line in requirements.txt", "The bucket"], 1, "The pinned libraries must match the new Airflow version."))

L("serverless-what", "MWAA Serverless: <b>no environment</b>. A YAML file, and you pay per second of work.",
"It is to MWAA what Lambda is to EC2. Each task gets its own small container and its own role. You give up the Airflow UI and most non-AWS operators. It fits a handful of AWS-only workflows that run a few times a day.",
"Lambda కి EC2 ఎలాగో, MWAA Serverless కి MWAA అలాగ. Environment ఉండదు, run అయిన seconds కే bill. కానీ Airflow UI ఉండదు, workflow YAML లో రాయాలి. కొన్ని చిన్న AWS workflows కి బాగుంటుంది.",
("What do you lose compared with normal MWAA?", ["Glue support", "The Airflow UI", "IAM"], 1, "You watch runs through the API, CloudWatch and EventBridge."))

L("serverless-handson", "Four steps: <b>YAML, role, create-workflow, start-run</b>.",
"The YAML has the same words you already know: schedule, tasks, operator, dependencies. When you register it, AWS takes a snapshot. So if you change the file, you must call <code>update-workflow</code> or the old one keeps running.",
"నాలుగు steps: YAML రాయండి, role create చేయండి, <code>create-workflow</code>, <code>start-workflow-run</code>. YAML మార్చాక <code>update-workflow</code> చేయకపోతే పాతదే run అవుతుంది.",
("You edited the YAML in S3 but the old steps still run. Why?", ["Cache", "The workflow is a snapshot, update it", "Wrong region"], 1, "Registration copies the definition."))

L("project-layout", "Group DAGs <b>by business area</b>. Put shared code in one place.",
"<code>dags/lakehouse</code>, <code>dags/ingestion</code>, and <code>dags/common</code> for alerts, default settings and asset names. If every asset name is defined once, a typo can't break the link between two DAGs.",
"DAGs ని business area ప్రకారం folders లో పెట్టండి. Alerts, default_args, asset names లాంటి common code ని <code>dags/common</code> లో ఒకేసారి రాయండి.",
("Producer writes to <code>silver_order</code>, consumer waits for <code>silver_orders</code>. How do you prevent this?", ["Careful typing", "Define each asset once and import it", "Longer names"], 1, "Neither DAG shows an error. The consumer just never starts."))

L("project-1", "The pipeline every AWS interview asks for: <b>wait, transform, check, publish, tidy</b>.",
"Read it as a story. A marker file says the upload is complete. Glue MERGEs into silver. A quality gate stops bad data. Athena builds gold. Then the small files are joined. Every step can run twice without harm, so an error at 3 a.m. is one click to repeat.",
"ప్రతి AWS interview లో అడిగే pipeline: marker file కోసం wait → Glue MERGE (silver) → quality check → Athena (gold) → small files optimize. ప్రతి step రెండుసార్లు run అయినా data పాడవ్వదు.",
("The quality check fails. What do the dashboards show?", ["Wrong numbers", "Yesterday's good numbers", "An error page"], 1, "gold is not touched until the gate is passed."),
("w:Wait|_SUCCESS@0,0;g:Glue|bronze → silver@1,0;q:Quality gate|@2,0;o:Gold|Athena MERGE@2,1;m:Optimize|small files@1,1;a:Asset|gold ready@0,1", "w>g;g>q;q>o;g>m;o>a",
["Just after midnight. The sensor waits without using a worker. | w=df | ", "The _SUCCESS marker is there, so the upload is complete. | w=ok g=r | w>g", "Glue MERGEs by order_id. A rerun changes nothing. | g=ok q=r m=r | g>q g>m", "The gate checks nulls, duplicates and the row count. Fail here, and gold stays as it was. | q=ok m=ok | ", "Athena MERGEs one day into gold. | o=r | q>o", "gold announces itself. The Redshift DAG starts from that. | o=ok a=hi | o>a"]))

L("project-2", "Files arrive <b>any time</b>. Good ones go in, bad ones go to quarantine.",
"The trick is partial success. One broken file out of ten must not block the other nine. Each file is checked by its own mapped task, the good ones are merged together, and the bad ones are moved aside with an alert.",
"Files ఎప్పుడైనా రావచ్చు. 10 files లో ఒకటి పాడైతే మిగతా 9 ఆగకూడదు. ప్రతి file ని విడిగా check చేసి, మంచివి merge, చెడ్డవి quarantine folder కి, ఒక alert తో.",
("The same file is announced twice by SQS. What saves you?", ["A FIFO queue only", "A MERGE by business key", "A bigger pool"], 1, "SQS may deliver a message twice, so the write must be repeatable."),
("s:SQS|3 files@0,1;v1:check a|@1,0;v2:check b|@1,1;v3:check c|@1,2;m:Merge|EMR Serverless@2,0;q:Quarantine|+ alert@2,2", "s>v1;s>v2;s>v3;v1>m;v2>m;v3>q",
["Three files arrive and wake up the DAG. | s=hi | ", "One mapped check per file. | v1=r v2=r v3=r | s>v1 s>v2 s>v3", "a and b are fine. c is empty. | v1=ok v2=ok v3=no | ", "The good files go into one Spark merge. | m=r | v1>m v2>m", "The bad file is moved aside and someone is told. | m=ok q=hi | v3>q"]))

L("project-3", "The warehouse refresh starts <b>when gold is ready</b>, and finance signs off at month end.",
"It links three ideas: an asset as the schedule, dbt in its own container, and a branch that asks a person only once a month. Reports switch to the new tables in one step at the end, so nobody sees a half-built mart.",
"Gold asset update అవ్వగానే Redshift refresh మొదలవుతుంది. dbt సొంత container లో run అవుతుంది. నెల చివర మాత్రమే finance approve చేయాలి (branch + HITL). చివర్లో ఒకేసారి views మారుస్తారు.",
("Why does dbt run in ECS and not on the worker?", ["Speed", "Its libraries would clash with Airflow's", "Cost"], 1, "One container, one set of dependencies."))

L("project-4", "Every hour, take <b>exactly that hour</b> from the API. No gaps, no doubles.",
"Each run owns a window from start to end. If the run fails at 10:00 and works at 13:00, it still asks for its own window. A pool keeps you under the vendor's limit, and the files of that hour are replaced, not added.",
"ప్రతి run కి ఒక గంట window సొంతం. 10:00 run fail అయ్యి 13:00 కి మళ్ళీ run అయినా, తన window data నే అడుగుతుంది. Pool వల్ల vendor limit దాటదు. Files replace అవుతాయి, append కావు.",
("Airflow was down from 01:00 to 06:00. How do the five hours get loaded?", ["By hand", "catchup=True creates the five missed runs", "They are lost"], 1, "Each missed run asks for its own hour."))

L("project-5", "Refresh the chatbot's knowledge and <b>measure it</b> before users see it.",
"The step that shows seniority is the check. A fixed list of questions with known answers gives a score after each refresh. If the score falls below the line, a person decides. Without it, you notice a bad index only when users complain.",
"Knowledge base refresh అయ్యాక, తెలిసిన ప్రశ్నలతో quality score చూడండి. Score తగ్గితే మనిషి approve చేయాలి. ఈ check లేకపోతే users complain చేసేదాకా తెలియదు.",
("What is the golden question set for?", ["Training the model", "Comparing search quality before and after each refresh", "User support"], 1, "The same questions each time make the scores comparable."))

L("project-platform", "One DAG that keeps <b>every</b> Iceberg table healthy.",
"It asks the Glue catalog which tables want maintenance, maps over them, and compacts four at a time. Teams switch it on with a table property, so the platform team never edits a list.",
"అన్ని Iceberg tables ని ఒకే DAG maintain చేస్తుంది: Glue catalog నుండి list తీసుకుని, ప్రతి table కి ఒక mapped task, ఒకేసారి 4 మాత్రమే. Table property తో teams తామే on చేసుకుంటాయి.",
("Why limit it to four at a time?", ["Airflow allows only four", "Athena and the tables are shared with others", "To save disk"], 1, "Housekeeping should never slow down paying work."))

L("best-practices", "If a task can run <b>twice without harm</b>, almost every other problem gets smaller.",
"That is called idempotent. Overwrite the day, or MERGE by key, and never just append. Then retries, reruns and backfills are safe, and the 3 a.m. fix is one click. See it happen in Try it: press Run twice for each style.",
"ఒక task రెండుసార్లు run అయినా data ఒకేలా ఉండాలి: దీన్నే <b>idempotent</b> అంటారు. ఆ రోజు data ని overwrite చేయండి లేదా key తో MERGE చేయండి. Append మాత్రం వద్దు, retry అయితే double అవుతుంది.",
("Which load is safe to retry?", ["INSERT INTO … SELECT", "DELETE the day + INSERT, in one transaction", "Append to the S3 folder with new file names"], 1, "The result is the same however often it runs."))

L("performance", "Slow platform? Look at <b>parsing, then limits, then workers</b>, in that order.",
"Parsing: one file that reads S3 at the top slows down everything. Limits: tasks wait in \"scheduled\" although workers are idle. Workers: tasks wait in \"queued\". Each one shows up as a different state, so you can tell them apart in a minute.",
"Platform slow అయితే ఈ order లో చూడండి: 1) parsing (file పైభాగంలో S3 call), 2) limits (tasks \"scheduled\" లో ఆగాయి), 3) workers (tasks \"queued\" లో ఆగాయి).",
("Tasks wait in \"scheduled\" while the workers are half empty. What is it?", ["Too few workers", "A pool or concurrency limit", "Bad SQL"], 1, "The scheduler is not allowed to send them yet."))

L("debugging", "State → task log → the AWS service's log → platform logs. <b>Always in that order.</b>",
"The Airflow log often says only \"Glue job FAILED, run id jr_…\". The real reason is in the Glue log, so follow the id. If the task log is empty, the worker was killed, and most of the time that means memory.",
"ఎప్పుడూ ఇదే order: state → task log → Glue/Athena log → platform logs. Airflow log లో job run id ఉంటుంది, దాన్ని పట్టుకుని Glue log కి వెళ్ళండి. Task log ఖాళీగా ఉంటే worker kill అయ్యింది, ఎక్కువగా memory వల్ల.",
("The task log is empty and the state is failed. What happened?", ["A SQL error", "The worker process was killed", "Wrong cron"], 1, "It had no time to write. Look for SIGKILL in the worker log."),
("s:State|failed?@0,0;t:Task log|last lines@1,0;g:Glue log|the real error@2,0;p:Worker log|if the log is empty@1,1;f:Fix + clear|@2,1", "s>t;t>g;t>p;g>f;p>f",
["03:10, you are paged. First: which task, which state? | s=no | ", "Open the log of the last try. | t=hi | s>t", "It says: Glue job FAILED, run id jr_9a1e. | | ", "Follow the id into Glue. There is the real reason: a commit conflict. | g=no | t>g:jr_9a1e", "Had the task log been empty, you would look at the worker log. | p=hi | t>p", "Fix the cause, then clear the task. It is idempotent, so that is safe. | g=ok p=w f=ok | g>f"]))

L("observability", "Green does not mean <b>correct</b>.",
"A DAG can succeed with zero rows. Add a gate that checks the count, nulls and duplicates before you publish, and watch how fresh each gold table is. Lineage then tells you who is affected when something is late.",
"DAG green అయినా data తప్పు ఉండొచ్చు, 0 rows తో కూడా success అవుతుంది. అందుకే publish చేసే ముందు count, nulls, duplicates check చేసే gate పెట్టండి.",
("The upstream file was empty. The DAG is green. What was missing?", ["Retries", "A row-count check before publishing", "A pool"], 1, "Empty input is not an error to SQL."))

L("security", "No secrets in code. Smallest role that works. Private network. Deploy only through CI.",
"These four cover most of what a reviewer asks. Add one more from experience: never print rows or tokens in a task. Logs are readable by everyone who has Viewer access.",
"నాలుగు నియమాలు: code లో secrets వద్దు, కావాల్సినంత permission మాత్రమే, private network, CI ద్వారానే deploy. ఇంకొకటి: task logs లో customer data, tokens print చేయకండి, Viewer access ఉన్న అందరూ చూడగలరు.",
("A teammate prints the whole customer row to debug. Why is it a problem?", ["It is slow", "Personal data is now in the logs for every viewer", "Logs cost money"], 1, "Print ids and counts only."))
if __name__ == "__main__":
    import re
    html = open("../../airflow-de/index.html").read()
    ids = re.findall(r'<section class="lesson" id="([^"]+)" data-ch="([^"]+)"', html)
    print("no easy:", [i for i, c in ids if i not in E]); print("unknown:", [i for i in E if i not in dict(ids)]); print(len(E), sum(1 for e in E.values() if e["scene"]))
    for k, e in E.items():
        assert e["q"][2] < len(e["q"][1]), k
        if e["scene"]:
            n = {x.split(":", 1)[0] for x in e["scene"][0].split(";")}; ed = set(e["scene"][1].split(";"))
            for x in ed: assert set(x.split(">")) <= n, (k, x)
            for s in e["scene"][2]:
                p = s.split(" | "); 
                if len(p) != 3: p = [y.strip() for y in s.split("|")]; assert len(p) == 3, (k, s)
                for y in p[1].split(): assert y.split("=")[0] in n and y.split("=")[1] in "w q r ok no sk rt df hi".split(), (k, y)
                for y in re.findall(r"(\w+>\w+)", p[2]): assert y in ed, (k, y)
