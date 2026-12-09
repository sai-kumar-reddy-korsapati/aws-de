// Patterns 1-6. Each question: steps are runnable queries; the last step is the answer.
const {P,Q}=require('./lib');

P('basics','Filter, NULL & CASE','◇',
`<p>Most "easy" questions are really about three things: <b>NULL</b> behaviour, <b>CASE</b> logic and writing filters the engine can use.</p>
<h3>Rules to remember</h3>
<ul>
<li>Any comparison with NULL gives <b>unknown</b>, and WHERE only keeps <b>true</b>. So <code>city = NULL</code> and <code>city &lt;&gt; 'Pune'</code> both skip NULL rows. Use <code>IS NULL</code> / <code>IS DISTINCT FROM</code>.</li>
<li><code>COALESCE(a,b,…)</code> returns the first non-NULL value. <code>NULLIF(x,0)</code> turns a zero into NULL, which is the safe way to divide.</li>
<li>CASE is checked top to bottom and stops at the first true branch. Put the narrowest condition first.</li>
<li>Integer ÷ integer is integer in Postgres and Redshift: <code>1/4 = 0</code>. Multiply by <code>100.0</code> or cast first.</li>
<li>Filter on the raw column (<code>order_date &gt;= '2025-02-01' AND order_date &lt; '2025-03-01'</code>), not on a function of it. That keeps index use in Postgres, sort-key zone maps in Redshift and partition pruning in Athena.</li>
</ul>`,
`SELECT col,
       COALESCE(col2, 'Unknown')                  AS col2_clean,
       CASE WHEN x >= 100 THEN 'high'
            WHEN x >= 50  THEN 'mid'
            ELSE 'low' END                        AS band,
       ROUND(100.0 * part / NULLIF(total, 0), 2)  AS pct
FROM t
WHERE ts >= DATE '2025-02-01' AND ts < DATE '2025-03-01'   -- sargable range
  AND flag IS DISTINCT FROM 'x';                           -- NULL-safe <>`,
['missing / blank / unknown','percentage, ratio','bucket, band, category label','custom sort order','date range filter']);

Q({id:'null-filter',p:'basics',l:'E',core:1,t:'Customers with a missing city or email',
ask:`From <code>customers</code>, list every customer whose <b>city</b> or <b>email</b> is missing. Show <code>customer_id, name, city, email</code>.`,
tables:['customers'],
hints:['What does <code>city = NULL</code> return for a NULL city?','Use <code>IS NULL</code>, and remember AND/OR precedence if you add more conditions.'],
steps:[
['The trap: = NULL returns nothing',`SELECT customer_id, name, city, email
FROM customers
WHERE city = NULL OR email = NULL;`,'Zero rows. <code>NULL = NULL</code> is unknown, not true, so WHERE drops every row.'],
['Correct: IS NULL',`SELECT customer_id, name, city, email
FROM customers
WHERE city IS NULL OR email IS NULL
ORDER BY customer_id;`,'Gita has no email and Jay has no city.']],
say:`"NULL means unknown, so equality with NULL is never true. I use IS NULL. If blanks are possible too I would add <code>NULLIF(TRIM(city),'') IS NULL</code>, because files from S3 often carry empty strings instead of NULLs."`,
dial:{rs:'Same.',ath:'Same. In CSV tables on Athena, missing values are often empty strings, not NULL; check both.',sp:'Same; Spark also has the NULL-safe operator <code>&lt;=&gt;</code>.'},
trap:'<code>WHERE city &lt;&gt; \'Pune\'</code> also silently drops NULL cities. Use <code>city IS DISTINCT FROM \'Pune\'</code> when NULLs must stay.'});

Q({id:'case-bands',p:'basics',l:'E',core:1,t:'Salary bands with CASE',
ask:`Label each employee's salary: <b>Senior</b> (≥ 160000), <b>Mid</b> (≥ 110000), else <b>Junior</b>. Then count employees per band, highest band first.`,
tables:['employees'],
hints:['CASE stops at the first true branch, so order the thresholds from high to low.','Group by the CASE expression (or wrap it in a CTE) and sort by a custom order.'],
steps:[
['Label each row',`SELECT name, salary,
       CASE WHEN salary >= 160000 THEN 'Senior'
            WHEN salary >= 110000 THEN 'Mid'
            ELSE 'Junior' END AS band
FROM employees
ORDER BY salary DESC;`,'Each row gets exactly one band: the first branch that matches.'],
['Count per band, custom order',`WITH b AS (
  SELECT CASE WHEN salary >= 160000 THEN 'Senior'
              WHEN salary >= 110000 THEN 'Mid'
              ELSE 'Junior' END AS band
  FROM employees)
SELECT band, COUNT(*) AS employees
FROM b
GROUP BY band
ORDER BY CASE band WHEN 'Senior' THEN 1 WHEN 'Mid' THEN 2 ELSE 3 END;`,'Alphabetical order would put Junior first, so the ORDER BY uses a second CASE.']],
ord:1,
say:`"I write the CASE from the highest threshold down because it stops at the first match. For the order I use a CASE in ORDER BY, or a small mapping table if the business owns the order."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same, or <code>F.when().otherwise()</code> in the DataFrame API.'},
trap:'Writing <code>WHEN salary &gt;= 110000</code> first would put every Senior into Mid.'});

Q({id:'sargable-dates',p:'basics',l:'E',core:1,t:'February orders with a range filter',
ask:`Return all orders placed in <b>February 2025</b>. Write it so an index or sort key on <code>order_date</code> can be used.`,
tables:['orders'],
hints:['A function on the column (<code>EXTRACT(MONTH FROM order_date)</code>) hides it from indexes.','Use a half-open range: <code>&gt;= first day AND &lt; first day of next month</code>.'],
steps:[
['Works, but not sargable',`SELECT order_id, order_date, amount
FROM orders
WHERE EXTRACT(YEAR FROM order_date) = 2025
  AND EXTRACT(MONTH FROM order_date) = 2
ORDER BY order_date;`,'Correct rows, but the engine must compute EXTRACT for every row.'],
['Sargable half-open range',`SELECT order_id, order_date, amount
FROM orders
WHERE order_date >= DATE '2025-02-01'
  AND order_date <  DATE '2025-03-01'
ORDER BY order_date;`,'Same rows. A B-tree index, a Redshift sort key or an Athena partition on the date can now skip data.']],
ord:1,
say:`"I filter with a half-open range on the raw column. It handles timestamps too (no 23:59:59 bugs) and lets Postgres use an index, Redshift skip blocks by zone maps, and Athena prune partitions."`,
dial:{rs:'Range filters on the leading sort key skip 1 MB blocks using zone maps.',ath:'Filter on the partition column itself (e.g. <code>dt</code>) with literals, or Athena scans every partition.',sp:'Same idea: partition pruning needs a filter directly on the partition column.'},
trap:'<code>BETWEEN \'2025-02-01\' AND \'2025-02-28\'</code> misses 28 Feb afternoons when the column is a timestamp.'});

Q({id:'pct-cancelled',p:'basics',l:'E',core:1,t:'Cancellation rate without integer division',
ask:`What percentage of orders were <b>cancelled</b>? Round to 2 decimals.`,
tables:['orders'],
hints:['COUNT returns an integer. What is 2/24 in integer maths?','Multiply by 100.0 first, and protect the denominator with NULLIF.'],
steps:[
['Integer division bug',`SELECT COUNT(*) FILTER (WHERE status = 'cancelled') * 100 / COUNT(*) AS pct_wrong
FROM orders;`,'200 / 24 = 8 in integer maths. The decimals are lost.'],
['Correct',`SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE status = 'cancelled')
             / NULLIF(COUNT(*), 0), 2) AS pct_cancelled
FROM orders;`,'100.0 makes the expression numeric. NULLIF avoids divide-by-zero on an empty table.']],
alts:[['Portable: SUM(CASE…)',`SELECT ROUND(100.0 * SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS pct_cancelled
FROM orders;`,'Works in every engine. FILTER is Postgres (and Athena/Trino) syntax.'],
['AVG of a boolean-as-number',`SELECT ROUND(100.0 * AVG(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END), 2) AS pct_cancelled
FROM orders;`,'The average of a 0/1 flag is the rate. Short and readable.']],
say:`"Counts are integers, so I multiply by 100.0 before dividing and wrap the denominator in NULLIF. The AVG-of-a-flag trick is the shortest way to write a rate."`,
dial:{rs:'Integer division truncates as in Postgres. No FILTER clause: use SUM(CASE…).',ath:'Trino also truncates integer division. FILTER (WHERE …) is supported. Or use <code>count_if(status = \'cancelled\')</code>.',sp:'Spark <code>/</code> always returns a double, so the bug does not happen; <code>div</code> is integer division.'},
trap:'Rounding before multiplying by 100 loses precision: round the final value only.'});

Q({id:'custom-sort',p:'basics',l:'E',t:'Custom sort order with NULLs last',
ask:`List orders sorted by status in the business order <b>shipped, delivered, returned, cancelled</b>, newest first inside each status. Then list customers by city with NULL cities last.`,
tables:['orders','customers'],
hints:['ORDER BY can take a CASE expression or <code>array_position</code>.','Postgres puts NULLs <b>last</b> in ASC by default, first in DESC. Say it explicitly with <code>NULLS LAST</code>.'],
steps:[
['Business order with CASE',`SELECT order_id, status, order_date
FROM orders
ORDER BY CASE status WHEN 'shipped' THEN 1 WHEN 'delivered' THEN 2
                     WHEN 'returned' THEN 3 ELSE 4 END,
         order_date DESC
LIMIT 8;`,'The CASE maps each status to a sort number.'],
['NULLs last, explicitly',`SELECT customer_id, name, city
FROM customers
ORDER BY city DESC NULLS LAST, name;`,'Without NULLS LAST, DESC would put Jay (NULL city) first.']],
ord:1,
say:`"I never rely on the engine's default NULL ordering because it differs: Postgres, Redshift and Oracle treat NULL as largest, SQL Server and MySQL as smallest. NULLS FIRST/LAST makes it explicit."`,
dial:{rs:'Supports NULLS FIRST/LAST.',ath:'Supports NULLS FIRST/LAST. Default in Trino is NULLS LAST for both ASC and DESC.',sp:'Supports NULLS FIRST/LAST. Default: NULLS FIRST for ASC.'},
trap:'Sorting by the text status gives alphabetical order, which is rarely what the business means.'});

Q({id:'coalesce-report',p:'basics',l:'E',t:'Count customers per city, labelling unknowns',
ask:`Count customers per city. Show missing cities as <b>'Unknown'</b> and sort by count descending, then city.`,
tables:['customers'],
hints:['GROUP BY treats all NULLs as one group.','COALESCE in both SELECT and GROUP BY (or group by position).'],
steps:[
['Answer',`SELECT COALESCE(city, 'Unknown') AS city, COUNT(*) AS customers
FROM customers
GROUP BY COALESCE(city, 'Unknown')
ORDER BY customers DESC, city;`,'Hyderabad has 3. Jay lands in Unknown.']],
ord:1,
say:`"GROUP BY puts all NULLs in one group, which is fine, but a dashboard should say Unknown. I COALESCE in the GROUP BY too so a real city called 'Unknown' would merge, which I'd mention as a caveat."`,
dial:{rs:'Same. <code>NVL</code> also works.',ath:'Same.',sp:'Same; <code>F.coalesce</code>.'},
trap:'<code>COUNT(city)</code> would give 0 for the Unknown group, because COUNT(col) skips NULLs. Use COUNT(*).'});

/* ---------------- Aggregation ---------------- */
P('agg','Aggregate & HAVING','Σ',
`<p>GROUP BY collapses rows into one row per group. Questions test whether you know <b>WHERE vs HAVING</b>, how <b>COUNT</b> treats NULLs, conditional aggregation and two-level aggregation.</p>
<h3>Rules to remember</h3>
<ul>
<li>Logical order: <code>FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT</code>. WHERE filters rows before grouping; HAVING filters groups after.</li>
<li><code>COUNT(*)</code> counts rows, <code>COUNT(col)</code> counts non-NULL values, <code>COUNT(DISTINCT col)</code> counts distinct non-NULL values.</li>
<li>Conditional aggregation (<code>SUM(CASE…)</code> or <code>FILTER</code>) answers "how many of each kind" in one scan.</li>
<li>"Average of totals" needs two levels: aggregate per entity first, then aggregate the results.</li>
<li>"Has all of X" (relational division) = group, then compare <code>COUNT(DISTINCT …)</code> with the size of X.</li>
</ul>`,
`SELECT k,
       COUNT(*)                                   AS n,
       COUNT(DISTINCT v)                          AS distinct_v,
       SUM(amount) FILTER (WHERE status = 'ok')   AS ok_amount
FROM t
WHERE ...            -- row filter
GROUP BY k
HAVING COUNT(*) > 1; -- group filter`,
['per / each / by','more than N','duplicates','has all','average of totals','subtotals']);

Q({id:'dept-avg-having',p:'agg',l:'E',core:1,t:'Departments with average salary above 130,000',
ask:`Show department name, headcount and average salary (rounded) for departments whose average salary is <b>above 130000</b>. Ignore employees without a department.`,
tables:['employees','departments'],
hints:['Join to get the name. Inner join already drops Rahul (no department).','The average condition goes in HAVING, not WHERE.'],
steps:[
['Answer',`SELECT d.dept_name,
       COUNT(*)              AS headcount,
       ROUND(AVG(e.salary))  AS avg_salary
FROM employees e
JOIN departments d ON d.dept_id = e.dept_id
GROUP BY d.dept_name
HAVING AVG(e.salary) > 130000
ORDER BY avg_salary DESC;`,'Analytics averages 133750 and stays. All three teams qualify; Security has no employees so it never appears.']],
ord:1,
say:`"WHERE runs before grouping so it cannot see AVG. Conditions on aggregates go in HAVING. I repeat the expression in HAVING because the SELECT alias isn't visible there in standard SQL."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same. Spark SQL does allow the SELECT alias in HAVING.'},
trap:'Postgres does not allow <code>HAVING avg_salary &gt; 130000</code> (alias). Redshift and Spark accept it; don\'t rely on it in a portable answer.'});

Q({id:'cond-agg',p:'agg',l:'E',core:1,t:'Orders by status per customer in one pass',
ask:`For each customer who has orders, show total orders, delivered orders, cancelled orders and delivered revenue. One row per customer.`,
tables:['orders','customers'],
hints:['You need several counts with different conditions from the same rows.','<code>COUNT(*) FILTER (WHERE …)</code> or <code>SUM(CASE WHEN … THEN 1 ELSE 0 END)</code>.'],
steps:[
['Answer',`SELECT c.name,
       COUNT(*)                                          AS total_orders,
       COUNT(*) FILTER (WHERE o.status = 'delivered')    AS delivered,
       COUNT(*) FILTER (WHERE o.status = 'cancelled')    AS cancelled,
       COALESCE(SUM(o.amount) FILTER (WHERE o.status = 'delivered'), 0) AS delivered_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.name
ORDER BY total_orders DESC, c.name;`,'One scan of orders gives every metric. Hari has only a cancelled order, so delivered revenue is 0 after COALESCE.']],
alts:[['Portable SUM(CASE…)',`SELECT c.name,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN o.status = 'delivered' THEN 1 ELSE 0 END) AS delivered,
       SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
       SUM(CASE WHEN o.status = 'delivered' THEN o.amount ELSE 0 END) AS delivered_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.name
ORDER BY total_orders DESC, c.name;`,'Same result in every engine, including Redshift.']],
ord:1,
say:`"Instead of one query per status, I scan once and use conditional aggregation. It's the same idea as a pivot and it's much cheaper on Redshift or Athena where every scan costs."`,
dial:{rs:'No FILTER clause: use SUM(CASE…).',ath:'FILTER works; <code>count_if()</code> also exists.',sp:'Spark 3 supports FILTER; or <code>F.sum(F.when(...))</code>.'},
trap:'SUM(CASE … THEN amount END) without ELSE 0 returns NULL for customers with no matches.'});

Q({id:'dup-emails',p:'agg',l:'E',core:1,t:'Duplicate emails, ignoring case',
ask:`Find email addresses used by more than one customer, ignoring upper/lower case. Show the email (lower case), how many customers use it, and their names.`,
tables:['customers'],
hints:['Normalise first: <code>LOWER(TRIM(email))</code>.','GROUP BY the normalised value, HAVING COUNT(*) &gt; 1. string_agg lists the names.'],
steps:[
['Normalise and count',`SELECT LOWER(TRIM(email)) AS email_norm, COUNT(*) AS n
FROM customers
WHERE email IS NOT NULL
GROUP BY LOWER(TRIM(email))
ORDER BY n DESC, email_norm
LIMIT 4;`,'ESHA@mail.com and esha@mail.com become the same key.'],
['Keep only duplicates, list the people',`SELECT LOWER(TRIM(email)) AS email_norm,
       COUNT(*) AS customers,
       string_agg(name, ', ' ORDER BY customer_id) AS names
FROM customers
WHERE email IS NOT NULL
GROUP BY LOWER(TRIM(email))
HAVING COUNT(*) > 1;`,'Esha and Hari share an email.']],
alts:[['Return the full rows with a window count',`SELECT customer_id, name, email
FROM (SELECT c.*, COUNT(*) OVER (PARTITION BY LOWER(TRIM(email))) AS n
      FROM customers c WHERE email IS NOT NULL) x
WHERE n > 1
ORDER BY customer_id;`,'Use this when the follow-up is "show me the duplicate rows", not just the keys.']],
say:`"I normalise before grouping. In real pipelines I'd also TRIM and maybe strip dots for Gmail. If they want the rows rather than the keys, COUNT(*) OVER (PARTITION BY key) keeps every row."`,
dial:{rs:'Use <code>LISTAGG(name, \', \') WITHIN GROUP (ORDER BY customer_id)</code>.',ath:'Use <code>array_join(array_agg(name ORDER BY customer_id), \', \')</code>.',sp:'<code>concat_ws(\', \', collect_list(name))</code>; order is not guaranteed.'},
trap:'Grouping on the raw email misses the ESHA/esha pair.'});

Q({id:'multi-category',p:'agg',l:'E',t:'Customers who bought from at least 3 categories',
ask:`Which customers bought products from <b>3 or more different categories</b> (any order status)? Show name and the number of categories.`,
tables:['orders','order_items','products','customers'],
hints:['Join orders → items → products to reach category.','COUNT(DISTINCT category) per customer.'],
steps:[
['Answer',`SELECT c.name, COUNT(DISTINCT p.category) AS categories
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
JOIN customers c    ON c.customer_id = o.customer_id
GROUP BY c.name
HAVING COUNT(DISTINCT p.category) >= 3
ORDER BY categories DESC, c.name;`,'Anil and Chetan both reach three categories.']],
ord:1,
say:`"COUNT(DISTINCT) after the join. On very large data I'd mention approx_count_distinct (HyperLogLog) in Athena or Spark if an estimate is acceptable."`,
dial:{rs:'Same. <code>APPROXIMATE COUNT(DISTINCT x)</code> exists for big tables.',ath:'<code>approx_distinct(x)</code> is much cheaper on huge tables.',sp:'<code>approx_count_distinct</code>.'},
trap:'COUNT(category) without DISTINCT counts line items, not categories.'});

Q({id:'relational-division',p:'agg',l:'M',core:1,t:'Customers who bought every Electronics product',
ask:`Find customers who have bought <b>every</b> product in the <b>Electronics</b> category (Kindle, Headphones, Charger).`,
tables:['orders','order_items','products','customers'],
hints:['This is "relational division": has all of a set.','Count distinct Electronics products per customer and compare with the total number of Electronics products.'],
steps:[
['Electronics bought per customer',`SELECT o.customer_id, COUNT(DISTINCT oi.product_id) AS electronics_bought
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p ON p.product_id = oi.product_id AND p.category = 'Electronics'
GROUP BY o.customer_id
ORDER BY electronics_bought DESC, o.customer_id;`,'Anil, Chetan and Esha have all 3.'],
['Compare with the size of the set',`SELECT c.name
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p ON p.product_id = oi.product_id AND p.category = 'Electronics'
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.name
HAVING COUNT(DISTINCT oi.product_id) =
       (SELECT COUNT(*) FROM products WHERE category = 'Electronics')
ORDER BY c.name;`,'The subquery makes it dynamic: add a fourth Electronics product and the answer updates.']],
alts:[['Double NOT EXISTS (classic division)',`SELECT c.name
FROM customers c
WHERE NOT EXISTS (
  SELECT 1 FROM products p
  WHERE p.category = 'Electronics'
    AND NOT EXISTS (
      SELECT 1 FROM orders o JOIN order_items oi ON oi.order_id = o.order_id
      WHERE o.customer_id = c.customer_id AND oi.product_id = p.product_id))
ORDER BY c.name;`,'"There is no Electronics product this customer has not bought." Correct but harder to read; the COUNT version is what most interviewers expect.']],
say:`"It's relational division. I count the distinct products from the target set each customer bought and compare with the size of the set, using a subquery so it isn't hard-coded."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same. In PySpark, a groupBy + countDistinct and a join to the set size.'},
trap:'Hard-coding <code>= 3</code> breaks when the catalogue changes. Also, without DISTINCT a customer who bought Headphones twice could fake a full set.'});

Q({id:'median',p:'agg',l:'M',t:'Median salary per department',
ask:`Return the <b>median</b> salary per department (exclude employees without a department), next to the average.`,
tables:['employees'],
hints:['Postgres has ordered-set aggregates: <code>percentile_cont(0.5) WITHIN GROUP (ORDER BY …)</code>.','percentile_cont interpolates; percentile_disc returns an actual value.'],
steps:[
['Answer',`SELECT dept_id,
       percentile_cont(0.5) WITHIN GROUP (ORDER BY salary) AS median_salary,
       ROUND(AVG(salary)) AS avg_salary
FROM employees
WHERE dept_id IS NOT NULL
GROUP BY dept_id
ORDER BY dept_id;`,'Dept 30 has 4 salaries (110k, 140k, 160k, 175k) so the median is the midpoint of 140k and 160k = 150k.']],
alts:[['Without percentile functions (window method)',`WITH r AS (
  SELECT dept_id, salary,
         ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary) AS rn,
         COUNT(*)     OVER (PARTITION BY dept_id)                  AS n
  FROM employees WHERE dept_id IS NOT NULL)
SELECT dept_id, AVG(salary) AS median_salary
FROM r
WHERE rn IN ((n + 1) / 2, (n + 2) / 2)
GROUP BY dept_id
ORDER BY dept_id;`,'For odd n both expressions point at the same row; for even n they point at the two middle rows. Works in any engine with window functions.']],
say:`"Median is percentile_cont(0.5). The average can be pulled up by one high earner, so the median is the better 'typical salary'. If the engine lacks it, I use ROW_NUMBER and COUNT to pick the middle rows."`,
dial:{rs:'<code>MEDIAN(salary)</code> or <code>PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY salary)</code>.',ath:'No exact median: <code>approx_percentile(salary, 0.5)</code>, or the window method for an exact value.',sp:'<code>percentile_approx(salary, 0.5)</code>; Spark 3.4+ also has <code>median()</code>.'},
trap:'Remember the window method returns a decimal for even counts; that is correct.'});

Q({id:'rollup',p:'agg',l:'M',t:'Revenue by month and category with subtotals',
ask:`Delivered revenue by <b>month</b> and <b>category</b>, plus a subtotal per month and a grand total, in one query.`,
tables:['orders','order_items','products'],
hints:['GROUP BY ROLLUP(month, category) produces detail rows, per-month subtotals and a grand total.','GROUPING(col) = 1 tells you a row is a subtotal for that column.'],
steps:[
['Answer',`SELECT CASE WHEN GROUPING(date_trunc('month', o.order_date)) = 1 THEN 'ALL'
            ELSE to_char(date_trunc('month', o.order_date), 'YYYY-MM') END AS month,
       CASE WHEN GROUPING(p.category) = 1 THEN 'ALL' ELSE p.category END AS category,
       SUM(oi.qty * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'delivered'
GROUP BY ROLLUP (date_trunc('month', o.order_date), p.category)
ORDER BY date_trunc('month', o.order_date) NULLS LAST, GROUPING(p.category), category;`,'Rows with category ALL are the month subtotals; the last row is the grand total.']],
ord:1,
say:`"ROLLUP gives the hierarchy of subtotals in one scan instead of UNION ALL of three queries. I use GROUPING() to label subtotal rows because a real NULL category would look the same."`,
dial:{rs:'Supports ROLLUP, CUBE and GROUPING SETS (and GROUPING()).',ath:'Supports ROLLUP, CUBE, GROUPING SETS and grouping().',sp:'Supports all three, plus <code>df.rollup()</code>/<code>df.cube()</code>.'},
trap:'Testing <code>category IS NULL</code> to find subtotals breaks when the data itself contains NULL categories.'});

Q({id:'avg-of-totals',p:'agg',l:'M',t:'Average customer spend vs average order value',
ask:`Compute two numbers from delivered orders: the <b>average order value</b> and the <b>average total spend per customer</b>. Explain why they differ.`,
tables:['orders'],
hints:['AVG(amount) averages orders.','For spend per customer you must first SUM per customer, then AVG those sums.'],
steps:[
['Total per customer (inner level)',`SELECT customer_id, SUM(amount) AS spend, COUNT(*) AS orders
FROM orders
WHERE status = 'delivered'
GROUP BY customer_id
ORDER BY spend DESC;`,'Step one: one row per customer.'],
['Two levels of aggregation',`WITH per_customer AS (
  SELECT customer_id, SUM(amount) AS spend
  FROM orders WHERE status = 'delivered'
  GROUP BY customer_id)
SELECT (SELECT ROUND(AVG(amount), 2) FROM orders WHERE status = 'delivered') AS avg_order_value,
       ROUND(AVG(spend), 2) AS avg_spend_per_customer
FROM per_customer;`,'Customers with many orders pull the per-customer average up.']],
say:`"Aggregates can't be nested directly (AVG(SUM(x)) is an error in Postgres), so I aggregate per customer in a CTE and average that. The two metrics answer different business questions."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same: two groupBy steps.'},
trap:'<code>SUM(amount)/COUNT(DISTINCT customer_id)</code> also works for the second number, but only if no customer has a NULL id.'});

/* ---------------- Joins ---------------- */
P('joins','Joins & anti-joins','⋈',
`<p>Join questions test whether you can predict <b>row counts</b>, keep or drop unmatched rows on purpose, and avoid <b>fan-out</b>.</p>
<h3>Rules to remember</h3>
<ul>
<li>INNER keeps matches. LEFT keeps every left row (NULLs for missing right). FULL keeps both sides.</li>
<li>A condition on the right table in <b>WHERE</b> turns a LEFT JOIN into an INNER JOIN. Put it in <b>ON</b> to keep unmatched left rows.</li>
<li>Anti-join ("A without B"): <code>NOT EXISTS</code> (safest), or <code>LEFT JOIN … WHERE b.key IS NULL</code>. Avoid <code>NOT IN</code> when the subquery can return NULL.</li>
<li>Joining two one-to-many tables multiplies rows (fan-out). Aggregate each side to the join grain first.</li>
<li>Duplicate keys multiply: 2 matching rows × 3 matching rows = 6 output rows.</li>
<li>Non-equi joins (<code>BETWEEN</code>, <code>&lt;</code>) are how you do point-in-time lookups against SCD2 tables.</li>
</ul>`,
`-- anti-join (rows in A with no match in B)
SELECT a.*
FROM a
WHERE NOT EXISTS (SELECT 1 FROM b WHERE b.k = a.k);

-- keep unmatched rows but filter the right side
SELECT a.k, COUNT(b.k)
FROM a
LEFT JOIN b ON b.k = a.k AND b.status = 'x'   -- filter in ON
GROUP BY a.k;`,
['never / without / missing','every X even with zero','more than their manager','pairs','as of the date','double counting']);

Q({id:'never-ordered',p:'joins',l:'E',core:1,t:'Customers who never placed an order',
ask:`List customers who have <b>no orders at all</b>.`,
tables:['customers','orders'],
hints:['This is an anti-join.','LEFT JOIN and keep rows where the right side is NULL, or NOT EXISTS.'],
steps:[
['LEFT JOIN … IS NULL',`SELECT c.customer_id, c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL
ORDER BY c.customer_id;`,'Only Jay has no order rows. Test the right table\'s key (never NULL when matched).'],
['NOT EXISTS (preferred)',`SELECT c.customer_id, c.name
FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id)
ORDER BY c.customer_id;`,'Same answer. The planner turns it into a hash anti-join and it is NULL-safe.']],
say:`"I prefer NOT EXISTS: it states the intent, it stops at the first match, and it isn't broken by NULLs like NOT IN. LEFT JOIN … IS NULL is equivalent if I test a non-nullable column of the right table."`,
dial:{rs:'Both forms become an anti-join.',ath:'Both work; Trino also plans them as anti-joins.',sp:'<code>df.join(other, "k", "left_anti")</code>, or NOT EXISTS in Spark SQL.'},
trap:'Testing a nullable right-side column (like <code>o.amount IS NULL</code>) would also return customers whose order has a NULL amount.'});

Q({id:'not-in-null',p:'joins',l:'M',core:1,t:'The NOT IN + NULL trap',
ask:`Find departments that have <b>no employees</b>. First try <code>NOT IN (SELECT dept_id FROM employees)</code>. Why does it return nothing, and how do you fix it?`,
tables:['departments','employees'],
hints:['Rahul has dept_id NULL.','<code>40 NOT IN (10, 20, 30, NULL)</code> means <code>40&lt;&gt;10 AND … AND 40&lt;&gt;NULL</code>. What is the last part?'],
steps:[
['The bug: zero rows',`SELECT dept_id, dept_name
FROM departments
WHERE dept_id NOT IN (SELECT dept_id FROM employees);`,'40 <> NULL is unknown, so the whole AND chain is unknown and the row is dropped.'],
['Fix: NOT EXISTS',`SELECT d.dept_id, d.dept_name
FROM departments d
WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.dept_id = d.dept_id);`,'Security (40) appears. NOT EXISTS never compares against NULL.']],
alts:[['Fix: filter NULLs in the subquery',`SELECT dept_id, dept_name
FROM departments
WHERE dept_id NOT IN (SELECT dept_id FROM employees WHERE dept_id IS NOT NULL);`,'Works, but the next developer may remove the filter. NOT EXISTS is safer.']],
say:`"NOT IN with a single NULL in the list returns no rows, because x NOT IN (…, NULL) is never true. I use NOT EXISTS for anti-joins by default."`,
dial:{rs:'Same NULL behaviour.',ath:'Same NULL behaviour.',sp:'Same; Spark plans NOT IN as a null-aware anti-join, also returning nothing.'},
trap:'It passes tests on clean data and fails in production the day one NULL arrives. That\'s why interviewers love it.'});

Q({id:'earn-more-than-manager',p:'joins',l:'E',core:1,t:'Employees who earn more than their manager',
ask:`List employees whose salary is higher than their manager's. Show employee, their salary, manager and manager's salary.`,
tables:['employees'],
hints:['Join the table to itself: one alias for the employee, one for the manager.','<code>e.manager_id = m.emp_id</code>.'],
steps:[
['Answer',`SELECT e.name AS employee, e.salary,
       m.name AS manager, m.salary AS manager_salary
FROM employees e
JOIN employees m ON m.emp_id = e.manager_id
WHERE e.salary > m.salary
ORDER BY e.salary DESC;`,'Sneha (175k) beats Vikram (140k); Farhan (125k) beats Sanjay (120k).']],
say:`"A self join with two aliases. The inner join also drops the CEO, whose manager_id is NULL, which is what we want here."`,
dial:{rs:'Same.',ath:'Same.',sp:'Self join with aliases: <code>e.alias("e").join(e.alias("m"), …)</code>.'},
trap:'Reversing the join condition (<code>e.emp_id = m.manager_id</code>) compares managers with their reports instead.'});

Q({id:'left-join-where',p:'joins',l:'M',core:1,t:'LEFT JOIN that silently became INNER',
ask:`Show <b>every</b> customer with their number of delivered orders, including customers with zero.`,
tables:['customers','orders'],
hints:['Put the status filter in WHERE and see who disappears.','Move the filter into the ON clause, and COUNT a column from the right table.'],
steps:[
['Bug: filter in WHERE',`SELECT c.name, COUNT(o.order_id) AS delivered_orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.status = 'delivered'
GROUP BY c.name
ORDER BY c.name;`,'Hari and Jay vanish: their right side is NULL (or cancelled), and NULL = \'delivered\' is not true.'],
['Fix: filter in ON',`SELECT c.name, COUNT(o.order_id) AS delivered_orders
FROM customers c
LEFT JOIN orders o
  ON o.customer_id = c.customer_id
 AND o.status = 'delivered'
GROUP BY c.name
ORDER BY c.name;`,'All 10 customers. COUNT(o.order_id) gives 0 when nothing matched; COUNT(*) would wrongly give 1.']],
say:`"A WHERE condition on the right table of a LEFT JOIN removes the NULL-extended rows, so it behaves like an inner join. Right-table filters go into ON; left-table filters can stay in WHERE."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same; filter the right DataFrame before the join.'},
trap:'COUNT(*) counts the NULL-extended row, so customers with no match show 1 instead of 0.'});

Q({id:'fanout',p:'joins',l:'M',core:1,t:'Fan-out: revenue counted twice',
ask:`A report joins <code>orders</code> to <code>order_items</code> and sums <code>orders.amount</code> per customer. Anil's revenue looks too high. Find the bug and fix it.`,
tables:['orders','order_items'],
hints:['How many rows does order 101 have after joining its 2 items?','Aggregate at the right grain before joining, or sum the item-level value instead.'],
steps:[
['Bug: header amount repeated per item',`SELECT o.customer_id,
       SUM(o.amount) AS revenue_wrong,
       COUNT(*)      AS joined_rows
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
WHERE o.customer_id = 1 AND o.status = 'delivered'
GROUP BY o.customer_id;`,'Order 101 (two items) is counted twice, and so is 111.'],
['Fix: sum at the right grain',`SELECT customer_id, SUM(amount) AS revenue
FROM orders
WHERE customer_id = 1 AND status = 'delivered'
GROUP BY customer_id;`,'Use the header table alone when the metric lives on the header.']],
alts:[['When you need columns from both: pre-aggregate',`WITH items AS (
  SELECT order_id, SUM(qty) AS units
  FROM order_items GROUP BY order_id)
SELECT o.customer_id, SUM(o.amount) AS revenue, SUM(i.units) AS units
FROM orders o
JOIN items i ON i.order_id = o.order_id
WHERE o.customer_id = 1 AND o.status = 'delivered'
GROUP BY o.customer_id;`,'Bring the child table to one row per order first, then join one-to-one.']],
say:`"Joining a header to its lines repeats the header values. I always check the grain: aggregate the many side to the join key first, or take the measure from the lowest grain. A quick check is COUNT(*) vs COUNT(DISTINCT order_id) after the join."`,
dial:{rs:'Same; fan-out also costs a lot of network redistribution.',ath:'Same.',sp:'Same; in Spark it also causes skew and huge shuffles.'},
trap:'SUM(DISTINCT o.amount) "fixes" this sample but breaks when two orders have the same amount.'});

Q({id:'join-row-counts',p:'joins',l:'M',core:1,t:'Predict join row counts with duplicates and NULLs',
ask:`Table A has keys <code>1, 1, 2, NULL</code>. Table B has keys <code>1, 1, 1, 3, NULL</code>. How many rows do INNER, LEFT, RIGHT and FULL joins on <code>a.k = b.k</code> return?`,
tables:[],
hints:['Key 1 matches 2 × 3 times.','NULL never equals NULL, so NULL rows only appear as unmatched.'],
steps:[
['Count every join type',`WITH a(k) AS (VALUES (1),(1),(2),(NULL::int)),
     b(k) AS (VALUES (1),(1),(1),(3),(NULL::int))
SELECT 'INNER' AS join_type, (SELECT COUNT(*) FROM a JOIN b ON a.k = b.k) AS row_count
UNION ALL SELECT 'LEFT',  (SELECT COUNT(*) FROM a LEFT  JOIN b ON a.k = b.k)
UNION ALL SELECT 'RIGHT', (SELECT COUNT(*) FROM a RIGHT JOIN b ON a.k = b.k)
UNION ALL SELECT 'FULL',  (SELECT COUNT(*) FROM a FULL  JOIN b ON a.k = b.k)
UNION ALL SELECT 'CROSS', (SELECT COUNT(*) FROM a CROSS JOIN b);`,'INNER = 2×3 = 6. LEFT adds unmatched 2 and NULL from A → 8. RIGHT adds 3 and NULL from B → 8. FULL adds all four → 10.']],
ord:1,
say:`"Matches multiply: two 1s times three 1s is six. Then each outer join adds the unmatched rows from its side, and NULL keys are always unmatched because NULL = NULL isn't true."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same. Spark offers <code>&lt;=&gt;</code> if you want NULLs to match.'},
trap:'People say INNER = 2 or 3. Duplicates multiply, they don\'t de-duplicate.'});

Q({id:'never-sold',p:'joins',l:'E',t:'Products never sold, and products only in cancelled orders',
ask:`(a) Products that never appear in any order. (b) Products that appear only in cancelled orders.`,
tables:['products','order_items','orders'],
hints:['(a) is a plain anti-join.','(b): sold at least once, but no non-cancelled order. EXISTS + NOT EXISTS.'],
steps:[
['(a) Never sold',`SELECT p.product_id, p.name
FROM products p
WHERE NOT EXISTS (SELECT 1 FROM order_items oi WHERE oi.product_id = p.product_id);`,'Desk Lamp has never been ordered.'],
['(b) Only in cancelled orders',`SELECT p.product_id, p.name
FROM products p
WHERE EXISTS (SELECT 1 FROM order_items oi JOIN orders o USING (order_id)
              WHERE oi.product_id = p.product_id)
  AND NOT EXISTS (SELECT 1 FROM order_items oi JOIN orders o USING (order_id)
                  WHERE oi.product_id = p.product_id AND o.status <> 'cancelled');`,'No product qualifies here: every product ordered in a cancelled order also sold elsewhere. An empty result can be the right answer.']],
alts:[['(b) with GROUP BY + HAVING',`SELECT oi.product_id
FROM order_items oi JOIN orders o USING (order_id)
GROUP BY oi.product_id
HAVING bool_and(o.status = 'cancelled');`,'bool_and is true only if every row is cancelled. Redshift has BOOL_AND too; elsewhere use MIN/MAX on a CASE.']],
say:`"(a) is an anti-join. (b) is 'exists, and no counter-example exists'. I'd say out loud that an empty result is valid and how I'd test it, by adding a row that should match."`,
dial:{rs:'Same; BOOL_AND supported.',ath:'<code>bool_and</code> exists in Trino; <code>every()</code> too.',sp:'<code>bool_and</code>/<code>every</code> in Spark 3.'},
trap:'An inner join with <code>status = \'cancelled\'</code> returns products that were cancelled once, even if they also sold.'});

Q({id:'same-city-pairs',p:'joins',l:'E',t:'Pairs of customers in the same city',
ask:`List each pair of customers who live in the same city, once per pair.`,
tables:['customers'],
hints:['Self join on city.','Use <code>a.customer_id &lt; b.customer_id</code> to drop self-pairs and mirror pairs.'],
steps:[
['Answer',`SELECT a.city, a.name AS customer_a, b.name AS customer_b
FROM customers a
JOIN customers b
  ON a.city = b.city
 AND a.customer_id < b.customer_id
ORDER BY a.city, a.name, b.name;`,'Hyderabad\'s three customers give 3 pairs; Chennai and Mumbai one each. Jay (NULL city) pairs with no one.']],
ord:1,
say:`"Self join with a strict less-than on the key so each unordered pair appears exactly once. With n people in a city that's n·(n−1)/2 pairs, so on big data I'd warn about the quadratic blow-up."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same; watch out for skewed keys.'},
trap:'Using <code>&lt;&gt;</code> instead of <code>&lt;</code> returns every pair twice.'});

Q({id:'point-in-time',p:'joins',l:'H',core:1,t:'Point-in-time join to an SCD2 dimension',
ask:`<code>dim_customer</code> is an SCD Type 2 table. For each of Anil's orders, show the city he lived in <b>on the order date</b> (not today's city).`,
tables:['orders','dim_customer'],
hints:['Join on the business key and a date range.','valid_from is inclusive, valid_to exclusive: <code>order_date &gt;= valid_from AND order_date &lt; valid_to</code>.'],
steps:[
['Anil\'s history',`SELECT customer_id, city, valid_from, valid_to, is_current
FROM dim_customer
WHERE customer_id = 1
ORDER BY valid_from;`,'He lived in Vizag until 1 Feb 2025.'],
['Range join',`SELECT o.order_id, o.order_date, d.city AS city_at_order_time, d.customer_sk
FROM orders o
JOIN dim_customer d
  ON d.customer_id = o.customer_id
 AND o.order_date >= d.valid_from
 AND o.order_date <  d.valid_to
WHERE o.customer_id = 1
ORDER BY o.order_date;`,'January orders map to Vizag; from February on, Hyderabad. This is how fact tables pick the right surrogate key.']],
ord:1,
say:`"A point-in-time lookup is an equi-join on the business key plus a half-open range on the validity dates. In a warehouse I'd do this once at load time and store customer_sk on the fact, so reports don't repeat the range join."`,
dial:{rs:'Range joins are nested-loop heavy; store the surrogate key on the fact at load time.',ath:'Works; for huge tables pre-join in Glue/Spark.',sp:'Range join; Databricks/Spark may need a range-join hint or bucketing for speed.'},
trap:'Using <code>BETWEEN valid_from AND valid_to</code> double-matches the boundary day when valid_to equals the next row\'s valid_from.'});

/* ---------------- Ranking ---------------- */
P('rank','Top-N & ranking','#',
`<p>"Top N per group", "Nth highest", "first/latest per key". All of these are window ranking + a filter.</p>
<h3>The three ranking functions</h3>
<div class="tw"><table><tr><th>Values</th><th>ROW_NUMBER</th><th>RANK</th><th>DENSE_RANK</th></tr>
<tr><td>300</td><td>1</td><td>1</td><td>1</td></tr><tr><td>200</td><td>2</td><td>2</td><td>2</td></tr><tr><td>200</td><td>3</td><td>2</td><td>2</td></tr><tr><td>100</td><td>4</td><td>4</td><td>3</td></tr></table></div>
<ul>
<li><b>ROW_NUMBER</b>: exactly N rows, ties broken arbitrarily (add a tie-breaker column!). Use for dedupe and "latest row".</li>
<li><b>RANK</b>: ties share a rank, then it skips. "Olympic" ranking.</li>
<li><b>DENSE_RANK</b>: ties share, no gaps. Use for "Nth highest <i>distinct</i> value".</li>
<li>You cannot filter a window function in WHERE (it is computed after WHERE). Wrap it in a CTE/subquery, or use <code>QUALIFY</code> where supported.</li>
</ul>`,
`WITH ranked AS (
  SELECT t.*,
         DENSE_RANK() OVER (PARTITION BY grp ORDER BY metric DESC) AS rnk
  FROM t)
SELECT * FROM ranked WHERE rnk <= 3;

-- Redshift / Snowflake / Databricks shortcut:
-- SELECT * FROM t QUALIFY DENSE_RANK() OVER (...) <= 3;`,
['top N per','Nth highest','first / latest per','best-selling per','ties']);

Q({id:'second-highest',p:'rank',l:'E',core:1,t:'Second-highest salary (handle ties and no result)',
ask:`Return the <b>second-highest distinct salary</b>. If it doesn't exist, return NULL (one row).`,
tables:['employees'],
hints:['DENSE_RANK gives distinct salaries consecutive ranks.','Wrapping in a scalar subquery or MAX() returns NULL instead of no rows.'],
steps:[
['Rank distinct salaries',`SELECT name, salary,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
FROM employees
ORDER BY rnk
LIMIT 5;`,'250k is 1, 180k is 2.'],
['Pick rank 2, NULL-safe',`SELECT MAX(salary) AS second_highest
FROM (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
      FROM employees) r
WHERE rnk = 2;`,'MAX over zero rows returns one NULL row, which satisfies "return NULL if missing".']],
alts:[['Classic: MAX below MAX',`SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);`,'Great for 2nd only. For the Nth it gets ugly, so switch to DENSE_RANK.'],
['OFFSET',`SELECT (SELECT DISTINCT salary FROM employees
        ORDER BY salary DESC OFFSET 1 LIMIT 1) AS second_highest;`,'DISTINCT handles ties; the outer SELECT turns "no row" into NULL.']],
say:`"I use DENSE_RANK so ties at the top don't shift the answer, and wrap it in MAX or a scalar subquery so an empty result becomes NULL. For only the 2nd, MAX below MAX is also fine."`,
dial:{rs:'Same; QUALIFY also works: <code>QUALIFY DENSE_RANK() OVER (ORDER BY salary DESC) = 2</code>.',ath:'Same (no QUALIFY in Athena; use the subquery).',sp:'Same; QUALIFY is supported in Databricks SQL.'},
trap:'ROW_NUMBER = 2 returns 180k here by luck, but if the top two were tied it would return the top salary again.'});

Q({id:'top2-per-dept',p:'rank',l:'M',core:1,t:'Top 2 salaries in each department, ties included',
ask:`For each department, return employees with the <b>top 2 distinct salaries</b>. Include ties. Show department name.`,
tables:['employees','departments'],
hints:['PARTITION BY department, ORDER BY salary DESC.','DENSE_RANK &lt;= 2 keeps ties; ROW_NUMBER would cut them.'],
steps:[
['Rank inside each department',`SELECT d.dept_name, e.name, e.salary,
       DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
FROM employees e
JOIN departments d ON d.dept_id = e.dept_id
ORDER BY d.dept_name, rnk, e.name;`,'In Data Engineering, Meena and Kiran tie at 150k, rank 3.'],
['Filter in an outer query',`WITH ranked AS (
  SELECT d.dept_name, e.name, e.salary,
         DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
  FROM employees e
  JOIN departments d ON d.dept_id = e.dept_id)
SELECT dept_name, name, salary, rnk
FROM ranked
WHERE rnk <= 2
ORDER BY dept_name, rnk, name;`,'Analytics: Priya, then Farhan. Platform: Sneha, then Lakshmi. Sanjay and Divya tie at rank 3 and are out.']],
ord:1,
say:`"Rank inside each partition, then filter outside because WHERE runs before window functions. I'd confirm whether ties should be kept: DENSE_RANK keeps them, ROW_NUMBER gives exactly two."`,
dial:{rs:'QUALIFY available.',ath:'Use the CTE.',sp:'Window.partitionBy("dept").orderBy(desc("salary")) + filter.'},
trap:'Filtering <code>WHERE DENSE_RANK() OVER (…) &lt;= 2</code> directly is an error.'});

Q({id:'rank-compare',p:'rank',l:'E',core:1,t:'ROW_NUMBER vs RANK vs DENSE_RANK side by side',
ask:`Show Analytics and Data Engineering salaries with all three ranking functions over salary (highest first) so the difference is visible.`,
tables:['employees'],
hints:['Use the same OVER clause three times.','Look at the tied 150k and 120k rows.'],
steps:[
['Answer',`SELECT name, salary,
       ROW_NUMBER() OVER w AS row_number,
       RANK()       OVER w AS rank,
       DENSE_RANK() OVER w AS dense_rank
FROM employees
WHERE dept_id IN (10, 20)
WINDOW w AS (ORDER BY salary DESC)
ORDER BY salary DESC, name;`,'At the two 150k rows: ROW_NUMBER 4 and 5, RANK 4 and 4 (next is 6), DENSE_RANK 4 and 4 (next is 5).']],
ord:1,
say:`"ROW_NUMBER is unique, RANK leaves gaps after ties, DENSE_RANK doesn't. The WINDOW clause lets me name the window once."`,
dial:{rs:'No named WINDOW clause: repeat the OVER(...).',ath:'Trino supports the WINDOW clause (recent versions); repeating OVER is safest.',sp:'Spark SQL supports WINDOW.'},
trap:'ROW_NUMBER on ties is non-deterministic: two runs can number Meena and Kiran differently. Add a tie-breaker like emp_id.'});

Q({id:'best-product-per-category',p:'rank',l:'M',t:'Best-selling product in each category',
ask:`Using delivered orders, find the product with the highest revenue in each category. On a tie, keep both.`,
tables:['orders','order_items','products'],
hints:['Aggregate revenue per product first.','Then RANK within category.'],
steps:[
['Revenue per product',`SELECT p.category, p.name, SUM(oi.qty * oi.unit_price) AS revenue
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id AND o.status = 'delivered'
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.category, p.name
ORDER BY p.category, revenue DESC;`,'Aggregate before ranking.'],
['Rank and keep the top',`WITH rev AS (
  SELECT p.category, p.name, SUM(oi.qty * oi.unit_price) AS revenue
  FROM order_items oi
  JOIN orders o   ON o.order_id = oi.order_id AND o.status = 'delivered'
  JOIN products p ON p.product_id = oi.product_id
  GROUP BY p.category, p.name),
ranked AS (
  SELECT rev.*, RANK() OVER (PARTITION BY category ORDER BY revenue DESC) AS rnk
  FROM rev)
SELECT category, name, revenue
FROM ranked WHERE rnk = 1
ORDER BY category;`,'Kindle wins Electronics, Backpack wins Accessories and Notebook wins Stationery.']],
ord:1,
say:`"Two steps: aggregate to product grain, then rank within category. Window functions run after GROUP BY, so I could even rank the SUM directly in the same SELECT."`,
dial:{rs:'QUALIFY can replace the second CTE.',ath:'Same.',sp:'Same.'},
trap:'Ranking line items instead of product totals picks the single biggest line, not the best product.'});

Q({id:'first-order',p:'rank',l:'E',core:1,t:'Each customer\'s first order',
ask:`Return each customer's first order (order_id, date, amount). If two orders share the first date, take the lower order_id.`,
tables:['orders'],
hints:['ROW_NUMBER with ORDER BY order_date, order_id.','Postgres also has DISTINCT ON.'],
steps:[
['ROW_NUMBER',`SELECT customer_id, order_id, order_date, amount
FROM (SELECT o.*,
             ROW_NUMBER() OVER (PARTITION BY customer_id
                                ORDER BY order_date, order_id) AS rn
      FROM orders o) x
WHERE rn = 1
ORDER BY customer_id;`,'The second ORDER BY column is the tie-breaker that makes the result deterministic.']],
alts:[['Postgres DISTINCT ON',`SELECT DISTINCT ON (customer_id) customer_id, order_id, order_date, amount
FROM orders
ORDER BY customer_id, order_date, order_id;`,'Keeps the first row per customer_id in the ORDER BY order. Short, but Postgres-only.'],
['MIN + join back',`SELECT o.customer_id, o.order_id, o.order_date, o.amount
FROM orders o
JOIN (SELECT customer_id, MIN(order_date) AS d FROM orders GROUP BY customer_id) f
  ON f.customer_id = o.customer_id AND f.d = o.order_date
ORDER BY o.customer_id;`,'Works everywhere but returns two rows on a date tie and scans twice.']],
say:`"ROW_NUMBER partitioned by the key, ordered by the date plus a tie-breaker, then rn = 1. In Postgres DISTINCT ON is a nice shortcut, but I'd mention it doesn't exist in Redshift or Athena."`,
dial:{rs:'No DISTINCT ON. ROW_NUMBER or QUALIFY.',ath:'No DISTINCT ON. ROW_NUMBER, or <code>min_by(order_id, order_date)</code> for a single column.',sp:'ROW_NUMBER, or <code>min_by</code>/<code>max_by</code> in Spark 3.'},
trap:'MIN(order_date) with MIN(order_id) in the same GROUP BY mixes values from different rows.'});

Q({id:'lateral-last2',p:'rank',l:'M',t:'Last two orders per customer with LATERAL',
ask:`For each customer, list their <b>two most recent orders</b>. Include customers with no orders (with NULLs).`,
tables:['customers','orders'],
hints:['A LATERAL subquery can reference the outer row and use ORDER BY … LIMIT 2.','LEFT JOIN LATERAL … ON true keeps customers without orders.'],
steps:[
['Answer',`SELECT c.name, o.order_id, o.order_date
FROM customers c
LEFT JOIN LATERAL (
  SELECT order_id, order_date
  FROM orders
  WHERE customer_id = c.customer_id
  ORDER BY order_date DESC
  LIMIT 2) o ON true
ORDER BY c.customer_id, o.order_date DESC;`,'For each customer the subquery runs with that customer\'s id. With an index on (customer_id, order_date) it reads only 2 rows each.']],
ord:1,
say:`"LATERAL is a per-row subquery. It's great in Postgres when a few parents each need their top-N children and there's an index. On Redshift/Athena I'd use ROW_NUMBER instead because LATERAL with LIMIT isn't supported."`,
dial:{rs:'Not supported this way; use ROW_NUMBER &lt;= 2.',ath:'Trino supports LATERAL but not reliably with ORDER BY/LIMIT inside; use ROW_NUMBER.',sp:'Use ROW_NUMBER.'},
trap:'A plain JOIN LATERAL drops Jay. LEFT JOIN LATERAL … ON true keeps him.'});

Q({id:'top-customer-month',p:'rank',l:'M',t:'Top customer by spend in each month',
ask:`For each month, return the customer with the highest delivered spend (keep ties).`,
tables:['orders','customers'],
hints:['Group by month and customer.','RANK over PARTITION BY month ORDER BY spend DESC; window functions can wrap aggregates.'],
steps:[
['Rank aggregates in one SELECT',`WITH m AS (
  SELECT date_trunc('month', o.order_date)::date AS month, c.name,
         SUM(o.amount) AS spend,
         RANK() OVER (PARTITION BY date_trunc('month', o.order_date)::date
                      ORDER BY SUM(o.amount) DESC) AS rnk
  FROM orders o JOIN customers c USING (customer_id)
  WHERE o.status = 'delivered'
  GROUP BY 1, c.name)
SELECT month, name, spend FROM m WHERE rnk = 1 ORDER BY month;`,'The window runs after GROUP BY, so <code>ORDER BY SUM(o.amount)</code> inside OVER is allowed.']],
ord:1,
say:`"Window functions are evaluated after GROUP BY, so I can rank on SUM() directly. Then filter in the outer query."`,
dial:{rs:'Same; QUALIFY shortens it.',ath:'Same.',sp:'Same.'},
trap:'date_trunc returns a timestamp in Postgres; cast to date for clean output.'});

Q({id:'top-pct',p:'rank',l:'M',t:'Top 25% earners with NTILE and PERCENT_RANK',
ask:`Split employees into 4 salary quartiles and list those in the top quartile. Also show each person's percent rank.`,
tables:['employees'],
hints:['NTILE(4) gives bucket numbers 1-4.','PERCENT_RANK = (rank − 1) / (rows − 1).'],
steps:[
['Answer',`SELECT name, salary,
       NTILE(4)       OVER (ORDER BY salary DESC) AS quartile,
       ROUND(PERCENT_RANK() OVER (ORDER BY salary DESC)::numeric, 2) AS pct_rank
FROM employees
ORDER BY salary DESC
LIMIT 6;`,'14 rows into 4 buckets: sizes 4,4,3,3. NTILE puts extra rows in the first buckets.'],
['Top quartile only',`SELECT name, salary
FROM (SELECT name, salary, NTILE(4) OVER (ORDER BY salary DESC) AS q FROM employees) x
WHERE q = 1
ORDER BY salary DESC;`,'Four people. Note NTILE can split tied salaries across buckets.']],
ord:1,
say:`"NTILE makes equal-sized buckets by row count, so ties can be split. If the business means 'salary at or above the 75th percentile', I'd use percentile_cont(0.75) as a threshold instead."`,
dial:{rs:'NTILE and PERCENT_RANK supported.',ath:'Supported.',sp:'Supported.'},
trap:'"Top 25%" by count and "above the 75th percentile value" give different answers with ties.'});

Q({id:'max-in-dept',p:'rank',l:'E',t:'Highest-paid employee(s) in each department',
ask:`List the employee(s) with the maximum salary in each department.`,
tables:['employees'],
hints:['Compare each row with MAX(salary) OVER (PARTITION BY dept_id).','Or a correlated subquery.'],
steps:[
['Window MAX',`SELECT dept_id, name, salary
FROM (SELECT e.*, MAX(salary) OVER (PARTITION BY dept_id) AS dept_max
      FROM employees e
      WHERE dept_id IS NOT NULL) x
WHERE salary = dept_max
ORDER BY dept_id;`,'One scan. Ties would return all tied people.']],
alts:[['Correlated subquery',`SELECT e.dept_id, e.name, e.salary
FROM employees e
WHERE e.dept_id IS NOT NULL
  AND e.salary = (SELECT MAX(salary) FROM employees x WHERE x.dept_id = e.dept_id)
ORDER BY e.dept_id;`,'Readable; modern planners decorrelate it, but a window is usually cheaper on MPP engines.'],
['GROUP BY + join back',`SELECT e.dept_id, e.name, e.salary
FROM employees e
JOIN (SELECT dept_id, MAX(salary) AS m FROM employees GROUP BY dept_id) d
  ON d.dept_id = e.dept_id AND d.m = e.salary
ORDER BY e.dept_id;`,'Classic pre-window answer.']],
say:`"Three ways; I'd write the window version and mention the others. All three keep ties, unlike ROW_NUMBER."`,
dial:{rs:'All work.',ath:'All work; <code>max_by(name, salary)</code> gives one name per group.',sp:'All work; <code>max_by</code> too.'},
trap:'<code>SELECT dept_id, name, MAX(salary) … GROUP BY dept_id</code> is an error in Postgres (name not grouped) and wrong in MySQL.'});

/* ---------------- Running & moving windows ---------------- */
P('running','Running & moving windows','∫',
`<p>Aggregate window functions keep every row and add a total computed over a "frame" of rows around it.</p>
<h3>Frames</h3>
<ul>
<li><code>SUM(x) OVER (PARTITION BY k ORDER BY d)</code> = running total. With ORDER BY and no frame, the default is <code>RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW</code>, which includes <b>all peers</b> with the same d.</li>
<li><code>ROWS BETWEEN 2 PRECEDING AND CURRENT ROW</code> = last 3 <i>rows</i>. If days are missing, that is not the last 3 <i>days</i>.</li>
<li><code>RANGE BETWEEN INTERVAL '2 days' PRECEDING AND CURRENT ROW</code> = last 3 calendar days (Postgres 11+).</li>
<li><code>SUM(x) OVER ()</code> = grand total on every row, for "% of total".</li>
<li><code>LAST_VALUE</code> with the default frame returns the current row. Use <code>ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING</code>.</li>
</ul>`,
`SELECT d, x,
       SUM(x) OVER (PARTITION BY k ORDER BY d
                    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total,
       AVG(x) OVER (PARTITION BY k ORDER BY d
                    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)         AS ma3_rows,
       100.0 * x / SUM(x) OVER (PARTITION BY k)                       AS pct_of_k
FROM t;`,
['running / cumulative','moving / rolling average','% of total','balance','first time it crossed']);

Q({id:'running-total',p:'running',l:'E',core:1,t:'Running revenue per store',
ask:`For each store, show daily revenue and the <b>running total</b> by date.`,
tables:['daily_sales'],
hints:['SUM() OVER (PARTITION BY store ORDER BY sale_date).','Say the frame explicitly.'],
steps:[
['Answer',`SELECT store, sale_date, revenue,
       SUM(revenue) OVER (PARTITION BY store ORDER BY sale_date
                          ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM daily_sales
ORDER BY store, sale_date;`,'The total restarts for each store because of PARTITION BY.']],
ord:1,
say:`"SUM over a window partitioned by store, ordered by date. I write ROWS explicitly: the default RANGE frame would merge rows that share a date and is slower in some engines."`,
dial:{rs:'Redshift requires an explicit frame (ROWS …) for aggregate windows that have ORDER BY.',ath:'Same as Postgres.',sp:'Same; <code>Window.rowsBetween(Window.unboundedPreceding, Window.currentRow)</code>.'},
trap:'Forgetting PARTITION BY gives one running total across both stores.'});

Q({id:'moving-average',p:'running',l:'M',core:1,t:'3-day moving average when days are missing',
ask:`For store HYD, compute a 3-day moving average of revenue. HYD has no rows for 4 and 8 March. Show the ROWS version and a true calendar-day version.`,
tables:['daily_sales'],
hints:['ROWS BETWEEN 2 PRECEDING counts rows, not days.','RANGE BETWEEN INTERVAL \'2 days\' PRECEDING looks at the date values.'],
steps:[
['Rows vs calendar days',`SELECT sale_date, revenue,
       ROUND(AVG(revenue) OVER (ORDER BY sale_date
             ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS ma3_rows,
       ROUND(AVG(revenue) OVER (ORDER BY sale_date
             RANGE BETWEEN INTERVAL '2 days' PRECEDING AND CURRENT ROW), 1) AS ma3_days
FROM daily_sales
WHERE store = 'HYD'
ORDER BY sale_date;`,'On 5 March, ma3_rows averages 2, 3 and 5 March; ma3_days averages only 3 and 5 March (4 is missing).']],
alts:[['Portable: fill the calendar first',`WITH cal AS (
  SELECT d::date AS sale_date
  FROM generate_series(DATE '2025-03-01', DATE '2025-03-10', INTERVAL '1 day') d),
filled AS (
  SELECT c.sale_date, COALESCE(s.revenue, 0) AS revenue
  FROM cal c LEFT JOIN daily_sales s ON s.sale_date = c.sale_date AND s.store = 'HYD')
SELECT sale_date, revenue,
       ROUND(AVG(revenue) OVER (ORDER BY sale_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS ma3
FROM filled ORDER BY sale_date;`,'Missing days count as 0, which may be what finance wants. Ask whether a missing day means zero sales or missing data.']],
ord:1,
say:`"ROWS frames assume one row per day. If days can be missing I either use a RANGE frame with an interval, or build a date spine first. I'd ask whether a missing day is zero sales or a late file."`,
dial:{rs:'No RANGE with intervals; build a date spine and use ROWS.',ath:'Trino supports RANGE with interval offsets in recent versions; the date spine is the safe route.',sp:'<code>rangeBetween</code> on a numeric day number (e.g. unix days).'},
trap:'A 7-day ROWS average over data with gaps silently covers more than 7 days.'});

Q({id:'pct-of-total',p:'running',l:'E',core:1,t:'Each category\'s share of revenue',
ask:`Show delivered revenue per category and its <b>percentage of total</b> revenue.`,
tables:['orders','order_items','products'],
hints:['Aggregate per category first.','SUM(SUM(x)) OVER () gives the grand total on each row.'],
steps:[
['Answer',`SELECT p.category,
       SUM(oi.qty * oi.unit_price) AS revenue,
       ROUND(100.0 * SUM(oi.qty * oi.unit_price)
             / SUM(SUM(oi.qty * oi.unit_price)) OVER (), 2) AS pct_of_total
FROM order_items oi
JOIN orders o   ON o.order_id = oi.order_id AND o.status = 'delivered'
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY revenue DESC;`,'The inner SUM is the GROUP BY aggregate; the outer SUM … OVER () adds those up across all groups.']],
ord:1,
say:`"The nested SUM(SUM()) OVER () looks odd but it's just a window over the grouped result. It avoids a second scan or a cross join to a totals subquery."`,
dial:{rs:'Same; <code>RATIO_TO_REPORT(x) OVER ()</code> also exists.',ath:'Same.',sp:'Same.'},
trap:'Dividing integers gives 0 for small categories; keep the 100.0.'});

Q({id:'cumulative-customers',p:'running',l:'M',t:'Cumulative unique customers over time',
ask:`For each month, show how many <b>new</b> customers placed their first order, and the cumulative number of distinct customers so far.`,
tables:['orders'],
hints:['COUNT(DISTINCT) can\'t be used as a window in Postgres.','Find each customer\'s first order month, count per month, then running SUM.'],
steps:[
['First month per customer',`SELECT customer_id, date_trunc('month', MIN(order_date))::date AS first_month
FROM orders
GROUP BY customer_id
ORDER BY first_month, customer_id;`,'Each customer counted once, in the month they first appeared.'],
['New per month + running total',`WITH firsts AS (
  SELECT customer_id, date_trunc('month', MIN(order_date))::date AS first_month
  FROM orders GROUP BY customer_id)
SELECT first_month AS month,
       COUNT(*) AS new_customers,
       SUM(COUNT(*)) OVER (ORDER BY first_month) AS cumulative_customers
FROM firsts
GROUP BY first_month
ORDER BY month;`,'9 distinct customers by April.']],
ord:1,
say:`"Running COUNT DISTINCT isn't a window function anywhere I'd trust, so I reduce each customer to their first event and then a running SUM of new customers gives the cumulative distinct count."`,
dial:{rs:'COUNT(DISTINCT) is not allowed as a window function; same approach.',ath:'Same approach.',sp:'Same; <code>size(collect_set()) over</code> works but is memory heavy.'},
trap:'Summing monthly COUNT(DISTINCT customer_id) double-counts customers active in several months.'});

Q({id:'running-balance',p:'running',l:'M',t:'First time an account balance fell below 1000',
ask:`Compute a running balance per account from <code>transactions</code>. For each account, return the first transaction after which the balance dropped <b>below 1000</b>.`,
tables:['transactions'],
hints:['Running SUM ordered by txn_ts (tie-break by txn_id).','Then the earliest row where balance &lt; 1000 per account.'],
steps:[
['Running balance',`SELECT account_id, txn_id, txn_ts, amount,
       SUM(amount) OVER (PARTITION BY account_id ORDER BY txn_ts, txn_id
                         ROWS UNBOUNDED PRECEDING) AS balance
FROM transactions
ORDER BY account_id, txn_ts;`,'ROWS UNBOUNDED PRECEDING is short for "from the first row to this one".'],
['First breach per account',`WITH b AS (
  SELECT account_id, txn_id, txn_ts,
         SUM(amount) OVER (PARTITION BY account_id ORDER BY txn_ts, txn_id
                           ROWS UNBOUNDED PRECEDING) AS balance
  FROM transactions)
SELECT DISTINCT ON (account_id) account_id, txn_id, txn_ts, balance
FROM b
WHERE balance < 1000
ORDER BY account_id, txn_ts;`,'A1 never drops below 1000. A2 drops to 500 after txn 6. A3 starts at 700, already below.']],
ord:1,
say:`"Running sum for the balance, then filter and take the first row per account. The tie-breaker on txn_id matters when two transactions share a timestamp."`,
dial:{rs:'Use ROW_NUMBER instead of DISTINCT ON.',ath:'ROW_NUMBER, or <code>min_by(txn_id, txn_ts)</code>.',sp:'ROW_NUMBER.'},
trap:'Filtering balance &lt; 1000 before the window would compute the balance over the filtered rows only.'});

Q({id:'rows-vs-range',p:'running',l:'H',core:1,t:'Running total jumps on duplicate dates (ROWS vs RANGE)',
ask:`A running total over orders sorted only by <b>date</b> shows the same value on two rows. Explain why, using a small dataset with a repeated date.`,
tables:[],
hints:['With ORDER BY and no frame, the default is RANGE … CURRENT ROW.','RANGE includes all "peer" rows with the same ORDER BY value.'],
steps:[
['Default frame vs ROWS',`WITH t(d, amt) AS (VALUES
  (DATE '2025-03-01', 10), (DATE '2025-03-02', 20),
  (DATE '2025-03-02', 30), (DATE '2025-03-03', 40))
SELECT d, amt,
       SUM(amt) OVER (ORDER BY d)                       AS default_range,
       SUM(amt) OVER (ORDER BY d ROWS UNBOUNDED PRECEDING) AS rows_frame
FROM t
ORDER BY d, amt;`,'Both 2 March rows show 60 with the default RANGE frame, because they are peers. The ROWS frame steps 30 → 60, but which of the two comes first is arbitrary.']],
ord:1,
say:`"The default frame is RANGE UNBOUNDED PRECEDING, which treats ties in the ORDER BY as one step. For a row-by-row running total I specify ROWS and add a unique tie-breaker so it's deterministic."`,
dial:{rs:'Redshift forces you to write a frame, which avoids this surprise.',ath:'Same default as Postgres.',sp:'Same default as Postgres.'},
trap:'Even with ROWS, the order of tied rows is not guaranteed without a tie-breaker.'});

Q({id:'last-value-trap',p:'running',l:'M',t:'LAST_VALUE returns the current row',
ask:`For each customer, show every order next to the customer's <b>latest</b> order date using LAST_VALUE. Why does the naive version fail?`,
tables:['orders'],
hints:['The default frame ends at CURRENT ROW.','Extend it to UNBOUNDED FOLLOWING, or use MAX()/FIRST_VALUE DESC.'],
steps:[
['Bug and fix',`SELECT customer_id, order_id, order_date,
       LAST_VALUE(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS last_wrong,
       LAST_VALUE(order_date) OVER (PARTITION BY customer_id ORDER BY order_date
              ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS last_right
FROM orders
WHERE customer_id IN (2, 3)
ORDER BY customer_id, order_date;`,'last_wrong equals the row\'s own date: the frame stops at the current row.']],
alts:[['Simpler: MAX or FIRST_VALUE DESC',`SELECT customer_id, order_id, order_date,
       MAX(order_date) OVER (PARTITION BY customer_id) AS last_order_date
FROM orders
WHERE customer_id IN (2, 3)
ORDER BY customer_id, order_date;`,'No ORDER BY in the window → the frame is the whole partition.']],
ord:1,
say:`"LAST_VALUE with the default frame is a classic bug. I either widen the frame to UNBOUNDED FOLLOWING or use FIRST_VALUE with the order reversed."`,
dial:{rs:'Requires a frame clause anyway.',ath:'Same trap.',sp:'Same trap.'},
trap:'FIRST_VALUE doesn\'t have this problem because the frame always starts at the partition start.'});

/* ---------------- LAG / LEAD ---------------- */
P('lag','LAG/LEAD & period-over-period','⇄',
`<p><code>LAG(x, n, default)</code> reads a previous row, <code>LEAD</code> a following row, inside the window order. Use them for growth, gaps between events and change detection.</p>
<ul>
<li>Month-over-month: aggregate to month first, then LAG over months.</li>
<li>Change detection: <code>x IS DISTINCT FROM LAG(x)</code> flags the rows where a value changes. This is the first step of most gaps-and-islands answers.</li>
<li>Time between events: <code>ts - LAG(ts)</code>; the first row per partition gets NULL.</li>
<li>Missing periods break LAG: a month with no row means LAG returns two months back. Build a calendar first if periods can be missing.</li>
</ul>`,
`SELECT k, period, metric,
       LAG(metric) OVER (PARTITION BY k ORDER BY period)  AS prev_metric,
       ROUND(100.0 * (metric - LAG(metric) OVER w)
             / NULLIF(LAG(metric) OVER w, 0), 1)          AS growth_pct,
       LEAD(period) OVER w                                AS next_period
FROM t
WINDOW w AS (PARTITION BY k ORDER BY period);`,
['previous / next','growth, month over month','days between','changed','within N days']);

Q({id:'mom-growth',p:'lag',l:'E',core:1,t:'Month-over-month revenue growth',
ask:`Delivered revenue per month and the % change from the previous month.`,
tables:['orders'],
hints:['Aggregate to month first.','LAG over the monthly rows; protect the division.'],
steps:[
['Monthly revenue',`SELECT date_trunc('month', order_date)::date AS month, SUM(amount) AS revenue
FROM orders WHERE status = 'delivered'
GROUP BY 1 ORDER BY 1;`,'One row per month.'],
['Add LAG and growth',`WITH m AS (
  SELECT date_trunc('month', order_date)::date AS month, SUM(amount) AS revenue
  FROM orders WHERE status = 'delivered'
  GROUP BY 1)
SELECT month, revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / NULLIF(LAG(revenue) OVER (ORDER BY month), 0), 1) AS growth_pct
FROM m
ORDER BY month;`,'January has no previous month so growth is NULL.']],
ord:1,
say:`"Aggregate to the period grain, then LAG. I'd make sure no month is missing, otherwise LAG compares with two months back; a calendar CTE fixes that."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same; <code>F.lag("revenue").over(w)</code>.'},
trap:'Applying LAG to the raw orders compares orders, not months.'});

Q({id:'days-between-orders',p:'lag',l:'E',core:1,t:'Days between consecutive orders per customer',
ask:`For each order, show the days since that customer's previous order. Then compute the average gap per customer (customers with 2+ orders).`,
tables:['orders'],
hints:['date − date = integer days in Postgres.','AVG ignores the NULL from the first order.'],
steps:[
['Gap per order',`SELECT customer_id, order_id, order_date,
       order_date - LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS days_since_prev
FROM orders
WHERE customer_id IN (1, 3)
ORDER BY customer_id, order_date;`,'Subtracting two DATEs gives an integer number of days.'],
['Average gap',`WITH g AS (
  SELECT customer_id,
         order_date - LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS gap
  FROM orders)
SELECT customer_id, ROUND(AVG(gap), 1) AS avg_days_between, COUNT(gap) + 1 AS orders
FROM g
GROUP BY customer_id
HAVING COUNT(gap) >= 1
ORDER BY avg_days_between;`,'Anil orders every ~19 days.']],
ord:1,
say:`"LAG per customer, subtract dates, then average. AVG and COUNT(gap) ignore the first-order NULL automatically."`,
dial:{rs:'<code>DATEDIFF(day, prev, cur)</code>.',ath:'<code>date_diff(\'day\', prev, cur)</code>.',sp:'<code>datediff(cur, prev)</code>.'},
trap:'An average-of-gaps shortcut: (last − first) / (n − 1) gives the same number with one GROUP BY.'});

Q({id:'status-change',p:'lag',l:'M',t:'Detect status changes',
ask:`From <code>account_status</code>, return only the rows where an account's status <b>changed</b> from the previous day (including the first row per account).`,
tables:['account_status'],
hints:['Compare status with LAG(status).','IS DISTINCT FROM treats the first row (LAG is NULL) as a change.'],
steps:[
['Answer',`SELECT account_id, status_date, status,
       LAG(status) OVER (PARTITION BY account_id ORDER BY status_date) AS prev_status
FROM account_status
ORDER BY account_id, status_date;`,'Look at where status differs from prev_status.'],
['Keep change rows',`SELECT account_id, status_date, prev_status, status
FROM (SELECT a.*, LAG(status) OVER (PARTITION BY account_id ORDER BY status_date) AS prev_status
      FROM account_status a) x
WHERE status IS DISTINCT FROM prev_status
ORDER BY account_id, status_date;`,'Five change events. This is exactly how CDC "only emit changes" works.']],
ord:1,
say:`"Change detection is x IS DISTINCT FROM LAG(x). With <> the first row (NULL previous) would be dropped. This compresses a daily snapshot into a change log."`,
dial:{rs:'If IS DISTINCT FROM is not available, write <code>prev_status IS NULL OR status &lt;&gt; prev_status</code>.',ath:'Supports IS DISTINCT FROM.',sp:'Use <code>NOT (status &lt;=&gt; prev)</code>.'},
trap:'<code>status &lt;&gt; prev_status</code> loses the first row of each account.'});

Q({id:'reorder-30',p:'lag',l:'M',t:'Customers who reordered within 30 days',
ask:`Find customers who placed a delivered order within <b>30 days</b> of a previous delivered order. Show the pair of order dates.`,
tables:['orders'],
hints:['LEAD gives the next order\'s date on the same row.','Filter where next_date − order_date &lt;= 30.'],
steps:[
['Answer',`WITH d AS (
  SELECT customer_id, order_id, order_date,
         LEAD(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS next_date
  FROM orders WHERE status = 'delivered')
SELECT customer_id, order_date, next_date, next_date - order_date AS gap_days
FROM d
WHERE next_date - order_date <= 30
ORDER BY customer_id, order_date;`,'Anil reorders within 30 days several times; Chetan too.']],
alts:[['Self join (any later order, not just the next)',`SELECT DISTINCT a.customer_id
FROM orders a JOIN orders b
  ON b.customer_id = a.customer_id
 AND b.order_date > a.order_date
 AND b.order_date <= a.order_date + 30
WHERE a.status = 'delivered' AND b.status = 'delivered'
ORDER BY 1;`,'If only the customer list is needed, the self join reads naturally. LEAD is cheaper on large tables.']],
ord:1,
say:`"LEAD puts the next order on the same row so the check is a simple subtraction. A self join also works but is a range join, which is expensive at scale."`,
dial:{rs:'DATEDIFF.',ath:'date_diff.',sp:'datediff.'},
trap:'If cancelled orders aren\'t filtered first, LEAD points to a cancelled order.'});

Q({id:'revenue-up-days',p:'lag',l:'E',t:'Days where revenue beat the previous day',
ask:`For store HYD, return days whose revenue was higher than the previous <b>recorded</b> day.`,
tables:['daily_sales'],
hints:['LAG(revenue) over date.'],
steps:[
['Answer',`SELECT sale_date, revenue, prev_revenue
FROM (SELECT sale_date, revenue,
             LAG(revenue) OVER (ORDER BY sale_date) AS prev_revenue
      FROM daily_sales WHERE store = 'HYD') x
WHERE revenue > prev_revenue
ORDER BY sale_date;`,'5 March is compared with 3 March, because 4 March is missing. Say that out loud.']],
ord:1,
say:`"LAG over date. I'd point out that 'previous day' here means previous recorded day; if they mean the calendar day I'd join to a date spine first."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same.'},
trap:'This is the classic "Rising Temperature" question; the self join <code>a.d = b.d + 1</code> answers the calendar-day version.'});

Q({id:'first-last-order',p:'lag',l:'M',t:'First and last order amount on one row',
ask:`For each customer with orders, show first order amount, last order amount and the change.`,
tables:['orders'],
hints:['FIRST_VALUE ordered ASC, and FIRST_VALUE ordered DESC (avoids the LAST_VALUE frame trap).','Then DISTINCT or GROUP BY to get one row per customer.'],
steps:[
['Answer',`SELECT DISTINCT customer_id,
       FIRST_VALUE(amount) OVER (PARTITION BY customer_id ORDER BY order_date)      AS first_amount,
       FIRST_VALUE(amount) OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS last_amount
FROM orders
ORDER BY customer_id;`,'Two FIRST_VALUEs with opposite orders.']],
alts:[['Aggregate version (Postgres arrays)',`SELECT customer_id,
       (array_agg(amount ORDER BY order_date))[1]      AS first_amount,
       (array_agg(amount ORDER BY order_date DESC))[1] AS last_amount
FROM orders GROUP BY customer_id ORDER BY customer_id;`,'Neat in Postgres. In Athena/Spark use <code>min_by(amount, order_date)</code> / <code>max_by</code>.']],
ord:1,
say:`"I use FIRST_VALUE with ascending and descending order instead of LAST_VALUE, so I don't have to remember the frame. In Athena or Spark min_by/max_by is the cleanest."`,
dial:{rs:'Window version; Redshift lacks min_by.',ath:'<code>min_by(amount, order_date), max_by(amount, order_date)</code>.',sp:'<code>min_by</code>/<code>max_by</code> (Spark 3.0+).'},
trap:'DISTINCT over window output is fine here but scans all rows; the aggregate version is cheaper.'});

Q({id:'fail-after-success',p:'lag',l:'M',t:'Jobs that failed right after a success',
ask:`From <code>job_runs</code>, find runs that <b>FAILED</b> when the same job's previous run <b>SUCCEEDED</b>, and how many hours had passed since that success.`,
tables:['job_runs'],
hints:['LAG(status) and LAG(end_ts) per job ordered by start_ts.'],
steps:[
['Answer',`WITH r AS (
  SELECT job_name, run_id, start_ts, status,
         LAG(status) OVER (PARTITION BY job_name ORDER BY start_ts) AS prev_status,
         LAG(end_ts) OVER (PARTITION BY job_name ORDER BY start_ts) AS prev_end
  FROM job_runs)
SELECT job_name, run_id, start_ts,
       ROUND(EXTRACT(EPOCH FROM start_ts - prev_end) / 3600, 1) AS hours_since_success
FROM r
WHERE status = 'FAILED' AND prev_status = 'SUCCEEDED'
ORDER BY start_ts;`,'These are the runs that should page someone: a healthy job just broke.']],
ord:1,
say:`"LAG on status gives the transition. Monitoring usually alerts on the success→failure edge, not on every failure, to avoid alert storms."`,
dial:{rs:'<code>DATEDIFF(minute, prev_end, start_ts)/60.0</code>.',ath:'<code>date_diff(\'minute\', prev_end, start_ts)/60.0</code>.',sp:'<code>(unix_timestamp(start) - unix_timestamp(prev))/3600</code>.'},
trap:'EXTRACT(EPOCH FROM interval) returns seconds; divide by 3600 for hours.'});

module.exports={};
