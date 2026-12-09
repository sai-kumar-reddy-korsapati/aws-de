/* ===================== WEEK 4: STREAMING AND INGESTION ===================== */
F.kds=svgf("How records travel through a Kinesis data stream","0 0 760 330",
  ["app-1","app-2","app-3"].map((t,i)=>bx(20,40+i*70,110,50,"Producer",t,{s:1})).join("")+
  bx(160,108,120,70,"","hash(partition|key) → shard",{s:2,c:"t"})+
  [0,1,2].map(i=>ar([[130,65+i*70],[158,143]],{s:2})).join("")+
  zn(310,20,230,280,"Data stream","retention 24 h … 365 days",{s:3,c:"a"})+
  ["Shard 1","Shard 2","Shard 3"].map((t,i)=>bx(326,70+i*72,198,58,t,"1 MB/s in|2 MB/s out",{s:3,al:"l"})).join("")+
  [0,1,2].map(i=>`<g data-s="3">${[0,1,2,3].map(k=>`<rect x="${430+k*20}" y="${94+i*72}" width="14" height="10" rx="2" class="bx bx-a"/>`).join("")}</g>`).join("")+
  [0,1,2].map(i=>ar([[280,143],[324,99+i*72]],{s:3,c:"a"})).join("")+pk([[280,143],[326,171]],{only:"3",c:"a"})+
  bx(590,30,150,58,"Lambda","batches of records",{s:4,c:"o"})+
  bx(590,108,150,58,"Firehose","→ S3 / Redshift",{s:4,c:"o"})+
  bx(590,186,150,58,"KCL app / Flink","checkpoints",{s:4,c:"o"})+
  [59,137,215].map(y=>ar([[540,160],[588,y]],{s:4,c:"o"})).join("")+pk([[540,160],[590,59]],{only:"4",c:"o"})+pk([[540,160],[590,215]],{only:"4",c:"o",begin:1})+
  tx(665,272,"each consumer keeps",{c:"lbl",tc:"o",s:5})+tx(665,290,"its own position",{c:"lbl",tc:"o",s:5}),
 ["Producers (apps, devices, agents) put records into the stream. Each record has a <b>partition key</b> and a data blob.",
  "Kinesis hashes the partition key (MD5) to choose a <b>shard</b>. The same key always goes to the same shard, so its records stay in order.",
  "Each shard accepts up to 1 MB/s or 1,000 records/s of writes and serves 2 MB/s of reads. Records are kept for the retention period, 24 hours by default and up to 365 days.",
  "Consumers read from the shards: Lambda through an event source mapping, Firehose, applications built with the KCL, or Managed Service for Apache Flink.",
  "Reading doesn't delete anything. Each consumer keeps its own position (checkpoint), so several consumers can read the same data, and a consumer can replay from an earlier point."]);

F.firehose=svgf("Inside an Amazon Data Firehose stream","0 0 760 320",
  bx(20,40,140,52,"Direct PUT","apps, agents, SDK",{s:1})+bx(20,110,140,52,"Kinesis stream","or MSK topic",{s:1})+bx(20,180,140,52,"CloudWatch Logs","subscription",{s:1})+
  zn(195,20,330,280,"Firehose stream","fully managed, no shards",{s:2,c:"a"})+
  [66,136,206].map(y=>ar([[160,y],[208,y<136?110:y>136?150:130]],{s:1})).join("")+
  bx(210,70,140,50,"1. Buffer","size or time",{s:2,c:"a"})+
  bx(370,70,140,50,"2. Transform","Lambda (optional)",{s:3,c:"t"})+
  bx(210,150,140,50,"3. Convert","JSON → Parquet",{s:4,c:"t"})+
  bx(370,150,140,50,"4. Partition","dynamic keys",{s:5,c:"t"})+
  ar([[350,95],[368,95]],{s:3,c:"t"})+ar([[440,120],[440,135],[280,135],[280,148]],{s:4,c:"t"})+ar([[350,175],[368,175]],{s:5,c:"t"})+
  bx(210,230,300,52,"Failed records","→ S3 error prefix",{s:6,c:"w"})+
  zn(560,20,180,280,"Destinations","",{s:6,c:"o"})+
  ["Amazon S3","Redshift (via S3 + COPY)","Iceberg tables","OpenSearch","Splunk, Snowflake, HTTP"].map((t,i)=>bx(572,56+i*46,156,38,"",t,{s:6,r:6})).join("")+
  ar([[525,160],[570,75]],{s:6,c:"o"})+pk([[525,160],[572,75]],{only:"6",c:"o"}),
 ["Data arrives by Direct PUT, from a Kinesis data stream or MSK topic, or from CloudWatch Logs and other AWS services.",
  "Firehose <b>buffers</b> records until a size (1–128 MiB) or time (0–900 seconds) limit is reached, whichever comes first. That's why it is <i>near</i> real time.",
  "Optionally, a <b>Lambda</b> function transforms each batch: parse, clean, enrich or filter records.",
  "Optionally, <b>record format conversion</b> turns JSON into Parquet or ORC, using a table schema from the Glue Data Catalog.",
  "Optionally, <b>dynamic partitioning</b> groups records into S3 prefixes by values inside them, such as customer_id or event date.",
  "Firehose delivers to the destination and retries on failure. Records that still fail go to an S3 <b>error prefix</b> so nothing is silently lost."]);

F.flinkwin=svgf("Windows in stream processing","0 0 760 300",
  tx(20,40,"Events in time →",{a:"start",c:"h"})+
  `<line x1="20" y1="70" x2="740" y2="70" class="ln"/>`+
  [40,70,95,150,175,260,290,305,330,420,445,560,585,600,690].map((x,i)=>`<circle cx="${x+20}" cy="70" r="6" class="pk${i%3===0?" pk-o":""}"/>`).join("")+
  tx(20,112,"Tumbling (1 min)",{a:"start",c:"h",s:1})+
  [0,1,2,3].map(i=>`<rect x="${20+i*180}" y="122" width="176" height="26" rx="5" class="bx bx-a" data-s="1"/>`).join("")+
  [0,1,2,3].map(i=>tx(108+i*180,140,"count = "+[3,2,4,3][i],{c:"m",s:1})).join("")+
  tx(20,182,"Sliding (1 min, every 30 s)",{a:"start",c:"h",s:2})+
  [0,1,2,3,4,5].map(i=>`<rect x="${20+i*90}" y="${192+(i%2)*20}" width="176" height="16" rx="4" class="bx bx-t" data-s="2"/>`).join("")+
  tx(20,256,"Session (gap 40 s)",{a:"start",c:"h",s:3})+
  [[50,140],[160,210],[270,370],[430,485],[570,630],[700,730]].map(([a,b])=>`<rect x="${a}" y="266" width="${b-a}" height="24" rx="5" class="bx bx-o" data-s="3"/>`).join(""),
 ["<b>Tumbling</b> windows are fixed and don't overlap: “orders per minute”. Each event belongs to exactly one window.",
  "<b>Sliding</b> (hopping) windows overlap: “orders in the last minute, updated every 30 seconds”. An event can be counted in several windows.",
  "<b>Session</b> windows group bursts of activity and close after a gap with no events: “one user's browsing session”. Their length varies."]);

F.dms=svgf("How AWS DMS moves a database","0 0 760 320",
  zn(20,20,200,290,"Source","on-premises or RDS",{s:1})+
  bx(36,70,168,62,"Oracle / MySQL /","PostgreSQL / SQL Server",{s:1})+
  bx(36,160,168,62,"Transaction log","binlog, redo, WAL",{s:3,c:"t"})+
  zn(270,20,230,290,"DMS replication","instance or DMS Serverless",{s:1,c:"a"})+
  bx(288,70,194,62,"Full load","copy existing rows",{s:2,c:"a"})+
  bx(288,160,194,62,"CDC","read ongoing changes",{s:3,c:"t"})+
  ar([[204,101],[286,101]],{s:2,c:"a"})+pk([[204,101],[288,101]],{only:"2",c:"a"})+
  ar([[120,132],[120,158]],{s:3,c:"t"})+ar([[204,191],[286,191]],{s:3,c:"t"})+pk([[204,191],[288,191]],{only:"3",c:"t"})+
  zn(550,20,190,290,"Targets","",{s:4,c:"o"})+
  ["Aurora / RDS","Redshift","S3 (CSV or Parquet)","Kinesis / MSK","DynamoDB"].map((t,i)=>bx(562,56+i*44,166,36,"",t,{s:4,r:6})).join("")+
  ar([[482,146],[560,146]],{s:4,c:"o"})+pk([[482,146],[562,146]],{only:"4",c:"o"})+
  bx(286,244,198,52,"","S3 rows carry Op = I, U or D",{s:5,c:"o",r:6}),
 ["DMS connects to a <b>source endpoint</b> (the database) through a replication instance, or DMS Serverless which sizes itself.",
  "<b>Full load</b> copies the existing rows of the selected tables.",
  "<b>CDC</b> (change data capture) reads the database's transaction log and replays every insert, update and delete, so the target stays in sync with very little load on the source.",
  "Changes are written to the <b>target endpoint</b>: another database, Redshift, S3, Kinesis, MSK, DynamoDB and more.",
  "When the target is S3, each change row gets an <b>Op</b> column (I, U or D). A Glue or EMR job can then MERGE these changes into an Iceberg table."]);

F.events=svgf("Event-driven pipeline with S3 and EventBridge","0 0 760 320",
  bx(20,120,130,62,"S3 bucket","new object|raw/orders.csv",{s:1})+
  bx(190,120,130,62,"EventBridge","default event bus",{s:2,c:"a"})+
  ar([[150,151],[188,151]],{s:2,c:"a"})+pk([[150,151],[190,151]],{only:"2",c:"a"})+
  zn(360,20,180,282,"Rules","match a pattern",{s:3,c:"t"})+
  bx(372,62,156,64,"","source: aws.s3|Object Created|prefix: raw/",{s:3,mono:true,al:"l",r:6})+
  bx(372,148,156,56,"","schedule|cron(0 2 * * ? *)",{s:3,mono:true,al:"l",r:6})+
  bx(372,226,156,56,"","source: aws.glue|state: FAILED",{s:3,mono:true,al:"l",r:6})+
  ar([[320,151],[370,94]],{s:3,c:"t"})+ar([[320,151],[370,254]],{s:3,c:"t"})+
  bx(590,62,150,56,"Step Functions","run the pipeline",{s:4,c:"o"})+
  bx(590,148,150,56,"Glue job","nightly batch",{s:4,c:"o"})+
  bx(590,226,150,56,"SNS","alert the team",{s:5,c:"w"})+
  ar([[528,94],[588,90]],{s:4,c:"o"})+pk([[528,94],[590,90]],{only:"4",c:"o"})+ar([[528,176],[588,176]],{s:4,c:"o"})+ar([[528,254],[588,254]],{s:5,c:"w"})+pk([[528,254],[590,254]],{only:"5",c:"w"}),
 ["A file lands in S3. With EventBridge notifications turned on for the bucket, S3 sends an <b>Object Created</b> event.",
  "The event goes to the account's default <b>event bus</b> in EventBridge.",
  "<b>Rules</b> compare each event with a pattern: source, event type, bucket, prefix. A rule can also run on a schedule (EventBridge Scheduler is the newer, more flexible option).",
  "Matching rules send the event to <b>targets</b>: here a Step Functions workflow starts the pipeline, and a schedule starts a nightly Glue job.",
  "Another rule matches failure events from Glue and alerts the team through SNS. No server ever polls for anything."]);

add("stream","kinesis-streams","Kinesis Data Streams",`
${learn(["What a stream, shard, record and partition key are","Throughput limits per shard, and the hot shard problem","On-demand versus provisioned capacity","Ways to read: shared throughput versus enhanced fan-out, Lambda, KCL","Ordering, duplicates and retention"])}
<p><b>Amazon Kinesis Data Streams</b> (KDS) is a service for collecting and storing streams of records in real time, such as clicks, IoT sensor readings, logs or payment events, so several applications can process them within milliseconds to seconds.</p>
${simple("<p>Picture a moving conveyor belt divided into lanes (<b>shards</b>). Senders put parcels (<b>records</b>) on the belt; a label (<b>partition key</b>) decides the lane. Workers along the belt read parcels without removing them, and the belt keeps each parcel for a while (the <b>retention period</b>) before it falls off the end.</p>")}
${F.kds}
<h2>The building blocks</h2>
${table(["Term","Meaning"],[
 ["Record","One piece of data: partition key + sequence number + data blob. The blob can be up to 10 MiB (1 MiB unless you raise the stream's maximum record size)."],
 ["Partition key","A string you choose, such as device_id or customer_id. It decides the shard; records with the same key keep their order."],
 ["Sequence number","Assigned by Kinesis; unique and increasing within a shard."],
 ["Shard","A unit of capacity: writes up to 1 MB/s or 1,000 records/s; reads up to 2 MB/s shared by standard consumers."],
 ["Retention","24 hours by default, extendable up to 365 days (extra cost). Data can be replayed within this window."]])}
<h2>Capacity modes</h2>
${table(["Mode","How it works","Choose when"],[
 ["On-demand","Kinesis manages shards and scales automatically with traffic. You pay per GB written and read (plus a per-stream hourly charge).","Traffic is unknown, spiky, or new; you don't want to manage shards"],
 ["Provisioned","You set the number of shards and pay per shard-hour. Scale by splitting or merging shards (UpdateShardCount).","Traffic is steady and predictable, and you want the lowest cost"]])}
<h2>Hot shards</h2>
<p>If one partition key is very common (for example, one huge customer), all its records go to the same shard, which hits its 1 MB/s limit while others sit idle. Producers then see <code>ProvisionedThroughputExceededException</code>.</p>
<ul><li>Use a partition key with many distinct, evenly used values (device_id rather than country).</li><li>If you don't need ordering, use a random key.</li><li>Split the hot shard, or add shards.</li><li>Producers should retry with exponential backoff, and batch records with <code>PutRecords</code> or the <b>KPL</b>.</li></ul>
<h2>Reading from a stream</h2>
${table(["Consumer type","Throughput","Latency","Use"],[
 ["Shared throughput (standard, GetRecords)","2 MB/s per shard shared by all standard consumers; 5 GetRecords calls/s per shard","About 200 ms or more","One or two consumers"],
 ["Enhanced fan-out (SubscribeToShard)","2 MB/s per shard <b>for each</b> registered consumer, pushed over HTTP/2","About 70 ms","Many consumers, or low latency needed"]])}
<ul>
<li><b>Lambda</b> reads through an <b>event source mapping</b>: you set the batch size and batching window; a <b>parallelization factor</b> (up to 10) processes several batches per shard at once while keeping per-key order; on errors it can <b>bisect the batch</b>, limit retries and age, and send failure details to an SQS or SNS <b>on-failure destination</b>.</li>
<li><b>KCL</b> (Kinesis Client Library) apps balance shards across workers and store checkpoints in a DynamoDB table.</li>
<li><b>Firehose</b> and <b>Managed Service for Apache Flink</b> can read a stream directly.</li>
</ul>
${key("<p>Kinesis delivers <b>at least once</b>: retries by producers or consumers can create duplicates. Consumers should be <b>idempotent</b>, for example by writing with a unique record ID so a second write changes nothing. Order is guaranteed only <b>within a shard</b>.</p>")}
<p>Security: server-side encryption with KMS, TLS in transit, IAM policies for producers and consumers, and VPC interface endpoints for private access.</p>
${tip("<p>“Real time, milliseconds, multiple consumers, replay” → <b>Kinesis Data Streams</b>.<br>“ProvisionedThroughputExceeded on one shard” → <b>better partition key</b> or split the shard.<br>“Many consumers each need full throughput” → <b>enhanced fan-out</b>.<br>“Unpredictable traffic, no capacity planning” → <b>on-demand</b> mode.<br>“Keep data for 7 days to reprocess” → raise <b>retention</b>.</p>")}
`,[
 {q:"What decides which shard a record goes to?",o:["The hash of its partition key","The time it arrives","The consumer that reads it","The record size"],a:[0],e:"Kinesis hashes the partition key to pick the shard."},
 {q:"Producers get ProvisionedThroughputExceededException while most shards are idle. What is the likely cause?",o:["A hot shard caused by a poorly distributed partition key","Retention is too long","Encryption is enabled","Too many consumers using enhanced fan-out"],a:[0],e:"Uneven keys send most traffic to one shard."},
 {q:"Five applications must each read the full stream with low latency. What should you use?",o:["Enhanced fan-out","One shared consumer that copies data","Shorter retention","Firehose"],a:[0],e:"Enhanced fan-out gives each consumer its own 2 MB/s per shard."},
 {q:"Which statement about ordering in Kinesis is correct?",o:["Records are ordered within a shard, so records with the same partition key stay in order","All records in a stream are globally ordered","There is no ordering at all","Ordering is guaranteed only with on-demand mode"],a:[0],e:"Order is per shard."}
]);

add("stream","firehose","Amazon Data Firehose",`
${learn(["What Firehose does and how it differs from Kinesis Data Streams","Buffering and what “near real time” means","Lambda transformation, Parquet conversion and dynamic partitioning","Destinations, including Redshift and Iceberg tables","Error handling and backups"])}
<p><b>Amazon Data Firehose</b> (formerly Kinesis Data Firehose) is the easiest way to <b>load</b> streaming data into storage and analytics services. There are no shards or consumers to manage: you create a Firehose stream, point it at a destination, and it scales automatically. You pay per GB ingested (plus optional features).</p>
${F.firehose}
<h2>Firehose or Kinesis Data Streams?</h2>
${table(["","Kinesis Data Streams","Amazon Data Firehose"],[
 ["Purpose","Store a stream for custom real-time processing","Deliver a stream into a destination"],
 ["Latency","Milliseconds","Seconds to minutes (buffering); zero buffering is possible for some destinations"],
 ["Capacity","Shards (or on-demand)","Fully automatic"],
 ["Replay","Yes, within retention","No; data is delivered then gone"],
 ["Consumers","Many, written by you","One destination per Firehose stream"],
 ["Typical use","Fraud detection, live dashboards, several apps on one stream","Land logs and events in S3, Redshift, OpenSearch or Splunk"]])}
<p>They are often used together: KDS as the source, Firehose as one of its consumers to archive everything into S3.</p>
<h2>Buffering</h2>
<p>Firehose collects records until the <b>buffer size</b> (1–128 MiB) or the <b>buffer interval</b> (0–900 seconds) is reached, then delivers one batch. Bigger buffers mean fewer, larger files in S3, which is better for Athena; smaller buffers mean lower latency.</p>
<h2>Processing on the way</h2>
<ul>
<li><b>Lambda transformation</b>: a function receives batches and returns each record with a result of Ok, Dropped or ProcessingFailed.</li>
<li><b>Record format conversion</b>: JSON to <b>Parquet</b> or <b>ORC</b>, using the schema of a table in the Glue Data Catalog. If the input is CSV or another format, transform it to JSON with Lambda first.</li>
<li><b>Dynamic partitioning</b>: build S3 prefixes from fields inside the records (with JQ expressions or Lambda), such as <code>customer_id=123/year=2026/</code>.</li>
<li><b>Compression</b>: GZIP, Snappy, ZIP or Hadoop-compatible Snappy for S3 delivery.</li>
</ul>
<h2>Destinations</h2>
<ul>
<li><b>Amazon S3</b>, the most common.</li>
<li><b>Amazon Redshift</b>: Firehose writes to an S3 bucket first, then runs a <code>COPY</code> command.</li>
<li><b>Apache Iceberg tables</b> in S3 (including S3 Tables), with routing to different tables and support for updates and deletes.</li>
<li><b>Amazon OpenSearch Service</b> and OpenSearch Serverless, Splunk, Snowflake, and any <b>HTTP endpoint</b> (such as Datadog or New Relic).</li>
</ul>
<h2>Errors and backups</h2>
<p>Firehose retries delivery for a configurable time. Records that still fail, or that a Lambda transform marks as failed, are written to an <b>S3 error output prefix</b>. You can also back up all source records, or only failed ones, to S3. Delivery errors are logged in CloudWatch Logs.</p>
${trap("<p>Firehose is not for sub-second processing, and it cannot replay old data. If the question needs replay or several independent consumers, the answer is Kinesis Data Streams (or MSK), perhaps with Firehose added as one consumer.</p>")}
${tip("<p>“Load streaming data into S3/Redshift/OpenSearch with the least operational effort” → <b>Firehose</b>.<br>“Store streaming JSON as Parquet” → Firehose <b>record format conversion</b> with a Glue table.<br>“Partition S3 output by a field inside each record” → <b>dynamic partitioning</b>.<br>“Too many small files from Firehose” → increase the <b>buffer size and interval</b>.</p>")}
`,[
 {q:"Which service needs the least management to load streaming JSON into S3 as Parquet?",o:["Amazon Data Firehose with record format conversion","Kinesis Data Streams with a custom consumer on EC2","Amazon SQS","AWS DataSync"],a:[0],e:"Firehose converts JSON to Parquet using a Glue table schema and delivers to S3 without servers."},
 {q:"How does Firehose deliver data to Redshift?",o:["It writes to S3, then issues a COPY command","It inserts rows one at a time","Through Redshift Spectrum","It can't"],a:[0],e:"Firehose stages data in S3 and loads it with COPY."},
 {q:"Athena queries over Firehose output are slow because of many tiny files. What should you change?",o:["Increase the buffer size and interval","Switch to Kinesis Data Streams","Turn off compression","Use a smaller buffer"],a:[0],e:"Larger buffers produce fewer, bigger files."},
 {q:"A team needs to reprocess the last 3 days of events after fixing a bug. Which service could provide this?",o:["Kinesis Data Streams with retention of at least 3 days","Firehose alone","SNS","EventBridge rules without an archive"],a:[0],e:"KDS keeps data for its retention period and lets consumers replay; Firehose doesn't."}
]);

add("stream","msk-flink","Amazon MSK and Managed Service for Apache Flink",`
${learn(["What Apache Kafka is and when to choose MSK over Kinesis","MSK provisioned, MSK Serverless and MSK Connect","Real-time analytics with Managed Service for Apache Flink","Windows, state, checkpoints and exactly-once processing"])}
<h2>Amazon MSK</h2>
<p><b>Amazon MSK</b> (Managed Streaming for Apache Kafka) runs <b>Apache Kafka</b>, the popular open-source streaming platform, for you. Kafka stores streams in <b>topics</b>, split into <b>partitions</b> (like Kinesis shards), on servers called <b>brokers</b>. Producers write to topics; <b>consumer groups</b> read them and track their position with <b>offsets</b>.</p>
${table(["Option","What you manage","Good for"],[
 ["MSK provisioned","Broker type and count, storage, Kafka configuration","Full control of Kafka settings, steady high throughput"],
 ["MSK Serverless","Nothing; capacity scales automatically","Variable traffic, teams that don't want to size clusters"],
 ["MSK Connect","Managed Kafka Connect workers running connectors","Moving data between Kafka and S3, databases, OpenSearch… without code"]])}
<h3>Kinesis or MSK?</h3>
${table(["Choose Kinesis Data Streams when","Choose Amazon MSK when"],[
 ["You want a simple, AWS-native, serverless stream with IAM everywhere","You already use Kafka, or need Kafka APIs, tools and connectors"],
 ["Default limits (records up to 10 MiB, retention up to 365 days) are enough","You need Kafka-specific settings, or to keep data indefinitely with tiered storage"],
 ["Little operations work is the priority","You are migrating an existing Kafka workload with minimal code changes"]])}
<p>MSK security: IAM access control, TLS in transit, SASL/SCRAM with Secrets Manager, mutual TLS, and KMS encryption at rest. Clusters run inside your VPC.</p>
<h2>Amazon Managed Service for Apache Flink</h2>
<p><b>Apache Flink</b> is an engine for <b>stateful</b> stream processing: it remembers things across events (running totals, the last value per device, open sessions). <b>Amazon Managed Service for Apache Flink</b> (formerly Kinesis Data Analytics) runs Flink applications without servers. You write the app in Java, Scala, Python or SQL (or use <b>Studio notebooks</b> for interactive SQL), and AWS scales it in <b>KPUs</b> (1 vCPU and 4 GB memory each).</p>
${F.flinkwin}
<ul>
<li><b>Sources and sinks</b>: Kinesis Data Streams, MSK/Kafka, S3, Firehose, DynamoDB, OpenSearch and more.</li>
<li><b>Checkpoints and snapshots</b> save the application's state, so after a failure it resumes exactly where it was. With suitable sources and sinks, this gives <b>exactly-once</b> results.</li>
<li><b>Event time and watermarks</b> let windows use the time an event happened, not when it arrived, so late events are handled correctly.</li>
</ul>
${simple("<p>Kinesis or Kafka is the motorway the data travels on. Flink is the traffic control room that watches every car in real time, counts them per minute, and raises an alarm the moment something unusual happens.</p>")}
${tip("<p>“Existing Kafka applications, move to AWS with minimal changes” → <b>MSK</b>.<br>“Kafka without managing brokers” → <b>MSK Serverless</b>.<br>“Real-time aggregations, anomaly detection, joins on streams with state” → <b>Managed Service for Apache Flink</b>.<br>“Count events per 5-minute period” → a <b>tumbling window</b>.</p>")}
`,[
 {q:"A company runs Kafka on-premises and wants to move to AWS with minimal code changes. Which service fits?",o:["Amazon MSK","Amazon SQS","Amazon Data Firehose","AWS Glue"],a:[0],e:"MSK is managed Apache Kafka, so existing producers and consumers keep working."},
 {q:"Which window type fits “number of orders in each separate 5-minute period”?",o:["Tumbling","Sliding","Session","Global"],a:[0],e:"Tumbling windows are fixed and non-overlapping."},
 {q:"Which service computes real-time aggregations with state over a Kinesis stream without managing servers?",o:["Amazon Managed Service for Apache Flink","Amazon Athena","AWS DataSync","Amazon RDS"],a:[0],e:"Managed Flink runs stateful stream processing applications."},
 {q:"What lets a Flink application resume exactly where it stopped after a failure?",o:["Checkpoints and snapshots of its state","Larger KPUs","Enhanced fan-out","Shorter retention"],a:[0],e:"Checkpoints store state so the app can restore and continue."}
]);

add("stream","dms-transfer","DMS, DataSync, Transfer Family and AppFlow",`
${learn(["Migrating and replicating databases with AWS DMS (full load and CDC)","Converting schemas between different database engines","Moving files with DataSync and Transfer Family","Pulling SaaS data with AppFlow","Network and offline options for very large transfers"])}
<p>Data has to get into AWS somehow. The right service depends on <b>what</b> you are moving: database rows, files, or data from a SaaS (software-as-a-service) application.</p>
<h2>AWS DMS (Database Migration Service)</h2>
${F.dms}
<ul>
<li><b>Migration types</b>: full load only, CDC only, or <b>full load + CDC</b> (copy everything, then keep in sync until you switch over).</li>
<li><b>Homogeneous</b> migration (same engine, MySQL → MySQL) needs no conversion. <b>Heterogeneous</b> migration (Oracle → Aurora PostgreSQL) needs the schema and code converted first with <b>DMS Schema Conversion</b> (or the older AWS SCT tool).</li>
<li><b>Table mappings</b> select tables and columns and can rename or filter them.</li>
<li>CDC needs the source's change log available: for example binary logging in row format for MySQL, supplemental logging for Oracle, logical replication for PostgreSQL.</li>
<li><b>Data validation</b> compares source and target rows after migration.</li>
<li>Run on a replication instance (Multi-AZ for resilience) or <b>DMS Serverless</b>.</li>
</ul>
${trap("<p>DMS copies data, not the whole database design. Secondary indexes, foreign keys, stored procedures and triggers are not migrated automatically. Use schema conversion or create them yourself on the target.</p>")}
<h2>Moving files</h2>
${table(["Service","What it does","Choose when"],[
 ["AWS DataSync","An agent copies files from NFS or SMB shares, HDFS or other object stores to S3, EFS or FSx, and between AWS storage services. Encrypts, verifies, schedules and can limit bandwidth.","Large or recurring file transfers from on-premises or another cloud"],
 ["AWS Transfer Family","Managed SFTP, FTPS, FTP and AS2 servers that store files directly in S3 or EFS","Partners keep sending files by SFTP and you don't want to change their process"],
 ["S3 Transfer Acceleration, multipart upload","Faster uploads over long distances (Week 2)","Users upload large files from far away"]])}
<h2>Amazon AppFlow</h2>
<p><b>AppFlow</b> moves data between SaaS applications (Salesforce, SAP, ServiceNow, Zendesk, Google Analytics, Slack and more) and AWS services such as S3 and Redshift. Flows run on a schedule, on an event in the SaaS app, or on demand, with filtering, field mapping, validation and encryption. No code is needed.</p>
<h2>Very large transfers</h2>
<ul>
<li><b>AWS Direct Connect</b>: a private, dedicated network link to AWS with consistent performance. <b>Site-to-Site VPN</b>: an encrypted tunnel over the internet, quicker to set up.</li>
<li><b>Offline transfer</b>: AWS Snowball Edge devices are <b>no longer available to new customers</b> (since November 2025). AWS now points new customers to DataSync over the network, or to <b>AWS Data Transfer Terminal</b> locations where you bring your own storage devices and upload at high speed. Older exam questions may still mention Snowball for petabyte-scale moves with poor network links.</li>
</ul>
${tip("<p>“Migrate Oracle to Aurora PostgreSQL with minimal downtime” → <b>DMS full load + CDC</b> plus <b>schema conversion</b>.<br>“Replicate database changes into the data lake” → DMS CDC to <b>S3</b>.<br>“Copy 50 TB from an on-premises NFS share every week” → <b>DataSync</b>.<br>“Partners upload files by SFTP” → <b>Transfer Family</b>.<br>“Ingest Salesforce data with no code” → <b>AppFlow</b>.</p>")}
`,[
 {q:"A company must migrate an Oracle database to Aurora PostgreSQL with minimal downtime. What should it use?",o:["DMS Schema Conversion, then DMS full load + CDC","DataSync","AppFlow","Transfer Family"],a:[0],e:"Different engines need schema conversion; full load + CDC keeps the target in sync until cut-over."},
 {q:"Which service copies files from an on-premises NFS share to S3 on a schedule, verifying the data?",o:["AWS DataSync","AWS DMS","Amazon AppFlow","Amazon Kinesis"],a:[0],e:"DataSync is built for file transfers from NFS/SMB/HDFS to AWS storage."},
 {q:"External partners can only send files by SFTP. How can the files land in S3 with no servers to manage?",o:["AWS Transfer Family SFTP server backed by S3","An EC2 instance running an SFTP daemon","DataSync","Kinesis Data Streams"],a:[0],e:"Transfer Family provides managed SFTP endpoints that store files in S3."},
 {q:"Marketing needs daily Salesforce data in S3 without writing code. Which service fits?",o:["Amazon AppFlow","AWS DMS","AWS Glue Python shell","Amazon MSK"],a:[0],e:"AppFlow is a no-code integration service for SaaS applications."}
]);

add("stream","events","S3 events and Amazon EventBridge",`
${learn(["Reacting to new files with S3 Event Notifications","EventBridge event buses, rules, patterns and targets","Schedules with EventBridge Scheduler","EventBridge Pipes, archive and replay","Designing reliable event-driven pipelines"])}
<p>An <b>event-driven</b> pipeline starts work when something happens (a file arrives, a job fails) instead of checking on a timer. It reacts faster and wastes no compute polling.</p>
<h2>S3 Event Notifications</h2>
<p>A bucket can send a notification when objects are created, deleted, restored or replicated. You can filter by <b>prefix</b> and <b>suffix</b>, such as <code>raw/</code> and <code>.csv</code>. Destinations:</p>
<ul><li><b>Lambda</b>, <b>SQS</b> or <b>SNS</b> directly (the target's resource policy must allow S3 to send to it), or</li><li><b>Amazon EventBridge</b>: turn it on once for the bucket, and every event goes to EventBridge, where you can use richer filtering and many more targets.</li></ul>
${key("<p>S3 notifications are delivered <b>at least once</b>, usually within seconds, and not always in order. Make the processing idempotent. Also, two notification configurations on the same bucket can't overlap on the same prefix and event type; EventBridge avoids that limit.</p>")}
<h2>Amazon EventBridge</h2>
${F.events}
${table(["Part","What it is"],[
 ["Event","A JSON message describing a change: source, detail-type, time, detail"],
 ["Event bus","Receives events. The default bus gets AWS service events; you can create custom buses and receive events from SaaS partners or other accounts"],
 ["Rule","An event pattern (or a schedule) plus up to 5 targets"],
 ["Target","What runs: Lambda, Step Functions, Glue workflow, ECS task, SQS, SNS, Kinesis, Firehose, API destinations (any HTTP API) and more"],
 ["Input transformer","Reshapes the event before it reaches the target"]])}
<pre><code>{
  "source": ["aws.s3"],
  "detail-type": ["Object Created"],
  "detail": {
    "bucket": { "name": ["my-lake"] },
    "object": { "key": [{ "prefix": "raw/orders/" }] }
  }
}</code></pre>
<h2>Schedules</h2>
<p><b>EventBridge Scheduler</b> runs one-time or recurring schedules (cron or rate expressions, with time zones) against hundreds of targets, and is the recommended way to run anything “every night at 2 AM”. Scheduled rules on the event bus still work too.</p>
<h2>EventBridge Pipes</h2>
<p><b>Pipes</b> connect a <b>source</b> (SQS, Kinesis, DynamoDB Streams, MSK…) to a <b>target</b> point to point, with optional <b>filtering</b> and <b>enrichment</b> (Lambda, Step Functions, API) in between, with no glue code.</p>
<h2>Reliability</h2>
<ul><li>Failed deliveries are retried (up to 24 hours by default); events that still fail can go to a <b>dead-letter queue</b> (SQS).</li><li><b>Archive and replay</b>: keep events and resend them later, for example after fixing a bug.</li><li>Use an <b>SQS queue</b> between S3 and the processor when you need to absorb bursts or control how fast files are processed.</li></ul>
${tip("<p>“Start processing as soon as a file lands, no polling” → S3 event → <b>EventBridge</b> (or Lambda/SQS).<br>“Run the pipeline every day at 6 AM” → <b>EventBridge Scheduler</b>.<br>“Alert when a Glue job fails” → EventBridge rule on Glue job state change → <b>SNS</b>.<br>“Connect DynamoDB Streams to Step Functions with filtering, no code” → <b>EventBridge Pipes</b>.</p>")}
`,[
 {q:"A pipeline must start as soon as a CSV file lands under raw/ in a bucket, with no polling. What is the best design?",o:["S3 event notification (directly or via EventBridge) that starts the processing","A cron job on EC2 that lists the bucket every minute","A daily Glue crawler","CloudTrail Lake queries"],a:[0],e:"Event notifications react immediately without polling."},
 {q:"What is the recommended way to run a Glue workflow every day at 2 AM in a given time zone?",o:["EventBridge Scheduler","An S3 lifecycle rule","An SQS delay queue","Kinesis retention"],a:[0],e:"EventBridge Scheduler runs cron schedules with time zones against many targets."},
 {q:"S3 event notifications are delivered…",o:["At least once, usually within seconds, not always in order","Exactly once, in order","Only once per day","Only to Lambda"],a:[0],e:"Design consumers to be idempotent."},
 {q:"How can you resend last week's events to a fixed consumer?",o:["EventBridge archive and replay","S3 versioning","CloudWatch alarms","IAM Access Analyzer"],a:[0],e:"Archives store events so they can be replayed later."}
]);

//@@EXTRA
addPractice("stream","stream-practice","Practice bank: streaming and ingestion","Kinesis, Firehose, MSK, Flink, DMS, DataSync, AppFlow and EventBridge",[
 {d:1,q:"IoT devices send 5 KB readings. Three teams must process the same data in real time, each needing the full read throughput, and data must be replayable for 7 days. What should you use?",
  o:["Kinesis Data Streams with 7-day retention and enhanced fan-out consumers","Amazon Data Firehose to S3","Amazon SQS standard queue","Amazon SNS topic"],a:[0],
  e:"KDS stores data for replay and enhanced fan-out gives each consumer its own throughput.",
  w:["Replay, multiple consumers, full throughput each.","No replay and one destination per stream.","A message is consumed and deleted; no fan-out replay.","Push-only, no storage or replay."]},
 {d:1,q:"Clickstream JSON must land in S3 as Parquet, partitioned by event date, with the least operational effort. What should you build?",
  o:["Firehose with record format conversion (Glue table schema) and dynamic partitioning","Kinesis Data Streams with a custom consumer on EC2 writing Parquet","Lambda writing each event as a separate S3 object","DMS to S3"],a:[0],
  e:"Firehose does conversion and partitioning without servers.",
  w:["Fully managed and does both.","Works but you run and scale the consumer.","Creates millions of tiny JSON files.","DMS is for databases."]},
 {d:3,q:"A Kinesis producer gets ProvisionedThroughputExceededException. Metrics show one shard at its limit and the others nearly idle. The partition key is country_code. What is the best fix?",
  o:["Use a partition key with high cardinality, such as device_id","Increase the retention period","Add enhanced fan-out consumers","Switch the consumer to Lambda"],a:[0],
  e:"A low-cardinality key concentrates traffic on a few shards.",
  w:["Spreads writes evenly across shards.","Retention doesn't affect write throughput.","Fan-out helps reads, not writes.","Consumers don't cause producer throttling."]},
 {d:1,q:"A Lambda function consumes a Kinesis stream. One malformed record makes the whole batch fail repeatedly, blocking the shard. Which TWO settings help?",
  o:["Bisect batch on function error","An on-failure destination with a maximum retry attempts limit","Increase the stream's retention","Turn off encryption","Use provisioned capacity mode"],a:[0,1],
  e:"Bisecting isolates the bad record; limited retries plus an on-failure destination stop it blocking the shard.",
  w:["Splits the batch to find the bad record.","Stops endless retries and records the failure.","Keeps blocked data longer, doesn't unblock it.","Unrelated.","Unrelated to processing errors."]},
 {d:1,q:"A retailer already runs Apache Kafka on-premises with many Kafka Connect connectors. They want to move to AWS and keep their tools. What fits best?",
  o:["Amazon MSK with MSK Connect","Kinesis Data Streams","Amazon SQS FIFO","Amazon Data Firehose"],a:[0],
  e:"MSK is Kafka-compatible and MSK Connect runs Kafka Connect connectors.",
  w:["Same APIs and connectors.","Different API; code must change.","A queue, not a Kafka replacement.","A delivery service, not Kafka."]},
 {d:1,q:"Operations needs an alert within seconds when a payment terminal's error rate in the last minute exceeds a threshold. The data is in a Kinesis stream. What should process it?",
  o:["Managed Service for Apache Flink with a windowed aggregation","A nightly Glue job","Athena queries every hour","S3 lifecycle rules"],a:[0],
  e:"Flink keeps state and computes windowed metrics continuously.",
  w:["Real-time, stateful windows.","Far too late.","Too late, and Athena reads S3, not the stream.","Unrelated."]},
 {d:1,q:"A MySQL database on-premises must be replicated continuously into the S3 data lake so analysts see changes within minutes. What should you use?",
  o:["AWS DMS with full load + CDC to S3","AWS DataSync","Daily mysqldump files uploaded with the CLI","Amazon AppFlow"],a:[0],
  e:"DMS CDC streams inserts, updates and deletes to S3.",
  w:["Initial copy plus continuous changes.","Moves files, not database changes.","Daily, not near-real-time.","For SaaS apps, not MySQL."]},
 {d:1,q:"After a DMS migration from Oracle to Aurora PostgreSQL, the target has the tables and data but no stored procedures or secondary indexes. Why?",
  o:["DMS migrates data and basic table structure; code objects and secondary indexes must be converted or created separately","DMS failed","Aurora doesn't support indexes","CDC was not enabled"],a:[0],
  e:"Use DMS Schema Conversion (or SCT) for code and objects.",
  w:["Expected DMS behaviour.","The data copied fine.","Aurora supports indexes.","CDC is about ongoing changes."]},
 {d:1,q:"A company must copy 80 TB from an on-premises NFS file server to S3, then sync changes weekly. The link has spare bandwidth. What should it use?",
  o:["AWS DataSync with a scheduled task","AWS DMS","Amazon AppFlow","AWS Transfer Family"],a:[0],
  e:"DataSync handles large and recurring NFS/SMB transfers with verification.",
  w:["Built for this.","For databases.","For SaaS apps.","For partner file exchange by SFTP/FTP."]},
 {d:1,q:"Partners send invoices by SFTP, and files must land in S3 to trigger processing. The company doesn't want to manage servers. What should it use?",
  o:["AWS Transfer Family SFTP endpoint storing to S3, with an S3 event to start processing","An EC2 instance running OpenSSH","DataSync","AppFlow"],a:[0],
  e:"Transfer Family is managed SFTP backed by S3.",
  w:["Managed, and files trigger events.","Servers to patch and scale.","Not an SFTP server.","Not an SFTP server."]},
 {d:3,q:"A Glue job must start as soon as a file lands under s3://lake/raw/orders/, and a second rule must alert the team if the job fails. What is the simplest design?",
  o:["Turn on EventBridge for the bucket; one rule for Object Created with the prefix starts the job (via a workflow or Step Functions); another rule on Glue job FAILED state sends to SNS","A Lambda that lists the bucket every minute","A crawler every 5 minutes","CloudTrail Insights"],a:[0],
  e:"EventBridge handles both the trigger and the failure alert with no polling.",
  w:["Event-driven, with alerting.","Polling wastes compute and adds delay.","Crawlers update the catalog; they don't run jobs.","Detects unusual API activity."]},
 {d:3,q:"A consumer had a bug and processed events incorrectly for two days. The events came through an EventBridge custom bus. How can they be reprocessed?",
  o:["Replay them from an EventBridge archive that was set up on the bus","Restore S3 versions","Read them from CloudWatch metrics","Re-run the Glue crawler"],a:[0],
  e:"Archive and replay exists for this; the archive must be created beforehand.",
  w:["Replays archived events.","Events aren't stored in S3.","Metrics are numbers, not events.","Unrelated."]},
 {d:1,q:"Sales data from Salesforce must be loaded into Redshift every hour with filtering and field mapping, without code. What fits?",
  o:["Amazon AppFlow","AWS DMS","Amazon MSK Connect","AWS DataSync"],a:[0],
  e:"AppFlow connects SaaS applications to AWS without code.",
  w:["No-code SaaS integration.","For databases.","Possible with connectors but needs Kafka.","For file systems."]},
 {d:2,q:"Firehose delivers to S3 every 60 seconds, producing thousands of small files per hour. Athena queries are slow. What should you change first?",
  o:["Increase the buffer interval and buffer size","Add Lambda transformation","Switch the destination to OpenSearch","Use enhanced fan-out"],a:[0],
  e:"Bigger buffers produce fewer, larger files.",
  w:["Directly reduces file count.","Doesn't change file sizes.","Changes the use case.","Not a Firehose feature."]},
 {d:4,q:"A Kinesis data stream carries card transactions. The security team requires encryption at rest with a key they control and no traffic over the internet from the VPC producers. What should you do?",
  o:["Enable server-side encryption with a customer managed KMS key and use a VPC interface endpoint for Kinesis","Encrypt records in Lambda after reading","Use a public endpoint with HTTPS only","Store the data in DynamoDB instead"],a:[0],
  e:"KDS supports SSE with KMS keys and PrivateLink endpoints.",
  w:["Meets both requirements.","Data is unencrypted at rest in the stream.","Traffic still leaves the VPC to a public endpoint.","Avoids, rather than solves, the requirement."]}
]);

addInterview("stream","stream-interview","Interview questions: streaming and ingestion","Kinesis, Firehose, MSK, Flink, DMS and event-driven ingestion",[
 {l:"b",q:"Explain the difference between Kinesis Data Streams and Amazon Data Firehose.",a:"<p>KDS is a durable, replayable stream: you manage capacity (shards or on-demand), and write your own consumers (Lambda, KCL, Flink), with millisecond latency and many independent readers. Firehose is a delivery service: no capacity to manage, it buffers, optionally transforms and converts, and loads into one destination such as S3, Redshift, Iceberg or OpenSearch, with latency of seconds to minutes and no replay. I often use both: KDS for real-time consumers, plus Firehose reading the same stream to archive to S3.</p>",f:"Replay and multiple consumers versus managed delivery."},
 {l:"b",q:"What is a shard and how do you size a stream?",a:"<p>A shard is a unit of capacity: 1 MB/s or 1,000 records/s in, 2 MB/s out. For provisioned mode I take peak write MB/s and records/s, divide by the per-shard limits, take the larger number and add headroom; I also check read needs (number of consumers, or use enhanced fan-out). If traffic is unpredictable I use on-demand mode instead and let Kinesis scale.</p>",f:"Using both MB/s and records/s, and knowing on-demand as the alternative."},
 {l:"i",q:"How do you handle a hot shard?",a:"<p>Confirm with per-shard (enhanced) CloudWatch metrics that one shard is throttling while others are idle. Root cause is almost always a low-cardinality or skewed partition key. Fix it by choosing a higher-cardinality key, adding a random suffix if per-key ordering isn't needed, or splitting the hot shard. Producers should batch with PutRecords or the KPL and retry with exponential backoff.</p>",f:"Diagnosis with metrics first, then the key-design fix."},
 {l:"i",q:"How do you guarantee correct results when Kinesis or S3 events can be delivered more than once?",a:"<p>Design idempotent consumers. Give each event a unique ID and make the write an upsert or a conditional put (DynamoDB condition expressions, MERGE into Iceberg or Redshift on the key), or keep a processed-IDs table with TTL. For aggregates, use Flink with checkpoints and transactional sinks for exactly-once results. Ordering only holds per shard or partition, so I don't rely on global order.</p>",f:"At-least-once delivery handled by idempotency, not hope."},
 {l:"i",q:"Lambda consuming Kinesis keeps failing on one bad record. What do you do?",a:"<p>In the event source mapping, enable <b>bisect batch on function error</b> to isolate the record, set <b>maximum retry attempts</b> and <b>maximum record age</b>, and configure an <b>on-failure destination</b> (SQS or SNS) that receives the shard and sequence-number details for later inspection. In the function, return <b>partial batch responses</b> (ReportBatchItemFailures) so only failed records are retried. Monitor IteratorAge to spot consumers falling behind.</p>",f:"Concrete ESM settings and IteratorAge monitoring."},
 {l:"i",q:"When would you choose MSK over Kinesis?",a:"<p>When the team already uses Kafka or needs Kafka APIs and the Kafka ecosystem (Kafka Connect, Kafka Streams, Schema Registry tooling), wants to migrate an existing Kafka workload with minimal code change, or needs Kafka-specific configuration. Kinesis wins when I want the simplest AWS-native serverless option with IAM integration and little operations work. MSK Serverless narrows the operations gap.</p>",f:"A reasoned choice, not loyalty to one tool."},
 {l:"s",q:"Design a real-time fraud-detection pipeline on AWS.",a:"<p>Card events go into Kinesis Data Streams (on-demand, KMS encryption, partition key = card ID so each card's events stay ordered). A Managed Flink application keeps per-card state (recent amounts, locations), applies rules and calls a SageMaker endpoint for a model score, using event-time windows with watermarks. Suspicious results go to a second stream that Lambda reads to block the card and notify through SNS. Firehose also reads the raw stream to archive to S3 as Parquet for training and audit. Flink checkpoints give recovery; CloudWatch alarms watch iterator age, Flink backpressure and errors.</p>",f:"Ordering key choice, state, low latency, archive for ML, and operations."},
 {l:"i",q:"How does DMS CDC work, and what do you need on the source?",a:"<p>After an optional full load, DMS reads the database's transaction log (MySQL binlog, Oracle redo/LogMiner, PostgreSQL WAL via logical replication, SQL Server CDC tables) and applies each committed change to the target in commit order. The source needs logging enabled in the right format and retained long enough (for example binlog_format=ROW and adequate retention for MySQL; supplemental logging for Oracle), and a user with the required privileges. For S3 targets each row carries an operation flag and timestamp, which downstream jobs merge.</p>",f:"Source prerequisites and what the S3 output looks like."},
 {l:"b",q:"Which service would you use to bring files from an on-premises NAS into S3?",a:"<p>AWS DataSync: install an agent near the NAS, create NFS or SMB source and S3 destination locations, and run a task once or on a schedule. It handles parallelism, encryption, integrity checks and bandwidth limits, and copies only changes on later runs. If the network were too slow for the volume, I'd look at Direct Connect or AWS Data Transfer Terminal, since Snowball Edge is no longer offered to new customers.</p>",f:"DataSync specifics, plus awareness of the Snowball change."},
 {l:"i",q:"S3 Event Notifications or EventBridge: which do you prefer?",a:"<p>Direct S3 notifications are simple and fast for a single consumer (Lambda, SQS, SNS) but are limited to prefix/suffix filters and can't have overlapping configurations for the same prefix. EventBridge gives rich content filtering, many targets per event, multiple rules on the same prefix, archive and replay, and cross-account buses. For pipelines I usually choose EventBridge, often targeting Step Functions or an SQS queue to control concurrency.</p>",f:"Knowing the overlap limitation and EventBridge's extra features."},
 {l:"s",q:"How do you handle late-arriving events in a streaming aggregation?",a:"<p>Use <b>event time</b> rather than processing time, with <b>watermarks</b> that tell the engine how long to wait for stragglers, and an allowed-lateness setting that updates already-emitted windows when late data arrives. Events later than that go to a side output for separate handling. Downstream, write results as upserts so corrected windows overwrite earlier ones.</p>",f:"Event time versus processing time, watermarks, and upsert sinks."}
]);
