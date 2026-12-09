# Telugu quiz text for section proc
Q = {
"1vrzzwc13ml": {
"q": "Lambda function గరిష్ట run time ఎంత?",
"o": [
"15 నిమిషాలు",
"5 నిమిషాలు",
"1 గంట",
"అపరిమితం"
],
"e": "Lambda functions గరిష్టంగా 15 నిమిషాలకు time out అవుతాయి."
},
"29tfggrs2qq": {
"q": "RDS కి రాసే Lambda function spikes సమయంలో చాలా connections తెరుస్తోంది. ఏ రెండు సహాయపడతాయి?",
"o": [
"Parallel copies ని పరిమితం చేయడానికి reserved concurrency set చేయడం",
"Connections ని pool చేయడానికి RDS Proxy వాడటం",
"Function memory పెంచడం",
"పెద్ద /tmp వాడటం",
"Asynchronous invocation కి మారడం"
],
"e": "Concurrency పరిమితి connections ని పరిమితం చేస్తుంది; RDS Proxy వాటిని pool చేసి మళ్ళీ వాడుతుంది."
},
"1a7mjphvk2u": {
"q": "Latency ముఖ్యమైన function కి cold-start ఆలస్యాన్ని ఏ feature తీసేస్తుంది?",
"e": "Provisioned concurrency environments ని initialise చేసి సిద్ధంగా ఉంచుతుంది."
},
"cpjndc6jvn": {
"q": "VPC కి attach చేసిన Lambda function S3 నుంచి చదివేటప్పుడు time out అవుతోంది. VPC కి NAT gateway లేదు. చౌకైన పరిష్కారం ఏమిటి?",
"o": [
"S3 gateway VPC endpoint జోడించడం",
"Timeout పెంచడం",
"Function కి ఎక్కువ memory ఇవ్వడం",
"IAM role తీసేయడం"
],
"e": "Gateway endpoint VPC నుంచి S3 కి private, ఉచిత access ఇస్తుంది."
},
"fnomno9s06": {
"q": "Spot Instances కి ఏ EMR node రకం అత్యంత సురక్షితమైన ఎంపిక?",
"o": [
"Task nodes",
"Primary node",
"Core nodes",
"అన్ని nodes సమానంగా"
],
"e": "Task nodes HDFS data ఉంచవు, కాబట్టి వాటిని కోల్పోతే tasks మళ్ళీ ప్రయత్నించడం మాత్రమే."
},
"1vynqocrnr3": {
"q": "రోజంతా ఉండే cluster మీద రాత్రిపూట Spark job 2 గంటలు నడుస్తుంది. ఖర్చు ఎక్కువగా ఎలా తగ్గించవచ్చు?",
"o": [
"Data S3 లో ఉంచి, job తర్వాత terminate అయ్యే transient cluster వాడటం",
"ఎక్కువ core nodes జోడించడం",
"Output ని HDFS లో store చేయడం",
"పెద్ద primary node వాడటం"
],
"e": "Job నడుస్తున్నప్పుడు మాత్రమే చెల్లించడం 22 ఖాళీ గంటలను తీసేస్తుంది."
},
"viwmbcnbx8": {
"q": "ఏ cluster manage చేయకుండా open-source Spark jobs ని ఏ option నడుపుతుంది?",
"e": "EMR Serverless capacity ని ఆటోమేటిక్‌గా provision చేసి scale చేస్తుంది."
},
"nlvvndnzxf": {
"q": "Cluster terminate అయినా ఉండాల్సిన results ని EMR job ఎక్కడ రాయాలి?",
"o": [
"Amazon S3",
"Core nodes మీద HDFS",
"Primary node disk",
"Task nodes మీద instance store"
],
"e": "S3 durable, cluster తో సంబంధం లేనిది."
},
"ae1ygzef9l": {
"q": "Redshift load చేసే ముందు Glue job పూర్తయ్యే వరకు workflow వేచి ఉండాలి. Task state ఏ integration pattern వాడాలి?",
"o": [
"Run a job (.sync)",
"Request-response",
"Wait for callback",
"1 గంట Wait state"
],
"e": ".sync job పూర్తయ్యే వరకు Step Functions ని వేచి ఉంచుతుంది."
},
"tpdprzx3ha": {
"q": "3 గంటలు నడిచే, ఏ step ని రెండుసార్లు నడపకూడని ETL pipeline కి ఏ workflow రకం సరిపోతుంది?",
"o": [
"Standard",
"Express",
"ఏదైనా; రెండూ ఒకటే",
"ఏదీ కాదు"
],
"e": "Standard workflows exactly-once semantics తో ఒక సంవత్సరం వరకు నడుస్తాయి."
},
"incv1oa16a": {
"q": "Step Functions వాడి Lambda function తో 500,000 S3 objects ని parallel గా ఎలా process చేస్తారు?",
"o": [
"S3 prefix మీద Distributed Map",
"500,000 branches తో Parallel state",
"Choice state",
"Wait state"
],
"e": "Distributed Map 10,000 వరకు concurrent child executions తో చాలా పెద్ద datasets ని handle చేస్తుంది."
},
"2gdlsz2enfs": {
"q": "తాత్కాలిక failure తర్వాత Task state ఆటోమేటిక్‌గా మళ్ళీ ప్రయత్నించేలా ఏ field చేస్తుంది?",
"e": "Retry errors, intervals, attempts, backoff ని నిర్వచిస్తుంది; retries తర్వాత errors ని Catch handle చేస్తుంది."
},
"p8mlz6s83j": {
"q": "ఒక team కి on-premises లో 200 Airflow DAGs ఉన్నాయి, కనీస మార్పులతో AWS లో నడపాలనుకుంటోంది. ఏమి వాడాలి?",
"e": "MWAA Apache Airflow నడుపుతుంది, కాబట్టి ఉన్న DAGs పని చేస్తూనే ఉంటాయి."
},
"2f720fhxddy": {
"q": "ఒక order event ని billing, analytics, email systems స్వతంత్రంగా process చేయాలి. ఉత్తమ pattern ఏమిటి?",
"o": [
"ప్రతి consumer కి ఒక SQS queue తో SNS topic",
"ముగ్గురూ పంచుకునే ఒక SQS queue",
"Producer నుంచి మూడు వేర్వేరు API calls",
"అన్నీ చేసే ఒకే Lambda"
],
"e": "SNS fan-out ప్రతి consumer కి సొంత durable queue ఇస్తుంది."
},
"26vyn0xmkv7": {
"q": "SQS queue లోని messages రెండుసార్లు process అవుతున్నాయి. Processing కి సుమారు 2 నిమిషాలు పడుతుంది. సంభావ్య కారణం ఏమిటి?",
"o": [
"Visibility timeout processing సమయం కంటే తక్కువ",
"Long polling enable అయి ఉంది",
"Queue FIFO",
"Retention period చాలా పొడవు"
],
"e": "Timeout ముగిసేలోపు message delete కాకపోతే, అది మళ్ళీ కనిపిస్తుంది."
},
"3ldb5lu1c4": {
"q": "ప్రతి customer events క్రమంలో process కావాలి, కానీ వేర్వేరు customers ని parallel గా process చేయవచ్చు. ఏమి వాడాలి?",
"o": [
"Message group ID = customer ID తో SQS FIFO queue",
"SQS standard queue",
"SNS standard topic",
"Delay queue"
],
"e": "FIFO ప్రతి message group లో క్రమం ఉంచుతుంది, groups parallel గా నడుస్తాయి."
},
"1a3qho7eayn": {
"q": "CloudFormation update చేసే మార్పులను ముందే చూడటానికి ఏది వీలు కల్పిస్తుంది?",
"o": [
"Change set",
"Drift detection",
"StackSet",
"Output"
],
"e": "Change sets execution కి ముందు additions, modifications, replacements చూపిస్తాయి."
},
"10eo4svtqlr": {
"q": "Stack delete అయినా data bucket delete కాకూడదు. ఏమి set చేయాలి?",
"o": [
"DeletionPolicy: Retain",
"Stack output",
"Parameter",
"Glue job మీద termination protection"
],
"e": "Stack పోయినా DeletionPolicy Retain resource ని ఉంచుతుంది."
},
"1sylau4npdl": {
"q": "Developers loops, reusable components తో Python లో infrastructure నిర్వచించాలనుకుంటున్నారు. ఏ tool సరిపోతుంది?",
"o": [
"AWS CDK",
"AWS SAM",
"చేతితో CloudFormation JSON",
"AWS Config"
],
"e": "CDK programming languages వాడి CloudFormation ని synthesise చేస్తుంది."
},
"yzhpilc78m": {
"q": "ఎవరో console లో Glue job settings మార్చారు. Template కి ఇక match కాని resources ని ఎలా కనుక్కోవచ్చు?",
"o": [
"CloudFormation drift detection",
"Change sets",
"CloudTrail Lake మాత్రమే",
"Trusted Advisor"
],
"e": "Drift detection అసలు configuration ని template తో పోలుస్తుంది."
},
"1re8b1j3byc": {
"q": "చిన్న CSV files (5 MB లోపు) రోజుకు కొన్ని వందల సార్లు S3 లో దిగుతాయి. ప్రతిదాన్ని ఒక నిమిషంలో validate చేసి JSON కి మార్చాలి. అత్యంత cost-effective option ఏమిటి?",
"o": [
"S3 event → Lambda function",
"ఎక్కువ కాలం నడిచే EMR cluster",
"ప్రతి నిమిషం Glue Spark job",
"Bucket ని poll చేసే EC2 instance"
],
"e": "Lambda ప్రతి file కి త్వరగా నడుస్తుంది, ఖాళీగా ఉన్నప్పుడు ఖర్చు లేదు.",
"w": [
"Event-driven, వాడినంతకే చెల్లింపు.",
"ఖరీదైన ఖాళీ cluster.",
"చిన్న files కి Spark start-up, ప్రతి run minimums వృథా.",
"ఖాళీ సమయానికి చెల్లించాలి, management కావాలి."
]
},
"1v16k70r5os": {
"q": "EMR మీద Spark job ప్రతి రాత్రి 4 గంటలు నడుస్తుంది. Cluster లో ఎక్కువ భాగం computation కి మాత్రమే వాడతారు. Job ని నమ్మకంగా ఉంచుతూ ఖర్చు ఎక్కువగా ఎలా తగ్గించవచ్చు?",
"o": [
"Transient cluster మీద instance fleet లో On-Demand primary, core nodes, Spot task nodes వాడటం",
"Primary తో సహా అన్ని nodes ని Spot మీద నడపడం",
"వేగవంతమైన starts కోసం cluster ని రోజంతా నడపడం",
"Output ని HDFS కి తరలించడం"
],
"e": "Spot task nodes, job తర్వాత terminate చేయడం సురక్షితంగా పెద్ద పొదుపులు ఇస్తాయి.",
"w": [
"చౌక, సురక్షితం.",
"Primary node కోల్పోతే cluster చనిపోతుంది.",
"20 ఖాళీ గంటలకు చెల్లిస్తుంది.",
"Cluster తో HDFS మాయమవుతుంది."
]
},
"21xj9m8cisr": {
"q": "ఒక data science team custom libraries తో open-source Spark jobs ని clusters manage చేయకుండా, త్వరగా start చేస్తూ నడపాలనుకుంటోంది. ఏమి వాడాలి?",
"o": [
"Pre-initialised capacity తో EMR Serverless",
"ఎక్కువ కాలం నడిచే cluster తో EMR on EC2",
"Lambda",
"Redshift"
],
"e": "EMR Serverless cluster management ని తీసేస్తుంది; pre-initialised workers వేగంగా start అవుతాయి.",
"w": [
"Serverless, త్వరగా start అవుతుంది.",
"Manage చేయాల్సిన cluster.",
"15-నిమిషాల పరిమితి, Spark కోసం కాదు.",
"Warehouse, Spark కాదు."
]
},
"uxg3vmpqus": {
"q": "Step Functions workflow Glue job, తర్వాత Redshift load నడుపుతుంది. Glue job పూర్తి కాకముందే load start అవుతోంది. పరిష్కారం ఏమిటి?",
"o": [
"glue:startJobRun.sync integration వాడటం",
"10 నిమిషాల Wait state జోడించడం",
"Express workflow వాడటం",
"Choice state జోడించడం"
],
"e": ".sync job పూర్తయ్యే వరకు వేచి ఉంటుంది.",
"w": [
"సరైన pattern.",
"Duration గురించి బలహీనమైన అంచనా.",
"Express పొడవైన jobs కి .sync support చేయదు, 5 నిమిషాల పరిమితి ఉంది.",
"వేచి ఉండదు."
]
},
"1m8btudznyk": {
"q": "Source API కొద్దిసేపు అందుబాటులో లేనందువల్ల రాత్రిపూట pipeline అప్పుడప్పుడు fail అవుతుంది. Engineers కి పెరుగుతున్న ఆలస్యాలతో ఆటోమేటిక్ retries, అన్ని retries fail అయితేనే alert కావాలి. ఏ రెండు Step Functions features దీన్ని చేస్తాయి?",
"o": [
"IntervalSeconds, MaxAttempts, BackoffRate తో Retry",
"SNS notification కి route చేసే Catch",
"Map state",
"Express workflow",
"Pass state"
],
"e": "Retry తాత్కాలిక failures ని handle చేస్తుంది; చివరి failure ని Catch handle చేస్తుంది.",
"w": [
"Exponential backoff retries.",
"Retries అయిపోయాక alert ఇస్తుంది.",
"Items మీద iterate చేయడానికి.",
"Semantics ని మారుస్తుంది, error handling కాదు.",
"Data ని పాస్ చేస్తుంది అంతే."
]
},
"aq44vwnxun": {
"q": "Dataset publish చేసే ముందు data steward approval కావాలి, దానికి రోజులు పట్టవచ్చు. Workflow ఎలా వేచి ఉండాలి?",
"o": [
"Token ని steward approval app కి పంపే .waitForTaskToken task తో Standard workflow",
"Wait state తో Express workflow",
"Approval వరకు నిద్రపోయే Lambda",
"Database ని check చేసే cron job"
],
"e": "Token తిరిగి వచ్చే వరకు callback pattern ఆగుతుంది; Standard workflows ఒక సంవత్సరం వరకు వేచి ఉండగలవు.",
"w": [
"మనుషుల approval కోసం design చేయబడింది.",
"Express 5 నిమిషాల తర్వాత ముగుస్తుంది.",
"Lambda 15 నిమిషాల తర్వాత ఆగుతుంది.",
"బలహీనం, infrastructure కావాలి."
]
},
"1p5qe2epgcb": {
"q": "ఒక company S3 లోని 3 million చిన్న JSON files ని Lambda function తో వీలైనంత వేగంగా process చేసి failures ని track చేయాలి. ఏమి వాడాలి?",
"o": [
"S3 prefix మీద Step Functions Distributed Map",
"అన్ని files మీద loop చేసే ఒక Lambda",
"Fixed branches తో Parallel state",
"SQS FIFO queue"
],
"e": "Distributed Map 10,000 వరకు parallel children కి fan out చేసి failures ని report చేస్తుంది.",
"w": [
"Tracking తో భారీ parallelism.",
"15-నిమిషాల పరిమితి.",
"Fixed సంఖ్యలో branches.",
"Ordering throughput ని పరిమితం చేస్తుంది."
]
},
"yk7z6p0u27": {
"q": "ఒక team ఇప్పటికే సంక్లిష్ట cross-DAG dependencies తో 150 Airflow DAGs maintain చేస్తోంది. AWS మీద managed service కావాలి. ఏది ఎంచుకోవాలి?",
"e": "MWAA Airflow నడుపుతుంది, వారి DAGs ని ఉంచుతుంది.",
"w": [
"Managed Airflow.",
"Glue resources కి మాత్రమే, మళ్ళీ రాయాలి.",
"Targets ని start చేస్తుంది; DAGs ని orchestrate చేయదు.",
"Batch jobs నడుపుతుంది, Airflow కాదు."
]
},
"5ripadw9af": {
"q": "Order events ని మూడు స్వతంత్ర services ప్రతిదీ తమ వేగంలో, producer కి వాటి గురించి తెలియకుండా consume చేయాలి. ఏ design సరిపోతుంది?",
"o": [
"మూడు SQS queues కి SNS topic fan-out",
"Producer ప్రతి service API ని call చేయడం",
"అన్ని services పంచుకునే ఒక SQS queue",
"మూడు Kinesis shards"
],
"e": "ప్రతి consumer queues తో SNS fan-out పూర్తిగా decouple చేస్తుంది.",
"w": [
"ప్రతి consumer కి decoupled, durable.",
"గట్టిగా coupled.",
"ప్రతి message ఒక service కి మాత్రమే వెళ్తుంది.",
"Shards consumers కి map కావు."
]
},
"19pfiv1nlyv": {
"q": "SQS queue యొక్క Lambda consumer కొన్ని messages మీద అప్పుడప్పుడు fail అవుతుంది, అవి శాశ్వతంగా retry అవుతూ డబ్బు వృథా చేస్తున్నాయి. ఏమి configure చేయాలి?",
"o": [
"Source queue మీద maxReceiveCount తో dead-letter queue",
"పొడవైన retention period",
"Delay queue",
"FIFO queue"
],
"e": "maxReceiveCount సార్లు receive అయ్యాక messages DLQ కి వెళ్తాయి.",
"w": [
"అంతులేని retries ఆపుతుంది.",
"వాటిని ఎక్కువ కాలం ఉంచుతుంది.",
"కొత్త messages ని మాత్రమే ఆలస్యం చేస్తుంది.",
"Retries ఆపదు."
]
},
"3gx3ru3keg": {
"q": "Standard SQS queue లోని messages 4 నిమిషాలు పట్టే Lambda function ద్వారా అప్పుడప్పుడు రెండుసార్లు process అవుతున్నాయి. Function timeout 5 నిమిషాలు, queue visibility timeout 3 నిమిషాలు. ఏమి మార్చాలి?",
"o": [
"Visibility timeout ని function timeout కి కనీసం 6× (30 నిమిషాలు) గా set చేయడం",
"Function timeout ని 1 నిమిషానికి తగ్గించడం",
"Long polling on చేయడం",
"Delay queue వాడటం"
],
"e": "Function timeout కి కనీసం ఆరు రెట్లు visibility timeout ని AWS సూచిస్తుంది.",
"w": [
"Processing, retries జరుగుతున్నప్పుడు messages దాగి ఉంటాయి.",
"Failures కి కారణమవుతుంది.",
"ఖాళీ receives తగ్గిస్తుంది, duplicates కాదు.",
"మొదటి delivery ని మాత్రమే ఆలస్యం చేస్తుంది."
]
},
"13mq7iuued3": {
"q": "Data platform team అవే Glue jobs, buckets, IAM roles ని dev, test, prod accounts లోకి deploy చేయాలి, apply చేసే ముందు ప్రతి మార్పును review చేయాలి. ఏది ఉత్తమం?",
"o": [
"Git లో CloudFormation (లేదా CDK) templates, change sets, approval step తో CodePipeline ద్వారా deploy",
"ప్రతి account లో resources ని చేతితో మళ్ళీ create చేయడం",
"Console export feature తో resources copy చేయడం",
"AWS Config rules వాడటం"
],
"e": "IaC తో పాటు CI/CD పునరావృతమయ్యే, review చేసిన deployments ఇస్తుంది.",
"w": [
"పునరావృతం, review చేయదగినది.",
"తప్పులు జరిగే అవకాశం.",
"అలాంటి end-to-end feature లేదు.",
"Config compliance check చేస్తుంది, deploy చేయదు."
]
},
"1snldlmmow7": {
"q": "Private subnet లోని Lambda function Glue API ని call చేసి Secrets Manager చదవాలి. NAT gateway లేదు, traffic private గా ఉండాలి. ఏమి జోడించాలి?",
"o": [
"Glue, Secrets Manager కోసం interface VPC endpoints",
"Internet gateway route",
"Function మీద public IP",
"పెద్ద memory size"
],
"e": "Interface endpoints (PrivateLink) AWS APIs కి private access ఇస్తాయి.",
"w": [
"NAT లేకుండా private access.",
"VPC లోని Lambda functions కి public IPs రావు, అది అవసరాన్ని ఉల్లంఘిస్తుంది.",
"Lambda కి సాధ్యం కాదు.",
"సంబంధం లేదు."
]
},
"b429oqky41": {
"q": "ఒక job workflow లోపల భారీ libraries ఉన్న Python script తో సుమారు 50 నిమిషాలు నడవాలి, కానీ Spark అవసరం లేదు. ఏ option ఉత్తమంగా సరిపోతుంది?",
"o": [
"Step Functions start చేసే Glue Python shell job లేదా ECS Fargate task",
"Lambda function",
"Express workflow",
"Athena"
],
"e": "రెండూ manage చేయడానికి servers లేకుండా 15 నిమిషాల కంటే ఎక్కువ నడుస్తాయి.",
"w": [
"Time limit సమస్య లేదు, servers లేవు.",
"15-నిమిషాల పరిమితి.",
"5-నిమిషాల పరిమితి.",
"SQL engine, Python కాదు."
]
},
"1znc983ccnq": {
"q": "ఎక్కువ volume IoT events కి ప్రతి event కి చిన్న workflow (validate, enrich, store) కావాలి, ఒక్కొక్కటి సుమారు 2 seconds, second కి 50,000 events, వీలైనంత చౌకగా. ఏ workflow రకం సరిపోతుంది?",
"o": [
"Step Functions Express workflows",
"Standard workflows",
"ప్రతి event కి MWAA DAG",
"Glue workflows"
],
"e": "Express ఎక్కువ volume, చిన్న executions కోసం నిర్మించబడింది, ప్రతి execution, duration ద్వారా ధర.",
"w": [
"ఎక్కువ volume, చిన్నది, చౌక.",
"ప్రతి state transition కి ధర, తక్కువ start rates: ఈ scale లో ఖరీదు.",
"Airflow ప్రతి event పని కోసం కాదు.",
"Glue-మాత్రమే, batch-oriented."
]
}
}
