const {K}=require('./lib');
const F='SQL fundamentals', W='Query logic & windows', PG='PostgreSQL internals & tuning', RS='Amazon Redshift', AT='Athena, Glue Catalog & Iceberg', DM='Data modelling & warehousing', SC='Scenarios & system design';

/* ---------- Fundamentals ---------- */
K(F,'What is the logical order in which a SELECT is processed?',
`<p><code>FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT (window functions here) → DISTINCT → ORDER BY → LIMIT/OFFSET</code>.</p>
<p>Consequences: WHERE can't use aggregates or SELECT aliases; HAVING can use aggregates; window functions can't be filtered in WHERE; ORDER BY can use aliases. The planner may physically reorder steps, but results must match this logical order.</p>`,{l:'E',core:1});
K(F,'WHERE vs HAVING?',
`<p>WHERE filters <b>rows</b> before grouping; HAVING filters <b>groups</b> after aggregation. Put every condition that doesn't need an aggregate in WHERE: fewer rows reach the GROUP BY, which is faster and on Athena means less data processed.</p>`,{l:'E',core:1});
K(F,'DELETE vs TRUNCATE vs DROP?',
`<ul><li><b>DELETE</b>: DML, removes chosen rows, can have WHERE, fires row triggers, logged row by row; in Postgres/Redshift the space is reclaimed later by VACUUM.</li>
<li><b>TRUNCATE</b>: removes all rows by deallocating storage, very fast, no WHERE. In Postgres it's transactional (can be rolled back); in <b>Redshift TRUNCATE commits immediately</b>, even inside a transaction block.</li>
<li><b>DROP</b>: removes the table definition and data, plus dependent objects with CASCADE.</li></ul>`,{l:'E',core:1});
K(F,'UNION vs UNION ALL?',
`<p>UNION removes duplicates (a sort or hash step); UNION ALL keeps everything and is cheaper. Default to UNION ALL unless you need distinct rows. Both need the same number of columns with compatible types, matched by position, and take column names from the first query.</p>`,{l:'E',core:1});
K(F,'How does NULL behave in comparisons, aggregates, GROUP BY and joins?',
`<ul><li>Comparisons with NULL (=, &lt;&gt;, &lt;) are <i>unknown</i>; WHERE keeps only true. Use IS [NOT] NULL / IS [NOT] DISTINCT FROM.</li>
<li>Aggregates ignore NULLs (except COUNT(*)). AVG of (10, NULL) is 10, not 5.</li>
<li>GROUP BY and DISTINCT treat all NULLs as one group.</li>
<li>Joins: NULL never matches NULL with =.</li>
<li><code>x NOT IN (…, NULL)</code> is never true.</li>
<li>Sorting: Postgres/Redshift put NULLs last in ASC; say NULLS FIRST/LAST explicitly.</li></ul>`,{l:'E',core:1});
K(F,'COUNT(*) vs COUNT(1) vs COUNT(col) vs COUNT(DISTINCT col)?',
`<p>COUNT(*) and COUNT(1) are the same: count rows. COUNT(col) counts non-NULL values. COUNT(DISTINCT col) counts distinct non-NULL values and is expensive on big data (it needs a shuffle); approximate versions (<code>approx_distinct</code> in Athena, <code>APPROXIMATE COUNT(DISTINCT)</code> in Redshift) use HyperLogLog with about 2% error.</p>`,{l:'E',core:1});
K(F,'Primary key vs unique key vs foreign key?',
`<p>A primary key is unique and NOT NULL, one per table. A unique constraint allows NULLs (in Postgres, multiple NULLs unless <code>NULLS NOT DISTINCT</code>, PG15+). A foreign key enforces that values exist in the parent table. In Redshift and on data-lake tables these are <b>not enforced</b>: Redshift uses them only as optimizer hints, so wrong constraints can produce wrong results.</p>`,{l:'E'});
K(F,'CTE vs subquery vs temp table vs view?',
`<ul><li><b>CTE</b>: named subquery for one statement; improves readability; needed for recursion. Since Postgres 12, a non-recursive CTE referenced once is inlined; use <code>MATERIALIZED</code> to force computing it once.</li>
<li><b>Subquery</b>: same power, nested inline.</li>
<li><b>Temp table</b>: materialised for the session; can be indexed/analysed; good when a big intermediate result is reused by several statements.</li>
<li><b>View</b>: stored query, no data. <b>Materialized view</b>: stored result that must be refreshed.</li></ul>`,{l:'M',core:1});
K(F,'Correlated vs non-correlated subquery?',
`<p>A non-correlated subquery runs independently (once). A correlated one references the outer row (<code>WHERE x.dept = e.dept</code>), so logically it runs per outer row. Modern optimizers often rewrite correlated EXISTS/IN into semi/anti joins, but complex correlated scalar subqueries can still be slow; rewriting as a join or window function is the usual fix.</p>`,{l:'M'});
K(F,'EXISTS vs IN vs JOIN for "rows that have a match"?',
`<p>EXISTS (semi-join) stops at the first match and never duplicates outer rows. IN with a subquery is equivalent for positive matches. An INNER JOIN can duplicate outer rows when the inner side has several matches. For "no match", use NOT EXISTS, never NOT IN on nullable columns.</p>`,{l:'E',core:1});
K(F,'DDL, DML, DCL, TCL — give examples.',
`<p>DDL defines structure (CREATE, ALTER, DROP, TRUNCATE). DML changes data (INSERT, UPDATE, DELETE, MERGE). DQL is SELECT. DCL controls access (GRANT, REVOKE). TCL controls transactions (BEGIN, COMMIT, ROLLBACK, SAVEPOINT).</p>`,{l:'E'});
K(F,'What are ACID properties?',
`<p><b>Atomicity</b>: all or nothing. <b>Consistency</b>: constraints hold before and after. <b>Isolation</b>: concurrent transactions don't see each other's partial work (to the level chosen). <b>Durability</b>: committed data survives crashes (WAL in Postgres). On a data lake, table formats like Iceberg add ACID commits on top of S3 objects.</p>`,{l:'E',core:1});
K(F,'OLTP vs OLAP? Row store vs column store?',
`<p>OLTP (RDS/Aurora Postgres): many small reads/writes by key, normalised schemas, row storage, indexes. OLAP (Redshift, Athena on Parquet): large scans and aggregations over few columns, denormalised schemas, columnar storage with compression and zone maps/min-max stats. Columnar wins when a query reads a few columns of many rows; row storage wins for fetching or updating whole rows by key.</p>`,{l:'E',core:1});
K(F,'Normalisation: 1NF, 2NF, 3NF in one line each — and when do you denormalise?',
`<p>1NF: atomic values, no repeating groups. 2NF: no non-key column depends on part of a composite key. 3NF: no non-key column depends on another non-key column. OLTP normalises to avoid update anomalies; analytics denormalises (star schema, wide tables) to avoid joins at query time and because data is written in batches.</p>`,{l:'E'});
K(F,'View vs materialized view — when would you use each?',
`<p>A view is a saved query, always fresh, no storage, cost paid at every read. A materialized view stores the result, so reads are fast but data is as fresh as the last refresh. In Postgres, <code>REFRESH MATERIALIZED VIEW CONCURRENTLY</code> needs a unique index and avoids blocking reads. Redshift MVs can refresh incrementally and automatically and can be used by automatic query rewrite.</p>`,{l:'M'});
K(F,'Function vs stored procedure in Postgres/Redshift?',
`<p>A function returns a value or a set and can be used inside SELECT; it can't commit. A procedure is called with CALL, returns nothing (or OUT params) and can manage transactions (COMMIT inside, Postgres 11+). In Redshift, stored procedures (PL/pgSQL) are used for ELT orchestration steps; scalar UDFs can be SQL, Python (being phased out) or Lambda.</p>`,{l:'M'});
K(F,'What is a sargable predicate?',
`<p>A predicate the engine can use with an index or data-skipping structure: a bare column compared with a constant (<code>order_date &gt;= '2025-02-01'</code>). Wrapping the column in a function (<code>EXTRACT(MONTH FROM order_date) = 2</code>, <code>LOWER(email) = …</code>) hides it, unless you create an expression index. The same idea gives partition pruning in Athena/Spark and zone-map skipping in Redshift.</p>`,{l:'M',core:1});
K(F,'CHAR vs VARCHAR vs TEXT in Postgres and Redshift?',
`<p>In Postgres there's no performance difference; TEXT or VARCHAR without length is fine, use a length only as a constraint. In Redshift, VARCHAR(n) is in <b>bytes</b> (UTF-8 multibyte characters count more), the max is 65535, and TEXT becomes VARCHAR(256). Over-wide VARCHARs waste memory in query processing, so size them sensibly.</p>`,{l:'M'});

/* ---------- Query logic & windows ---------- */
K(W,'Window function vs GROUP BY?',
`<p>GROUP BY collapses rows to one per group. A window function computes over a set of related rows but <b>keeps every row</b>. Use windows for running totals, ranks, previous/next values and "% of total" next to row detail.</p>`,{l:'E',core:1});
K(W,'ROW_NUMBER vs RANK vs DENSE_RANK?',
`<p>For values 300, 200, 200, 100: ROW_NUMBER 1,2,3,4; RANK 1,2,2,4; DENSE_RANK 1,2,2,3. Use ROW_NUMBER for dedupe/latest row (with a tie-breaker), DENSE_RANK for "Nth highest distinct value", RANK for competition-style ranking.</p>`,{l:'E',core:1});
K(W,'What is a window frame? ROWS vs RANGE?',
`<p>The frame is the subset of the partition an aggregate window sees. ROWS counts physical rows (<code>ROWS BETWEEN 2 PRECEDING AND CURRENT ROW</code>). RANGE works on the ORDER BY value, so peers (ties) are included together and you can use value offsets like <code>INTERVAL '7 days' PRECEDING</code>. With ORDER BY and no frame, the default is <code>RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW</code>. Redshift requires an explicit ROWS frame for ordered aggregate windows.</p>`,{l:'M',core:1});
K(W,'Why does LAST_VALUE often return the current row?',
`<p>Because the default frame ends at CURRENT ROW. Use <code>ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING</code>, or FIRST_VALUE with the order reversed, or MAX() if that's what you mean.</p>`,{l:'M'});
K(W,'Can you filter on a window function? What is QUALIFY?',
`<p>Not in WHERE, because windows are computed after WHERE. Wrap the query in a CTE/subquery and filter outside. Redshift, Snowflake, BigQuery and Databricks support <code>QUALIFY</code>, which filters on window results directly. Postgres and Athena don't.</p>`,{l:'E',core:1});
K(W,'How do you get the Nth highest salary per department?',
`<p><code>DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC)</code> in a CTE, then <code>WHERE rnk = N</code>. DENSE_RANK so ties don't skip; wrap in MAX or a LEFT JOIN from departments if a department without an Nth salary should return NULL.</p>`,{l:'E'});
K(W,'Explain the gaps-and-islands technique.',
`<p>Group consecutive rows into "islands". For sequences (dates, ids), <code>value − ROW_NUMBER()</code> is constant inside a run. For runs of the same value, flag changes with LAG and take a running SUM of the flags as the island id. Then GROUP BY the island key. It solves streaks, consecutive failures, sessionization and status-history compression.</p>`,{l:'M',core:1});
K(W,'What causes a join to return more rows than expected, and how do you check?',
`<p>Duplicate keys on either side (many-to-many), or joining two child tables to the same parent (fan-out). Check by comparing <code>COUNT(*)</code> with <code>COUNT(DISTINCT key)</code> on each side and after the join. Fix by aggregating to the join grain first, or by deduping the dimension.</p>`,{l:'M',core:1});
K(W,'Filter in ON vs WHERE for a LEFT JOIN?',
`<p>A condition on the right table in ON limits which rows match but keeps all left rows. The same condition in WHERE removes the NULL-extended rows, turning the LEFT JOIN into an INNER JOIN. Left-table conditions can go in WHERE.</p>`,{l:'E',core:1});
K(W,'GROUPING SETS, ROLLUP and CUBE?',
`<p>GROUPING SETS lists exactly which groupings to compute in one scan. ROLLUP(a, b) = (a, b), (a), (). CUBE(a, b) = every combination. GROUPING(col) tells you whether a NULL is a subtotal marker or real data. Supported in Postgres, Redshift, Athena and Spark.</p>`,{l:'M'});
K(W,'How do you compute a median or percentile?',
`<p>Postgres/Redshift: <code>percentile_cont(0.5) WITHIN GROUP (ORDER BY x)</code> (Redshift also has MEDIAN). Athena: <code>approx_percentile(x, 0.5)</code>. Spark: <code>percentile_approx</code> / <code>median()</code> (3.4+). Exact percentiles need a sort per group; approximate ones scale better.</p>`,{l:'M'});
K(W,'How do you pivot in an engine without PIVOT?',
`<p>Conditional aggregation: <code>SUM(CASE WHEN k = 'a' THEN v END) AS a</code> or <code>SUM(v) FILTER (WHERE k = 'a')</code>. Unpivot with LATERAL VALUES, UNION ALL or UNNEST of arrays. Redshift and Spark have PIVOT/UNPIVOT clauses.</p>`,{l:'E'});

/* ---------- PostgreSQL internals ---------- */
K(PG,'How does MVCC work in Postgres, and why do you need VACUUM?',
`<p>Each row version (tuple) stores the creating and deleting transaction ids (xmin/xmax). UPDATE writes a new version and marks the old one dead; readers see the version valid for their snapshot, so readers and writers don't block each other. Dead tuples stay until <b>VACUUM</b> marks the space reusable and updates the visibility map. Autovacuum does this automatically; VACUUM also freezes old xids to prevent transaction-id wraparound. VACUUM FULL rewrites the table and takes an exclusive lock.</p>`,{l:'M',core:1});
K(PG,'Which index types does Postgres have and when do you use each?',
`<ul><li><b>B-tree</b> (default): equality and ranges, ORDER BY, most cases.</li>
<li><b>Hash</b>: equality only.</li>
<li><b>GIN</b>: "contains" queries on jsonb, arrays, full-text.</li>
<li><b>GiST / SP-GiST</b>: geometric, ranges, nearest-neighbour.</li>
<li><b>BRIN</b>: tiny index for huge, naturally ordered tables (time-series), stores min/max per block range.</li></ul>
<p>Variants: composite, partial (<code>WHERE status = 'open'</code>), expression (<code>LOWER(email)</code>), covering (<code>INCLUDE</code>), unique.</p>`,{l:'M',core:1});
K(PG,'How do you choose column order in a composite index?',
`<p>An index on (a, b) serves filters on a, or on a and b, but not on b alone (leftmost-prefix rule). Put equality columns first and the range/sort column last: for <code>WHERE customer_id = ? ORDER BY order_date DESC LIMIT 10</code>, index (customer_id, order_date). Selectivity matters less than matching the query's equality-then-range shape.</p>`,{l:'M',core:1});
K(PG,'Why might Postgres not use your index?',
`<ul><li>The filter returns a large share of the table, so a sequential scan is cheaper.</li>
<li>A function or cast on the column, or a type mismatch.</li>
<li>Leading wildcard <code>LIKE '%abc'</code> (needs a trigram GIN index).</li>
<li>Stale statistics: run ANALYZE.</li>
<li>OR conditions across columns, or a composite index not matching the leftmost prefix.</li>
<li>Small table.</li></ul>`,{l:'M',core:1});
K(PG,'How do you read EXPLAIN ANALYZE?',
`<p>Read the plan bottom-up (innermost nodes first). For each node compare <b>estimated rows</b> with <b>actual rows</b>: big differences mean bad statistics and bad plan choices. Look for Seq Scans on big tables with selective filters, nested loops over many rows, sorts or hashes spilling to disk ("external merge", "Batches: 8"), and where most of the actual time is spent. Add <code>BUFFERS</code> to see I/O.</p>`,{l:'M',core:1});
K(PG,'Nested loop vs hash join vs merge join?',
`<p><b>Nested loop</b>: for each outer row, probe the inner side (ideally via index); best when the outer side is small. <b>Hash join</b>: build a hash table on the smaller input, probe with the larger; best for large unsorted equi-joins; needs work_mem. <b>Merge join</b>: both inputs sorted on the key; good when already sorted (indexes) or very large. Only nested loop handles non-equi joins well.</p>`,{l:'M'});
K(PG,'What are isolation levels and which anomalies do they prevent?',
`<p>Postgres default is <b>READ COMMITTED</b>: each statement sees data committed before it started (non-repeatable reads possible). <b>REPEATABLE READ</b>: one snapshot for the whole transaction (no non-repeatable reads or phantoms in Postgres), but write skew is possible. <b>SERIALIZABLE</b> (SSI): behaves as if transactions ran one at a time; may abort with serialization failures that you must retry. Redshift offers SERIALIZABLE and SNAPSHOT isolation (set per database); either way, concurrent writers can get serialization errors that the job must retry.</p>`,{l:'H',core:1});
K(PG,'What is a deadlock and how do you avoid it?',
`<p>Two transactions each hold a lock the other needs. Postgres detects it and aborts one. Avoid by locking rows in a consistent order, keeping transactions short, and not mixing long reads and writes in one transaction. For job queues, <code>SELECT … FOR UPDATE SKIP LOCKED</code> lets workers avoid each other.</p>`,{l:'M'});
K(PG,'How does declarative partitioning work in Postgres?',
`<p><code>PARTITION BY RANGE / LIST / HASH</code> on a parent table; rows route to child partitions. The planner prunes partitions that can't match the WHERE. Benefits: fast deletes by dropping or detaching old partitions, smaller indexes, maintenance per partition. Use pg_partman or a scheduled job to create future partitions. Too many partitions hurt planning time.</p>`,{l:'M'});
K(PG,'What does ANALYZE do and why does it matter?',
`<p>It samples the table and stores statistics (null fraction, distinct values, most common values, histograms) used to estimate row counts. Bad estimates lead to bad join orders and algorithms. Autovacuum runs it automatically; run it manually after big loads. In Redshift, ANALYZE plays the same role, and the "stats off" percentage shows stale stats.</p>`,{l:'E'});
K(PG,'What is a covering index / index-only scan?',
`<p>If every column a query needs is in the index (key or INCLUDE columns), Postgres can answer from the index without visiting the table, as long as the visibility map says the pages are all-visible (which VACUUM maintains).</p>`,{l:'M'});
K(PG,'How do you load and export data between S3 and RDS/Aurora PostgreSQL?',
`<p>The <code>aws_s3</code> extension: <code>aws_s3.table_import_from_s3(…)</code> to load CSV/text from S3 and <code>aws_s3.query_export_to_s3(…)</code> to write query results to S3, using an IAM role on the DB. For bulk migration and CDC, AWS DMS reads the WAL (logical replication) and writes to S3, Redshift or Kinesis. Aurora also offers zero-ETL integration to Redshift.</p>`,{l:'M',core:1});
K(PG,'What is logical replication / CDC from Postgres?',
`<p>Postgres writes every change to the WAL. With <code>wal_level = logical</code> a replication slot decodes changes into row-level inserts/updates/deletes (pgoutput, wal2json). Tools like AWS DMS or Debezium consume the slot to stream CDC. Watch for inactive slots: they retain WAL and can fill the disk.</p>`,{l:'H'});
K(PG,'RDS PostgreSQL vs Aurora PostgreSQL?',
`<p>Both are managed Postgres. Aurora separates compute from a distributed storage layer replicated six ways across three AZs, has faster failover, up to 15 low-lag read replicas sharing storage, Global Database, Serverless v2 and zero-ETL to Redshift. RDS is closer to community Postgres, cheaper for small steady workloads, and uses EBS storage with Multi-AZ standby.</p>`,{l:'M'});
K(PG,'How do you speed up a large UPDATE or DELETE in Postgres?',
`<p>Batch it (by key ranges) to keep transactions and locks short and let autovacuum keep up; drop or detach whole partitions instead of deleting rows; for rewriting most of a table, CREATE TABLE AS the new version and swap; disable or defer non-essential indexes and triggers during bulk loads; use COPY instead of row-by-row INSERTs.</p>`,{l:'M'});
K(PG,'Too many connections from Lambda to RDS — what do you do?',
`<p>Each Lambda execution environment may open its own connection. Use <b>RDS Proxy</b> (connection pooling, IAM auth, faster failover) or PgBouncer, reuse connections across invocations (open outside the handler), cap Lambda reserved concurrency, or use the RDS Data API for Aurora.</p>`,{l:'M'});

/* ---------- Redshift ---------- */
K(RS,'Explain Redshift architecture.',
`<p>A <b>leader node</b> receives queries, plans and compiles them, and coordinates; <b>compute nodes</b> each have <b>slices</b> that execute in parallel on their portion of data. Storage is columnar and compressed, organised in 1 MB blocks with zone maps (min/max). RA3 nodes and Serverless use <b>Redshift Managed Storage</b> (S3-backed with local SSD cache), so compute and storage scale separately. Serverless capacity is measured in RPUs and billed for the time queries run.</p>`,{l:'E',core:1});
K(RS,'What are the distribution styles and how do you choose?',
`<ul><li><b>KEY</b>: rows with the same key on the same slice. Use for the large fact and its most-joined large dimension (same key), so joins are co-located.</li>
<li><b>ALL</b>: full copy on every node. Small, slowly changing dimensions.</li>
<li><b>EVEN</b>: round-robin. No dominant join key.</li>
<li><b>AUTO</b> (default): Redshift picks and changes it as data grows.</li></ul>
<p>Avoid KEY on a skewed column (one slice gets most rows).</p>`,{l:'M',core:1});
K(RS,'What are sort keys? Compound vs interleaved?',
`<p>The sort key orders data on disk so zone maps can skip blocks for range filters and merge joins can be used. <b>Compound</b> (default): ordered by columns in sequence; best when queries filter on the leading column (usually a date). <b>Interleaved</b>: equal weight to each column, rarely recommended now (costly VACUUM REINDEX). <b>AUTO</b> lets Redshift choose. Put the most common range filter (event date) first.</p>`,{l:'M',core:1});
K(RS,'How do you load data into Redshift efficiently?',
`<p>Use <b>COPY</b> from S3, never row-by-row INSERTs. Split input into multiple files (a multiple of the number of slices, roughly 1 MB–1 GB each after compression) so all slices load in parallel; columnar formats (Parquet) or compressed CSV; a manifest for exact file lists; an IAM role. Load into a staging table, then MERGE (or DELETE + INSERT) into the target in one transaction. Other paths: auto-copy from S3, streaming ingestion from Kinesis/MSK, zero-ETL from Aurora/RDS/DynamoDB.</p>`,{l:'M',core:1});
K(RS,'What does VACUUM do in Redshift and when do you need it?',
`<p>Deletes and updates leave rows marked deleted, and new loads may be unsorted. VACUUM reclaims space (DELETE ONLY), re-sorts (SORT ONLY) or both (FULL, default 95% sort threshold); REINDEX is for interleaved keys. Redshift runs automatic vacuum delete and sort in the background, so manual VACUUM is mainly after very large deletes or loads. Check <code>svv_table_info.unsorted</code>.</p>`,{l:'M'});
K(RS,'A Redshift query is slow. How do you troubleshoot?',
`<ol><li>Check whether it was <b>waiting</b> (WLM queue, locks) or <b>executing</b>: SYS_QUERY_HISTORY / STV_WLM_QUERY_STATE.</li>
<li>EXPLAIN: look for <code>DS_BCAST_INNER</code> / <code>DS_DIST_BOTH</code> (data redistribution), nested loop joins, and missing filters on the sort key.</li>
<li>SVV_TABLE_INFO: <b>skew_rows</b>, <b>unsorted</b>, <b>stats_off</b>; fix with dist key, VACUUM, ANALYZE.</li>
<li>Disk-based steps (SVL_QUERY_SUMMARY is_diskbased): not enough memory; give the queue more memory or reduce data earlier.</li>
<li>STL_ALERT_EVENT_LOG for planner warnings (missing stats, nested loops).</li>
<li>Then: pre-aggregate with a materialized view, use concurrency scaling or a bigger cluster.</li></ol>`,{l:'H',core:1});
K(RS,'What is WLM? Automatic vs manual, SQA, concurrency scaling?',
`<p>Workload management splits memory and concurrency into queues. <b>Automatic WLM</b> sizes concurrency and memory dynamically with query <b>priorities</b>; manual WLM uses fixed slots. <b>Short query acceleration</b> runs predicted-short queries in a fast lane. <b>Concurrency scaling</b> adds transient clusters for bursts of reads (and some writes). Query monitoring rules can log, hop or abort runaway queries.</p>`,{l:'M'});
K(RS,'What is Redshift Spectrum?',
`<p>Querying data in S3 through external tables (defined in the Glue Data Catalog) from Redshift, joined with local tables. Spectrum nodes scan S3 and push down filters and aggregations; you pay per TB scanned. Use partitions and Parquet. Good for cold/historical data and the lakehouse pattern.</p>`,{l:'M',core:1});
K(RS,'Materialized views in Redshift?',
`<p>Precomputed results that can <b>refresh incrementally</b> (only changed data) for many query shapes, <b>auto-refresh</b> when base tables change, and be used by <b>automatic query rewriting</b> even when the query doesn't name the MV. They can be defined over external (Spectrum) tables and over streaming ingestion sources.</p>`,{l:'M'});
K(RS,'How do you do an upsert in Redshift?',
`<p>Load into a staging table with COPY, then either <b>MERGE INTO</b> target USING staging (supported since 2023), or the classic pattern in one transaction: <code>DELETE FROM target USING staging WHERE target.id = staging.id; INSERT INTO target SELECT * FROM staging;</code>. Dedupe staging first so each key appears once.</p>`,{l:'M',core:1});
K(RS,'What is the SUPER data type?',
`<p>A schemaless type for semi-structured data (JSON, nested Parquet/ORC). You query it with PartiQL: dot notation (<code>payload.user.id</code>), array navigation and unnesting in the FROM clause (<code>FROM t, t.payload.items AS i</code>). <code>JSON_PARSE</code> converts JSON text into SUPER.</p>`,{l:'M'});
K(RS,'Which compression encodings should you use?',
`<p>Let Redshift choose: <code>ENCODE AUTO</code> (default) or COPY with COMPUPDATE on the first load. Common choices: AZ64 for numbers and dates, ZSTD or LZO for strings. Leave the first sort key column RAW or lightly encoded, since heavy compression on it can reduce the effectiveness of range-restricted scans.</p>`,{l:'M'});
K(RS,'How do you unload data from Redshift?',
`<p><code>UNLOAD ('select …') TO 's3://…' IAM_ROLE … FORMAT PARQUET PARTITION BY (dt)</code>. It writes in parallel (one or more files per slice) unless PARALLEL OFF. Useful for exporting to the lake, feeding Athena or Spark, or archiving.</p>`,{l:'E'});
K(RS,'What are late-binding views and why use them?',
`<p><code>CREATE VIEW … WITH NO SCHEMA BINDING</code>: the view isn't bound to the underlying objects, so you can drop and recreate tables (e.g. a table swap during a reload) without dropping the view. Required for views over Spectrum external tables.</p>`,{l:'M'});
K(RS,'How do you share data between Redshift clusters or accounts?',
`<p><b>Data sharing</b>: a producer creates a datashare and consumers query live data without copying, across clusters, Serverless workgroups, accounts and regions (cross-region has transfer costs). It enables hub-and-spoke designs where an ETL cluster writes and BI clusters read.</p>`,{l:'M'});
K(RS,'How do you secure sensitive columns in Redshift?',
`<p>Column-level GRANTs, <b>row-level security</b> policies, <b>dynamic data masking</b> policies attached to roles, role-based access control, encryption at rest (KMS) and in transit, and Lake Formation for Spectrum/data-share tables. Audit with system tables or audit logging to S3/CloudWatch.</p>`,{l:'M'});
K(RS,'Redshift SQL differences from Postgres you hit often?',
`<ul><li>No DISTINCT ON, no ON CONFLICT, no FILTER clause, no arrays (use SUPER), no RANGE frames with intervals.</li>
<li>generate_series and some catalog functions run only on the leader node, not against user tables.</li>
<li>Aggregate windows with ORDER BY need an explicit ROWS frame.</li>
<li>LISTAGG instead of string_agg; DATEDIFF/DATEADD; QUALIFY is supported; MERGE is supported.</li>
<li>Constraints are not enforced; TRUNCATE commits immediately.</li></ul>`,{l:'M',core:1});
K(RS,'Provisioned vs Serverless Redshift — how do you choose?',
`<p>Serverless: no cluster sizing, scales automatically, pay per RPU-second while queries run; great for spiky, intermittent or new workloads. Provisioned (RA3): predictable steady workloads where reserved instances are cheaper, and full control over WLM and node count. Both use managed storage and support data sharing.</p>`,{l:'M'});

/* ---------- Athena / Glue / Iceberg ---------- */
K(AT,'How does Athena work and how is it priced?',
`<p>Athena is serverless SQL (Trino-based engine) over data in S3, with table definitions in the Glue Data Catalog. On-demand pricing is per TB scanned (about $5/TB in most regions, 10 MB minimum per query); provisioned capacity (DPUs) is an alternative for steady workloads. So cost and speed both come down to <b>scanning less data</b>.</p>`,{l:'E',core:1});
K(AT,'How do you reduce Athena cost and speed up queries?',
`<ol><li>Columnar formats: Parquet/ORC with Snappy/ZSTD (reads only needed columns).</li>
<li>Partition by what you filter on (usually date), and filter on partition columns with literals.</li>
<li><b>Partition projection</b> for many partitions, so Athena computes them instead of listing the catalog.</li>
<li>Right-size files: avoid thousands of tiny files; aim for ~128 MB+.</li>
<li>SELECT only needed columns; LIMIT doesn't reduce scanned bytes for full scans.</li>
<li>Pre-aggregate with CTAS; use approx_distinct; workgroup data-scanned limits; query result reuse.</li></ol>`,{l:'M',core:1});
K(AT,'MSCK REPAIR TABLE vs ALTER TABLE ADD PARTITION vs partition projection?',
`<p>MSCK REPAIR scans S3 for Hive-style folders (<code>dt=…</code>) and adds missing partitions; it gets slow with many partitions. ALTER TABLE ADD PARTITION registers specific partitions (fast, usually done by the loader). <b>Partition projection</b> defines partition values by rules in table properties, so no catalog updates are needed at all; the best option for date/hour partitions with high cardinality.</p>`,{l:'M',core:1});
K(AT,'What is Apache Iceberg and why use it on AWS?',
`<p>An open table format over Parquet files that adds a metadata layer (snapshots, manifests). It gives ACID commits on S3, <b>row-level UPDATE/DELETE/MERGE</b>, <b>time travel</b>, schema evolution by column id, <b>hidden partitioning</b> (partition by days(ts) without a separate column) and partition evolution. Athena, Glue/EMR Spark, Redshift (read) and Firehose support it; S3 Tables offers managed Iceberg tables with automatic compaction.</p>`,{l:'M',core:1});
K(AT,'How do you run MERGE, time travel and maintenance on Iceberg in Athena?',
`<ul><li><code>MERGE INTO target t USING src s ON … WHEN MATCHED THEN UPDATE … WHEN NOT MATCHED THEN INSERT …</code></li>
<li>Time travel: <code>SELECT … FROM t FOR TIMESTAMP AS OF TIMESTAMP '2025-03-01 00:00:00 UTC'</code> or <code>FOR VERSION AS OF &lt;snapshot_id&gt;</code>.</li>
<li><code>OPTIMIZE t REWRITE DATA USING BIN_PACK</code> compacts small files and applies delete files.</li>
<li><code>VACUUM t</code> expires old snapshots and removes orphan files.</li></ul>`,{l:'M',core:1});
K(AT,'Copy-on-write vs merge-on-read in Iceberg?',
`<p><b>Copy-on-write</b>: an update rewrites the affected data files; reads are fast, writes are heavy. <b>Merge-on-read</b>: writes small delete files (position or equality deletes) and readers merge them; writes are fast, reads get slower until compaction. Athena writes merge-on-read deletes; schedule OPTIMIZE to keep reads fast. Frequent small CDC merges favour MOR plus regular compaction.</p>`,{l:'H'});
K(AT,'What is the Glue Data Catalog and what do crawlers do?',
`<p>The catalog is a Hive-compatible metastore of databases, tables, schemas and partitions used by Athena, Glue, EMR, Redshift Spectrum and Lake Formation. Crawlers infer schemas and partitions from S3 and update tables. In production, many teams prefer defining tables explicitly (DDL, CloudFormation/Terraform, or the job itself) and using crawlers only for discovery, to avoid unexpected schema changes.</p>`,{l:'E',core:1});
K(AT,'CTAS and INSERT INTO in Athena — when do you use them?',
`<p>CTAS writes the result of a query as a new table in Parquet/ORC (optionally partitioned and bucketed): good for converting CSV/JSON to Parquet, building aggregates and one-off transforms. INSERT INTO appends to an existing table. Each query can write at most 100 partitions, so large backfills are split into several INSERT INTO statements.</p>`,{l:'M'});
K(AT,'How do you handle schema evolution in the data lake?',
`<p>Parquet tables in Athena read columns by name by default, so adding columns is safe; renaming or changing types breaks older files. Iceberg tracks columns by id, so add, drop, rename, widen types and reorder are safe metadata changes. Enforce contracts upstream (Glue Schema Registry for streams), and version breaking changes as new columns or tables.</p>`,{l:'M'});
K(AT,'How do you implement a GDPR "right to be forgotten" delete in an S3 data lake?',
`<p>On plain Parquet you must rewrite every file containing the person's rows. With Iceberg: <code>DELETE FROM t WHERE user_id = …</code>, then OPTIMIZE (to rewrite) and expire snapshots/VACUUM so old files holding the data are physically removed. Keep a lookup of where personal data lives, and consider tokenising PII so deletion means dropping a key.</p>`,{l:'H'});
K(AT,'What are Athena workgroups for?',
`<p>Separate teams or workloads: their own query result location and encryption, per-query and per-workgroup data-scanned limits, CloudWatch metrics, engine version and IAM-controlled access. They're the main cost-control lever.</p>`,{l:'E'});
K(AT,'How does Lake Formation secure tables queried by Athena?',
`<p>Lake Formation centralises permissions on catalog databases and tables, including <b>column-level</b>, <b>row-level</b> and <b>cell-level</b> filters and tag-based access control (LF-Tags). Athena, Redshift Spectrum, Glue and EMR enforce these grants, so you don't manage S3 bucket policies per team.</p>`,{l:'M'});
K(AT,'Athena (Trino) SQL differences you should know?',
`<ul><li>Strings use single quotes; identifiers double quotes (or backticks in DDL).</li>
<li><code>date_diff('day', a, b)</code>, <code>date_add('day', n, d)</code>, <code>date_trunc('month', d)</code>.</li>
<li>Arrays/maps: <code>UNNEST</code>, <code>array_agg</code>, <code>sequence</code>, <code>transform</code>, <code>filter</code>, <code>map_agg</code>.</li>
<li>JSON: <code>json_extract_scalar</code>, <code>json_parse</code>, CAST to ARRAY/MAP/ROW.</li>
<li>Useful aggregates: <code>approx_distinct</code>, <code>approx_percentile</code>, <code>min_by/max_by</code>, <code>count_if</code>.</li>
<li>No QUALIFY; UPDATE/DELETE/MERGE only on Iceberg tables.</li></ul>`,{l:'M',core:1});
K(AT,'Bucketing vs partitioning?',
`<p>Partitioning splits data into folders by a low/medium-cardinality column (date) and allows pruning. Bucketing hashes a high-cardinality column (user_id) into a fixed number of files per partition, which helps point lookups and joins on that column. Over-partitioning (e.g. by user_id) creates millions of tiny files and slows everything down.</p>`,{l:'M'});

/* ---------- Modelling ---------- */
K(DM,'Star schema vs snowflake schema?',
`<p>Star: a fact table joined directly to denormalised dimensions; fewer joins, simpler for BI, the usual choice in Redshift. Snowflake: dimensions normalised into sub-dimensions; less redundancy, more joins. Storage is cheap and columnar compression handles repetition well, so star schemas usually win for analytics.</p>`,{l:'E',core:1});
K(DM,'What is the grain of a fact table and why decide it first?',
`<p>The grain is what one row represents ("one order line", "one customer per day"). Every measure and dimension must be true at that grain. Deciding it first prevents fan-out and double counting, and it decides which questions the table can answer.</p>`,{l:'E',core:1});
K(DM,'Types of fact tables?',
`<p><b>Transaction</b> (one row per event, e.g. order line); <b>periodic snapshot</b> (state at regular intervals, e.g. daily account balance); <b>accumulating snapshot</b> (one row per process instance updated as milestones happen, e.g. order placed/shipped/delivered dates); <b>factless</b> (events with no measures, e.g. attendance, or coverage tables).</p>`,{l:'M',core:1});
K(DM,'Explain SCD types 0, 1, 2, 3, 4 and 6.',
`<ul><li><b>0</b>: never change (original value kept).</li><li><b>1</b>: overwrite, no history.</li>
<li><b>2</b>: new row per change with valid_from/valid_to/is_current and a new surrogate key; full history.</li>
<li><b>3</b>: a "previous value" column; limited history.</li>
<li><b>4</b>: current table plus a separate history table.</li>
<li><b>6</b>: 1+2+3 hybrid: SCD2 rows that also carry the current value.</li></ul>`,{l:'M',core:1});
K(DM,'Surrogate key vs natural (business) key?',
`<p>A natural key comes from the source (customer_id, email). A surrogate key is a warehouse-generated id (identity, sequence or hash). Surrogates are needed for SCD2 (many rows per natural key), insulate the warehouse from source key changes and merge keys from several sources. Hash keys (md5 of the natural key) are deterministic, so parallel loads don't need a central sequence.</p>`,{l:'M',core:1});
K(DM,'Degenerate, junk and role-playing dimensions?',
`<p><b>Degenerate</b>: a dimension key with no dimension table, stored on the fact (order number). <b>Junk</b>: one small dimension combining low-cardinality flags (is_gift, payment_type) to keep the fact narrow. <b>Role-playing</b>: one dimension used several times with different meanings (dim_date as order_date, ship_date, delivery_date).</p>`,{l:'M'});
K(DM,'What is a conformed dimension?',
`<p>A dimension shared with the same keys and attributes across several fact tables or data marts (dim_date, dim_customer), so metrics from different processes can be compared and drilled across. It's the backbone of Kimball's bus architecture.</p>`,{l:'M'});
K(DM,'How do you handle a many-to-many relationship in a star schema?',
`<p>With a <b>bridge table</b> (e.g. account ↔ customer) between the fact and the dimension, often with a weighting factor so measures can be allocated without double counting. Alternatively, model at a finer grain so the relationship becomes one-to-many.</p>`,{l:'H'});
K(DM,'Kimball vs Inmon vs Data Vault vs Medallion?',
`<p><b>Kimball</b>: bottom-up dimensional marts with conformed dimensions. <b>Inmon</b>: a normalised enterprise warehouse first, marts derived from it. <b>Data Vault</b>: hubs (keys), links (relationships), satellites (history) for auditable, insert-only integration of many sources. <b>Medallion</b>: bronze (raw), silver (cleaned, conformed), gold (business-ready) layers in a lakehouse. They combine: e.g. medallion layers on S3/Iceberg with a Kimball star in gold/Redshift.</p>`,{l:'M',core:1});
K(DM,'How do you handle late-arriving dimensions and late-arriving facts?',
`<p><b>Late dimension</b> (a fact arrives before its customer exists): insert an <i>inferred member</i> (placeholder dimension row with the natural key) so the fact gets a surrogate key, and update it when the real record arrives. <b>Late fact</b> (an old event arrives today): look up the dimension version valid at the <i>event</i> time (point-in-time join), and load it into the right partition; design loads to reprocess a lookback window.</p>`,{l:'H',core:1});
K(DM,'One big table (OBT) vs star schema?',
`<p>OBT pre-joins everything into one wide table: simple for analysts and fast on columnar engines, but duplicates dimension data, makes SCD changes expensive to apply, and can drift between tables. A common compromise: model a star in silver/gold and publish OBT views or tables for specific dashboards.</p>`,{l:'M'});
K(DM,'What is an accumulating snapshot and how do you load it?',
`<p>One row per process instance (an order) with milestone dates and durations that are updated as the process advances. Loads are MERGE/upserts on the process key, filling in the new milestone columns. Useful for lag metrics like "order to delivery time".</p>`,{l:'H'});

/* ---------- Scenarios ---------- */
K(SC,'A query that ran in 2 minutes now takes 40. How do you investigate?',
`<ol><li>Is it the query or the system? Check concurrency, queueing, locks, recent deploys.</li>
<li>Did the data change? Row counts, skew, a new partition with many small files, a join key that suddenly has many duplicates (fan-out).</li>
<li>Did the plan change? Compare EXPLAIN now vs before; stale statistics (ANALYZE), a dropped index, a changed sort/dist key.</li>
<li>Fix the cause (stats, compaction, dedupe, rewrite), then add a guard: runtime alarms and a row-count check on the join output.</li></ol>`,{l:'M',core:1});
K(SC,'Design an incremental pipeline from RDS PostgreSQL to Redshift.',
`<ul><li><b>Capture</b>: AWS DMS full load + CDC (logical replication) to S3 as Parquet, or Aurora zero-ETL straight into Redshift, or a Glue JDBC job with a watermark column for simple cases.</li>
<li><b>Land</b>: S3 raw zone partitioned by load date; Iceberg if you want MERGE in the lake.</li>
<li><b>Transform</b>: dedupe to the latest change per key (ROW_NUMBER by commit timestamp/LSN), apply deletes.</li>
<li><b>Load</b>: COPY to a staging table, MERGE into target, all in one transaction; update the watermark after commit.</li>
<li><b>Operate</b>: Step Functions or MWAA, retries that are idempotent, DQ checks (counts and sums vs source), CloudWatch alarms.</li></ul>`,{l:'H',core:1});
K(SC,'How do you make a pipeline idempotent?',
`<p>Re-running any step with the same input must give the same result. Techniques: overwrite whole partitions (delete-then-insert or INSERT OVERWRITE) instead of appending; MERGE on keys; dedupe with deterministic tie-breakers; track processed files (Glue bookmarks, a manifest table); make side effects (emails, API calls) conditional on state. Then retries in Step Functions/Airflow are safe.</p>`,{l:'M',core:1});
K(SC,'How do you backfill two years of data without breaking production?',
`<p>Parameterise the job by date range; process in chunks (a month at a time) into the same partitions with overwrite semantics; run in a separate queue/workgroup with lower priority or off-peak; validate each chunk with counts and sums against the source; for Iceberg, write to a branch or staging table and swap or fast-forward when verified; keep the daily job running for current data.</p>`,{l:'H'});
K(SC,'Athena vs Redshift — when do you use which?',
`<p><b>Athena</b>: ad-hoc and exploratory queries over the lake, infrequent workloads, pay-per-scan, no infrastructure. <b>Redshift</b>: high-concurrency BI dashboards, complex joins on modelled data, consistent low latency, heavy repeated workloads, workload management. Many architectures use both: the lake (S3 + Iceberg + Glue Catalog) as the source of truth, Redshift for the gold/serving layer, Spectrum or data sharing to bridge.</p>`,{l:'M',core:1});
K(SC,'How do you test SQL transformations?',
`<p>Unit-test logic on small fixture tables with expected outputs (dbt unit tests, pytest against a local Postgres or DuckDB); data tests on real outputs (not null, unique, accepted values, relationships, row-count deltas); reconciliation against the source; compare a new version's output with the old one (EXCEPT diff) before switching; run all of it in CI on every pull request.</p>`,{l:'M',core:1});
K(SC,'How do you join a 2-billion-row fact with a 50-million-row dimension efficiently?',
`<p>Redshift: distribute both on the join key (co-located join), sort on the filter column, filter early and project only needed columns, check EXPLAIN for DS_DIST_NONE. Spark/Glue: filter and select first; if the dimension is small after filtering, broadcast it; otherwise ensure both sides are partitioned/bucketed on the key and handle skew (AQE skew join, salting hot keys). Athena: filter partitions on the fact and put the larger table on the left.</p>`,{l:'H',core:1});
K(SC,'Duplicates appeared in a Redshift fact table after a retry. What happened and how do you fix and prevent it?',
`<p>The load appended the same batch twice (the first attempt committed but the orchestrator saw a timeout). Fix: identify duplicates by business key (ROW_NUMBER) and rebuild the affected partitions or delete extra rows in a transaction. Prevent: MERGE or delete-then-insert by batch/partition, a batch id column with a uniqueness check, and a DQ check that fails the run on duplicate keys.</p>`,{l:'M',core:1});
K(SC,'How do you swap a Redshift table with zero downtime during a full reload?',
`<p>Load into <code>t_new</code>, validate, then in one transaction: <code>ALTER TABLE t RENAME TO t_old; ALTER TABLE t_new RENAME TO t;</code> and drop t_old later. Use late-binding views on top so dependent views don't break. Alternatively keep the table and do DELETE + INSERT in one transaction (readers see the old snapshot until commit).</p>`,{l:'M'});
K(SC,'How would you design data quality checks for a lakehouse?',
`<p>Layered checks: schema/contract checks at ingestion (Glue Schema Registry, Glue DQ on bronze), constraint checks in silver (not null, unique keys, referential integrity, accepted values), business checks in gold (totals reconcile with source, metric ranges, freshness, volume anomalies). Store results in a table, fail or quarantine bad batches (write to a quarantine prefix), alert via SNS, and show trends in a dashboard.</p>`,{l:'H',core:1});
K(SC,'Explain how you would handle late-arriving events in a daily partitioned table.',
`<p>Partition by event date, not load date, and reprocess a lookback window (e.g. the last 3 days) on every run with overwrite/MERGE semantics; or keep both event_date and ingest_date and let reports use event_date. Downstream aggregates must also recompute the affected days. In streaming, use watermarks to bound how late data can be.</p>`,{l:'M',core:1});
K(SC,'How do you migrate SQL Server / Oracle workloads to Redshift?',
`<p>Assess with the AWS Schema Conversion Tool (SCT) for DDL and code conversion; move data with DMS (full load + CDC) or extract to S3 and COPY; redesign rather than lift-and-shift: dist/sort keys, set-based ELT instead of row-by-row procedures, replace cursors and temp-table chains; validate by reconciling counts and sums per table and comparing report outputs; run in parallel before cut-over.</p>`,{l:'H'});
K(SC,'How do you protect PII in your pipelines?',
`<p>Classify columns (Macie for S3 discovery); minimise what you ingest; encrypt with KMS; mask or tokenise PII in silver/gold (hash with salt, or keep a vault table); restrict access with Lake Formation column/row filters and Redshift masking policies; never write PII to logs; delete according to retention rules (Iceberg deletes + snapshot expiry).</p>`,{l:'M'});
K(SC,'A daily Glue job writes thousands of tiny Parquet files. Why is that bad and how do you fix it?',
`<p>Each file adds S3 request and planning overhead, so Athena, Spectrum and Spark slow down and cost more. Causes: too many partitions × too many Spark tasks, or streaming micro-batches. Fix: <code>coalesce</code>/<code>repartition</code> by the partition column before writing, target 128–512 MB files, enable Glue's groupFiles for reads, and for Iceberg tables schedule compaction (rewrite_data_files / Athena OPTIMIZE) or use S3 Tables' automatic compaction.</p>`,{l:'M',core:1});

module.exports={};
