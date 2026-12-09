/* ===================== WEEK 5: PROCESSING AND ORCHESTRATION ===================== */
F.lambdainv=svgf("Three ways Lambda gets invoked","0 0 760 340",
  tx(20,34,"Synchronous: caller waits",{a:"start",c:"h",s:1})+
  bx(20,46,150,50,"API Gateway","or SDK invoke",{s:1})+bx(300,46,150,50,"λ function","",{s:1,c:"a"})+tx(480,76,"result or error goes back;",{a:"start",c:"lbl",s:1})+tx(480,94,"the caller decides on retries",{a:"start",c:"lbl",s:1})+
  ar([[170,62],[298,62]],{s:1,c:"a"})+ar([[298,84],[172,84]],{s:1,dash:true})+pk([[170,62],[300,62]],{only:"1",c:"a"})+
  tx(20,140,"Asynchronous: event queued, retried",{a:"start",c:"h",s:2})+
  bx(20,152,150,50,"S3, SNS,","EventBridge",{s:2})+bx(190,152,90,50,"","internal|queue",{s:2,r:6})+bx(300,152,150,50,"λ function","2 retries",{s:2,c:"a"})+
  bx(580,152,160,50,"Destination","on success / failure",{s:2,c:"w"})+
  ar([[170,177],[188,177]],{s:2})+ar([[280,177],[298,177]],{s:2,c:"a"})+ar([[450,177],[578,177]],{s:2,c:"w"})+pk([[170,177],[300,177]],{only:"2",c:"a"})+
  tx(20,246,"Event source mapping: Lambda polls",{a:"start",c:"h",s:3})+
  bx(20,258,150,56,"SQS, Kinesis,","DynamoDB Streams, MSK",{s:3})+bx(190,258,90,56,"","poller|(batches)",{s:3,c:"t",r:6})+bx(300,258,150,56,"λ function","batch of records",{s:3,c:"a"})+
  bx(580,258,160,56,"Failures","bisect · DLQ · partial|batch response",{s:3,c:"w"})+
  ar([[188,286],[170,286]],{s:3,c:"t"})+ar([[280,286],[298,286]],{s:3,c:"t"})+ar([[450,286],[578,286]],{s:3,c:"w"})+pk([[170,286],[300,286]],{only:"3",c:"t"}),
 ["<b>Synchronous</b>: the caller (API Gateway, an SDK call, Step Functions) waits for the answer. Errors go straight back to the caller, which decides whether to retry.",
  "<b>Asynchronous</b>: S3, SNS and EventBridge hand the event to Lambda's internal queue and move on. Lambda retries twice on errors, then can send the event to an on-failure <b>destination</b> or DLQ.",
  "<b>Event source mapping</b>: Lambda itself polls a queue or stream and invokes your function with batches. Batch size, batching window and error handling are set on the mapping."]);

F.emr=svgf("Inside an Amazon EMR cluster","0 0 760 330",
  bx(20,30,150,60,"Step / notebook","spark-submit job",{s:1})+
  zn(200,14,370,300,"EMR cluster (EC2)","release emr-7.x",{s:1,c:"a"})+
  bx(220,64,150,64,"Primary node","YARN ResourceManager|On-Demand",{s:1,c:"a"})+
  ar([[170,60],[218,90]],{s:1,c:"a"})+
  [0,1].map(i=>bx(220+i*170,154,150,64,"Core node","HDFS + tasks|On-Demand",{s:2})).join("")+
  [0,1,2].map(i=>bx(220+i*116,240,104,58,"Task node","Spot",{s:3,c:"o"})).join("")+
  ar([[295,128],[295,152]],{s:2})+ar([[370,110],[462,152]],{s:2})+
  bx(600,64,140,80,"Amazon S3","input and output|(EMRFS)",{s:4,c:"t"})+
  ar([[540,186],[598,120]],{s:4,c:"t",both:true})+pk([[598,104],[540,180]],{only:"4",c:"t"})+
  bx(600,180,140,64,"Managed scaling","adds / removes nodes",{s:5,c:"b"})+
  ar([[598,226],[556,262]],{s:5,c:"b"}),
 ["You submit work as a <b>step</b> (spark-submit, Hive script…) or from a notebook. The <b>primary node</b> coordinates the cluster and runs YARN, which hands out CPU and memory.",
  "<b>Core nodes</b> run tasks and store HDFS data. Losing one can lose data, so keep them On-Demand.",
  "<b>Task nodes</b> only run tasks and store nothing permanent. They are perfect for cheap <b>Spot</b> instances: if AWS reclaims one, the work is simply retried.",
  "Input and output live in <b>S3</b> through EMRFS, so the cluster can be deleted when the job finishes without losing data.",
  "<b>Managed scaling</b> adds and removes core and task capacity to match the workload, within limits you set."]);

F.sfn=svgf("A pipeline as a Step Functions state machine","0 0 760 380",
  bx(300,14,160,44,"Start","S3 event via EventBridge",{s:1})+
  bx(300,80,160,50,"Crawl raw","StartCrawler",{s:1,c:"a"})+
  bx(300,152,160,50,"Run Glue job",".sync · Retry ×3",{s:2,c:"a"})+
  dm(380,246,90,34,"Rows > 0?",{s:3,c:"t"})+
  bx(100,310,180,50,"Parallel","Redshift COPY + Athena",{s:4,c:"o"})+
  bx(480,310,180,50,"Succeed","nothing to load",{s:3})+
  bx(560,152,180,50,"Catch → SNS alert","then Fail",{s:5,c:"w"})+
  ar([[380,58],[380,78]],{s:1})+ar([[380,130],[380,150]],{s:2,c:"a"})+ar([[380,202],[380,210]],{s:3,c:"t"})+
  ar([[290,246],[190,246],[190,308]],{s:4,c:"o"})+tx(240,238,"yes",{c:"lbl",tc:"o",s:4})+
  ar([[470,246],[570,246],[570,308]],{s:3})+tx(520,238,"no",{c:"lbl",s:3})+
  ar([[460,177],[558,177]],{s:5,c:"w",dash:true})+tx(510,168,"error",{c:"lbl",tc:"w",s:5})+
  pk([[380,58],[380,150],[380,212]],{only:"2",c:"a"}),
 ["An EventBridge rule starts an execution when new data lands. The first <b>Task</b> state starts a crawler through an SDK integration.",
  "The Glue job is started with the <b>.sync</b> (run a job) pattern: Step Functions waits until the job finishes. A <b>Retry</b> rule re-runs it up to 3 times with exponential backoff for temporary errors.",
  "A <b>Choice</b> state checks the job's output. If there are no new rows, the execution simply succeeds.",
  "If there are rows, a <b>Parallel</b> state loads Redshift and refreshes Athena partitions at the same time.",
  "If any step still fails after retries, <b>Catch</b> sends the error to an SNS alert and ends in a <b>Fail</b> state. Every execution's full history is visible in the console."]);

F.fanout=svgf("SNS fan-out to SQS queues","0 0 760 330",
  bx(20,130,140,62,"Orders service","publishes once",{s:1})+
  bx(200,130,140,62,"SNS topic","order-events",{s:1,c:"a"})+ar([[160,161],[198,161]],{s:1,c:"a"})+pk([[160,161],[200,161]],{only:"1",c:"a"})+
  [["Billing queue",""],["Analytics queue","filter: amount > 1000"],["Email queue",""]].map(([t,f],i)=>bx(400,20+i*90,150,58,t,f||"SQS",{s:2,c:"t"})).join("")+
  [49,139,229].map(y=>ar([[340,161],[398,y]],{s:2,c:"t"})).join("")+pk([[340,161],[400,49]],{only:"2",c:"t"})+pk([[340,161],[400,229]],{only:"2",c:"t",begin:1})+
  [49,139,229].map((y,i)=>bx(600,y-26,140,52,["Billing Lambda","Glue / Firehose","Email worker"][i],"",{s:3})).join("")+
  [49,139,229].map(y=>ar([[550,y],[598,y]],{s:3})).join("")+
  bx(400,282,150,40,"","DLQ after 5 failures",{s:4,c:"w",r:6})+ar([[475,258],[475,280]],{s:4,c:"w"}),
 ["A service publishes each event <b>once</b> to an SNS topic. It doesn't know or care who listens.",
  "SNS pushes a copy to every subscribed <b>SQS queue</b>. A <b>filter policy</b> lets the analytics queue receive only large orders.",
  "Each consumer reads its own queue at its own pace. If one consumer is slow or down, messages wait safely in its queue (up to 14 days).",
  "Messages that fail repeatedly (after <b>maxReceiveCount</b> attempts) move to a <b>dead-letter queue</b> for investigation."]);

F.cicd=svgf("CI/CD for a data pipeline","0 0 760 260",
  bx(20,90,120,64,"Git push","code + template",{s:1})+
  bx(170,90,120,64,"Build & test","CodeBuild: lint,|unit tests, synth",{s:2,c:"a"})+
  bx(320,90,120,64,"Deploy dev","CloudFormation|stack",{s:3,c:"t"})+
  bx(470,90,120,64,"Approval","manual or|data tests",{s:4,c:"o"})+
  bx(620,90,120,64,"Deploy prod","same template,|prod parameters",{s:5,c:"t"})+
  [[140,170],[290,320],[440,470],[590,620]].map(([a,b],i)=>ar([[a,122],[b-2,122]],{s:i+2})).join("")+
  pk([[140,122],[620,122]],{only:"5",dur:3})+
  tx(380,200,"CodePipeline runs every stage automatically on each change",{c:"lbl",tc:"a",s:1})+
  tx(380,224,"Infrastructure, Glue scripts, DAGs and Step Functions definitions are all versioned in Git",{c:"lbl",s:5}),
 ["A developer pushes code and infrastructure templates to a Git repository. <b>CodePipeline</b> starts automatically.",
  "<b>CodeBuild</b> runs linting, unit tests (for example PySpark tests on sample data) and builds or synthesises the templates.",
  "The stack is deployed to a <b>dev</b> account with CloudFormation (directly, or through CDK or SAM).",
  "A manual <b>approval</b>, or automated data tests, gate the release.",
  "The <b>same template</b> with production parameters is deployed to the prod account. Environments stay identical, and every change is reviewable and reversible."]);

add("proc","lambda","AWS Lambda",`
${learn(["What Lambda is and when it fits a data pipeline","Key limits: time, memory, storage, payload","Invocation types and error handling","Concurrency, cold starts and throttling","Lambda in a VPC, layers and container images"])}
<p><b>AWS Lambda</b> runs your code in response to events without servers. You upload a function (Python, Java, Node.js and others), choose its memory, and AWS runs as many copies as needed. You pay per request and per millisecond of run time.</p>
${F.lambdainv}
<h2>Limits you must know</h2>
${table(["Limit","Value"],[
 ["Maximum run time (timeout)","15 minutes"],
 ["Memory","128 MB to 10,240 MB; CPU grows with memory (about 6 vCPUs at the top)"],
 ["Temporary disk (/tmp)","512 MB by default, up to 10,240 MB"],
 ["Deployment package","50 MB zipped upload, 250 MB unzipped (including layers); container images up to 10 GB"],
 ["Layers","Up to 5 per function, for shared libraries"],
 ["Payload","6 MB request and response for synchronous calls; 1 MB for asynchronous events"],
 ["Concurrency","1,000 concurrent executions per Region by default (a soft limit you can raise)"]])}
${key("<p>Lambda is ideal for <b>short, event-driven, small-to-medium</b> work: validating a file when it lands, calling an API, light transformations, routing events, Firehose transformations. Anything that may run longer than 15 minutes or needs to process many gigabytes at once belongs in Glue, EMR or ECS/Fargate.</p>")}
<h2>Concurrency</h2>
<ul>
<li><b>Concurrency</b> = how many copies run at the same time. Above the limit, calls are <b>throttled</b> (synchronous callers get a 429 error; async events and pollers retry).</li>
<li><b>Reserved concurrency</b> guarantees a function a share of the account limit <i>and</i> caps it at that number, which protects a downstream database from being flooded.</li>
<li><b>Provisioned concurrency</b> keeps copies initialised and warm, removing <b>cold starts</b> (the delay when a new copy starts). <b>SnapStart</b> reduces cold starts for Java, Python and .NET.</li>
<li>For SQS sources, the event source mapping's <b>maximum concurrency</b> setting limits how many copies that queue can drive.</li>
</ul>
<h2>Errors and retries</h2>
<ul>
<li><b>Async</b>: two retries by default; configure the maximum event age and retries, and send failures to an <b>on-failure destination</b> (SQS, SNS, EventBridge, Lambda, S3) or a DLQ.</li>
<li><b>Event source mappings</b>: for streams, a failing batch blocks its shard until it succeeds or expires, so use bisect, retry limits and destinations. For SQS, failed messages become visible again and go to the queue's DLQ after maxReceiveCount. Return <b>partial batch responses</b> so only failed items are retried.</li>
<li>Set the SQS queue's <b>visibility timeout</b> to at least six times the function timeout.</li>
</ul>
<h2>Networking and packaging</h2>
<ul><li>A function attached to a <b>VPC</b> can reach private resources such as RDS or Redshift. To reach AWS services or the internet from there, it needs <b>VPC endpoints</b> or a <b>NAT gateway</b> (Week 1).</li><li><b>Layers</b> share libraries such as pandas or a database driver between functions. Large dependencies fit better in a <b>container image</b>.</li><li><b>Environment variables</b> hold configuration; secrets should come from Secrets Manager or Parameter Store, cached in the function.</li><li>Lambda can mount <b>EFS</b> for large shared files.</li></ul>
${tip("<p>“Process each file as it arrives, small files, no servers” → S3 event → <b>Lambda</b>.<br>“Job takes 40 minutes” → not Lambda: <b>Glue</b>, EMR or Fargate.<br>“Lambda overwhelms the RDS database” → <b>reserved concurrency</b> (or SQS max concurrency), RDS Proxy.<br>“Cold starts hurt latency” → <b>provisioned concurrency</b> or SnapStart.<br>“Lambda in a VPC can't reach S3” → add an <b>S3 gateway endpoint</b>.</p>")}
`,[
 {q:"What is the maximum run time of a Lambda function?",o:["15 minutes","5 minutes","1 hour","Unlimited"],a:[0],e:"Lambda functions time out at 15 minutes at most."},
 {q:"A Lambda function writing to RDS opens too many connections during spikes. Which TWO help?",o:["Set reserved concurrency to cap parallel copies","Use RDS Proxy to pool connections","Increase the function's memory","Use a larger /tmp","Switch to asynchronous invocation"],a:[0,1],e:"Capping concurrency limits connections; RDS Proxy pools and reuses them."},
 {q:"Which feature removes cold-start delay for a latency-sensitive function?",o:["Provisioned concurrency","Reserved concurrency","Layers","Destinations"],a:[0],e:"Provisioned concurrency keeps environments initialised."},
 {q:"A VPC-attached Lambda function times out when reading from S3. The VPC has no NAT gateway. What is the cheapest fix?",o:["Add an S3 gateway VPC endpoint","Increase the timeout","Give the function more memory","Remove the IAM role"],a:[0],e:"A gateway endpoint gives private, free access to S3 from the VPC."}
]);

add("proc","emr","Amazon EMR",`
${learn(["What EMR is and which frameworks it runs","Primary, core and task nodes","Saving money: Spot, Graviton, transient clusters, managed scaling","EMR on EC2, EMR on EKS and EMR Serverless","Security and storage choices","Choosing between Glue, EMR and EMR Serverless"])}
<p><b>Amazon EMR</b> is a managed platform for big-data frameworks: <b>Apache Spark</b>, Hive, Presto/Trino, HBase, Flink, Hudi, Iceberg and more. AWS installs and configures them on a cluster; you choose the instance types and the software, and keep a lot of control.</p>
${F.emr}
<h2>Node types</h2>
${table(["Node","Runs","Pricing advice"],[
 ["Primary (master)","Cluster management, YARN ResourceManager. One (or three for high availability)","On-Demand or Reserved"],
 ["Core","Tasks and HDFS storage","On-Demand; losing one can lose HDFS data"],
 ["Task","Tasks only, no HDFS","<b>Spot</b>: up to 90% cheaper, safe to lose"]])}
<p><b>Instance fleets</b> let you list several instance types and a mix of On-Demand and Spot targets, so EMR can find capacity when one type is scarce.</p>
<h2>Cluster styles</h2>
<ul><li><b>Transient</b> clusters start, run their steps, and terminate. Data is in S3, so nothing is lost. This is the cheapest pattern for scheduled batch jobs.</li><li><b>Long-running</b> clusters serve interactive users or HBase, with managed scaling to follow demand.</li><li><b>Bootstrap actions</b> install extra software when nodes start; <b>configuration classifications</b> set Spark or Hive options.</li></ul>
<h2>Three ways to run EMR</h2>
${table(["Option","What it is","Good for"],[
 ["EMR on EC2","Clusters of EC2 instances you size","Full control, HBase, custom setups, the lowest cost with Spot and Reserved"],
 ["EMR on EKS","Spark jobs on an existing Kubernetes (EKS) cluster","Teams already standardised on Kubernetes"],
 ["EMR Serverless","Submit Spark or Hive jobs; capacity scales automatically; pay per vCPU, memory and storage used. <b>Pre-initialised capacity</b> keeps workers warm for fast starts","Open-source Spark without managing clusters"]])}
<h2>Storage and security</h2>
<ul><li><b>S3 via EMRFS</b> for durable data; <b>HDFS</b> on core nodes for temporary, very fast intermediate data.</li><li><b>Security configurations</b> turn on encryption at rest (S3 and local disks) and in transit, and Kerberos authentication.</li><li><b>Runtime roles</b> give each job its own IAM role; <b>Lake Formation</b> integration enforces table, column and row permissions.</li><li>Clusters run in a private subnet; use VPC endpoints for S3.</li></ul>
<h2>Glue, EMR or EMR Serverless?</h2>
${table(["Need","Best fit"],[
 ["Serverless Spark ETL with catalog, bookmarks and data quality built in, least effort","AWS Glue"],
 ["Open-source Spark/Hive without clusters, more tuning freedom","EMR Serverless"],
 ["Full control, HBase, Presto, specific versions, lowest cost at large steady scale","EMR on EC2"],
 ["Migrating on-premises Hadoop/Spark jobs with minimal changes","EMR"]])}
${tip("<p>“Cut EMR cost for fault-tolerant batch work” → <b>Spot task nodes</b>, transient clusters, Graviton.<br>“Keep data after the cluster terminates” → store in <b>S3</b> (EMRFS), not HDFS.<br>“Run Spark without managing clusters, open-source compatible” → <b>EMR Serverless</b>.<br>“Migrate an on-premises Hadoop cluster” → <b>EMR</b>.</p>")}
`,[
 {q:"Which EMR node type is the safest choice for Spot Instances?",o:["Task nodes","Primary node","Core nodes","All nodes equally"],a:[0],e:"Task nodes hold no HDFS data, so losing them only means retrying tasks."},
 {q:"A nightly Spark job runs for 2 hours on a cluster that stays up all day. How can you cut cost most?",o:["Use a transient cluster that terminates after the job, with data in S3","Add more core nodes","Store output in HDFS","Use a larger primary node"],a:[0],e:"Paying only while the job runs removes 22 idle hours."},
 {q:"Which option runs open-source Spark jobs without managing any cluster?",o:["EMR Serverless","EMR on EC2","EMR on EKS","Amazon RDS"],a:[0],e:"EMR Serverless provisions and scales capacity automatically."},
 {q:"Where should an EMR job write results that must survive cluster termination?",o:["Amazon S3","HDFS on core nodes","The primary node's disk","Instance store on task nodes"],a:[0],e:"S3 is durable and independent of the cluster."}
]);

add("proc","step-functions","AWS Step Functions",`
${learn(["What a state machine is and the main state types","Standard versus Express workflows","Retry, Catch and error handling","Integration patterns: request-response, .sync and callbacks","Map and Distributed Map for parallel processing"])}
<p><b>AWS Step Functions</b> coordinates the steps of a process as a <b>state machine</b>: a diagram of states defined in JSON (Amazon States Language, ASL) or built visually in Workflow Studio. It calls more than 200 AWS services directly, keeps track of where each run (<b>execution</b>) is, and handles retries and errors for you.</p>
${F.sfn}
<h2>State types</h2>
${table(["State","Does"],[
 ["Task","Calls a service: Lambda, Glue, EMR, Athena, Redshift Data API, ECS, SNS, any AWS SDK action, or an HTTPS API"],
 ["Choice","Branches on values in the data"],
 ["Parallel","Runs fixed branches at the same time and waits for all"],
 ["Map","Runs the same steps for each item in a list"],
 ["Wait","Pauses for a time or until a timestamp"],
 ["Pass, Succeed, Fail","Pass data along, end successfully, end with an error"]])}
<h2>Standard or Express?</h2>
${table(["","Standard","Express"],[
 ["Maximum duration","1 year","5 minutes"],
 ["Execution semantics","Exactly once","At least once (asynchronous) or at most once (synchronous)"],
 ["Pricing","Per state transition","Per execution and its duration and memory"],
 ["History","Visible in the console for 90 days","Sent to CloudWatch Logs"],
 ["Use for","Long ETL pipelines, human approvals, anything that must not repeat","High-volume, short event processing (IoT, streaming transforms)"]])}
<h2>Error handling</h2>
<pre><code>"Run Glue job": {
  "Type": "Task",
  "Resource": "arn:aws:states:::glue:startJobRun.sync",
  "Parameters": { "JobName": "clean-orders" },
  "Retry": [{ "ErrorEquals": ["States.TaskFailed"],
              "IntervalSeconds": 60, "MaxAttempts": 3, "BackoffRate": 2 }],
  "Catch": [{ "ErrorEquals": ["States.ALL"], "Next": "Notify failure" }],
  "Next": "Rows loaded?"
}</code></pre>
<p>A failed Standard execution can be <b>redriven</b>: restarted from the failed step instead of from the beginning.</p>
<h2>Integration patterns</h2>
${table(["Pattern","Resource suffix","Behaviour"],[
 ["Request-response","(none)","Start the task and move on immediately"],
 ["Run a job","<code>.sync</code>","Start a job (Glue, EMR, Athena, ECS, another state machine) and <b>wait until it finishes</b>"],
 ["Wait for callback","<code>.waitForTaskToken</code>","Pause until something external sends the task token back, such as a human approval or a third-party system"]])}
<h2>Map and Distributed Map</h2>
<p>The <b>inline Map</b> state loops over a list in the state's input (up to about 40 items in parallel). <b>Distributed Map</b> runs up to <b>10,000 parallel child executions</b> over very large inputs, such as every object under an S3 prefix or every line of a CSV, and writes results back to S3. It's a simple way to process millions of files in parallel with Lambda or other tasks.</p>
${tip("<p>“Orchestrate Glue, Lambda and Redshift steps with retries and branching, serverless” → <b>Step Functions</b>.<br>“Wait for the Glue job to finish before the next step” → <b>.sync</b>.<br>“Pause until a manager approves” → <b>.waitForTaskToken</b>.<br>“Process 2 million S3 objects in parallel” → <b>Distributed Map</b>.<br>“Very high volume, short workflows, lowest cost” → <b>Express</b>.</p>")}
`,[
 {q:"A workflow must wait until a Glue job finishes before loading Redshift. Which integration pattern should the Task state use?",o:["Run a job (.sync)","Request-response","Wait for callback","A Wait state of 1 hour"],a:[0],e:".sync makes Step Functions wait for the job to complete."},
 {q:"Which workflow type fits an ETL pipeline that runs for 3 hours and must never run a step twice?",o:["Standard","Express","Either; they are identical","Neither"],a:[0],e:"Standard workflows run up to a year with exactly-once semantics."},
 {q:"How do you process 500,000 S3 objects in parallel with a Lambda function using Step Functions?",o:["Distributed Map over the S3 prefix","A Parallel state with 500,000 branches","A Choice state","A Wait state"],a:[0],e:"Distributed Map handles very large datasets with up to 10,000 concurrent child executions."},
 {q:"Which field makes a Task state try again automatically after a temporary failure?",o:["Retry","Catch","Next","ResultPath"],a:[0],e:"Retry defines errors, intervals, attempts and backoff; Catch handles errors after retries."}
]);

add("proc","mwaa-sns-sqs","MWAA, Glue workflows, SNS and SQS",`
${learn(["Choosing an orchestrator: Step Functions, MWAA, Glue workflows, EventBridge","How Amazon MWAA (managed Airflow) works","SNS for publish/subscribe and fan-out","SQS standard and FIFO queues, visibility timeout and dead-letter queues"])}
<h2>Which orchestrator?</h2>
${table(["Service","Best for","Watch out"],[
 ["Step Functions","Serverless, AWS-native workflows calling many services, with visual design, retries and pay-per-use","Logic lives in ASL JSON (or JSONata expressions)"],
 ["Amazon MWAA","Teams that use <b>Apache Airflow</b>, complex DAG dependencies, Python-defined workflows, open-source portability","An environment runs (and bills) all the time; you size it"],
 ["Glue workflows and triggers","Simple chains of Glue crawlers and jobs only","Glue resources only"],
 ["EventBridge Scheduler / rules","Starting things on a schedule or event","Not a multi-step orchestrator by itself"]])}
<h2>Amazon MWAA (Managed Workflows for Apache Airflow)</h2>
<p>Airflow describes a workflow as a <b>DAG</b> (directed acyclic graph) of <b>tasks</b> in Python. <b>MWAA</b> runs Airflow for you, including Airflow 3.x versions.</p>
<ul>
<li>You put DAG files, <code>requirements.txt</code> and plugins in an <b>S3 bucket</b>; MWAA picks them up.</li>
<li>The environment runs in <b>your VPC</b> (private subnets in two AZs). Choose an <b>environment class</b> (small, medium, large…) and the minimum and maximum number of workers; workers scale automatically.</li>
<li><b>Operators</b> call AWS services: GlueJobOperator, EmrServerlessStartJobOperator, RedshiftDataOperator, AthenaOperator, StepFunctionStartExecutionOperator and many more. <b>Sensors</b> wait for conditions such as a file in S3.</li>
<li>Connections and variables can be stored in <b>Secrets Manager</b>. Logs go to CloudWatch. Access to the Airflow UI is controlled with IAM.</li>
</ul>
<h2>Amazon SNS (Simple Notification Service)</h2>
<p>A <b>publish/subscribe</b> service: publishers send a message to a <b>topic</b>, and SNS <b>pushes</b> a copy to every subscriber: SQS queues, Lambda, HTTP(S) endpoints, email, SMS, Firehose.</p>
<ul><li><b>Filter policies</b> let each subscriber receive only the messages it cares about.</li><li><b>FIFO topics</b> keep order and remove duplicates when paired with SQS FIFO queues.</li><li>Messages up to 1 MiB.</li></ul>
${F.fanout}
<h2>Amazon SQS (Simple Queue Service)</h2>
<p>A fully managed <b>queue</b>: producers send messages, consumers <b>poll</b> and delete them after processing. It decouples systems and absorbs bursts.</p>
${table(["","Standard queue","FIFO queue"],[
 ["Delivery","At least once (rare duplicates)","Exactly-once processing (deduplication for 5 minutes)"],
 ["Order","Best effort","Strict order within a <b>message group</b>"],
 ["Throughput","Nearly unlimited","300 messages/s per API action (3,000 with batching); much higher in high-throughput mode"]])}
${table(["Setting","Meaning"],[
 ["Visibility timeout","After a consumer receives a message, it is hidden from others for this time (default 30 s, max 12 h). If not deleted in time, it reappears and is processed again"],
 ["Retention","1 minute to 14 days (default 4 days)"],
 ["Long polling","ReceiveMessage waits up to 20 s for messages: fewer empty responses, lower cost"],
 ["Dead-letter queue","After <b>maxReceiveCount</b> failed receives, a message moves to the DLQ"],
 ["Delay queue","Hide new messages for up to 15 minutes"],
 ["Message size","Up to 1 MiB; for larger payloads store the data in S3 and send a pointer (Extended Client Library)"]])}
${tip("<p>“Existing Airflow DAGs, move to AWS with minimal changes” → <b>MWAA</b>.<br>“One event must reach several independent consumers” → <b>SNS fan-out to SQS</b>.<br>“Decouple producer and consumer, absorb spikes” → <b>SQS</b>.<br>“Strict order per customer, no duplicates” → <b>SQS FIFO</b> with message group = customer ID.<br>“Messages processed twice because processing takes longer than 30 s” → raise the <b>visibility timeout</b>.</p>")}
`,[
 {q:"A team has 200 Airflow DAGs on-premises and wants to run them on AWS with minimal changes. What should it use?",o:["Amazon MWAA","AWS Step Functions","Glue workflows","EventBridge Scheduler"],a:[0],e:"MWAA runs Apache Airflow, so existing DAGs keep working."},
 {q:"One order event must be processed independently by billing, analytics and email systems. What is the best pattern?",o:["SNS topic with an SQS queue per consumer","One SQS queue shared by all three","Three separate API calls from the producer","A single Lambda doing everything"],a:[0],e:"SNS fan-out gives each consumer its own durable queue."},
 {q:"Messages in an SQS queue are processed twice. Processing takes about 2 minutes. What is the likely cause?",o:["The visibility timeout is shorter than the processing time","Long polling is enabled","The queue is FIFO","The retention period is too long"],a:[0],e:"If the message isn't deleted before the timeout ends, it becomes visible again."},
 {q:"Events for each customer must be processed in order, but different customers can be processed in parallel. What should you use?",o:["SQS FIFO queue with message group ID = customer ID","SQS standard queue","SNS standard topic","A delay queue"],a:[0],e:"FIFO keeps order within each message group while groups run in parallel."}
]);

add("proc","iac","CloudFormation, CDK, SAM and CI/CD",`
${learn(["Why infrastructure as code (IaC) matters for data pipelines","CloudFormation templates, stacks, change sets and StackSets","AWS CDK and AWS SAM","A CI/CD pipeline with CodePipeline and CodeBuild","Good practices: environments, testing and versioning"])}
<p><b>Infrastructure as code</b> means describing your buckets, Glue jobs, IAM roles and workflows in text files kept in Git, then letting a tool create them. Every environment is built the same way, changes are reviewed like code, and you can rebuild everything after a mistake.</p>
<h2>AWS CloudFormation</h2>
<ul>
<li>A <b>template</b> (YAML or JSON) lists <b>resources</b> with their properties, plus <b>parameters</b> (values per environment), <b>outputs</b>, mappings and conditions.</li>
<li>Deploying a template creates a <b>stack</b>. Updating the template updates the stack; if anything fails, CloudFormation <b>rolls back</b>.</li>
<li><b>Change sets</b> preview exactly what an update will change before you apply it.</li>
<li><b>Drift detection</b> finds resources that were changed by hand outside CloudFormation.</li>
<li><b>StackSets</b> deploy the same stack to many accounts and Regions.</li>
<li><b>DeletionPolicy: Retain</b> keeps important resources such as data buckets if the stack is deleted.</li>
</ul>
<pre><code>Resources:
  RawBucket:
    Type: AWS::S3::Bucket
    DeletionPolicy: Retain
    Properties:
      BucketEncryption:
        ServerSideEncryptionConfiguration:
          - ServerSideEncryptionByDefault: { SSEAlgorithm: aws:kms }
  CleanOrdersJob:
    Type: AWS::Glue::Job
    Properties:
      Role: !GetAtt GlueRole.Arn
      GlueVersion: "5.0"
      WorkerType: G.1X
      NumberOfWorkers: 10
      Command: { Name: glueetl, ScriptLocation: s3://code-bucket/clean_orders.py }</code></pre>
<h2>AWS CDK and AWS SAM</h2>
${table(["Tool","What it is","Good for"],[
 ["AWS CDK (Cloud Development Kit)","Define infrastructure in TypeScript, Python, Java, C# or Go. <code>cdk synth</code> generates CloudFormation; <b>constructs</b> package good defaults","Developers who prefer real code, loops and reusable components"],
 ["AWS SAM (Serverless Application Model)","A shorter template syntax for Lambda, API Gateway, Step Functions and DynamoDB, plus the SAM CLI to build, test locally and deploy","Serverless pipelines"],
 ["Terraform (third party)","Popular multi-cloud IaC tool","Organisations standardised on it; not tested in depth on the exam"]])}
${F.cicd}
<h2>CI/CD services</h2>
<ul><li><b>AWS CodePipeline</b>: runs the release stages automatically on every change.</li><li><b>AWS CodeBuild</b>: runs builds and tests in managed containers, defined in a <code>buildspec.yml</code>.</li><li><b>AWS CodeDeploy</b>: deploys application code to EC2, Lambda or ECS with strategies such as canary or blue/green.</li><li>Source: a Git repository such as GitHub, GitLab or Bitbucket via a <b>CodeConnections</b> connection.</li></ul>
<h2>Good practices for data pipelines</h2>
<ul><li>Separate <b>dev, test and prod</b> accounts; deploy the same template with different parameters.</li><li>Unit-test transformation code on small sample data; run data quality checks after deploying.</li><li>Version Glue scripts, Airflow DAGs and Step Functions definitions in Git, never edit them in the console in prod.</li><li>Keep secrets out of templates: reference Secrets Manager or Parameter Store.</li></ul>
${tip("<p>“Create identical pipelines in dev, test and prod repeatably” → <b>CloudFormation</b> (or CDK) with parameters.<br>“Preview changes before updating a stack” → <b>change set</b>.<br>“Deploy to 30 accounts in an organization” → <b>StackSets</b>.<br>“Define serverless functions and workflows concisely and test locally” → <b>SAM</b>.<br>“Automate test and deployment on every commit” → <b>CodePipeline + CodeBuild</b>.</p>")}
`,[
 {q:"What lets you preview the changes a CloudFormation update will make?",o:["A change set","Drift detection","A StackSet","An output"],a:[0],e:"Change sets show additions, modifications and replacements before execution."},
 {q:"A data bucket must not be deleted if its stack is deleted. What should you set?",o:["DeletionPolicy: Retain","A stack output","A parameter","Termination protection on the Glue job"],a:[0],e:"DeletionPolicy Retain keeps the resource when the stack goes."},
 {q:"Developers want to define infrastructure in Python with loops and reusable components. Which tool fits?",o:["AWS CDK","AWS SAM","CloudFormation JSON by hand","AWS Config"],a:[0],e:"CDK uses programming languages and synthesises CloudFormation."},
 {q:"Someone changed a Glue job's settings in the console. How can you find resources that no longer match the template?",o:["CloudFormation drift detection","Change sets","CloudTrail Lake only","Trusted Advisor"],a:[0],e:"Drift detection compares actual configuration with the template."}
]);

//@@EXTRA
addPractice("proc","proc-practice","Practice bank: processing and orchestration","Lambda, EMR, Step Functions, MWAA, SNS, SQS and infrastructure as code",[
 {d:1,q:"Small CSV files (under 5 MB) land in S3 a few hundred times a day. Each must be validated and converted to JSON within a minute. Which is the most cost-effective option?",
  o:["S3 event → Lambda function","A long-running EMR cluster","A Glue Spark job every minute","An EC2 instance polling the bucket"],a:[0],
  e:"Lambda runs per file, quickly, and costs nothing when idle.",
  w:["Event-driven and pay-per-use.","Expensive idle cluster.","Spark start-up and per-run minimums are wasteful for tiny files.","Pays for idle time and needs management."]},
 {d:1,q:"A Spark job on EMR runs 4 hours nightly. Most of the cluster is used only for computation. How can the team reduce cost most while keeping the job reliable?",
  o:["Use On-Demand primary and core nodes and Spot task nodes in an instance fleet, on a transient cluster","Run all nodes on Spot including the primary","Keep the cluster running all day for faster starts","Move output to HDFS"],a:[0],
  e:"Spot task nodes and terminating after the job give big savings safely.",
  w:["Cheap and safe.","Losing the primary node kills the cluster.","Pays for 20 idle hours.","HDFS disappears with the cluster."]},
 {d:1,q:"A data science team wants to run open-source Spark jobs with custom libraries, without managing clusters, and start quickly. What should they use?",
  o:["EMR Serverless with pre-initialised capacity","EMR on EC2 with long-running cluster","Lambda","Redshift"],a:[0],
  e:"EMR Serverless removes cluster management; pre-initialised workers start fast.",
  w:["Serverless and quick to start.","Cluster to manage.","15-minute limit and not for Spark.","A warehouse, not Spark."]},
 {d:3,q:"A Step Functions workflow runs a Glue job, then a Redshift load. The load starts before the Glue job finishes. What is the fix?",
  o:["Use the glue:startJobRun.sync integration","Add a Wait state of 10 minutes","Use an Express workflow","Add a Choice state"],a:[0],
  e:".sync waits for job completion.",
  w:["Correct pattern.","Fragile guess at duration.","Express doesn't support .sync for long jobs and caps at 5 minutes.","Doesn't wait."]},
 {d:3,q:"A nightly pipeline sometimes fails because a source API is briefly unavailable. Engineers want automatic retries with growing delays and an alert only if all retries fail. Which TWO Step Functions features do this?",
  o:["Retry with IntervalSeconds, MaxAttempts and BackoffRate","Catch that routes to an SNS notification","A Map state","An Express workflow","A Pass state"],a:[0,1],
  e:"Retry handles transient failures; Catch handles final failure.",
  w:["Exponential backoff retries.","Alerts after retries are exhausted.","For iterating items.","Changes semantics, not error handling.","Just passes data."]},
 {d:1,q:"An approval from a data steward is required before a dataset is published, which can take days. How should the workflow wait?",
  o:["Standard workflow with a .waitForTaskToken task that sends the token to the steward's approval app","Express workflow with a Wait state","A Lambda that sleeps until approval","A cron job checking a database"],a:[0],
  e:"The callback pattern pauses until the token is returned; Standard workflows can wait up to a year.",
  w:["Designed for human approval.","Express ends after 5 minutes.","Lambda stops after 15 minutes.","Fragile and needs infrastructure."]},
 {d:1,q:"A company must process 3 million small JSON files in S3 with a Lambda function, as fast as possible, and track failures. What should it use?",
  o:["Step Functions Distributed Map over the S3 prefix","One Lambda that loops over all files","A Parallel state with fixed branches","An SQS FIFO queue"],a:[0],
  e:"Distributed Map fans out up to 10,000 parallel children and reports failures.",
  w:["Massive parallelism with tracking.","15-minute limit.","Fixed number of branches.","Ordering limits throughput."]},
 {d:3,q:"A team already maintains 150 Airflow DAGs with complex cross-DAG dependencies. They want a managed service on AWS. What should they choose?",
  o:["Amazon MWAA","Glue workflows","EventBridge Scheduler","AWS Batch"],a:[0],
  e:"MWAA runs Airflow, keeping their DAGs.",
  w:["Managed Airflow.","Only for Glue resources, and a rewrite.","Starts targets; doesn't orchestrate DAGs.","Runs batch jobs, not Airflow."]},
 {d:1,q:"Order events must be consumed by three independent services, each at its own pace, without the producer knowing them. What design fits?",
  o:["SNS topic fan-out to three SQS queues","Producer calls each service's API","One SQS queue shared by all services","Three Kinesis shards"],a:[0],
  e:"SNS fan-out with per-consumer queues decouples completely.",
  w:["Decoupled and durable per consumer.","Tightly coupled.","Each message would go to only one service.","Shards don't map to consumers."]},
 {d:3,q:"A Lambda consumer of an SQS queue sometimes fails on certain messages, and they keep being retried forever, wasting money. What should you configure?",
  o:["A dead-letter queue with a maxReceiveCount on the source queue","A longer retention period","A delay queue","A FIFO queue"],a:[0],
  e:"After maxReceiveCount receives, messages move to the DLQ.",
  w:["Stops endless retries.","Keeps them longer.","Only delays new messages.","Doesn't stop retries."]},
 {d:3,q:"Messages in a standard SQS queue are sometimes processed twice by a Lambda function that takes 4 minutes. The function timeout is 5 minutes and the queue's visibility timeout is 3 minutes. What should you change?",
  o:["Set the visibility timeout to at least 6× the function timeout (30 minutes)","Reduce the function timeout to 1 minute","Turn on long polling","Use a delay queue"],a:[0],
  e:"AWS recommends a visibility timeout of at least six times the function timeout.",
  w:["Messages stay hidden while processing and retries happen.","Would cause failures.","Reduces empty receives, not duplicates.","Delays first delivery only."]},
 {d:3,q:"A data platform team must deploy the same Glue jobs, buckets and IAM roles into dev, test and prod accounts, and review every change before it is applied. What is best?",
  o:["CloudFormation (or CDK) templates in Git, deployed by CodePipeline with change sets and an approval step","Recreate resources manually in each account","Copy resources with the console's export feature","Use AWS Config rules"],a:[0],
  e:"IaC plus CI/CD gives repeatable, reviewed deployments.",
  w:["Repeatable and reviewable.","Error-prone.","No such end-to-end feature.","Config checks compliance, it doesn't deploy."]},
 {d:3,q:"A Lambda function in a private subnet must call the Glue API and read Secrets Manager. There is no NAT gateway, and traffic must stay private. What should you add?",
  o:["Interface VPC endpoints for Glue and Secrets Manager","An internet gateway route","A public IP on the function","A larger memory size"],a:[0],
  e:"Interface endpoints (PrivateLink) give private access to AWS APIs.",
  w:["Private access without NAT.","Lambda functions in a VPC don't get public IPs, and it breaks the requirement.","Not possible for Lambda.","Unrelated."]},
 {d:1,q:"A job must run inside a workflow for about 50 minutes using a Python script with heavy libraries, but doesn't need Spark. Which option fits best?",
  o:["A Glue Python shell job or an ECS Fargate task started by Step Functions","A Lambda function","An Express workflow","Athena"],a:[0],
  e:"Both run longer than 15 minutes without servers to manage.",
  w:["No time limit problem, no servers.","15-minute limit.","5-minute limit.","SQL engine, not Python."]},
 {d:3,q:"High-volume IoT events need a short workflow (validate, enrich, store) per event, about 2 seconds each, at 50,000 events per second, as cheaply as possible. Which workflow type fits?",
  o:["Step Functions Express workflows","Standard workflows","MWAA DAG per event","Glue workflows"],a:[0],
  e:"Express is built for high-volume, short executions and is priced per execution and duration.",
  w:["High volume, short, cheaper.","Priced per state transition, with lower start rates: costly at this scale.","Airflow isn't for per-event work.","Glue-only and batch-oriented."]}
]);

addInterview("proc","proc-interview","Interview questions: processing and orchestration","Lambda, EMR, Step Functions, MWAA, SQS/SNS and CI/CD for data pipelines",[
 {l:"b",q:"When would you not use Lambda in a data pipeline?",a:"<p>When a task can run longer than 15 minutes, needs more than 10 GB memory, processes large datasets that benefit from distributed computing, or needs heavy native dependencies or GPUs. Then I'd use Glue or EMR for Spark-scale work, or ECS/Fargate or a Glue Python shell job for long single-machine scripts. I also avoid Lambda when massive concurrency would overwhelm a downstream database, unless I cap concurrency or use RDS Proxy.</p>",f:"Concrete limits and the alternatives."},
 {l:"i",q:"Explain reserved versus provisioned concurrency.",a:"<p><b>Reserved</b> concurrency sets aside part of the account's concurrency for a function and also caps it at that value; it's free and I use it to protect downstream systems or guarantee capacity. <b>Provisioned</b> concurrency keeps a number of execution environments initialised so requests don't suffer cold starts; it costs money and is for latency-sensitive paths.</p>",f:"That reserved is both a floor and a ceiling."},
 {l:"i",q:"How do you make an EMR workload cheaper without hurting reliability?",a:"<p>Transient clusters that terminate after the job with data in S3; instance fleets with On-Demand primary and core nodes and Spot task nodes across several instance types; Graviton instances; managed scaling; right-sizing executors from Spark UI metrics; and Reserved Instances or Savings Plans for steady long-running clusters. For spiky jobs, compare EMR Serverless costs.</p>",f:"Several levers, and keeping primary/core off Spot."},
 {l:"b",q:"Glue, EMR or EMR Serverless: which would you pick for a new Spark ETL job?",a:"<p>Default to Glue for standard ETL: serverless, catalog and bookmark integration, data quality, lowest operations. Pick EMR Serverless when I need open-source Spark freedom (specific configs, libraries) without clusters. Pick EMR on EC2 when I need full control, other frameworks like HBase or Trino, or have large steady workloads where Spot and reservations make it cheapest.</p>",f:"A default plus clear reasons to deviate."},
 {l:"i",q:"Standard versus Express Step Functions workflows?",a:"<p>Standard: up to one year, exactly-once execution, full visual history, priced per state transition; right for ETL pipelines and approvals. Express: up to five minutes, at-least-once (async) semantics, priced by executions and duration, very high throughput; right for high-volume event processing. Express doesn't support the .sync and callback patterns for long jobs.</p>",f:"Semantics and pricing differences, not only duration."},
 {l:"i",q:"How do you handle failures in a Step Functions pipeline?",a:"<p>Retry blocks on each task for transient errors (with interval, max attempts and backoff, and specific error names such as Glue concurrent run limits), Catch blocks that route to a notification and a clean failure path, idempotent tasks so re-runs are safe, timeouts (TimeoutSeconds and heartbeats) so nothing hangs, and redrive to resume from the failed step. CloudWatch alarms on ExecutionsFailed and EventBridge rules on status changes alert the team.</p>",f:"Retries, catches, idempotency, timeouts, redrive and alerting."},
 {l:"i",q:"Step Functions or MWAA?",a:"<p>Step Functions for serverless, AWS-centric workflows: pay per use, no environment to run, deep service integrations, simple visual monitoring. MWAA when the team knows Airflow, has existing DAGs, needs complex scheduling semantics (backfills, catchup, cross-DAG dependencies, sensors) or portability to other platforms, accepting an always-on environment cost. Both can coexist: Airflow can trigger state machines.</p>",f:"Trade-offs, not a single winner."},
 {l:"b",q:"What is the difference between SNS and SQS?",a:"<p>SNS is publish/subscribe and push-based: one message is copied to all subscribers immediately and isn't stored. SQS is a queue and pull-based: messages are stored (up to 14 days) until one consumer processes and deletes them. Combined (SNS fan-out to SQS), each consumer gets its own durable copy and processes at its own pace.</p>",f:"Push versus pull, storage, and the fan-out pattern."},
 {l:"i",q:"What is the visibility timeout, and how do you set it with Lambda?",a:"<p>It's how long a received message stays hidden from other consumers. If processing doesn't delete it in time, it reappears and is processed again. With Lambda as the consumer, AWS recommends a visibility timeout of at least six times the function timeout, plus a DLQ with a sensible maxReceiveCount and partial batch responses.</p>",f:"The 6× rule and its connection to duplicates."},
 {l:"s",q:"How do you build CI/CD for a data platform?",a:"<p>Everything in Git: IaC (CDK or CloudFormation), Glue scripts, DAGs, state machine definitions, SQL. On a pull request, CodeBuild (or GitHub Actions) lints, runs unit tests on PySpark logic with small fixtures, and synthesises templates. After merge, CodePipeline deploys to dev, runs integration and data quality tests on sample data, then promotes the same artifacts to test and prod accounts with change sets and an approval gate. Secrets come from Secrets Manager, never templates; data buckets have Retain policies.</p>",f:"Testing data logic, environment promotion and safety for stateful resources."},
 {l:"s",q:"Design an orchestration for a daily pipeline with 40 source tables that must be loaded in parallel, then aggregated.",a:"<p>EventBridge Scheduler starts a Standard state machine. A Map state (or Distributed Map for many items) iterates the table list from a config file in S3, running a parameterised Glue job per table with .sync, a concurrency limit to respect Glue and source limits, and per-item retries; failures are collected rather than stopping everything. After the Map, a Choice decides whether enough tables succeeded, then a Redshift Data API step runs the aggregations. Catch paths notify through SNS; the run is idempotent so redrive is safe.</p>",f:"Config-driven fan-out, concurrency control, partial failure handling."}
]);
