const {P,Q}=require('./lib');

/* ---------------- Recursive ---------------- */
P('recursive','Recursive CTEs & hierarchies','↳',
`<p>A recursive CTE has an <b>anchor</b> query (the starting rows) and a <b>recursive</b> query that joins back to the CTE, repeated until it returns no new rows.</p>
<ul>
<li>Use it for org charts, bill of materials, folder trees, pipeline DAG dependencies, and generating sequences.</li>
<li>Carry extra columns along: <code>level + 1</code>, <code>path || '>' || name</code>.</li>
<li>Guard against cycles: track the path and stop if a node is already in it (Postgres 14+ also has a <code>CYCLE</code> clause).</li>
<li>UNION (not UNION ALL) removes duplicate rows and can stop simple cycles, at the cost of a dedupe each step.</li>
</ul>`,
`WITH RECURSIVE tree AS (
  SELECT id, parent_id, name, 1 AS level, name::text AS path
  FROM t WHERE parent_id IS NULL                 -- anchor
  UNION ALL
  SELECT c.id, c.parent_id, c.name, tree.level + 1, tree.path || ' > ' || c.name
  FROM t c JOIN tree ON c.parent_id = tree.id    -- recursive step
)
SELECT * FROM tree;`,
['hierarchy','all reports under','chain of managers','dependencies','levels','path']);

Q({id:'org-chart',p:'recursive',l:'M',core:1,t:'Everyone who reports to Ravi (directly or indirectly)',
ask:`List every employee in Ravi's reporting tree, with their level below Ravi.`,
tables:['employees'],
hints:['Anchor: Ravi\'s direct reports.','Recursive step: employees whose manager is in the CTE.'],
steps:[
['Answer',`WITH RECURSIVE reports AS (
  SELECT emp_id, name, manager_id, 1 AS level
  FROM employees
  WHERE manager_id = (SELECT emp_id FROM employees WHERE name = 'Ravi')
  UNION ALL
  SELECT e.emp_id, e.name, e.manager_id, r.level + 1
  FROM employees e
  JOIN reports r ON e.manager_id = r.emp_id)
SELECT name, level FROM reports ORDER BY level, name;`,'Meena and Kiran report directly; Arjun reports to Meena, so level 2.']],
ord:1,
say:`"Anchor on the direct reports, then repeatedly join employees whose manager is already in the set. The level column tells me depth. On a big HR table I'd add a depth limit as a safety net."`,
dial:{rs:'WITH RECURSIVE is supported.',ath:'WITH RECURSIVE is supported in Trino (with a recursion depth limit, default 10).',sp:'No recursive CTE in Spark SQL before 4.0; loop in PySpark or use GraphFrames.'},
trap:'Anchoring on Ravi himself also returns Ravi at level 0, which may or may not be wanted.'});

Q({id:'org-path',p:'recursive',l:'M',core:1,t:'Full org chart with level and path from the CEO',
ask:`Show every employee with their level (CEO = 1) and the full management path like <code>Asha &gt; Ravi &gt; Meena</code>.`,
tables:['employees'],
hints:['Anchor: manager_id IS NULL.','Carry a text path and append the name at each step.'],
steps:[
['Answer',`WITH RECURSIVE org AS (
  SELECT emp_id, name, 1 AS level, name::text AS path
  FROM employees WHERE manager_id IS NULL
  UNION ALL
  SELECT e.emp_id, e.name, o.level + 1, o.path || ' > ' || e.name
  FROM employees e JOIN org o ON e.manager_id = o.emp_id)
SELECT level, name, path FROM org ORDER BY path;`,'Sorting by path prints the tree in depth-first order.']],
ord:1,
say:`"I carry level and path through the recursion. Sorting by the path gives a readable tree. The cast to text on the anchor matters, otherwise the recursive column type doesn't match."`,
dial:{rs:'Supported; cast the anchor path to VARCHAR(n) wide enough.',ath:'Supported.',sp:'Loop in PySpark.'},
trap:'Without ::text on the anchor, Postgres errors because the recursive term produces a longer type.'});

Q({id:'manager-chain',p:'recursive',l:'E',t:'Chain of managers above Farhan',
ask:`Walk <b>up</b> from Farhan to the CEO and list each manager with the number of steps up.`,
tables:['employees'],
hints:['Anchor: Farhan.','Recursive step joins the manager of the current row.'],
steps:[
['Answer',`WITH RECURSIVE up AS (
  SELECT emp_id, name, manager_id, 0 AS steps
  FROM employees WHERE name = 'Farhan'
  UNION ALL
  SELECT m.emp_id, m.name, m.manager_id, up.steps + 1
  FROM employees m JOIN up ON m.emp_id = up.manager_id)
SELECT steps, name FROM up WHERE steps > 0 ORDER BY steps;`,'Sanjay, then Priya, then Asha.']],
ord:1,
say:`"Same recursion, opposite direction: join on m.emp_id = current.manager_id. It stops when the CEO's manager_id is NULL."`,
dial:{rs:'Supported.',ath:'Supported.',sp:'Loop.'},
trap:'Data errors (an employee who is their own manager) cause infinite loops; add a steps &lt; 20 guard.'});

Q({id:'upstream-deps',p:'recursive',l:'M',core:1,t:'All upstream dependencies of a pipeline job',
ask:`<code>pipeline_deps(job, depends_on)</code> is a DAG. List every job that <b>rpt_revenue</b> depends on, directly or indirectly, with its distance.`,
tables:['pipeline_deps'],
hints:['Anchor: direct dependencies of rpt_revenue.','A job can be reached by two paths (stg_customers); keep the shortest distance.'],
steps:[
['Walk the DAG',`WITH RECURSIVE up AS (
  SELECT depends_on AS job, 1 AS distance
  FROM pipeline_deps WHERE job = 'rpt_revenue'
  UNION ALL
  SELECT d.depends_on, up.distance + 1
  FROM pipeline_deps d JOIN up ON d.job = up.job)
SELECT job, MIN(distance) AS distance
FROM up
GROUP BY job
ORDER BY distance, job;`,'stg_customers is reachable through fct_sales and through dim_customer; MIN keeps one row.']],
ord:1,
say:`"Walking a DAG upstream is a recursive CTE on the edge table. Diamonds produce duplicates, so I aggregate at the end. This is how you answer 'what breaks if raw_customers is late?' in the other direction."`,
dial:{rs:'Supported.',ath:'Supported (watch the depth limit).',sp:'GraphFrames or a loop.'},
trap:'UNION ALL with diamonds can explode on large graphs; use UNION or track visited nodes.'});

Q({id:'run-levels',p:'recursive',l:'H',t:'Run order: topological levels for the pipeline',
ask:`Assign each job a <b>level</b> so that every job runs after all of its dependencies: sources are level 0, and a job's level is 1 + the max level of its dependencies.`,
tables:['pipeline_deps'],
hints:['Collect all nodes (both columns).','Recursively compute the longest path from a source; level = MAX over paths.'],
steps:[
['Answer',`WITH RECURSIVE nodes AS (
  SELECT job AS n FROM pipeline_deps UNION SELECT depends_on FROM pipeline_deps),
walk AS (
  SELECT n AS job, 0 AS lvl
  FROM nodes WHERE n NOT IN (SELECT job FROM pipeline_deps)
  UNION ALL
  SELECT d.job, w.lvl + 1
  FROM pipeline_deps d JOIN walk w ON d.depends_on = w.job)
SELECT MAX(lvl) AS level, job
FROM walk
GROUP BY job
ORDER BY level, job;`,'Jobs in the same level can run in parallel. That\'s what Airflow or Step Functions Map would exploit.']],
ord:1,
say:`"A job's level is its longest path from a source. Recursively push levels down the edges, then take MAX per job. Equal levels can run in parallel. On big graphs I'd do this in Python with Kahn's algorithm instead."`,
dial:{rs:'Supported.',ath:'Supported.',sp:'Python/NetworkX or GraphFrames.'},
trap:'Using MIN instead of MAX would schedule rpt_revenue before dim_customer finishes.'});

Q({id:'gen-series-recursive',p:'recursive',l:'E',t:'Generate a date series without generate_series',
ask:`Generate the dates 1–7 March 2025 using a recursive CTE (useful where generate_series isn't available).`,
tables:[],
hints:['Anchor: the first date.','Add one day until you reach the end.'],
steps:[
['Answer',`WITH RECURSIVE d(day) AS (
  SELECT DATE '2025-03-01'
  UNION ALL
  SELECT (day + 1)::date FROM d WHERE day < DATE '2025-03-07')
SELECT day, to_char(day, 'Dy') AS weekday FROM d;`,'The WHERE in the recursive part is the stop condition.']],
ord:1,
say:`"In Redshift, generate_series only runs on the leader node, so a recursive CTE or a permanent calendar table is the usual way to get a date spine."`,
dial:{rs:'Works (WITH RECURSIVE); better still, keep a dim_date table.',ath:'Use sequence() instead.',sp:'sequence() + explode.'},
trap:'Forgetting the stop condition loops until the engine\'s recursion limit.'});

/* ---------------- Recon & DQ ---------------- */
P('recon','Reconciliation & data quality','✓',
`<p>Senior DE interviews always ask "how do you know the load is correct?". Answer with SQL checks you can schedule.</p>
<ul>
<li><b>Source vs target</b>: row counts, sums of key measures, and a key-level diff with FULL OUTER JOIN (missing, extra, changed).</li>
<li><b>EXCEPT</b> both ways is the fastest way to see differing rows (it treats NULLs as equal).</li>
<li><b>Constraint-style checks</b>: not-null, unique, accepted values, referential integrity (orphans), ranges, freshness.</li>
<li><b>Anomaly checks</b>: row counts vs a trailing average, zero-row "successes".</li>
<li>Return one row per check with a PASS/FAIL so Step Functions, Airflow or Glue Data Quality can gate the pipeline.</li>
</ul>`,
`SELECT COALESCE(s.id, t.id) AS id,
       CASE WHEN t.id IS NULL THEN 'missing_in_target'
            WHEN s.id IS NULL THEN 'extra_in_target'
            WHEN (s.a, s.b) IS DISTINCT FROM (t.a, t.b) THEN 'changed'
       END AS issue
FROM source s
FULL OUTER JOIN target t ON t.id = s.id
WHERE t.id IS NULL OR s.id IS NULL OR (s.a, s.b) IS DISTINCT FROM (t.a, t.b);`,
['reconcile','compare source and target','mismatch','data quality','orphans','freshness','anomaly']);

Q({id:'recon-diff',p:'recon',l:'M',core:1,t:'Source vs target: missing, extra and changed rows',
ask:`Compare <code>orders</code> (source) with <code>tgt_orders</code> (target). Return each order_id that is missing in the target, extra in the target, or has a different amount or status.`,
tables:['orders','tgt_orders'],
hints:['FULL OUTER JOIN on the key.','Row comparison with IS DISTINCT FROM is NULL-safe.'],
steps:[
['Answer',`SELECT COALESCE(s.order_id, t.order_id) AS order_id,
       CASE WHEN t.order_id IS NULL THEN 'missing_in_target'
            WHEN s.order_id IS NULL THEN 'extra_in_target'
            ELSE 'changed' END AS issue,
       s.amount AS src_amount, t.amount AS tgt_amount,
       s.status AS src_status, t.status AS tgt_status
FROM orders s
FULL OUTER JOIN tgt_orders t ON t.order_id = s.order_id
WHERE t.order_id IS NULL
   OR s.order_id IS NULL
   OR (s.amount, s.status) IS DISTINCT FROM (t.amount, t.status)
ORDER BY order_id;`,'110 has a different amount, 112 a different status, 124 never arrived and 125 shouldn\'t be there.']],
ord:1,
say:`"FULL OUTER JOIN on the key classifies every difference in one pass. Before that I'd run cheap aggregate checks (counts and sums per day); only if they differ do I run the key-level diff, because it's more expensive."`,
dial:{rs:'Same (use explicit NULL-safe comparisons if IS DISTINCT FROM is unavailable).',ath:'Same; for Iceberg tables you can also diff two snapshots with time travel.',sp:'Full outer join, or <code>exceptAll</code> both ways.'},
trap:'Comparing <code>s.amount &lt;&gt; t.amount</code> misses rows where one side is NULL.'});

Q({id:'except-diff',p:'recon',l:'E',core:1,t:'Quick diff with EXCEPT both ways',
ask:`Show rows in source but not target, and rows in target but not source, using EXCEPT.`,
tables:['orders','tgt_orders'],
hints:['EXCEPT compares whole rows and treats NULLs as equal.','Tag each side with a label and UNION ALL them.'],
steps:[
['Answer',`(SELECT 'only_in_source' AS side, * FROM (SELECT * FROM orders EXCEPT SELECT * FROM tgt_orders) a)
UNION ALL
(SELECT 'only_in_target', * FROM (SELECT * FROM tgt_orders EXCEPT SELECT * FROM orders) b)
ORDER BY order_id, side;`,'A changed row appears on both sides: the old version on one, the new on the other.']],
ord:1,
say:`"EXCEPT is a quick whole-row diff and is NULL-safe. It doesn't tell me which column changed, so for a report I'd follow up with the FULL OUTER JOIN version. EXCEPT also de-duplicates; EXCEPT ALL keeps duplicate counts."`,
dial:{rs:'EXCEPT / MINUS supported.',ath:'EXCEPT supported (EXCEPT ALL in newer Trino).',sp:'<code>subtract()</code> (distinct) or <code>exceptAll()</code>.'},
trap:'Column order matters: EXCEPT matches by position, not by name.'});

Q({id:'dq-checks',p:'recon',l:'M',core:1,t:'One query, many data-quality checks',
ask:`Write a single query over <code>customers</code> that returns one row per check: <b>null email</b>, <b>duplicate email</b>, <b>null city</b>, and <b>future signup date</b> (as of 2025-06-30), with failing row counts and PASS/FAIL.`,
tables:['customers'],
hints:['Compute each count in one scan with FILTER / CASE.','Unpivot the counts into rows with LATERAL VALUES.'],
steps:[
['Answer',`WITH m AS (
  SELECT COUNT(*) FILTER (WHERE email IS NULL)                     AS null_email,
         COUNT(*) - COUNT(DISTINCT LOWER(email)) - COUNT(*) FILTER (WHERE email IS NULL) AS dup_email,
         COUNT(*) FILTER (WHERE city IS NULL)                      AS null_city,
         COUNT(*) FILTER (WHERE signup_date > DATE '2025-06-30')   AS future_signup
  FROM customers)
SELECT c.check_name, c.failing_rows,
       CASE WHEN c.failing_rows = 0 THEN 'PASS' ELSE 'FAIL' END AS result
FROM m
CROSS JOIN LATERAL (VALUES
  ('email not null',     m.null_email),
  ('email unique',       m.dup_email),
  ('city not null',      m.null_city),
  ('signup not in future', m.future_signup)) AS c(check_name, failing_rows);`,'One table scan, one row per check. A pipeline can fail the load if any row says FAIL.']],
ord:1,
say:`"I compute every metric in one pass and unpivot to one row per check so it's easy to store in a DQ results table and alert on. In AWS I'd mirror these as Glue Data Quality (DQDL) rules or dbt tests, and gate the Step Functions state on the result."`,
dial:{rs:'SUM(CASE…) instead of FILTER; UNION ALL instead of LATERAL VALUES.',ath:'FILTER works; unpivot with UNNEST of arrays.',sp:'Deequ / Glue DQ, or the same SQL.'},
trap:'COUNT(DISTINCT LOWER(email)) ignores NULLs, so subtract the NULL count or duplicates are overstated.'});

Q({id:'orphans',p:'recon',l:'E',t:'Referential integrity: orphan check that returns PASS/FAIL',
ask:`Check that every <code>order_items.order_id</code> exists in <code>orders</code> and every <code>orders.customer_id</code> exists in <code>customers</code>. Return one row per check with the orphan count.`,
tables:['order_items','orders','customers'],
hints:['Anti-join each child to its parent.','Analytic warehouses (Redshift) don\'t enforce foreign keys, so this check matters.'],
steps:[
['Answer',`SELECT 'order_items → orders' AS check_name,
       COUNT(*) AS orphans
FROM order_items i
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = i.order_id)
UNION ALL
SELECT 'orders → customers',
       COUNT(*)
FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id);`,'Both zero: the data is consistent. An empty result is a PASS, so return counts rather than rows.']],
ord:1,
say:`"Redshift accepts PRIMARY KEY and FOREIGN KEY definitions but doesn't enforce them; the planner even trusts them. So I run orphan and uniqueness checks after every load, otherwise wrong constraints can produce wrong query results."`,
dial:{rs:'Constraints are informational only. Checks are essential.',ath:'No constraints at all on S3 tables.',sp:'No constraints; use checks.'},
trap:'Returning orphan rows instead of counts makes a passing check look like "no output", which is easy to misread.'});

Q({id:'volume-anomaly',p:'recon',l:'H',core:1,t:'Row-count anomaly vs a trailing average',
ask:`For each <b>successful</b> job run, compare rows_written with the average of that job's previous 3 successful runs. Flag runs that are below 50% of that average, or that wrote 0 rows.`,
tables:['job_runs'],
hints:['Filter to SUCCEEDED first, then AVG over ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING.','A zero-row success is the most dangerous kind of failure.'],
steps:[
['Answer',`WITH s AS (
  SELECT job_name, run_id, start_ts::date AS run_date, rows_written,
         AVG(rows_written) OVER (PARTITION BY job_name ORDER BY start_ts
                                 ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS trailing_avg
  FROM job_runs
  WHERE status = 'SUCCEEDED')
SELECT job_name, run_date, rows_written, ROUND(trailing_avg) AS trailing_avg,
       CASE WHEN rows_written = 0 THEN 'ZERO_ROWS'
            WHEN rows_written < 0.5 * trailing_avg THEN 'LOW_VOLUME'
            ELSE 'OK' END AS flag
FROM s
ORDER BY job_name, run_date;`,'glue_customers on 7 March "succeeded" with 0 rows. That\'s the alert that matters.']],
ord:1,
say:`"Status codes lie: a job can succeed and write nothing. I compare volume with a trailing window of previous good runs, excluding the current run from the average. Thresholds would come from history, maybe a z-score over 30 days."`,
dial:{rs:'Same (explicit frame required anyway).',ath:'Same.',sp:'Same.'},
trap:'Including the current row in the average dampens exactly the drop you\'re trying to catch.'});

Q({id:'freshness',p:'recon',l:'M',t:'Latest partition and freshness per dataset',
ask:`From <code>s3_objects</code>, find each dataset's latest <code>dt=</code> partition, its newest file time, and how many hours old it is as of <b>2025-03-02 06:00</b>. Flag anything older than 4 hours.`,
tables:['s3_objects'],
hints:['Dataset = the second path segment: split_part(key, \'/\', 2).','Extract dt with substring and a regex.'],
steps:[
['Answer',`WITH f AS (
  SELECT split_part(key, '/', 2) AS dataset,
         substring(key FROM 'dt=([0-9-]+)')::date AS dt,
         last_modified
  FROM s3_objects)
SELECT dataset, MAX(dt) AS latest_partition, MAX(last_modified) AS newest_file,
       ROUND(EXTRACT(EPOCH FROM TIMESTAMP '2025-03-02 06:00' - MAX(last_modified)) / 3600, 1) AS hours_old,
       CASE WHEN TIMESTAMP '2025-03-02 06:00' - MAX(last_modified) > INTERVAL '4 hours'
            THEN 'STALE' ELSE 'FRESH' END AS status
FROM f
GROUP BY dataset
ORDER BY dataset;`,'All three landed within 4 hours of the check. customers would turn STALE at 06:31.']],
ord:1,
say:`"Freshness is MAX(timestamp) vs an SLA. In AWS, the same query can run over S3 Inventory in Athena, or I'd emit a metric from the loader into CloudWatch and alarm on it."`,
dial:{rs:'<code>SPLIT_PART</code>, <code>REGEXP_SUBSTR(key, \'dt=([0-9-]+)\', 1, 1, \'e\')</code>.',ath:'<code>split_part</code>, <code>regexp_extract(key, \'dt=([0-9-]+)\', 1)</code>; or the hidden <code>"$path"</code> column on a table.',sp:'<code>split</code>, <code>regexp_extract</code>, <code>input_file_name()</code>.'},
trap:'Using the partition date alone misses a partition that exists but stopped receiving files.'});

/* ---------------- Metrics ---------------- */
P('metrics','Retention, cohorts & metrics','◔',
`<p>Product and business metrics: cohorts, retention, new vs returning, repeat rate, basket analysis, Pareto. Most are a <b>first-event CTE</b> joined back to activity.</p>
<ul>
<li>Cohort = the period of a user's first event (signup or first order).</li>
<li>Months since start: <code>(EXTRACT(YEAR FROM age(m, c)) * 12 + EXTRACT(MONTH FROM age(m, c)))</code>, or <code>(year*12+month)</code> differences.</li>
<li>Retention % = active users in cohort at month N / cohort size.</li>
<li>Basket pairs: self join order items on the same order with <code>a.product_id &lt; b.product_id</code>.</li>
</ul>`,
`WITH first_month AS (
  SELECT user_id, date_trunc('month', MIN(ts)) AS cohort FROM activity GROUP BY user_id),
act AS (
  SELECT DISTINCT user_id, date_trunc('month', ts) AS m FROM activity)
SELECT f.cohort,
       (EXTRACT(YEAR FROM a.m)*12 + EXTRACT(MONTH FROM a.m))
     - (EXTRACT(YEAR FROM f.cohort)*12 + EXTRACT(MONTH FROM f.cohort)) AS month_n,
       COUNT(*) AS users
FROM first_month f JOIN act a USING (user_id)
GROUP BY 1, 2;`,
['cohort','retention','new vs returning','repeat rate','bought together','80% of revenue','churn']);

Q({id:'cohort-retention',p:'metrics',l:'H',core:1,t:'Monthly cohort retention table',
ask:`Cohort = month of a customer's first order. For each cohort, show cohort size and how many customers ordered again in month 1, 2 and 3 after their first month (any status).`,
tables:['orders'],
hints:['First-order month per customer.','Distinct (customer, active month) pairs; compute month_n; pivot month_n 0..3.'],
steps:[
['Cohort and month number',`WITH f AS (
  SELECT customer_id, date_trunc('month', MIN(order_date))::date AS cohort
  FROM orders GROUP BY customer_id),
a AS (
  SELECT DISTINCT customer_id, date_trunc('month', order_date)::date AS m FROM orders)
SELECT f.cohort, a.customer_id, a.m,
       (EXTRACT(YEAR FROM a.m) * 12 + EXTRACT(MONTH FROM a.m))
     - (EXTRACT(YEAR FROM f.cohort) * 12 + EXTRACT(MONTH FROM f.cohort)) AS month_n
FROM f JOIN a USING (customer_id)
WHERE f.cohort = DATE '2025-01-01'
ORDER BY a.customer_id, a.m;`,'January cohort, one row per active month.'],
['Pivot to a retention table',`WITH f AS (
  SELECT customer_id, date_trunc('month', MIN(order_date))::date AS cohort
  FROM orders GROUP BY customer_id),
a AS (
  SELECT DISTINCT customer_id, date_trunc('month', order_date)::date AS m FROM orders),
x AS (
  SELECT f.cohort, a.customer_id,
         (EXTRACT(YEAR FROM a.m) * 12 + EXTRACT(MONTH FROM a.m))
       - (EXTRACT(YEAR FROM f.cohort) * 12 + EXTRACT(MONTH FROM f.cohort)) AS month_n
  FROM f JOIN a USING (customer_id))
SELECT to_char(cohort, 'YYYY-MM') AS cohort,
       COUNT(*) FILTER (WHERE month_n = 0) AS size,
       COUNT(*) FILTER (WHERE month_n = 1) AS m1,
       COUNT(*) FILTER (WHERE month_n = 2) AS m2,
       COUNT(*) FILTER (WHERE month_n = 3) AS m3,
       ROUND(100.0 * COUNT(*) FILTER (WHERE month_n = 1) / COUNT(*) FILTER (WHERE month_n = 0), 0) AS m1_pct
FROM x
GROUP BY cohort
ORDER BY cohort;`,'All 4 January customers came back in February; 3 were still ordering in months 2 and 3.']],
ord:1,
say:`"Three steps: each customer's cohort, distinct active months, and the month offset. Then pivot offsets into columns. I'd show percentages in the BI layer and keep the long format in the table."`,
dial:{rs:'<code>DATEDIFF(month, cohort, m)</code>.',ath:'<code>date_diff(\'month\', cohort, m)</code>.',sp:'<code>months_between</code> (fractional) or year*12+month.'},
trap:'Counting orders instead of distinct customers per month inflates retention.'});

Q({id:'new-vs-returning',p:'metrics',l:'M',core:1,t:'New vs returning customers per month',
ask:`For each month, count customers who ordered for the first time (<b>new</b>) and those who had ordered before (<b>returning</b>).`,
tables:['orders'],
hints:['Compare each active month with the customer\'s first month.'],
steps:[
['Answer',`WITH a AS (
  SELECT DISTINCT customer_id, date_trunc('month', order_date)::date AS m FROM orders),
f AS (
  SELECT customer_id, MIN(m) AS first_m FROM a GROUP BY customer_id)
SELECT to_char(a.m, 'YYYY-MM') AS month,
       COUNT(*) FILTER (WHERE a.m = f.first_m) AS new_customers,
       COUNT(*) FILTER (WHERE a.m > f.first_m) AS returning_customers
FROM a JOIN f USING (customer_id)
GROUP BY a.m
ORDER BY a.m;`,'March: 2 new (Gita, Hari) and 5 returning.']],
ord:1,
say:`"Reduce to distinct customer-months, find each customer's first month, then classify. The same shape gives reactivated customers if I also check the previous month with LAG."`,
dial:{rs:'SUM(CASE…).',ath:'Same.',sp:'Same.'},
trap:'Comparing with signup_date instead of first order counts sign-ups who never bought as "returning" later.'});

Q({id:'repeat-rate',p:'metrics',l:'E',t:'Repeat purchase rate',
ask:`What share of customers with at least one delivered order have <b>two or more</b> delivered orders?`,
tables:['orders'],
hints:['Count orders per customer, then average a flag.'],
steps:[
['Answer',`SELECT COUNT(*) AS buyers,
       COUNT(*) FILTER (WHERE n >= 2) AS repeat_buyers,
       ROUND(100.0 * COUNT(*) FILTER (WHERE n >= 2) / COUNT(*), 1) AS repeat_rate_pct
FROM (SELECT customer_id, COUNT(*) AS n
      FROM orders WHERE status = 'delivered'
      GROUP BY customer_id) c;`,'6 of 8 buyers came back.']],
say:`"Two levels: orders per customer, then the share with two or more. I'd confirm the definition: delivered only, and over what time window."`,
dial:{rs:'SUM(CASE…).',ath:'count_if(n >= 2).',sp:'Same.'},
trap:'Using COUNT(DISTINCT customer_id) on all orders includes customers whose only order was cancelled.'});

Q({id:'bought-together',p:'metrics',l:'M',core:1,t:'Products frequently bought together',
ask:`Find product pairs that appear in the same order, with how many orders contain both. Top pairs first.`,
tables:['order_items','products'],
hints:['Self join order_items on order_id.','a.product_id &lt; b.product_id gives each pair once.'],
steps:[
['Answer',`SELECT pa.name AS product_a, pb.name AS product_b, COUNT(*) AS orders_together
FROM order_items a
JOIN order_items b ON b.order_id = a.order_id AND a.product_id < b.product_id
JOIN products pa ON pa.product_id = a.product_id
JOIN products pb ON pb.product_id = b.product_id
GROUP BY pa.name, pb.name
HAVING COUNT(*) >= 2
ORDER BY orders_together DESC, product_a;`,'Headphones + Charger appear together in 5 orders.']],
ord:1,
say:`"Self join on order to make pairs, with a less-than to avoid duplicates and self-pairs. On real data the pair count grows with basket size squared, so I'd filter to frequent items first or use Spark's FP-Growth."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same, or <code>pyspark.ml.fpm.FPGrowth</code>.'},
trap:'Without a.product_id &lt; b.product_id you get (A,B), (B,A) and (A,A).'});

Q({id:'pareto',p:'metrics',l:'M',t:'Customers who make up 80% of revenue',
ask:`Rank customers by delivered revenue and return the smallest set of top customers whose cumulative share reaches <b>80%</b>.`,
tables:['orders','customers'],
hints:['Running SUM over revenue DESC divided by the total.','Keep rows whose cumulative share <i>before</i> them is below 80%.'],
steps:[
['Answer',`WITH r AS (
  SELECT c.name, SUM(o.amount) AS revenue
  FROM orders o JOIN customers c USING (customer_id)
  WHERE o.status = 'delivered'
  GROUP BY c.name),
cum AS (
  SELECT name, revenue,
         SUM(revenue) OVER (ORDER BY revenue DESC, name ROWS UNBOUNDED PRECEDING) / SUM(revenue) OVER () AS cum_share
  FROM r)
SELECT name, revenue, ROUND(100 * cum_share, 1) AS cum_pct
FROM cum
WHERE cum_share - revenue / (SELECT SUM(revenue) FROM r) < 0.8
ORDER BY revenue DESC;`,'Gita pushes the running share past 80%, so the set is four customers.']],
ord:1,
say:`"Running share of revenue, sorted descending. The trick is including the customer who crosses the line: keep rows whose share before them was under 80%."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same.'},
trap:'Filtering cum_share &lt;= 0.8 drops the customer who crosses 80%, so the set falls short.'});

Q({id:'churned',p:'metrics',l:'M',t:'Churned and reactivated customers',
ask:`Customers who ordered in <b>February</b> but not in <b>March</b> (churned in March), and customers who skipped March but came back in <b>April</b> (reactivated).`,
tables:['orders'],
hints:['Build the set of customers per month.','EXCEPT / NOT EXISTS between months.'],
steps:[
['Churned in March',`SELECT customer_id FROM orders WHERE order_date >= '2025-02-01' AND order_date < '2025-03-01'
EXCEPT
SELECT customer_id FROM orders WHERE order_date >= '2025-03-01' AND order_date < '2025-04-01'
ORDER BY 1;`,'Deepa (4) ordered in Feb but not in March.'],
['Reactivated in April',`SELECT DISTINCT a.customer_id
FROM orders a
WHERE a.order_date >= '2025-04-01' AND a.order_date < '2025-05-01'
  AND NOT EXISTS (SELECT 1 FROM orders m WHERE m.customer_id = a.customer_id
                  AND m.order_date >= '2025-03-01' AND m.order_date < '2025-04-01')
  AND EXISTS (SELECT 1 FROM orders p WHERE p.customer_id = a.customer_id
              AND p.order_date < '2025-03-01')
ORDER BY 1;`,'Active before March, absent in March, back in April. Deepa churned in March and came back in April. Indu (9) is new in April, not reactivated, which the EXISTS check handles.']],
ord:1,
say:`"Set operations make month-to-month movement easy: EXCEPT for churn, and EXISTS/NOT EXISTS for reactivation. For a full picture I'd build a monthly status table (new, retained, churned, reactivated) with LAG."`,
dial:{rs:'EXCEPT or MINUS.',ath:'EXCEPT.',sp:'<code>subtract</code>/<code>left_anti</code> join.'},
trap:'Using NOT IN on a column that can be NULL breaks the churn query.'});

/* ---------------- JSON, arrays, strings ---------------- */
P('semi','JSON, arrays & strings','{}',
`<p>Data engineers read raw API payloads, S3 keys and messy text. Know the Postgres operators and their Redshift/Athena/Spark equivalents.</p>
<div class="tw"><table><tr><th>Task</th><th>Postgres</th><th>Redshift</th><th>Athena (Trino)</th></tr>
<tr><td>Get a field</td><td><code>j-&gt;'user'-&gt;&gt;'id'</code></td><td>SUPER: <code>j.user.id</code></td><td><code>json_extract_scalar(j,'$.user.id')</code></td></tr>
<tr><td>Explode array</td><td><code>jsonb_array_elements(j-&gt;'items')</code></td><td><code>FROM t, t.j.items AS i</code></td><td><code>CROSS JOIN UNNEST(CAST(json_extract(j,'$.items') AS ARRAY(JSON)))</code></td></tr>
<tr><td>Split string</td><td><code>split_part</code>, <code>string_to_array</code></td><td><code>SPLIT_PART</code></td><td><code>split_part</code>, <code>split</code></td></tr>
<tr><td>Regex extract</td><td><code>substring(s FROM 're')</code></td><td><code>REGEXP_SUBSTR</code></td><td><code>regexp_extract</code></td></tr>
</table></div>
<p><code>-&gt;</code> returns JSON, <code>-&gt;&gt;</code> returns text. Cast after extracting: <code>(j-&gt;&gt;'qty')::int</code>.</p>`,
`SELECT e.id,
       e.payload->'user'->>'id'          AS user_id,
       (i->>'qty')::int * (i->>'price')::numeric AS line_amount
FROM api_events e
CROSS JOIN LATERAL jsonb_array_elements(e.payload->'items') AS i;`,
['JSON','nested','array','explode / flatten','parse','split','regex','S3 key']);

Q({id:'json-extract',p:'semi',l:'E',core:1,t:'Flatten fields from a JSON payload',
ask:`From <code>api_events.payload</code>, extract user id, country (default <b>'UNKNOWN'</b>), event, timestamp (as timestamptz), number of items and coupon.`,
tables:['api_events'],
hints:['-&gt; navigates, -&gt;&gt; returns text.','jsonb_array_length for the item count.'],
steps:[
['Answer',`SELECT id,
       payload->'user'->>'id'                          AS user_id,
       COALESCE(payload->'user'->>'country', 'UNKNOWN') AS country,
       payload->>'event'                               AS event,
       (payload->>'ts')::timestamptz                   AS event_ts,
       jsonb_array_length(payload->'items')            AS item_count,
       payload->>'coupon'                              AS coupon
FROM api_events
ORDER BY id;`,'Missing keys return NULL, not an error.']],
ord:1,
say:`"-> keeps JSON so I can keep navigating; ->> gives text, which I cast. Missing keys come back as NULL, so I COALESCE where the business wants a default. In Redshift I'd load this into a SUPER column and use dot notation."`,
dial:{rs:'SUPER: <code>payload.user.id</code>, <code>JSON_EXTRACT_PATH_TEXT(payload_varchar, \'user\', \'id\')</code> for VARCHAR JSON.',ath:'<code>json_extract_scalar(payload, \'$.user.id\')</code>, <code>json_array_length(json_extract(payload, \'$.items\'))</code>.',sp:'<code>get_json_object</code>, or <code>from_json</code> with a schema, then <code>col("user.id")</code>.'},
trap:'payload->\'user\'->\'id\' (single arrow at the end) returns "u1" with quotes, as JSON.'});

Q({id:'json-explode',p:'semi',l:'M',core:1,t:'Explode a JSON array and aggregate',
ask:`Explode each purchase's <code>items</code> array to one row per item and compute revenue per SKU.`,
tables:['api_events'],
hints:['jsonb_array_elements in a LATERAL join.','Event 3 has an empty array: CROSS JOIN drops it, LEFT JOIN LATERAL keeps it.'],
steps:[
['One row per item',`SELECT e.id, i->>'sku' AS sku, (i->>'qty')::int AS qty, (i->>'price')::numeric AS price
FROM api_events e
CROSS JOIN LATERAL jsonb_array_elements(e.payload->'items') AS i
ORDER BY e.id, sku;`,'Event 3 (empty items) produces no rows.'],
['Revenue per SKU',`SELECT i->>'sku' AS sku,
       SUM((i->>'qty')::int)                         AS units,
       SUM((i->>'qty')::int * (i->>'price')::numeric) AS revenue
FROM api_events e
CROSS JOIN LATERAL jsonb_array_elements(e.payload->'items') AS i
WHERE e.payload->>'event' = 'purchase'
GROUP BY 1
ORDER BY revenue DESC;`,'P3 leads with 900.']],
ord:1,
say:`"Exploding is a lateral join to a set-returning function. I'd mention that CROSS JOIN drops parents with empty arrays; if they must stay (for counts), use LEFT JOIN LATERAL … ON true."`,
dial:{rs:'<code>FROM api_events e, e.payload.items AS i</code> (SUPER, PartiQL).',ath:'<code>CROSS JOIN UNNEST(CAST(json_extract(payload, \'$.items\') AS ARRAY(ROW(sku VARCHAR, qty INT, price DOUBLE)))) AS t(sku, qty, price)</code>.',sp:'<code>explode(from_json(...))</code>; <code>explode_outer</code> keeps empty arrays.'},
trap:'Spark explode() drops rows with empty or NULL arrays; explode_outer keeps them.'});

Q({id:'parse-s3-keys',p:'semi',l:'E',core:1,t:'Parse S3 keys into dataset, partition and format',
ask:`From <code>s3_objects.key</code>, extract the zone (raw), dataset, <code>dt</code> partition as a date, optional hour, file name and format. Exclude <code>_SUCCESS</code> markers.`,
tables:['s3_objects'],
hints:['split_part(key, \'/\', n) for fixed positions.','Regex for dt= and hr= because hr is optional.'],
steps:[
['Answer',`SELECT split_part(key, '/', 1)                      AS zone,
       split_part(key, '/', 2)                      AS dataset,
       substring(key FROM 'dt=([0-9-]+)')::date     AS dt,
       substring(key FROM 'hr=([0-9]+)')::int       AS hr,
       regexp_replace(key, '^.*/', '')              AS file_name,
       substring(key FROM '\\.([a-z]+)(\\.gz)?$')     AS format,
       ROUND(size_bytes / 1048576.0, 1)             AS size_mb
FROM s3_objects
WHERE key NOT LIKE '%/\\_SUCCESS'
ORDER BY key;`,'Regexes handle the optional hr= segment, which fixed positions can\'t.']],
ord:1,
say:`"Fixed segments with split_part, optional or named ones with a regex. In Athena I'd often get the same from the table's partition columns and the "$path" pseudo-column instead of parsing."`,
dial:{rs:'SPLIT_PART, REGEXP_SUBSTR(key, \'dt=([0-9-]+)\', 1, 1, \'e\').',ath:'split_part, regexp_extract(key, \'dt=([0-9-]+)\', 1), element_at(split(key, \'/\'), -1).',sp:'split(key, "/")[1], regexp_extract, element_at(split(...), -1).'},
trap:'In LIKE, _ is a wildcard; escape it (\\_) to match a literal underscore.'});

Q({id:'small-files',p:'semi',l:'M',core:1,t:'Find small-file partitions to compact',
ask:`For each dataset partition (dataset + dt), count data files and their average size. Flag partitions with more than one file and an average under <b>64 MB</b> as compaction candidates.`,
tables:['s3_objects'],
hints:['Ignore zero-byte markers.','Group by dataset and partition.'],
steps:[
['Answer',`SELECT split_part(key, '/', 2) AS dataset,
       substring(key FROM 'dt=([0-9-]+)') AS dt,
       COUNT(*) AS files,
       ROUND(AVG(size_bytes) / 1048576.0, 1) AS avg_mb,
       CASE WHEN COUNT(*) > 1 AND AVG(size_bytes) < 64 * 1048576 THEN 'COMPACT' ELSE 'OK' END AS action
FROM s3_objects
WHERE size_bytes > 0
GROUP BY 1, 2
ORDER BY dataset, dt;`,'customers on 1 March (three files of about 1 MB) and events on 2 March are compaction candidates.']],
ord:1,
say:`"Lots of small files slow Athena and Spark because each file costs a request and a task. I'd find them from S3 Inventory with a query like this, then compact with Iceberg's rewrite_data_files or OPTIMIZE in Athena, or a Glue job that coalesces to ~128–512 MB files."`,
dial:{rs:'Not usually an issue for managed storage; Spectrum tables are affected.',ath:'Query S3 Inventory; Iceberg: <code>OPTIMIZE t REWRITE DATA USING BIN_PACK</code>.',sp:'Iceberg <code>rewrite_data_files</code>; Delta OPTIMIZE.'},
trap:'Counting the _SUCCESS marker as a file lowers the average and hides the real problem.'});

Q({id:'email-clean',p:'semi',l:'E',t:'Normalise and validate emails',
ask:`Normalise customer emails (trim, lower case), extract the domain, and flag invalid or missing ones with a simple regex.`,
tables:['customers'],
hints:['LOWER(TRIM()).','~ is the Postgres regex match; split_part(email, \'@\', 2) for the domain.'],
steps:[
['Answer',`SELECT customer_id,
       LOWER(TRIM(email)) AS email_norm,
       split_part(LOWER(TRIM(email)), '@', 2) AS domain,
       CASE WHEN email IS NULL THEN 'missing'
            WHEN LOWER(TRIM(email)) ~ '^[a-z0-9._%+-]+@[a-z0-9.-]+\\.[a-z]{2,}$' THEN 'valid'
            ELSE 'invalid' END AS email_status
FROM customers
ORDER BY customer_id;`,'Real validation is harder than any regex; this catches obvious junk.']],
ord:1,
say:`"Normalise first, then validate with a simple pattern. I'd store the normalised value in the silver layer and keep the raw value for audit."`,
dial:{rs:'<code>REGEXP_INSTR</code> or <code>~</code> (Redshift supports POSIX ~).',ath:'<code>regexp_like(email, \'...\')</code>.',sp:'<code>rlike</code>.'},
trap:'Comparing emails case-sensitively treats ESHA@ and esha@ as different people.'});

Q({id:'json-agg-export',p:'semi',l:'M',t:'Build a nested JSON document per customer',
ask:`For customers 1 and 2, build one JSON document each with the customer name and an array of their orders (id, date, amount), newest first. Typical for an API export.`,
tables:['customers','orders'],
hints:['jsonb_build_object for objects, jsonb_agg (with ORDER BY) for the array.'],
steps:[
['Answer',`SELECT c.customer_id,
       jsonb_build_object(
         'name', c.name,
         'orders', jsonb_agg(jsonb_build_object('id', o.order_id, 'date', o.order_date, 'amount', o.amount)
                             ORDER BY o.order_date DESC)) AS doc
FROM customers c
JOIN orders o USING (customer_id)
WHERE c.customer_id IN (1, 2)
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;`,'GROUP BY collapses orders into the array.']],
ord:1,
say:`"jsonb_agg nests children under the parent in one query. For large exports I'd write NDJSON files with UNLOAD (Redshift) or a Glue job instead of building giant documents in the database."`,
dial:{rs:'<code>OBJECT(…)</code> / <code>ARRAY(…)</code> SUPER constructors, or UNLOAD … FORMAT JSON.',ath:'<code>CAST(MAP(…) AS JSON)</code> or <code>json_format</code>; CTAS with JSON format.',sp:'<code>to_json(struct(..., collect_list(struct(...))))</code>.'},
trap:'jsonb reorders object keys; use json_build_object if key order matters.'});

/* ---------------- Intervals ---------------- */
P('intervals','Intervals & overlaps','⟷',
`<p>Ranges of time: subscriptions, job runs, bookings, SCD rows. Three questions come up again and again.</p>
<ul>
<li><b>Do two ranges overlap?</b> <code>a.start &lt; b.end AND b.start &lt; a.end</code> (half-open). Postgres also has range types and <code>&amp;&amp;</code>.</li>
<li><b>Merge overlapping ranges</b>: sort by start; a new group starts when start &gt; the running MAX(end) of the previous rows. Then MIN/MAX per group.</li>
<li><b>Peak concurrency</b>: turn each range into +1 at start and −1 at end, then a running SUM over time.</li>
</ul>`,
`-- merge overlapping intervals per key
WITH s AS (
  SELECT k, start_d, end_d,
         MAX(end_d) OVER (PARTITION BY k ORDER BY start_d
                          ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS prev_max_end
  FROM t),
g AS (
  SELECT s.*, SUM(CASE WHEN prev_max_end IS NULL OR start_d > prev_max_end THEN 1 ELSE 0 END)
              OVER (PARTITION BY k ORDER BY start_d ROWS UNBOUNDED PRECEDING) AS grp
  FROM s)
SELECT k, MIN(start_d), MAX(end_d) FROM g GROUP BY k, grp;`,
['overlap','merge ranges','concurrent','at the same time','peak','total covered']);

Q({id:'merge-intervals',p:'intervals',l:'H',core:1,t:'Merge overlapping subscription periods',
ask:`Merge each user's overlapping subscription periods into continuous ranges. Treat ranges that touch the next day (u3: 20 Jan and 21 Jan) as separate.`,
tables:['subscriptions'],
hints:['Running MAX(end_date) of the previous rows per user.','New group when start_date &gt; that max.'],
steps:[
['Previous max end and group',`WITH s AS (
  SELECT user_id, start_date, end_date,
         MAX(end_date) OVER (PARTITION BY user_id ORDER BY start_date
                             ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS prev_max_end
  FROM subscriptions)
SELECT s.*,
       SUM(CASE WHEN prev_max_end IS NULL OR start_date > prev_max_end THEN 1 ELSE 0 END)
         OVER (PARTITION BY user_id ORDER BY start_date ROWS UNBOUNDED PRECEDING) AS grp
FROM s ORDER BY user_id, start_date;`,'u1\'s second row starts before the first ends, so it joins group 1.'],
['Merged ranges',`WITH s AS (
  SELECT user_id, start_date, end_date,
         MAX(end_date) OVER (PARTITION BY user_id ORDER BY start_date
                             ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS prev_max_end
  FROM subscriptions),
g AS (
  SELECT s.*,
         SUM(CASE WHEN prev_max_end IS NULL OR start_date > prev_max_end THEN 1 ELSE 0 END)
           OVER (PARTITION BY user_id ORDER BY start_date ROWS UNBOUNDED PRECEDING) AS grp
  FROM s)
SELECT user_id, MIN(start_date) AS start_date, MAX(end_date) AS end_date,
       MAX(end_date) - MIN(start_date) + 1 AS days
FROM g
GROUP BY user_id, grp
ORDER BY user_id, start_date;`,'u1: 1 Jan–15 Feb and 1–31 Mar. To merge touching ranges too, test start_date &gt; prev_max_end + 1.']],
ord:1,
say:`"It's the SQL version of the merge-intervals coding question. Comparing with the running MAX of previous end dates, not just the previous row's end, handles a long range that swallows several short ones."`,
dial:{rs:'Same (explicit frames).',ath:'Same.',sp:'Same.'},
trap:'Comparing with LAG(end_date) fails when an earlier long interval covers a later short one.'});

Q({id:'peak-concurrency',p:'intervals',l:'H',core:1,t:'Peak number of concurrent job runs',
ask:`What is the maximum number of <code>job_runs</code> running at the same time, and when did it happen?`,
tables:['job_runs'],
hints:['Each run is +1 at start_ts and −1 at end_ts.','Running SUM ordered by time; process −1 before +1 at the same instant.'],
steps:[
['Events and running count',`WITH ev AS (
  SELECT start_ts AS ts, 1 AS delta FROM job_runs
  UNION ALL
  SELECT end_ts, -1 FROM job_runs)
SELECT ts, delta,
       SUM(delta) OVER (ORDER BY ts, delta ROWS UNBOUNDED PRECEDING) AS running
FROM ev
WHERE ts::date = DATE '2025-03-06'
ORDER BY ts, delta;`,'Ordering −1 before +1 at the same instant means a job ending at 01:50 and one starting at 01:50 don\'t overlap.'],
['Peak',`WITH ev AS (
  SELECT start_ts AS ts, 1 AS delta FROM job_runs
  UNION ALL
  SELECT end_ts, -1 FROM job_runs),
r AS (
  SELECT ts, SUM(delta) OVER (ORDER BY ts, delta ROWS UNBOUNDED PRECEDING) AS running FROM ev)
SELECT ts AS peak_starts_at, running AS concurrent_runs
FROM r
ORDER BY running DESC, ts
LIMIT 1;`,'Three runs overlapped on 6 March from 01:40.']],
ord:1,
say:`"The sweep-line trick: starts are +1, ends −1, running sum is the number active. It's the same as the 'meeting rooms' coding problem. For capacity planning (Glue DPUs, Redshift concurrency) I'd weight each run by its DPUs instead of 1."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same.'},
trap:'Ordering ties with +1 first counts back-to-back runs as overlapping.'});

Q({id:'overlap-pairs',p:'intervals',l:'M',t:'Pairs of runs that overlapped',
ask:`List pairs of runs from <b>different jobs</b> whose time ranges overlapped, with the overlap in minutes.`,
tables:['job_runs'],
hints:['Overlap test: a.start &lt; b.end AND b.start &lt; a.end.','Overlap length = LEAST(ends) − GREATEST(starts).'],
steps:[
['Answer',`SELECT a.job_name AS job_a, b.job_name AS job_b, a.start_ts::date AS day,
       (EXTRACT(EPOCH FROM LEAST(a.end_ts, b.end_ts) - GREATEST(a.start_ts, b.start_ts)) / 60)::int AS overlap_min
FROM job_runs a
JOIN job_runs b
  ON a.run_id < b.run_id
 AND a.job_name <> b.job_name
 AND a.start_ts < b.end_ts
 AND b.start_ts < a.end_ts
ORDER BY day, overlap_min DESC;`,'Use this to find jobs fighting for the same cluster or source database.']],
ord:1,
say:`"Two ranges overlap when each starts before the other ends. LEAST of ends minus GREATEST of starts is the overlap length. In Postgres I could also use tsrange(start, end) && tsrange(...)."`,
dial:{rs:'Same; DATEDIFF(minute, …).',ath:'Same; date_diff.',sp:'Same (range join can be slow; bucket by day).'},
trap:'Using BETWEEN on only the start time misses a run that started earlier and was still running.'});

Q({id:'covered-days',p:'intervals',l:'M',t:'Total subscribed days without double counting',
ask:`For each user, count the number of <b>distinct days</b> covered by any subscription (overlaps counted once).`,
tables:['subscriptions'],
hints:['Either merge intervals first, or expand to days and COUNT(DISTINCT).'],
steps:[
['Expand and count distinct days',`SELECT s.user_id, COUNT(DISTINCT d::date) AS covered_days
FROM subscriptions s
CROSS JOIN LATERAL generate_series(s.start_date, s.end_date, INTERVAL '1 day') AS d
GROUP BY s.user_id
ORDER BY s.user_id;`,'u1: 46 days (1 Jan–15 Feb) + 31 days (March) = 77.']],
say:`"For small ranges, expanding to days and counting distinct is simplest. For long ranges or big tables, merge intervals first and sum their lengths, which avoids generating millions of rows."`,
dial:{rs:'Join to a calendar table on the range.',ath:'<code>CROSS JOIN UNNEST(sequence(start_date, end_date)) AS t(d)</code>.',sp:'<code>explode(sequence(start, end))</code>.'},
trap:'SUM(end − start + 1) per user counts the overlapping January days twice.'});

module.exports={};
