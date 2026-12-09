/* ===================== WEEK 3: GLUE AND ATHENA ===================== */
F.gluecat=svgf("How a crawler fills the Data Catalog","0 0 760 340",
  zn(20,20,210,230,"S3: s3://lake/sales/","",{s:1,c:"g"})+
  ["dt=2026-12-06/","dt=2026-12-07/","dt=2026-12-08/"].map((t,i)=>bx(36,62+i*52,178,40,"",t,{s:1,mono:true,r:6})).join("")+
  bx(36,218,178,26,"","part-0.parquet …",{s:1,mono:true,r:5})+
  bx(36,280,178,40,"","dt=2026-12-09/",{only:"5",mono:true,r:6,c:"o"})+tx(124,334,"new folder arrives",{c:"lbl",tc:"o",only:"5"})+
  bx(280,70,150,80,"Crawler","runs classifiers|on a sample",{s:2,c:"t"})+
  ar([[230,110],[278,110]],{s:2,c:"t"})+pk([[230,110],[280,110]],{only:"2",c:"t"})+
  zn(480,20,260,200,"Glue Data Catalog","database: sales_db",{s:3,c:"a"})+
  bx(496,72,228,136,"table: orders","columns: order_id, amount, dt|location: s3://lake/sales/|format: Parquet|partitions: dt (3)",{s:3,al:"l"})+
  ar([[430,110],[478,110]],{s:3,c:"a"})+pk([[430,110],[480,110]],{only:"3"})+
  ["Athena","EMR","Spectrum","Glue jobs"].map((t,i)=>bx(260+i*122,262,110,48,t,"",{s:4})).join("")+
  [[530,315],[575,437],[620,559],[665,681]].map(([x0,x1])=>ar([[x0,220],[x1,260]],{s:4,c:"a"})).join("")+
  tx(498,332,"all four read the same table definition",{c:"lbl",tc:"a",s:4}),
 ["Files sit in S3, organised in partition folders such as <code>dt=2026-12-08/</code>.",
  "A <b>crawler</b> reads a sample of the files. Its <b>classifiers</b> recognise the format (Parquet, CSV, JSON…) and the columns.",
  "It creates or updates a <b>table</b> in the Data Catalog: column names and types, S3 location, format and partitions. The data itself never moves.",
  "Athena, EMR, Redshift Spectrum and Glue jobs all read the same table definition, then read the files from S3 directly.",
  "When a new partition folder arrives, it must be registered: re-run the crawler, run <code>ALTER TABLE ADD PARTITION</code> or <code>MSCK REPAIR TABLE</code>, or use <b>partition projection</b> so no registration is needed."]);

F.glueetl=svgf("One run of a Glue ETL job","0 0 760 350",
  bx(20,24,150,58,"Trigger","schedule, event or|workflow step",{s:1,c:"t"})+
  zn(20,110,200,210,"raw/orders/","",{s:1,c:"g"})+
  [["f1.json","done"],["f2.json","done"],["f3.json","new"],["f4.json","new"]].map(([t,st],i)=>bx(36,152+i*40,168,32,"",t+(st==="done"?"  (processed)":"  (new)"),{s:1,mono:true,r:6,c:st==="new"?"b":""})).join("")+
  zn(250,24,270,222,"Glue job","10 × G.1X workers (10 DPUs)",{s:2,c:"a"})+
  bx(266,88,100,50,"Driver","",{s:2})+[0,1,2,3].map(k=>bx(382+(k%2)*66,88+Math.floor(k/2)*58,58,50,"","worker",{s:2,r:6})).join("")+
  bx(266,198,238,38,"","fix types · dedupe · map",{s:4,c:"o",r:6})+
  bx(250,270,270,54,"Job bookmark","last run read up to f2.json",{s:3,c:"t"})+
  tx(385,340,"bookmark moves to f4.json",{c:"lbl",tc:"o",s:6})+
  ar([[170,54],[248,64]],{s:1,c:"t"})+
  ar([[204,248],[264,166]],{s:3,c:"b"})+ar([[204,288],[264,178]],{s:3,c:"b"})+pk([[204,248],[266,166]],{only:"3",c:"b"})+pk([[204,288],[266,178]],{only:"3",c:"b",begin:.5})+
  zn(560,24,180,300,"clean/orders/","Parquet",{s:5,c:"o"})+
  ["order_date=12-06/","order_date=12-07/","order_date=12-08/"].map((t,i)=>bx(572,86+i*50,156,38,"",t,{s:5,mono:true,r:6})).join("")+
  ar([[520,140],[570,140]],{s:5,c:"o"})+pk([[520,140],[572,140]],{only:"5",c:"o"})+
  bx(572,250,156,56,"CloudWatch","logs + metrics",{s:6,c:"b"}),
 ["A <b>trigger</b> starts the job: a schedule, an event (for example a file arriving), or the previous step of a workflow.",
  "Glue starts the workers you asked for, here 10 × G.1X. You pay per <b>DPU-hour</b>, billed by the second with a 1-minute minimum.",
  "The <b>job bookmark</b> remembers which files were processed last time, so only the new files (f3, f4) are read. A push-down predicate can also skip whole partitions.",
  "The script transforms the data in parallel: fix data types, drop bad rows, remove duplicates, rename columns.",
  "It writes Parquet files to the target, partitioned by order_date.",
  "When the run succeeds, the bookmark moves forward and logs and metrics go to CloudWatch. A failed run does not move the bookmark, so a re-run reads the same files again."]);

F.dq=svgf("A data quality gate in a pipeline","0 0 760 270",
  bx(20,96,140,72,"New batch","orders, 8 Dec",{s:1})+
  zn(205,30,250,210,"DQDL ruleset","checked by Glue Data Quality",{s:2,c:"t"})+
  ['IsComplete "order_id"','IsUnique "order_id"','ColumnValues "amount" > 0','RowCount > 1000'].map((r,i)=>tx(220,104+i*32,r,{a:"start",c:"m",s:2})).join("")+
  [0,1,2,3].map(i=>tx(436,104+i*32,"✓",{c:"h",tc:"o",only:i===2?"2 3 all":"2 3 4 5 all"})).join("")+tx(436,168,"✗",{c:"h",tc:"w",only:"4 5"})+
  ar([[160,132],[203,132]],{s:1})+pk([[160,132],[205,132]],{only:"1"})+
  bx(520,30,220,60,"Curated table","dashboards read this",{s:3,c:"o"})+ar([[455,90],[518,62]],{s:3,c:"o"})+pk([[455,90],[520,62]],{only:"3",c:"o"})+
  bx(520,112,220,60,"Quarantine prefix","s3://lake/quarantine/",{s:4,c:"w"})+ar([[455,140],[518,142]],{s:4,c:"w"})+pk([[455,140],[520,142]],{only:"4",c:"w"})+
  bx(520,196,220,56,"Alert","EventBridge → SNS",{s:5,c:"t"})+ar([[455,200],[518,222]],{s:5,c:"t"})+pk([[455,200],[520,222]],{only:"5",c:"t"}),
 ["A new batch of orders arrives from the ETL job.",
  "<b>Glue Data Quality</b> evaluates the DQDL rules: order_id is never empty and never repeated, amounts are positive, and the batch has a sensible number of rows.",
  "All rules pass, so the batch is written to the curated table.",
  "If a rule fails (here, some amounts are zero or negative), the job sends the batch, or just the failing rows, to a <b>quarantine</b> location instead…",
  "…and the result is published to EventBridge, which sends an SNS alert to the team. Bad data never reaches the dashboards."]);

F.athena=svgf("What happens when you run an Athena query","0 0 760 330",
  bx(20,30,150,64,"Analyst or BI tool","SQL, JDBC/ODBC, API",{s:1})+
  zn(205,20,230,150,"Athena workgroup","limit: 1 TB per query",{s:1,c:"a"})+bx(222,80,196,76,"","SELECT SUM(amount)|FROM orders|WHERE dt = '2026-12-08'",{s:1,mono:true,r:6})+
  ar([[170,62],[203,62]],{s:1,c:"a"})+pk([[170,62],[205,62]],{only:"1"})+
  bx(205,210,230,60,"Glue Data Catalog","table, columns, partitions",{s:2,c:"t"})+ar([[320,170],[320,208]],{s:2,c:"t",both:true})+
  zn(480,20,260,190,"S3 data lake (Parquet)","",{s:3,c:"g"})+
  ["dt=12-05","dt=12-06","dt=12-07","dt=12-08","dt=12-09","dt=12-10"].map((t,i)=>bx(494+(i%2)*120,62+Math.floor(i/2)*46,110,36,"",t,{s:3,mono:true,r:6,c:i===3?"o":""})).join("")+
  `<g data-s="3">${[0,1,2,4,5].map(i=>`<rect x="${494+(i%2)*120}" y="${62+Math.floor(i/2)*46}" width="110" height="36" rx="6" class="skip skipL"/>`).join("")}</g>`+
  ar([[435,126],[478,126]],{s:3,c:"o"})+pk([[435,126],[480,126]],{only:"3",c:"o"})+tx(610,202,"only one partition, two columns",{c:"lbl",tc:"o",s:3})+
  bx(480,240,260,60,"Query results","s3://athena-results/…csv",{s:4,c:"b"})+ar([[435,130],[478,262]],{s:4,c:"b"})+
  bx(20,240,170,60,"You pay for","data scanned (~5 USD/TB)",{s:5,c:"t"}),
 ["You run SQL from the console, a JDBC/ODBC tool or the API, inside a <b>workgroup</b>.",
  "Athena looks up the table in the <b>Glue Data Catalog</b>: columns, format, S3 location and partitions.",
  "It reads only the partitions in the WHERE clause, and only the columns the query uses, directly from S3. Nothing is loaded anywhere first.",
  "The result is written as a file to the workgroup's S3 result location and shown to you.",
  "You pay for the data scanned: about 5 USD per TB, with a 10 MB minimum per query. The workgroup can cap how much one query may scan."]);

add("glue","glue-catalog","Glue Data Catalog and crawlers",`
${learn(["What the Data Catalog stores, and what it doesn't","Databases, tables and partitions","How crawlers and classifiers discover schemas","Five ways to register new partitions, including partition projection","Partition indexes, the Schema Registry and connections"])}
<p>The <b>AWS Glue Data Catalog</b> is the central list of every table in your data lake: what columns it has, where its files live, what format they are in and how they are partitioned. It stores <b>metadata only</b>; the data stays in S3 (or in the database it describes).</p>
${simple("<p>The Data Catalog is the <b>index card cabinet</b> of a library. Each card says what a book is about, which shelf it is on and how it is organised. The books themselves stay on the shelves. Athena, EMR and Redshift are readers who check the card first, then walk to the shelf.</p>")}
${F.gluecat}
<h2>What is inside the catalog</h2>
${table(["Object","What it holds","Example"],[
 ["Database","A folder that groups tables","sales_db"],
 ["Table","Column names and types, S3 location, file format (and the SerDe that reads it), partition keys, table properties","orders: order_id string, amount decimal(10,2), dt string; s3://lake/sales/; Parquet"],
 ["Partition","One value of the partition keys and its S3 folder","dt=2026-12-08 → s3://lake/sales/dt=2026-12-08/"],
 ["Connection","How to reach a database or network: JDBC URL, VPC, subnet, security group, credentials (ideally from Secrets Manager)","postgres-orders-conn"]])}
<p>The catalog is <b>Apache Hive metastore compatible</b>, so Athena, EMR (Spark, Hive, Trino), Redshift Spectrum, Glue jobs and SageMaker can all use it. There is one catalog per account per Region. Who may see or change which table is controlled by IAM and, for fine-grained control, by Lake Formation (Week 8).</p>
<h2>Crawlers</h2>
<p>A <b>crawler</b> connects to a data store, reads a sample, works out the schema and creates or updates catalog tables. It can crawl S3, JDBC databases, DynamoDB, DocumentDB and others, on demand or on a schedule.</p>
<ul>
<li><b>Classifiers</b> recognise the format. Built-in ones cover CSV, JSON, Parquet, ORC, Avro, XML and common logs. <b>Custom classifiers</b> (grok patterns, XML tags, JSON paths, CSV options) handle unusual files.</li>
<li><b>Include and exclude patterns</b> decide which folders and files are crawled.</li>
<li><b>Schema change policy</b>: update the table, add new columns only, ignore changes, or just log them. You can also mark deleted objects as deprecated or delete them from the catalog.</li>
<li><b>Recrawl policy</b>: crawl everything every time, crawl only <b>new folders</b> (incremental), or crawl based on <b>S3 event notifications</b> sent to an SQS queue, which is the fastest for big buckets.</li>
<li>A crawler needs an IAM role that can read the data and write to the catalog.</li>
</ul>
${trap("<p>If files in one folder have different schemas, or the folder layout is inconsistent, a crawler may create <b>many small tables</b> instead of one partitioned table. Keep a consistent layout, or set the crawler option to group compatible schemas into a single table.</p>")}
<h2>Registering new partitions</h2>
<p>Queries only see partitions that the catalog knows about. A new folder <code>dt=2026-12-09/</code> is invisible until it is registered.</p>
${table(["Method","How","Best when"],[
 ["Re-run the crawler","Scheduled or event-based crawl","You also want schema changes detected"],
 ["MSCK REPAIR TABLE","Athena scans the table's S3 location for Hive-style folders","Occasional catch-up; slow on tables with many partitions"],
 ["ALTER TABLE … ADD PARTITION","The pipeline adds exactly the partition it just wrote","You know the new partition value"],
 ["Glue API (BatchCreatePartition) or the job's catalog update option","A Glue job updates the catalog as it writes (enableUpdateCatalog)","The writing job should keep the catalog in step"],
 ["Partition projection","Athena calculates partitions from rules in the table properties; nothing is stored","Very many, predictable partitions (dates, hours, IDs in a known range)"]])}
${key("<p><b>Partition projection</b> is an Athena feature. It makes queries on heavily partitioned tables faster (no catalog lookups) and removes the need to register partitions at all. Other engines such as EMR or Redshift Spectrum don't use projection, so they still need registered partitions.</p>")}
<h2>Partition indexes</h2>
<p>When a table has tens of thousands of partitions, fetching the partition list can dominate query time. A <b>partition index</b> on the partition keys (up to three per table) lets Athena, Spark and Glue fetch only the partitions that match the filter.</p>
<h2>Glue Schema Registry</h2>
<p>For streaming data, the <b>Schema Registry</b> stores versioned schemas (Avro, JSON Schema, Protobuf). Producers and consumers (Kinesis, MSK, Lambda, Flink) look the schema up, and a <b>compatibility mode</b> (backward, forward, full, none) rejects changes that would break consumers.</p>
<h2>Iceberg tables in the catalog</h2>
<p>The catalog also holds Apache Iceberg tables (Week 7), and can run <b>automatic compaction</b> and snapshot clean-up for them so the small-files problem is handled for you.</p>
${tip("<p>“Query new partitions without running crawlers, many date/hour partitions” → <b>partition projection</b>.<br>“Detect schema changes automatically” → <b>crawler</b> with a schema change policy.<br>“Crawling a huge bucket takes hours” → <b>S3 event-based</b> or <b>new-folders-only</b> crawls.<br>“Streaming producers must not break consumers when fields change” → <b>Glue Schema Registry</b> with a compatibility mode.</p>")}
${lab("<p>Upload a few Parquet or CSV files into two date folders, run a crawler, and query the table in Athena. Add a third folder and query again: notice it's missing until you run <code>MSCK REPAIR TABLE orders;</code>.</p>")}
`,[
 {q:"What does the Glue Data Catalog store for an S3 table?",o:["A full copy of the data in a database","Metadata: columns, types, S3 location, format and partitions","Only the file names","The query results"],a:[1],e:"The catalog stores metadata only; the data stays in S3."},
 {q:"A table is partitioned by date and hour, and a new hour folder lands every hour. Athena users must see new data immediately without crawlers. What should you use?",o:["Run MSCK REPAIR TABLE every minute","Partition projection","A bigger crawler","Convert the data to CSV"],a:[1],e:"Partition projection computes partitions from configured rules, so no registration is needed."},
 {q:"Crawling a bucket with millions of objects takes hours each night. How can recrawls be made faster?",o:["Crawl only new folders, or use S3 event-based crawling","Delete old data","Use a larger worker type","Switch the files to JSON"],a:[0],e:"Incremental and event-based crawls avoid re-reading the whole bucket."},
 {q:"Streaming producers add fields to Avro records. Consumers must not break. Which feature enforces this?",o:["Glue Schema Registry with a compatibility mode","A crawler schedule","Partition indexes","Job bookmarks"],a:[0],e:"The Schema Registry versions schemas and rejects changes that violate the chosen compatibility mode."}
]);

add("glue","glue-etl","Glue ETL jobs",`
${learn(["The three kinds of Glue job","Worker types, DPUs and how you're billed","DynamicFrames and the most useful transforms","Job bookmarks and push-down predicates","Flex, auto scaling and file grouping","Monitoring and fixing slow or failing jobs"])}
<p>A <b>Glue ETL job</b> is a script that Glue runs for you on serverless workers. You write (or generate) the code, choose how many workers, and Glue does the rest: starts the machines, runs Spark, stops them, and bills you only for the time used.</p>
${F.glueetl}
<h2>Three kinds of job</h2>
${table(["Job type","Runs","Use for"],[
 ["Spark (ETL)","Apache Spark with PySpark or Scala on many workers","Large batch transformations: the default choice"],
 ["Spark Streaming","Spark Structured Streaming in micro-batches, reading Kinesis or Kafka/MSK","Near-real-time ETL from streams"],
 ["Python shell","Plain Python on a single small machine (1/16 or 1 DPU)","Small tasks: calling an API, running SQL against Redshift, moving a few files"]])}
<p>Current Glue versions (5.x) run Spark 3.5 with Python 3. Choose the newest version for new jobs; it starts faster and has the latest connectors.</p>
<h2>Workers, DPUs and cost</h2>
<p>A <b>DPU</b> (Data Processing Unit) is 4 vCPUs and 16 GB of memory. You choose a <b>worker type</b> and a <b>number of workers</b>:</p>
${table(["Worker type","DPUs per worker","Good for"],[
 ["G.025X","0.25","Small, low-volume streaming jobs"],
 ["G.1X","1","Most batch jobs"],
 ["G.2X","2","Memory-heavy jobs: big joins, wide rows, ML transforms"],
 ["G.4X, G.8X","4, 8","Very demanding jobs with large shuffles or aggregations"]])}
<p>You pay per <b>DPU-hour</b> (about 0.44 USD in us-east-1), billed per second with a 1-minute minimum. Ten G.1X workers for 30 minutes is 10 × 1 × 0.5 = 5 DPU-hours.</p>
<ul>
<li><b>Flex execution</b>: runs non-urgent Spark jobs on spare capacity for about a third less. Jobs may wait longer to start, so it suits nightly or test jobs, not tight deadlines.</li>
<li><b>Auto scaling</b>: you set the maximum workers; Glue adds and removes workers during the run as the work requires.</li>
<li><b>Timeouts and retries</b>: set a job timeout so a stuck job doesn't run (and bill) for hours, and a retry count for transient failures.</li>
</ul>
<h2>DynamicFrames and transforms</h2>
<p>Glue adds the <b>DynamicFrame</b> on top of the Spark DataFrame. Each record carries its own schema, so it copes with messy data where a column is sometimes a string and sometimes a number. Convert freely with <code>toDF()</code> and <code>DynamicFrame.fromDF()</code>.</p>
${table(["Transform","What it does"],[
 ["ApplyMapping","Rename columns and change their types in one step"],
 ["ResolveChoice","Fix a column that holds mixed types: cast it, split it into two columns, or make it a struct"],
 ["Relationalize","Flatten nested JSON into a root table plus child tables for arrays"],
 ["DropNullFields, Filter, Join, SplitFields","Common cleaning and reshaping steps"],
 ["Detect sensitive data","Find PII (emails, phone numbers, IDs) and redact or hash it"]])}
<pre><code>orders = glueContext.create_dynamic_frame.from_catalog(
    database="sales_db", table_name="orders_raw",
    push_down_predicate="dt >= '2026-12-01'",        # skip older partitions
    transformation_ctx="orders")                     # needed for bookmarks
clean = ApplyMapping.apply(frame=orders, mappings=[
    ("order_id","string","order_id","string"),
    ("amount","string","amount","decimal(10,2)"),
    ("dt","string","order_date","date")], transformation_ctx="clean")
glueContext.write_dynamic_frame.from_options(
    frame=clean, connection_type="s3", format="parquet",
    connection_options={"path":"s3://lake/clean/orders/","partitionKeys":["order_date"]},
    transformation_ctx="write")
job.commit()                                         # moves the bookmark</code></pre>
<p><b>Glue Studio</b> builds the same job visually by connecting source, transform and target boxes, and generates this code. <b>Interactive sessions</b> and notebooks let you develop the script step by step before scheduling it.</p>
<h2>Job bookmarks: incremental loads</h2>
<p>With bookmarks enabled, Glue stores the state of each source (for S3, which files it has read; for JDBC, the highest value of a key column) and reads only new data on the next run.</p>
<ul><li>Each source and sink needs a <code>transformation_ctx</code>, and the script must call <code>job.commit()</code> at the end.</li><li>A failed run doesn't commit, so the next run picks up the same data again.</li><li>You can pause or reset bookmarks, for example to reprocess everything after fixing a bug.</li><li>For JDBC sources, the bookmark key column should only increase (an ID or timestamp).</li></ul>
<h2>Reading less data</h2>
<ul>
<li><b>Push-down predicate</b>: filters partitions before any file is listed or read.</li>
<li><b>Catalog partition predicate</b>: filters partitions on the catalog side with partition indexes, even faster for tables with very many partitions.</li>
<li><b>groupFiles / groupSize</b>: reads many small files together in groups, so the job isn't slowed down by thousands of tiny tasks.</li>
</ul>
<h2>Monitoring and troubleshooting</h2>
${table(["Symptom","Likely cause","Fix"],[
 ["Out-of-memory error on the driver","Collecting data to the driver; listing millions of small files","Avoid collect(); group files; compact small files"],
 ["Executor out of memory, one slow task","Data skew or very large partitions","Larger worker type, repartition, fix the skewed key"],
 ["Job reprocesses old files","Bookmarks disabled, missing transformation_ctx or no job.commit()","Enable bookmarks and commit"],
 ["Can't connect to the database","Network: subnet, security group self-referencing rule, no S3 endpoint","Fix the connection's VPC settings (Week 1)"],
 ["Slow job, workers idle","Too few partitions, or one unsplittable file","Repartition; split input; use Parquet"]])}
<p>Glue sends job metrics and logs to <b>CloudWatch</b>, keeps the <b>Spark UI</b> event logs for troubleshooting, and can emit EventBridge events when a job succeeds or fails.</p>
${tip("<p>“Process only new data each run” → <b>job bookmarks</b>.<br>“Reduce cost for jobs that aren't time-critical” → <b>Flex</b>.<br>“Thousands of small input files make the job slow” → <b>groupFiles</b> (and compact the files).<br>“Column has mixed types” → <b>ResolveChoice</b>. “Flatten nested JSON” → <b>Relationalize</b>.<br>“Small, non-Spark task such as calling an API” → <b>Python shell</b> job.</p>")}
`,[
 {q:"A nightly Glue job re-reads every file in the source folder on each run. Which feature processes only files added since the last successful run?",o:["Job bookmarks","Auto scaling","Flex execution","Partition indexes"],a:[0],e:"Bookmarks store which data was processed and skip it next time."},
 {q:"How many DPU-hours does a job use with 10 G.2X workers running for 30 minutes?",o:["5","10","20","2.5"],a:[1],e:"10 workers × 2 DPUs × 0.5 hours = 10 DPU-hours."},
 {q:"A test job can wait a while to start and must be as cheap as possible. What should you use?",o:["Flex execution","More workers","G.8X workers","A Python shell job for a 2 TB transformation"],a:[0],e:"Flex runs on spare capacity at a lower price, with possibly longer start times."},
 {q:"A JSON field arrives as a number in some records and a string in others. Which Glue transform fixes this?",o:["ResolveChoice","Relationalize","DropNullFields","SplitFields"],a:[0],e:"ResolveChoice resolves columns with ambiguous types by casting or splitting them."},
 {q:"Bookmarks are enabled, but a job still reprocesses all files. What is the most likely cause?",o:["The script never calls job.commit() or lacks transformation_ctx values","The workers are too small","The output is Parquet","The job runs in a VPC"],a:[0],e:"Without transformation_ctx and job.commit(), bookmark state is never saved."}
]);

add("glue","glue-quality","Data quality: Glue Data Quality and DataBrew",`
${learn(["The six dimensions of data quality","Writing rules in DQDL","Running checks on a table or inside a job, and acting on failures","Anomaly detection and rule recommendations","Glue DataBrew for no-code cleaning and profiling"])}
<p>A pipeline that runs without errors can still deliver wrong data: empty IDs, duplicated orders, negative prices, half a day missing. Data quality checks catch this <b>before</b> users see it.</p>
<h2>What “good data” means</h2>
${table(["Dimension","Question","Example check"],[
 ["Completeness","Is anything missing?","order_id is never empty; yesterday's file arrived"],
 ["Uniqueness","Is anything duplicated?","order_id appears once"],
 ["Validity","Does it follow the rules?","amount &gt; 0; country is a known code"],
 ["Accuracy","Does it match reality?","Totals agree with the source system"],
 ["Consistency","Does it agree across tables?","Every order's customer exists in the customer table"],
 ["Timeliness (freshness)","Is it recent enough?","Newest record is less than 2 hours old"]])}
<h2>Glue Data Quality and DQDL</h2>
<p><b>AWS Glue Data Quality</b> checks data against rules written in <b>DQDL</b> (Data Quality Definition Language). It is built on the open-source Deequ library and is serverless.</p>
<pre><code>Rules = [
  IsComplete "order_id",
  IsUnique "order_id",
  ColumnValues "amount" &gt; 0,
  ColumnValues "country" in ["IN","US","GB"],
  Completeness "email" &gt;= 0.95,
  RowCount between 1000 and 500000,
  DataFreshness "order_ts" &lt;= 2 hours,
  ReferentialIntegrity "customer_id" "customers.customer_id" = 1.0
]</code></pre>
<ul>
<li><b>Rule recommendations</b>: Glue profiles a table and suggests a starting ruleset.</li>
<li><b>Two places to run</b>: on a Data Catalog table (on demand or scheduled), or inside a Glue ETL job with the <b>Evaluate Data Quality</b> transform, so bad data is stopped mid-pipeline.</li>
<li><b>Actions</b>: fail the job, keep going but publish results, or add row-level outcomes so passing rows continue and failing rows go to a quarantine location.</li>
<li><b>Results</b> appear in the console, are written to S3 if you choose, and are sent to CloudWatch and <b>EventBridge</b>, so you can alert with SNS or stop a Step Functions workflow.</li>
<li><b>Anomaly detection</b>: Glue learns normal patterns (row counts, distinct values, averages) over time and flags unusual changes without fixed thresholds.</li>
</ul>
${F.dq}
<h2>AWS Glue DataBrew</h2>
<p><b>DataBrew</b> is a visual, no-code data preparation tool for analysts and data scientists.</p>
${table(["Part","What it is"],[
 ["Dataset","A pointer to data in S3, the Data Catalog, Redshift, RDS or other sources"],
 ["Project","An interactive grid on a sample of the dataset where you try transformations"],
 ["Recipe","The saved list of steps, chosen from 250+ transformations (clean, split, pivot, join, format dates, handle missing values)"],
 ["Job","Runs a recipe on the full dataset and writes the output, on demand or on a schedule"],
 ["Profile job","Statistics on every column: missing values, distinct values, distributions, correlations, and PII detection"]])}
<p>DataBrew also has transforms to <b>mask, hash, encrypt or redact PII</b>, which makes it a common answer for “analysts need to clean or anonymise data without writing code”.</p>
${tip("<p>“Stop bad records before they reach the curated zone” → <b>Evaluate Data Quality</b> in the Glue job, failing or quarantining.<br>“Catch unusual drops in row count without fixed limits” → Glue Data Quality <b>anomaly detection</b>.<br>“Business analysts need to profile and clean data with no code” → <b>DataBrew</b>.<br>“Alert the team when data quality fails” → results to <b>EventBridge</b> → SNS.</p>")}
`,[
 {q:"Which DQDL rule checks that order_id never appears twice?",o:['IsUnique "order_id"','IsComplete "order_id"','RowCount > 0','ColumnLength "order_id" = 10'],a:[0],e:"IsUnique fails when any value repeats."},
 {q:"Bad rows must never reach the curated table, but good rows should still flow. Where should the check run?",o:["Inside the Glue ETL job with Evaluate Data Quality, routing failing rows to a quarantine location","In a monthly report","In the BI tool","Nowhere; fix data in dashboards"],a:[0],e:"Checking inside the job lets you split passing and failing rows before writing."},
 {q:"Analysts need to profile a dataset and mask email addresses without writing code. Which service fits?",o:["AWS Glue DataBrew","Amazon EMR","AWS Lambda","Amazon Kinesis"],a:[0],e:"DataBrew offers visual profiling and PII masking transforms."},
 {q:"The team wants to be alerted when a data quality run fails. What is the simplest path?",o:["Data quality results to EventBridge, rule → SNS topic","Poll the console every hour","Write a cron job on EC2","Check CloudTrail"],a:[0],e:"Glue Data Quality publishes results to EventBridge, which can notify SNS."}
]);

add("glue","athena","Amazon Athena",`
${learn(["How Athena runs SQL on S3 and how it charges","Creating tables, CTAS and INSERT INTO","Workgroups for cost control and separation","Partition projection, views and prepared statements","Iceberg tables: UPDATE, DELETE, MERGE and time travel","Federated queries, Athena for Spark, and fixing common errors"])}
<p><b>Amazon Athena</b> is a serverless query service. You write standard SQL and Athena runs it directly on files in S3, using table definitions from the Glue Data Catalog. Its engine is based on Trino. There are no servers or clusters to manage, and you pay per query.</p>
${F.athena}
<h2>Pricing</h2>
<ul><li><b>On-demand</b>: about 5 USD per TB scanned, rounded up to the nearest MB, with a 10 MB minimum per query. Failed queries are not charged; cancelled queries are charged for what they scanned.</li><li><b>Provisioned capacity</b>: reserve compute (DPUs) for steady, heavy workloads or to isolate teams.</li><li>DDL statements (CREATE, ALTER, DROP) and partition management are free.</li></ul>
${key("<p>Cutting the data scanned cuts the bill and the time. Use <b>Parquet or ORC</b>, <b>compression</b>, <b>partitions</b> that match your filters, <b>larger files</b>, and select only the columns you need.</p>")}
<h2>Creating tables</h2>
<pre><code>CREATE EXTERNAL TABLE sales_db.orders_raw (
  order_id string, customer_id string, amount double, order_ts timestamp)
PARTITIONED BY (dt string)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://lake/raw/orders/';</code></pre>
<p><b>CTAS</b> (CREATE TABLE AS SELECT) converts and reshapes data in one statement:</p>
<pre><code>CREATE TABLE sales_db.orders_clean
WITH (format = 'PARQUET', write_compression = 'SNAPPY',
      external_location = 's3://lake/clean/orders/',
      partitioned_by = ARRAY['dt'])
AS SELECT order_id, customer_id, amount, order_ts, dt
   FROM sales_db.orders_raw WHERE dt &gt;= '2026-12-01';</code></pre>
<p><code>INSERT INTO … SELECT</code> appends results to an existing table. A single CTAS or INSERT INTO can write at most <b>100 partitions</b>; for more, run it in batches of partitions.</p>
<h2>Workgroups</h2>
<p>A <b>workgroup</b> separates users or teams and controls them:</p>
<ul><li>Query result location in S3 and whether results are encrypted (SSE-S3, SSE-KMS or CSE-KMS).</li><li><b>Data usage controls</b>: a per-query limit on data scanned (the query is cancelled if it goes over) and workgroup-wide limits that trigger alerts.</li><li>Engine version, CloudWatch metrics and cost allocation tags per team.</li><li>IAM policies can restrict who may use which workgroup.</li></ul>
<h2>Partition projection</h2>
<p>Instead of storing partitions in the catalog, you describe them in table properties, and Athena calculates which folders to read:</p>
<pre><code>ALTER TABLE sales_db.events SET TBLPROPERTIES (
  'projection.enabled'='true',
  'projection.dt.type'='date', 'projection.dt.format'='yyyy-MM-dd',
  'projection.dt.range'='2024-01-01,NOW',
  'storage.location.template'='s3://lake/events/dt=\${dt}/');</code></pre>
<h2>Views, prepared statements and result reuse</h2>
<ul><li><b>Views</b> save a query under a name, to simplify access or hide columns. (Athena views are logical; they run the query each time.)</li><li><b>Prepared statements</b> are parameterised queries (<code>PREPARE … EXECUTE … USING</code>), safer against SQL injection.</li><li><b>Query result reuse</b> returns a recent identical query's results without scanning again.</li></ul>
<h2>Iceberg tables in Athena</h2>
<p>For Apache Iceberg tables (Week 7), Athena supports full DML: <code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code> and <code>MERGE INTO</code>, plus <b>time travel</b> (<code>FOR TIMESTAMP AS OF</code>, <code>FOR VERSION AS OF</code>), <code>OPTIMIZE … REWRITE DATA USING BIN_PACK</code> to compact small files, and <code>VACUUM</code> to expire old snapshots. Plain Hive-style tables on Parquet or CSV support only reading and appending.</p>
<h2>Federated queries and Athena for Spark</h2>
<ul><li><b>Federated query</b>: Lambda-based <b>data source connectors</b> let Athena query DynamoDB, RDS/Aurora, Redshift, CloudWatch Logs, OpenSearch, on-premises databases and more, and join them with S3 data in one SQL statement.</li><li><b>Athena for Apache Spark</b>: run PySpark in notebooks, serverless, starting in about a second, billed per DPU-hour.</li></ul>
<h2>Common errors</h2>
${table(["Error or symptom","Cause","Fix"],[
 ["Query returns zero rows","Partitions not registered","Run MSCK REPAIR TABLE or ALTER TABLE ADD PARTITION, or use projection"],
 ["HIVE_PARTITION_SCHEMA_MISMATCH","A partition's schema differs from the table's","Align schemas, or update the partition definitions (re-crawl with “update all partitions”)"],
 ["HIVE_BAD_DATA","A value can't be parsed as the column's type","Fix the data or the column type; check the SerDe"],
 ["Slow Down / throttling errors","Too many requests on one S3 prefix, often from too many small files","Compact files; spread data across prefixes"],
 ["Query exceeded data usage limit","Workgroup per-query limit reached","Add partition filters, or raise the limit"]])}
${tip("<p>“Ad hoc SQL on S3, no infrastructure, pay per query” → <b>Athena</b>.<br>“Stop runaway queries from scanning too much” → <b>workgroup data usage controls</b>.<br>“Convert CSV to partitioned Parquet with SQL” → <b>CTAS</b>.<br>“Update or delete rows in the lake from SQL” → <b>Iceberg table</b> + Athena DML.<br>“Join S3 data with DynamoDB in one query” → <b>federated query</b>.</p>")}
${lab("<p>Create a workgroup with a 1 GB per-query limit. Create a JSON table over a few files, then use CTAS to write a Parquet copy partitioned by date. Run the same query on both and compare <i>Data scanned</i>.</p>")}
`,[
 {q:"How does Athena on-demand pricing work?",o:["Per TB of data scanned, with a 10 MB minimum per query","Per hour the service is enabled","Per user per month","Per table created"],a:[0],e:"On-demand Athena charges by data scanned; DDL is free."},
 {q:"One team's careless queries scan many terabytes. How can you cap how much a single query may scan?",o:["A workgroup with a per-query data usage limit","An S3 lifecycle rule","A larger Glue crawler","An IAM group"],a:[0],e:"Workgroup data usage controls cancel queries that exceed the per-query limit."},
 {q:"A CTAS statement fails when writing 250 date partitions. Why?",o:["A single CTAS or INSERT INTO can write at most 100 partitions","Athena can't write Parquet","CTAS needs a crawler first","Partitions must be numbers"],a:[0],e:"Split the work into batches of up to 100 partitions."},
 {q:"Users must update and delete individual rows in a data lake table using SQL in Athena. What's needed?",o:["Store the table as Apache Iceberg","Use CSV files","Add more partitions","Use a view"],a:[0],e:"Athena supports UPDATE, DELETE and MERGE only on Iceberg tables."},
 {q:"New partitions were written to S3 but an Athena query returns no rows for them. What is the likely fix?",o:["Register the partitions (MSCK REPAIR TABLE, ALTER TABLE ADD PARTITION, or projection)","Restart Athena","Convert the files to CSV","Enable S3 versioning"],a:[0],e:"Athena only reads partitions known to the catalog unless projection is used."}
]);

//@@EXTRA
addPractice("glue","glue-practice","Practice bank: Glue and Athena","the Data Catalog, crawlers, Glue ETL jobs, data quality and Athena",[
 {d:1,q:"A nightly Glue job must read only the S3 files that arrived since its last successful run. What should you configure?",
  o:["Job bookmarks, with transformation_ctx on sources and job.commit() at the end","A crawler that runs before the job","Auto scaling","A larger worker type"],a:[0],
  e:"Bookmarks keep track of processed files and only move forward after a successful commit.",
  w:["Exactly what bookmarks are for.","A crawler updates the catalog; it doesn't stop the job re-reading old files.","Auto scaling changes worker count, not which files are read.","More memory doesn't change which files are read."]},
 {d:1,q:"Glue jobs that build monthly reports can start late and must cost as little as possible. Which option helps most?",
  o:["Run them with the Flex execution class","Use G.8X workers","Disable job bookmarks","Use a Python shell job for the Spark logic"],a:[0],
  e:"Flex uses spare capacity at a lower price; start times can be longer, which is fine here.",
  w:["Cheaper, and the delay doesn't matter.","Bigger workers cost more per hour.","Bookmarks don't affect price directly and would cause reprocessing.","Python shell runs on one small machine and can't handle Spark-scale work."]},
 {d:3,q:"A Glue job reading 200,000 small JSON files spends most of its time scheduling tiny tasks. What is the best quick fix?",
  o:["Enable groupFiles with a suitable groupSize when reading","Add more workers","Switch to G.025X workers","Turn on job bookmarks"],a:[0],
  e:"Grouping combines many small files into larger read units, cutting task overhead. Long term, compact the files.",
  w:["Groups small files into larger tasks.","More workers don't remove the per-file overhead.","Smaller workers make it slower.","Bookmarks don't change how files are grouped."]},
 {d:1,q:"Nested JSON order records contain an array of line items. Analysts want flat tables in Redshift. Which Glue transform does this?",
  o:["Relationalize","ResolveChoice","DropNullFields","ApplyMapping alone"],a:[0],
  e:"Relationalize flattens nested structures into a root table and child tables for arrays.",
  w:["Flattens nesting and arrays.","Fixes mixed data types, not nesting.","Removes empty fields only.","Renames and casts, but doesn't flatten arrays into child tables."]},
 {d:2,q:"Athena users query an events table partitioned by year, month, day and hour. New hours arrive constantly, and queries must see them without any registration step. What should you use?",
  o:["Partition projection on the table","An hourly crawler","MSCK REPAIR TABLE before every query","Store everything in one folder"],a:[0],
  e:"Projection calculates partition locations from configured ranges, so nothing needs registering.",
  w:["No registration, and faster planning for many partitions.","Works but adds delay and cost, and data is invisible until it runs.","Slow and adds a step to every query.","Removes partition pruning entirely."]},
 {d:2,q:"A table has 80,000 partitions, and Spark jobs filtering on two partition columns spend minutes just listing partitions. What helps?",
  o:["Create a partition index on those columns in the Data Catalog","Delete half the partitions","Convert the data to CSV","Run the crawler more often"],a:[0],
  e:"Partition indexes let engines fetch only matching partitions from the catalog.",
  w:["Speeds up partition lookups for filtered queries.","Destroys data.","Format doesn't affect partition listing, and CSV is slower to scan.","Crawling doesn't make lookups faster."]},
 {d:2,q:"A crawler over s3://lake/sales/ created dozens of tiny tables instead of one partitioned table. What is the most likely cause?",
  o:["Files or folders have inconsistent schemas or layouts","The crawler role is missing permissions","The bucket isn't versioned","The data is in Parquet"],a:[0],
  e:"When schemas differ too much, crawlers create separate tables. Fix the layout or set the option to combine compatible schemas.",
  w:["Inconsistent schemas split tables.","Missing permissions cause failures, not extra tables.","Versioning doesn't affect crawling.","Parquet is ideal for crawling."]},
 {d:3,q:"A daily batch must be blocked from the curated zone if more than 5% of emails are missing. Where should this be enforced?",
  o:["An Evaluate Data Quality step in the Glue job with a Completeness rule, failing the job or quarantining","A monthly analyst review","A QuickSight filter","An S3 lifecycle rule"],a:[0],
  e:"Checking in-pipeline stops bad data before it is written to the curated zone.",
  w:["Enforces the rule at write time.","Far too late.","Hides the problem in one dashboard only.","Lifecycle rules move or delete objects by age."]},
 {d:3,q:"Row counts for a daily feed vary naturally by weekday, so a fixed threshold gives false alarms. How can you flag real drops?",
  o:["Glue Data Quality anomaly detection","A RowCount rule with one fixed number","Disable checks on Mondays","CloudTrail data events"],a:[0],
  e:"Anomaly detection learns normal patterns over time instead of using fixed thresholds.",
  w:["Learns the weekly pattern.","A single fixed number causes the false alarms.","Hides real problems.","CloudTrail logs API calls, not data volumes."]},
 {d:1,q:"Business analysts must clean a dataset and hash customer phone numbers with no code. Which service fits?",
  o:["AWS Glue DataBrew","Amazon EMR","AWS Glue Python shell","Amazon Managed Service for Apache Flink"],a:[0],
  e:"DataBrew provides visual recipes, including PII hashing and masking.",
  w:["No-code, with PII transforms.","Needs code and cluster knowledge.","Needs Python code.","Stream processing with code or SQL."]},
 {d:3,q:"Analysts' Athena queries are slow and costly. The data is gzipped CSV, one folder, and queries filter on event_date. Which TWO changes help most?",
  o:["Use CTAS to rewrite the data as Parquet","Partition the new table by event_date","Increase the workgroup's per-query limit","Create a view over the CSV table","Turn on S3 Transfer Acceleration"],a:[0,1],
  e:"Columnar format plus partition pruning cuts data scanned dramatically.",
  w:["Columnar, compressed, splittable.","Lets Athena skip other dates.","Raises the cap but doesn't reduce scanning.","A view runs the same query on the same CSV.","Speeds uploads to S3, not queries."]},
 {d:4,q:"The finance team must not run Athena queries that scan more than 50 GB each, and their results must be encrypted with a KMS key. What should you set up?",
  o:["A dedicated workgroup with a per-query data limit and SSE-KMS result encryption, restricted to finance with IAM","A separate AWS account per analyst","An S3 bucket policy only","A Glue crawler schedule"],a:[0],
  e:"Workgroups hold both data usage controls and result encryption settings.",
  w:["Both requirements in one place.","Heavy overhead and still no scan limit.","Doesn't limit query scans.","Unrelated."]},
 {d:1,q:"An Athena CTAS that converts two years of daily data to Parquet fails with too many partitions. What should you do?",
  o:["Create the table for the first 100 days, then INSERT INTO in batches of at most 100 partitions","Use CSV output","Remove partitioning permanently","Increase the query timeout"],a:[0],
  e:"CTAS and INSERT INTO each write up to 100 partitions per query.",
  w:["Works within the limit.","Format doesn't change the partition limit.","Loses the benefit of partitioning.","A timeout doesn't lift the partition limit."]},
 {d:2,q:"A customer asks you to delete all records for one user from a lake table queried by Athena (a GDPR request). The table is plain Parquet. What is the best long-term design?",
  o:["Store the table as Iceberg so Athena can run DELETE","Run DELETE on the Parquet table","Lifecycle-expire the whole bucket","Hide the user with a view"],a:[0],
  e:"Iceberg supports row-level DELETE; plain Hive-style tables don't.",
  w:["Row-level deletes with ACID guarantees.","Athena can't delete rows from plain Parquet tables.","Deletes everyone's data.","The data still exists."]},
 {d:1,q:"Analysts need one SQL query joining S3 order data with current stock levels in DynamoDB. What lets Athena do this?",
  o:["An Athena federated query using the DynamoDB data source connector","Exporting DynamoDB to CSV every minute","A crawler on DynamoDB, then joining in Excel","Amazon Kinesis"],a:[0],
  e:"Lambda-based connectors let Athena query other sources alongside S3 in one statement.",
  w:["Live join in SQL.","Heavy and always out of date.","Manual and not SQL.","A streaming service, not a query engine."]}
]);

addInterview("glue","glue-interview","Interview questions: Glue and Athena","AWS Glue, the Data Catalog, data quality and Amazon Athena",[
 {l:"b",q:"What is the AWS Glue Data Catalog, and who uses it?",a:"<p>It's a central, Hive-metastore-compatible store of table <b>metadata</b>: databases, tables, columns and types, S3 locations, file formats and partitions. It doesn't hold the data. Athena, Glue jobs, EMR (Spark, Hive, Trino), Redshift Spectrum and SageMaker all read table definitions from it, so a table defined once can be queried by any of them.</p>",f:"That it's metadata only and shared across engines, and mention of Lake Formation for fine-grained permissions on top."},
 {l:"b",q:"How do you make new partitions visible to Athena?",a:"<p>Register them: re-run a crawler, run <code>ALTER TABLE ADD PARTITION</code> for the exact partition the pipeline wrote, run <code>MSCK REPAIR TABLE</code> to scan for Hive-style folders, or have the Glue job update the catalog while writing. For tables with many predictable partitions (date/hour) I prefer <b>partition projection</b>, which removes registration altogether and speeds up query planning in Athena.</p>",f:"Knowing several options and when each fits, plus the caveat that projection is Athena-only."},
 {l:"i",q:"How do Glue job bookmarks work, and what are their pitfalls?",a:"<p>Bookmarks store per-source state: for S3, which objects were processed (by path and modification time); for JDBC, the highest value of the bookmark key columns. On the next run only new data is read. Pitfalls I watch for:</p><ul><li>Every source and sink needs a <code>transformation_ctx</code>, and the script must call <code>job.commit()</code>.</li><li>A failed run doesn't commit, so the next run re-reads the same data: the write must be idempotent.</li><li>Files that are modified in place may be treated as new.</li><li>For JDBC, the key must only increase; updates to old rows are missed. For true change capture I'd use DMS CDC instead.</li></ul>",f:"Idempotent writes and the limits of bookmarks versus CDC."},
 {l:"i",q:"Glue or EMR: how do you choose?",a:"<p>Glue when I want serverless Spark with the least operations: no cluster to size, per-second billing, catalog and bookmark integration, built-in data quality. EMR when I need control: specific Spark/Hadoop versions or frameworks (Hive, Presto, HBase, Flink), custom libraries and tuning, very long-running or very large workloads where Spot instances and reserved capacity make it cheaper, or existing on-premises Hadoop code. EMR Serverless sits in between: open-source Spark without cluster management.</p>",f:"Trade-off thinking: operations effort versus control and cost at scale."},
 {l:"i",q:"A Glue job is slow. How do you investigate?",a:"<p>I check the job metrics and Spark UI first: are all workers busy, or is one task running far longer than the others? Then the usual suspects:</p><ul><li><b>Small files</b>: use groupFiles, compact upstream.</li><li><b>Unsplittable input</b> such as one large gzip file: split it or convert to Parquet.</li><li><b>Skew</b> in a join or groupBy key: salting, AQE skew handling, broadcast the small side.</li><li><b>Reading too much</b>: push-down predicates, catalog partition predicates, column pruning with Parquet.</li><li><b>Wrong worker size</b>: G.2X for memory-heavy shuffles; auto scaling for uneven stages.</li></ul>",f:"A method (metrics first, then targeted fixes), not a list of guesses."},
 {l:"b",q:"What's the difference between a DynamicFrame and a DataFrame?",a:"<p>A Spark DataFrame has one fixed schema. A Glue DynamicFrame lets each record carry its own schema, so it tolerates messy, changing data, and offers Glue-specific transforms such as ResolveChoice, Relationalize and ApplyMapping, plus bookmark and catalog integration. In practice I read with DynamicFrames, convert to a DataFrame with <code>toDF()</code> for heavy Spark logic, and convert back to write.</p>",f:"Knowing when to use each, not just the definition."},
 {l:"i",q:"How do you implement data quality checks in a Glue pipeline?",a:"<p>With <b>Glue Data Quality</b>: a DQDL ruleset (completeness, uniqueness, value ranges, row counts, freshness, referential integrity) evaluated inside the job with the Evaluate Data Quality transform. Passing rows continue; failing rows go to a quarantine prefix, or the job fails for critical rules. Results go to CloudWatch and EventBridge, which notifies the team through SNS and can stop the Step Functions workflow. For slowly drifting metrics like row counts I add anomaly detection rather than fixed thresholds.</p>",f:"Stopping bad data in the pipeline and alerting, not checking after the fact."},
 {l:"b",q:"How does Athena charge, and how do you reduce cost?",a:"<p>On demand, Athena charges per TB scanned (about 5 USD, 10 MB minimum per query). To cut it: store data as Parquet or ORC with compression, partition by the columns used in filters (or use projection), keep files reasonably large, select only needed columns, and use workgroup limits so one query can't scan terabytes by accident. For steady heavy use, provisioned capacity can be cheaper and more predictable.</p>",f:"Linking file layout directly to cost."},
 {l:"i",q:"When would you use CTAS in Athena?",a:"<p>To create a new table from a query result in one step, typically converting raw CSV or JSON into partitioned, compressed Parquet, or building an aggregated table for a dashboard. I set format, compression, external_location and partitioned_by in the WITH clause. Its limit is 100 partitions per statement, so for big backfills I create the table with the first batch and append the rest with INSERT INTO in batches.</p>",f:"The 100-partition limit and the batching workaround."},
 {l:"s",q:"How would you design an incremental lake pipeline on Glue and Athena that also supports late updates and deletes?",a:"<p>Raw data lands in S3 unchanged. A Glue job (bookmarks for new files, or DMS CDC files with an operation column for database sources) cleans and deduplicates the batch, then <b>MERGE</b>s it into an <b>Iceberg</b> table keyed on the business key, so updates and deletes apply correctly and reruns are idempotent. Data quality runs before the merge. Iceberg compaction and snapshot expiry run on a schedule (or automatically in the Data Catalog or S3 Tables). Athena queries the Iceberg table with time travel for audits. Step Functions orchestrates, and failures alert through EventBridge and SNS.</p>",f:"Idempotency, late data, deletes (GDPR), table maintenance and operations, together."},
 {l:"s",q:"Users report an Athena query suddenly returns HIVE_PARTITION_SCHEMA_MISMATCH. What happened and how do you fix it?",a:"<p>A partition's stored schema no longer matches the table schema, usually because a crawler or job registered new partitions after a column type changed. I'd check the table and partition definitions, decide the correct type, then align them: update the table, re-crawl with the option to update all partitions from the table, or rewrite the offending partitions. To prevent it: a schema change policy that doesn't silently change types, a Schema Registry or data contract upstream, or moving to Iceberg, which handles schema evolution with column IDs.</p>",f:"Root cause and prevention, not just the quick fix."},
 {l:"i",q:"How do you query data in DynamoDB or RDS together with S3 data without building a pipeline?",a:"<p>Athena <b>federated query</b>: deploy the data source connector (a Lambda function) for DynamoDB, RDS or another source, register it as a data catalog in Athena, and join it with S3 tables in one SQL statement. It's good for occasional analysis. For frequent heavy queries I'd still land the data in the lake (exports, zero-ETL or CDC) because federated reads put load on the source and are slower.</p>",f:"Knowing when federation is the right tool and when it isn't."}
]);
