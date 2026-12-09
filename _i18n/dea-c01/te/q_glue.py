# Telugu quiz text for section glue
Q = {
"12odfcdlw7x": {
"q": "S3 table కోసం Glue Data Catalog ఏమి store చేస్తుంది?",
"o": [
"Database లో data యొక్క పూర్తి copy",
"Metadata: columns, types, S3 location, format, partitions",
"File పేర్లు మాత్రమే",
"Query results"
],
"e": "Catalog metadata మాత్రమే store చేస్తుంది; data S3 లోనే ఉంటుంది."
},
"2j5utkd1ch": {
"q": "ఒక table date, hour ద్వారా partition చేయబడింది, ప్రతి గంట కొత్త hour folder దిగుతుంది. Athena users crawlers లేకుండా కొత్త data ని వెంటనే చూడాలి. ఏమి వాడాలి?",
"o": [
"ప్రతి నిమిషం MSCK REPAIR TABLE నడపడం",
"Partition projection",
"పెద్ద crawler",
"Data ని CSV గా మార్చడం"
],
"e": "Partition projection configure చేసిన rules నుంచి partitions లెక్కిస్తుంది, కాబట్టి registration అవసరం లేదు."
},
"14a0t2r9vuj": {
"q": "Millions objects ఉన్న bucket ని crawl చేయడానికి ప్రతి రాత్రి గంటలు పడుతుంది. Recrawls ని ఎలా వేగం చేయవచ్చు?",
"o": [
"కొత్త folders మాత్రమే crawl చేయడం, లేదా S3 event-based crawling వాడటం",
"పాత data delete చేయడం",
"పెద్ద worker type వాడటం",
"Files ని JSON కి మార్చడం"
],
"e": "Incremental, event-based crawls మొత్తం bucket ని మళ్ళీ చదవడాన్ని నివారిస్తాయి."
},
"1m68tw5csjf": {
"q": "Streaming producers Avro records కి fields జోడిస్తారు. Consumers పాడవకూడదు. ఏ feature దీన్ని అమలు చేస్తుంది?",
"o": [
"Compatibility mode తో Glue Schema Registry",
"Crawler schedule",
"Partition indexes",
"Job bookmarks"
],
"e": "Schema Registry schemas ని version చేసి ఎంచుకున్న compatibility mode ని ఉల్లంఘించే మార్పులను తిరస్కరిస్తుంది."
},
"1mxdrh8hrvw": {
"q": "ఒక రాత్రిపూట Glue job ప్రతి run లో source folder లోని ప్రతి file ని మళ్ళీ చదువుతుంది. చివరి విజయవంతమైన run తర్వాత జోడించిన files ని మాత్రమే ఏ feature process చేస్తుంది?",
"e": "Bookmarks ఏ data process అయిందో store చేసి తర్వాతిసారి skip చేస్తాయి."
},
"1nrxewdduv": {
"q": "10 G.2X workers 30 నిమిషాలు నడిచే job ఎన్ని DPU-hours వాడుతుంది?",
"e": "10 workers × 2 DPUs × 0.5 గంటలు = 10 DPU-hours."
},
"1ztxl82l0un": {
"q": "ఒక test job start అవ్వడానికి కొంత సేపు వేచి ఉండగలదు, వీలైనంత చౌకగా ఉండాలి. ఏమి వాడాలి?",
"o": [
"Flex execution",
"ఎక్కువ workers",
"G.8X workers",
"2 TB transformation కి Python shell job"
],
"e": "Flex ఖాళీ capacity మీద తక్కువ ధరకు నడుస్తుంది, start సమయాలు ఎక్కువ కావచ్చు."
},
"inr324x4v3": {
"q": "ఒక JSON field కొన్ని records లో number గా, ఇతరాల్లో string గా వస్తుంది. ఏ Glue transform దీన్ని సరిచేస్తుంది?",
"e": "ResolveChoice అస్పష్ట types ఉన్న columns ని cast చేయడం లేదా విభజించడం ద్వారా పరిష్కరిస్తుంది."
},
"1ud8pcydn1m": {
"q": "Bookmarks enable చేశారు, కానీ job ఇంకా అన్ని files ని reprocess చేస్తోంది. అత్యంత సంభావ్య కారణం ఏమిటి?",
"o": [
"Script ఎప్పుడూ job.commit() call చేయదు లేదా transformation_ctx values లేవు",
"Workers చాలా చిన్నవి",
"Output Parquet",
"Job VPC లో నడుస్తుంది"
],
"e": "transformation_ctx, job.commit() లేకుండా bookmark state ఎప్పుడూ save కాదు."
},
"1fmlkqf225p": {
"q": "order_id ఎప్పుడూ రెండుసార్లు కనిపించకుండా ఏ DQDL rule check చేస్తుంది?",
"e": "ఏ value అయినా పునరావృతమైతే IsUnique fail అవుతుంది."
},
"1ssytyxeig1": {
"q": "చెడ్డ rows ఎప్పుడూ curated table ని చేరకూడదు, కానీ మంచి rows ప్రవహిస్తూనే ఉండాలి. Check ఎక్కడ నడవాలి?",
"o": [
"Evaluate Data Quality తో Glue ETL job లోపల, fail అయ్యే rows ని quarantine location కి route చేస్తూ",
"నెలవారీ report లో",
"BI tool లో",
"ఎక్కడా కాదు; dashboards లో data సరిచేయడం"
],
"e": "Job లోపల check చేయడం రాసే ముందు pass, fail అయ్యే rows ని విభజించనిస్తుంది."
},
"8p6x2hf2rh": {
"q": "Analysts code రాయకుండా dataset ని profile చేసి email addresses ని mask చేయాలి. ఏ service సరిపోతుంది?",
"e": "DataBrew visual profiling, PII masking transforms అందిస్తుంది."
},
"ik0w5dkp2i": {
"q": "Data quality run fail అయినప్పుడు team కి alert కావాలి. అత్యంత సులభమైన మార్గం ఏమిటి?",
"o": [
"Data quality results ని EventBridge కి, rule → SNS topic",
"ప్రతి గంట console ని poll చేయడం",
"EC2 మీద cron job రాయడం",
"CloudTrail check చేయడం"
],
"e": "Glue Data Quality results ని EventBridge కి publish చేస్తుంది, అది SNS కి తెలియజేయగలదు."
},
"j3sh3gb14f": {
"q": "Athena on-demand pricing ఎలా పని చేస్తుంది?",
"o": [
"Scan చేసిన ప్రతి TB data కి, ప్రతి query కి 10 MB minimum తో",
"Service enable అయిన ప్రతి గంటకు",
"నెలకు ప్రతి user కి",
"Create చేసిన ప్రతి table కి"
],
"e": "On-demand Athena scan చేసిన data ద్వారా charge చేస్తుంది; DDL ఉచితం."
},
"o0yb40mz9z": {
"q": "ఒక team యొక్క అజాగ్రత్త queries చాలా terabytes scan చేస్తున్నాయి. ఒక query ఎంత scan చేయవచ్చో ఎలా పరిమితం చేయవచ్చు?",
"o": [
"ప్రతి query data usage limit తో workgroup",
"S3 lifecycle rule",
"పెద్ద Glue crawler",
"IAM group"
],
"e": "Workgroup data usage controls ప్రతి query limit దాటిన queries ని cancel చేస్తాయి."
},
"917h4erdyr": {
"q": "250 date partitions రాస్తున్నప్పుడు CTAS statement fail అవుతోంది. ఎందుకు?",
"o": [
"ఒక CTAS లేదా INSERT INTO గరిష్టంగా 100 partitions రాయగలదు",
"Athena Parquet రాయలేదు",
"CTAS కి ముందు crawler కావాలి",
"Partitions numbers అయి ఉండాలి"
],
"e": "పనిని 100 partitions వరకు batches గా విభజించండి."
},
"1yb8aj9w6dh": {
"q": "Users Athena లో SQL వాడి data lake table లో వ్యక్తిగత rows update, delete చేయాలి. ఏమి కావాలి?",
"o": [
"Table ని Apache Iceberg గా store చేయడం",
"CSV files వాడటం",
"ఎక్కువ partitions జోడించడం",
"View వాడటం"
],
"e": "Athena UPDATE, DELETE, MERGE ని Iceberg tables మీద మాత్రమే support చేస్తుంది."
},
"2p7impqsh5": {
"q": "కొత్త partitions S3 కి రాయబడ్డాయి కానీ వాటి కోసం Athena query ఏ rows ఇవ్వడం లేదు. సంభావ్య పరిష్కారం ఏమిటి?",
"o": [
"Partitions ని register చేయడం (MSCK REPAIR TABLE, ALTER TABLE ADD PARTITION, లేదా projection)",
"Athena ని restart చేయడం",
"Files ని CSV గా మార్చడం",
"S3 versioning enable చేయడం"
],
"e": "Projection వాడకపోతే Athena catalog కి తెలిసిన partitions ని మాత్రమే చదువుతుంది."
},
"1xiqdm8g262": {
"q": "ఒక రాత్రిపూట Glue job తన చివరి విజయవంతమైన run తర్వాత వచ్చిన S3 files ని మాత్రమే చదవాలి. ఏమి configure చేయాలి?",
"o": [
"Sources మీద transformation_ctx, చివర job.commit() తో job bookmarks",
"Job కి ముందు నడిచే crawler",
"Auto scaling",
"పెద్ద worker type"
],
"e": "Bookmarks process అయిన files ని track చేస్తాయి, విజయవంతమైన commit తర్వాత మాత్రమే ముందుకు కదులుతాయి.",
"w": [
"Bookmarks సరిగ్గా దీని కోసమే.",
"Crawler catalog ని update చేస్తుంది; job పాత files మళ్ళీ చదవడాన్ని ఆపదు.",
"Auto scaling worker సంఖ్యను మారుస్తుంది, ఏ files చదువుతారో కాదు.",
"ఎక్కువ memory ఏ files చదువుతారో మార్చదు."
]
},
"96fnteec9c": {
"q": "నెలవారీ reports build చేసే Glue jobs ఆలస్యంగా start కావచ్చు, వీలైనంత తక్కువ ఖర్చు కావాలి. ఏ option ఎక్కువగా సహాయపడుతుంది?",
"o": [
"వాటిని Flex execution class తో నడపడం",
"G.8X workers వాడటం",
"Job bookmarks disable చేయడం",
"Spark logic కి Python shell job వాడటం"
],
"e": "Flex ఖాళీ capacity ని తక్కువ ధరకు వాడుతుంది; start సమయాలు ఎక్కువ కావచ్చు, ఇక్కడ పర్వాలేదు.",
"w": [
"చౌక, ఆలస్యం ముఖ్యం కాదు.",
"పెద్ద workers కి గంటకు ఎక్కువ ఖర్చు.",
"Bookmarks ధరని నేరుగా ప్రభావితం చేయవు, reprocessing కి కారణమవుతాయి.",
"Python shell ఒక చిన్న machine మీద నడుస్తుంది, Spark-scale పనిని handle చేయలేదు."
]
},
"1kzf91mg5b3": {
"q": "200,000 చిన్న JSON files చదివే Glue job ఎక్కువ సమయం చిన్న tasks schedule చేయడంలో గడుపుతుంది. ఉత్తమ త్వరిత పరిష్కారం ఏమిటి?",
"o": [
"చదివేటప్పుడు సరైన groupSize తో groupFiles enable చేయడం",
"ఎక్కువ workers జోడించడం",
"G.025X workers కి మారడం",
"Job bookmarks on చేయడం"
],
"e": "Grouping చాలా small files ని పెద్ద read units గా కలిపి task overhead తగ్గిస్తుంది. దీర్ఘకాలంలో files ని compact చేయండి.",
"w": [
"Small files ని పెద్ద tasks గా group చేస్తుంది.",
"ఎక్కువ workers ప్రతి file overhead ని తీసేయవు.",
"చిన్న workers దాన్ని నెమ్మది చేస్తాయి.",
"Bookmarks files ఎలా group అవుతాయో మార్చవు."
]
},
"iw5v8riye3": {
"q": "Nested JSON order records లో line items array ఉంది. Analysts కి Redshift లో flat tables కావాలి. ఏ Glue transform దీన్ని చేస్తుంది?",
"e": "Relationalize nested structures ని root table, arrays కోసం child tables గా flatten చేస్తుంది.",
"w": [
"Nesting, arrays ని flatten చేస్తుంది.",
"మిశ్రమ data types సరిచేస్తుంది, nesting కాదు.",
"ఖాళీ fields మాత్రమే తీసేస్తుంది.",
"పేర్లు మార్చి cast చేస్తుంది, కానీ arrays ని child tables గా flatten చేయదు."
]
},
"by7pfluo26": {
"q": "Athena users year, month, day, hour ద్వారా partition చేసిన events table ని query చేస్తారు. కొత్త hours నిరంతరం వస్తాయి, queries ఏ registration step లేకుండా వాటిని చూడాలి. ఏమి వాడాలి?",
"o": [
"Table మీద partition projection",
"గంటకు crawler",
"ప్రతి query ముందు MSCK REPAIR TABLE",
"అన్నిటినీ ఒకే folder లో store చేయడం"
],
"e": "Projection configure చేసిన ranges నుంచి partition locations లెక్కిస్తుంది, కాబట్టి ఏదీ register చేయనక్కర్లేదు.",
"w": [
"Registration లేదు, చాలా partitions కి వేగవంతమైన planning.",
"పని చేస్తుంది కానీ ఆలస్యం, ఖర్చు జోడిస్తుంది, అది నడిచేవరకు data కనిపించదు.",
"నెమ్మది, ప్రతి query కి ఒక step జోడిస్తుంది.",
"Partition pruning ని పూర్తిగా తీసేస్తుంది."
]
},
"1e4izcnvdj0": {
"q": "ఒక table కి 80,000 partitions ఉన్నాయి, రెండు partition columns మీద filter చేసే Spark jobs partitions list చేయడంలోనే నిమిషాలు గడుపుతాయి. ఏది సహాయపడుతుంది?",
"o": [
"Data Catalog లో ఆ columns మీద partition index create చేయడం",
"సగం partitions delete చేయడం",
"Data ని CSV గా మార్చడం",
"Crawler ని ఎక్కువసార్లు నడపడం"
],
"e": "Partition indexes catalog నుంచి match అయ్యే partitions ని మాత్రమే engines తీసుకురానిస్తాయి.",
"w": [
"Filter చేసిన queries కి partition lookups వేగం చేస్తుంది.",
"Data ని నాశనం చేస్తుంది.",
"Format partition listing ని ప్రభావితం చేయదు, CSV scan చేయడం నెమ్మది.",
"Crawling lookups ని వేగం చేయదు."
]
},
"1dgz21ihohm": {
"q": "s3://lake/sales/ మీద crawler ఒక partitioned table బదులు డజన్ల చిన్న tables create చేసింది. అత్యంత సంభావ్య కారణం ఏమిటి?",
"o": [
"Files లేదా folders కి అస్థిర schemas లేదా layouts ఉన్నాయి",
"Crawler role కి permissions లేవు",
"Bucket versioned కాదు",
"Data Parquet లో ఉంది"
],
"e": "Schemas చాలా భిన్నంగా ఉన్నప్పుడు crawlers వేరే tables create చేస్తాయి. Layout సరిచేయండి లేదా compatible schemas కలిపే option set చేయండి.",
"w": [
"అస్థిర schemas tables ని విభజిస్తాయి.",
"Permissions లేకపోతే failures వస్తాయి, అదనపు tables కాదు.",
"Versioning crawling ని ప్రభావితం చేయదు.",
"Crawling కి Parquet ఆదర్శం."
]
},
"1xgu9lr38xx": {
"q": "5% కంటే ఎక్కువ emails missing అయితే రోజువారీ batch ని curated zone నుంచి block చేయాలి. దీన్ని ఎక్కడ అమలు చేయాలి?",
"o": [
"Completeness rule తో Glue job లో Evaluate Data Quality step, job ని fail లేదా quarantine చేస్తూ",
"నెలవారీ analyst review",
"QuickSight filter",
"S3 lifecycle rule"
],
"e": "Pipeline లోనే check చేయడం curated zone కి రాయకముందే చెడ్డ data ని ఆపుతుంది.",
"w": [
"రాసే సమయంలో rule అమలు చేస్తుంది.",
"చాలా ఆలస్యం.",
"ఒక dashboard లో మాత్రమే సమస్యను దాచుతుంది.",
"Lifecycle rules వయస్సు ద్వారా objects ని తరలిస్తాయి లేదా delete చేస్తాయి."
]
},
"2rh3aa827d": {
"q": "రోజువారీ feed row counts weekday ని బట్టి సహజంగా మారతాయి, కాబట్టి fixed threshold తప్పుడు alarms ఇస్తుంది. నిజమైన తగ్గుదలలను ఎలా గుర్తించవచ్చు?",
"o": [
"Glue Data Quality anomaly detection",
"ఒకే fixed number తో RowCount rule",
"సోమవారాల్లో checks disable చేయడం",
"CloudTrail data events"
],
"e": "Anomaly detection fixed thresholds వాడకుండా కాలక్రమంలో సాధారణ patterns నేర్చుకుంటుంది.",
"w": [
"వారపు pattern ని నేర్చుకుంటుంది.",
"ఒకే fixed number తప్పుడు alarms కి కారణం.",
"నిజమైన సమస్యలను దాచుతుంది.",
"CloudTrail API calls ని log చేస్తుంది, data volumes ని కాదు."
]
},
"lvqyyspbjw": {
"q": "Business analysts code లేకుండా dataset శుభ్రం చేసి customer phone numbers ని hash చేయాలి. ఏ service సరిపోతుంది?",
"e": "DataBrew PII hashing, masking తో సహా visual recipes అందిస్తుంది.",
"w": [
"No-code, PII transforms తో.",
"Code, cluster జ్ఞానం కావాలి.",
"Python code కావాలి.",
"Code లేదా SQL తో stream processing."
]
},
"2bzgsvf6a3v": {
"q": "Analysts Athena queries నెమ్మది, ఖరీదు. Data gzipped CSV, ఒక folder, queries event_date మీద filter చేస్తాయి. ఏ రెండు మార్పులు ఎక్కువగా సహాయపడతాయి?",
"o": [
"Data ని Parquet గా మళ్ళీ రాయడానికి CTAS వాడటం",
"కొత్త table ని event_date ద్వారా partition చేయడం",
"Workgroup ప్రతి query limit పెంచడం",
"CSV table మీద view create చేయడం",
"S3 Transfer Acceleration on చేయడం"
],
"e": "Columnar format తో పాటు partition pruning scan చేసే data ని భారీగా తగ్గిస్తుంది.",
"w": [
"Columnar, compressed, splittable.",
"Athena ఇతర తేదీలు skip చేసేలా చేస్తుంది.",
"పరిమితి పెంచుతుంది కానీ scanning తగ్గించదు.",
"View అదే CSV మీద అదే query నడుపుతుంది.",
"S3 కి uploads వేగం చేస్తుంది, queries కాదు."
]
},
"1apkicg2zoz": {
"q": "Finance team ఒక్కొక్కటి 50 GB కంటే ఎక్కువ scan చేసే Athena queries నడపకూడదు, వారి results KMS key తో encrypt కావాలి. ఏమి set up చేయాలి?",
"o": [
"ప్రతి query data limit, SSE-KMS result encryption తో, IAM తో finance కి పరిమితం చేసిన ప్రత్యేక workgroup",
"ప్రతి analyst కి వేరే AWS account",
"S3 bucket policy మాత్రమే",
"Glue crawler schedule"
],
"e": "Workgroups data usage controls, result encryption settings రెండూ ఉంచుతాయి.",
"w": [
"రెండు అవసరాలు ఒకే చోట.",
"భారీ overhead, ఇంకా scan limit లేదు.",
"Query scans ని పరిమితం చేయదు.",
"సంబంధం లేదు."
]
},
"kd2t6pvrn6": {
"q": "రెండు సంవత్సరాల రోజువారీ data ని Parquet గా మార్చే Athena CTAS చాలా partitions తో fail అవుతోంది. ఏమి చేయాలి?",
"o": [
"మొదటి 100 రోజులకు table create చేసి, తర్వాత 100 partitions గరిష్ట batches లో INSERT INTO",
"CSV output వాడటం",
"Partitioning ని శాశ్వతంగా తీసేయడం",
"Query timeout పెంచడం"
],
"e": "CTAS, INSERT INTO ప్రతి query కి 100 partitions వరకు రాస్తాయి.",
"w": [
"పరిమితిలోనే పని చేస్తుంది.",
"Format partition limit ని మార్చదు.",
"Partitioning లాభాన్ని పోగొడుతుంది.",
"Timeout partition limit ని ఎత్తదు."
]
},
"nahn3j9l5a": {
"q": "Athena query చేసే lake table నుంచి ఒక user యొక్క అన్ని records ని delete చేయమని ఒక customer అడుగుతున్నారు (GDPR request). Table సాధారణ Parquet. ఉత్తమ దీర్ఘకాల design ఏమిటి?",
"o": [
"Athena DELETE నడపగలిగేలా table ని Iceberg గా store చేయడం",
"Parquet table మీద DELETE నడపడం",
"మొత్తం bucket ని lifecycle-expire చేయడం",
"View తో user ని దాచడం"
],
"e": "Iceberg row-level DELETE support చేస్తుంది; సాధారణ Hive-style tables చేయవు.",
"w": [
"ACID guarantees తో row-level deletes.",
"సాధారణ Parquet tables నుంచి Athena rows delete చేయలేదు.",
"అందరి data delete చేస్తుంది.",
"Data ఇంకా ఉంటుంది."
]
},
"20q5u887h4l": {
"q": "S3 order data ని DynamoDB లోని ప్రస్తుత stock levels తో join చేసే ఒకే SQL query analysts కి కావాలి. Athena కి దీన్ని ఏది సాధ్యం చేస్తుంది?",
"o": [
"DynamoDB data source connector వాడే Athena federated query",
"ప్రతి నిమిషం DynamoDB ని CSV కి export చేయడం",
"DynamoDB మీద crawler, తర్వాత Excel లో join",
"Amazon Kinesis"
],
"e": "Lambda-based connectors Athena ఒకే statement లో S3 తో పాటు ఇతర sources ని query చేయనిస్తాయి.",
"w": [
"SQL లో live join.",
"భారీ, ఎప్పుడూ పాతది.",
"Manual, SQL కాదు.",
"Streaming service, query engine కాదు."
]
}
}
