/* ===================== WEEK 7: OTHER STORES, ICEBERG, GENAI ===================== */
F.ddb=svgf("A DynamoDB table, its keys and a GSI","0 0 760 340",
  zn(20,20,420,200,"Table: Orders","partition key: customer_id · sort key: order_date",{s:1,c:"a"})+
  [["c-17","2026-11-02","SHIPPED","59.90"],["c-17","2026-12-01","PENDING","12.00"],["c-17","2026-12-07","PENDING","80.50"],["c-42","2026-12-05","SHIPPED","19.99"]].map((r,i)=>
    r.map((v,k)=>bx(34+k*100,72+i*36,94,30,"",v,{s:1,mono:true,r:5,c:k<2&&i<3?"o":""})).join("")).join("")+
  tx(230,232,"Query: customer_id = c-17 AND order_date ≥ 2026-12-01",{c:"lbl",tc:"o",s:2})+
  zn(480,20,260,200,"GSI: by status","partition key: status · sort key: order_date",{s:3,c:"t"})+
  [["PENDING","2026-12-01"],["PENDING","2026-12-07"],["SHIPPED","2026-11-02"],["SHIPPED","2026-12-05"]].map((r,i)=>
    r.map((v,k)=>bx(494+k*118,72+i*36,112,30,"",v,{s:3,mono:true,r:5,c:i<2?"t":""})).join("")).join("")+
  ar([[440,120],[478,120]],{s:3,c:"t"})+pk([[440,120],[480,120]],{only:"3",c:"t"})+
  tx(610,232,"Query: status = PENDING",{c:"lbl",tc:"t",s:3})+
  bx(20,262,200,62,"DynamoDB Streams","every change, 24 h",{s:4,c:"b"})+bx(270,262,200,62,"Lambda / Pipes","react, replicate",{s:4})+
  ar([[220,293],[268,293]],{s:4,c:"b"})+pk([[220,293],[270,293]],{only:"4",c:"b"})+
  bx(520,262,220,62,"Export to S3","from PITR, no RCUs used",{s:5,c:"g"}),
 ["Every item has a <b>partition key</b> (customer_id). Adding a <b>sort key</b> (order_date) lets one customer have many items, stored in order.",
  "A <b>Query</b> reads one partition key value, optionally with a sort key condition. It's fast and cheap. A <b>Scan</b> reads the whole table and should be avoided.",
  "A <b>global secondary index</b> (GSI) stores the same items under a different key (status), so you can query by status too.",
  "<b>DynamoDB Streams</b> records every insert, update and delete for 24 hours, so Lambda or EventBridge Pipes can react to changes.",
  "<b>Export to S3</b> copies a point-in-time snapshot to the lake as DynamoDB JSON or Ion without using read capacity, ready for Athena or Glue."]);

F.storechoice=svgf("Picking a data store by access pattern","0 0 760 360",
  [["Transactions, joins, SQL, existing app","RDS / Aurora","a"],
   ["Key-value at any scale, single-digit ms","DynamoDB","o"],
   ["Microsecond cache in front of a database","ElastiCache / DAX","t"],
   ["Durable in-memory Redis/Valkey database","MemoryDB","t"],
   ["Full-text search, log analytics, vectors","OpenSearch Service","b"],
   ["JSON documents, MongoDB-compatible","DocumentDB","g"],
   ["Relationships: graphs, fraud rings","Neptune","g"],
   ["Time series: sensor and metrics data","Timestream","g"],
   ["Analytics over TBs with SQL","Redshift / Athena on S3","w"]].map(([n,s,c],i)=>
    bx(20,10+i*38,380,32,"",n,{s:1+Math.floor(i/3),r:6,al:"l"})+ar([[400,26+i*38],[448,26+i*38]],{s:1+Math.floor(i/3),c})+bx(450,10+i*38,290,32,"",s,{s:1+Math.floor(i/3),c,r:6})).join(""),
 ["Relational workloads go to <b>RDS or Aurora</b>; huge key-value workloads to <b>DynamoDB</b>; pure caching to <b>ElastiCache</b> or <b>DAX</b>.",
  "<b>MemoryDB</b> is a durable in-memory database; <b>OpenSearch</b> handles search, logs and vector search; <b>DocumentDB</b> stores JSON documents.",
  "Specialised shapes get specialised stores: <b>Neptune</b> for graphs, <b>Timestream</b> for time series, and <b>Redshift</b> or <b>Athena</b> for analytics."]);

F.iceberg=svgf("How an Iceberg table is organised","0 0 760 350",
  bx(20,20,170,62,"Catalog","Glue Data Catalog|or S3 Tables",{s:1,c:"a"})+
  bx(230,20,190,62,"metadata.json","schema · partition spec|snapshots list",{s:1,c:"a"})+ar([[190,51],[228,51]],{s:1,c:"a"})+
  bx(230,110,190,54,"Snapshot 3 (current)","manifest list",{s:2,c:"o"})+bx(460,110,140,54,"Snapshot 2","older version",{s:4})+bx(620,110,120,54,"Snapshot 1","",{s:4})+
  ar([[325,82],[325,108]],{s:2,c:"o"})+
  [0,1].map(i=>bx(150+i*210,196,180,50,"Manifest "+(i+1),"files + column stats",{s:2,c:"t"})).join("")+
  ar([[300,164],[240,194]],{s:2,c:"t"})+ar([[350,164],[450,194]],{s:2,c:"t"})+
  [0,1,2,3,4].map(i=>bx(40+i*140,280,124,46,"","data-"+(i+1)+".parquet",{s:3,mono:true,r:6,c:i===4?"o":""})).join("")+
  ar([[200,246],[102,278]],{s:3})+ar([[240,246],[242,278]],{s:3})+ar([[420,246],[382,278]],{s:3})+ar([[460,246],[522,278]],{s:3})+
  ar([[500,246],[640,278]],{s:3})+ar([[530,164],[530,194]],{s:4,dash:true})+tx(540,184,"time travel",{c:"lbl",s:4,a:"start"}),
 ["The <b>catalog</b> points to the table's current <b>metadata file</b>, which holds the schema, partition spec and the list of snapshots. Changing that pointer is an atomic commit: this is how Iceberg gets ACID transactions on S3.",
  "Each <b>snapshot</b> is a complete version of the table. Its manifest list points to <b>manifest files</b>, which list data files with per-column min/max statistics.",
  "Engines use those statistics to skip files, then read only the needed Parquet <b>data files</b>. A write adds new files and a new snapshot; it never edits files in place.",
  "Older snapshots stay available, so you can query the table <b>as it was</b> (time travel) or roll back, until you expire them."]);

F.rag=svgf("Retrieval-augmented generation with a Bedrock Knowledge Base","0 0 760 360",
  tx(20,26,"Ingestion (when documents change)",{a:"start",c:"h",s:1})+
  bx(20,40,130,56,"S3 documents","PDF, HTML, docs",{s:1,c:"g"})+bx(180,40,120,56,"Chunk","split into|passages",{s:1})+
  bx(330,40,130,56,"Embed","Titan / Cohere|model",{s:2,c:"a"})+bx(490,40,250,56,"Vector store","OpenSearch Serverless, Aurora|pgvector, S3 Vectors…",{s:2,c:"t"})+
  ar([[150,68],[178,68]],{s:1})+ar([[300,68],[328,68]],{s:2,c:"a"})+ar([[460,68],[488,68]],{s:2,c:"t"})+pk([[150,68],[490,68]],{only:"2",c:"a",dur:3})+
  tx(20,152,"Question time",{a:"start",c:"h",s:3})+
  bx(20,166,130,56,"User question","“What is our|refund policy?”",{s:3})+bx(180,166,120,56,"Embed","the question",{s:3,c:"a"})+
  bx(330,166,160,56,"Similarity search","top-k chunks|(HNSW index)",{s:3,c:"t"})+
  ar([[150,194],[178,194]],{s:3})+ar([[300,194],[328,194]],{s:3,c:"a"})+ar([[615,96],[615,130],[410,130],[410,164]],{s:3,c:"t",dash:true})+
  bx(330,256,160,64,"Prompt","question + retrieved|chunks",{s:4,c:"o"})+ar([[410,222],[410,254]],{s:4,c:"o"})+
  bx(540,256,200,64,"Foundation model","answer with citations",{s:5,c:"a"})+ar([[490,288],[538,288]],{s:5,c:"a"})+pk([[490,288],[540,288]],{only:"5",c:"a"}),
 ["Documents in S3 are split into <b>chunks</b> (passages of a few hundred tokens).",
  "An <b>embedding model</b> turns each chunk into a vector (a list of numbers capturing meaning). The vectors and the text are stored in a <b>vector store</b>.",
  "When a user asks a question, it is embedded with the same model, and the store finds the most similar chunks using an approximate nearest neighbour index such as <b>HNSW</b>.",
  "The retrieved chunks are added to the prompt as context.",
  "The foundation model answers from that context and can cite its sources. Bedrock Knowledge Bases run this whole flow as a managed service."]);

F.quick=svgf("From the lake to a dashboard","0 0 760 280",
  bx(20,100,140,64,"S3 data lake","Parquet / Iceberg",{s:1,c:"g"})+bx(190,100,140,64,"Athena","or Redshift",{s:1,c:"a"})+ar([[160,132],[188,132]],{s:1})+
  zn(370,20,230,240,"Amazon Quick Sight","",{s:2,c:"t"})+
  bx(386,64,198,50,"Dataset","joins, calculated fields",{s:2})+
  bx(386,130,94,56,"SPICE","in-memory",{s:3,c:"o"})+bx(490,130,94,56,"Direct","query",{s:3})+
  bx(386,200,198,46,"","row-level security rules",{s:5,c:"w",r:6})+
  ar([[330,132],[384,89]],{s:2,c:"t"})+ar([[440,114],[433,128]],{s:3,c:"o"})+ar([[530,114],[537,128]],{s:3})+
  bx(630,60,110,64,"Dashboard","visuals, filters",{s:4,c:"a"})+bx(630,150,110,64,"Embedded","in your app",{s:4})+
  ar([[600,120],[628,92]],{s:4,c:"a"})+ar([[600,150],[628,182]],{s:4}),
 ["Curated data sits in the lake (or Redshift) and is queried through Athena or Redshift.",
  "A Quick Sight <b>dataset</b> defines which tables, joins and calculated fields a dashboard uses.",
  "Choose <b>SPICE</b> (imported into fast in-memory storage, refreshed on a schedule) or <b>direct query</b> (always live, runs SQL each time).",
  "Authors build <b>dashboards</b> that readers open in the browser or that are <b>embedded</b> in your own applications.",
  "<b>Row-level security</b> rules make each reader see only their rows, such as their own region."]);

add("stores","dynamodb","Amazon DynamoDB",`
${learn(["Tables, items, partition keys and sort keys","Capacity modes, RCUs and WCUs, and hot partitions","Query versus Scan, GSIs and LSIs","Streams, TTL, DAX and global tables","Backups and getting DynamoDB data into the lake"])}
<p><b>Amazon DynamoDB</b> is a fully managed, serverless <b>NoSQL key-value and document</b> database with single-digit millisecond performance at any scale. There are no servers or storage to manage. It's used for shopping carts, user profiles, game state, IoT device state and pipeline metadata (job runs, watermarks, locks).</p>
${F.ddb}
<h2>Keys</h2>
<ul><li>A table stores <b>items</b> (up to 400 KB each) made of attributes. Only the key attributes are required; other attributes can differ per item.</li><li><b>Partition key</b> only (simple primary key): each value identifies one item. <b>Partition key + sort key</b> (composite): many items per partition key, kept sorted, so you can query ranges.</li><li>DynamoDB hashes the partition key to place data on internal partitions. A partition key value that gets most of the traffic creates a <b>hot partition</b>. Choose keys with many distinct, evenly used values (user_id, device_id), or add a suffix to spread writes (<b>write sharding</b>).</li></ul>
<h2>Capacity</h2>
${table(["Mode","How","Choose when"],[
 ["On-demand","Pay per request; scales instantly","Unknown, spiky or new workloads (the default choice today)"],
 ["Provisioned","Set RCUs and WCUs, optionally with auto scaling; cheaper for steady traffic, Reserved Capacity available","Predictable, steady traffic"]])}
<p><b>1 RCU</b> = one strongly consistent read per second of up to 4 KB, or two eventually consistent reads. <b>1 WCU</b> = one write per second of up to 1 KB. Transactional reads and writes cost double. Example: reading 10 items of 6 KB per second with strong consistency needs 10 × 2 = 20 RCUs (6 KB rounds up to 8 KB = 2 units).</p>
<h2>Reading data and indexes</h2>
${table(["","Global secondary index (GSI)","Local secondary index (LSI)"],[
 ["Key","Any partition key and sort key","Same partition key, different sort key"],
 ["When created","Any time","Only when the table is created"],
 ["Consistency","Eventually consistent only","Strong or eventual"],
 ["Capacity","Its own (provisioned mode) ","Shares the table's"],
 ["Limits","Up to 20 per table","Up to 5; 10 GB per partition key value"]])}
<p>Use <b>Query</b> (by key) wherever possible; <b>Scan</b> reads every item and consumes capacity for all of them. Design tables around your access patterns first.</p>
<h2>More features</h2>
<ul>
<li><b>DynamoDB Streams</b>: a time-ordered log of item changes kept for 24 hours, read by Lambda or Pipes for triggers, auditing and replication. <b>Kinesis Data Streams for DynamoDB</b> is an alternative with longer retention and more consumers.</li>
<li><b>TTL</b> (time to live): set an expiry timestamp attribute and DynamoDB deletes expired items for free, typically within a few days; deletions appear in the stream.</li>
<li><b>DAX</b> (DynamoDB Accelerator): an in-memory cache giving microsecond reads, with almost no code change.</li>
<li><b>Global tables</b>: multi-Region, multi-active replication.</li>
<li><b>Transactions</b>: all-or-nothing writes across up to 100 items.</li>
<li><b>Backups</b>: on-demand backups and <b>point-in-time recovery</b> (PITR) to any second in the last 35 days.</li>
<li><b>Into the lake</b>: <b>export to S3</b> (full or incremental, from PITR, no read capacity used), <b>zero-ETL</b> to Redshift or OpenSearch, or Glue reading the export. Import from S3 creates new tables.</li>
</ul>
${tip("<p>“Single-digit millisecond key lookups at huge scale, serverless” → <b>DynamoDB</b>.<br>“Query by an attribute that isn't the key” → add a <b>GSI</b>.<br>“Automatically delete sessions after 24 hours” → <b>TTL</b>.<br>“React to every change in a table” → <b>Streams</b> + Lambda.<br>“Microsecond reads” → <b>DAX</b>.<br>“Analyse DynamoDB data in Athena without affecting the table” → <b>export to S3</b>.</p>")}
`,[
 {q:"How many RCUs are needed for 10 strongly consistent reads per second of 6 KB items?",o:["20","10","15","60"],a:[0],e:"6 KB rounds up to 8 KB = 2 RCUs per read; 10 × 2 = 20."},
 {q:"Users must query orders by status, which is not part of the table's key. The table already exists. What should you add?",o:["A global secondary index on status","A local secondary index on status","A Scan with a filter","A second table updated by hand"],a:[0],e:"GSIs can be added at any time with a different key."},
 {q:"How can expired session items be deleted automatically at no cost?",o:["Enable TTL on an expiry attribute","Run a nightly Scan and delete","Use DAX","Use global tables"],a:[0],e:"TTL deletes expired items without consuming write capacity."},
 {q:"Analysts want to query a large DynamoDB table with Athena without affecting its performance. What is best?",o:["Export the table to S3 (from PITR) and query the export","Run Scans from Athena every hour","Increase the table's RCUs","Use DAX"],a:[0],e:"Export to S3 doesn't consume read capacity."}
]);

add("stores","relational","RDS, Aurora, MemoryDB, OpenSearch and other stores",`
${learn(["Amazon RDS: engines, Multi-AZ and read replicas","Amazon Aurora and Aurora Serverless v2","Caches and in-memory databases: ElastiCache, MemoryDB","Amazon OpenSearch Service","Purpose-built stores: DocumentDB, Neptune, Keyspaces, Timestream","Choosing the right store"])}
<h2>Amazon RDS (Relational Database Service)</h2>
<p>Managed relational databases: <b>MySQL, PostgreSQL, MariaDB, Oracle, SQL Server and Db2</b>. AWS handles installation, patching, backups and failover.</p>
${table(["Feature","Purpose","Key detail"],[
 ["Multi-AZ","High availability","A standby in another AZ receives synchronous copies; automatic failover in about a minute or two. The standby doesn't serve reads (except Multi-AZ DB cluster deployments with readable standbys)"],
 ["Read replicas","Scale reads, reporting","Asynchronous copies, can be in other Regions; can be promoted to a standalone database"],
 ["Automated backups","Point-in-time restore","1–35 days retention; plus manual snapshots"],
 ["RDS Proxy","Connection pooling","Protects the database from many short connections (e.g. from Lambda)"]])}
<h2>Amazon Aurora</h2>
<ul><li>AWS's cloud-native engine compatible with <b>MySQL and PostgreSQL</b>, up to several times faster than the standard engines.</li><li>Storage keeps <b>6 copies across 3 AZs</b> and grows automatically; up to <b>15 low-latency read replicas</b> share the same storage.</li><li><b>Aurora Serverless v2</b> scales capacity in fine steps with demand. <b>Global Database</b> replicates to other Regions within about a second.</li><li>Zero-ETL to Redshift, and pgvector for vector search in Aurora PostgreSQL.</li></ul>
${F.storechoice}
<h2>In-memory stores</h2>
<ul><li><b>Amazon ElastiCache</b> (Valkey, Redis OSS, Memcached): a cache in front of databases to cut latency and load; data may be lost on failure.</li><li><b>Amazon MemoryDB</b>: a durable, Redis/Valkey-compatible in-memory <b>database</b> with a Multi-AZ transaction log, for microsecond reads and millisecond writes; also supports vector search.</li></ul>
<h2>Amazon OpenSearch Service</h2>
<p>Managed OpenSearch (the open-source fork of Elasticsearch): <b>full-text search</b>, <b>log and clickstream analytics</b> with OpenSearch Dashboards, and <b>vector search</b>. Runs as provisioned domains (choose instances, use UltraWarm and cold storage for older data) or <b>OpenSearch Serverless</b> (collections, capacity in OCUs). Data arrives through Firehose, OpenSearch Ingestion pipelines, or zero-ETL from DynamoDB and S3.</p>
<h2>Purpose-built databases</h2>
${table(["Service","Type","Example"],[
 ["Amazon DocumentDB","Document (MongoDB-compatible)","Product catalogue with flexible JSON"],
 ["Amazon Neptune","Graph","Fraud rings, recommendations, knowledge graphs"],
 ["Amazon Keyspaces","Wide-column (Apache Cassandra-compatible)","Migrating Cassandra workloads"],
 ["Amazon Timestream","Time series","IoT sensor readings, application metrics"]])}
${tip("<p>“Relational, minimal changes from on-premises MySQL” → <b>RDS</b> or <b>Aurora</b>.<br>“Survive an AZ failure automatically” → <b>Multi-AZ</b>. “Offload reporting queries” → <b>read replica</b>.<br>“Lambda exhausts database connections” → <b>RDS Proxy</b>.<br>“Search logs and text with dashboards” → <b>OpenSearch</b>.<br>“Durable in-memory database” → <b>MemoryDB</b>; “cache” → <b>ElastiCache</b>.<br>“Relationships between entities” → <b>Neptune</b>.</p>")}
`,[
 {q:"Which RDS feature provides automatic failover if an Availability Zone fails?",o:["Multi-AZ deployment","Read replicas","Automated backups","RDS Proxy"],a:[0],e:"Multi-AZ keeps a synchronous standby in another AZ."},
 {q:"Heavy reporting queries slow down a production PostgreSQL database. What reduces the load with minimal change?",o:["Send reports to a read replica","Enable Multi-AZ","Use RDS Proxy","Move to DynamoDB"],a:[0],e:"Read replicas serve read-only traffic separately."},
 {q:"Which service is best for full-text search and log analytics with dashboards?",o:["Amazon OpenSearch Service","Amazon RDS","Amazon Neptune","Amazon Keyspaces"],a:[0],e:"OpenSearch is built for search and log analytics."},
 {q:"A team needs a durable Redis-compatible in-memory primary database. Which service fits?",o:["Amazon MemoryDB","Amazon ElastiCache Memcached","Amazon S3","Amazon Timestream"],a:[0],e:"MemoryDB is durable with a Multi-AZ transaction log."}
]);

add("stores","iceberg","Apache Iceberg and S3 Tables",`
${learn(["What an open table format is and why plain Parquet folders aren't enough","How Iceberg's metadata works","ACID writes, MERGE, schema and partition evolution, time travel","Copy-on-write versus merge-on-read","Table maintenance: compaction, snapshot expiry, orphan files","Amazon S3 Tables"])}
<p>A folder of Parquet files is fast to read but has no transactions: two jobs writing at once can corrupt results, readers may see half-written data, and you can't update or delete a single row. <b>Open table formats</b> such as <b>Apache Iceberg</b> (and Apache Hudi and Delta Lake) add a metadata layer that turns those files into a real table with database-like guarantees. Iceberg is the format AWS supports most widely: Athena, Glue, EMR, Redshift, Firehose and S3 Tables all work with it.</p>
${F.iceberg}
<h2>What Iceberg gives you</h2>
${table(["Feature","What it means"],[
 ["ACID transactions","Every write commits atomically; readers always see a complete snapshot; concurrent writers are handled with optimistic concurrency"],
 ["Row-level changes","INSERT, UPDATE, DELETE and <b>MERGE INTO</b> for upserts, CDC and GDPR deletions"],
 ["Schema evolution","Add, drop, rename or reorder columns safely; columns are tracked by ID, not name"],
 ["Hidden partitioning","Partition by a transform such as <code>day(order_ts)</code>; queries filter on order_ts and pruning happens automatically"],
 ["Partition evolution","Change the partition scheme (say, from month to day) without rewriting old data"],
 ["Time travel and rollback","Query <code>FOR TIMESTAMP AS OF</code> or <code>FOR VERSION AS OF</code>; roll back to an earlier snapshot"]])}
<pre><code>-- Athena: upsert today's changes into an Iceberg table
MERGE INTO lake.customers t
USING staging.customer_changes s ON t.customer_id = s.customer_id
WHEN MATCHED AND s.op = 'D' THEN DELETE
WHEN MATCHED THEN UPDATE SET email = s.email, city = s.city
WHEN NOT MATCHED THEN INSERT (customer_id, email, city) VALUES (s.customer_id, s.email, s.city);

SELECT * FROM lake.customers FOR TIMESTAMP AS OF TIMESTAMP '2026-12-01 00:00:00 UTC';</code></pre>
<h2>Copy-on-write or merge-on-read?</h2>
${table(["","Copy-on-write (CoW)","Merge-on-read (MoR)"],[
 ["On update/delete","Rewrites the affected data files","Writes small delete files; data files untouched"],
 ["Writes","Slower","Faster"],
 ["Reads","Fastest","Must merge delete files, slower until compacted"],
 ["Good for","Read-heavy tables with occasional changes","Frequent small updates, streaming CDC"]])}
<h2>Table maintenance</h2>
<ul><li><b>Compaction</b>: rewrite many small files into fewer large ones (Athena <code>OPTIMIZE … REWRITE DATA USING BIN_PACK</code>, Spark procedures, or automatic compaction in the Glue Data Catalog).</li><li><b>Expire snapshots</b>: remove old versions you no longer need for time travel, so their files can be deleted (Athena <code>VACUUM</code>).</li><li><b>Remove orphan files</b>: delete files no snapshot references, left by failed writes.</li></ul>
<h2>Amazon S3 Tables</h2>
<p><b>S3 Tables</b> are S3 storage built specifically for Iceberg tables. You create a <b>table bucket</b> and <b>namespaces</b>, then tables inside them. AWS automatically runs compaction, snapshot management and unreferenced-file removal, and optimises the storage for table workloads (higher transactions per second and faster queries than self-managed Iceberg in a general purpose bucket). Through the AWS analytics services integration, S3 Tables appear in the Glue Data Catalog (and Lake Formation) so Athena, Redshift, EMR, Glue, Firehose and Quick Sight can use them.</p>
${tip("<p>“Update and delete individual rows in the data lake” → <b>Iceberg</b>.<br>“Query the table as it was last week” → <b>time travel</b>.<br>“Change partitioning without rewriting data” → Iceberg <b>partition evolution</b>.<br>“Many small files slow down Iceberg reads” → <b>compaction</b>.<br>“Managed Iceberg with automatic maintenance” → <b>S3 Tables</b>.</p>")}
`,[
 {q:"Which feature lets you query an Iceberg table as it looked yesterday?",o:["Time travel with FOR TIMESTAMP AS OF","Partition projection","S3 versioning on each file","A Glue crawler"],a:[0],e:"Iceberg keeps snapshots that can be queried by time or version."},
 {q:"A table receives frequent small updates from CDC and must write quickly. Which Iceberg mode fits?",o:["Merge-on-read","Copy-on-write","Neither; Iceberg can't update","Interleaved"],a:[0],e:"MoR writes delete files instead of rewriting data files."},
 {q:"What do S3 Tables provide automatically?",o:["Iceberg table maintenance such as compaction and snapshot management","Relational joins in DynamoDB","Free Athena queries","Kinesis streams"],a:[0],e:"Table buckets manage Iceberg maintenance for you."},
 {q:"How does Iceberg make writes on S3 atomic?",o:["A commit swaps the catalog's pointer to a new metadata file","It locks the S3 bucket","It edits Parquet files in place","It uses DynamoDB as storage"],a:[0],e:"Readers see either the old or the new snapshot, never a mix."}
]);

add("stores","genai","Bedrock, embeddings and vector stores",`
${learn(["What Amazon Bedrock and foundation models are","Embeddings and vector search in plain words","RAG and Bedrock Knowledge Bases","Vector store options on AWS, including S3 Vectors","HNSW versus IVF indexes and distance metrics","The data engineer's job in a GenAI system"])}
<p>The exam now expects data engineers to support <b>generative AI</b> workloads: preparing data for them, storing vectors, and using models inside pipelines.</p>
<h2>Amazon Bedrock</h2>
<p><b>Amazon Bedrock</b> gives API access to <b>foundation models</b> (large pre-trained models) from Anthropic, Amazon (Nova, Titan), Meta, Mistral, Cohere and others, without managing infrastructure. Your prompts and data aren't used to train the base models. Useful features: <b>Knowledge Bases</b> (RAG), <b>Guardrails</b> (block harmful content, redact PII), <b>batch inference</b> (process large datasets in S3 at lower cost), fine-tuning, and agents.</p>
${simple("<p>An <b>embedding</b> turns text into a list of numbers (a vector) so that texts with similar meaning get similar vectors. “refund policy” and “how do I get my money back” end up close together even though they share no words. A <b>vector store</b> finds the stored vectors closest to a question's vector.</p>")}
${F.rag}
<h2>Vector store options</h2>
${table(["Store","Good for"],[
 ["Amazon OpenSearch Serverless (vector engine)","The default for Knowledge Bases; fast, rich search features, hybrid keyword + vector search"],
 ["Aurora PostgreSQL with pgvector","Vectors next to relational data you already have"],
 ["Amazon S3 Vectors","Very large, cost-sensitive vector sets with sub-second queries; vector buckets and indexes, a Knowledge Base option"],
 ["MemoryDB, Neptune Analytics, DocumentDB","Lowest latency in memory; graph-aware retrieval; document workloads"]])}
<h2>Indexes and distance</h2>
${table(["Index","How it works","Trade-off"],[
 ["HNSW (Hierarchical Navigable Small World)","A layered graph; search hops from far to near neighbours","High recall and fast queries; uses more memory, slower to build"],
 ["IVF (Inverted File)","Groups vectors into clusters; search checks only the closest clusters","Less memory and faster to build; recall depends on how many clusters you probe"]])}
<p>Both are <b>ANN</b> (approximate nearest neighbour) methods: they trade a tiny loss of accuracy for huge speed. Similarity is measured with <b>cosine similarity</b> (angle, the common choice for text), <b>Euclidean distance</b> or <b>dot product</b>. Use the same embedding model and dimension for documents and questions.</p>
<h2>The data engineer's part</h2>
<ul><li><b>Prepare sources</b>: extract text from PDFs and HTML, clean it, remove or mask PII, add metadata (department, date, access level) for filtering.</li><li><b>Chunking</b>: fixed-size with overlap, hierarchical, or semantic chunks. Too large dilutes relevance; too small loses context.</li><li><b>Keep vectors fresh</b>: re-sync the Knowledge Base when documents change (scheduled or event-driven), and delete vectors for removed documents.</li><li><b>Secure it</b>: KMS encryption, IAM, metadata filters so users only retrieve documents they're allowed to see.</li><li><b>Use models in pipelines</b>: Bedrock batch inference to classify, summarise or extract fields from millions of records; Amazon Q Developer to help write SQL and Glue code.</li></ul>
${tip("<p>“Chatbot answers from company documents, managed” → <b>Bedrock Knowledge Bases</b> (RAG).<br>“Cheapest storage for billions of vectors” → <b>S3 Vectors</b>.<br>“Vectors next to existing PostgreSQL data” → <b>pgvector on Aurora</b>.<br>“Highest recall, low latency, memory available” → <b>HNSW</b>; “lower memory” → <b>IVF</b>.<br>“Summarise 5 million support tickets overnight” → Bedrock <b>batch inference</b>.<br>“Mask PII in prompts and answers” → <b>Guardrails</b>.</p>")}
`,[
 {q:"What does an embedding represent?",o:["The meaning of text as a vector of numbers","A compressed copy of a file","An encryption key","A database index on a column"],a:[0],e:"Similar meanings produce nearby vectors."},
 {q:"Which index type generally gives high recall and fast queries at the cost of more memory?",o:["HNSW","IVF","B-tree","Bitmap"],a:[0],e:"HNSW builds a multi-layer graph that is fast and accurate but memory-hungry."},
 {q:"A company wants a managed RAG solution that ingests documents from S3 and answers questions with citations. What should it use?",o:["Amazon Bedrock Knowledge Bases","Amazon Kinesis","AWS Glue DataBrew","Amazon Neptune only"],a:[0],e:"Knowledge Bases manage chunking, embedding, storage and retrieval."},
 {q:"Which vector store is designed for very large vector sets at the lowest storage cost?",o:["Amazon S3 Vectors","ElastiCache Memcached","RDS for SQL Server","Amazon SQS"],a:[0],e:"S3 Vectors stores vectors in S3-backed vector buckets with sub-second queries."}
]);

add("stores","analytics","Amazon Quick Sight, SageMaker Unified Studio and Amazon Q",`
${learn(["Dashboards with Amazon Quick Sight (formerly QuickSight): SPICE, direct query, security","Amazon Quick Suite in one paragraph","SageMaker Unified Studio and SageMaker Lakehouse","Amazon Q and Amazon Kendra"])}
<h2>Amazon Quick Sight</h2>
<p>AWS's business intelligence (BI) service, formerly called <b>Amazon QuickSight</b>. In late 2025 it became part of <b>Amazon Quick Suite</b>, a workspace that combines BI (Quick Sight) with AI agents, research and automation features. Exam questions may still say “QuickSight”; it's the same BI service.</p>
${F.quick}
<ul>
<li><b>Data sources</b>: Athena, Redshift, S3, RDS/Aurora, OpenSearch, Snowflake, SaaS apps, files and more.</li>
<li><b>SPICE</b> (Super-fast, Parallel, In-memory Calculation Engine) imports data for fast dashboards and less load on sources; refresh on a schedule or incrementally. <b>Direct query</b> is always live but each view runs SQL.</li>
<li><b>Security</b>: row-level security (dataset rules by user or group), column-level security, integration with IAM Identity Center, private VPC connections to sources.</li>
<li><b>Natural-language</b> questions and generated summaries (formerly Amazon Q in QuickSight), ML insights such as anomaly detection and forecasting, and <b>embedded analytics</b> for your own apps.</li>
<li>To read Athena data, the Quick Sight service role needs permissions on the Athena workgroup, the S3 data and the results bucket (and Lake Formation grants where used).</li>
</ul>
<h2>Amazon SageMaker Unified Studio</h2>
<p>The <b>next generation of Amazon SageMaker</b> brings data and AI work into one place. <b>SageMaker Unified Studio</b> is a single environment where teams discover data, run SQL (Athena, Redshift), build Spark jobs (Glue, EMR), create notebooks, train models and build GenAI apps with Bedrock, organised in <b>projects</b> that hold members, permissions and resources.</p>
<ul><li><b>SageMaker Lakehouse</b> unifies access to S3 data lakes (including S3 Tables) and Redshift through Iceberg-compatible APIs, with permissions defined once.</li><li><b>SageMaker Catalog</b> (built on Amazon DataZone) is the business catalog for publishing, finding and subscribing to data (Week 8).</li></ul>
<h2>Amazon Q and Amazon Kendra</h2>
<ul><li><b>Amazon Q Developer</b> is a coding assistant: it helps write and explain SQL in the Redshift Query Editor and Unified Studio, generate Glue scripts, and troubleshoot jobs.</li><li><b>Amazon Q Business</b> answers employees' questions from company data sources.</li><li><b>Amazon Kendra</b> is an intelligent enterprise search service with connectors to many repositories; it can also act as the retriever in RAG.</li></ul>
${tip("<p>“Interactive BI dashboards for business users, serverless, per-user pricing” → <b>Quick Sight</b>.<br>“Dashboards fast and not loading the source” → <b>SPICE</b>.<br>“Each manager sees only their region in dashboards” → Quick Sight <b>row-level security</b>.<br>“One studio for SQL, Spark, ML and GenAI with shared projects” → <b>SageMaker Unified Studio</b>.<br>“Help writing SQL from natural language” → <b>Amazon Q</b>.</p>")}
`,[
 {q:"Dashboards are slow and put load on the Redshift cluster every time they open. What Quick Sight feature helps?",o:["Import the dataset into SPICE with scheduled refresh","Direct query","Embedded analytics","Row-level security"],a:[0],e:"SPICE serves dashboards from in-memory storage."},
 {q:"Regional managers must see only their own region in a shared Quick Sight dashboard. What should you configure?",o:["Row-level security rules on the dataset","A separate dashboard per manager","Column-level security","SPICE refresh"],a:[0],e:"RLS filters rows per user or group."},
 {q:"Which service provides one environment for SQL analytics, Spark, notebooks, ML and GenAI with shared projects?",o:["Amazon SageMaker Unified Studio","Amazon Athena","AWS Glue DataBrew","Amazon Kendra"],a:[0],e:"Unified Studio brings these tools together."},
 {q:"A Quick Sight dashboard on Athena fails with access denied. What is a likely cause?",o:["The Quick Sight service role lacks permission to the S3 data or results bucket","SPICE is full","The dashboard is embedded","Row-level security is off"],a:[0],e:"Quick Sight needs access to Athena, the data and the results location."}
]);

//@@EXTRA
addPractice("stores","stores-practice","Practice bank: other stores, Iceberg and GenAI","DynamoDB, relational and purpose-built databases, Iceberg, S3 Tables, vector stores and analytics",[
 {d:2,q:"A mobile game stores player state that must be read and written in single-digit milliseconds by millions of players, with no servers to manage. What should be used?",
  o:["Amazon DynamoDB","Amazon Redshift","Amazon S3 with Athena","Amazon RDS for Oracle"],a:[0],
  e:"DynamoDB is serverless key-value storage with consistent low latency at scale.",
  w:["Fits perfectly.","A warehouse for analytics, not per-player lookups.","Seconds, not milliseconds.","Needs instance management and won't scale as easily."]},
 {d:2,q:"A DynamoDB table keyed on order_id must also support queries by customer_email. The table already exists in production. What is best?",
  o:["Create a GSI with customer_email as partition key","Create an LSI on customer_email","Scan with a filter expression","Rebuild the table with a new key"],a:[0],
  e:"GSIs can be added to existing tables with any key.",
  w:["Correct.","LSIs must be created with the table and share its partition key.","Reads the whole table each time.","Disruptive and unnecessary."]},
 {d:2,q:"A DynamoDB table is throttled even though overall consumed capacity is well below the provisioned amount. Most writes use the partition key value 'GLOBAL'. What is the fix?",
  o:["Redesign the key to spread writes (for example add a random suffix, write sharding)","Increase provisioned WCUs","Add DAX","Enable TTL"],a:[0],
  e:"A single hot key value overloads one partition.",
  w:["Fixes the hot partition.","Capacity is spread across partitions; the hot one still throttles.","DAX caches reads, not writes.","Unrelated."]},
 {d:1,q:"Every change to a DynamoDB orders table must be pushed to a Lambda function that updates a search index. What should you enable?",
  o:["DynamoDB Streams with a Lambda trigger","TTL","Global tables","PITR"],a:[0],
  e:"Streams deliver item-level changes to Lambda.",
  w:["Exactly this.","Deletes expired items only.","Replicates across Regions.","For backups."]},
 {d:2,q:"Analysts need weekly analysis of a 3 TB DynamoDB table in Athena without consuming table capacity. What should you do?",
  o:["Use DynamoDB export to S3 (incremental exports) and query with Athena","Run Athena federated query Scans weekly","Increase RCUs and Scan","Copy items with a Lambda function"],a:[0],
  e:"Exports read from PITR backups, not table capacity.",
  w:["No impact on the table.","Scans consume capacity.","Costly and impacts the table.","Slow and consumes capacity."]},
 {d:2,q:"A reporting tool runs heavy queries against a production Aurora PostgreSQL database, slowing the application. What is the simplest fix?",
  o:["Add an Aurora read replica and point the reporting tool at the reader endpoint","Enable Multi-AZ on RDS","Increase the backup retention","Use DAX"],a:[0],
  e:"Aurora replicas serve read traffic from shared storage.",
  w:["Offloads reads.","Standby doesn't serve reads.","Unrelated.","DAX is for DynamoDB."]},
 {d:2,q:"Application logs must be searchable by keyword within seconds, with dashboards, and older logs kept cheaply. What should be used?",
  o:["Amazon OpenSearch Service with hot and UltraWarm/cold tiers","Amazon RDS","Amazon DynamoDB","Amazon Neptune"],a:[0],
  e:"OpenSearch handles full-text search and log analytics, with cheaper warm and cold storage.",
  w:["Built for this.","Not for full-text log search at scale.","No full-text search.","A graph database."]},
 {d:2,q:"A data lake table on S3 must support GDPR deletions of individual customers, concurrent writers and queries of past versions. Which TWO choices fit?",
  o:["Store the table in Apache Iceberg format","Use Athena or Spark MERGE/DELETE and time travel on it","Keep plain CSV files and rewrite whole folders manually","Turn on S3 versioning only","Use DynamoDB TTL"],a:[0,1],
  e:"Iceberg gives ACID writes, row-level deletes and time travel.",
  w:["Provides the guarantees.","The engines' Iceberg support performs the work.","Error-prone and not concurrent-safe.","Versions files, not table rows.","Unrelated."]},
 {d:3,q:"Queries on an Iceberg table that receives streaming updates every minute are getting slower each day. What maintenance is most likely missing?",
  o:["Compaction of small and delete files (or automatic compaction / S3 Tables)","Adding more partitions","Turning on S3 Transfer Acceleration","Increasing Athena's workgroup limit"],a:[0],
  e:"Frequent small writes create many small files and delete files; compaction rewrites them.",
  w:["Fixes the small-files problem.","Usually makes it worse.","Upload speed only.","Doesn't make queries faster."]},
 {d:2,q:"A team wants managed Iceberg tables with automatic compaction and snapshot clean-up, queryable from Athena and Redshift, with the least operational effort. What should they use?",
  o:["Amazon S3 Tables (table buckets) integrated with the Glue Data Catalog","General purpose S3 bucket with Parquet folders","DynamoDB","EMR HDFS"],a:[0],
  e:"S3 Tables manage Iceberg maintenance automatically.",
  w:["Managed Iceberg.","No table format or maintenance.","Not a lake table format.","Ephemeral and self-managed."]},
 {d:1,q:"An internal assistant must answer employee questions from 200,000 policy documents in S3, citing sources, with minimal custom code. What should you build?",
  o:["An Amazon Bedrock Knowledge Base on the S3 documents, used through RetrieveAndGenerate","Fine-tune a model on all the documents every day","Athena SQL over the PDFs","A Kendra index only, without a model"],a:[0],
  e:"Knowledge Bases provide managed RAG with citations.",
  w:["Managed RAG.","Costly, slow to update and no citations.","Athena doesn't read PDFs meaningfully.","Search without generated answers."]},
 {d:2,q:"A RAG system will store 2 billion embeddings. Queries are infrequent, sub-second latency is acceptable, and storage cost must be as low as possible. Which vector store fits best?",
  o:["Amazon S3 Vectors","MemoryDB","OpenSearch provisioned with memory-optimised nodes","ElastiCache"],a:[0],
  e:"S3 Vectors is built for large, cost-sensitive vector sets.",
  w:["Lowest cost at scale.","In-memory: expensive at this size.","Costly to keep running.","A cache, not a durable vector store."]},
 {d:2,q:"A vector index must give the highest recall with low query latency, and enough memory is available. Which index type should be chosen?",
  o:["HNSW","IVF with one probe","Flat scan of all vectors","B-tree"],a:[0],
  e:"HNSW offers high recall and fast queries at the cost of memory.",
  w:["Best recall/latency.","Low recall.","Exact but slow at scale.","Not for vectors."]},
 {d:4,q:"Documents fed into a Knowledge Base contain customer phone numbers and emails, which must never appear in answers. What should the data engineer do? (Choose the BEST answer.)",
  o:["Detect and redact PII before ingestion (for example with Comprehend or Glue sensitive data detection) and apply Bedrock Guardrails PII filters","Rely on the model to avoid them","Use a larger embedding dimension","Store vectors in a different Region"],a:[0],
  e:"Clean the source and add guardrails as a second line of defence.",
  w:["Defence in depth.","Not reliable.","Unrelated.","Unrelated."]},
 {d:3,q:"Business users complain that Quick Sight dashboards on Athena are slow and Athena costs are rising because every view runs a query. Data changes daily. What should you do?",
  o:["Import the datasets into SPICE with a daily scheduled refresh","Switch to direct query","Add more Athena workgroups","Turn off row-level security"],a:[0],
  e:"SPICE serves dashboards from memory and queries Athena once per refresh.",
  w:["Faster and cheaper.","The current problem.","No effect on cost.","Security, not speed."]}
]);

addInterview("stores","stores-interview","Interview questions: other stores, Iceberg and GenAI","DynamoDB, choosing databases, Iceberg and S3 Tables, vector search and BI",[
 {l:"b",q:"How do you design a DynamoDB table?",a:"<p>Start from the access patterns, not entities: list every query the app needs, then choose a partition key with high cardinality and even access, and a sort key that supports the range queries. Add GSIs for other access patterns, use composite sort keys (e.g. STATUS#DATE) when useful, and sometimes store several entity types in one table (single-table design). Avoid Scans, keep items small, and use TTL for data that expires.</p>",f:"Access-pattern-first design and avoiding hot keys."},
 {l:"i",q:"GSI versus LSI?",a:"<p>A GSI has its own partition and sort key, can be created any time, is eventually consistent and has its own throughput. An LSI keeps the table's partition key with a different sort key, must be created with the table, supports strongly consistent reads, shares the table's capacity and limits each partition key's item collection to 10 GB. In practice I use GSIs almost always.</p>",f:"Creation time, consistency and the 10 GB limit."},
 {l:"i",q:"How do you get DynamoDB data into the data lake?",a:"<p>For periodic analytics: DynamoDB export to S3 (full or incremental, from PITR), which doesn't consume table capacity, then a Glue job converts the DynamoDB JSON into Iceberg or Parquet. For near-real-time: DynamoDB Streams or Kinesis Data Streams for DynamoDB into Firehose or a Flink/Lambda consumer, or zero-ETL to Redshift. I avoid Scans of production tables.</p>",f:"Not impacting the production table."},
 {l:"b",q:"When would you choose Aurora over DynamoDB?",a:"<p>Aurora when the data is relational: joins, complex queries, transactions across many tables, SQL-based tools, or an existing MySQL/PostgreSQL app. DynamoDB for key-value access at very high, unpredictable scale with consistent millisecond latency and no servers, where access patterns are known in advance.</p>",f:"Access patterns and query flexibility as the deciding factors."},
 {l:"i",q:"What problems does Apache Iceberg solve?",a:"<p>Plain Parquet folders lack transactions, row-level changes, safe schema changes and consistent reads. Iceberg adds a metadata layer of snapshots, manifests and column stats, giving ACID commits, MERGE/UPDATE/DELETE, schema evolution by column ID, hidden partitioning and partition evolution, time travel and rollback, and file-level pruning from statistics, while staying open and usable by Athena, Spark, Redshift and others.</p>",f:"Concrete problems and how the metadata solves them."},
 {l:"i",q:"Copy-on-write versus merge-on-read in Iceberg?",a:"<p>CoW rewrites affected data files on every update: slower writes, fastest reads, good for read-heavy tables with batch changes. MoR writes delete files and new data files: fast writes, reads pay to merge until compaction, good for frequent CDC or streaming upserts. With MoR, scheduled or automatic compaction is essential.</p>",f:"Link to workload type and compaction."},
 {l:"s",q:"How do you maintain Iceberg tables in production?",a:"<p>Regular compaction (bin-pack, sometimes sort or z-order on common filters), snapshot expiry with a retention matching time-travel and audit needs, orphan-file removal, and manifest rewriting for tables with many commits. On AWS I prefer automatic compaction in the Glue Data Catalog or S3 Tables, which handle this for me, and monitor file counts and average file size.</p>",f:"All maintenance tasks and the managed options."},
 {l:"i",q:"Explain RAG and the data engineer's role in it.",a:"<p>RAG retrieves relevant passages from your own data and adds them to the prompt so the model answers from current, private knowledge with citations instead of guessing. The data engineer builds the ingestion: extracting and cleaning text, removing PII, adding metadata, choosing chunking, generating embeddings, loading the vector store, keeping it in sync as documents change, and securing access with metadata filters. On AWS, Bedrock Knowledge Bases manage much of this.</p>",f:"Freshness, quality and security of the data behind the model."},
 {l:"i",q:"HNSW versus IVF?",a:"<p>Both are approximate nearest-neighbour indexes. HNSW builds a multi-layer proximity graph: very good recall and latency, but more memory and slower inserts/builds. IVF clusters vectors and searches only the nearest clusters: lower memory and faster builds, with recall controlled by the number of probes. I choose HNSW when memory allows and quality matters most, IVF (often with quantisation) for very large, cost-sensitive indexes.</p>",f:"Trade-offs and tuning knobs."},
 {l:"b",q:"SPICE or direct query in Quick Sight?",a:"<p>SPICE for speed, many concurrent viewers and protecting the source, refreshed on a schedule or incrementally; it has capacity costs. Direct query when data must be live up to the second or is too large for SPICE, accepting query cost and latency on the source.</p>",f:"Freshness versus speed and source load."}
]);
