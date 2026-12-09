# Telugu quiz text for section de
Q = {
"jwt3kyx0nt": {
"q": "Analysts app database మీద పెద్ద నెలవారీ reports నడిపినప్పుడు ప్రతి సాయంత్రం e-commerce app database నెమ్మదిస్తుంది. ఉత్తమ దీర్ఘకాల పరిష్కారం ఏమిటి?",
"o": [
"Analysts కి శక్తివంతమైన laptops ఇవ్వడం",
"Data ని Redshift లేదా S3 data lake వంటి analytics store లోకి copy చేసి అక్కడ reports నడపడం",
"Reports ని రెండుసార్లు నడపడం",
"App database ని CSV గా మార్చడం"
],
"e": "OLTP databases app కి సేవ చేస్తాయి. భారీ OLAP reporting వేరే analytics store కి చెందుతుంది."
},
"220gylp1g86": {
"q": "“నెల వారీ మొత్తం sales” కి columnar storage ఎందుకు వేగం?",
"o": [
"Data ని ఎక్కువ files లో store చేస్తుంది",
"Query కి కావలసిన columns మాత్రమే చదివి వాటిని బాగా compress చేస్తుంది",
"ప్రతి row ని memory లో ఉంచుతుంది",
"Data ని customer name ద్వారా sort చేస్తుంది"
],
"e": "Query కి కొన్ని columns మాత్రమే కావాలి. Columnar store వాటిని మాత్రమే చదువుతుంది, compress చేసిన columns చదవడానికి చిన్నవి."
},
"ezculiqyfg": {
"q": "Schema-on-read ని ఏది వివరిస్తుంది?",
"o": [
"Store చేసే ముందే data table definition కి match అవ్వాలి",
"Data ఉన్నది ఉన్నట్టు store అవుతుంది, query చేసినప్పుడు structure వర్తిస్తుంది",
"Data కి schema ఉండకూడదు",
"JSON data మాత్రమే store చేయవచ్చు"
],
"e": "Data lakes raw files store చేసి query సమయంలో schema (ఉదా. Glue Data Catalog ద్వారా) వర్తింపజేస్తాయి."
},
"26si0ig1bqy": {
"q": "Data lake లో ఏ zone source data యొక్క మారని copy ఉంచాలి?",
"o": [
"Raw (bronze)",
"Cleaned (silver)",
"Curated (gold)",
"ఏదీ కాదు; cleaning తర్వాత raw data delete చేయాలి"
],
"e": "Logic మారినప్పుడల్లా reprocess చేయడానికి raw zone అసలు data ని ఉంచుతుంది."
},
"pl7d1a8j92": {
"q": "Event నుంచి event కి fields మారే JSON లోని application logs దేనికి ఉదాహరణ?",
"e": "JSON కి labels, structure ఉంటాయి, కానీ fields మారవచ్చు, nest అవ్వవచ్చు: semi-structured."
},
"zew199nc8j": {
"q": "ఒక team ముందు raw data ని Redshift లోకి load చేసి, తర్వాత Redshift లోపల SQL తో reporting tables build చేస్తుంది. ఇది:",
"e": "ముందు load, తర్వాత warehouse లోపల transform: Extract, Load, Transform."
},
"26fwqq7phx6": {
"q": "ఒక pipeline Oracle database నుంచి inserts, updates, deletes పట్టుకుని S3 ని sync లో ఉంచాలి, database మీద కనీస load తో. ఏ పద్ధతి సరిపోతుంది?",
"o": [
"రాత్రిపూట full export",
"updated_at timestamp ద్వారా rows query చేయడం",
"Log-based CDC, ఉదా. AWS DMS తో",
"Database files ని manual గా copy చేయడం"
],
"e": "Log-based CDC transaction log చదువుతుంది, deletes కూడా పట్టుకుంటుంది, చాలా తక్కువ load వేస్తుంది. DMS దీన్ని support చేస్తుంది."
},
"11b8faqnheb": {
"q": "ఒక job సగంలో fail అయి మళ్ళీ నడిచింది. ఇప్పుడు target లో కొన్ని rows రెండుసార్లు కనిపిస్తున్నాయి. ఏ గుణం లేదు?",
"e": "Idempotent job ఎన్నిసార్లు నడిచినా ఒకే result ఇస్తుంది, ఉదా. partition overwrite చేయడం లేదా key మీద merge చేయడం ద్వారా."
},
"lqu16y892x": {
"q": "Data వచ్చిన సుమారు నిమిషంలో dashboards కి అందుబాటులో ఉండాలి, వీలైనంత తక్కువ code తో. ఈ అవసరాన్ని ఏ పదం వివరిస్తుంది?",
"e": "Seconds నుంచి కొన్ని నిమిషాలు అంటే near-real-time. Firehose క్లాసిక్ low-code జవాబు."
},
"1my7zzvil22": {
"q": "కొత్త rows కనుక్కునే ఏ పద్ధతి source లో delete అయిన rows ని MISS చేస్తుంది?",
"o": [
"Log-based CDC",
"చివరి run కంటే updated_at ఎక్కువ ఉన్న rows చదవడం",
"ఏదీ కాదు",
"రెండూ"
],
"e": "Delete అయిన row ఇక ఉండదు, కాబట్టి timestamp query దాన్ని ఎప్పుడూ చూడదు. Log-based CDC delete ని record చేస్తుంది."
},
"1pgi91ahogo": {
"q": "Analysts Athena లో పెద్ద CSV dataset query చేస్తారు. Queries నెమ్మది, ఖరీదు. ఏ రెండు మార్పులు ఎక్కువగా సహాయపడతాయి? (రెండు ఎంచుకోండి)",
"o": [
"Data ని Parquet గా మార్చడం",
"ఎక్కువ filters లో వాడే date column ద్వారా partition చేయడం",
"ఒకే GZIP file గా store చేయడం",
"order_id ద్వారా partition చేయడం",
"ఎక్కువ columns జోడించడం"
],
"e": "Parquet కావలసిన columns మాత్రమే చదివి బాగా compress చేస్తుంది; date partitions Athena ని folders skip చేయనిస్తాయి. ఒక పెద్ద GZIP file splittable కాదు, order_id partitions millions చిన్న files create చేస్తాయి."
},
"xk868t6dus": {
"q": "ఏ file format తన schema ని file లోపలే store చేస్తుంది, కాలంతో fields మారే streaming data కి ప్రసిద్ధం?",
"e": "Avro row-based, binary, తన schema కలిగి ఉంటుంది, schema evolution ని బాగా handle చేస్తుంది."
},
"24x1sh3w047": {
"q": "ఒక Spark job ఒక 50 GB .csv.gz file ని process చేస్తుంది, ఒక worker మాత్రమే బిజీగా ఉంది. ఎందుకు?",
"o": [
"GZIP text files splittable కావు, కాబట్టి ఒక worker మొత్తం file చదవాలి",
"Spark CSV చదవలేదు",
"Bucket తప్పు Region లో ఉంది",
"Spark కి Parquet తప్పనిసరి"
],
"e": "GZIP-compressed text file ని విభజించలేము, కాబట్టి workers మధ్య పంచలేము. విభజించండి లేదా Parquet గా మార్చండి."
},
"h61gdbzek7": {
"q": "Filter కి match కాని row groups ని Parquet engine skip చేయనిచ్చేది ఎలా?",
"o": [
"Data ని row by row store చేస్తుంది",
"దాని footer ప్రతి row group లో ప్రతి column కి min, max values store చేస్తుంది",
"Data ని encrypt చేస్తుంది",
"Files ని పేరు ద్వారా sort చేస్తుంది"
],
"e": "Min/max statistics engine ని row groups skip చేయనిస్తాయి (predicate pushdown)."
},
"29p1ks8vdma": {
"q": "ఒక streaming job S3 కి గంటకు వేల 5 KB files రాస్తుంది, queries నెమ్మదిస్తున్నాయి. ప్రధాన పరిష్కారం ఏమిటి?",
"o": [
"ఎక్కువ partitions వాడటం",
"Small files ని పెద్దవిగా compact చేయడం (సుమారు 128 MB నుంచి 1 GB)",
"CSV కి మారడం",
"Bucket delete చేయడం"
],
"e": "చాలా small files ప్రతి query కి overhead జోడిస్తాయి. వాటిని తక్కువ, పెద్ద files గా compact చేయడం సరిచేస్తుంది."
},
"1ek5c2w8ro7": {
"q": "Quantity, amount తో ప్రతి sale కి ఒక row, customer, product, date కి keys ఉండే table:",
"e": "Fact tables కొలవగలిగే events, dimensions కి keys ఉంచుతాయి."
},
"4w1w1e84qb": {
"q": "Customer తర్వాత నగరం మారినా, sale సమయంలో ప్రతి customer నగరం చూపించే sales reports business users కి కావాలి. ఏ పద్ధతి సరిపోతుంది?",
"o": [
"SCD Type 1",
"SCD Type 2",
"పాత customers ని delete చేయడం",
"నగరాన్ని fact table header లో మాత్రమే store చేయడం"
],
"e": "Type 2 ప్రతి మార్పుకి చెల్లుబాటు తేదీలతో కొత్త row ఉంచుతుంది, కాబట్టి పాత sales పాత నగరానికే link అవుతాయి."
},
"24eic921wpw": {
"q": "Warehouses dimension tables లో సాధారణంగా surrogate keys ని ఎందుకు ఇష్టపడతాయి?",
"o": [
"మనుషులు చదవడానికి సులభం",
"ఒక నిజమైన customer కి కాలక్రమంలో చాలా rows ఉండవచ్చు, source keys మారవచ్చు",
"S3 కి అవి తప్పనిసరి",
"అవి encrypt చేయబడతాయి"
],
"e": "Surrogate keys dimension row యొక్క ప్రతి version కి సొంత key ఇస్తాయి, source identifiers మార్పుల నుంచి రక్షిస్తాయి."
},
"1hvv4yfprry": {
"q": "సాధారణంగా ఏ design అత్యంత వేగవంతమైన analytical queries ఇస్తుంది?",
"o": [
"చాలా normalise చేసిన OLTP schema",
"Denormalised star schema",
"ప్రతి column కి ఒక table",
"అన్నిటినీ text గా store చేయడం"
],
"e": "Star schemas కి తక్కువ joins కావాలి, ఇది analytics కి సరిపోతుంది."
},
"23he7rvn2de": {
"q": "Aggregation తర్వాత groups ని ఏ clause filter చేస్తుంది?",
"e": "WHERE grouping కి ముందు rows ని filter చేస్తుంది; HAVING GROUP BY తర్వాత groups ని filter చేస్తుంది."
},
"233wuis3ju1": {
"q": "ఒక table లో ప్రతి order కి duplicate versions ఉన్నాయి. ప్రతి order యొక్క తాజాగా update అయిన version మాత్రమే ఉంచాలి. ఏమి వాడతారు?",
"o": [
"SUM తో GROUP BY order_id",
"ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC), row 1 ఉంచడం",
"CROSS JOIN",
"SELECT * తో view"
],
"e": "ROW_NUMBER ప్రతి order versions కి కొత్తవాటి నుంచి numbers ఇస్తుంది; rn = 1 ఉంచితే ప్రతి order కి సరిగ్గా ఒక row మిగులుతుంది."
},
"oy3wkhu9w5": {
"q": "ఎప్పుడూ order పెట్టని customers ని ఏ query తిరిగి ఇస్తుంది?",
"o": [
"Orders తో INNER JOIN చేసి అన్ని rows ఉంచడం",
"Orders తో LEFT JOIN చేసి order_id IS NULL ఉన్న rows ఉంచడం",
"Orders తో CROSS JOIN",
"Customers తో RIGHT JOIN"
],
"e": "LEFT JOIN ప్రతి customer ని ఉంచుతుంది; match అయ్యే order లేనివారికి order columns NULL గా ఉంటాయి."
},
"2ap6wdd61a9": {
"q": "Values 500, 400, 400, 300 ని ఎక్కువ నుంచి rank చేశారు. DENSE_RANK value 300 కి ఏమి ఇస్తుంది?",
"e": "DENSE_RANK ఖాళీలు వదలదు: 500 → 1, 400 → 2, 400 → 2, 300 → 3. RANK 4 ఇస్తుంది."
},
"1wuuxgtzp2z": {
"q": "ఒక భారీ dashboard query ప్రతి కొన్ని నిమిషాలకు నడుస్తుంది, నెమ్మదిగా ఉంది. ఏది ఎక్కువగా సహాయపడుతుంది?",
"o": [
"సాధారణ view",
"Results store చేసే materialized view",
"SELECT *",
"WHERE clause తీసేయడం"
],
"e": "Materialized view results store చేస్తుంది కాబట్టి reads వేగం; సాధారణ view ప్రతిసారీ మొత్తం query మళ్ళీ నడుపుతుంది."
},
"fr9s61yld": {
"q": "Spark లో ఏ process job ని సమన్వయం చేసి tasks గా విభజిస్తుంది?",
"e": "Driver plan build చేసి tasks schedule చేస్తుంది; executors వాటిని నడుపుతాయి."
},
"1x0jto9j4c2": {
"q": "ఒక Spark job 2 TB fact table ని 5 MB lookup table తో join చేస్తుంది, ఎక్కువ సమయం shuffling లో గడుపుతుంది. ఏది ఎక్కువగా సహాయపడుతుంది?",
"o": [
"Lookup table ని broadcast చేయడం",
"Lookup table size పెంచడం",
"Fact table మీద collect() వాడటం",
"రెండింటినీ CSV గా మార్చడం"
],
"e": "చిన్న table ని ప్రతి executor కి broadcast చేయడం 2 TB table shuffle ని నివారిస్తుంది."
},
"kb2fti47j": {
"q": "చాలా tasks నిమిషంలో పూర్తవుతాయి, కానీ రెండు 40 నిమిషాలు నడుస్తాయి. సంభావ్య కారణం ఏమిటి?",
"e": "కొన్ని చాలా నెమ్మది tasks అంటే సాధారణంగా skewed keys కొన్ని partitions లో చాలా ఎక్కువ data పెట్టాయి."
},
"1qu7b0bmrm2": {
"q": "ఏ operation Spark ని నిజంగా plan నడిపేలా చేస్తుంది?",
"e": "Transformations lazy; write, count, collect వంటి actions plan ని నడుపుతాయి."
},
"1a3w11hnvdq": {
"q": "ఒక Glue Spark job 4,000 చిన్న Parquet files రాస్తుంది. Write కి ముందు ఏమి జోడించాలి?",
"o": [
"తక్కువ సంఖ్య partitions కి coalesce",
"collect()",
"ఎక్కువ transformations",
"పెద్ద driver మాత్రమే"
],
"e": "coalesce పూర్తి shuffle లేకుండా partitions సంఖ్య తగ్గిస్తుంది, కాబట్టి తక్కువ, పెద్ద files రాయబడతాయి."
},
"2b2tn1vjjns": {
"q": "5 TB JSON logs S3 లో ఉన్నాయి. Athena queries event_date మీద filter చేసి 60 లో 4 fields చదువుతాయి. ఏ రెండు మార్పులు ఖర్చు, సమయం అత్యధికంగా తగ్గిస్తాయి?",
"o": [
"Snappy compression తో data ని Parquet గా మార్చడం",
"Data ని event_date ద్వారా partition చేయడం",
"Data ని user_id ద్వారా partition చేయడం",
"అన్నిటినీ ఒక పెద్ద GZIP file గా కలపడం",
"ప్రతి record కి ఎక్కువ fields జోడించడం"
],
"e": "Columnar format కావలసిన 4 fields మాత్రమే చదువుతుంది; date partitions Athena కి అవసరం లేని రోజులను skip చేయనిస్తాయి.",
"w": [
"కావలసిన columns మాత్రమే, compressed గా చదువుతుంది.",
"ఇతర రోజుల మొత్తం folders skip చేస్తుంది.",
"Millions users millions చిన్న folders create చేస్తారు.",
"ఒక పెద్ద GZIP file ని సమాంతర reading కోసం విభజించలేము.",
"ఎక్కువ data అంటే scan చేయడానికి ఎక్కువ."
]
},
"hrk7u44fjs": {
"q": "20 workers ఉన్న Glue job ఒక 30 GB .csv.gz file process చేస్తుంది, కానీ ఒక worker దాదాపు పనంతా చేస్తుంది. ఉత్తమ పరిష్కారం ఏమిటి?",
"o": [
"Input ని చాలా చిన్న files గా విభజించడం, లేదా Parquet గా మార్చడం",
"ఇంకా 40 workers జోడించడం",
"పెద్ద worker type కి మారడం",
"Job bookmarks on చేయడం"
],
"e": "GZIP text file ని విభజించలేము, కాబట్టి ఒక task మాత్రమే దాన్ని చదవగలదు.",
"w": [
"చాలా workers సమాంతరంగా చదివేలా చేస్తుంది.",
"ఒక splittable కాని file తో అదనపు workers ఖాళీగా ఉంటాయి.",
"పెద్ద worker కొంచెం సహాయపడుతుంది కానీ reading single-threaded గానే ఉంటుంది.",
"Bookmarks process అయిన files ని track చేస్తాయి; వాటిని విభజించవు."
]
},
"rnfgy8s68w": {
"q": "Firehose ప్రతి 60 seconds కి S3 కి 1 MB file రాస్తుంది, ఒక నెల data మీద Athena queries నెమ్మదిస్తున్నాయి. ఏది ఎక్కువగా సహాయపడుతుంది?",
"o": [
"Firehose buffer size పెంచి, పాత files ని పెద్దవిగా compact చేయడం",
"Data ని second ద్వారా partition చేయడం",
"Files ని CSV గా మార్చడం",
"Athena query timeout పెంచడం"
],
"e": "తక్కువ, పెద్ద files (సుమారు 128 MB నుంచి 1 GB) ప్రతి file overhead ని తీసేస్తాయి.",
"w": [
"తక్కువ, పెద్ద files.",
"ఇంకా చిన్న partitions దాన్ని అధ్వాన్నం చేస్తాయి.",
"CSV columnar formats కంటే పెద్దది, నెమ్మది.",
"పొడవైన timeout queries ని వేగం చేయదు."
]
},
"leumkn1e7k": {
"q": "ఒక రోజువారీ Glue job నిన్నటి orders ని table కి append చేస్తుంది. Fail అయిన run retry అయినప్పుడు totals రెట్టింపు అవుతాయి. ఏమి మారాలి?",
"o": [
"ప్రతి run లో నిన్నటి partition ని overwrite చేయడం, లేదా order key మీద MERGE",
"Job ని రెట్టింపు తరచుగా నడపడం",
"S3 versioning on చేయడం",
"Output ని JSON కి మార్చడం"
],
"e": "Idempotent job ఎన్నిసార్లు నడిచినా ఒకే result ఇస్తుంది.",
"w": [
"Re-runs జోడించకుండా మారుస్తాయి.",
"ఎక్కువ runs ఎక్కువ duplicates create చేస్తాయి.",
"Versioning object versions ఉంచుతుంది; duplicate rows తీసేయదు.",
"Format duplicates ని ఆపదు."
]
},
"2byojrn0hzg": {
"q": "ఒక Oracle database ని delete అయిన rows తో సహా, database మీద కనీస అదనపు load తో, lake కి నిరంతరం copy చేయాలి. ఏ పద్ధతి సరిపోతుంది?",
"o": [
"AWS DMS తో log-based change data capture",
"కొత్త updated_at value ఉన్న rows కోసం గంటకు ఒక query",
"రాత్రిపూట full export",
"ప్రతి మార్పుని CSV file కి రాసే database triggers"
],
"e": "Transaction log చదవడం తక్కువ అదనపు load తో inserts, updates, deletes పట్టుకుంటుంది.",
"w": [
"Deletes తో సహా ప్రతి మార్పు పట్టుకుంటుంది.",
"Delete అయిన rows అలాంటి query లో ఎప్పుడూ కనిపించవు.",
"Full exports భారీ, రోజుకు ఒకసారే.",
"Triggers load జోడిస్తాయి, maintain చేయడం కష్టం."
]
},
"2dq7t20le4x": {
"q": "Dashboards కొత్త events ని వచ్చిన సుమారు నిమిషంలో చూపించాలి, నడపడానికి వీలైనంత తక్కువ code తో. ఏ option సరిపోతుంది?",
"o": [
"Amazon Data Firehose తో near-real-time delivery",
"రాత్రిపూట Glue batch job",
"Kinesis చదివే EC2 మీద custom consumer application",
"నెలవారీ CSV export"
],
"e": "Firehose కొద్దిసేపు buffer చేసి automatic గా deliver చేస్తుంది, రాయడానికి consumer code లేదు.",
"w": [
"సుమారు ఒక నిమిషం, code లేదు.",
"రాత్రిపూట చాలా నెమ్మది.",
"పని చేస్తుంది, కానీ మీ సొంత code రాసి నడపాలి.",
"చాలా నెమ్మది."
]
},
"151nkss3kjv": {
"q": "Analysts SQL లో బలంగా ఉన్నారు, data warehouse శక్తివంతమైనది, team warehouse లోపల raw copy ఉంచాలనుకుంటోంది. ఏ pattern సరిపోతుంది?",
"o": [
"ELT: raw data ని staging tables లోకి load చేసి, తర్వాత SQL తో transform చేయడం",
"ETL: ముందు అన్నిటినీ వేరే engine లో transform చేయడం",
"Aggregated results మాత్రమే load చేయడం",
"Analysts spreadsheets లో data transform చేయడం"
],
"e": "ELT ముందు load చేసి warehouse లోపల transform చేస్తుంది.",
"w": [
"Raw copy ఉంచబడుతుంది, SQL పని చేస్తుంది.",
"Warehouse లో raw copy లేదు.",
"Raw వివరాలు పోతాయి.",
"Pipeline pattern కాదు."
]
},
"2b2hyycthyi": {
"q": "నెలవారీ reports app PostgreSQL database మీద నేరుగా నడిచి customers కి checkout ని నెమ్మది చేస్తాయి. ఉత్తమ దీర్ఘకాల పరిష్కారం ఏమిటి?",
"o": [
"Data ని Redshift లేదా S3 data lake వంటి analytics store లోకి copy చేసి అక్కడి నుంచి report చేయడం",
"Reports ని random సమయంలో నడపడం",
"Orders table కి ఎక్కువ columns జోడించడం",
"Customers ని retry చేయమని అడగడం"
],
"e": "Transactional (OLTP), analytical (OLAP) పని వేర్వేరు stores కి చెందుతాయి.",
"w": [
"Analytics ని app నుంచి వేరు చేస్తుంది.",
"Load ఇంకా app database ని తాకుతుంది.",
"వెడల్పైన tables queries ని భారీ చేస్తాయి.",
"పరిష్కారం కాదు."
]
},
"hqxkphsx4j": {
"q": "Data stream మీద producers కొన్నిసార్లు కొత్త ఐచ్ఛిక fields జోడిస్తారు. అప్పుడు consumers పాడవకూడదు. ఏ ఎంపిక ఎక్కువగా సహాయపడుతుంది?",
"o": [
"Backward-compatible మార్పులను అమలు చేసే schema registry తో Avro",
"Headers లేని CSV",
"ఒక line కి ఒక value తో plain text",
"Fixed-width text files"
],
"e": "Avro తన schema కలిగి ఉంటుంది, compatibility rules పాడుచేసే మార్పులను ఆపుతాయి.",
"w": [
"Schemas సురక్షితంగా మారతాయి.",
"Fields జోడించినప్పుడు column స్థానాలు నిశ్శబ్దంగా మారతాయి.",
"మార్చడానికి structure లేదు.",
"ఏ మార్పైనా fixed స్థానాలను పాడుచేస్తుంది."
]
},
"btj4gk23uf": {
"q": "ఒక customer పేరు typo తో నమోదైంది. Reports అన్ని చోట్లా సరిదిద్దిన పేరు చూపించాలి, history లేకుండా. ఏ పద్ధతి సరిపోతుంది?",
"o": [
"SCD Type 1: value ని overwrite చేయడం",
"SCD Type 2: చెల్లుబాటు తేదీలతో కొత్త row జోడించడం",
"SCD Type 3: మునుపటి value column జోడించడం",
"Customer ని delete చేసి కొత్తది create చేయడం"
],
"e": "History ముఖ్యం కానప్పుడు, సవరణల లాగా, Type 1 overwrite చేస్తుంది.",
"w": [
"సవరణ, కాబట్టి overwrite.",
"Typo ని history గా ఉంచుతుంది.",
"Typo ని అదనపు column లో ఉంచుతుంది.",
"గత sales నుంచి links ని పాడుచేస్తుంది."
]
},
"5wpy5qo1p7": {
"q": "ఒక fact table order-level rows (shipping cost) ని line-level rows (product amounts) తో కలుపుతుంది, revenue totals పెరిగిపోయాయి. మూల కారణం ఏమిటి?",
"o": [
"మిశ్రమ grain: rows అన్నీ ఒకే దాన్ని సూచించవు",
"Table compress కాలేదు",
"Dimensions denormalized",
"Date column text గా store చేయబడింది"
],
"e": "ప్రతి fact row ఒకే దాన్ని సూచించాలి; స్థాయిలు కలపడం రెండుసార్లు లెక్కింపుకి దారి తీస్తుంది.",
"w": [
"ప్రతి fact table కి ఒక grain define చేయండి.",
"Compression totals ని ప్రభావితం చేయదు.",
"Star schemas లో denormalized dimensions సాధారణం.",
"Text date sums ని పెంచదు."
]
},
"z5ntlc06i1": {
"q": "ఒక raw table లో ప్రతి order కి చాలా versions ఉన్నాయి. ఏ SQL ప్రతి order యొక్క తాజా version మాత్రమే ఉంచుతుంది?",
"o": [
"ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC), తర్వాత row 1 ఉంచడం",
"SELECT DISTINCT *",
"SUM(amount) తో GROUP BY order_id",
"ORDER BY updated_at DESC LIMIT 1"
],
"e": "ప్రతి order versions కి కొత్తవాటి నుంచి numbers ఇచ్చి 1 ఉంచితే ప్రతి order కి ఒక row మిగులుతుంది.",
"w": [
"ప్రతి order కి ఒక row, కొత్తది.",
"Versions status, సమయంలో వేరు, కాబట్టి DISTINCT అన్నిటినీ ఉంచుతుంది.",
"ఒకటి ఎంచుకోకుండా versions అంతటా amounts కలుపుతుంది.",
"మొత్తం table కి ఒక row ఇస్తుంది."
]
},
"10olyvw6wfw": {
"q": "2026 మొత్తం sales 100,000 దాటిన నగరాలు కావాలి. ప్రతి filter ఎక్కడికి వెళ్తుంది?",
"o": [
"Year filter WHERE లో, total filter HAVING లో",
"రెండూ WHERE లో",
"రెండూ HAVING లో",
"Year HAVING లో, total WHERE లో"
],
"e": "WHERE grouping కి ముందు rows ని filter చేస్తుంది; HAVING aggregation తర్వాత groups ని filter చేస్తుంది.",
"w": [
"ముందు rows, తర్వాత groups.",
"WHERE SUM() వాడలేదు.",
"HAVING grouped columns లేదా aggregates మాత్రమే వాడగలదు, year grouped కాదు.",
"WHERE aggregate వాడలేదు."
]
},
"rqeq1msc94": {
"q": "ఒక Spark job 3 TB orders table ని 20 MB product table తో join చేస్తుంది, ఎక్కువ సమయం shuffling లో గడుపుతుంది. ఏది ఎక్కువగా సహాయపడుతుంది?",
"o": [
"Product table ని ప్రతి executor కి broadcast చేయడం",
"Orders table ని ఒక partition గా repartition చేయడం",
"Orders table ని driver కి collect చేయడం",
"రెండు tables ని CSV గా మార్చడం"
],
"e": "చిన్న వైపు broadcast చేస్తే పెద్ద table ఎప్పుడూ కదలదు. 20 MB Spark default 10 MB automatic threshold కంటే ఎక్కువ, కాబట్టి broadcast hint జోడించండి లేదా threshold పెంచండి.",
"w": [
"పెద్ద table అక్కడే ఉంటుంది.",
"ఒక partition అన్ని parallelism ని తీసేస్తుంది.",
"3 TB driver ని crash చేస్తుంది.",
"CSV చదవడం నెమ్మది."
]
},
"18585yu7ncf": {
"q": "Spark UI లో join యొక్క 199 tasks 30 seconds లో పూర్తవుతాయి, ఒకటి 25 నిమిషాలు నడుస్తుంది. సంభావ్య కారణం, పరిష్కారం ఏమిటి?",
"o": [
"Join key మీద data skew: AQE skewed partition ని విభజించనివ్వండి, లేదా hot key ని salt చేయండి",
"చాలా memory: executor memory తగ్గించండి",
"Lazy evaluation: collect() ని ముందే call చేయండి",
"Parquet input: JSON కి మారండి"
],
"e": "చాలా సాధారణమైన ఒక key ఎక్కువ rows ని ఒక task లో పెడుతుంది. AQE skewed partitions ని విభజించగలదు; salting key ని పంచుతుంది.",
"w": [
"క్లాసిక్ skew లక్షణం, పరిష్కారాలు.",
"ఇక్కడ memory సమస్య కాదు.",
"collect() data ని driver కి తరలించి అధ్వాన్నం చేస్తుంది.",
"File format ఒక నెమ్మది task కి కారణం కాదు."
]
},
"29axontxzwp": {
"q": "50 GB DataFrame మీద df.collect() call చేసే line తర్వాతే driver out of memory తో Glue job fail అవుతుంది. ఏమి చేయాలి?",
"o": [
"DataFrame ని driver కి collect చేయకుండా S3 కి రాయడం",
"ఎక్కువ executors జోడించడం",
"వేరే file format వాడటం",
"collect() ని రెండుసార్లు call చేయడం"
],
"e": "collect() ప్రతి row ని driver memory లోకి లాగుతుంది.",
"w": [
"Data ని distributed గా ఉంచుతుంది.",
"సమస్య executors కాదు; driver.",
"Format driver memory ని మార్చదు.",
"అధ్వాన్నం చేస్తుంది."
]
},
"233qdunh0qk": {
"q": "ఒక Spark job ప్రతి run కి 4,000 చిన్న Parquet files రాస్తుంది. Files సంఖ్యను చౌకగా ఎలా తగ్గించవచ్చు?",
"o": [
"రాసే ముందు తక్కువ partitions కి coalesce()",
"10,000 partitions కి repartition()",
"DataFrame ని cache() చేయడం",
"రాసే ముందు collect() call చేయడం"
],
"e": "coalesce పూర్తి shuffle లేకుండా partitions తగ్గిస్తుంది, కాబట్టి తక్కువ, పెద్ద files రాయబడతాయి.",
"w": [
"తక్కువ partitions, తక్కువ files, పూర్తి shuffle లేదు.",
"ఎక్కువ partitions అంటే ఎక్కువ files.",
"Caching output files ని మార్చదు.",
"Data ని driver కి లాగుతుంది."
]
},
"1s52qij5u3z": {
"q": "2 TB events table మీద చాలా queries రోజు ద్వారా, కొన్ని country ద్వారా కూడా filter చేస్తాయి. ఏ partitioning ఉత్తమం?",
"o": [
"Date ద్వారా partition, ప్రతి partition పెద్దగా ఉంటేనే country జోడించడం",
"event_id ద్వారా partition",
"user_id, event_id ద్వారా partition",
"Table ని ఎప్పుడూ partition చేయకపోవడం"
],
"e": "తక్కువ నుంచి మధ్యస్థ cardinality ఉన్న, filters లో వాడే columns మీద partition చేయండి.",
"w": [
"చిన్న partitions create చేయకుండా filters కి సరిపోతుంది.",
"ప్రత్యేక IDs millions చిన్న partitions create చేస్తాయి.",
"ఇంకా అధ్వాన్నమైన cardinality.",
"ప్రతి query అన్నిటినీ scan చేస్తుంది."
]
},
"k1jigk8bfs": {
"q": "ఏ రెండు file formats columnar?",
"e": "Parquet, ORC ప్రతి column ని వేరుగా store చేస్తాయి.",
"w": [
"Columnar.",
"Columnar.",
"Avro row-based.",
"CSV row-based text.",
"JSON row-based text."
]
},
"emimj4p1rb": {
"q": "Launch అయిన నెలల తర్వాత cleaning logic లో bug కనిపించింది. Team సరైన cleaned, curated tables ని ఎలా మళ్ళీ build చేయగలదు?",
"o": [
"తాకని raw zone నుంచి అన్నిటినీ reprocess చేయడం",
"Curated tables ని చేతితో edit చేయడం",
"ప్రతి source system ని సంవత్సరాల data మళ్ళీ పంపమని అడగడం",
"సరిచేయలేము"
],
"e": "Raw data ని మార్చకుండా ఉంచడమే reprocessing ని సాధ్యం చేస్తుంది.",
"w": [
"Raw zone భద్రతా వలయం.",
"Manual edits పొరపాట్లకు గురవుతాయి, trace చేయలేము.",
"తరచుగా అసాధ్యం, నెమ్మది.",
"Raw data ఉంచితే సరిచేయవచ్చు."
]
}
}
