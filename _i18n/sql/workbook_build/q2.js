const {P,Q}=require('./lib');

/* ---------------- Gaps & islands ---------------- */
P('islands','Gaps & islands','▦',
`<p>"Consecutive days", "streaks", "ranges", "runs of the same status". These are <b>gaps and islands</b>: group rows that follow each other into islands, then aggregate each island.</p>
<h3>Two standard tricks</h3>
<ol>
<li><b>Row-number difference</b> (for sequences): in a run of consecutive dates, <code>date − ROW_NUMBER()</code> is constant. Group by that constant. Dedupe first, or duplicates break the run.</li>
<li><b>Change flag + running sum</b> (for runs of a value): flag 1 where the value changes (<code>LAG</code>), then a running <code>SUM(flag)</code> gives each run an id.</li>
</ol>
<p>Gaps are the opposite: <code>LEAD(x) − x &gt; 1</code> shows where a gap starts, or anti-join to <code>generate_series</code>.</p>`,
`-- islands of consecutive dates
WITH d AS (SELECT DISTINCT user_id, login_date FROM logins),
g AS (
  SELECT user_id, login_date,
         login_date - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date)::int AS grp
  FROM d)
SELECT user_id, MIN(login_date) AS start_date, MAX(login_date) AS end_date, COUNT(*) AS days
FROM g
GROUP BY user_id, grp;`,
['consecutive','streak','longest run','missing numbers','ranges like 1-3, 5-6','in a row']);

Q({id:'consecutive-3',p:'islands',l:'M',core:1,t:'Users who logged in 3+ consecutive days',
ask:`Find users who logged in on at least <b>3 consecutive days</b>. Note u2 has a duplicate login on 4 March.`,
tables:['logins'],
hints:['Remove duplicate (user, date) rows first.','date − ROW_NUMBER() is constant inside a run of consecutive dates.'],
steps:[
['Dedupe + the island key',`WITH d AS (SELECT DISTINCT user_id, login_date FROM logins)
SELECT user_id, login_date,
       ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date) AS rn,
       login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
FROM d
WHERE user_id IN ('u1','u2')
ORDER BY user_id, login_date;`,'For u1, 1–3 March share grp 2025-02-28, and 5–8 March share grp 2025-03-01.'],
['Group islands, keep length ≥ 3',`WITH d AS (SELECT DISTINCT user_id, login_date FROM logins),
g AS (
  SELECT user_id, login_date,
         login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
  FROM d)
SELECT user_id, MIN(login_date) AS streak_start, MAX(login_date) AS streak_end, COUNT(*) AS days
FROM g
GROUP BY user_id, grp
HAVING COUNT(*) >= 3
ORDER BY user_id, streak_start;`,'u1 has two qualifying streaks; u3 one of five days.']],
alts:[['LAG/LEAD for exactly "3 in a row"',`WITH d AS (SELECT DISTINCT user_id, login_date FROM logins),
w AS (SELECT user_id, login_date,
             LAG(login_date, 2) OVER (PARTITION BY user_id ORDER BY login_date) AS two_before
      FROM d)
SELECT DISTINCT user_id
FROM w
WHERE login_date - two_before = 2
ORDER BY user_id;`,'If the row two places back is exactly 2 days earlier, the 3 rows are consecutive. Simple, but only answers yes/no.']],
ord:1,
say:`"It's gaps and islands. After removing duplicates, subtracting the row number from the date gives the same value for every day in a run. Group by user and that key, and the count is the streak length."`,
dial:{rs:'<code>DATEADD(day, -ROW_NUMBER() OVER (...), login_date)</code>.',ath:'<code>date_add(\'day\', -ROW_NUMBER() OVER (...), login_date)</code>.',sp:'<code>date_sub(login_date, row_number() over w)</code>.'},
trap:'Without DISTINCT, u2\'s duplicate 4 March row shifts the row number and splits the island.'});

Q({id:'longest-streak',p:'islands',l:'M',core:1,t:'Longest login streak per user',
ask:`For every user, return their <b>longest</b> streak of consecutive login days (users with one login have a streak of 1).`,
tables:['logins'],
hints:['Build the islands as in the previous question.','Then MAX(length) per user.'],
steps:[
['Answer',`WITH d AS (SELECT DISTINCT user_id, login_date FROM logins),
g AS (
  SELECT user_id,
         login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
  FROM d),
islands AS (
  SELECT user_id, COUNT(*) AS len FROM g GROUP BY user_id, grp)
SELECT user_id, MAX(len) AS longest_streak
FROM islands
GROUP BY user_id
ORDER BY longest_streak DESC, user_id;`,'u3 wins with 5 days.']],
ord:1,
say:`"Same island trick, then a second aggregation. This is the SQL equivalent of the 'longest consecutive sequence' coding question."`,
dial:{rs:'DATEADD.',ath:'date_add.',sp:'date_sub.'},
trap:'If the "streak" is in weeks or months, convert to a period number first (e.g. months since epoch).'});

Q({id:'missing-ids',p:'islands',l:'E',core:1,t:'Find missing ticket numbers',
ask:`Ticket ids should run from 1 to the max id without gaps. Which ids are missing?`,
tables:['tickets'],
hints:['Generate every id from 1 to MAX with generate_series.','Anti-join to the table.'],
steps:[
['generate_series anti-join',`SELECT s.id AS missing_id
FROM generate_series(1, (SELECT MAX(ticket_id) FROM tickets)) AS s(id)
WHERE NOT EXISTS (SELECT 1 FROM tickets t WHERE t.ticket_id = s.id)
ORDER BY s.id;`,'4, 7, 8, 12, 13 and 14 are missing.']],
alts:[['Gap ranges with LEAD (no number generator)',`SELECT ticket_id + 1 AS gap_start, next_id - 1 AS gap_end
FROM (SELECT ticket_id, LEAD(ticket_id) OVER (ORDER BY ticket_id) AS next_id FROM tickets) x
WHERE next_id - ticket_id > 1
ORDER BY gap_start;`,'Returns ranges (4–4, 7–8, 12–14) instead of one row per id. Scales to billions because it never generates the full range.']],
ord:1,
say:`"If the range is small I generate all ids and anti-join. On a huge table I'd use LEAD to find gap ranges, because generating every number is wasteful."`,
dial:{rs:'generate_series runs only on the leader node; use LEAD, or a numbers table.',ath:'<code>CROSS JOIN UNNEST(sequence(1, max_id)) AS s(id)</code>.',sp:'<code>spark.range(1, max+1)</code> or <code>explode(sequence(1, max))</code>.'},
trap:'Generating 1..MAX misses ids missing at the very end (after the max) — only the business knows the true upper bound.'});

Q({id:'id-ranges',p:'islands',l:'M',t:'Compress ids into ranges like "1-3, 5-6"',
ask:`Turn the ticket ids into a compact string of ranges: <code>1-3, 5-6, 9-11, 15</code>.`,
tables:['tickets'],
hints:['id − ROW_NUMBER() is constant within a consecutive run.','Format each island, then string_agg in order.'],
steps:[
['Islands',`SELECT ticket_id, ticket_id - ROW_NUMBER() OVER (ORDER BY ticket_id) AS grp
FROM tickets ORDER BY ticket_id;`,'Each run shares a grp value.'],
['Format and aggregate',`WITH g AS (
  SELECT ticket_id, ticket_id - ROW_NUMBER() OVER (ORDER BY ticket_id) AS grp FROM tickets),
r AS (
  SELECT MIN(ticket_id) AS lo, MAX(ticket_id) AS hi FROM g GROUP BY grp)
SELECT string_agg(CASE WHEN lo = hi THEN lo::text ELSE lo || '-' || hi END, ', ' ORDER BY lo) AS ranges
FROM r;`,'One row, ready for a report.']],
say:`"Classic islands on integers. Then a CASE to print single values without a dash, and string_agg ordered by the range start."`,
dial:{rs:'LISTAGG(… , \', \') WITHIN GROUP (ORDER BY lo).',ath:'array_join(array_agg(… ORDER BY lo), \', \').',sp:'concat_ws over a sorted collect_list (sort_array of structs).'},
trap:'Without ORDER BY inside the aggregate, the ranges can come out in any order.'});

Q({id:'status-runs',p:'islands',l:'M',core:1,t:'Compress daily status into runs',
ask:`Compress <code>account_status</code> into one row per run of the same status: account, status, from, to, days.`,
tables:['account_status'],
hints:['Flag rows where status changes (LAG).','Running SUM of the flag numbers the runs.'],
steps:[
['Change flag and run id',`WITH f AS (
  SELECT a.*,
         CASE WHEN status IS DISTINCT FROM LAG(status) OVER (PARTITION BY account_id ORDER BY status_date)
              THEN 1 ELSE 0 END AS changed
  FROM account_status a)
SELECT account_id, status_date, status, changed,
       SUM(changed) OVER (PARTITION BY account_id ORDER BY status_date ROWS UNBOUNDED PRECEDING) AS run_id
FROM f ORDER BY account_id, status_date;`,'Every change starts a new run_id.'],
['Group by run',`WITH f AS (
  SELECT a.*,
         CASE WHEN status IS DISTINCT FROM LAG(status) OVER (PARTITION BY account_id ORDER BY status_date)
              THEN 1 ELSE 0 END AS changed
  FROM account_status a),
r AS (
  SELECT f.*, SUM(changed) OVER (PARTITION BY account_id ORDER BY status_date ROWS UNBOUNDED PRECEDING) AS run_id
  FROM f)
SELECT account_id, status, MIN(status_date) AS from_date, MAX(status_date) AS to_date, COUNT(*) AS days
FROM r
GROUP BY account_id, run_id, status
ORDER BY account_id, from_date;`,'A1 was active, then suspended, then active again: three runs, not two.']],
ord:1,
say:`"Grouping by status alone would merge the two separate 'active' periods. The change-flag running sum gives each run its own id. This is how you turn daily snapshots into an SCD2-style history."`,
dial:{rs:'Replace IS DISTINCT FROM with an explicit NULL check.',ath:'Same.',sp:'Same with <code>F.sum("changed").over(w)</code>.'},
trap:'GROUP BY account_id, status gives A1 active 1–6 March, which is wrong.'});

Q({id:'consecutive-failures',p:'islands',l:'M',core:1,t:'Jobs that failed 3 times in a row',
ask:`Find jobs with <b>3 or more consecutive FAILED runs</b>. Show the job, first and last failed run, and the count.`,
tables:['job_runs'],
hints:['Islands of the same status per job.','Use ROW_NUMBER per job minus ROW_NUMBER per (job, status).'],
steps:[
['Two row numbers',`SELECT job_name, run_id, status,
       ROW_NUMBER() OVER (PARTITION BY job_name ORDER BY start_ts)
     - ROW_NUMBER() OVER (PARTITION BY job_name, status ORDER BY start_ts) AS grp
FROM job_runs
WHERE job_name = 'glue_orders'
ORDER BY start_ts;`,'The difference stays constant while the status stays the same.'],
['Islands of FAILED, length ≥ 3',`WITH g AS (
  SELECT job_name, run_id, start_ts, status,
         ROW_NUMBER() OVER (PARTITION BY job_name ORDER BY start_ts)
       - ROW_NUMBER() OVER (PARTITION BY job_name, status ORDER BY start_ts) AS grp
  FROM job_runs)
SELECT job_name, MIN(start_ts) AS first_failure, MAX(start_ts) AS last_failure, COUNT(*) AS failures
FROM g
WHERE status = 'FAILED'
GROUP BY job_name, grp
HAVING COUNT(*) >= 3;`,'glue_orders failed 3 to 5 March. glue_customers failed only once.']],
say:`"The difference of two row numbers, one per job and one per job and status, is the classic islands key for runs of a value. It's the SQL behind a 'page me after 3 consecutive failures' alert."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same.'},
trap:'Counting all failures per job ignores whether they were consecutive: three failures spread over a month should not page anyone.'});

Q({id:'date-gaps',p:'islands',l:'E',t:'Missing sales days per store',
ask:`For each store, list gaps in <code>daily_sales</code>: the first and last missing date between two recorded days.`,
tables:['daily_sales'],
hints:['LEAD(sale_date) per store.','A gap exists when next_date − sale_date &gt; 1.'],
steps:[
['Answer',`SELECT store, sale_date + 1 AS gap_from, next_date - 1 AS gap_to, next_date - sale_date - 1 AS missing_days
FROM (SELECT store, sale_date,
             LEAD(sale_date) OVER (PARTITION BY store ORDER BY sale_date) AS next_date
      FROM daily_sales) x
WHERE next_date - sale_date > 1
ORDER BY store, gap_from;`,'HYD is missing 4 March and 8 March. BLR has no gaps.']],
ord:1,
say:`"LEAD per store and compare. This is my go-to check for late or missing daily partitions in S3 or a landing table."`,
dial:{rs:'DATEADD/DATEDIFF.',ath:'date_add/date_diff.',sp:'date_add/datediff.'},
trap:'This finds gaps between recorded days only; a store missing its first or last day needs a date spine.'});

/* ---------------- Sessions & funnels ---------------- */
P('session','Sessions & funnels','⏱',
`<p>Clickstream questions: split events into <b>sessions</b> by inactivity, and measure <b>funnels</b> (view → cart → purchase).</p>
<ul>
<li>Sessionization = gaps and islands on time: flag an event as a new session when the gap since the previous event is over N minutes (or it's the first), then running-SUM the flags.</li>
<li>Funnels: count distinct users who reached each step. "Ordered funnel" means step 2 happened <i>after</i> step 1, which needs timestamps (MIN per step, then compare).</li>
<li>Rolling distinct users (e.g. 7-day active users) can't use COUNT(DISTINCT) OVER in Postgres; join a date spine to events in the window.</li>
</ul>`,
`WITH f AS (
  SELECT e.*,
         CASE WHEN LAG(event_time) OVER w IS NULL
                OR event_time - LAG(event_time) OVER w > INTERVAL '30 minutes'
              THEN 1 ELSE 0 END AS new_session
  FROM events e
  WINDOW w AS (PARTITION BY user_id ORDER BY event_time))
SELECT f.*, SUM(new_session) OVER (PARTITION BY user_id ORDER BY event_time
                                   ROWS UNBOUNDED PRECEDING) AS session_no
FROM f;`,
['session','30 minutes of inactivity','funnel','conversion','time to purchase','active users']);

Q({id:'sessionize',p:'session',l:'M',core:1,t:'Sessionize events with a 30-minute timeout',
ask:`Assign a <b>session number</b> per user. A new session starts when more than 30 minutes pass since the user's previous event.`,
tables:['events'],
hints:['LAG(event_time) per user.','Flag new sessions, running SUM of the flag.'],
steps:[
['Gap and flag',`SELECT user_id, event_time, event_type,
       event_time - LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) AS gap,
       CASE WHEN LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) IS NULL
              OR event_time - LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) > INTERVAL '30 minutes'
            THEN 1 ELSE 0 END AS new_session
FROM events
WHERE user_id IN ('u1','u2')
ORDER BY user_id, event_time;`,'u1 at 11:00 is 1h40 after 09:20, so it starts session 2.'],
['Running sum = session number',`WITH f AS (
  SELECT e.*,
         CASE WHEN LAG(event_time) OVER w IS NULL
                OR event_time - LAG(event_time) OVER w > INTERVAL '30 minutes'
              THEN 1 ELSE 0 END AS new_session
  FROM events e
  WINDOW w AS (PARTITION BY user_id ORDER BY event_time))
SELECT user_id, event_time, event_type,
       SUM(new_session) OVER (PARTITION BY user_id ORDER BY event_time ROWS UNBOUNDED PRECEDING) AS session_no,
       user_id || '-' || SUM(new_session) OVER (PARTITION BY user_id ORDER BY event_time ROWS UNBOUNDED PRECEDING) AS session_id
FROM f
ORDER BY user_id, event_time;`,'u5\'s 12:50 event is 50 minutes after 12:00, so it opens session 2.']],
ord:1,
say:`"Sessionization is islands on time: flag the first event and any event after a 30-minute gap, then a running sum of flags is the session number. I'd concatenate user and number for a global session id."`,
dial:{rs:'<code>DATEDIFF(minute, prev, event_time) &gt; 30</code>.',ath:'<code>date_diff(\'minute\', prev, event_time) &gt; 30</code>.',sp:'Same pattern; Spark also has <code>session_window()</code> for streaming/batch.'},
trap:'Forgetting the IS NULL branch puts every user\'s first event in session 0.'});

Q({id:'session-stats',p:'session',l:'M',t:'Session duration and events per session',
ask:`Using the 30-minute sessions, report per session: start, end, duration in minutes, event count and whether it contained a purchase.`,
tables:['events'],
hints:['Build session numbers first.','Then GROUP BY user and session; bool_or for "contains purchase".'],
steps:[
['Answer',`WITH f AS (
  SELECT e.*,
         CASE WHEN LAG(event_time) OVER w IS NULL
                OR event_time - LAG(event_time) OVER w > INTERVAL '30 minutes' THEN 1 ELSE 0 END AS new_session
  FROM events e WINDOW w AS (PARTITION BY user_id ORDER BY event_time)),
s AS (
  SELECT f.*, SUM(new_session) OVER (PARTITION BY user_id ORDER BY event_time ROWS UNBOUNDED PRECEDING) AS session_no
  FROM f)
SELECT user_id, session_no,
       MIN(event_time) AS session_start,
       MAX(event_time) AS session_end,
       (EXTRACT(EPOCH FROM MAX(event_time) - MIN(event_time)) / 60)::int AS minutes,
       COUNT(*) AS events,
       bool_or(event_type = 'purchase') AS purchased
FROM s
GROUP BY user_id, session_no
ORDER BY user_id, session_no;`,'Single-event sessions have duration 0, which most analytics tools also report.']],
ord:1,
say:`"Sessionize, then aggregate per session. I'd mention that a single-event session has zero duration, and some teams add a default (e.g. time on last page is unknown)."`,
dial:{rs:'BOOL_OR exists; DATEDIFF for minutes.',ath:'bool_or exists; date_diff.',sp:'bool_or / max(cast(... as int)).'},
trap:'Counting sessions with COUNT(DISTINCT session_no) across users is wrong: session numbers restart per user.'});

Q({id:'funnel',p:'session',l:'M',core:1,t:'View → cart → purchase funnel',
ask:`Count distinct users at each funnel step (view, cart, purchase) and the conversion from the previous step and from the top.`,
tables:['events'],
hints:['COUNT(DISTINCT user_id) FILTER per step.','Unpivot to rows to compute step-to-step conversion with LAG.'],
steps:[
['Users per step (one row)',`SELECT COUNT(DISTINCT user_id) FILTER (WHERE event_type = 'view')     AS viewed,
       COUNT(DISTINCT user_id) FILTER (WHERE event_type = 'cart')     AS carted,
       COUNT(DISTINCT user_id) FILTER (WHERE event_type = 'purchase') AS purchased
FROM events;`,'5 viewed, 4 carted, 2 purchased.'],
['Funnel table with conversions',`WITH steps(step_no, step) AS (VALUES (1,'view'),(2,'cart'),(3,'purchase')),
counts AS (
  SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
  FROM steps s LEFT JOIN events e ON e.event_type = s.step
  GROUP BY s.step_no, s.step)
SELECT step, users,
       ROUND(100.0 * users / LAG(users) OVER (ORDER BY step_no), 1)          AS pct_of_prev,
       ROUND(100.0 * users / FIRST_VALUE(users) OVER (ORDER BY step_no), 1)  AS pct_of_top
FROM counts
ORDER BY step_no;`,'A steps table keeps the funnel order and shows zero for a step nobody reached.']],
ord:1,
say:`"I count distinct users per step. Then I'd ask whether the funnel must be ordered: this version counts a user who purchased without viewing. The ordered version checks timestamps."`,
dial:{rs:'SUM(CASE…) instead of FILTER; COUNT(DISTINCT CASE WHEN … THEN user_id END).',ath:'FILTER works.',sp:'countDistinct(when(...)).'},
trap:'COUNT(*) per step counts events, not users: u1 has three views.'});

Q({id:'ordered-funnel',p:'session',l:'H',t:'Ordered funnel: cart after view, purchase after cart',
ask:`Count users who did <b>view</b>, then <b>cart</b> after their first view, then <b>purchase</b> after that cart.`,
tables:['events'],
hints:['Get MIN(time) of view per user, then the first cart after it, then the first purchase after that.','Conditional MIN with FILTER, step by step.'],
steps:[
['Answer',`WITH v AS (
  SELECT user_id, MIN(event_time) AS t_view FROM events WHERE event_type = 'view' GROUP BY user_id),
c AS (
  SELECT v.user_id, v.t_view, MIN(e.event_time) AS t_cart
  FROM v JOIN events e ON e.user_id = v.user_id AND e.event_type = 'cart' AND e.event_time > v.t_view
  GROUP BY v.user_id, v.t_view),
p AS (
  SELECT c.user_id, MIN(e.event_time) AS t_purchase
  FROM c JOIN events e ON e.user_id = c.user_id AND e.event_type = 'purchase' AND e.event_time > c.t_cart
  GROUP BY c.user_id)
SELECT (SELECT COUNT(*) FROM v) AS viewed,
       (SELECT COUNT(*) FROM c) AS carted_after_view,
       (SELECT COUNT(*) FROM p) AS purchased_after_cart;`,'Each step only counts if it happens after the previous step\'s timestamp.']],
say:`"An ordered funnel chains timestamps: first view, first cart after that view, first purchase after that cart. Product teams often also want a time limit, like within one session or 24 hours, which is one more condition in each join."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same; or collect a sorted list of events per user and check with a UDF.'},
trap:'Comparing MIN(view) &lt; MIN(cart) &lt; MIN(purchase) per user misses users whose first cart was before any view but a later cart wasn\'t.'});

Q({id:'time-to-purchase',p:'session',l:'M',t:'Time from first view to first purchase',
ask:`For users who purchased, how many minutes passed between their first view and first purchase?`,
tables:['events'],
hints:['MIN(event_time) FILTER for each type per user.'],
steps:[
['Answer',`SELECT user_id,
       MIN(event_time) FILTER (WHERE event_type = 'view')     AS first_view,
       MIN(event_time) FILTER (WHERE event_type = 'purchase') AS first_purchase,
       (EXTRACT(EPOCH FROM MIN(event_time) FILTER (WHERE event_type = 'purchase')
                         - MIN(event_time) FILTER (WHERE event_type = 'view')) / 60)::int AS minutes_to_purchase
FROM events
GROUP BY user_id
HAVING MIN(event_time) FILTER (WHERE event_type = 'purchase') IS NOT NULL
ORDER BY user_id;`,'One pass, one row per user.']],
ord:1,
say:`"Conditional MIN per event type in one GROUP BY, then subtract. HAVING keeps only purchasers."`,
dial:{rs:'MIN(CASE WHEN … THEN event_time END); DATEDIFF(minute, …).',ath:'FILTER works; date_diff(\'minute\', …).',sp:'min(when(...)).'},
trap:'Subtracting two timestamps in Postgres gives an INTERVAL; EXTRACT(EPOCH) converts it to seconds.'});

Q({id:'rolling-active',p:'session',l:'H',t:'Rolling 3-day active users',
ask:`For each day from 1 to 8 March, count distinct users who logged in that day or in the previous 2 days.`,
tables:['logins'],
hints:['COUNT(DISTINCT) OVER isn\'t allowed in Postgres.','Generate the days, join logins in the window [day−2, day], then COUNT DISTINCT per day.'],
steps:[
['Answer',`SELECT d::date AS day,
       COUNT(DISTINCT l.user_id) AS active_3d
FROM generate_series(DATE '2025-03-01', DATE '2025-03-08', INTERVAL '1 day') AS d
LEFT JOIN logins l
  ON l.login_date BETWEEN d::date - 2 AND d::date
GROUP BY d
ORDER BY day;`,'Each day pulls in three days of logins, and COUNT(DISTINCT) removes repeats.']],
ord:1,
say:`"Rolling distinct counts can't be a window function, so I join a calendar to the facts on a date range and count distinct per calendar day. For 7-day or 28-day active users on big data, I'd precompute daily user sets or use HyperLogLog sketches."`,
dial:{rs:'No generate_series on tables; use a calendar table.',ath:'<code>UNNEST(sequence(date \'2025-03-01\', date \'2025-03-08\', interval \'1\' day))</code>.',sp:'<code>explode(sequence(...))</code>.'},
trap:'Summing daily distinct users over 3 days counts a user who logged in on all three days three times.'});

/* ---------------- Dedupe & CDC ---------------- */
P('dedupe','Dedupe & latest record (CDC)','⧉',
`<p>Every pipeline has duplicates: retries, at-least-once delivery, replayed files, CDC streams with many versions of a row. Know these moves cold.</p>
<ul>
<li><b>Latest version per key</b>: <code>ROW_NUMBER() OVER (PARTITION BY key ORDER BY updated_at DESC, lsn DESC) = 1</code>. Always add a tie-breaker (log sequence number, file name, offset).</li>
<li><b>Exact duplicate rows</b>: <code>SELECT DISTINCT</code>, or GROUP BY all columns.</li>
<li><b>Delete duplicates in place</b>: Postgres can use <code>ctid</code>; Redshift and Athena usually rebuild (CTAS / INSERT OVERWRITE) or use an Iceberg MERGE/DELETE.</li>
<li><b>Apply CDC</b>: take the latest op per key; deletes remove the key; inserts/updates upsert it.</li>
<li><b>Idempotent loads</b>: re-running a load must not double the data: anti-join, MERGE, or delete-then-insert the partition.</li>
</ul>`,
`WITH ranked AS (
  SELECT s.*,
         ROW_NUMBER() OVER (PARTITION BY customer_id
                            ORDER BY updated_at DESC, lsn DESC) AS rn
  FROM stg_customer_cdc s)
SELECT * FROM ranked WHERE rn = 1;`,
['latest / most recent per','duplicates','keep one','CDC','idempotent','re-run']);

Q({id:'latest-cdc',p:'dedupe',l:'E',core:1,t:'Latest version of each record from a CDC feed',
ask:`<code>stg_customer_cdc</code> has several versions per customer. Return the latest version of each. Customer 5 has two versions with the <b>same timestamp</b>.`,
tables:['stg_customer_cdc'],
hints:['ROW_NUMBER per customer ordered by updated_at DESC.','What breaks the tie for customer 5? Use lsn.'],
steps:[
['Rank versions',`SELECT customer_id, city, op, updated_at, lsn,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
FROM stg_customer_cdc
ORDER BY customer_id, rn;`,'For customer 5 the lsn decides: 1003 (Chennai) is newer.'],
['Keep rn = 1',`SELECT customer_id, name, city, op, updated_at
FROM (SELECT s.*,
             ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
      FROM stg_customer_cdc s) x
WHERE rn = 1
ORDER BY customer_id;`,'Four keys, four rows. The latest op for customer 9 is a delete (D).']],
ord:1,
say:`"ROW_NUMBER partitioned by the business key, newest first, with the log sequence number as a tie-breaker so the result is deterministic. Without it, two runs could pick different versions for customer 5."`,
dial:{rs:'QUALIFY ROW_NUMBER() … = 1.',ath:'Subquery; or <code>max_by(row(...), lsn)</code>.',sp:'Window + filter, or <code>max_by(struct(...), lsn)</code>.'},
trap:'MAX(updated_at) + join back returns both of customer 5\'s rows.'});

Q({id:'exact-dupes',p:'dedupe',l:'E',core:1,t:'Find and count exact duplicate rows',
ask:`Find rows in <code>stg_customer_cdc</code> that are <b>exact duplicates</b> (all columns equal), and how many copies exist.`,
tables:['stg_customer_cdc'],
hints:['GROUP BY every column, HAVING COUNT(*) &gt; 1.'],
steps:[
['Answer',`SELECT customer_id, name, city, op, updated_at, lsn, COUNT(*) AS copies
FROM stg_customer_cdc
GROUP BY customer_id, name, city, op, updated_at, lsn
HAVING COUNT(*) > 1;`,'Kavya\'s insert arrived twice: a typical at-least-once delivery duplicate.']],
alts:[['Hash the whole row',`SELECT md5(ROW(s.*)::text) AS row_hash, COUNT(*) AS copies
FROM stg_customer_cdc s
GROUP BY 1
HAVING COUNT(*) > 1;`,'Hashing the row text is handy for wide tables and for comparing source vs target.']],
say:`"GROUP BY all columns with HAVING > 1. For wide tables I hash the row. Then I'd ask where duplicates come from: a retried Glue job, a replayed Kinesis shard, or a file landed twice."`,
dial:{rs:'<code>MD5(col1 || \'|\' || col2 …)</code>; no ROW(t.*) text.',ath:'<code>to_hex(md5(to_utf8(concat_ws(\'|\', …))))</code>.',sp:'<code>sha2(concat_ws("|", *cols), 256)</code>.'},
trap:'GROUP BY treats NULLs as equal, which is what you want for duplicates, but = in a join does not.'});

Q({id:'delete-dupes',p:'dedupe',l:'M',core:1,t:'Delete duplicates, keep one row',
ask:`<code>logins</code> has a duplicate row for u2 on 4 March. Delete duplicates and keep one copy, then show u2's rows.`,
tables:['logins'],
hints:['Postgres rows have a physical id, <code>ctid</code>.','Delete every row whose ctid isn\'t the first in its group.'],
steps:[
['Delete with ctid, then check',`DELETE FROM logins a
USING logins b
WHERE a.user_id = b.user_id
  AND a.login_date = b.login_date
  AND a.ctid > b.ctid;

SELECT user_id, login_date FROM logins WHERE user_id = 'u2' ORDER BY login_date;`,'The DELETE removed 1 row. (Changes are rolled back after each run here.)']],
alts:[['Rebuild the table (works everywhere)',`CREATE TABLE logins_dedup AS SELECT DISTINCT * FROM logins;
TRUNCATE logins;
INSERT INTO logins SELECT * FROM logins_dedup;
DROP TABLE logins_dedup;

SELECT COUNT(*) AS rows_after FROM logins;`,'This is the Redshift pattern (often in one transaction). In Athena on Iceberg you can also use <code>INSERT OVERWRITE</code> or a MERGE.'],
['ROW_NUMBER + ctid',`DELETE FROM logins
WHERE ctid IN (
  SELECT ctid FROM (
    SELECT ctid, ROW_NUMBER() OVER (PARTITION BY user_id, login_date ORDER BY ctid) AS rn
    FROM logins) x
  WHERE rn > 1);

SELECT COUNT(*) AS rows_after FROM logins;`,'Same result; easy to adapt when you want to keep the newest copy instead.']],
say:`"In Postgres I use ctid to tell identical rows apart. Redshift has no ctid, so there I rebuild with SELECT DISTINCT or ROW_NUMBER into a new table and swap. On an Iceberg table in Athena, I'd rewrite the affected partitions."`,
dial:{rs:'No ctid. CTAS + swap, or <code>DELETE … USING</code> on a key column if one exists.',ath:'Plain S3 tables can\'t DELETE; Iceberg tables support DELETE/MERGE.',sp:'<code>dropDuplicates()</code> then overwrite the partition.'},
trap:'TRUNCATE in Redshift commits immediately, so the rebuild pattern there uses DELETE inside a transaction or an ALTER TABLE … RENAME swap.'});

Q({id:'apply-cdc',p:'dedupe',l:'H',core:1,t:'Apply a CDC batch to get the final customer list',
ask:`Starting from <code>customers</code> (id, name, city), apply the CDC batch: latest change per key wins, <b>D</b> deletes the key, I/U upsert. Return the final rows for the affected and unaffected customers.`,
tables:['customers','stg_customer_cdc'],
hints:['Reduce the CDC to the latest row per key first.','Final = (current rows whose key is not in the CDC) UNION ALL (latest CDC rows that are not deletes).'],
steps:[
['Latest change per key',`SELECT customer_id, name, city, op
FROM (SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
      FROM stg_customer_cdc s) x
WHERE rn = 1
ORDER BY customer_id;`,'3 → Pune, 5 → Chennai, 9 → delete, 11 → insert.'],
['Union untouched + upserts',`WITH latest AS (
  SELECT * FROM (SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
                 FROM stg_customer_cdc s) x
  WHERE rn = 1)
SELECT c.customer_id, c.name, c.city, 'unchanged' AS change
FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM latest l WHERE l.customer_id = c.customer_id)
UNION ALL
SELECT customer_id, name, city, CASE op WHEN 'I' THEN 'inserted' ELSE 'updated' END
FROM latest
WHERE op <> 'D'
ORDER BY customer_id;`,'Indu (9) is gone, Kavya (11) is new, Chetan and Esha changed city. This is the "rebuild the snapshot" way, used for Athena tables without MERGE.']],
ord:1,
say:`"First collapse the batch to one row per key, because applying versions one by one is slow and order-sensitive. Then either MERGE into the target, or rebuild: untouched rows plus non-delete latest rows. Iceberg tables can take the MERGE directly."`,
dial:{rs:'MERGE INTO is supported; or DELETE … USING + INSERT in a transaction.',ath:'MERGE INTO works on Iceberg tables only.',sp:'Delta/Iceberg MERGE INTO, or the union rebuild with an overwrite.'},
trap:'Applying the batch without first reducing to one row per key makes MERGE fail ("multiple source rows matched") or apply an older version last.'});

Q({id:'dup-payments',p:'dedupe',l:'H',core:1,t:'Duplicate payments within 10 minutes',
ask:`Flag possible duplicate payments: same account, same amount, within <b>10 minutes</b> of the previous same-amount transaction.`,
tables:['transactions'],
hints:['Partition by account AND amount, order by time.','Compare with LAG(txn_ts).'],
steps:[
['Answer',`SELECT account_id, txn_id, txn_ts, amount, prev_ts,
       txn_ts - prev_ts AS gap
FROM (SELECT t.*,
             LAG(txn_ts) OVER (PARTITION BY account_id, amount ORDER BY txn_ts) AS prev_ts
      FROM transactions t) x
WHERE txn_ts - prev_ts <= INTERVAL '10 minutes'
ORDER BY account_id, txn_ts;`,'A1 txn 3 (5 min after txn 2) and A3 txn 10 (3 min after txn 9). A3 txn 11 is 24 minutes later, so it\'s not flagged.']],
alts:[['Self join (catches any earlier match in the window)',`SELECT b.account_id, b.txn_id, a.txn_id AS earlier_txn, b.txn_ts - a.txn_ts AS gap
FROM transactions a
JOIN transactions b
  ON b.account_id = a.account_id
 AND b.amount = a.amount
 AND b.txn_ts > a.txn_ts
 AND b.txn_ts <= a.txn_ts + INTERVAL '10 minutes'
ORDER BY b.account_id, b.txn_id;`,'The self join finds every pair inside the window, not only the immediately previous one.']],
ord:1,
say:`"Partitioning by account and amount lets LAG look at the previous identical payment. It's a near-duplicate, not an exact duplicate, so the business decides the window. On streaming data the same logic runs in Flink or Spark with a watermark."`,
dial:{rs:'<code>DATEDIFF(minute, prev_ts, txn_ts) &lt;= 10</code>.',ath:'<code>date_diff(\'minute\', prev_ts, txn_ts) &lt;= 10</code>.',sp:'Same; streaming uses <code>dropDuplicatesWithinWatermark</code> (Spark 3.5) for exact keys.'},
trap:'Partitioning only by account compares with the previous transaction of any amount.'});

Q({id:'dedupe-three-ways',p:'dedupe',l:'E',t:'Dedupe three ways: DISTINCT, GROUP BY, ROW_NUMBER',
ask:`Return one row per (user_id, login_date) from <code>logins</code> three ways, and say when each one is the right tool.`,
tables:['logins'],
hints:['DISTINCT and GROUP BY are equivalent for exact duplicates.','ROW_NUMBER is needed when rows differ in other columns and you must choose one.'],
steps:[
['DISTINCT',`SELECT DISTINCT user_id, login_date FROM logins WHERE user_id = 'u2' ORDER BY 2;`,'Exact duplicates on the selected columns.'],
['GROUP BY with a count',`SELECT user_id, login_date, COUNT(*) AS copies
FROM logins WHERE user_id = 'u2'
GROUP BY user_id, login_date ORDER BY 2;`,'Same rows, and you can see how many copies existed.'],
['ROW_NUMBER keeps whole rows',`SELECT user_id, login_date
FROM (SELECT l.*, ROW_NUMBER() OVER (PARTITION BY user_id, login_date ORDER BY login_date) AS rn
      FROM logins l WHERE user_id = 'u2') x
WHERE rn = 1 ORDER BY 2;`,'Use this when other columns differ and you need a rule (latest, highest priority) for which row survives.']],
ord:1,
say:`"DISTINCT and GROUP BY give the same plan for exact duplicates. When duplicates differ in non-key columns, I need ROW_NUMBER with an explicit rule about which row wins."`,
dial:{rs:'Same.',ath:'Same.',sp:'<code>distinct()</code>, <code>dropDuplicates(["k"])</code> (keeps an arbitrary row!), or a window.'},
trap:'Spark\'s dropDuplicates on a subset of columns keeps an arbitrary row; use a window when the choice matters.'});

Q({id:'idempotent-insert',p:'dedupe',l:'M',core:1,t:'Re-run-safe load: insert only new rows',
ask:`A load job inserts <code>orders</code> into <code>tgt_orders</code>. Make the insert <b>idempotent</b> so running it twice doesn't create duplicates. Show the row count after running it twice.`,
tables:['orders','tgt_orders'],
hints:['Insert only rows whose key isn\'t already in the target (anti-join).','Or ON CONFLICT DO NOTHING if there\'s a unique key.'],
steps:[
['Anti-join insert, run twice',`INSERT INTO tgt_orders
SELECT o.* FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM tgt_orders t WHERE t.order_id = o.order_id);

INSERT INTO tgt_orders
SELECT o.* FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM tgt_orders t WHERE t.order_id = o.order_id);

SELECT COUNT(*) AS rows_after, COUNT(DISTINCT order_id) AS distinct_ids FROM tgt_orders;`,'The first run adds order 124; the second run adds nothing. 25 rows, 25 distinct ids.']],
alts:[['Partition overwrite (delete-then-insert)',`-- in production wrap these two statements in BEGIN … COMMIT
DELETE FROM tgt_orders WHERE order_date >= DATE '2025-04-01' AND order_date < DATE '2025-05-01';
INSERT INTO tgt_orders SELECT * FROM orders WHERE order_date >= DATE '2025-04-01' AND order_date < DATE '2025-05-01';

SELECT COUNT(*) AS april_rows FROM tgt_orders WHERE order_date >= DATE '2025-04-01';`,'The standard batch pattern: replace the whole slice you\'re loading, in one transaction. It also fixes changed rows (and removes the stray order 125), which anti-join inserts don\'t.']],
say:`"Every load should be safe to re-run, because Step Functions or Airflow will retry it. I either anti-join on the key, MERGE, or delete-and-reload the partition I'm processing. For files on S3, Glue job bookmarks or a processed-files table avoid reading the same file twice."`,
dial:{rs:'No ON CONFLICT. Use MERGE, or DELETE … USING staging + INSERT in one transaction.',ath:'For Hive tables, <code>INSERT OVERWRITE</code> isn\'t available in Athena SQL; write to a new partition location or use Iceberg MERGE.',sp:'<code>partitionOverwriteMode=dynamic</code> + overwrite, or Iceberg/Delta MERGE.'},
trap:'An anti-join insert never updates rows that changed in the source; the partition-overwrite pattern does.'});

/* ---------------- SCD & MERGE ---------------- */
P('scd','SCD, MERGE & incremental loads','⟳',
`<p>The warehouse side of DE interviews: upserts, MERGE, Slowly Changing Dimensions and incremental (watermark) loads.</p>
<ul>
<li><b>SCD1</b>: overwrite the attribute, no history. <b>SCD2</b>: close the current row (valid_to, is_current=false) and insert a new current row. <b>SCD3</b>: keep a "previous value" column.</li>
<li>Detect changes with <code>IS DISTINCT FROM</code> (NULL-safe) or a hash of the tracked columns.</li>
<li><b>MERGE</b> (Postgres 15+, Redshift, Iceberg on Athena/Spark) does insert/update/delete in one statement. Source must have one row per key.</li>
<li><b>Incremental load</b>: remember a high-watermark (max updated_at or lsn) and read only newer rows. Re-reading a small overlap plus dedupe protects against late commits.</li>
</ul>`,
`MERGE INTO target t
USING (SELECT … one row per key …) s
ON t.id = s.id
WHEN MATCHED AND s.op = 'D' THEN DELETE
WHEN MATCHED THEN UPDATE SET col = s.col
WHEN NOT MATCHED AND s.op <> 'D' THEN INSERT (id, col) VALUES (s.id, s.col);`,
['upsert','MERGE','history','SCD','incremental','watermark','changed rows']);

Q({id:'upsert',p:'scd',l:'E',core:1,t:'Upsert with ON CONFLICT',
ask:`Upsert two customers: id 3 moves to <b>Pune</b>, id 11 <b>Kavya, Hyderabad</b> is new. Use Postgres <code>ON CONFLICT</code>.`,
tables:['customers'],
hints:['ON CONFLICT needs a unique index or primary key on the conflict column.','EXCLUDED refers to the row you tried to insert.'],
steps:[
['Answer',`INSERT INTO customers (customer_id, name, city)
VALUES (3, 'Chetan', 'Pune'), (11, 'Kavya', 'Hyderabad')
ON CONFLICT (customer_id)
DO UPDATE SET city = EXCLUDED.city,
              name = EXCLUDED.name
WHERE customers.city IS DISTINCT FROM EXCLUDED.city;

SELECT customer_id, name, city FROM customers WHERE customer_id IN (3, 11) ORDER BY 1;`,'The WHERE on DO UPDATE skips rows that didn\'t change, which avoids needless writes (and dead tuples).']],
say:`"ON CONFLICT is Postgres' atomic upsert. The extra WHERE avoids rewriting unchanged rows, which matters for MVCC bloat and for triggers or CDC downstream."`,
dial:{rs:'No ON CONFLICT: use MERGE or a staging table with DELETE + INSERT.',ath:'Iceberg MERGE INTO.',sp:'Delta/Iceberg MERGE INTO.'},
trap:'ON CONFLICT without a unique constraint on customer_id is an error.'});

Q({id:'merge-cdc',p:'scd',l:'M',core:1,t:'MERGE a CDC batch into the target',
ask:`Use <code>MERGE</code> to apply <code>stg_customer_cdc</code> to <code>customers</code> (delete on D, update on U, insert on I). Show the affected rows afterwards.`,
tables:['customers','stg_customer_cdc'],
hints:['MERGE fails if two source rows match one target row, so dedupe the source first.','Use WHEN MATCHED AND op = \'D\' THEN DELETE before the update branch.'],
steps:[
['Answer',`MERGE INTO customers c
USING (
  SELECT customer_id, name, city, op FROM (
    SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
    FROM stg_customer_cdc s) x
  WHERE rn = 1) s
ON c.customer_id = s.customer_id
WHEN MATCHED AND s.op = 'D' THEN DELETE
WHEN MATCHED THEN UPDATE SET name = s.name, city = s.city
WHEN NOT MATCHED AND s.op <> 'D' THEN INSERT (customer_id, name, city) VALUES (s.customer_id, s.name, s.city);

SELECT customer_id, name, city FROM customers WHERE customer_id IN (3, 5, 9, 11) ORDER BY 1;`,'9 is deleted, 11 inserted, 3 and 5 updated.']],
say:`"MERGE applies the whole batch atomically. Two must-dos: dedupe the source to one row per key, and order the WHEN clauses so delete is checked before update. I'd also guard against an 'I' for a key that already exists."`,
dial:{rs:'MERGE supported (Redshift requires the source to have at most one match per target row).',ath:'MERGE INTO for Iceberg tables.',sp:'MERGE INTO for Iceberg/Delta tables.'},
trap:'Without the dedupe, customer 3 appears twice in the source and MERGE errors out.'});

Q({id:'scd2-load',p:'scd',l:'H',core:1,t:'SCD Type 2: expire and insert changed customers',
ask:`Load the latest CDC changes into <code>dim_customer</code> as <b>SCD Type 2</b> with an effective date of 2025-04-05: close the current row for changed customers and insert a new current row. Ignore deletes and new customers for now.`,
tables:['dim_customer','stg_customer_cdc'],
hints:['Find current dim rows whose city differs from the latest staged city (IS DISTINCT FROM).','Step 1 UPDATE (expire), step 2 INSERT (new version), in one transaction.'],
steps:[
['Which rows changed?',`WITH latest AS (
  SELECT * FROM (SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
                 FROM stg_customer_cdc s) x
  WHERE rn = 1 AND op = 'U')
SELECT d.customer_id, d.city AS current_city, l.city AS new_city
FROM dim_customer d JOIN latest l USING (customer_id)
WHERE d.is_current AND d.city IS DISTINCT FROM l.city;`,'Chetan and Esha changed.'],
['Expire + insert, then show history',`CREATE TEMP TABLE changed AS
SELECT l.customer_id, l.name, l.city
FROM (SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
      FROM stg_customer_cdc s) l
JOIN dim_customer d ON d.customer_id = l.customer_id AND d.is_current
WHERE l.rn = 1 AND l.op = 'U' AND d.city IS DISTINCT FROM l.city;

UPDATE dim_customer d
SET valid_to = DATE '2025-04-05', is_current = false
FROM changed c
WHERE d.customer_id = c.customer_id AND d.is_current;

INSERT INTO dim_customer (customer_id, name, city, valid_from, valid_to, is_current)
SELECT customer_id, name, city, DATE '2025-04-05', DATE '9999-12-31', true FROM changed;

SELECT customer_id, city, valid_from, valid_to, is_current
FROM dim_customer WHERE customer_id IN (3, 5) ORDER BY customer_id, valid_from;`,'Each changed customer now has a closed row and a new current row.']],
alts:[['Single MERGE with a union trick',`MERGE INTO dim_customer d
USING (
  SELECT l.customer_id AS merge_key, l.* FROM (
    SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
    FROM stg_customer_cdc s) l WHERE rn = 1 AND op = 'U'
  UNION ALL
  SELECT NULL AS merge_key, l.* FROM (
    SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
    FROM stg_customer_cdc s) l
  JOIN dim_customer cur ON cur.customer_id = l.customer_id AND cur.is_current
  WHERE l.rn = 1 AND l.op = 'U' AND cur.city IS DISTINCT FROM l.city
) s
ON d.customer_id = s.merge_key AND d.is_current
WHEN MATCHED AND d.city IS DISTINCT FROM s.city THEN
  UPDATE SET valid_to = DATE '2025-04-05', is_current = false
WHEN NOT MATCHED AND s.merge_key IS NULL THEN
  INSERT (customer_id, name, city, valid_from, valid_to, is_current)
  VALUES (s.customer_id, s.name, s.city, DATE '2025-04-05', DATE '9999-12-31', true);

SELECT customer_id, city, valid_from, valid_to, is_current
FROM dim_customer WHERE customer_id IN (3, 5) ORDER BY customer_id, valid_from;`,'Each changed row appears twice in the source: once with its key (to expire) and once with a NULL key (never matches, so it inserts). The well-known Delta/Iceberg SCD2 MERGE trick.']],
ord:1,
say:`"SCD2 is two actions: expire the current version and insert the new one, atomically. I detect change with IS DISTINCT FROM or a hash of the tracked columns, and I use half-open validity ranges so point-in-time joins never double-match."`,
dial:{rs:'UPDATE … FROM + INSERT inside BEGIN/COMMIT; or MERGE.',ath:'Iceberg MERGE (the union trick), run from Athena or Glue.',sp:'Delta/Iceberg MERGE with the union trick.'},
trap:'Running the INSERT before the UPDATE makes the new row current and the UPDATE then expires it too.'});

Q({id:'scd2-from-log',p:'scd',l:'M',t:'Build SCD2 validity ranges from a change log',
ask:`Given a log of city changes per customer, build <code>valid_from</code>, <code>valid_to</code> and <code>is_current</code> using LEAD.`,
tables:[],
hints:['valid_to = the next change\'s date (LEAD).','The last row gets 9999-12-31 and is_current = true.'],
steps:[
['Answer',`WITH log(customer_id, city, changed_on) AS (VALUES
  (1, 'Vizag',     DATE '2024-11-05'),
  (1, 'Hyderabad', DATE '2025-02-01'),
  (3, 'Hyderabad', DATE '2025-01-03'),
  (3, 'Pune',      DATE '2025-04-03'),
  (3, 'Chennai',   DATE '2025-06-10'))
SELECT customer_id, city,
       changed_on AS valid_from,
       COALESCE(LEAD(changed_on) OVER (PARTITION BY customer_id ORDER BY changed_on), DATE '9999-12-31') AS valid_to,
       LEAD(changed_on) OVER (PARTITION BY customer_id ORDER BY changed_on) IS NULL AS is_current
FROM log
ORDER BY customer_id, valid_from;`,'Half-open ranges: valid_to of one row equals valid_from of the next.']],
ord:1,
say:`"When I rebuild history in batch (for example a backfill in Spark), LEAD gives valid_to directly. Using a far-future date instead of NULL keeps BETWEEN-style lookups simple."`,
dial:{rs:'Same.',ath:'Same.',sp:'Same.'},
trap:'Consecutive identical values (no real change) should be collapsed first with the change-flag trick, or you get redundant versions.'});

Q({id:'watermark',p:'scd',l:'M',core:1,t:'Incremental load with a high watermark',
ask:`A job loads <code>job_runs</code> incrementally. The last successful load stored a watermark of <b>2025-03-05 23:59:59</b>. Select only the new rows, and compute the next watermark.`,
tables:['job_runs'],
hints:['Filter start_ts &gt; watermark.','The next watermark is MAX(start_ts) of what you loaded, saved only if the load succeeds.'],
steps:[
['Rows after the watermark + next watermark',`WITH params AS (SELECT TIMESTAMP '2025-03-05 23:59:59' AS last_wm),
batch AS (
  SELECT r.* FROM job_runs r, params p
  WHERE r.start_ts > p.last_wm)
SELECT run_id, job_name, start_ts,
       MAX(start_ts) OVER () AS next_watermark
FROM batch
ORDER BY start_ts;`,'Six rows from 6 and 7 March. Save next_watermark only after the load commits.']],
alts:[['Look-back window for late rows',`SELECT run_id, job_name, start_ts
FROM job_runs
WHERE start_ts > TIMESTAMP '2025-03-05 23:59:59' - INTERVAL '1 day'
ORDER BY start_ts;`,'Re-read an overlap (here 1 day) and dedupe or MERGE on the key. This catches rows that were committed late with an older timestamp.']],
ord:1,
say:`"I store the watermark in a control table (or DynamoDB / Glue bookmarks) and update it in the same transaction as the load, or after it succeeds. Because source timestamps can arrive late, I re-read a small overlap and MERGE, which keeps the load idempotent."`,
dial:{rs:'Same; store the watermark in a control table.',ath:'Same; partition-filter on the date first so Athena doesn\'t scan everything.',sp:'Glue job bookmarks track files/keys for you; for JDBC sources specify bookmark keys.'},
trap:'Using now() as the next watermark loses rows that arrive with earlier timestamps while the job runs.'});

Q({id:'changed-rows',p:'scd',l:'M',t:'Detect new, changed and unchanged rows (hash compare)',
ask:`Compare the latest CDC rows with the current <code>dim_customer</code> rows and label each staged key as <b>new</b>, <b>changed</b> or <b>unchanged</b>, using a hash of tracked columns.`,
tables:['dim_customer','stg_customer_cdc'],
hints:['md5 of the tracked columns joined with a separator; COALESCE NULLs.','LEFT JOIN staging → current dim.'],
steps:[
['Answer',`WITH latest AS (
  SELECT * FROM (SELECT s.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, lsn DESC) AS rn
                 FROM stg_customer_cdc s) x WHERE rn = 1 AND op <> 'D')
SELECT l.customer_id,
       CASE WHEN d.customer_id IS NULL THEN 'new'
            WHEN md5(concat_ws('|', l.name, COALESCE(l.city, '~')))
              <> md5(concat_ws('|', d.name, COALESCE(d.city, '~'))) THEN 'changed'
            ELSE 'unchanged' END AS change_type
FROM latest l
LEFT JOIN dim_customer d ON d.customer_id = l.customer_id AND d.is_current
ORDER BY l.customer_id;`,'Hashing avoids writing a long OR chain of column comparisons for wide tables.']],
ord:1,
say:`"For wide dimensions I compare a hash of the tracked columns. I COALESCE NULLs to a sentinel and use a separator, otherwise ('a','bc') and ('ab','c') hash the same."`,
dial:{rs:'MD5(), or FNV_HASH.',ath:'<code>to_hex(md5(to_utf8(...)))</code> or xxhash64.',sp:'<code>sha2(concat_ws(...), 256)</code> or <code>xxhash64(...)</code>.'},
trap:'concat_ws skips NULLs, so (NULL, \'x\') and (\'x\', NULL) collide without the COALESCE.'});

/* ---------------- Dates ---------------- */
P('dates','Date spines & missing data','▤',
`<p>Reports need a row for every period even when nothing happened. Build a <b>date spine</b> (calendar), LEFT JOIN the facts, and fill the gaps.</p>
<ul>
<li>Postgres: <code>generate_series(start, end, interval '1 day')</code>. Athena: <code>sequence()</code> + UNNEST. Redshift: a calendar table (generate_series only runs on the leader node).</li>
<li>Every entity × every period: CROSS JOIN the entity list with the spine, then LEFT JOIN facts.</li>
<li>Forward-fill (last known value): build groups with <code>COUNT(value) OVER (ORDER BY d)</code> and take the first value of each group.</li>
<li>Date maths: <code>date_trunc</code>, <code>EXTRACT</code>, <code>age()</code>, <code>+ INTERVAL</code>. Pin "today" to a parameter in interview answers so results are reproducible.</li>
</ul>`,
`WITH cal AS (
  SELECT d::date AS day
  FROM generate_series(DATE '2025-03-01', DATE '2025-03-10', INTERVAL '1 day') d)
SELECT c.day, COALESCE(SUM(f.amount), 0) AS amount
FROM cal c
LEFT JOIN facts f ON f.day = c.day
GROUP BY c.day
ORDER BY c.day;`,
['every day / every month','including zero','fill missing','carry forward','weekday','business days','tenure']);

Q({id:'fill-days',p:'dates',l:'E',core:1,t:'Daily revenue with zero for missing days',
ask:`Show HYD revenue for <b>every day</b> from 1 to 10 March, with 0 on days without sales.`,
tables:['daily_sales'],
hints:['generate_series for the calendar.','LEFT JOIN with the store filter in ON.'],
steps:[
['Answer',`SELECT d::date AS sale_date, COALESCE(s.revenue, 0) AS revenue
FROM generate_series(DATE '2025-03-01', DATE '2025-03-10', INTERVAL '1 day') AS d
LEFT JOIN daily_sales s
  ON s.sale_date = d::date AND s.store = 'HYD'
ORDER BY 1;`,'4 and 8 March appear with 0.']],
ord:1,
say:`"Facts only have rows when something happened, so I drive the query from a calendar and LEFT JOIN. The store filter goes in ON, otherwise the missing days disappear again."`,
dial:{rs:'Join to a calendar/dim_date table.',ath:'<code>CROSS JOIN UNNEST(sequence(DATE \'2025-03-01\', DATE \'2025-03-10\', INTERVAL \'1\' DAY)) AS t(d)</code>.',sp:'<code>explode(sequence(to_date(...), to_date(...)))</code>.'},
trap:'Putting <code>s.store = \'HYD\'</code> in WHERE removes the NULL rows you just created.'});

Q({id:'forward-fill',p:'dates',l:'H',core:1,t:'Forward-fill: carry the last known value',
ask:`For HYD, show every day 1–10 March, and on missing days show the <b>last known revenue</b> instead of 0 (e.g. for a sensor or price feed).`,
tables:['daily_sales'],
hints:['Postgres has no IGNORE NULLS for LAG.','COUNT(revenue) OVER (ORDER BY day) only increases on non-NULL rows, so it groups each value with the NULLs after it.'],
steps:[
['Build fill groups',`WITH s AS (
  SELECT d::date AS day, ds.revenue
  FROM generate_series(DATE '2025-03-01', DATE '2025-03-10', INTERVAL '1 day') d
  LEFT JOIN daily_sales ds ON ds.sale_date = d::date AND ds.store = 'HYD')
SELECT day, revenue,
       COUNT(revenue) OVER (ORDER BY day) AS grp
FROM s ORDER BY day;`,'4 March shares group 3 with 3 March; 8 March shares group 6 with 7 March.'],
['Take the group\'s first value',`WITH s AS (
  SELECT d::date AS day, ds.revenue
  FROM generate_series(DATE '2025-03-01', DATE '2025-03-10', INTERVAL '1 day') d
  LEFT JOIN daily_sales ds ON ds.sale_date = d::date AND ds.store = 'HYD'),
g AS (SELECT day, revenue, COUNT(revenue) OVER (ORDER BY day) AS grp FROM s)
SELECT day, revenue,
       FIRST_VALUE(revenue) OVER (PARTITION BY grp ORDER BY day) AS revenue_ffill
FROM g ORDER BY day;`,'Missing days now carry the previous value.']],
ord:1,
say:`"Without IGNORE NULLS, the COUNT-over trick makes a group per non-NULL value. Engines that support it can just write LAST_VALUE(x) IGNORE NULLS."`,
dial:{rs:'<code>LAST_VALUE(revenue IGNORE NULLS) OVER (ORDER BY day ROWS UNBOUNDED PRECEDING)</code>.',ath:'<code>last_value(revenue) IGNORE NULLS OVER (…)</code> is supported in Trino.',sp:'<code>last(revenue, ignorenulls=True).over(w)</code>.'},
trap:'COALESCE(revenue, LAG(revenue)) only fills a single missing day, not a run of several.'});

Q({id:'customer-month-grid',p:'dates',l:'M',core:1,t:'Revenue per customer per month, zeros included',
ask:`For customers 1–4, show delivered revenue for <b>every month</b> Jan–Apr 2025, including months with no orders (0).`,
tables:['orders','customers'],
hints:['CROSS JOIN customers × months.','LEFT JOIN orders, then GROUP BY.'],
steps:[
['Answer',`WITH months AS (
  SELECT m::date AS month
  FROM generate_series(DATE '2025-01-01', DATE '2025-04-01', INTERVAL '1 month') m),
grid AS (
  SELECT c.customer_id, c.name, m.month
  FROM customers c CROSS JOIN months m
  WHERE c.customer_id <= 4)
SELECT g.name, to_char(g.month, 'YYYY-MM') AS month,
       COALESCE(SUM(o.amount), 0) AS revenue
FROM grid g
LEFT JOIN orders o
  ON o.customer_id = g.customer_id
 AND o.status = 'delivered'
 AND o.order_date >= g.month AND o.order_date < g.month + INTERVAL '1 month'
GROUP BY g.name, g.month, g.customer_id
ORDER BY g.customer_id, g.month;`,'16 rows: 4 customers × 4 months, zeros included.']],
ord:1,
say:`"Entity × calendar CROSS JOIN gives the full grid, then a LEFT JOIN on a half-open month range fills in the facts. This shape feeds cohort charts and churn models."`,
dial:{rs:'Calendar table; DATEADD(month, 1, month).',ath:'sequence(… INTERVAL \'1\' MONTH).',sp:'sequence(start, end, interval 1 month).'},
trap:'An INNER JOIN or a WHERE on orders turns the grid back into only months with data.'});

Q({id:'weekday-revenue',p:'dates',l:'E',t:'Revenue by weekday, weekend vs weekday',
ask:`Total delivered revenue by day of week (Mon..Sun order), plus a weekend/weekday label.`,
tables:['orders'],
hints:['EXTRACT(ISODOW) gives 1=Monday … 7=Sunday.','to_char(date, \'Dy\') gives the name.'],
steps:[
['Answer',`SELECT EXTRACT(ISODOW FROM order_date)::int AS dow,
       to_char(order_date, 'Dy') AS weekday,
       CASE WHEN EXTRACT(ISODOW FROM order_date) IN (6, 7) THEN 'weekend' ELSE 'weekday' END AS day_type,
       COUNT(*) AS orders, SUM(amount) AS revenue
FROM orders
WHERE status = 'delivered'
GROUP BY 1, 2, 3
ORDER BY 1;`,'ISODOW avoids the "is Sunday 0 or 7?" problem.']],
ord:1,
say:`"I use ISO day-of-week so Monday is 1 regardless of locale settings. Sorting by the number, not the name, keeps Mon–Sun order."`,
dial:{rs:'<code>DATE_PART(dow, d)</code> (0 = Sunday) or <code>TO_CHAR(d, \'ID\')</code>.',ath:'<code>day_of_week(d)</code> (1 = Monday).',sp:'<code>dayofweek(d)</code> (1 = Sunday!) or <code>weekday(d)</code> (0 = Monday).'},
trap:'Each engine numbers weekdays differently. Say which convention you\'re using.'});

Q({id:'business-days',p:'dates',l:'M',t:'Business days between order and delivery SLA',
ask:`Count business days (Mon–Fri) from each February order date (exclusive) up to 2025-03-03 (inclusive), as if that was the delivery date.`,
tables:['orders'],
hints:['Generate the days between the two dates.','Count only ISODOW 1–5. A holiday table would be a NOT EXISTS.'],
steps:[
['Answer',`SELECT o.order_id, o.order_date,
       (SELECT COUNT(*)
        FROM generate_series(o.order_date + 1, DATE '2025-03-03', INTERVAL '1 day') d
        WHERE EXTRACT(ISODOW FROM d) < 6) AS business_days
FROM orders o
WHERE o.order_date >= DATE '2025-02-01' AND o.order_date < DATE '2025-03-01'
ORDER BY o.order_date;`,'A correlated generate_series per row. With a dim_date table you would join and count is_business_day instead.']],
ord:1,
say:`"In a warehouse I'd use a dim_date with is_business_day and holiday flags, then COUNT between the two dates. Generating series per row is fine for small sets only."`,
dial:{rs:'Use dim_date; generate_series won\'t work against tables.',ath:'<code>cardinality(filter(sequence(a, b), x -&gt; day_of_week(x) &lt; 6))</code>.',sp:'<code>size(filter(sequence(a, b), x -&gt; weekday(x) &lt; 5))</code>.'},
trap:'Simply doing days × 5/7 is wrong for short ranges.'});

Q({id:'tenure',p:'dates',l:'E',t:'Employee tenure as of a fixed date',
ask:`As of <b>2025-06-30</b>, show each employee's tenure in years and months, and list who has a work anniversary in June.`,
tables:['employees'],
hints:['age(as_of, hire_date) returns an interval with years and months.','EXTRACT(MONTH FROM hire_date) = 6 for June anniversaries.'],
steps:[
['Tenure',`SELECT name, hire_date,
       age(DATE '2025-06-30', hire_date) AS tenure,
       EXTRACT(YEAR FROM age(DATE '2025-06-30', hire_date))::int AS full_years
FROM employees
ORDER BY hire_date
LIMIT 6;`,'Pin "today" to a constant so the answer is reproducible.'],
['June anniversaries',`SELECT name, hire_date,
       EXTRACT(YEAR FROM age(DATE '2025-06-30', hire_date))::int AS years_completed
FROM employees
WHERE EXTRACT(MONTH FROM hire_date) = 6
ORDER BY hire_date;`,'Ravi joined in June 2017.']],
ord:1,
say:`"age() handles month lengths and leap years for me. In interviews I parameterise the 'as of' date instead of using CURRENT_DATE so results don't change tomorrow."`,
dial:{rs:'<code>DATEDIFF(year, hire_date, as_of)</code> counts boundaries crossed, not full years. Use months/12 with care.',ath:'<code>date_diff(\'year\', hire_date, as_of)</code> counts full years.',sp:'<code>floor(months_between(as_of, hire_date)/12)</code>.'},
trap:'Redshift DATEDIFF(year, \'2024-12-31\', \'2025-01-01\') is 1, even though one day passed.'});

/* ---------------- Pivot ---------------- */
P('pivot','Pivot & unpivot','⊞',
`<p>Pivot = rows to columns; unpivot = columns to rows. Postgres has no PIVOT keyword, so you write it with <b>conditional aggregation</b>, which works in every engine.</p>
<ul>
<li>Pivot: <code>SUM(x) FILTER (WHERE k = 'a') AS a</code>, or <code>SUM(CASE WHEN k='a' THEN x END)</code>.</li>
<li>Unpivot: <code>CROSS JOIN LATERAL (VALUES ('q1', q1), ('q2', q2)) v(quarter, value)</code>, or UNION ALL.</li>
<li>Dynamic pivots (unknown column list) need dynamic SQL or a tool; in Spark use <code>.pivot()</code>.</li>
<li>String aggregation: <code>string_agg</code> / <code>LISTAGG</code> / <code>array_join(array_agg())</code>; split back with <code>string_to_array</code> + <code>unnest</code>.</li>
</ul>`,
`-- pivot
SELECT k,
       SUM(v) FILTER (WHERE col = 'a') AS a,
       SUM(v) FILTER (WHERE col = 'b') AS b
FROM t GROUP BY k;

-- unpivot
SELECT t.k, x.col, x.v
FROM t CROSS JOIN LATERAL (VALUES ('a', t.a), ('b', t.b)) AS x(col, v);`,
['as columns','one column per month / status','rows to columns','columns to rows','comma-separated list']);

Q({id:'pivot-status',p:'pivot',l:'E',core:1,t:'Orders per month with a column per status',
ask:`One row per month with columns for delivered, shipped, returned and cancelled order counts.`,
tables:['orders'],
hints:['GROUP BY month; COUNT(*) FILTER per status.'],
steps:[
['Answer',`SELECT to_char(order_date, 'YYYY-MM') AS month,
       COUNT(*) FILTER (WHERE status = 'delivered') AS delivered,
       COUNT(*) FILTER (WHERE status = 'shipped')   AS shipped,
       COUNT(*) FILTER (WHERE status = 'returned')  AS returned,
       COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled,
       COUNT(*) AS total
FROM orders
GROUP BY 1
ORDER BY 1;`,'One scan, one row per month.']],
ord:1,
say:`"Conditional aggregation is a portable pivot. I add a total column as a built-in check that the pivoted columns add up."`,
dial:{rs:'Redshift has <code>PIVOT (COUNT(*) FOR status IN (\'delivered\', …))</code>, or use SUM(CASE…).',ath:'No PIVOT keyword; conditional aggregation or <code>map_agg</code>.',sp:'<code>df.groupBy("month").pivot("status", [...]).count()</code>; Spark SQL also has PIVOT.'},
trap:'Not listing the pivot values in Spark\'s .pivot() makes it run an extra job to discover them.'});

Q({id:'unpivot',p:'pivot',l:'E',core:1,t:'Unpivot quarterly columns into rows',
ask:`Turn <code>quarterly_sales</code> (region, q1..q4) into (region, quarter, sales) rows, skipping NULLs.`,
tables:['quarterly_sales'],
hints:['CROSS JOIN LATERAL (VALUES …).'],
steps:[
['Answer',`SELECT q.region, v.quarter, v.sales
FROM quarterly_sales q
CROSS JOIN LATERAL (VALUES ('Q1', q.q1), ('Q2', q.q2), ('Q3', q.q3), ('Q4', q.q4)) AS v(quarter, sales)
WHERE v.sales IS NOT NULL
ORDER BY q.region, v.quarter;`,'10 rows (12 minus the two NULLs).']],
alts:[['UNION ALL (works everywhere)',`SELECT region, 'Q1' AS quarter, q1 AS sales FROM quarterly_sales WHERE q1 IS NOT NULL
UNION ALL SELECT region, 'Q2', q2 FROM quarterly_sales WHERE q2 IS NOT NULL
UNION ALL SELECT region, 'Q3', q3 FROM quarterly_sales WHERE q3 IS NOT NULL
UNION ALL SELECT region, 'Q4', q4 FROM quarterly_sales WHERE q4 IS NOT NULL
ORDER BY region, quarter;`,'Readable, but scans the table four times.'],
['Arrays + unnest',`SELECT region, 'Q' || ord AS quarter, sales
FROM quarterly_sales,
     unnest(ARRAY[q1, q2, q3, q4]) WITH ORDINALITY AS u(sales, ord)
WHERE sales IS NOT NULL
ORDER BY region, ord;`,'WITH ORDINALITY gives the position, which becomes the quarter number.']],
ord:1,
say:`"LATERAL VALUES unpivots in a single scan. UNION ALL is the portable fallback. Wide-to-long is a common step before loading spreadsheet-style files."`,
dial:{rs:'<code>UNPIVOT (sales FOR quarter IN (q1, q2, q3, q4))</code>; NULLs are excluded by default.',ath:'<code>CROSS JOIN UNNEST(ARRAY[\'Q1\',…], ARRAY[q1,…]) AS t(quarter, sales)</code>.',sp:'<code>stack(4, \'Q1\', q1, …)</code> or the UNPIVOT clause (Spark 3.4+).'},
trap:'Forgetting the NULL filter creates rows that look like zero sales in a dashboard.'});

Q({id:'city-category-pivot',p:'pivot',l:'M',t:'Revenue matrix: city × category',
ask:`Delivered revenue with one row per customer city and one column per product category, plus a row total.`,
tables:['orders','order_items','products','customers'],
hints:['Join to get city and category, then pivot categories with FILTER.'],
steps:[
['Answer',`SELECT COALESCE(c.city, 'Unknown') AS city,
       COALESCE(SUM(oi.qty * oi.unit_price) FILTER (WHERE p.category = 'Electronics'), 0) AS electronics,
       COALESCE(SUM(oi.qty * oi.unit_price) FILTER (WHERE p.category = 'Accessories'), 0) AS accessories,
       COALESCE(SUM(oi.qty * oi.unit_price) FILTER (WHERE p.category = 'Stationery'), 0)  AS stationery,
       SUM(oi.qty * oi.unit_price) AS total
FROM orders o
JOIN customers c    ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
JOIN products p     ON p.product_id = oi.product_id
WHERE o.status = 'delivered'
GROUP BY 1
ORDER BY total DESC;`,'COALESCE turns empty cells into 0 for display.']],
ord:1,
say:`"Same conditional aggregation, just with a three-table join underneath. If categories change often, I'd keep the data long and let the BI tool pivot."`,
dial:{rs:'PIVOT clause or SUM(CASE…).',ath:'SUM(CASE…) / FILTER.',sp:'.pivot("category").'},
trap:'Hard-coded columns silently miss a new category; a total column exposes it.'});

Q({id:'string-agg',p:'pivot',l:'E',core:1,t:'Comma-separated product list per order (and back)',
ask:`(a) For each of the first 5 orders, list product names as one comma-separated string in alphabetical order. (b) Split such a string back into rows.`,
tables:['order_items','products'],
hints:['string_agg(name, \', \' ORDER BY name).','string_to_array + unnest to split.'],
steps:[
['(a) Aggregate',`SELECT oi.order_id, string_agg(p.name, ', ' ORDER BY p.name) AS products
FROM order_items oi JOIN products p USING (product_id)
WHERE oi.order_id <= 105
GROUP BY oi.order_id
ORDER BY oi.order_id;`,'ORDER BY inside the aggregate controls the list order.'],
['(b) Split back',`SELECT 105 AS order_id, trim(x) AS product
FROM unnest(string_to_array('Charger, Headphones', ',')) AS x;`,'trim removes the space after each comma.']],
ord:1,
say:`"string_agg with an ORDER BY inside for a stable list; string_to_array plus unnest to split. In Athena both directions go through arrays: array_agg/array_join and split/UNNEST."`,
dial:{rs:'<code>LISTAGG(name, \', \') WITHIN GROUP (ORDER BY name)</code>; split with <code>SPLIT_PART</code> + a numbers table.',ath:'<code>array_join(array_agg(name ORDER BY name), \', \')</code>; <code>CROSS JOIN UNNEST(split(s, \',\'))</code>.',sp:'<code>concat_ws(\', \', array_sort(collect_list(name)))</code>; <code>explode(split(s, \',\'))</code>.'},
trap:'Redshift LISTAGG has a 64 KB result limit; very long lists fail.'});

Q({id:'eav-pivot',p:'pivot',l:'M',t:'Key-value (EAV) rows to columns',
ask:`A config table stores <code>(job, key, value)</code> rows. Turn it into one row per job with columns <b>workers</b>, <b>worker_type</b> and <b>timeout_min</b> (as an integer).`,
tables:[],
hints:['MAX(value) FILTER (WHERE key = …) per job.','Cast after pivoting.'],
steps:[
['Answer',`WITH cfg(job, key, value) AS (VALUES
  ('glue_orders',    'workers',     '10'),
  ('glue_orders',    'worker_type', 'G.1X'),
  ('glue_orders',    'timeout_min', '60'),
  ('glue_customers', 'workers',     '2'),
  ('glue_customers', 'worker_type', 'G.1X'),
  ('emr_events',     'worker_type', 'm6g.xlarge'))
SELECT job,
       MAX(value) FILTER (WHERE key = 'workers')::int     AS workers,
       MAX(value) FILTER (WHERE key = 'worker_type')       AS worker_type,
       MAX(value) FILTER (WHERE key = 'timeout_min')::int AS timeout_min
FROM cfg
GROUP BY job
ORDER BY job;`,'MAX picks the only value for each key; missing keys become NULL.']],
ord:1,
say:`"EAV data pivots with MAX(CASE…) per key. MAX works on text and there's only one value per key. In Postgres I could also build a jsonb object with jsonb_object_agg and read keys from it."`,
dial:{rs:'MAX(CASE…).',ath:'<code>map_agg(key, value)[\'workers\']</code>.',sp:'<code>map_from_entries(collect_list(struct(key, value)))</code> or pivot.'},
trap:'If a key appears twice per job, MAX hides the conflict; check with COUNT first.'});

module.exports={};
