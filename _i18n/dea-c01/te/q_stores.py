# Telugu quiz text for section stores
Q = {
"2d3fz7p56wj": {
"q": "6 KB items యొక్క second కి 10 strongly consistent reads కి ఎన్ని RCUs కావాలి?",
"e": "6 KB 8 KB కి round up = ప్రతి read కి 2 RCUs; 10 × 2 = 20."
},
"ov1g5vqnws": {
"q": "Table key లో భాగం కాని status ద్వారా users orders ని query చేయాలి. Table ఇప్పటికే ఉంది. ఏమి జోడించాలి?",
"o": [
"status మీద global secondary index",
"status మీద local secondary index",
"Filter తో Scan",
"చేతితో update చేసే రెండో table"
],
"e": "GSIs ని ఏ సమయంలోనైనా వేరే key తో జోడించవచ్చు."
},
"s3d3o09a8f": {
"q": "Expire అయిన session items ని ఖర్చు లేకుండా ఆటోమేటిక్‌గా ఎలా delete చేయవచ్చు?",
"o": [
"Expiry attribute మీద TTL enable చేయడం",
"రాత్రిపూట Scan చేసి delete చేయడం",
"DAX వాడటం",
"Global tables వాడటం"
],
"e": "TTL write capacity వాడకుండా expire అయిన items ని delete చేస్తుంది."
},
"1wo08joam0l": {
"q": "Analysts పెద్ద DynamoDB table ని దాని performance ని ప్రభావితం చేయకుండా Athena తో query చేయాలి. ఏది ఉత్తమం?",
"o": [
"Table ని S3 కి export చేసి (PITR నుంచి) export ని query చేయడం",
"ప్రతి గంట Athena నుంచి Scans నడపడం",
"Table RCUs పెంచడం",
"DAX వాడటం"
],
"e": "S3 కి export read capacity వాడదు."
},
"78jdf6oxxg": {
"q": "Availability Zone fail అయితే ఏ RDS feature ఆటోమేటిక్ failover ఇస్తుంది?",
"o": [
"Multi-AZ deployment",
"Read replicas",
"Automated backups",
"RDS Proxy"
],
"e": "Multi-AZ ఇంకో AZ లో synchronous standby ఉంచుతుంది."
},
"2al4qnv6nbz": {
"q": "భారీ reporting queries production PostgreSQL database ని నెమ్మది చేస్తున్నాయి. కనీస మార్పుతో load ని ఏది తగ్గిస్తుంది?",
"o": [
"Reports ని read replica కి పంపడం",
"Multi-AZ enable చేయడం",
"RDS Proxy వాడటం",
"DynamoDB కి తరలించడం"
],
"e": "Read replicas read-only traffic ని వేరుగా serve చేస్తాయి."
},
"136ffb90gm4": {
"q": "Full-text search, dashboards తో log analytics కి ఏ service ఉత్తమం?",
"e": "OpenSearch search, log analytics కోసం నిర్మించబడింది."
},
"wdmjnoxloy": {
"q": "ఒక team కి durable Redis-compatible in-memory primary database కావాలి. ఏ service సరిపోతుంది?",
"e": "MemoryDB Multi-AZ transaction log తో durable."
},
"wzybzc0hpp": {
"q": "Iceberg table నిన్న ఎలా ఉందో అలా query చేయడానికి ఏ feature వీలు కల్పిస్తుంది?",
"o": [
"FOR TIMESTAMP AS OF తో time travel",
"Partition projection",
"ప్రతి file మీద S3 versioning",
"Glue crawler"
],
"e": "Iceberg time లేదా version ద్వారా query చేయగల snapshots ఉంచుతుంది."
},
"2363qyboseg": {
"q": "ఒక table కి CDC నుంచి తరచుగా చిన్న updates వస్తాయి, త్వరగా రాయాలి. ఏ Iceberg mode సరిపోతుంది?",
"o": [
"Merge-on-read",
"Copy-on-write",
"ఏదీ కాదు; Iceberg update చేయలేదు",
"Interleaved"
],
"e": "MoR data files ని మళ్ళీ రాయడం బదులు delete files రాస్తుంది."
},
"29pp4zahk3t": {
"q": "S3 Tables ఆటోమేటిక్‌గా ఏమి అందిస్తాయి?",
"o": [
"Compaction, snapshot management వంటి Iceberg table maintenance",
"DynamoDB లో relational joins",
"ఉచిత Athena queries",
"Kinesis streams"
],
"e": "Table buckets మీ కోసం Iceberg maintenance ని manage చేస్తాయి."
},
"29rj46ecep2": {
"q": "Iceberg S3 మీద writes ని atomic గా ఎలా చేస్తుంది?",
"o": [
"Commit catalog pointer ని కొత్త metadata file కి మారుస్తుంది",
"S3 bucket ని lock చేస్తుంది",
"Parquet files ని అక్కడే edit చేస్తుంది",
"DynamoDB ని storage గా వాడుతుంది"
],
"e": "Readers పాత లేదా కొత్త snapshot చూస్తారు, ఎప్పుడూ మిశ్రమం కాదు."
},
"19o9t9w4xox": {
"q": "Embedding దేన్ని సూచిస్తుంది?",
"o": [
"Text అర్థాన్ని numbers vector గా",
"File యొక్క compressed copy",
"Encryption key",
"Column మీద database index"
],
"e": "సమాన అర్థాలు దగ్గర దగ్గర vectors ఇస్తాయి."
},
"1ugrse4a9yv": {
"q": "ఎక్కువ memory ఖర్చుతో సాధారణంగా ఎక్కువ recall, వేగవంతమైన queries ఏ index రకం ఇస్తుంది?",
"e": "HNSW వేగవంతమైన, ఖచ్చితమైన కానీ ఎక్కువ memory వాడే multi-layer graph build చేస్తుంది."
},
"p4lfikvdjh": {
"q": "ఒక company S3 నుంచి documents ingest చేసి citations తో ప్రశ్నలకు జవాబిచ్చే managed RAG solution కోరుకుంటోంది. ఏమి వాడాలి?",
"o": [
"Amazon Bedrock Knowledge Bases",
"Amazon Kinesis",
"AWS Glue DataBrew",
"Amazon Neptune మాత్రమే"
],
"e": "Knowledge Bases chunking, embedding, storage, retrieval ని manage చేస్తాయి."
},
"xi6mqs4tgu": {
"q": "అతి తక్కువ storage ఖర్చుతో చాలా పెద్ద vector sets కోసం ఏ vector store design చేయబడింది?",
"e": "S3 Vectors sub-second queries తో S3-ఆధారిత vector buckets లో vectors ని store చేస్తుంది."
},
"9v1zmnoqak": {
"q": "Dashboards నెమ్మదిగా ఉన్నాయి, తెరిచిన ప్రతిసారి Redshift cluster మీద load పెడతాయి. ఏ Quick Sight feature సహాయపడుతుంది?",
"o": [
"Scheduled refresh తో dataset ని SPICE లోకి import చేయడం",
"Direct query",
"Embedded analytics",
"Row-level security"
],
"e": "SPICE in-memory storage నుంచి dashboards ని serve చేస్తుంది."
},
"27ckyveyk90": {
"q": "Regional managers shared Quick Sight dashboard లో తమ region మాత్రమే చూడాలి. ఏమి configure చేయాలి?",
"o": [
"Dataset మీద row-level security rules",
"ప్రతి manager కి వేరే dashboard",
"Column-level security",
"SPICE refresh"
],
"e": "RLS ప్రతి user లేదా group కి rows ని filter చేస్తుంది."
},
"1anq4een245": {
"q": "Shared projects తో SQL analytics, Spark, notebooks, ML, GenAI కోసం ఒకే environment ని ఏ service అందిస్తుంది?",
"e": "Unified Studio ఈ tools ని ఒకచోట చేరుస్తుంది."
},
"666ykpeypp": {
"q": "Athena మీద Quick Sight dashboard access denied తో fail అవుతోంది. సంభావ్య కారణం ఏమిటి?",
"o": [
"Quick Sight service role కి S3 data లేదా results bucket కి permission లేదు",
"SPICE నిండింది",
"Dashboard embed అయింది",
"Row-level security off"
],
"e": "Quick Sight కి Athena, data, results location కి access కావాలి."
},
"2btv3eoo1n0": {
"q": "ఒక mobile game millions players ద్వారా single-digit milliseconds లో చదివి రాయాల్సిన player state ని servers manage చేయకుండా store చేస్తుంది. ఏమి వాడాలి?",
"o": [
"Amazon DynamoDB",
"Amazon Redshift",
"Athena తో Amazon S3",
"Amazon RDS for Oracle"
],
"e": "DynamoDB scale లో స్థిరమైన తక్కువ latency తో serverless key-value storage.",
"w": [
"సరిగ్గా సరిపోతుంది.",
"Analytics కోసం warehouse, ప్రతి player lookups కి కాదు.",
"Seconds, milliseconds కాదు.",
"Instance management కావాలి, సులభంగా scale కాదు."
]
},
"15ajlwuxt98": {
"q": "order_id మీద key ఉన్న DynamoDB table customer_email ద్వారా queries ని కూడా support చేయాలి. Table ఇప్పటికే production లో ఉంది. ఏది ఉత్తమం?",
"o": [
"customer_email partition key గా GSI create చేయడం",
"customer_email మీద LSI create చేయడం",
"Filter expression తో Scan",
"కొత్త key తో table ని rebuild చేయడం"
],
"e": "ఉన్న tables కి ఏ key తోనైనా GSIs జోడించవచ్చు.",
"w": [
"సరైనది.",
"LSIs table తో పాటు create చేయాలి, దాని partition key పంచుకుంటాయి.",
"ప్రతిసారి మొత్తం table చదువుతుంది.",
"అంతరాయం కలిగించేది, అనవసరం."
]
},
"1iwqfdwyvlh": {
"q": "మొత్తం consumed capacity provisioned కంటే చాలా తక్కువ ఉన్నా DynamoDB table throttle అవుతోంది. చాలా writes partition key value 'GLOBAL' వాడతాయి. పరిష్కారం ఏమిటి?",
"o": [
"Writes పంచడానికి key ని మళ్ళీ design చేయడం (ఉదా: random suffix జోడించడం, write sharding)",
"Provisioned WCUs పెంచడం",
"DAX జోడించడం",
"TTL enable చేయడం"
],
"e": "ఒకే hot key value ఒక partition ని ఓవర్‌లోడ్ చేస్తుంది.",
"w": [
"Hot partition ని సరిచేస్తుంది.",
"Capacity partitions అంతటా పంచబడుతుంది; hot ది ఇంకా throttle అవుతుంది.",
"DAX reads ని cache చేస్తుంది, writes ని కాదు.",
"సంబంధం లేదు."
]
},
"1x97xzkpnf6": {
"q": "DynamoDB orders table లో ప్రతి మార్పు search index ని update చేసే Lambda function కి push కావాలి. ఏమి enable చేయాలి?",
"o": [
"Lambda trigger తో DynamoDB Streams",
"TTL",
"Global tables",
"PITR"
],
"e": "Streams item-level మార్పులను Lambda కి deliver చేస్తాయి.",
"w": [
"సరిగ్గా ఇదే.",
"Expire అయిన items ని మాత్రమే delete చేస్తుంది.",
"Regions అంతటా replicate చేస్తుంది.",
"Backups కోసం."
]
},
"lv0q6z01y0": {
"q": "Analysts కి table capacity వాడకుండా Athena లో 3 TB DynamoDB table యొక్క వారపు analysis కావాలి. ఏమి చేయాలి?",
"o": [
"DynamoDB export to S3 (incremental exports) వాడి Athena తో query చేయడం",
"ప్రతి వారం Athena federated query Scans నడపడం",
"RCUs పెంచి Scan చేయడం",
"Lambda function తో items copy చేయడం"
],
"e": "Exports PITR backups నుంచి చదువుతాయి, table capacity నుంచి కాదు.",
"w": [
"Table మీద ప్రభావం లేదు.",
"Scans capacity వాడతాయి.",
"ఖరీదు, table ని ప్రభావితం చేస్తుంది.",
"నెమ్మది, capacity వాడుతుంది."
]
},
"29yfj0dy2ot": {
"q": "ఒక reporting tool production Aurora PostgreSQL database మీద భారీ queries నడిపి application ని నెమ్మది చేస్తోంది. అత్యంత సులభమైన పరిష్కారం ఏమిటి?",
"o": [
"Aurora read replica జోడించి reporting tool ని reader endpoint కి point చేయడం",
"RDS మీద Multi-AZ enable చేయడం",
"Backup retention పెంచడం",
"DAX వాడటం"
],
"e": "Aurora replicas shared storage నుంచి read traffic ని serve చేస్తాయి.",
"w": [
"Reads ని తరలిస్తుంది.",
"Standby reads ని serve చేయదు.",
"సంబంధం లేదు.",
"DAX DynamoDB కోసం."
]
},
"a2lw78c7oo": {
"q": "Application logs ని seconds లో keyword ద్వారా search చేయగలగాలి, dashboards ఉండాలి, పాత logs చౌకగా ఉంచాలి. ఏమి వాడాలి?",
"o": [
"Hot, UltraWarm/cold tiers తో Amazon OpenSearch Service",
"Amazon RDS",
"Amazon DynamoDB",
"Amazon Neptune"
],
"e": "OpenSearch చౌకైన warm, cold storage తో full-text search, log analytics ని handle చేస్తుంది.",
"w": [
"దీని కోసమే నిర్మించబడింది.",
"Scale లో full-text log search కోసం కాదు.",
"Full-text search లేదు.",
"Graph database."
]
},
"18xen2wuufx": {
"q": "S3 మీద data lake table వ్యక్తిగత customers యొక్క GDPR deletions, concurrent writers, పాత versions queries ని support చేయాలి. ఏ రెండు ఎంపికలు సరిపోతాయి?",
"o": [
"Table ని Apache Iceberg format లో store చేయడం",
"దాని మీద Athena లేదా Spark MERGE/DELETE, time travel వాడటం",
"సాధారణ CSV files ఉంచి మొత్తం folders ని చేతితో మళ్ళీ రాయడం",
"S3 versioning మాత్రమే on చేయడం",
"DynamoDB TTL వాడటం"
],
"e": "Iceberg ACID writes, row-level deletes, time travel ఇస్తుంది.",
"w": [
"Guarantees అందిస్తుంది.",
"Engines యొక్క Iceberg support పని చేస్తుంది.",
"తప్పులు జరిగే అవకాశం, concurrent-safe కాదు.",
"Files ని version చేస్తుంది, table rows ని కాదు.",
"సంబంధం లేదు."
]
},
"ptr7o69mty": {
"q": "ప్రతి నిమిషం streaming updates వచ్చే Iceberg table మీద queries ప్రతి రోజు నెమ్మదిస్తున్నాయి. ఏ maintenance ఎక్కువగా missing?",
"o": [
"Small, delete files compaction (లేదా automatic compaction / S3 Tables)",
"ఎక్కువ partitions జోడించడం",
"S3 Transfer Acceleration on చేయడం",
"Athena workgroup limit పెంచడం"
],
"e": "తరచుగా చిన్న writes చాలా small files, delete files create చేస్తాయి; compaction వాటిని మళ్ళీ రాస్తుంది.",
"w": [
"Small-files సమస్యను సరిచేస్తుంది.",
"సాధారణంగా పరిస్థితిని దిగజారుస్తుంది.",
"Upload speed మాత్రమే.",
"Queries ని వేగం చేయదు."
]
},
"m6pt1m01o1": {
"q": "Athena, Redshift నుంచి query చేయగల, automatic compaction, snapshot clean-up తో managed Iceberg tables ని అతి తక్కువ operational effort తో team కోరుకుంటోంది. ఏమి వాడాలి?",
"o": [
"Glue Data Catalog తో integrate అయిన Amazon S3 Tables (table buckets)",
"Parquet folders తో general purpose S3 bucket",
"DynamoDB",
"EMR HDFS"
],
"e": "S3 Tables Iceberg maintenance ని ఆటోమేటిక్‌గా manage చేస్తాయి.",
"w": [
"Managed Iceberg.",
"Table format లేదా maintenance లేదు.",
"Lake table format కాదు.",
"తాత్కాలికం, self-managed."
]
},
"1nfe5h4jddv": {
"q": "ఒక internal assistant S3 లోని 200,000 policy documents నుంచి sources cite చేస్తూ, కనీస custom code తో employee ప్రశ్నలకు జవాబివ్వాలి. ఏమి build చేయాలి?",
"o": [
"RetrieveAndGenerate ద్వారా వాడే, S3 documents మీద Amazon Bedrock Knowledge Base",
"ప్రతి రోజు అన్ని documents మీద model ని fine-tune చేయడం",
"PDFs మీద Athena SQL",
"Model లేకుండా Kendra index మాత్రమే"
],
"e": "Knowledge Bases citations తో managed RAG అందిస్తాయి.",
"w": [
"Managed RAG.",
"ఖరీదు, update చేయడం నెమ్మది, citations లేవు.",
"Athena PDFs ని అర్థవంతంగా చదవదు.",
"Generated answers లేకుండా search."
]
},
"10qc2z96t8a": {
"q": "ఒక RAG system 2 billion embeddings store చేస్తుంది. Queries అరుదు, sub-second latency పర్వాలేదు, storage ఖర్చు వీలైనంత తక్కువ ఉండాలి. ఏ vector store ఉత్తమంగా సరిపోతుంది?",
"o": [
"Amazon S3 Vectors",
"MemoryDB",
"Memory-optimised nodes తో provisioned OpenSearch",
"ElastiCache"
],
"e": "S3 Vectors పెద్ద, ఖర్చు-సున్నితమైన vector sets కోసం నిర్మించబడింది.",
"w": [
"Scale లో అతి తక్కువ ఖర్చు.",
"In-memory: ఈ size లో ఖరీదు.",
"నడిపి ఉంచడం ఖరీదు.",
"Cache, durable vector store కాదు."
]
},
"1quqe2yqoh7": {
"q": "Vector index తక్కువ query latency తో అత్యధిక recall ఇవ్వాలి, తగినంత memory అందుబాటులో ఉంది. ఏ index రకం ఎంచుకోవాలి?",
"o": [
"HNSW",
"ఒక probe తో IVF",
"అన్ని vectors యొక్క flat scan",
"B-tree"
],
"e": "HNSW memory ఖర్చుతో ఎక్కువ recall, వేగవంతమైన queries అందిస్తుంది.",
"w": [
"ఉత్తమ recall/latency.",
"తక్కువ recall.",
"ఖచ్చితం కానీ scale లో నెమ్మది.",
"Vectors కోసం కాదు."
]
},
"11fhh5d7yqu": {
"q": "Knowledge Base లోకి పంపే documents లో customer phone numbers, emails ఉన్నాయి, అవి ఎప్పుడూ answers లో కనిపించకూడదు. Data engineer ఏమి చేయాలి? (ఉత్తమ జవాబు ఎంచుకోండి.)",
"o": [
"Ingestion కి ముందు PII ని గుర్తించి redact చేయడం (ఉదా: Comprehend లేదా Glue sensitive data detection తో), Bedrock Guardrails PII filters వర్తింపజేయడం",
"వాటిని నివారించడానికి model మీద ఆధారపడటం",
"పెద్ద embedding dimension వాడటం",
"Vectors ని వేరే Region లో store చేయడం"
],
"e": "Source ని శుభ్రం చేసి రెండో రక్షణ రేఖగా guardrails జోడించండి.",
"w": [
"పొరల రక్షణ (defence in depth).",
"నమ్మదగినది కాదు.",
"సంబంధం లేదు.",
"సంబంధం లేదు."
]
},
"1cn25olg9fv": {
"q": "Athena మీద Quick Sight dashboards నెమ్మదిగా ఉన్నాయని, ప్రతి view ఒక query నడపడం వల్ల Athena ఖర్చులు పెరుగుతున్నాయని business users ఫిర్యాదు చేస్తున్నారు. Data రోజువారీ మారుతుంది. ఏమి చేయాలి?",
"o": [
"రోజువారీ scheduled refresh తో datasets ని SPICE లోకి import చేయడం",
"Direct query కి మారడం",
"ఎక్కువ Athena workgroups జోడించడం",
"Row-level security off చేయడం"
],
"e": "SPICE memory నుంచి dashboards ని serve చేస్తుంది, ప్రతి refresh కి ఒకసారి Athena ని query చేస్తుంది.",
"w": [
"వేగం, చౌక.",
"ప్రస్తుత సమస్య ఇదే.",
"ఖర్చు మీద ప్రభావం లేదు.",
"Security, speed కాదు."
]
}
}
