/* ===================== WEEK 6: AMAZON REDSHIFT ===================== */
F.rsarch=svgf("How a Redshift cluster answers a query","0 0 760 350",
  bx(20,30,150,60,"SQL client","JDBC/ODBC, Query|Editor v2, Data API",{s:1})+
  bx(250,24,260,66,"Leader node","parse · plan · compile|send work, combine results",{s:1,c:"a"})+
  ar([[170,60],[248,60]],{s:1,c:"a",both:true})+pk([[170,60],[250,60]],{only:"1",c:"a"})+
  [0,1].map(n=>zn(200+n*190,124,170,130,"Compute node "+(n+1),"",{s:2,c:"t"})+
    [0,1].map(k=>bx(214+n*190+k*76,168,66,72,"","",{s:2,r:6})+tx(247+n*190+k*76,188,"Slice",{c:"h",s:2})+
     `<g data-s="3">${[0,1,2].map(r=>`<rect x="${224+n*190+k*76}" y="${198+r*11}" width="46" height="7" rx="2" class="bx bx-o"/>`).join("")}</g>`).join("")).join("")+
  ar([[340,90],[285,122]],{s:2,c:"t"})+ar([[420,90],[475,122]],{s:2,c:"t"})+
  zn(150,282,460,56,"Redshift Managed Storage (RA3, Serverless)","data kept in S3-backed storage, hot blocks cached on node SSDs",{s:4,c:"g"})+
  ar([[285,254],[285,280]],{s:4,both:true})+ar([[475,254],[475,280]],{s:4,both:true})+
  bx(620,130,120,70,"Columnar","blocks + zone|maps (min/max)",{s:3,c:"o"}),
 ["A client sends SQL to the <b>leader node</b>, which parses it, builds a plan and compiles code for the compute nodes.",
  "Each <b>compute node</b> is divided into <b>slices</b>; every slice holds part of each table and works on its part in parallel (MPP: massively parallel processing).",
  "Data is stored <b>by column</b> in compressed 1 MB blocks. <b>Zone maps</b> keep each block's min and max, so blocks that can't match the filter are skipped.",
  "On RA3 nodes and Redshift Serverless, data lives in <b>Redshift Managed Storage</b>, so compute and storage scale separately. The leader combines results and returns them."]);

F.rsdist=svgf("Distribution styles: where rows go","0 0 760 330",
  tx(20,34,"KEY (customer_id): same key → same slice",{a:"start",c:"h",s:1})+
  [0,1,2,3].map(i=>bx(20+i*184,46,170,70,"Slice "+(i+1),["cust 7, 7, 3","cust 2, 2","cust 9, 9, 9","cust 4"][i],{s:1,mono:true})).join("")+
  tx(20,148,"EVEN: round robin, equal counts",{a:"start",c:"h",s:2})+
  [0,1,2,3].map(i=>bx(20+i*184,160,170,56,"Slice "+(i+1),"rows "+[i+1,i+5,i+9].join(", "),{s:2,mono:true})).join("")+
  tx(20,248,"ALL: full copy on every node",{a:"start",c:"h",s:3})+
  [0,1].map(i=>bx(20+i*368,260,354,56,"Node "+(i+1),"whole dim_country table (250 rows)",{s:3,c:"o"})).join(""),
 ["<b>KEY</b>: rows with the same value of the distribution key land on the same slice. Joining two tables on that key needs no data movement. A skewed key (one huge customer) overloads one slice.",
  "<b>EVEN</b>: rows are dealt out in turn. Perfect balance, but joins must move data between nodes. Good for tables that aren't joined.",
  "<b>ALL</b>: every node gets a full copy. Ideal for small, slowly changing dimension tables joined often. Loads and storage cost more. <b>AUTO</b> (the default) lets Redshift choose and change the style as the table grows."]);

F.rscopy=svgf("COPY loads files in parallel","0 0 760 300",
  zn(20,20,230,260,"s3://lake/orders/2026-12-08/","",{s:1,c:"g"})+
  [0,1,2,3,4,5,6,7].map(i=>bx(36+(i%2)*104,62+Math.floor(i/2)*52,92,40,"","part-0"+i+".gz",{s:1,mono:true,r:6})).join("")+
  bx(290,110,170,80,"COPY","FROM 's3://…'|IAM_ROLE …|FORMAT PARQUET",{s:2,c:"a",mono:false})+
  ar([[250,150],[288,150]],{s:2,c:"a"})+
  zn(500,20,240,260,"Cluster: 2 nodes × 4 slices","",{s:3,c:"t"})+
  [0,1,2,3,4,5,6,7].map(i=>bx(516+(i%4)*54,70+Math.floor(i/4)*90,46,72,"","S"+(i+1),{s:3,r:6})).join("")+
  [0,1,2,3,4,5,6,7].map(i=>pk([[460,150],[539+(i%4)*54,106+Math.floor(i/4)*90]],{only:"3",c:"t",begin:i*.25})).join("")+
  tx(620,258,"8 files → 8 slices at once",{c:"lbl",tc:"t",s:3}),
 ["Split the data into several compressed files, ideally a <b>multiple of the number of slices</b>, each about 1 MB to 1 GB after compression.",
  "One <b>COPY</b> command points at the prefix (or a manifest listing exact files) and uses an IAM role to read S3.",
  "Every slice loads files at the same time. That's why COPY is far faster than INSERT statements, and why one huge file loads slowly."]);

F.rsbeyond=svgf("Querying beyond local tables","0 0 760 330",
  zn(250,110,260,110,"Redshift","cluster or Serverless",{s:1,c:"a"})+bx(270,154,220,50,"","SELECT … JOIN …",{s:1,mono:true,r:6})+
  bx(20,20,200,70,"Spectrum","S3 data via Glue|Data Catalog tables",{s:1,c:"g"})+ar([[220,70],[300,108]],{s:1,c:"g"})+pk([[220,70],[300,110]],{only:"1"})+
  bx(20,240,200,70,"Federated query","live RDS / Aurora|PostgreSQL, MySQL",{s:2,c:"t"})+ar([[220,270],[300,222]],{s:2,c:"t"})+pk([[220,270],[300,220]],{only:"2",c:"t"})+
  bx(540,20,200,70,"Data sharing","consumer reads producer's|live data, no copy",{s:3,c:"o"})+ar([[470,108],[538,72]],{s:3,c:"o",both:true})+
  bx(540,240,200,70,"Zero-ETL","Aurora, RDS, DynamoDB|replicated continuously",{s:4,c:"b"})+ar([[538,270],[470,222]],{s:4,c:"b"})+pk([[540,270],[470,220]],{only:"4",c:"b"}),
 ["<b>Redshift Spectrum</b> queries files in S3 through external tables in the Glue Data Catalog, and joins them with local tables. You pay per TB scanned.",
  "<b>Federated query</b> reads live rows from RDS or Aurora (PostgreSQL and MySQL) without copying them first.",
  "<b>Data sharing</b> lets other Redshift warehouses (other teams, accounts or Regions) query your live data with their own compute, with no copies and no ETL.",
  "<b>Zero-ETL integrations</b> replicate operational databases such as Aurora, RDS for MySQL and DynamoDB into Redshift continuously, with nothing to build."]);

F.rsperf=svgf("Where a query's time goes, and the fix for each","0 0 760 320",
  [["Many users at once, queries wait","Automatic WLM, query priorities, concurrency scaling","a"],
   ["Short dashboard queries stuck behind long ones","Short query acceleration (SQA)","t"],
   ["The same expensive aggregation repeated","Materialized view (auto refresh) or result cache","o"],
   ["Huge scans of rarely needed rows","Sort key on the filter column (zone maps skip blocks)","g"],
   ["Joins shuffle data between nodes","Distribution key on the join column, ALL for small dims","b"],
   ["A runaway query eats the cluster","Query monitoring rules: log, hop or abort","w"]].map(([p,f,c],i)=>
    bx(20,14+i*50,300,42,"",p,{s:i+1,r:6})+ar([[320,35+i*50],[368,35+i*50]],{s:i+1,c})+bx(370,14+i*50,370,42,"",f,{s:i+1,c,r:6})).join(""),
 ["Too many concurrent queries → <b>automatic WLM</b> manages memory and concurrency; <b>concurrency scaling</b> adds temporary clusters for bursts.",
  "Short queries waiting → <b>SQA</b> runs them in a fast lane.",
  "Repeated heavy aggregations → <b>materialized views</b> store the result; unchanged queries hit the <b>result cache</b>.",
  "Scanning too much → a <b>sort key</b> on the commonly filtered column lets zone maps skip blocks.",
  "Data movement in joins → <b>distribution key</b> on the join column; ALL style for small dimensions.",
  "Runaway queries → <b>query monitoring rules</b> log, move or stop them."]);

add("rs","rs-arch","Redshift architecture",`
${learn(["What a data warehouse is and when to use Redshift","Leader node, compute nodes and slices","Columnar storage, compression and zone maps","RA3 nodes, managed storage and Redshift Serverless","Snapshots, Multi-AZ and pausing"])}
<p><b>Amazon Redshift</b> is AWS's cloud <b>data warehouse</b>: a database built for analytics (OLAP), answering big aggregation and join queries over billions of rows in seconds using standard SQL. It is not meant for many small transactional writes (OLTP) like an orders application.</p>
${F.rsarch}
<h2>Why it's fast</h2>
<ul>
<li><b>MPP</b>: the work is split across all slices of all nodes and done in parallel.</li>
<li><b>Columnar storage</b>: a query reading 3 of 80 columns reads only those 3.</li>
<li><b>Compression</b> (column encodings such as AZ64 and ZSTD, chosen automatically with ENCODE AUTO) shrinks data so less is read from disk.</li>
<li><b>Zone maps</b>: min and max values per 1 MB block let Redshift skip blocks, especially effective with a sort key.</li>
<li><b>Result caching</b> returns repeated identical queries instantly.</li>
</ul>
<h2>Deployment options</h2>
${table(["Option","What you manage","Billing","Choose when"],[
 ["Provisioned, RA3 nodes","Node type and count; storage scales separately in Redshift Managed Storage","Per node-hour (Reserved Instances available) + storage","Steady, predictable workloads; you want control and the lowest steady-state cost"],
 ["Redshift Serverless","Nothing to size; set a base capacity in RPUs (Redshift Processing Units) and optional max limits","Per RPU-hour while queries run + storage","Variable or unpredictable use, new projects, dev/test"],
 ["DC2 (older dense compute)","Storage fixed to local SSD","Per node-hour","Legacy; RA3 is recommended"]])}
<p>In Serverless, a <b>namespace</b> holds the data (databases, users, schemas) and a <b>workgroup</b> holds the compute settings (RPUs, network, limits).</p>
<h2>Resilience and cost controls</h2>
<ul><li><b>Automated snapshots</b> (retention 1–35 days) and <b>manual snapshots</b> (kept until deleted) stored in S3; copy snapshots to another Region for disaster recovery.</li><li><b>Multi-AZ</b> deployments (RA3) run in two Availability Zones for high availability.</li><li>Provisioned clusters can be <b>paused</b> and resumed, paying only for storage while paused.</li><li><b>Elastic resize</b> changes node count in minutes.</li></ul>
${tip("<p>“Complex analytical SQL over TBs, joins, BI dashboards” → <b>Redshift</b>.<br>“Unpredictable usage, no capacity management” → <b>Redshift Serverless</b>.<br>“Scale storage independently of compute” → <b>RA3</b> (managed storage).<br>“Thousands of small updates per second from an app” → not Redshift: <b>DynamoDB</b> or <b>Aurora</b>.</p>")}
`,[
 {q:"Which Redshift component parses queries and builds the plan?",o:["The leader node","A compute slice","Redshift Spectrum","The Data API"],a:[0],e:"The leader node plans and coordinates; compute nodes execute."},
 {q:"Why does a query reading 3 of 80 columns run fast in Redshift?",o:["Columnar storage reads only the needed columns","Rows are stored in JSON","Redshift caches everything in memory","Indexes on every column"],a:[0],e:"Columnar storage avoids reading unused columns."},
 {q:"A team's warehouse usage is sporadic and unpredictable. They don't want to size clusters. What should they use?",o:["Redshift Serverless","A 10-node DC2 cluster","Reserved Instances","Amazon RDS"],a:[0],e:"Serverless scales automatically and bills per RPU-hour of use."},
 {q:"Which node type lets you scale compute and storage independently?",o:["RA3 with Redshift Managed Storage","DC2","Any node type","None"],a:[0],e:"RA3 keeps data in managed storage separate from compute."}
]);

add("rs","rs-design","Distribution and sort keys",`
${learn(["The four distribution styles and when to use each","Data skew and how to spot it","Compound and interleaved sort keys, and AUTO","Table design for a star schema","VACUUM and ANALYZE"])}
<p>Redshift table design decides two things: <b>which slice</b> each row lives on (distribution) and <b>in what order</b> rows are stored (sort key). Good choices avoid data moving between nodes and let Redshift skip blocks.</p>
${F.rsdist}
<h2>Distribution styles</h2>
${table(["Style","How rows are placed","Best for"],[
 ["AUTO (default)","Redshift picks ALL for small tables, then switches to EVEN or KEY as they grow","Most tables, unless you know better"],
 ["KEY","Hash of one column","Large fact tables joined to another large table on that column (e.g. orders and order_items on order_id)"],
 ["EVEN","Round robin","Large tables that aren't joined, or with no good key"],
 ["ALL","A full copy on every node","Small, rarely updated dimension tables (countries, products)"]])}
<p><b>Skew</b> happens when one key value is far more common than others, so one slice holds much more data and the whole query waits for it. Check <code>SVV_TABLE_INFO</code> (columns <code>skew_rows</code>) and choose a high-cardinality, evenly distributed key.</p>
<h2>Sort keys</h2>
${table(["Type","How it works","Best for"],[
 ["AUTO (default)","Redshift chooses and adjusts the sort key based on query patterns","Most tables"],
 ["Compound","Sorted by the first column, then the second, and so on. Works best when filters use the leading column(s)","Most explicit cases, e.g. (event_date, customer_id) with date filters"],
 ["Interleaved","Gives equal weight to each column, so filters on any one column benefit","Rare: several unrelated filter columns; slow to maintain, needs VACUUM REINDEX"]])}
${key("<p>Choose the column most often used in <b>WHERE range filters</b> (usually a date or timestamp) as the leading sort key. Choose the most common <b>large join column</b> as the distribution key. Primary and foreign keys in Redshift are <b>informational only</b>: they help the planner but are not enforced, so your pipeline must prevent duplicates.</p>")}
<pre><code>CREATE TABLE sales.fact_orders (
  order_id     BIGINT,
  customer_id  BIGINT,
  order_date   DATE,
  amount       DECIMAL(12,2)
)
DISTSTYLE KEY DISTKEY (customer_id)
COMPOUND SORTKEY (order_date);

CREATE TABLE sales.dim_country (country_code CHAR(2), name VARCHAR(64))
DISTSTYLE ALL;</code></pre>
<h2>Maintenance</h2>
<ul><li><b>VACUUM</b> reclaims space from deleted rows and re-sorts data. Redshift runs <b>automatic vacuum delete and sort</b> in the background; run it yourself after big deletes or loads if needed.</li><li><b>ANALYZE</b> updates statistics the planner uses; also automatic, and COPY can update statistics as it loads.</li><li>Use the smallest suitable data types (VARCHAR length matters for memory in queries).</li></ul>
${tip("<p>“Two large tables joined constantly on customer_id” → <b>DISTKEY(customer_id)</b> on both.<br>“Small dimension joined to everything” → <b>DISTSTYLE ALL</b>.<br>“Queries filter on a date range” → <b>sort key on the date</b>.<br>“One slice much fuller than others” → <b>skew</b>: change the distribution key.<br>“Not sure” → <b>AUTO</b>.</p>")}
`,[
 {q:"Two large tables are always joined on order_id. Which distribution style minimises data movement?",o:["KEY on order_id for both tables","EVEN for both","ALL for both","AUTO for one, EVEN for the other"],a:[0],e:"Matching rows land on the same slice, so joins are local."},
 {q:"Which distribution style suits a 300-row country table joined to many fact tables?",o:["ALL","KEY","EVEN","Interleaved"],a:[0],e:"Small dimensions are copied to every node to make joins local."},
 {q:"Most queries filter on order_date ranges. What should the leading sort key be?",o:["order_date","order_id","amount","A random column"],a:[0],e:"Sorting by the filter column lets zone maps skip blocks."},
 {q:"In Redshift, a PRIMARY KEY constraint…",o:["is informational and not enforced","prevents duplicate rows","creates an index","is required on every table"],a:[0],e:"Redshift does not enforce uniqueness; the pipeline must."}
]);

add("rs","rs-load","COPY, UNLOAD, streaming and zero-ETL",`
${learn(["Loading data fast with COPY, and the file rules that make it fast","Auto-copy from S3","Upserts with a staging table and MERGE","UNLOAD to S3","Streaming ingestion and zero-ETL integrations","The Data API"])}
${F.rscopy}
<h2>COPY</h2>
<pre><code>COPY sales.stage_orders
FROM 's3://lake/clean/orders/dt=2026-12-08/'
IAM_ROLE 'arn:aws:iam::111122223333:role/RedshiftLoadRole'
FORMAT AS PARQUET;</code></pre>
<ul>
<li>Reads CSV, JSON (with 'auto' or a JSONPaths file), Avro, Parquet and ORC, compressed with GZIP, BZIP2, ZSTD or others. Also loads from DynamoDB, EMR and remote hosts over SSH.</li>
<li>Split input into multiple files, a multiple of the slice count, each 1 MB–1 GB compressed. One giant file loads on one slice.</li>
<li>A <b>manifest</b> file lists exact files to load, so nothing is skipped or loaded twice.</li>
<li>Load errors are recorded in <code>SYS_LOAD_ERROR_DETAIL</code> (and the older <code>STL_LOAD_ERRORS</code>); <code>MAXERROR</code> lets a load continue past a few bad rows.</li>
<li><b>Auto-copy</b> (<code>COPY … JOB CREATE … AUTO ON</code>) watches an S3 prefix and loads new files automatically.</li>
</ul>
${trap("<p>Single-row <code>INSERT</code> statements are very slow in Redshift. Bulk-load with COPY, or use <code>INSERT INTO … SELECT</code> between tables.</p>")}
<h2>Upserts (update existing rows, insert new ones)</h2>
<pre><code>BEGIN;
COPY sales.stage_orders FROM 's3://…' IAM_ROLE '…' FORMAT AS PARQUET;
MERGE INTO sales.fact_orders USING sales.stage_orders s
  ON fact_orders.order_id = s.order_id
WHEN MATCHED THEN UPDATE SET amount = s.amount, order_date = s.order_date
WHEN NOT MATCHED THEN INSERT VALUES (s.order_id, s.customer_id, s.order_date, s.amount);
TRUNCATE sales.stage_orders;
END;</code></pre>
<p>The older pattern (DELETE matching rows from the target, then INSERT from staging, in one transaction) works too.</p>
<h2>UNLOAD</h2>
<pre><code>UNLOAD ('SELECT * FROM sales.fact_orders WHERE order_date &lt; ''2025-01-01''')
TO 's3://lake/archive/orders/'
IAM_ROLE '…' FORMAT AS PARQUET PARTITION BY (order_date);</code></pre>
<p>UNLOAD writes query results to S3 in parallel (Parquet, CSV or JSON), optionally partitioned and encrypted with KMS. Use it to archive cold data or share results with the data lake.</p>
<h2>Streaming ingestion</h2>
<p>Redshift can read <b>Kinesis Data Streams</b> and <b>MSK/Kafka</b> topics directly into a <b>materialized view</b>, with seconds of latency and no Firehose or S3 staging:</p>
<pre><code>CREATE EXTERNAL SCHEMA kds FROM KINESIS IAM_ROLE '…';
CREATE MATERIALIZED VIEW clicks_mv AUTO REFRESH YES AS
  SELECT approximate_arrival_timestamp, JSON_PARSE(kinesis_data) AS payload
  FROM kds."click-stream";</code></pre>
<h2>Zero-ETL integrations</h2>
<p><b>Zero-ETL</b> continuously replicates data from <b>Aurora MySQL and PostgreSQL</b>, <b>RDS for MySQL</b> (and other RDS engines), <b>DynamoDB</b>, and some SaaS applications into Redshift within seconds, with no pipeline to build or run.</p>
<h2>The Data API</h2>
<p>The <b>Redshift Data API</b> runs SQL over HTTPS with IAM authentication: no drivers, no connection management, asynchronous results. It's the easy way for Lambda, Step Functions and EventBridge to run Redshift SQL.</p>
${tip("<p>“Load data into Redshift fastest” → <b>COPY</b> from many compressed files (Parquet).<br>“Exactly these files, no duplicates” → <b>manifest</b>.<br>“Update existing rows and insert new ones” → <b>staging table + MERGE</b>.<br>“Real-time Kinesis data in Redshift with the least effort” → <b>streaming ingestion</b>.<br>“Aurora data in Redshift without ETL” → <b>zero-ETL</b>.<br>“Run SQL from Lambda without managing connections” → <b>Data API</b>.</p>")}
`,[
 {q:"What is the fastest way to load 200 GB from S3 into Redshift?",o:["COPY from many compressed files, a multiple of the slice count","INSERT statements in a loop","One 200 GB CSV file with COPY","The Data API row by row"],a:[0],e:"Parallel COPY across slices is fastest."},
 {q:"Daily changes must update existing rows and add new ones in a fact table. What is the standard pattern?",o:["COPY into a staging table, then MERGE into the target","COPY directly into the target","TRUNCATE and reload the whole fact table every hour","UNLOAD and reload"],a:[0],e:"Staging + MERGE (or delete+insert) performs the upsert."},
 {q:"Which feature replicates Aurora MySQL data into Redshift continuously with no pipeline to build?",o:["Zero-ETL integration","Redshift Spectrum","UNLOAD","A Glue crawler"],a:[0],e:"Zero-ETL integrations are managed replication into Redshift."},
 {q:"A Lambda function must run Redshift SQL without managing drivers or connections. What should it use?",o:["The Redshift Data API","JDBC with a connection pool in /tmp","Redshift Spectrum","Federated query"],a:[0],e:"The Data API runs SQL over HTTPS asynchronously with IAM."}
]);

add("rs","rs-query","Spectrum, federated query and data sharing",`
${learn(["Querying S3 data from Redshift with Spectrum","Live queries on operational databases with federated query","Sharing live data between warehouses and accounts","Semi-structured data with SUPER and PartiQL","Redshift ML in one paragraph"])}
${F.rsbeyond}
<h2>Redshift Spectrum</h2>
<p>Spectrum queries data in S3 <b>without loading it</b>. You create an <b>external schema</b> that points to a database in the Glue Data Catalog; its tables become queryable and joinable with local tables.</p>
<pre><code>CREATE EXTERNAL SCHEMA lake
FROM DATA CATALOG DATABASE 'sales_db'
IAM_ROLE 'arn:aws:iam::111122223333:role/SpectrumRole';

SELECT c.segment, SUM(e.amount)
FROM lake.events e JOIN sales.dim_customer c ON e.customer_id = c.customer_id
WHERE e.dt = '2026-12-08' GROUP BY 1;</code></pre>
<ul><li>Priced per TB scanned (about 5 USD), so use Parquet, partitions and column pruning, exactly as with Athena.</li><li>A common pattern: keep <b>hot, recent</b> data in Redshift and <b>older, colder</b> data in S3, querying both with Spectrum.</li><li>Lake Formation permissions apply to Spectrum tables.</li></ul>
<h2>Federated query</h2>
<p>Query <b>live data</b> in Amazon RDS and Aurora (PostgreSQL and MySQL) directly from Redshift, for example to join today's operational orders with historical data. Credentials come from Secrets Manager. Good for occasional queries and simple ELT; heavy repeated queries are better served by zero-ETL or loading the data.</p>
<h2>Data sharing</h2>
<ul>
<li>A <b>producer</b> warehouse creates a <b>datashare</b> with chosen schemas, tables or views; <b>consumer</b> warehouses query the live data with their own compute. No copies, always up to date.</li>
<li>Works within an account, across accounts and across Regions, on RA3 and Serverless. Shares can also be governed through Lake Formation or published on AWS Data Exchange.</li>
<li>Typical use: separate ETL and BI workloads (a hub-and-spoke or data mesh layout) so dashboards never slow down loading.</li>
</ul>
<h2>Semi-structured data</h2>
<p>The <b>SUPER</b> data type stores JSON-like values (objects and arrays). Load with <code>JSON_PARSE</code> or COPY, then query with <b>PartiQL</b> dot and bracket notation: <code>SELECT payload.device.id, payload.readings[0] FROM clicks_mv;</code>. Turn on <code>enable_case_sensitive_identifier</code> if JSON keys use mixed case.</p>
<h2>Redshift ML</h2>
<p><code>CREATE MODEL</code> trains a machine learning model with SageMaker Autopilot from a SQL query, then exposes it as a SQL function for predictions inside Redshift.</p>
${tip("<p>“Query S3 data from Redshift without loading it” → <b>Spectrum</b>.<br>“Join live Aurora PostgreSQL data in Redshift queries” → <b>federated query</b>.<br>“Another team/account needs read access to live warehouse data without copies” → <b>data sharing</b>.<br>“Isolate BI queries from ETL load” → separate consumer warehouse via <b>data sharing</b>.<br>“Store and query nested JSON in Redshift” → <b>SUPER</b> + PartiQL.</p>")}
`,[
 {q:"How can Redshift query Parquet files in S3 without loading them?",o:["Redshift Spectrum with an external schema from the Glue Data Catalog","UNLOAD","Federated query","Concurrency scaling"],a:[0],e:"Spectrum reads S3 through external tables."},
 {q:"A finance team's Redshift Serverless workgroup needs read access to live sales tables in another account's warehouse without copying data. What should you use?",o:["Redshift data sharing","Nightly UNLOAD and COPY","Federated query","Snapshots"],a:[0],e:"Datashares give live, read-only access across accounts."},
 {q:"Which feature joins live Aurora PostgreSQL rows with Redshift tables in one query?",o:["Federated query","Spectrum","Streaming ingestion","Redshift ML"],a:[0],e:"Federated query reads RDS/Aurora PostgreSQL and MySQL directly."},
 {q:"Which Redshift data type holds nested JSON for PartiQL queries?",o:["SUPER","VARCHAR(MAX) only","BLOB","GEOMETRY"],a:[0],e:"SUPER stores semi-structured data queried with PartiQL."}
]);

add("rs","rs-perf","Redshift performance and security",`
${learn(["Workload management, query priorities and query monitoring rules","Concurrency scaling and short query acceleration","Materialized views and result caching","Finding slow queries with EXPLAIN and system views","Security: network, encryption, access control, row-level security, masking, auditing"])}
${F.rsperf}
<h2>Workload management (WLM)</h2>
<ul>
<li><b>Automatic WLM</b> (recommended) decides concurrency and memory for each query. You create <b>queues</b> for user groups or query groups and set <b>priorities</b> (highest to lowest).</li>
<li><b>Query monitoring rules</b> (QMR) act when a query breaks a limit (run time, rows scanned, CPU…): <b>log</b> it, <b>hop</b> it to another queue, or <b>abort</b> it.</li>
<li><b>Short query acceleration</b> (SQA) predicts short queries and runs them in a dedicated fast lane.</li>
<li><b>Concurrency scaling</b> adds temporary cluster capacity when queues build up; each cluster earns about one hour of free concurrency scaling credit per day. Serverless scales automatically.</li>
</ul>
<h2>Making queries faster</h2>
<ul>
<li><b>Materialized views</b> store the result of a query; with <code>AUTO REFRESH YES</code> Redshift keeps them current (incrementally where possible), and automatic query rewriting can use them even when queries name the base tables. <b>Automated materialized views</b> are created by Redshift from your workload.</li>
<li><b>Result cache</b>: identical repeated queries on unchanged data return immediately.</li>
<li><b>EXPLAIN</b> shows the plan. Watch for <code>DS_BCAST_INNER</code> or <code>DS_DIST_BOTH</code> (data moved across nodes: revisit distribution keys) and nested loop joins (missing join condition).</li>
<li>System views such as <code>SYS_QUERY_HISTORY</code>, <code>SYS_QUERY_DETAIL</code> and <code>SVV_TABLE_INFO</code>, plus <b>Redshift Advisor</b> recommendations, point to slow queries, skew, missing statistics and unsorted tables.</li>
</ul>
<h2>Security</h2>
${table(["Layer","Options"],[
 ["Network","Private subnets, security groups, VPC endpoints; <b>enhanced VPC routing</b> forces COPY and UNLOAD traffic through your VPC (so VPC endpoints, flow logs and policies apply)"],
 ["Encryption","At rest with KMS (now on by default), in transit with SSL/TLS"],
 ["Authentication","Database users, IAM-based temporary credentials, federation through IAM Identity Center or an identity provider"],
 ["Authorisation","GRANT on schemas, tables and <b>columns</b>; <b>role-based access control</b> (CREATE ROLE)"],
 ["Row-level security (RLS)","Policies attached to tables filter rows per user or role, e.g. each region's managers see only their region"],
 ["Dynamic data masking (DDM)","Policies show masked values (e.g. XXXX-1234) depending on who queries"],
 ["Auditing","Audit logging (connections, users, queries) to S3 or CloudWatch; API calls in CloudTrail"]])}
<pre><code>CREATE RLS POLICY region_only
WITH (region VARCHAR(20))
USING (region IN (SELECT region FROM sales.user_regions WHERE user_name = current_user));
GRANT SELECT ON sales.user_regions TO RLS POLICY region_only;
ATTACH RLS POLICY region_only ON sales.fact_orders TO ROLE regional_manager;
ALTER TABLE sales.fact_orders ROW LEVEL SECURITY ON;</code></pre>
${tip("<p>“Dashboard queries slow at 9 AM when everyone logs in” → <b>concurrency scaling</b> (and WLM priorities).<br>“Abort queries running over 30 minutes” → <b>query monitoring rule</b>.<br>“Speed up a repeated heavy aggregation” → <b>materialized view</b>.<br>“Each user sees only their region's rows” → <b>RLS</b>.<br>“Show only the last 4 digits of card numbers to analysts” → <b>dynamic data masking</b>.<br>“COPY traffic must not leave the VPC” → <b>enhanced VPC routing</b>.</p>")}
`,[
 {q:"Queries queue every morning when hundreds of analysts log in. What helps without resizing the cluster?",o:["Concurrency scaling","A larger sort key","UNLOAD","Interleaved sort keys"],a:[0],e:"Concurrency scaling adds temporary capacity for bursts."},
 {q:"How can you automatically stop queries that run longer than 30 minutes?",o:["A query monitoring rule with the abort action","A VACUUM","A materialized view","Enhanced VPC routing"],a:[0],e:"QMR can log, hop or abort queries breaking limits."},
 {q:"Sales managers must see only rows for their own region in a shared table. What should you use?",o:["Row-level security policies","Column-level GRANTs","A separate cluster per region","Dynamic data masking"],a:[0],e:"RLS filters rows based on the user or role."},
 {q:"The query plan shows DS_BCAST_INNER on a big join. What does it suggest?",o:["Data is being broadcast between nodes; review distribution keys","The result cache is working","The table is encrypted","The query uses Spectrum"],a:[0],e:"Broadcast steps mean expensive data movement for the join."}
]);

//@@EXTRA
addPractice("rs","rs-practice","Practice bank: Amazon Redshift","Redshift architecture, table design, loading, querying beyond the warehouse, performance and security",[
 {d:2,q:"A 2 TB fact table and a 1.5 TB line-items table are joined on order_id in most queries, which are slow. The query plan shows DS_DIST_BOTH. What should you do?",
  o:["Set DISTKEY(order_id) on both tables","Set DISTSTYLE ALL on both tables","Use an interleaved sort key","Add concurrency scaling"],a:[0],
  e:"Co-locating rows with the same order_id makes the join local.",
  w:["Removes data redistribution.","Copying multi-TB tables to every node is wasteful.","Sorting doesn't fix redistribution.","Adds clusters; the join is still slow."]},
 {d:2,q:"Most queries filter a 5-year events table on event_date ranges. Which design change helps most?",
  o:["Compound sort key with event_date as the leading column","DISTSTYLE ALL","Interleaved sort key on 6 columns","Store event_date as VARCHAR"],a:[0],
  e:"Zone maps skip blocks outside the date range.",
  w:["Block skipping on the filter column.","Huge copies, no scan reduction.","Expensive maintenance, not needed for one filter column.","Worse types, no benefit."]},
 {d:1,q:"Engineers load a single 80 GB gzip CSV with COPY and it takes hours. The cluster has 16 slices. What should they change?",
  o:["Split the input into 16 (or 32…) compressed files of similar size","Use INSERT statements","Increase MAXERROR","Use an interleaved sort key"],a:[0],
  e:"COPY loads files in parallel, one per slice; a single gzip file can't be split.",
  w:["Uses all slices.","Far slower.","Only tolerates errors.","Unrelated to loading speed."]},
 {d:1,q:"Daily CDC files contain inserts and updates for customers. The Redshift table must reflect the latest values with no duplicates. What is the best approach?",
  o:["COPY into a staging table, then MERGE into the target on customer_id","COPY directly into the target","Rely on the PRIMARY KEY to reject duplicates","Use UNLOAD"],a:[0],
  e:"Redshift doesn't enforce primary keys, so upserts need MERGE (or delete + insert).",
  w:["Correct upsert.","Creates duplicates.","Not enforced.","Exports, not loads."]},
 {d:1,q:"Operations data in Aurora MySQL must be available in Redshift within seconds for analytics. The team doesn't want to build or maintain pipelines. What should they use?",
  o:["An Aurora zero-ETL integration with Redshift","DMS with a nightly task","Federated query for every dashboard refresh","Glue job every hour"],a:[0],
  e:"Zero-ETL replicates continuously and is managed by AWS.",
  w:["Managed, near-real-time.","Nightly is too slow and needs management.","Loads the source on every refresh.","Hourly and must be maintained."]},
 {d:2,q:"A company keeps 6 years of orders. Analysts mainly query the last 12 months, but occasionally need older data. How can they cut Redshift storage cost while still querying everything with SQL?",
  o:["UNLOAD older data to S3 as partitioned Parquet and query it with Redshift Spectrum","Delete data older than 12 months","Move old data to DynamoDB","Use DISTSTYLE ALL"],a:[0],
  e:"Hot data in Redshift, cold data in S3, joined through Spectrum.",
  w:["Cheaper storage, still queryable.","Loses data.","Not suited for analytics.","Increases storage."]},
 {d:2,q:"The marketing account needs to query the sales team's Redshift tables, which change constantly. The data must not be copied, and marketing's queries must not slow the sales warehouse. What should you use?",
  o:["A datashare from the sales warehouse to a marketing warehouse in the other account","Daily UNLOAD to S3 for marketing","Give marketing users accounts on the sales cluster","Snapshots restored in the marketing account each day"],a:[0],
  e:"Data sharing is live and uses the consumer's compute.",
  w:["Live, no copies, isolated compute.","Copies and delays data.","Competes for the same compute.","Copies and stale data."]},
 {d:1,q:"A Kinesis data stream of clickstream events must be queryable in Redshift within seconds with the least operational effort. What should you do?",
  o:["Use Redshift streaming ingestion into a materialized view with auto refresh","Firehose to S3, then hourly COPY","A Lambda function inserting each event","A nightly Glue job"],a:[0],
  e:"Streaming ingestion reads the stream directly into Redshift.",
  w:["Seconds of latency, nothing to run.","Higher latency and more parts.","Single-row inserts are slow and costly.","Far too slow."]},
 {d:3,q:"Dashboards slow down every morning between 9 and 10 AM when many users connect. The rest of the day is quiet. What is the most cost-effective fix on a provisioned cluster?",
  o:["Enable concurrency scaling for the dashboard queue","Double the cluster size permanently","Move to DC2 nodes","Turn off the result cache"],a:[0],
  e:"Concurrency scaling handles bursts, partly covered by free daily credits.",
  w:["Pays only for burst capacity.","Pays for unused capacity all day.","Legacy and doesn't address concurrency.","Makes things slower."]},
 {d:3,q:"Some ad hoc queries scan the entire fact table and slow everyone. The team wants to log those running more than 10 minutes and stop those running more than 30. What should they configure?",
  o:["Query monitoring rules in WLM with log and abort actions","A materialized view","An S3 lifecycle rule","Enhanced VPC routing"],a:[0],
  e:"QMR defines thresholds and actions per queue.",
  w:["Exactly this.","Doesn't stop ad hoc queries.","Unrelated.","Network setting."]},
 {d:3,q:"A dashboard runs the same heavy aggregation over 3 billion rows every few minutes. Data is loaded hourly. What helps most?",
  o:["A materialized view with auto refresh","More WLM queues","An interleaved sort key","UNLOAD the table"],a:[0],
  e:"The view stores the aggregation; queries read precomputed results.",
  w:["Precomputes the expensive part.","Doesn't reduce the work.","Not for aggregation cost.","Moves data out."]},
 {d:4,q:"Customer service analysts may query the customers table but must see only the last four digits of phone numbers. Data engineers must see the full numbers. What should you use?",
  o:["A dynamic data masking policy attached to the analyst role","A separate copy of the table with masked values","Row-level security","Column encryption with a different KMS key"],a:[0],
  e:"DDM masks values at query time based on role.",
  w:["Role-based masking, one table.","Duplicate data to maintain.","Filters rows, not values.","KMS encrypts storage, it doesn't mask per user."]},
 {d:4,q:"Security requires that COPY and UNLOAD traffic between Redshift and S3 go through the VPC so VPC endpoint policies and flow logs apply. What should you enable?",
  o:["Enhanced VPC routing","Concurrency scaling","Audit logging","A public endpoint"],a:[0],
  e:"Enhanced VPC routing forces that traffic through the VPC.",
  w:["Exactly this.","Unrelated.","Logs queries, doesn't route traffic.","The opposite."]},
 {d:4,q:"Regional managers must only see orders from their region in a shared Redshift table, without creating views per region. What should you use?",
  o:["Row-level security policies attached to roles","Column-level GRANTs","One schema per region","Dynamic data masking"],a:[0],
  e:"RLS filters rows automatically by user or role.",
  w:["Filters rows per role.","Controls columns, not rows.","Many copies to maintain.","Masks values, doesn't filter rows."]},
 {d:3,q:"A Step Functions workflow must run Redshift SQL after a Glue job without managing database drivers or connections. Which option is simplest?",
  o:["Call the Redshift Data API (ExecuteStatement) from the workflow","A Lambda with a JDBC driver and a connection pool","An EC2 instance with psql","Spectrum"],a:[0],
  e:"Step Functions integrates directly with the Data API.",
  w:["No drivers, IAM auth.","Works but more to manage.","Server to manage.","A query feature, not an execution method."]}
]);

addInterview("rs","rs-interview","Interview questions: Amazon Redshift","Redshift architecture, modelling, loading, performance tuning and security",[
 {l:"b",q:"How does Redshift differ from a regular database like PostgreSQL on RDS?",a:"<p>Redshift is an MPP, columnar data warehouse for analytics: it spreads data across slices on many nodes, stores it by column with compression and zone maps, and is optimised for scanning and aggregating large volumes. RDS PostgreSQL is a row-store OLTP database optimised for many small reads and writes with indexes and enforced constraints. Redshift doesn't enforce primary keys and handles single-row inserts poorly.</p>",f:"OLTP versus OLAP, row versus column, MPP."},
 {l:"i",q:"How do you choose distribution and sort keys?",a:"<p>For distribution, I look at the most frequent and expensive joins: large tables joined on the same column get that column as DISTKEY, provided it has high cardinality and no skew. Small dimensions get ALL. Tables without a good key get EVEN, and new tables start with AUTO. For sort keys, I use the column most used in range filters, usually a date, as the leading compound key. I validate with EXPLAIN (looking for DS_BCAST or DS_DIST_BOTH) and SVV_TABLE_INFO for skew.</p>",f:"Driven by query patterns and verified with the plan."},
 {l:"i",q:"What is data skew and how do you fix it?",a:"<p>Skew is uneven distribution: one slice holds much more data than others because the DISTKEY has a dominant value (nulls, a default value, a huge customer). Queries wait for the slowest slice. I detect it with SVV_TABLE_INFO.skew_rows and per-slice metrics, then pick a more evenly distributed key, use EVEN, or handle the hot value separately.</p>",f:"Cause, detection and remedy."},
 {l:"b",q:"What is the best way to load data into Redshift?",a:"<p>COPY from S3 with columnar or compressed files split into a multiple of the slice count, sized 1 MB–1 GB compressed, using an IAM role and ideally a manifest. For upserts, COPY into a staging table and MERGE. Avoid single-row INSERTs. For streams, use streaming ingestion; for operational databases, zero-ETL integrations.</p>",f:"Parallelism details and upsert pattern."},
 {l:"i",q:"Provisioned RA3 or Redshift Serverless?",a:"<p>Serverless for unpredictable or intermittent workloads, new projects and dev/test: no sizing, pay per RPU-hour when queries run, with base capacity and max RPU limits to control cost. Provisioned RA3 for steady, heavy workloads where Reserved Instances give the lowest cost and I want explicit control over nodes, WLM queues and concurrency scaling. Both use managed storage and support data sharing.</p>",f:"Cost model awareness and cost guards on Serverless."},
 {l:"i",q:"Spectrum versus loading data into Redshift?",a:"<p>Load data that's queried often and needs the best performance (dashboards, joins on hot data). Use Spectrum for large, infrequently queried or archival data in S3, or data shared with other engines, paying per TB scanned. Many designs keep the last 12–24 months in Redshift and older partitions in S3 as Parquet, combined through Spectrum or a late-binding view.</p>",f:"Hot/cold tiering."},
 {l:"s",q:"Dashboards on Redshift got slow over the past month. How do you investigate?",a:"<p>Start with what changed: data volume, new queries, concurrency. Check SYS_QUERY_HISTORY for the slowest and most frequent queries and queue wait time versus execution time. If waiting dominates, look at WLM configuration, priorities, concurrency scaling and SQA. If execution dominates, check EXPLAIN for redistribution, SVV_TABLE_INFO for unsorted percentage, stale stats and skew, and Advisor recommendations. Fixes include materialized views for repeated aggregations, better dist/sort keys, archiving cold data to Spectrum, and QMR to stop runaway queries.</p>",f:"Separating queue time from run time; a structured method."},
 {l:"i",q:"How do you implement row- and column-level security in Redshift?",a:"<p>Column-level: GRANT SELECT on specific columns to roles, or dynamic data masking policies that show masked values to some roles. Row-level: RLS policies attached to tables and roles that filter rows using session context. Combine with role-based access control, IAM Identity Center federation, and audit logging. If the data is in the lake, Lake Formation can enforce similar rules for Spectrum and Athena consistently.</p>",f:"Knowing RLS and DDM natively, not just views."},
 {l:"s",q:"How would you share a central warehouse's data with ten business units without copying it?",a:"<p>Use a hub-and-spoke design with data sharing: the producer (ETL) warehouse publishes datashares of curated schemas; each business unit has its own Serverless workgroup as a consumer, paying for its own compute and unable to slow down ETL. Shares can be cross-account and governed via Lake Formation, with RLS/DDM for restricted data. This is a data mesh-friendly pattern.</p>",f:"Workload isolation, governance and cost attribution."},
 {l:"b",q:"What does VACUUM do, and do you still need it?",a:"<p>VACUUM reclaims space from deleted or updated rows (which are only marked deleted) and re-sorts rows by the sort key. Redshift now runs automatic vacuum delete and sort in the background, and auto analyze for statistics, so manual VACUUM is only needed after very large deletes or loads, or for interleaved sort keys (VACUUM REINDEX).</p>",f:"Knowing what's automatic now."}
]);
