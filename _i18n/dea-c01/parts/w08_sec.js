/* ===================== WEEK 8: SECURITY AND GOVERNANCE ===================== */
F.lf=svgf("How Lake Formation enforces a permission","0 0 760 350",
  bx(20,40,150,62,"Analyst","role: marketing-analyst",{s:1})+
  bx(220,40,140,62,"Athena","integrated engine",{s:1,c:"a"})+ar([[170,71],[218,71]],{s:1,c:"a"})+pk([[170,71],[220,71]],{only:"1",c:"a"})+
  zn(410,20,330,180,"Lake Formation","permissions on catalog objects",{s:2,c:"t"})+
  bx(426,66,298,120,"","SELECT on customers|cols: id, city, segment|rows: country = 'IN'|or LF-Tag sensitivity=public",{s:2,al:"l",mono:true,r:6})+
  ar([[360,60],[408,60]],{s:2,c:"t"})+ar([[408,90],[362,90]],{s:3,c:"t"})+tx(385,112,"temporary",{c:"lbl",tc:"t",s:3})+tx(385,126,"credentials",{c:"lbl",tc:"t",s:3})+
  zn(220,230,300,100,"S3 data lake (registered location)","",{s:4,c:"g"})+
  bx(236,268,268,46,"","customers/*.parquet",{s:4,mono:true,r:6})+
  ar([[290,102],[340,228]],{s:4,c:"g"})+pk([[290,102],[340,230]],{only:"4"})+
  bx(560,240,180,80,"Result","3 columns, Indian|customers only",{s:5,c:"o"})+ar([[520,280],[558,280]],{s:5,c:"o"}),
 ["An analyst runs a query in Athena (or Redshift Spectrum, EMR, Glue, Quick Sight). These engines are <b>integrated</b> with Lake Formation.",
  "Athena asks Lake Formation what this role may see. The grants say: table customers, three columns, rows where country = 'IN'. Grants can be on names or on <b>LF-Tags</b>.",
  "Lake Formation hands the engine <b>temporary credentials</b> for the registered S3 location. The analyst needs no S3 permissions of their own.",
  "The engine reads the files from S3…",
  "…and returns only the allowed columns and rows. Every access is logged in CloudTrail."]);

F.envelope=svgf("Envelope encryption with KMS (how SSE-KMS works)","0 0 760 300",
  bx(20,30,140,60,"S3 (or Redshift,","Glue, EBS…)",{s:1})+
  bx(300,30,160,60,"AWS KMS","KMS key never leaves",{s:1,c:"a"})+ar([[160,50],[298,50]],{s:1,c:"a"})+tx(229,42,"GenerateDataKey",{c:"lbl",tc:"a",s:1})+
  ar([[298,72],[162,72]],{s:2,c:"a"})+tx(205,92,"data key: plain + encrypted",{c:"lbl",tc:"a",s:2})+
  bx(20,150,140,60,"Object data","encrypted with|plaintext data key",{s:3,c:"o"})+ar([[90,90],[90,148]],{s:3,c:"o"})+
  bx(200,150,150,60,"Stored together","ciphertext +|encrypted data key",{s:4,c:"t"})+ar([[160,180],[198,180]],{s:4,c:"t"})+
  bx(400,150,150,60,"Plaintext key","deleted from memory",{s:4,c:"w"})+
  bx(560,30,180,60,"Key policy + IAM","who may use the key",{s:5,c:"b"})+ar([[558,60],[462,60]],{s:5,c:"b"})+
  bx(300,240,280,48,"Read: Decrypt(encrypted data key)","needs kms:Decrypt permission",{s:5,c:"b"}),
 ["When S3 stores an object with SSE-KMS, it asks <b>KMS</b> for a new <b>data key</b>, using your KMS key.",
  "KMS returns the data key twice: in plaintext and encrypted under your KMS key. The KMS key itself never leaves KMS.",
  "S3 encrypts the object with the plaintext data key.",
  "It stores the encrypted object together with the <b>encrypted</b> data key, and throws the plaintext key away. This is <b>envelope encryption</b>.",
  "To read, S3 asks KMS to decrypt the data key, which works only if the <b>key policy</b> and IAM allow the caller. That's why KMS permissions control access to the data, and every use is logged in CloudTrail."]);

F.rotate=svgf("Secrets Manager rotates a database password","0 0 760 280",
  bx(20,30,150,60,"Glue job / Lambda","GetSecretValue",{s:1})+
  bx(300,30,170,60,"Secrets Manager","secret: redshift/etl",{s:1,c:"a"})+ar([[170,60],[298,60]],{s:1,c:"a",both:true})+pk([[300,60],[170,60]],{only:"1",c:"a"})+
  bx(300,150,170,60,"Rotation Lambda","every 30 days",{s:2,c:"t"})+ar([[385,90],[385,148]],{s:2,c:"t"})+
  bx(580,150,160,60,"Database","Redshift / RDS",{s:3,c:"o"})+ar([[470,180],[578,180]],{s:3,c:"o"})+tx(524,172,"set new password",{c:"lbl",tc:"o",s:3})+
  ar([[300,200],[230,240],[110,240],[95,92]],{s:4,c:"a",dash:true})+tx(160,262,"apps fetch the new value next time",{c:"lbl",tc:"a",s:4}),
 ["Applications don't store passwords. They call <b>GetSecretValue</b> at run time (and cache it briefly), using an IAM role.",
  "On a schedule, Secrets Manager invokes a <b>rotation function</b> (built in for RDS, Aurora, Redshift and DocumentDB).",
  "The function creates a new password, sets it in the database, tests it and marks it as current.",
  "Applications get the new value on their next call. No code change, no outage, and nothing sensitive in code or config."]);

F.audit=svgf("Who did what, what changed, is it healthy?","0 0 760 320",
  zn(20,20,220,280,"Your account","",{s:1})+
  ["IAM user/role calls","S3 bucket policy edit","Glue job runs","Lambda errors"].map((t,i)=>bx(36,62+i*58,188,44,"",t,{s:1,r:6})).join("")+
  bx(300,30,200,70,"CloudTrail","API calls: who, what,|when, from where",{s:2,c:"a"})+
  bx(300,125,200,70,"AWS Config","resource settings over|time + compliance rules",{s:3,c:"t"})+
  bx(300,220,200,70,"CloudWatch","metrics, logs, alarms",{s:4,c:"o"})+
  ar([[224,84],[298,64]],{s:2,c:"a"})+ar([[224,142],[298,160]],{s:3,c:"t"})+ar([[224,200],[298,250]],{s:4,c:"o"})+ar([[224,258],[298,256]],{s:4,c:"o"})+
  bx(560,30,180,70,"S3 + Athena","or CloudTrail Lake",{s:2,c:"g"})+ar([[500,64],[558,64]],{s:2,c:"g"})+
  bx(560,125,180,70,"Non-compliant?","auto-remediate (SSM)",{s:3,c:"w"})+ar([[500,160],[558,160]],{s:3,c:"w"})+
  bx(560,220,180,70,"Alarm → SNS","or EventBridge",{s:4,c:"w"})+ar([[500,256],[558,256]],{s:4,c:"w"}),
 ["Everything that happens in an account is an API call, a configuration change or a runtime signal.",
  "<b>CloudTrail</b> records API calls (who did what, when, from where). Store trails in S3 and query them with Athena or CloudTrail Lake.",
  "<b>AWS Config</b> records how each resource's configuration changes over time and checks it against <b>rules</b> (for example, “S3 buckets must be encrypted”), optionally fixing problems automatically.",
  "<b>CloudWatch</b> collects metrics and logs from jobs and services, and raises <b>alarms</b> that notify people or trigger actions."]);

F.catalog=svgf("Publish and subscribe in SageMaker Catalog","0 0 760 300",
  zn(20,20,220,260,"Producer project","Sales data team",{s:1,c:"a"})+
  bx(36,72,188,56,"Iceberg table","sales.orders",{s:1})+bx(36,148,188,70,"Business metadata","glossary terms, owner,|AI descriptions, DQ score",{s:2,c:"t"})+
  bx(290,100,180,80,"SageMaker Catalog","searchable assets",{s:2,c:"a"})+ar([[224,183],[288,150]],{s:2,c:"a"})+pk([[224,183],[290,150]],{only:"2",c:"a"})+
  zn(520,20,220,260,"Consumer project","Marketing analysts",{s:3,c:"o"})+
  bx(536,72,188,56,"Search & request","subscription + reason",{s:3,c:"o"})+ar([[534,100],[472,124]],{s:3,c:"o"})+
  bx(290,220,180,56,"Owner approves","",{s:4,c:"w"})+ar([[380,180],[380,218]],{s:4,c:"w"})+
  bx(536,168,188,80,"Access granted","Lake Formation / Redshift|grants applied|automatically",{s:5,c:"g"})+ar([[470,248],[534,220]],{s:5,c:"g"})+pk([[470,248],[536,220]],{only:"5"}),
 ["A producer team owns a dataset, such as an Iceberg table of orders.",
  "They <b>publish</b> it to the catalog with business metadata: glossary terms, owner, descriptions (which can be AI-generated), data quality scores and lineage.",
  "A consumer finds it by searching business terms and sends a <b>subscription request</b> explaining why they need it.",
  "The data owner reviews and approves (or rejects) the request.",
  "The catalog applies the underlying grants in Lake Formation or Redshift automatically. Access is governed, logged and revocable."]);

add("sec","lake-formation","AWS Lake Formation",`
${learn(["What Lake Formation adds on top of IAM and S3 policies","Registering locations and the data lake administrator","Database, table and column grants; data filters for rows and cells","Tag-based access control with LF-Tags","Cross-account sharing","Hybrid access mode and common pitfalls"])}
<p><b>AWS Lake Formation</b> centralises permissions for the data lake. Instead of writing complex S3 bucket policies and IAM policies per path, you grant access to <b>databases, tables, columns and rows</b> in the Glue Data Catalog, in a way that feels like a database GRANT. Integrated engines enforce it.</p>
${F.lf}
<h2>Building blocks</h2>
${table(["Concept","Meaning"],[
 ["Data lake administrator","A principal who can grant any permission in Lake Formation"],
 ["Registered location","An S3 path Lake Formation manages; engines receive temporary credentials for it (credential vending) instead of users needing S3 access"],
 ["Grants","SELECT, INSERT, DELETE, ALTER, DESCRIBE, CREATE_TABLE… on catalogs, databases, tables and columns; with grant option to delegate"],
 ["Data filters","Row-level filters (a WHERE condition) and column lists combined into cell-level security"],
 ["LF-Tags","Key-value tags (domain=sales, sensitivity=pii) on databases, tables or columns. Grant on tag expressions instead of on each table: <b>LF-TBAC</b> (tag-based access control) scales to thousands of tables"]])}
<p>Integrated services include Athena, Redshift Spectrum and data sharing, EMR, Glue, Quick Sight and SageMaker.</p>
<h2>Cross-account sharing</h2>
<ul><li>Grant a table, database or LF-Tag to another AWS account or organization (Lake Formation uses AWS RAM behind the scenes).</li><li>The consumer account's data lake administrator accepts the share, creates a <b>resource link</b> in its own catalog, and grants it to its local users.</li><li>This is the backbone of <b>data mesh</b> designs: producer accounts keep ownership, consumers query in place, nothing is copied.</li></ul>
<h2>Hybrid access mode and pitfalls</h2>
<ul><li>By default, for compatibility, new catalog resources grant access to the special <b>IAMAllowedPrincipals</b> group, meaning plain IAM permissions still work. To enforce Lake Formation, remove that default and revoke the IAMAllowedPrincipals grants on your resources.</li><li><b>Hybrid access mode</b> lets you move a location to Lake Formation gradually, opting in specific users while others keep IAM/S3 access.</li><li>Users still need IAM permission to call the services (Athena, Glue GetTable, <code>lakeformation:GetDataAccess</code>); Lake Formation then decides what data they see.</li></ul>
${tip("<p>“Column-level or row-level access to data lake tables across Athena and Redshift Spectrum” → <b>Lake Formation</b> grants and <b>data filters</b>.<br>“Hundreds of tables, permissions by classification” → <b>LF-Tags</b>.<br>“Share catalog tables with another account without copying” → Lake Formation <b>cross-account</b> grants + resource links.<br>“Users can still read everything despite LF grants” → <b>IAMAllowedPrincipals</b> still granted.</p>")}
`,[
 {q:"Analysts may see all columns of the customers table except email and phone. How should you enforce this for Athena and Redshift Spectrum?",o:["Lake Formation column-level grant (or data filter) excluding those columns","An S3 bucket policy","A separate copy of the table","CloudTrail"],a:[0],e:"Lake Formation enforces column restrictions in integrated engines."},
 {q:"Permissions must be managed for 2,000 tables based on sensitivity. What scales best?",o:["LF-Tags with tag-based grants","Individual grants on each table","One IAM policy per table","S3 ACLs"],a:[0],e:"Grant on tag expressions; new tables inherit access through their tags."},
 {q:"How does another account query your Lake Formation tables without copying data?",o:["Cross-account grant; the consumer creates a resource link and grants it locally","Export to CSV and email","S3 replication","Share the root user"],a:[0],e:"Resource links point to shared catalog objects."},
 {q:"After setting Lake Formation grants, users still see all data. What is the likely cause?",o:["IAMAllowedPrincipals still has permissions on the resources","CloudTrail is disabled","The table is Parquet","The bucket is versioned"],a:[0],e:"Remove the IAMAllowedPrincipals default to enforce Lake Formation."}
]);

add("sec","kms","KMS and encryption",`
${learn(["Encryption at rest and in transit","KMS key types and key policies","Envelope encryption","S3 encryption options, Bucket Keys and enforcing encryption","Cross-account use of KMS keys","Rotation, multi-Region keys and CloudHSM"])}
<p><b>Encryption at rest</b> protects stored data (S3 objects, Redshift blocks, EBS volumes). <b>Encryption in transit</b> protects data moving over the network (TLS/HTTPS). On AWS, at-rest encryption is mostly handled by <b>AWS KMS</b> (Key Management Service).</p>
<h2>KMS key types</h2>
${table(["Type","Who manages","Notes"],[
 ["AWS owned keys","AWS, invisible to you","Used by default in some services; no control or audit"],
 ["AWS managed keys (aws/s3, aws/glue…)","AWS, in your account","Free to store; automatic rotation; you can't change the key policy or share across accounts"],
 ["Customer managed keys","You","Full control: key policy, grants, rotation (yearly by default, or a period you choose), disable, schedule deletion (7–30 days wait); can be shared across accounts"]])}
${F.envelope}
<h2>Key policies</h2>
<p>Every KMS key has a <b>key policy</b>, its resource policy. Unlike most AWS resources, IAM policies alone are not enough: the key policy must allow the account (usually via the default statement that delegates to IAM) or the principal directly. <b>Grants</b> give temporary, programmatic permission, often used by AWS services.</p>
<h2>S3 encryption options</h2>
${table(["Option","Keys","When"],[
 ["SSE-S3","S3-managed keys (AES-256). <b>Default for all new objects since 2023</b>","Baseline encryption, no key control needed"],
 ["SSE-KMS","A KMS key (AWS managed or customer managed); every use logged in CloudTrail; access also needs kms:Decrypt","Compliance, audit, separation of duties, cross-account control"],
 ["DSSE-KMS","Two layers of encryption with KMS","Rules that require dual-layer encryption"],
 ["SSE-C","You send your own key with each request; AWS doesn't store it","You must manage keys entirely outside AWS"],
 ["Client-side","You encrypt before uploading","End-to-end control"]])}
<ul><li><b>S3 Bucket Keys</b> reduce KMS calls (and cost, and throttling risk) by up to 99% by using a bucket-level key to create data keys.</li><li>Enforce rules with a <b>bucket policy</b>: deny PutObject unless <code>s3:x-amz-server-side-encryption</code> is <code>aws:kms</code> (and the right key), and deny any request where <code>aws:SecureTransport</code> is false (forces TLS).</li></ul>
<h2>Cross-account KMS</h2>
<p>For account B to read data encrypted with account A's key: the <b>key policy in A</b> must allow account B (or its role) to use kms:Decrypt, <b>and</b> the IAM policy of B's role must allow kms:Decrypt on that key ARN. Both sides are required, just like cross-account S3 access. AWS managed keys can't be shared this way, so cross-account data needs a customer managed key.</p>
<h2>Other services</h2>
<ul><li>Glue, Athena, Redshift, Kinesis, Firehose, DynamoDB, EMR, SQS, SNS and CloudWatch Logs all support KMS encryption. Glue <b>security configurations</b> encrypt job output, logs and bookmarks.</li><li><b>Multi-Region keys</b>: the same key material in several Regions, so encrypted data can be decrypted after replication without re-encrypting.</li><li><b>AWS CloudHSM</b>: dedicated, single-tenant hardware security modules you control, for strict compliance (FIPS 140-3 level 3) or custom cryptography.</li></ul>
${tip("<p>“Audit every use of the encryption key, control who decrypts” → <b>SSE-KMS</b> with a <b>customer managed key</b>.<br>“KMS throttling or cost from millions of S3 objects” → <b>S3 Bucket Keys</b>.<br>“Another account gets AccessDenied reading KMS-encrypted objects” → update the <b>key policy</b> and their IAM policy.<br>“Reject uploads that aren't KMS-encrypted” → <b>bucket policy deny</b>.<br>“Force HTTPS” → deny when <b>aws:SecureTransport</b> is false.</p>")}
`,[
 {q:"What is required for account B to decrypt S3 objects encrypted with a customer managed key in account A?",o:["The key policy in A allows B, and B's IAM policy allows kms:Decrypt on the key","Only a bucket policy","Only B's IAM policy","Nothing; KMS keys are public"],a:[0],e:"Both the key policy and the caller's IAM permissions must allow it."},
 {q:"An S3 workload with millions of objects hits KMS request limits. What reduces KMS calls?",o:["Enable S3 Bucket Keys","Switch to SSE-C","Disable versioning","Use multipart upload"],a:[0],e:"Bucket Keys cut KMS requests dramatically."},
 {q:"How do you force all requests to a bucket to use HTTPS?",o:["Bucket policy denying requests where aws:SecureTransport is false","Enable default encryption","Use SSE-KMS","Enable Object Lock"],a:[0],e:"The aws:SecureTransport condition key identifies non-TLS requests."},
 {q:"In envelope encryption, what is stored with the encrypted object?",o:["The encrypted data key","The plaintext data key","The KMS key material","Nothing"],a:[0],e:"Only the encrypted data key is stored; KMS decrypts it when needed."}
]);

add("sec","secrets-macie","Secrets Manager, Parameter Store, Macie and PII",`
${learn(["Storing credentials safely with Secrets Manager","Automatic rotation","Systems Manager Parameter Store and when it's enough","Finding sensitive data in S3 with Amazon Macie","Masking, hashing and anonymising PII in pipelines","Data privacy: residency, retention and Clean Rooms"])}
<h2>AWS Secrets Manager</h2>
<p>Stores secrets (database passwords, API keys, tokens), encrypted with KMS, and returns them to authorised IAM principals at run time. Glue connections, Redshift, RDS, EMR, MWAA and Lambda integrate with it.</p>
${F.rotate}
<ul><li><b>Automatic rotation</b> with built-in Lambda functions for RDS, Aurora, Redshift and DocumentDB, or your own function for other systems.</li><li><b>Resource policies</b> allow cross-account access; replication copies secrets to other Regions.</li><li>Priced per secret per month plus API calls.</li></ul>
<h2>Systems Manager Parameter Store</h2>
<p>Stores configuration values and secrets in a hierarchy (<code>/etl/prod/batch_size</code>). <b>SecureString</b> parameters are encrypted with KMS. Standard parameters are free. There's no built-in rotation. Use it for configuration and simple secrets; use <b>Secrets Manager</b> when you need rotation, cross-account sharing or database integrations.</p>
<h2>Amazon Macie</h2>
<p><b>Macie</b> uses machine learning and pattern matching to <b>discover sensitive data in S3</b>: names, addresses, card numbers, passport and national ID numbers, credentials and more.</p>
<ul><li><b>Managed data identifiers</b> cover many PII types and countries; <b>custom data identifiers</b> (regex + keywords) find your own patterns such as employee IDs.</li><li><b>Automated sensitive data discovery</b> samples objects across all buckets continuously; <b>discovery jobs</b> scan chosen buckets in depth.</li><li>Also reports bucket-level risks: public buckets, unencrypted buckets, buckets shared with other accounts.</li><li>Findings go to <b>EventBridge</b> and <b>Security Hub</b>, so you can alert, tag or quarantine objects automatically.</li></ul>
<h2>Handling PII in pipelines</h2>
${table(["Technique","What it does","Reversible?"],[
 ["Masking","Hide part of a value: XXXX-XXXX-1234","No (for the viewer)"],
 ["Hashing (with a secret salt)","Replace a value with a consistent hash so joins still work","No"],
 ["Tokenisation","Replace with a token; the real value is kept in a secure vault","Yes, for authorised systems"],
 ["Encryption","Column-level encryption with a key","Yes, with the key"],
 ["Generalisation / aggregation","Age 34 → 30–39; drop fine-grained location","No"]])}
<p>Tools: Glue <b>Detect sensitive data</b> transform (detect and redact/hash in ETL), DataBrew PII transforms, Amazon <b>Comprehend</b> PII detection for free text, Redshift dynamic data masking, Lake Formation column filters, Bedrock Guardrails for GenAI.</p>
<h2>Privacy and residency</h2>
<ul><li><b>Data residency</b>: keep data in approved Regions; use SCPs (service control policies) to deny other Regions, and check replication targets.</li><li><b>Retention</b>: S3 Lifecycle expiration, DynamoDB TTL, log retention settings; Object Lock where deletion must be prevented.</li><li><b>AWS Clean Rooms</b>: several companies analyse their combined data with agreed rules, without sharing the raw data with each other.</li></ul>
${tip("<p>“Database password must rotate every 30 days automatically” → <b>Secrets Manager</b>.<br>“Store configuration values cheaply, some encrypted” → <b>Parameter Store</b> (SecureString).<br>“Find which S3 buckets contain credit card numbers” → <b>Macie</b>.<br>“Remove PII during the Glue ETL job” → Glue <b>Detect sensitive data</b>.<br>“Partners analyse overlap of customer lists without sharing raw data” → <b>Clean Rooms</b>.</p>")}
`,[
 {q:"A Redshift password used by Glue jobs must rotate automatically every 30 days. What should you use?",o:["AWS Secrets Manager with rotation","Parameter Store standard parameter","Environment variables","A text file in S3"],a:[0],e:"Secrets Manager rotates Redshift credentials with a built-in function."},
 {q:"Which service discovers sensitive data such as passport numbers across S3 buckets?",o:["Amazon Macie","AWS Config","Amazon Inspector","AWS Shield"],a:[0],e:"Macie scans S3 for sensitive data."},
 {q:"Analysts must join tables on email without ever seeing real email addresses. What technique fits?",o:["Hash the email with a secret salt consistently","Mask all but the domain randomly per row","Delete the column","Encrypt with a different key per row"],a:[0],e:"Consistent hashing preserves joinability while hiding the value."},
 {q:"Which is the cheapest place to keep non-rotating configuration values, some encrypted?",o:["Systems Manager Parameter Store","Secrets Manager","DynamoDB","CloudHSM"],a:[0],e:"Standard parameters are free; SecureString uses KMS."}
]);

add("sec","audit","CloudTrail, Config and CloudWatch",`
${learn(["Auditing API activity with CloudTrail: management and data events, trails, Lake","Tracking configuration and compliance with AWS Config","Monitoring pipelines with CloudWatch metrics, logs and alarms","Other security services worth recognising","Data lineage"])}
${F.audit}
<h2>AWS CloudTrail</h2>
<ul>
<li><b>Management events</b> (control-plane actions: create bucket, change policy, start job) are recorded by default and visible for 90 days in <b>Event history</b>.</li>
<li><b>Data events</b> (data-plane actions such as S3 GetObject/PutObject, Lambda Invoke, DynamoDB item operations) are <b>not</b> recorded by default; enable them on a trail or event data store, and expect extra cost.</li>
<li>A <b>trail</b> delivers logs to S3 (and optionally CloudWatch Logs) for long-term retention; an <b>organization trail</b> covers all accounts. Turn on <b>log file integrity validation</b> to prove logs weren't changed.</li>
<li>Query trails with <b>Athena</b>, or use <b>CloudTrail Lake</b> (managed event data stores with SQL queries). <b>CloudTrail Insights</b> spots unusual API activity.</li>
</ul>
<h2>AWS Config</h2>
<ul><li>Records each resource's configuration and its history: “what did this bucket's policy look like last Tuesday?”</li><li><b>Config rules</b> check compliance continuously (managed rules such as s3-bucket-server-side-encryption-enabled, or custom rules), and can trigger <b>automatic remediation</b> with Systems Manager Automation.</li><li><b>Conformance packs</b> bundle rules for standards; an <b>aggregator</b> shows compliance across accounts and Regions.</li></ul>
<h2>Amazon CloudWatch</h2>
${table(["Feature","Use in data pipelines"],[
 ["Metrics","Glue job metrics, Kinesis IteratorAge and throttling, Lambda errors and duration, Redshift CPU, custom metrics such as rows loaded"],
 ["Alarms","Notify through SNS or act when a metric crosses a threshold (or with anomaly detection)"],
 ["Logs","Job and function logs; set retention per log group; query with <b>Logs Insights</b>"],
 ["Metric filters","Turn log patterns (“ERROR”) into metrics you can alarm on"],
 ["Subscription filters","Stream logs to Lambda, Firehose or OpenSearch in real time"],
 ["Dashboards","One view of pipeline health"]])}
<pre><code>fields @timestamp, @message
| filter @message like /ERROR/
| stats count(*) as errors by bin(5m)</code></pre>
<h2>Other services to recognise</h2>
<ul><li><b>Security Hub</b>: central security findings and best-practice checks. <b>GuardDuty</b>: threat detection, including suspicious S3 access. <b>IAM Access Analyzer</b>: finds resources shared outside your account and unused access. <b>Trusted Advisor</b>: cost, security and limit checks. <b>AWS Audit Manager</b>: collects evidence for audits.</li></ul>
<h2>Data lineage</h2>
<p><b>Lineage</b> shows where data came from and what produced it, for impact analysis and audits. SageMaker Catalog (and DataZone) captures lineage, including OpenLineage events from Glue, Redshift and other tools; Glue job and Step Functions history supply the run details.</p>
${tip("<p>“Who deleted the S3 object / changed the bucket policy?” → <b>CloudTrail</b> (data events for object-level actions).<br>“Prove logs weren't tampered with” → <b>log file validation</b>.<br>“Continuously check that all buckets are encrypted and fix them” → <b>Config rules + remediation</b>.<br>“Alert when a Glue job fails or Kinesis falls behind” → <b>CloudWatch alarms</b> (or EventBridge).<br>“Search job logs for errors with a query” → <b>Logs Insights</b>.</p>")}
`,[
 {q:"An object was deleted from an S3 bucket. CloudTrail Event history shows nothing. Why?",o:["S3 object-level actions are data events, which are not recorded by default","CloudTrail only covers EC2","The bucket isn't versioned","Event history is disabled"],a:[0],e:"Enable data events on a trail or event data store to capture object-level actions."},
 {q:"Which service continuously checks that every S3 bucket has encryption enabled and can fix non-compliant buckets?",o:["AWS Config rules with remediation","CloudTrail Insights","Amazon Macie","CloudWatch Logs"],a:[0],e:"Config evaluates resource configuration against rules."},
 {q:"How can you alarm on the word ERROR appearing in a Glue job's logs?",o:["Create a metric filter on the log group and an alarm on that metric","Use AWS Config","Use CloudTrail Lake","Use Macie"],a:[0],e:"Metric filters turn log patterns into metrics."},
 {q:"Which CloudTrail feature proves log files weren't modified after delivery?",o:["Log file integrity validation","Insights","Event history","Data events"],a:[0],e:"Validation uses digest files with hashes and signatures."}
]);

add("sec","sagemaker-catalog","SageMaker Catalog and data governance",`
${learn(["Why a business data catalog matters","SageMaker Catalog (built on Amazon DataZone): domains, projects, assets","Publishing, searching, subscribing and approval","Business glossary, metadata forms, AI descriptions, lineage and data quality","Data mesh on AWS"])}
<p>The Glue Data Catalog is a <b>technical</b> catalog for engines. Business users also need a <b>business</b> catalog: what does this dataset mean, who owns it, can I trust it, and how do I get access? On AWS that is <b>Amazon SageMaker Catalog</b>, part of SageMaker Unified Studio and built on <b>Amazon DataZone</b> (which is still available as a standalone service).</p>
${F.catalog}
<h2>Concepts</h2>
${table(["Concept","Meaning"],[
 ["Domain","The top-level organisation boundary holding the catalog, users and policies"],
 ["Project","A team's workspace: members, the data it owns or uses, and its tools"],
 ["Asset","A published dataset (Glue/Iceberg table, Redshift table or view, S3 data, ML model…) with its metadata"],
 ["Business glossary","Agreed definitions of business terms (“active customer”) attached to assets and columns"],
 ["Metadata forms","Required fields when publishing, such as owner, sensitivity, retention"],
 ["Subscription","A request to use an asset; when approved, access is granted automatically"]])}
<ul><li><b>AI-generated descriptions</b> suggest business names and descriptions for tables and columns.</li><li>Data quality results from Glue Data Quality appear on assets so consumers can judge trust.</li><li><b>Lineage</b> shows upstream sources and downstream uses.</li></ul>
<h2>Data mesh</h2>
<p>A <b>data mesh</b> treats data as a <b>product</b> owned by the domain team that knows it best (sales, finance), with <b>self-service</b> infrastructure and <b>federated governance</b> (shared standards, central catalog). On AWS a typical layout is: producer accounts own their S3/Iceberg and Redshift data; a central governance account runs the catalog and Lake Formation; consumers subscribe and query in place through Lake Formation cross-account grants and Redshift data sharing. No copies, clear ownership.</p>
${tip("<p>“Business users must discover datasets with business terms and request access with approval” → <b>SageMaker Catalog</b> (or DataZone).<br>“Approved subscription should grant Lake Formation access automatically” → SageMaker Catalog <b>subscription fulfilment</b>.<br>“Domains own their data, central governance, no data copies” → <b>data mesh</b> with Lake Formation cross-account sharing and a central catalog.<br>“Technical schema for Athena and Spark” → still the <b>Glue Data Catalog</b>.</p>")}
`,[
 {q:"Business analysts need to search for datasets by business terms and request access that the owner approves. Which service fits?",o:["Amazon SageMaker Catalog (DataZone)","AWS Glue crawlers","Amazon Macie","AWS Config"],a:[0],e:"SageMaker Catalog provides discovery, subscription and approval workflows."},
 {q:"What happens when a subscription request in SageMaker Catalog is approved?",o:["Grants are applied automatically, for example in Lake Formation","The data is emailed to the requester","A new copy of the table is made","Nothing; access must be set manually"],a:[0],e:"Subscription fulfilment manages the underlying permissions."},
 {q:"In a data mesh, who owns each dataset?",o:["The domain team that produces and understands it","One central data team only","The cloud provider","Every consumer"],a:[0],e:"Domains own data products; governance is federated."},
 {q:"Which catalog do Athena and Spark read table schemas from?",o:["The Glue Data Catalog","SageMaker Catalog business glossary","CloudTrail","Macie"],a:[0],e:"The technical metadata lives in the Glue Data Catalog."}
]);

//@@EXTRA
addPractice("sec","sec-practice","Practice bank: security and governance","Lake Formation, KMS, secrets, Macie, PII handling, auditing and data governance",[
 {d:4,q:"Data scientists using Athena must see the customers table without the ssn column, and only rows for the EU. Engineers using EMR must see everything. What is the least-effort way to enforce this consistently?",
  o:["Lake Formation data filter (row filter + column exclusion) granted to the data scientists, full grant to engineers","Maintain two copies of the table","Separate buckets with bucket policies","A view in Athena only"],a:[0],
  e:"Lake Formation enforces the same rules across integrated engines.",
  w:["Central, consistent and no copies.","Duplicate data and pipelines.","Can't filter rows or columns inside files.","Doesn't protect access through other engines or S3."]},
 {d:4,q:"A company has 3,000 catalog tables. Access should depend on a sensitivity classification (public, internal, pii). What is the most scalable approach?",
  o:["Assign LF-Tags for sensitivity and grant permissions on tag expressions","Grant each table individually","Write an IAM policy per table","Use S3 object tags only"],a:[0],
  e:"LF-TBAC scales: new tables get access via their tags.",
  w:["Scales with tags.","Unmanageable.","Unmanageable and not fine-grained.","Not enforced by Lake Formation engines."]},
 {d:4,q:"A central account shares a Lake Formation table with a consumer account. Consumer analysts can't see it in Athena. The consumer admin has accepted the share. What is missing?",
  o:["A resource link in the consumer catalog and a grant on it (and the shared table) to the analysts","A copy of the data","An S3 bucket ACL","A new KMS key"],a:[0],
  e:"Consumers access shared tables through resource links granted locally.",
  w:["Completes the setup.","Unnecessary.","ACLs aren't the mechanism.","Not the cause here."]},
 {d:4,q:"After enabling Lake Formation, column restrictions aren't being applied for some users. What should you check first?",
  o:["Whether IAMAllowedPrincipals still has permissions on the database or tables","Whether S3 versioning is on","Whether the data is compressed","The Athena engine version"],a:[0],
  e:"IAMAllowedPrincipals grants bypass Lake Formation fine-grained control.",
  w:["The usual cause.","Unrelated.","Unrelated.","Unrelated."]},
 {d:4,q:"Compliance requires that every decryption of lake data is auditable and that the security team can revoke access to the key. Which S3 encryption should be used?",
  o:["SSE-KMS with a customer managed key","SSE-S3","SSE-C","No encryption with strict bucket policy"],a:[0],
  e:"KMS usage is logged in CloudTrail and controlled by the key policy.",
  w:["Audit and control.","No per-use audit or key control.","Customer must manage keys; no KMS audit.","Fails the requirement."]},
 {d:4,q:"An analytics account's Glue job gets AccessDenied reading objects in another account's bucket. The bucket policy allows the job's role. Objects use SSE-KMS with the owner's customer managed key. What fixes it?",
  o:["Allow the role in the key policy (kms:Decrypt) and add kms:Decrypt for that key to the role's IAM policy","Make the bucket public","Switch the job to Python shell","Add a Glue crawler"],a:[0],
  e:"Cross-account KMS needs both the key policy and IAM permission.",
  w:["Both sides of KMS access.","Dangerous and still fails on KMS.","Unrelated.","Unrelated."]},
 {d:3,q:"Writing millions of small objects with SSE-KMS causes ThrottlingException from KMS and high KMS cost. What should you do?",
  o:["Enable S3 Bucket Keys on the bucket","Switch to SSE-C","Use DSSE-KMS","Increase Lambda memory"],a:[0],
  e:"Bucket Keys reduce KMS requests by up to 99%.",
  w:["Fewer KMS calls.","You must then manage keys yourself.","Two layers: more KMS work.","Unrelated."]},
 {d:4,q:"Security wants to block any upload to a bucket that isn't encrypted with a specific KMS key, and any non-HTTPS access. What should you add?",
  o:["Bucket policy with Deny statements on s3:x-amz-server-side-encryption-aws-kms-key-id mismatch and aws:SecureTransport false","AWS Config rule only","Macie","CloudTrail data events"],a:[0],
  e:"Bucket policy denies enforce the rules at request time.",
  w:["Prevents violations.","Detects after the fact.","Finds sensitive data, doesn't block uploads.","Records, doesn't block."]},
 {d:4,q:"Glue jobs connect to an RDS database. The password must not appear in scripts and must rotate monthly. What should be used?",
  o:["Secrets Manager secret with rotation, referenced by the Glue connection","Parameter Store standard parameter","Job parameters in plain text","Environment variables in the script"],a:[0],
  e:"Secrets Manager stores and rotates database credentials; Glue connections can use it.",
  w:["Secure and rotated.","No rotation.","Visible in console and logs.","Stored in code."]},
 {d:4,q:"The company must find out which of 400 S3 buckets contain personal data such as passport numbers, and be alerted when new findings appear. What should it use?",
  o:["Amazon Macie automated sensitive data discovery, with findings to EventBridge","AWS Config","Glue crawlers","IAM Access Analyzer"],a:[0],
  e:"Macie discovers sensitive data in S3 and publishes findings.",
  w:["Built for this.","Checks configuration, not contents.","Infers schemas, not sensitivity.","Finds external access, not PII."]},
 {d:4,q:"A dataset shared with analysts contains customer emails. Analysts need to count distinct customers and join datasets on email, but must not see real addresses. What should the ETL do?",
  o:["Replace email with a salted hash (consistent across datasets)","Drop the email column","Mask emails randomly per row","Encrypt with a new random key per run"],a:[0],
  e:"Consistent hashing keeps joins and distinct counts working.",
  w:["Hidden but joinable.","Can't join or count.","Breaks joins.","Values change between runs; joins break."]},
 {d:3,q:"An auditor asks who changed a bucket policy two months ago. Where is the answer?",
  o:["CloudTrail management events (trail in S3 or CloudTrail Lake), or Config history for the bucket","CloudWatch metrics","Macie findings","S3 server access logs only"],a:[0],
  e:"CloudTrail records PutBucketPolicy calls; Config shows the configuration over time.",
  w:["Shows who and when.","No API history.","Sensitive data only.","May not include the caller identity in useful form and must be enabled beforehand."]},
 {d:3,q:"The team must know when any S3 bucket in the organization becomes unencrypted or public, and fix it automatically. What fits best?",
  o:["AWS Config managed rules with automatic remediation, aggregated across accounts","CloudTrail Event history","Athena queries once a month","Lambda polling every bucket hourly"],a:[0],
  e:"Config evaluates continuously and can remediate.",
  w:["Continuous compliance and fixes.","No compliance checks.","Too slow.","Custom code that Config replaces."]},
 {d:3,q:"A Glue job should alert the team if the word 'DataQualityFailure' appears in its logs. What is the simplest solution?",
  o:["CloudWatch Logs metric filter on the job's log group with an alarm to SNS","AWS Config rule","CloudTrail Insights","Macie custom identifier"],a:[0],
  e:"Metric filters turn log patterns into alarmable metrics.",
  w:["Simple and direct.","Not for log content.","For API anomalies.","For S3 content."]},
 {d:4,q:"Several business units must discover each other's datasets in business terms, request access, and have approved requests turn into Lake Formation grants automatically. What should be used?",
  o:["Amazon SageMaker Catalog (DataZone) with subscription workflows","A shared spreadsheet of tables","Glue crawlers","IAM Identity Center only"],a:[0],
  e:"SageMaker Catalog provides discovery, approval and automatic fulfilment.",
  w:["Purpose-built.","Manual and error-prone.","Technical metadata only.","Identity, not catalog or access workflow."]}
]);

addInterview("sec","sec-interview","Interview questions: security and governance","Lake Formation, KMS, secrets, PII, auditing and data governance",[
 {l:"b",q:"What does Lake Formation add on top of IAM and S3 bucket policies?",a:"<p>Fine-grained, database-style permissions on catalog objects: databases, tables, columns, rows and cells, granted centrally and enforced consistently by Athena, Redshift Spectrum, EMR, Glue and Quick Sight. It vends temporary credentials for registered S3 locations so users don't need direct S3 access, supports tag-based access control with LF-Tags, and simplifies cross-account sharing. IAM still controls who can call the services.</p>",f:"Fine-grained control, credential vending, and the remaining role of IAM."},
 {l:"i",q:"How do you implement row- and column-level security in the data lake?",a:"<p>With Lake Formation data filters: a row filter expression plus included or excluded columns, granted to specific roles, so the same table returns different data to different users in every integrated engine. For scale I classify columns and tables with LF-Tags and grant on tag expressions. In Redshift I'd use RLS policies and dynamic data masking, and in Quick Sight dataset RLS.</p>",f:"Lake Formation data filters plus LF-Tags; knowing per-engine options."},
 {l:"i",q:"Explain envelope encryption.",a:"<p>Data is encrypted with a data key; the data key is itself encrypted with a KMS key that never leaves KMS. The encrypted data key is stored alongside the data. To read, the service asks KMS to decrypt the data key, which requires permission on the KMS key. It's efficient (bulk data never travels to KMS) and lets KMS key policies control access to all data protected by that key, with every use logged in CloudTrail.</p>",f:"Why it's used, not only how."},
 {l:"i",q:"How do you share KMS-encrypted S3 data across accounts?",a:"<p>Use a customer managed key (AWS managed keys can't be shared). In the owning account, the bucket policy allows the consumer role, and the key policy allows that role kms:Decrypt (and kms:GenerateDataKey if it writes). In the consumer account, the role's IAM policy allows s3:GetObject on the bucket and kms:Decrypt on the key ARN. If Lake Formation manages the location, use LF cross-account grants instead and make sure the LF service role can use the key.</p>",f:"Both sides for both S3 and KMS."},
 {l:"b",q:"Secrets Manager or Parameter Store?",a:"<p>Secrets Manager for credentials that should rotate automatically, cross-account or multi-Region secrets, and native integrations with RDS, Redshift and Glue connections; it costs per secret. Parameter Store for configuration and simple secrets (SecureString) where rotation isn't needed; standard parameters are free.</p>",f:"Rotation as the deciding feature."},
 {l:"i",q:"How do you protect PII in a data pipeline?",a:"<p>Classify first (Macie on S3, Glue sensitive data detection in ETL). Then minimise: drop what isn't needed; hash with a secret salt for joinable identifiers; tokenise when authorised systems need the original; mask for display. Restrict raw zones with Lake Formation and KMS, apply column-level grants or DDM for curated data, and log access with CloudTrail. Apply retention with lifecycle rules, and handle deletion requests with Iceberg row-level deletes.</p>",f:"Discover, minimise, protect, audit and delete."},
 {l:"b",q:"CloudTrail versus CloudWatch versus Config?",a:"<p>CloudTrail records API calls: who did what and when. CloudWatch monitors operational health: metrics, logs, alarms and dashboards. Config records resource configurations over time and evaluates compliance rules, with optional remediation. For an incident I'd use CloudTrail to find the actor, Config to see what changed, and CloudWatch to see the impact.</p>",f:"Clear separation of purpose."},
 {l:"i",q:"Why might a CloudTrail search not show who deleted an S3 object?",a:"<p>Object-level operations are data events, which aren't logged by default. You need a trail or CloudTrail Lake event data store with S3 data events enabled (ideally scoped to important buckets to control cost). S3 server access logs are an alternative but best-effort. Versioning and MFA Delete or Object Lock help prevent and recover from deletions.</p>",f:"Management versus data events."},
 {l:"s",q:"How would you design governance for a multi-account data platform (data mesh)?",a:"<p>Producer domain accounts own their S3/Iceberg tables and Redshift warehouses; a central governance account hosts the SageMaker Catalog domain and uses Lake Formation with LF-Tags for standard classifications. Producers publish data products with required metadata, quality scores and owners; consumers subscribe, owners approve, and grants are fulfilled automatically through Lake Formation cross-account sharing and Redshift datashares. Organization-wide guardrails come from SCPs (Region and encryption rules), an organization CloudTrail, Config conformance packs, and Macie. Everything is deployed with IaC.</p>",f:"Ownership, central standards, automation and auditing together."},
 {l:"i",q:"What is IAMAllowedPrincipals and why does it matter?",a:"<p>It's a virtual group Lake Formation grants permissions to by default for backward compatibility, meaning IAM policies alone decide access. As long as it holds permissions on a database or table, Lake Formation's fine-grained grants aren't enforced for that resource. When adopting Lake Formation, change the default settings for new resources, revoke IAMAllowedPrincipals on existing ones (or use hybrid access mode to migrate gradually), and grant explicitly.</p>",f:"A classic real-world gotcha."}
]);
