CREATE TABLE departments (dept_id INT PRIMARY KEY, dept_name TEXT NOT NULL, location TEXT);
INSERT INTO departments VALUES
(10,'Data Engineering','Hyderabad'),(20,'Analytics','Bengaluru'),(30,'Platform','Hyderabad'),(40,'Security','Pune');

CREATE TABLE employees (emp_id INT PRIMARY KEY, name TEXT NOT NULL, dept_id INT, manager_id INT, salary INT, hire_date DATE);
INSERT INTO employees VALUES
(1,'Asha',10,NULL,250000,'2015-03-01'),
(2,'Ravi',10,1,180000,'2017-06-15'),
(3,'Meena',10,2,150000,'2019-01-10'),
(4,'Kiran',10,2,150000,'2020-07-01'),
(5,'Arjun',10,3,95000,'2023-02-20'),
(6,'Priya',20,1,170000,'2016-09-12'),
(7,'Sanjay',20,6,120000,'2021-11-01'),
(8,'Divya',20,6,120000,'2022-03-15'),
(9,'Farhan',20,7,125000,'2024-01-08'),
(10,'Lakshmi',30,1,160000,'2018-04-23'),
(11,'Vikram',30,10,140000,'2019-08-30'),
(12,'Neha',30,10,110000,'2025-01-06'),
(13,'Rahul',NULL,1,90000,'2025-05-19'),
(14,'Sneha',30,11,175000,'2020-02-17');

CREATE TABLE customers (customer_id INT PRIMARY KEY, name TEXT, city TEXT, signup_date DATE, email TEXT);
INSERT INTO customers VALUES
(1,'Anil','Hyderabad','2024-11-05','anil@mail.com'),
(2,'Bhavna','Chennai','2024-12-12','bhavna@mail.com'),
(3,'Chetan','Hyderabad','2025-01-03','chetan@mail.com'),
(4,'Deepa','Mumbai','2025-01-15','deepa@mail.com'),
(5,'Esha','Bengaluru','2025-01-20','ESHA@mail.com'),
(6,'Farooq','Chennai','2025-02-02','farooq@mail.com'),
(7,'Gita','Mumbai','2025-02-18',NULL),
(8,'Hari','Hyderabad','2025-03-01','esha@mail.com'),
(9,'Indu','Pune','2025-03-09','indu@mail.com'),
(10,'Jay',NULL,'2025-03-25','jay@mail.com');

CREATE TABLE products (product_id INT PRIMARY KEY, name TEXT, category TEXT, price INT);
INSERT INTO products VALUES
(1,'Kindle','Electronics',9000),(2,'Headphones','Electronics',2500),(3,'Charger','Electronics',800),
(4,'Notebook','Stationery',120),(5,'Pen Set','Stationery',300),(6,'Backpack','Accessories',1800),
(7,'Water Bottle','Accessories',450),(8,'Desk Lamp','Home',1500);

CREATE TABLE orders (order_id INT PRIMARY KEY, customer_id INT, order_date DATE, amount NUMERIC(10,2), status TEXT);
INSERT INTO orders (order_id,customer_id,order_date,status) VALUES
(101,1,'2025-01-02','delivered'),(102,2,'2025-01-05','delivered'),(103,1,'2025-01-09','cancelled'),
(104,3,'2025-01-15','delivered'),(105,4,'2025-01-20','delivered'),(106,1,'2025-01-28','delivered'),
(107,5,'2025-02-03','delivered'),(108,2,'2025-02-07','returned'),(109,3,'2025-02-11','delivered'),
(110,6,'2025-02-14','delivered'),(111,1,'2025-02-20','delivered'),(112,4,'2025-02-25','shipped'),
(113,7,'2025-03-02','delivered'),(114,3,'2025-03-05','delivered'),(115,1,'2025-03-11','delivered'),
(116,8,'2025-03-14','cancelled'),(117,5,'2025-03-18','delivered'),(118,2,'2025-03-22','delivered'),
(119,6,'2025-03-30','delivered'),(120,3,'2025-04-02','delivered'),(121,1,'2025-04-06','shipped'),
(122,9,'2025-04-10','delivered'),(123,5,'2025-04-12','delivered'),(124,4,'2025-04-19','delivered');

CREATE TABLE order_items (order_id INT, product_id INT, qty INT, unit_price INT, PRIMARY KEY (order_id, product_id));
INSERT INTO order_items VALUES
(101,1,1,9000),(101,3,1,800),(102,2,1,2500),(103,6,1,1800),(104,4,5,120),(104,5,2,300),
(105,2,1,2500),(105,3,2,800),(106,7,2,450),(107,1,1,9000),(108,2,1,2500),(109,6,1,1800),(109,7,1,450),
(110,4,10,120),(111,2,1,2500),(111,3,1,800),(112,5,3,300),(113,1,1,8500),(114,3,1,800),(114,2,1,2400),
(115,6,1,1800),(115,4,3,120),(116,1,1,8500),(117,2,1,2400),(117,3,1,800),(118,7,3,450),(119,5,1,300),
(119,4,4,120),(120,1,1,8500),(120,6,1,1800),(121,2,2,2400),(122,3,1,800),(123,6,1,1750),(123,7,1,450),
(124,2,1,2400),(124,3,1,800);
UPDATE orders o SET amount = t.amt FROM (SELECT order_id, SUM(qty*unit_price) amt FROM order_items GROUP BY order_id) t WHERE t.order_id = o.order_id;

CREATE TABLE tgt_orders AS SELECT * FROM orders;
DELETE FROM tgt_orders WHERE order_id = 124;
UPDATE tgt_orders SET amount = 1100 WHERE order_id = 110;
UPDATE tgt_orders SET status = 'delivered' WHERE order_id = 112;
INSERT INTO tgt_orders VALUES (125,10,'2025-04-20',300,'delivered');

CREATE TABLE logins (user_id TEXT, login_date DATE);
INSERT INTO logins VALUES
('u1','2025-03-01'),('u1','2025-03-02'),('u1','2025-03-03'),('u1','2025-03-05'),('u1','2025-03-06'),('u1','2025-03-07'),('u1','2025-03-08'),('u1','2025-03-10'),
('u2','2025-03-01'),('u2','2025-03-03'),('u2','2025-03-04'),('u2','2025-03-04'),
('u3','2025-03-02'),('u3','2025-03-03'),('u3','2025-03-04'),('u3','2025-03-05'),('u3','2025-03-06'),
('u4','2025-03-01'),
('u5','2025-03-07'),('u5','2025-03-08'),('u5','2025-03-15');

CREATE TABLE events (user_id TEXT, event_time TIMESTAMP, event_type TEXT);
INSERT INTO events VALUES
('u1','2025-03-01 09:00','view'),('u1','2025-03-01 09:05','cart'),('u1','2025-03-01 09:20','purchase'),
('u1','2025-03-01 11:00','view'),('u1','2025-03-01 11:10','view'),
('u2','2025-03-01 09:10','view'),('u2','2025-03-01 09:15','cart'),('u2','2025-03-01 10:30','view'),
('u2','2025-03-01 10:35','cart'),('u2','2025-03-01 10:40','purchase'),
('u3','2025-03-01 09:30','view'),('u3','2025-03-01 09:45','view'),
('u4','2025-03-01 10:00','view'),('u4','2025-03-01 10:02','cart'),
('u5','2025-03-01 12:00','view'),('u5','2025-03-01 12:50','view'),('u5','2025-03-01 12:55','cart');

CREATE TABLE job_runs (run_id INT PRIMARY KEY, job_name TEXT, start_ts TIMESTAMP, end_ts TIMESTAMP, status TEXT, rows_written INT);
INSERT INTO job_runs VALUES
(1,'glue_orders','2025-03-01 01:00','2025-03-01 01:20','SUCCEEDED',1000),
(2,'glue_orders','2025-03-02 01:00','2025-03-02 01:25','SUCCEEDED',1100),
(3,'glue_orders','2025-03-03 01:00','2025-03-03 01:05','FAILED',0),
(4,'glue_orders','2025-03-04 01:00','2025-03-04 01:04','FAILED',0),
(5,'glue_orders','2025-03-05 01:00','2025-03-05 01:06','FAILED',0),
(6,'glue_orders','2025-03-06 01:00','2025-03-06 01:50','SUCCEEDED',3300),
(7,'glue_orders','2025-03-07 01:00','2025-03-07 01:22','SUCCEEDED',1200),
(8,'glue_customers','2025-03-01 01:10','2025-03-01 01:30','SUCCEEDED',200),
(9,'glue_customers','2025-03-02 01:15','2025-03-02 01:20','FAILED',0),
(10,'glue_customers','2025-03-03 01:10','2025-03-03 01:35','SUCCEEDED',210),
(11,'glue_customers','2025-03-05 01:10','2025-03-05 01:30','SUCCEEDED',205),
(12,'glue_customers','2025-03-06 01:30','2025-03-06 02:10','SUCCEEDED',220),
(13,'glue_customers','2025-03-07 01:10','2025-03-07 01:28','SUCCEEDED',0),
(14,'emr_events','2025-03-06 01:40','2025-03-06 02:30','SUCCEEDED',50000),
(15,'emr_events','2025-03-07 01:15','2025-03-07 01:25','SUCCEEDED',48000);

CREATE TABLE transactions (txn_id INT PRIMARY KEY, account_id TEXT, txn_ts TIMESTAMP, amount INT);
INSERT INTO transactions VALUES
(1,'A1','2025-03-01 10:00',5000),(2,'A1','2025-03-01 12:00',-1200),(3,'A1','2025-03-01 12:05',-1200),(4,'A1','2025-03-02 09:00',-300),
(5,'A2','2025-03-01 08:00',10000),(6,'A2','2025-03-01 08:30',-9500),(7,'A2','2025-03-03 18:00',-400),
(8,'A3','2025-03-02 11:00',700),(9,'A3','2025-03-02 11:03',-250),(10,'A3','2025-03-02 11:06',-250),(11,'A3','2025-03-02 11:30',-250);

CREATE TABLE stg_customer_cdc (customer_id INT, name TEXT, city TEXT, op CHAR(1), updated_at TIMESTAMP, lsn BIGINT);
INSERT INTO stg_customer_cdc VALUES
(3,'Chetan','Hyderabad','U','2025-04-01 10:00',1001),
(3,'Chetan','Pune','U','2025-04-03 09:00',1005),
(5,'Esha','Bengaluru','U','2025-04-02 08:00',1002),
(5,'Esha','Chennai','U','2025-04-02 08:00',1003),
(9,'Indu',NULL,'D','2025-04-04 12:00',1006),
(11,'Kavya','Hyderabad','I','2025-04-05 07:00',1007),
(11,'Kavya','Hyderabad','I','2025-04-05 07:00',1007);

CREATE TABLE dim_customer (customer_sk SERIAL PRIMARY KEY, customer_id INT, name TEXT, city TEXT, valid_from DATE, valid_to DATE, is_current BOOLEAN);
INSERT INTO dim_customer (customer_id,name,city,valid_from,valid_to,is_current) VALUES
(1,'Anil','Vizag','2024-11-05','2025-02-01',false),
(1,'Anil','Hyderabad','2025-02-01','9999-12-31',true),
(2,'Bhavna','Chennai','2024-12-12','9999-12-31',true),
(3,'Chetan','Hyderabad','2025-01-03','9999-12-31',true),
(4,'Deepa','Mumbai','2025-01-15','9999-12-31',true),
(5,'Esha','Bengaluru','2025-01-20','9999-12-31',true),
(6,'Farooq','Chennai','2025-02-02','9999-12-31',true),
(7,'Gita','Mumbai','2025-02-18','9999-12-31',true),
(8,'Hari','Hyderabad','2025-03-01','9999-12-31',true),
(9,'Indu','Pune','2025-03-09','9999-12-31',true),
(10,'Jay',NULL,'2025-03-25','9999-12-31',true);

CREATE TABLE daily_sales (sale_date DATE, store TEXT, revenue INT, PRIMARY KEY (sale_date, store));
INSERT INTO daily_sales VALUES
('2025-03-01','HYD',1200),('2025-03-02','HYD',1500),('2025-03-03','HYD',900),('2025-03-05','HYD',2000),
('2025-03-06','HYD',1800),('2025-03-07','HYD',1100),('2025-03-09','HYD',2500),('2025-03-10','HYD',1700),
('2025-03-01','BLR',800),('2025-03-02','BLR',950),('2025-03-03','BLR',1000),('2025-03-04','BLR',700),('2025-03-05','BLR',1200);

CREATE TABLE quarterly_sales (region TEXT PRIMARY KEY, q1 INT, q2 INT, q3 INT, q4 INT);
INSERT INTO quarterly_sales VALUES ('South',120,135,NULL,160),('North',90,110,100,95),('West',70,NULL,85,99);

CREATE TABLE s3_objects (key TEXT PRIMARY KEY, size_bytes BIGINT, last_modified TIMESTAMP);
INSERT INTO s3_objects VALUES
('raw/orders/dt=2025-03-01/part-0000.snappy.parquet',134217728,'2025-03-01 02:10'),
('raw/orders/dt=2025-03-01/part-0001.snappy.parquet',120586240,'2025-03-01 02:10'),
('raw/orders/dt=2025-03-02/part-0000.snappy.parquet',141557760,'2025-03-02 02:12'),
('raw/orders/dt=2025-03-02/_SUCCESS',0,'2025-03-02 02:12'),
('raw/customers/dt=2025-03-01/part-0000.snappy.parquet',2097152,'2025-03-01 02:30'),
('raw/customers/dt=2025-03-01/part-0001.snappy.parquet',1048576,'2025-03-01 02:30'),
('raw/customers/dt=2025-03-01/part-0002.snappy.parquet',524288,'2025-03-01 02:30'),
('raw/customers/dt=2025-03-02/part-0000.snappy.parquet',3145728,'2025-03-02 02:31'),
('raw/events/dt=2025-03-02/hr=01/part-0000.json.gz',8388608,'2025-03-02 01:59'),
('raw/events/dt=2025-03-02/hr=02/part-0000.json.gz',9437184,'2025-03-02 02:59');

CREATE TABLE api_events (id INT PRIMARY KEY, payload JSONB);
INSERT INTO api_events VALUES
(1,'{"user":{"id":"u1","country":"IN"},"event":"purchase","ts":"2025-03-01T10:00:00Z","items":[{"sku":"P1","qty":2,"price":100},{"sku":"P2","qty":1,"price":50}]}'),
(2,'{"user":{"id":"u2","country":"US"},"event":"purchase","ts":"2025-03-01T11:30:00Z","items":[{"sku":"P2","qty":3,"price":50}]}'),
(3,'{"user":{"id":"u3"},"event":"view","ts":"2025-03-01T12:00:00Z","items":[]}'),
(4,'{"user":{"id":"u1","country":"IN"},"event":"purchase","ts":"2025-03-02T09:15:00Z","items":[{"sku":"P3","qty":1,"price":900}],"coupon":"NEW10"}');

CREATE TABLE pipeline_deps (job TEXT, depends_on TEXT);
INSERT INTO pipeline_deps VALUES
('stg_orders','raw_orders'),('stg_customers','raw_customers'),('fct_sales','stg_orders'),('fct_sales','stg_customers'),
('dim_customer','stg_customers'),('rpt_revenue','fct_sales'),('rpt_revenue','dim_customer');

CREATE TABLE tickets (ticket_id INT PRIMARY KEY);
INSERT INTO tickets VALUES (1),(2),(3),(5),(6),(9),(10),(11),(15);

CREATE TABLE account_status (account_id TEXT, status_date DATE, status TEXT);
INSERT INTO account_status VALUES
('A1','2025-03-01','active'),('A1','2025-03-02','active'),('A1','2025-03-03','suspended'),('A1','2025-03-04','suspended'),
('A1','2025-03-05','active'),('A1','2025-03-06','active'),('A2','2025-03-01','active'),('A2','2025-03-02','closed');

CREATE TABLE subscriptions (user_id TEXT, start_date DATE, end_date DATE);
INSERT INTO subscriptions VALUES
('u1','2025-01-01','2025-01-31'),('u1','2025-01-20','2025-02-15'),('u1','2025-03-01','2025-03-31'),
('u2','2025-02-01','2025-02-28'),
('u3','2025-01-10','2025-01-20'),('u3','2025-01-21','2025-02-05');
