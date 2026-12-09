# Telugu quiz text for section stream
Q = {
"7n2jfdqhfz": {
"q": "ఒక record ఏ shard కి వెళ్తుందో ఏది నిర్ణయిస్తుంది?",
"o": [
"దాని partition key యొక్క hash",
"అది వచ్చిన సమయం",
"దాన్ని చదివే consumer",
"Record size"
],
"e": "Shard ఎంచుకోవడానికి Kinesis partition key ని hash చేస్తుంది."
},
"6fds235zpb": {
"q": "చాలా shards ఖాళీగా ఉండగా producers కి ProvisionedThroughputExceededException వస్తోంది. సంభావ్య కారణం ఏమిటి?",
"o": [
"సరిగా పంచబడని partition key వల్ల hot shard",
"Retention చాలా పొడవు",
"Encryption enable అయి ఉంది",
"Enhanced fan-out వాడే చాలా consumers"
],
"e": "అసమాన keys ఎక్కువ traffic ని ఒక shard కి పంపుతాయి."
},
"x9sahg6fsz": {
"q": "ఐదు applications ప్రతిదీ తక్కువ latency తో పూర్తి stream చదవాలి. ఏమి వాడాలి?",
"o": [
"Enhanced fan-out",
"Data copy చేసే ఒక shared consumer",
"తక్కువ retention",
"Firehose"
],
"e": "Enhanced fan-out ప్రతి consumer కి ప్రతి shard కి సొంత 2 MB/s ఇస్తుంది."
},
"hx22pabni2": {
"q": "Kinesis లో ordering గురించి ఏ statement సరైనది?",
"o": [
"Records shard లోపల క్రమంలో ఉంటాయి, కాబట్టి ఒకే partition key ఉన్న records క్రమంలో ఉంటాయి",
"Stream లోని అన్ని records global గా క్రమంలో ఉంటాయి",
"అసలు ordering లేదు",
"On-demand mode తో మాత్రమే ordering guarantee"
],
"e": "క్రమం ప్రతి shard కి."
},
"mdmzg10ffm": {
"q": "Streaming JSON ని Parquet గా S3 లోకి load చేయడానికి ఏ service కి అతి తక్కువ management కావాలి?",
"o": [
"Record format conversion తో Amazon Data Firehose",
"EC2 మీద custom consumer తో Kinesis Data Streams",
"Amazon SQS",
"AWS DataSync"
],
"e": "Firehose Glue table schema వాడి JSON ని Parquet గా మార్చి servers లేకుండా S3 కి deliver చేస్తుంది."
},
"1cdzhci0svr": {
"q": "Firehose Redshift కి data ఎలా deliver చేస్తుంది?",
"o": [
"S3 కి రాసి, తర్వాత COPY command ఇస్తుంది",
"Rows ని ఒక్కొక్కటిగా insert చేస్తుంది",
"Redshift Spectrum ద్వారా",
"చేయలేదు"
],
"e": "Firehose data ని S3 లో stage చేసి COPY తో load చేస్తుంది."
},
"n22g9qc0qq": {
"q": "చాలా చిన్న files వల్ల Firehose output మీద Athena queries నెమ్మదిగా ఉన్నాయి. ఏమి మార్చాలి?",
"o": [
"Buffer size, interval పెంచడం",
"Kinesis Data Streams కి మారడం",
"Compression off చేయడం",
"చిన్న buffer వాడటం"
],
"e": "పెద్ద buffers తక్కువ, పెద్ద files ఇస్తాయి."
},
"1f3by6o1z8z": {
"q": "Bug సరిచేశాక ఒక team చివరి 3 రోజుల events ని reprocess చేయాలి. ఏ service దీన్ని అందించగలదు?",
"o": [
"కనీసం 3 రోజుల retention తో Kinesis Data Streams",
"Firehose మాత్రమే",
"SNS",
"Archive లేని EventBridge rules"
],
"e": "KDS retention period వరకు data ఉంచి consumers ని replay చేయనిస్తుంది; Firehose చేయదు."
},
"1cc9zlrjggj": {
"q": "ఒక company on-premises లో Kafka నడుపుతుంది, కనీస code మార్పులతో AWS కి తరలాలనుకుంటోంది. ఏ service సరిపోతుంది?",
"e": "MSK managed Apache Kafka, కాబట్టి ఉన్న producers, consumers పని చేస్తూనే ఉంటాయి."
},
"17hiwkwgg4h": {
"q": "“ప్రతి వేరు 5-నిమిషాల కాలంలో orders సంఖ్య” కి ఏ window రకం సరిపోతుంది?",
"e": "Tumbling windows fixed, overlap కావు."
},
"2c1efpn116o": {
"q": "Servers manage చేయకుండా Kinesis stream మీద state తో real-time aggregations ఏ service లెక్కిస్తుంది?",
"e": "Managed Flink stateful stream processing applications నడుపుతుంది."
},
"unvywqnac5": {
"q": "Failure తర్వాత ఆగిన చోటి నుంచే Flink application ని కొనసాగించేది ఏది?",
"o": [
"దాని state యొక్క checkpoints, snapshots",
"పెద్ద KPUs",
"Enhanced fan-out",
"తక్కువ retention"
],
"e": "App restore చేసి కొనసాగేలా checkpoints state ని store చేస్తాయి."
},
"krsqleaxrk": {
"q": "ఒక company కనీస downtime తో Oracle database ని Aurora PostgreSQL కి migrate చేయాలి. ఏమి వాడాలి?",
"o": [
"DMS Schema Conversion, తర్వాత DMS full load + CDC",
"DataSync",
"AppFlow",
"Transfer Family"
],
"e": "వేర్వేరు engines కి schema conversion కావాలి; full load + CDC cut-over వరకు target ని sync లో ఉంచుతుంది."
},
"jh6d26w532": {
"q": "On-premises NFS share నుంచి S3 కి schedule ప్రకారం, data ని verify చేస్తూ files ని ఏ service copy చేస్తుంది?",
"e": "DataSync NFS/SMB/HDFS నుంచి AWS storage కి file transfers కోసం నిర్మించబడింది."
},
"stf3whb94m": {
"q": "బయటి partners SFTP ద్వారా మాత్రమే files పంపగలరు. Manage చేయడానికి servers లేకుండా files S3 లో ఎలా దిగవచ్చు?",
"o": [
"S3 ఆధారిత AWS Transfer Family SFTP server",
"SFTP daemon నడిపే EC2 instance",
"DataSync",
"Kinesis Data Streams"
],
"e": "Transfer Family files ని S3 లో store చేసే managed SFTP endpoints అందిస్తుంది."
},
"4oh9l6f0gb": {
"q": "Marketing కి code రాయకుండా రోజువారీ Salesforce data S3 లో కావాలి. ఏ service సరిపోతుంది?",
"e": "AppFlow SaaS applications కోసం no-code integration service."
},
"6n0rpqhvvq": {
"q": "Bucket లో raw/ కింద CSV file దిగిన వెంటనే polling లేకుండా pipeline start కావాలి. ఉత్తమ design ఏమిటి?",
"o": [
"Processing ని start చేసే S3 event notification (నేరుగా లేదా EventBridge ద్వారా)",
"ప్రతి నిమిషం bucket ని list చేసే EC2 మీద cron job",
"రోజువారీ Glue crawler",
"CloudTrail Lake queries"
],
"e": "Event notifications polling లేకుండా వెంటనే స్పందిస్తాయి."
},
"u4kgjy9hvk": {
"q": "ఒక నిర్దిష్ట time zone లో ప్రతి రోజు 2 AM కి Glue workflow నడపడానికి సూచించిన మార్గం ఏమిటి?",
"e": "EventBridge Scheduler చాలా targets మీద time zones తో cron schedules నడుపుతుంది."
},
"6yon9qgxev": {
"q": "S3 event notifications deliver అవుతాయి…",
"o": [
"At least once, సాధారణంగా seconds లో, ఎప్పుడూ క్రమంలో కాదు",
"Exactly once, క్రమంలో",
"రోజుకు ఒకసారి మాత్రమే",
"Lambda కి మాత్రమే"
],
"e": "Consumers ని idempotent గా design చేయండి."
},
"154ghsgv5hf": {
"q": "గత వారం events ని సరిచేసిన consumer కి మళ్ళీ ఎలా పంపవచ్చు?",
"e": "Archives events ని store చేస్తాయి కాబట్టి తర్వాత replay చేయవచ్చు."
},
"2ai4la8lkx7": {
"q": "IoT devices 5 KB readings పంపుతాయి. మూడు teams ఒకే data ని real time లో process చేయాలి, ప్రతిదానికి పూర్తి read throughput కావాలి, data 7 రోజులు replay చేయగలిగేలా ఉండాలి. ఏమి వాడాలి?",
"o": [
"7-రోజుల retention, enhanced fan-out consumers తో Kinesis Data Streams",
"S3 కి Amazon Data Firehose",
"Amazon SQS standard queue",
"Amazon SNS topic"
],
"e": "KDS replay కోసం data store చేస్తుంది, enhanced fan-out ప్రతి consumer కి సొంత throughput ఇస్తుంది.",
"w": [
"Replay, చాలా consumers, ప్రతిదానికి పూర్తి throughput.",
"Replay లేదు, ప్రతి stream కి ఒక destination.",
"Message consume అయి delete అవుతుంది; fan-out replay లేదు.",
"Push మాత్రమే, storage లేదా replay లేదు."
]
},
"24p1xqp6xi0": {
"q": "Clickstream JSON అతి తక్కువ operational effort తో event date ద్వారా partition చేసి Parquet గా S3 లో దిగాలి. ఏమి build చేయాలి?",
"o": [
"Record format conversion (Glue table schema), dynamic partitioning తో Firehose",
"Parquet రాసే EC2 మీద custom consumer తో Kinesis Data Streams",
"ప్రతి event ని వేరే S3 object గా రాసే Lambda",
"S3 కి DMS"
],
"e": "Firehose servers లేకుండా conversion, partitioning చేస్తుంది.",
"w": [
"పూర్తిగా managed, రెండూ చేస్తుంది.",
"పని చేస్తుంది కానీ consumer ని మీరు నడిపి scale చేయాలి.",
"Millions చిన్న JSON files create చేస్తుంది.",
"DMS databases కోసం."
]
},
"mflfalykc0": {
"q": "ఒక Kinesis producer కి ProvisionedThroughputExceededException వస్తోంది. Metrics ఒక shard limit వద్ద, మిగతావి దాదాపు ఖాళీగా ఉన్నట్టు చూపిస్తున్నాయి. Partition key country_code. ఉత్తమ పరిష్కారం ఏమిటి?",
"o": [
"device_id వంటి ఎక్కువ cardinality partition key వాడటం",
"Retention period పెంచడం",
"Enhanced fan-out consumers జోడించడం",
"Consumer ని Lambda కి మార్చడం"
],
"e": "తక్కువ cardinality key traffic ని కొన్ని shards మీద కేంద్రీకరిస్తుంది.",
"w": [
"Writes ని shards అంతటా సమానంగా పంచుతుంది.",
"Retention write throughput ని ప్రభావితం చేయదు.",
"Fan-out reads కి సహాయపడుతుంది, writes కి కాదు.",
"Consumers producer throttling కి కారణం కాదు."
]
},
"2507laegbtv": {
"q": "ఒక Lambda function Kinesis stream ని consume చేస్తుంది. ఒక తప్పు record మొత్తం batch ని పదే పదే fail చేసి shard ని block చేస్తోంది. ఏ రెండు settings సహాయపడతాయి?",
"o": [
"Bisect batch on function error",
"Maximum retry attempts limit తో on-failure destination",
"Stream retention పెంచడం",
"Encryption off చేయడం",
"Provisioned capacity mode వాడటం"
],
"e": "Bisecting చెడ్డ record ని వేరు చేస్తుంది; పరిమిత retries తో on-failure destination అది shard ని block చేయకుండా ఆపుతాయి.",
"w": [
"చెడ్డ record కనుక్కోవడానికి batch ని విభజిస్తుంది.",
"అంతులేని retries ఆపి failure ని record చేస్తుంది.",
"Block అయిన data ని ఎక్కువ కాలం ఉంచుతుంది, unblock చేయదు.",
"సంబంధం లేదు.",
"Processing errors తో సంబంధం లేదు."
]
},
"3jos2hrwc9": {
"q": "ఒక retailer ఇప్పటికే on-premises లో చాలా Kafka Connect connectors తో Apache Kafka నడుపుతోంది. AWS కి తరలి తమ tools ఉంచుకోవాలనుకుంటోంది. ఏది ఉత్తమంగా సరిపోతుంది?",
"e": "MSK Kafka-compatible, MSK Connect Kafka Connect connectors నడుపుతుంది.",
"w": [
"అవే APIs, connectors.",
"వేరే API; code మారాలి.",
"Queue, Kafka కి ప్రత్యామ్నాయం కాదు.",
"Delivery service, Kafka కాదు."
]
},
"20z907z0krj": {
"q": "చివరి నిమిషంలో payment terminal error rate threshold దాటినప్పుడు operations కి seconds లో alert కావాలి. Data Kinesis stream లో ఉంది. దాన్ని ఏది process చేయాలి?",
"o": [
"Windowed aggregation తో Managed Service for Apache Flink",
"రాత్రిపూట Glue job",
"ప్రతి గంట Athena queries",
"S3 lifecycle rules"
],
"e": "Flink state ఉంచి windowed metrics ని నిరంతరం లెక్కిస్తుంది.",
"w": [
"Real-time, stateful windows.",
"చాలా ఆలస్యం.",
"చాలా ఆలస్యం, Athena S3 ని చదువుతుంది, stream ని కాదు.",
"సంబంధం లేదు."
]
},
"roig6cn32": {
"q": "On-premises MySQL database ని analysts నిమిషాల్లో మార్పులు చూసేలా S3 data lake లోకి నిరంతరం replicate చేయాలి. ఏమి వాడాలి?",
"o": [
"S3 కి full load + CDC తో AWS DMS",
"AWS DataSync",
"CLI తో upload చేసే రోజువారీ mysqldump files",
"Amazon AppFlow"
],
"e": "DMS CDC inserts, updates, deletes ని S3 కి stream చేస్తుంది.",
"w": [
"ప్రారంభ copy తో పాటు నిరంతర మార్పులు.",
"Files ని తరలిస్తుంది, database మార్పులను కాదు.",
"రోజువారీ, near-real-time కాదు.",
"SaaS apps కోసం, MySQL కి కాదు."
]
},
"1zmfbm6boei": {
"q": "Oracle నుంచి Aurora PostgreSQL కి DMS migration తర్వాత, target లో tables, data ఉన్నాయి కానీ stored procedures లేదా secondary indexes లేవు. ఎందుకు?",
"o": [
"DMS data, ప్రాథమిక table structure ని migrate చేస్తుంది; code objects, secondary indexes ని వేరుగా convert లేదా create చేయాలి",
"DMS fail అయింది",
"Aurora indexes support చేయదు",
"CDC enable కాలేదు"
],
"e": "Code, objects కోసం DMS Schema Conversion (లేదా SCT) వాడండి.",
"w": [
"ఆశించిన DMS ప్రవర్తన.",
"Data బాగానే copy అయింది.",
"Aurora indexes support చేస్తుంది.",
"CDC నడుస్తున్న మార్పుల గురించి."
]
},
"r7dla0ll1m": {
"q": "ఒక company on-premises NFS file server నుంచి S3 కి 80 TB copy చేసి, తర్వాత ప్రతి వారం మార్పులను sync చేయాలి. Link లో ఖాళీ bandwidth ఉంది. ఏమి వాడాలి?",
"o": [
"Scheduled task తో AWS DataSync",
"AWS DMS",
"Amazon AppFlow",
"AWS Transfer Family"
],
"e": "DataSync పెద్ద, పునరావృత NFS/SMB transfers ని verification తో handle చేస్తుంది.",
"w": [
"దీని కోసమే నిర్మించబడింది.",
"Databases కోసం.",
"SaaS apps కోసం.",
"SFTP/FTP ద్వారా partner file exchange కోసం."
]
},
"1au5722egqd": {
"q": "Partners SFTP ద్వారా invoices పంపుతారు, processing trigger చేయడానికి files S3 లో దిగాలి. Company servers manage చేయాలనుకోవడం లేదు. ఏమి వాడాలి?",
"o": [
"Processing start చేసే S3 event తో, S3 కి store చేసే AWS Transfer Family SFTP endpoint",
"OpenSSH నడిపే EC2 instance",
"DataSync",
"AppFlow"
],
"e": "Transfer Family S3 ఆధారిత managed SFTP.",
"w": [
"Managed, files events ని trigger చేస్తాయి.",
"Patch, scale చేయాల్సిన servers.",
"SFTP server కాదు.",
"SFTP server కాదు."
]
},
"2bgz2ovksci": {
"q": "s3://lake/raw/orders/ కింద file దిగిన వెంటనే Glue job start కావాలి, job fail అయితే రెండో rule team కి alert ఇవ్వాలి. అత్యంత సులభమైన design ఏమిటి?",
"o": [
"Bucket కి EventBridge on చేయడం; prefix తో Object Created కి ఒక rule job ని start చేస్తుంది (workflow లేదా Step Functions ద్వారా); Glue job FAILED state మీద ఇంకో rule SNS కి పంపుతుంది",
"ప్రతి నిమిషం bucket ని list చేసే Lambda",
"ప్రతి 5 నిమిషాలకు crawler",
"CloudTrail Insights"
],
"e": "EventBridge polling లేకుండా trigger, failure alert రెండూ handle చేస్తుంది.",
"w": [
"Event-driven, alerting తో.",
"Polling compute వృథా చేసి ఆలస్యం జోడిస్తుంది.",
"Crawlers catalog update చేస్తాయి; jobs నడపవు.",
"అసాధారణ API activity ని గుర్తిస్తుంది."
]
},
"27b0vh5etdw": {
"q": "ఒక consumer లో bug ఉండి రెండు రోజులు events ని తప్పుగా process చేసింది. Events EventBridge custom bus ద్వారా వచ్చాయి. వాటిని ఎలా reprocess చేయవచ్చు?",
"o": [
"Bus మీద set up చేసిన EventBridge archive నుంచి replay చేయడం",
"S3 versions restore చేయడం",
"CloudWatch metrics నుంచి చదవడం",
"Glue crawler మళ్ళీ నడపడం"
],
"e": "Archive, replay దీని కోసమే ఉన్నాయి; archive ముందే create చేయాలి.",
"w": [
"Archive చేసిన events ని replay చేస్తుంది.",
"Events S3 లో store కావు.",
"Metrics numbers, events కాదు.",
"సంబంధం లేదు."
]
},
"kre8u5iexg": {
"q": "Salesforce నుంచి sales data ని code లేకుండా filtering, field mapping తో ప్రతి గంట Redshift లోకి load చేయాలి. ఏది సరిపోతుంది?",
"e": "AppFlow SaaS applications ని code లేకుండా AWS కి కలుపుతుంది.",
"w": [
"No-code SaaS integration.",
"Databases కోసం.",
"Connectors తో సాధ్యం కానీ Kafka కావాలి.",
"File systems కోసం."
]
},
"1vsvbckyn2m": {
"q": "Firehose ప్రతి 60 seconds కి S3 కి deliver చేసి గంటకు వేల small files ఇస్తోంది. Athena queries నెమ్మదిగా ఉన్నాయి. ముందు ఏమి మార్చాలి?",
"o": [
"Buffer interval, buffer size పెంచడం",
"Lambda transformation జోడించడం",
"Destination ని OpenSearch కి మార్చడం",
"Enhanced fan-out వాడటం"
],
"e": "పెద్ద buffers తక్కువ, పెద్ద files ఇస్తాయి.",
"w": [
"File సంఖ్యను నేరుగా తగ్గిస్తుంది.",
"File sizes మార్చదు.",
"Use case ని మారుస్తుంది.",
"Firehose feature కాదు."
]
},
"1zwiqa44szf": {
"q": "ఒక Kinesis data stream card transactions తీసుకెళ్తుంది. Security team తాము నియంత్రించే key తో నిల్వలో encryption, VPC producers నుంచి internet మీద traffic లేకపోవడం కోరుతోంది. ఏమి చేయాలి?",
"o": [
"Customer managed KMS key తో server-side encryption enable చేసి Kinesis కోసం VPC interface endpoint వాడటం",
"చదివాక Lambda లో records encrypt చేయడం",
"HTTPS మాత్రమే తో public endpoint వాడటం",
"బదులుగా data ని DynamoDB లో store చేయడం"
],
"e": "KDS KMS keys తో SSE, PrivateLink endpoints support చేస్తుంది.",
"w": [
"రెండు అవసరాలూ తీరుస్తుంది.",
"Stream లో నిల్వలో data encrypt కాదు.",
"Traffic ఇంకా VPC వదిలి public endpoint కి వెళ్తుంది.",
"అవసరాన్ని పరిష్కరించకుండా తప్పించుకుంటుంది."
]
}
}
