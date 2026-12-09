# Telugu quiz text for section rs
Q = {
"uyurrarpvt": {
"q": "ఏ Redshift component queries ని parse చేసి plan build చేస్తుంది?",
"o": [
"Leader node",
"Compute slice",
"Redshift Spectrum",
"Data API"
],
"e": "Leader node plan చేసి coordinate చేస్తుంది; compute nodes execute చేస్తాయి."
},
"ic8khrome": {
"q": "80 columns లో 3 చదివే query Redshift లో ఎందుకు వేగంగా నడుస్తుంది?",
"o": [
"Columnar storage అవసరమైన columns మాత్రమే చదువుతుంది",
"Rows JSON లో store అవుతాయి",
"Redshift అన్నిటినీ memory లో cache చేస్తుంది",
"ప్రతి column మీద indexes"
],
"e": "Columnar storage వాడని columns చదవడాన్ని నివారిస్తుంది."
},
"2dyf367c67l": {
"q": "ఒక team warehouse వాడకం అప్పుడప్పుడు, ఊహించలేనిది. Clusters size చేయాలనుకోవడం లేదు. ఏమి వాడాలి?",
"o": [
"Redshift Serverless",
"10-node DC2 cluster",
"Reserved Instances",
"Amazon RDS"
],
"e": "Serverless ఆటోమేటిక్‌గా scale అవుతుంది, వాడిన RPU-hour కి bill చేస్తుంది."
},
"11q3rk4an2f": {
"q": "ఏ node రకం compute, storage ని స్వతంత్రంగా scale చేయనిస్తుంది?",
"o": [
"Redshift Managed Storage తో RA3",
"DC2",
"ఏ node రకమైనా",
"ఏదీ కాదు"
],
"e": "RA3 data ని compute నుంచి వేరుగా managed storage లో ఉంచుతుంది."
},
"1vtmoecwjky": {
"q": "రెండు పెద్ద tables ఎప్పుడూ order_id మీద join అవుతాయి. ఏ distribution style data movement ని కనిష్టం చేస్తుంది?",
"o": [
"రెండు tables కి order_id మీద KEY",
"రెండింటికీ EVEN",
"రెండింటికీ ALL",
"ఒకదానికి AUTO, ఇంకోదానికి EVEN"
],
"e": "Match అయ్యే rows ఒకే slice మీద దిగుతాయి, కాబట్టి joins local."
},
"sdym3hel38": {
"q": "చాలా fact tables తో join అయ్యే 300-row country table కి ఏ distribution style సరిపోతుంది?",
"e": "Joins local చేయడానికి చిన్న dimensions ప్రతి node కి copy అవుతాయి."
},
"meftmsxncn": {
"q": "చాలా queries order_date ranges మీద filter చేస్తాయి. Leading sort key ఏది ఉండాలి?",
"o": [
"order_date",
"order_id",
"amount",
"Random column"
],
"e": "Filter column ద్వారా sort చేయడం zone maps blocks ని skip చేయనిస్తుంది."
},
"ui8044nert": {
"q": "Redshift లో PRIMARY KEY constraint…",
"o": [
"సమాచారం కోసం మాత్రమే, enforce కాదు",
"Duplicate rows ని నివారిస్తుంది",
"Index create చేస్తుంది",
"ప్రతి table మీద తప్పనిసరి"
],
"e": "Redshift uniqueness ని enforce చేయదు; pipeline చేయాలి."
},
"1qfyojxgd9k": {
"q": "S3 నుంచి Redshift లోకి 200 GB load చేయడానికి వేగవంతమైన మార్గం ఏమిటి?",
"o": [
"Slice సంఖ్య గుణకంలో చాలా compressed files నుంచి COPY",
"Loop లో INSERT statements",
"COPY తో ఒకే 200 GB CSV file",
"Data API ద్వారా row by row"
],
"e": "Slices అంతటా parallel COPY వేగవంతమైనది."
},
"i96x6xq4y6": {
"q": "రోజువారీ మార్పులు fact table లో ఉన్న rows ని update చేసి కొత్తవి జోడించాలి. ప్రామాణిక pattern ఏమిటి?",
"o": [
"Staging table లోకి COPY, తర్వాత target లోకి MERGE",
"నేరుగా target లోకి COPY",
"ప్రతి గంట మొత్తం fact table ని TRUNCATE చేసి reload",
"UNLOAD చేసి reload"
],
"e": "Staging + MERGE (లేదా delete+insert) upsert చేస్తుంది."
},
"vhy0vvx7qg": {
"q": "Build చేయడానికి pipeline లేకుండా Aurora MySQL data ని Redshift లోకి నిరంతరం ఏ feature replicate చేస్తుంది?",
"e": "Zero-ETL integrations Redshift లోకి managed replication."
},
"1wri3qp56ly": {
"q": "Drivers లేదా connections manage చేయకుండా Lambda function Redshift SQL నడపాలి. ఏమి వాడాలి?",
"o": [
"Redshift Data API",
"/tmp లో connection pool తో JDBC",
"Redshift Spectrum",
"Federated query"
],
"e": "Data API IAM తో HTTPS మీద asynchronous గా SQL నడుపుతుంది."
},
"2bfo0hf9xoh": {
"q": "S3 లోని Parquet files ని load చేయకుండా Redshift ఎలా query చేయగలదు?",
"o": [
"Glue Data Catalog నుంచి external schema తో Redshift Spectrum",
"UNLOAD",
"Federated query",
"Concurrency scaling"
],
"e": "Spectrum external tables ద్వారా S3 ని చదువుతుంది."
},
"1w1w46eooh9": {
"q": "Finance team Redshift Serverless workgroup కి data copy చేయకుండా ఇంకో account warehouse లోని live sales tables కి read access కావాలి. ఏమి వాడాలి?",
"o": [
"Redshift data sharing",
"రాత్రిపూట UNLOAD, COPY",
"Federated query",
"Snapshots"
],
"e": "Datashares accounts అంతటా live, read-only access ఇస్తాయి."
},
"1y8rit2ci9x": {
"q": "ఏ feature live Aurora PostgreSQL rows ని Redshift tables తో ఒకే query లో join చేస్తుంది?",
"e": "Federated query RDS/Aurora PostgreSQL, MySQL ని నేరుగా చదువుతుంది."
},
"i8yedh9jq9": {
"q": "PartiQL queries కోసం nested JSON ని ఏ Redshift data type ఉంచుతుంది?",
"o": [
"SUPER",
"VARCHAR(MAX) మాత్రమే",
"BLOB",
"GEOMETRY"
],
"e": "SUPER PartiQL తో query చేసే semi-structured data ని store చేస్తుంది."
},
"2asto1x5c3p": {
"q": "ప్రతి ఉదయం వందల analysts login అయినప్పుడు queries queue అవుతాయి. Cluster resize చేయకుండా ఏది సహాయపడుతుంది?",
"o": [
"Concurrency scaling",
"పెద్ద sort key",
"UNLOAD",
"Interleaved sort keys"
],
"e": "Concurrency scaling bursts కోసం తాత్కాలిక capacity జోడిస్తుంది."
},
"2df6q2qiyav": {
"q": "30 నిమిషాల కంటే ఎక్కువ నడిచే queries ని ఆటోమేటిక్‌గా ఎలా ఆపవచ్చు?",
"o": [
"Abort action తో query monitoring rule",
"VACUUM",
"Materialized view",
"Enhanced VPC routing"
],
"e": "QMR limits దాటిన queries ని log, hop లేదా abort చేయగలదు."
},
"2dmgyv2ot4e": {
"q": "Sales managers shared table లో తమ region rows మాత్రమే చూడాలి. ఏమి వాడాలి?",
"o": [
"Row-level security policies",
"Column-level GRANTs",
"ప్రతి region కి వేరే cluster",
"Dynamic data masking"
],
"e": "RLS user లేదా role ఆధారంగా rows ని filter చేస్తుంది."
},
"1kwcl7yccvt": {
"q": "పెద్ద join మీద query plan DS_BCAST_INNER చూపిస్తుంది. అది ఏమి సూచిస్తుంది?",
"o": [
"Data nodes మధ్య broadcast అవుతోంది; distribution keys ని review చేయండి",
"Result cache పని చేస్తోంది",
"Table encrypt అయి ఉంది",
"Query Spectrum వాడుతోంది"
],
"e": "Broadcast steps అంటే join కోసం ఖరీదైన data movement."
},
"1mslj1cboqd": {
"q": "2 TB fact table, 1.5 TB line-items table చాలా queries లో order_id మీద join అవుతాయి, అవి నెమ్మదిగా ఉన్నాయి. Query plan DS_DIST_BOTH చూపిస్తుంది. ఏమి చేయాలి?",
"o": [
"రెండు tables మీద DISTKEY(order_id) set చేయడం",
"రెండు tables మీద DISTSTYLE ALL set చేయడం",
"Interleaved sort key వాడటం",
"Concurrency scaling జోడించడం"
],
"e": "ఒకే order_id ఉన్న rows ని ఒకే చోట ఉంచడం join ని local చేస్తుంది.",
"w": [
"Data redistribution ని తీసేస్తుంది.",
"Multi-TB tables ని ప్రతి node కి copy చేయడం వృథా.",
"Sorting redistribution ని సరిచేయదు.",
"Clusters జోడిస్తుంది; join ఇంకా నెమ్మది."
]
},
"d0k6srewqm": {
"q": "చాలా queries 5-సంవత్సరాల events table ని event_date ranges మీద filter చేస్తాయి. ఏ design మార్పు ఎక్కువగా సహాయపడుతుంది?",
"o": [
"event_date leading column గా compound sort key",
"DISTSTYLE ALL",
"6 columns మీద interleaved sort key",
"event_date ని VARCHAR గా store చేయడం"
],
"e": "Zone maps date range బయటి blocks ని skip చేస్తాయి.",
"w": [
"Filter column మీద block skipping.",
"భారీ copies, scan తగ్గింపు లేదు.",
"ఖరీదైన maintenance, ఒక filter column కి అవసరం లేదు.",
"చెడ్డ types, లాభం లేదు."
]
},
"1n681ohc2cw": {
"q": "Engineers COPY తో ఒకే 80 GB gzip CSV load చేస్తారు, దానికి గంటలు పడుతుంది. Cluster కి 16 slices ఉన్నాయి. ఏమి మార్చాలి?",
"o": [
"Input ని సమాన size ఉన్న 16 (లేదా 32…) compressed files గా విభజించడం",
"INSERT statements వాడటం",
"MAXERROR పెంచడం",
"Interleaved sort key వాడటం"
],
"e": "COPY files ని parallel గా, ప్రతి slice కి ఒకటి load చేస్తుంది; ఒకే gzip file ని విభజించలేము.",
"w": [
"అన్ని slices వాడుతుంది.",
"చాలా నెమ్మది.",
"Errors ని తట్టుకుంటుంది అంతే.",
"Loading speed తో సంబంధం లేదు."
]
},
"u472dqojrz": {
"q": "రోజువారీ CDC files లో customers కోసం inserts, updates ఉన్నాయి. Redshift table duplicates లేకుండా తాజా values చూపించాలి. ఉత్తమ approach ఏమిటి?",
"o": [
"Staging table లోకి COPY, తర్వాత customer_id మీద target లోకి MERGE",
"నేరుగా target లోకి COPY",
"Duplicates తిరస్కరించడానికి PRIMARY KEY మీద ఆధారపడటం",
"UNLOAD వాడటం"
],
"e": "Redshift primary keys ని enforce చేయదు, కాబట్టి upserts కి MERGE (లేదా delete + insert) కావాలి.",
"w": [
"సరైన upsert.",
"Duplicates create చేస్తుంది.",
"Enforce కాదు.",
"Export చేస్తుంది, load కాదు."
]
},
"2e0lyelgql7": {
"q": "Aurora MySQL లోని operations data analytics కోసం seconds లో Redshift లో అందుబాటులో ఉండాలి. Team pipelines build లేదా maintain చేయాలనుకోవడం లేదు. ఏమి వాడాలి?",
"o": [
"Redshift తో Aurora zero-ETL integration",
"రాత్రిపూట task తో DMS",
"ప్రతి dashboard refresh కి federated query",
"ప్రతి గంట Glue job"
],
"e": "Zero-ETL నిరంతరం replicate చేస్తుంది, AWS manage చేస్తుంది.",
"w": [
"Managed, near-real-time.",
"రాత్రిపూట చాలా నెమ్మది, management కావాలి.",
"ప్రతి refresh కి source మీద load.",
"ప్రతి గంట, maintain చేయాలి."
]
},
"hw5bmsn3ma": {
"q": "ఒక company 6 సంవత్సరాల orders ఉంచుతుంది. Analysts ముఖ్యంగా చివరి 12 నెలలు query చేస్తారు, కానీ అప్పుడప్పుడు పాత data కావాలి. అన్నిటినీ SQL తో query చేస్తూ Redshift storage ఖర్చు ఎలా తగ్గించవచ్చు?",
"o": [
"పాత data ని partitioned Parquet గా S3 కి UNLOAD చేసి Redshift Spectrum తో query చేయడం",
"12 నెలల కంటే పాత data delete చేయడం",
"పాత data ని DynamoDB కి తరలించడం",
"DISTSTYLE ALL వాడటం"
],
"e": "Hot data Redshift లో, cold data S3 లో, Spectrum ద్వారా join.",
"w": [
"చౌక storage, ఇంకా query చేయవచ్చు.",
"Data కోల్పోతారు.",
"Analytics కి సరిపోదు.",
"Storage పెంచుతుంది."
]
},
"s9sndxmu8y": {
"q": "Marketing account నిరంతరం మారే sales team Redshift tables ని query చేయాలి. Data copy కాకూడదు, marketing queries sales warehouse ని నెమ్మది చేయకూడదు. ఏమి వాడాలి?",
"o": [
"Sales warehouse నుంచి ఇంకో account లోని marketing warehouse కి datashare",
"Marketing కోసం రోజువారీ S3 కి UNLOAD",
"Marketing users కి sales cluster మీద accounts ఇవ్వడం",
"ప్రతి రోజు marketing account లో restore చేసే snapshots"
],
"e": "Data sharing live, consumer compute ని వాడుతుంది.",
"w": [
"Live, copies లేవు, వేరు compute.",
"Data ని copy చేసి ఆలస్యం చేస్తుంది.",
"అదే compute కోసం పోటీపడుతుంది.",
"Copies, పాత data."
]
},
"p34oh4qijv": {
"q": "Clickstream events Kinesis data stream ని అతి తక్కువ operational effort తో seconds లో Redshift లో query చేయగలగాలి. ఏమి చేయాలి?",
"o": [
"Auto refresh తో materialized view లోకి Redshift streaming ingestion వాడటం",
"S3 కి Firehose, తర్వాత ప్రతి గంట COPY",
"ప్రతి event ని insert చేసే Lambda function",
"రాత్రిపూట Glue job"
],
"e": "Streaming ingestion stream ని నేరుగా Redshift లోకి చదువుతుంది.",
"w": [
"Seconds latency, నడపడానికి ఏమీ లేదు.",
"ఎక్కువ latency, ఎక్కువ భాగాలు.",
"Single-row inserts నెమ్మది, ఖరీదు.",
"చాలా నెమ్మది."
]
},
"1zexleuguk4": {
"q": "చాలా users connect అయినప్పుడు ప్రతి ఉదయం 9 నుంచి 10 AM మధ్య dashboards నెమ్మదిస్తాయి. మిగతా రోజు ప్రశాంతం. Provisioned cluster మీద అత్యంత cost-effective పరిష్కారం ఏమిటి?",
"o": [
"Dashboard queue కి concurrency scaling enable చేయడం",
"Cluster size ని శాశ్వతంగా రెట్టింపు చేయడం",
"DC2 nodes కి మారడం",
"Result cache off చేయడం"
],
"e": "Concurrency scaling bursts ని handle చేస్తుంది, ఉచిత రోజువారీ credits కొంత భాగం cover చేస్తాయి.",
"w": [
"Burst capacity కి మాత్రమే చెల్లిస్తుంది.",
"రోజంతా వాడని capacity కి చెల్లిస్తుంది.",
"పాతది, concurrency ని పరిష్కరించదు.",
"విషయాలను నెమ్మది చేస్తుంది."
]
},
"uf0og9drrp": {
"q": "కొన్ని ad hoc queries మొత్తం fact table ని scan చేసి అందరినీ నెమ్మది చేస్తాయి. 10 నిమిషాల కంటే ఎక్కువ నడిచేవాటిని log చేసి 30 కంటే ఎక్కువ నడిచేవాటిని ఆపాలని team కోరుకుంటోంది. ఏమి configure చేయాలి?",
"o": [
"Log, abort actions తో WLM లో query monitoring rules",
"Materialized view",
"S3 lifecycle rule",
"Enhanced VPC routing"
],
"e": "QMR ప్రతి queue కి thresholds, actions నిర్వచిస్తుంది.",
"w": [
"సరిగ్గా ఇదే.",
"Ad hoc queries ని ఆపదు.",
"సంబంధం లేదు.",
"Network setting."
]
},
"1zhm4y4s0f3": {
"q": "ఒక dashboard ప్రతి కొన్ని నిమిషాలకు 3 billion rows మీద అదే భారీ aggregation నడుపుతుంది. Data ప్రతి గంట load అవుతుంది. ఏది ఎక్కువగా సహాయపడుతుంది?",
"o": [
"Auto refresh తో materialized view",
"ఎక్కువ WLM queues",
"Interleaved sort key",
"Table ని UNLOAD చేయడం"
],
"e": "View aggregation ని store చేస్తుంది; queries ముందే లెక్కించిన results చదువుతాయి.",
"w": [
"ఖరీదైన భాగాన్ని ముందే లెక్కిస్తుంది.",
"పనిని తగ్గించదు.",
"Aggregation ఖర్చు కోసం కాదు.",
"Data ని బయటికి తరలిస్తుంది."
]
},
"20fzh394jk3": {
"q": "Customer service analysts customers table ని query చేయవచ్చు కానీ phone numbers చివరి నాలుగు అంకెలు మాత్రమే చూడాలి. Data engineers పూర్తి numbers చూడాలి. ఏమి వాడాలి?",
"o": [
"Analyst role కి attach చేసిన dynamic data masking policy",
"Masked values తో table యొక్క వేరే copy",
"Row-level security",
"వేరే KMS key తో column encryption"
],
"e": "DDM role ఆధారంగా query సమయంలో values ని mask చేస్తుంది.",
"w": [
"Role-based masking, ఒకే table.",
"Maintain చేయాల్సిన duplicate data.",
"Rows ని filter చేస్తుంది, values ని కాదు.",
"KMS storage ని encrypt చేస్తుంది, ప్రతి user కి mask చేయదు."
]
},
"2dt3nohhnf": {
"q": "VPC endpoint policies, flow logs వర్తించేలా Redshift, S3 మధ్య COPY, UNLOAD traffic VPC ద్వారా వెళ్లాలని security కోరుతోంది. ఏమి enable చేయాలి?",
"o": [
"Enhanced VPC routing",
"Concurrency scaling",
"Audit logging",
"Public endpoint"
],
"e": "Enhanced VPC routing ఆ traffic ని VPC ద్వారా బలవంతంగా పంపుతుంది.",
"w": [
"సరిగ్గా ఇదే.",
"సంబంధం లేదు.",
"Queries ని log చేస్తుంది, traffic ని route చేయదు.",
"వ్యతిరేకం."
]
},
"1ei0xs6ap78": {
"q": "Regional managers ప్రతి region కి views create చేయకుండా shared Redshift table లో తమ region orders మాత్రమే చూడాలి. ఏమి వాడాలి?",
"o": [
"Roles కి attach చేసిన row-level security policies",
"Column-level GRANTs",
"ప్రతి region కి ఒక schema",
"Dynamic data masking"
],
"e": "RLS user లేదా role ద్వారా rows ని ఆటోమేటిక్‌గా filter చేస్తుంది.",
"w": [
"ప్రతి role కి rows ని filter చేస్తుంది.",
"Columns ని నియంత్రిస్తుంది, rows ని కాదు.",
"Maintain చేయాల్సిన చాలా copies.",
"Values ని mask చేస్తుంది, rows ని filter చేయదు."
]
},
"1v5t0vmtk7t": {
"q": "Database drivers లేదా connections manage చేయకుండా Glue job తర్వాత Step Functions workflow Redshift SQL నడపాలి. ఏ option అత్యంత సులభం?",
"o": [
"Workflow నుంచి Redshift Data API (ExecuteStatement) call చేయడం",
"JDBC driver, connection pool తో Lambda",
"psql తో EC2 instance",
"Spectrum"
],
"e": "Step Functions Data API తో నేరుగా integrate అవుతుంది.",
"w": [
"Drivers లేవు, IAM auth.",
"పని చేస్తుంది కానీ manage చేయాల్సింది ఎక్కువ.",
"Manage చేయాల్సిన server.",
"Query feature, execution method కాదు."
]
}
}
