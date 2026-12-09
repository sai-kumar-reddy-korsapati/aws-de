# Telugu quiz text for section s3
Q = {
"1athcx465r1": {
"q": "ఒక S3 object గరిష్ట size ఎంత?",
"o": [
"5 GB",
"5 TB",
"50 TB",
"అపరిమితం"
],
"e": "ఒక object 5 TB వరకు ఉండవచ్చు. ఒక PUT 5 GB కి పరిమితం, కాబట్టి పెద్ద objects కి multipart upload కావాలి."
},
"22n73r0e804": {
"q": "ఒక job object రాసి వెంటనే bucket ని list చేస్తుంది. కొత్త object కనిపిస్తుందా?",
"o": [
"కొన్ని నిమిషాల తర్వాత మాత్రమే",
"అవును, S3 కి strong read-after-write consistency ఉంది",
"వేరే Region లో మాత్రమే",
"Versioning on ఉంటే మాత్రమే"
],
"e": "S3 strongly consistent: విజయవంతమైన writes తర్వాతి అన్ని reads, lists కి కనిపిస్తాయి."
},
"yxyo60cn4w": {
"q": "S3 లోని 2 GB CSV object లో ఒక row మార్చాలి. ఏమవుతుంది?",
"o": [
"S3 ఆ row ని అక్కడే edit చేస్తుంది",
"మొత్తం object యొక్క కొత్త version రాయాలి",
"S3 ఏ మార్పునైనా తిరస్కరిస్తుంది",
"Glacier మాత్రమే edits అనుమతిస్తుంది"
],
"e": "S3 object storage; objects మొత్తంగా మార్చబడతాయి. Iceberg వంటి table formats దీని పైన row-level మార్పులను manage చేస్తాయి."
},
"1vb4u6ui6uc": {
"q": "S3 prefixes గురించి ఏ statement నిజం?",
"o": [
"అవి disk మీద నిజమైన directories",
"అవి object key యొక్క మొదటి భాగం మాత్రమే, console లో folders లాగా చూపబడతాయి",
"Upload చేసే ముందు create చేయాలి",
"ప్రతి prefix వేరే bucket"
],
"e": "S3 లో నిజమైన folders లేవు. Prefixes key పేరులో భాగం."
},
"1w1uo620z2w": {
"q": "ఒక company అంచనా వేయలేని access patterns తో data store చేస్తుంది, tiers manage చేసే శ్రమ లేకుండా తక్కువ ఖర్చు కావాలి. ఏ class సరిపోతుంది?",
"e": "Intelligent-Tiering వాడకం ఆధారంగా objects ని tiers మధ్య automatic గా తరలిస్తుంది, retrieval fees లేకుండా."
},
"jo5ttqfv6y": {
"q": "Audit logs 10 సంవత్సరాలు ఉంచాలి, దాదాపు ఎప్పుడూ చదవరు, 48-గంటల retrieval సమయం ఆమోదయోగ్యం. అత్యంత చౌకైన option?",
"e": "Deep Archive అత్యంత చౌకైన class, 12–48 గంటల్లో retrieval తో దీర్ఘకాల retention కోసం నిర్మించబడింది."
},
"2b4og0zp6o5": {
"q": "Objects Standard-IA కి తరలించబడి 12 రోజుల తర్వాత delete అయ్యాయి. ఎన్ని రోజుల storage కి charge అవుతుంది?",
"e": "Standard-IA కి 30-రోజుల minimum storage charge ఉంది."
},
"uo5l4q9juh": {
"q": "Athena bucket లోని కొన్ని objects చదవలేకపోతోంది. వాటి storage class Glacier Flexible Retrieval. ముందు ఏమి జరగాలి?",
"o": [
"Versioning enable చేయడం",
"Objects ని restore చేయడం",
"Bucket Region మార్చడం",
"ఏమీ అక్కర్లేదు; Athena Glacier ని నేరుగా చదువుతుంది"
],
"e": "Glacier Flexible Retrieval, Deep Archive objects చదవడానికి ముందు restore చేయాలి."
},
"23ebw25pd8s": {
"q": "ఏ class data ని ఒకే Availability Zone లో store చేస్తుంది?",
"e": "One Zone-IA (Express One Zone కూడా) data ని ఒక AZ లో ఉంచుతాయి, కాబట్టి మళ్ళీ create చేయగల data కి మాత్రమే సరిపోతాయి."
},
"luwegzv1e3": {
"q": "Logs 30 రోజులు తరచుగా query అవుతాయి, తర్వాత అరుదుగా, 1 సంవత్సరం తర్వాత delete చేయాలి. అత్యంత సులభమైన పరిష్కారం ఏమిటి?",
"o": [
"ప్రతి రాత్రి files తరలించే Lambda function",
"S3 lifecycle rule: 30 రోజుల తర్వాత Standard-IA కి transition, 365 రోజుల తర్వాత expire",
"ప్రతి సంవత్సరం manual deletion",
"Expiration లేకుండా Intelligent-Tiering"
],
"e": "Lifecycle rules తెలిసిన వయస్సు-ఆధారిత patterns ని code లేకుండా handle చేస్తాయి."
},
"1yb5dt5dsgm": {
"q": "ఒక user versioned bucket నుంచి ముఖ్యమైన file ని delete చేశారు. దాన్ని ఎలా తిరిగి పొందవచ్చు?",
"o": [
"తిరిగి పొందలేము",
"తాజా version ని restore చేయడానికి delete marker ని delete చేయడం",
"Glacier నుంచి restore చేయడం",
"ఇప్పుడు versioning enable చేయడం"
],
"e": "Versioned bucket లో సాధారణ delete కేవలం delete marker జోడిస్తుంది; దాన్ని తీసేస్తే object తిరిగి వస్తుంది."
},
"d49bqu6cfg": {
"q": "S3 Cross-Region Replication configure చేశారు, కానీ గత నెల upload చేసిన files copy కాలేదు. ఎందుకు?",
"o": [
"CRR rule enable చేసిన తర్వాత create అయిన objects ని మాత్రమే copy చేస్తుంది; ఉన్నవాటికి S3 Batch Replication వాడండి",
"CRR ఒక Region లోనే పని చేస్తుంది",
"Versioning off లో ఉండాలి",
"Files చాలా చిన్నవి"
],
"e": "Replication కొత్త objects కి వర్తిస్తుంది. ఉన్న objects కి S3 Batch Replication కావాలి."
},
"1iwbx6krwt4": {
"q": "Root user తో సహా ఎవరూ 7 సంవత్సరాలు delete చేయలేని records ని నిబంధనలు తప్పనిసరి చేస్తాయి. ఏ setting సరిపోతుంది?",
"o": [
"Versioning",
"Governance mode లో Object Lock",
"Compliance mode లో Object Lock",
"Lifecycle rule"
],
"e": "Retention period ముగిసేవరకు Compliance mode ని ఎవరూ override చేయలేరు."
},
"1ve8l9d7zyc": {
"q": "Replication configure చేసే ముందు రెండు buckets మీద ఏమి enable చేయాలి?",
"e": "S3 replication కి source, destination buckets మీద versioning తప్పనిసరి."
},
"28vquen02mi": {
"q": "ఒక prefix కింద చాలా objects చదువుతున్నప్పుడు application కి 503 Slow Down errors వస్తున్నాయి. ఏవి సహాయపడతాయి? (రెండు ఎంచుకోండి)",
"o": [
"Objects ని ఎక్కువ prefixes అంతటా పంచడం",
"Exponential backoff తో retry చేయడం",
"Objects ని Glacier కి తరలించడం",
"Versioning off చేయడం",
"అన్నిటికీ ఒకే పెద్ద object వాడటం"
],
"e": "Limits ప్రతి prefix కి వర్తిస్తాయి, కాబట్టి ఎక్కువ prefixes మొత్తం throughput పెంచుతాయి; S3 scale అవుతున్నప్పుడు backoff retries తాత్కాలిక throttling ని handle చేస్తాయి."
},
"5yr3gobwgq": {
"q": "ఒక 20 GB file ని S3 కి upload చేయాలి. ఏమి తప్పనిసరి?",
"o": [
"ఒకే PUT request",
"Multipart upload",
"Transfer Acceleration",
"Requester Pays"
],
"e": "ఒక PUT 5 GB కి పరిమితం, కాబట్టి పెద్ద objects multipart upload వాడాలి."
},
"10lszx83vmu": {
"q": "raw/orders/ లో కొత్త CSV file దిగినప్పుడల్లా pipeline automatic గా start కావాలి. అత్యంత సులభమైన trigger ఏమిటి?",
"o": [
"ఒక వ్యక్తి bucket check చేయడం",
"Prefix, suffix మీద filter చేసిన S3 event notification",
"S3 Inventory",
"S3 Storage Lens"
],
"e": "Event notifications object creation మీద fire అవుతాయి, prefix, suffix ద్వారా filter చేయగలవు."
},
"a8asdjy2vl": {
"q": "300 million ఉన్న objects కి tag జోడించాలి. ఏ feature సరిపోతుంది?",
"e": "Batch Operations భారీ scale లో ఉన్న objects list అంతటా ఒక action నడుపుతుంది."
},
"20jf3e9vopd": {
"q": "ఒక బయటి partner AWS account లేకుండా తర్వాతి గంటకు ఒక report download చేయాలి. వారికి ఏమి ఇస్తారు?",
"o": [
"మీ access keys",
"Presigned URL",
"Public bucket",
"IAM user"
],
"e": "Presigned URL ఒకే object కి తాత్కాలిక access ఇస్తుంది."
},
"1gkxko2bmei": {
"q": "Data కొన్ని వారాలు ఎక్కువగా చదవబడుతుంది, తర్వాత అరుదుగా, కానీ ఎప్పుడో ఎవరూ ఊహించలేరు. Manage చేయడానికి rules, retrieval fees లేకుండా team కి తక్కువ storage ఖర్చు కావాలి. ఏ storage class సరిపోతుంది?",
"e": "Intelligent-Tiering నిజమైన access ఆధారంగా objects ని tiers మధ్య తరలిస్తుంది, retrieval fees లేకుండా (ప్రతి object కి చిన్న monitoring fee మాత్రమే).",
"w": [
"Automatic tiering, retrieval fees లేవు.",
"Cold కాలంలో savings లేవు.",
"చదివిన ప్రతి GB కి charge, 30-రోజుల minimum, access పెరిగినప్పుడు నష్టం.",
"Objects చదవడానికి ముందు restore చేయాలి."
]
},
"rwsczjfpu3": {
"q": "Audit records 10 సంవత్సరాలు ఉంచాలి, దాదాపు ఎప్పుడూ చదవరు. 48 గంటల వరకు retrieval సమయం ఆమోదయోగ్యం. ఏ class అత్యంత చౌక?",
"e": "Deep Archive కి అతి తక్కువ storage ధర, 12 గంటల్లో (Standard) లేదా 48 గంటల్లో (Bulk) restores తో.",
"w": [
"అత్యంత చౌకైన class, వేచి ఉండటం ఆమోదయోగ్యం.",
"Millisecond access కి అవసరానికి మించి ఖర్చు.",
"Deep Archive కంటే చాలా రెట్లు ధర.",
"Default tiers Archive Instant Access వద్ద ఆగుతాయి, అది Deep Archive కంటే ఖరీదు."
]
},
"1f0ztwfl2nf": {
"q": "త్రైమాసిక finance reports సంవత్సరానికి కొన్నిసార్లు తెరవబడతాయి కానీ కావాల్సినప్పుడు వెంటనే తెరుచుకోవాలి. ఏ class అత్యంత చౌక, సరిపోతుంది?",
"e": "Glacier Instant Retrieval కి millisecond reads తో archive storage ధరలు ఉన్నాయి.",
"w": [
"Archive ధర, వెంటనే reads.",
"నిమిషాల నుంచి గంటలు పట్టే restore కావాలి.",
"Restores కి 12–48 గంటల వరకు పడుతుంది.",
"ఇంత అరుదుగా చదివే data కి ఎక్కువ ఖర్చు."
]
},
"dc18rhar8n": {
"q": "Thumbnails ని originals నుంచి ఎప్పుడైనా మళ్ళీ generate చేయవచ్చు, అరుదుగా చదువుతారు. ఏ class అత్యంత చౌక, ఆమోదయోగ్యం?",
"e": "One Zone-IA data ని ఒక AZ లో ఉంచుతుంది కాబట్టి చౌక; ఆ AZ పోతే thumbnails మళ్ళీ generate చేయడం మాత్రమే.",
"w": [
"చౌక, మళ్ళీ create చేయగల data కి ప్రమాదం ఆమోదయోగ్యం.",
"అవసరానికి మించి ఖరీదు.",
"Reads కి 48 గంటల వరకు restores కావాలి.",
"Data కి అవసరం లేని multi-AZ రక్షణకి అదనంగా చెల్లిస్తారు."
]
},
"1l1m6p7d3kv": {
"q": "Raw files 30 రోజులు తరచుగా వాడతారు, తర్వాత అరుదుగా, ఒక సంవత్సరం తర్వాత delete చేయాలి. అత్యంత సులభమైన పరిష్కారం ఏమిటి?",
"o": [
"Lifecycle rule: 30 రోజుల తర్వాత Standard-IA కి తరలించడం, 365 రోజుల తర్వాత expire",
"ప్రతి రాత్రి files తరలించి delete చేసే Lambda function",
"Expiration లేకుండా Intelligent-Tiering",
"సంవత్సరానికి ఒకసారి files ని manual గా delete చేయడం"
],
"e": "Lifecycle rules వయస్సు-ఆధారిత తరలింపులు, deletes ని code లేకుండా handle చేస్తాయి.",
"w": [
"Code లేదు, పూర్తిగా automatic.",
"పని చేస్తుంది, కానీ మీరు build చేసి నడపాల్సిన code.",
"Files ని ఎప్పుడూ delete చేయదు.",
"Manual, పొరపాట్లకు గురవుతుంది."
]
},
"1nr9jd8t0gr": {
"q": "Objects S3 Glacier Flexible Retrieval కి తరలించబడి 20 రోజుల తర్వాత delete అయ్యాయి. ఎంత storage సమయానికి bill అవుతుంది?",
"o": [
"90 రోజులు",
"20 రోజులు",
"30 రోజులు",
"180 రోజులు"
],
"e": "Glacier Flexible Retrieval కి 90-రోజుల minimum storage charge ఉంది.",
"w": [
"Glacier Flexible minimum.",
"ముందే deletes minimum వరకు bill అవుతాయి.",
"30 రోజులు IA classes minimum.",
"180 రోజులు Deep Archive minimum."
]
},
"2457kebfioa": {
"q": "డబ్బు ఆదా చేయడానికి millions 10 KB log files Standard నుంచి Standard-IA కి తరలించారు, కానీ bill పెరిగింది. ఎందుకు?",
"o": [
"Standard-IA ప్రతి object ని కనీసం 128 KB గా bill చేస్తుంది",
"Standard-IA కి Standard కంటే ప్రతి GB ఎక్కువ ఖర్చు",
"Lifecycle transitions ఉచితం, కాబట్టి billing error అయి ఉండాలి",
"Standard-IA data ని ఒకే AZ లో store చేస్తుంది"
],
"e": "Standard-IA లో 10 KB object 128 KB లాగా bill అవుతుంది, కాబట్టి చిన్న files అక్కడ ఎక్కువ ఖర్చు కావచ్చు.",
"w": [
"Minimum billable object size.",
"దాని ప్రతి GB ధర తక్కువ.",
"Transitions కి ప్రతి request కి charge, కానీ పెద్ద కారణం size minimum.",
"అది One Zone-IA ని వివరిస్తుంది."
]
},
"r92au5kkyr": {
"q": "ఒక user సాధారణ DELETE request తో versioned bucket నుంచి report.csv ని delete చేశారు. దాన్ని త్వరగా ఎలా తిరిగి తేవచ్చు?",
"o": [
"Delete marker ని delete చేయడం",
"Glacier నుంచి restore చేయడం",
"ఇప్పుడు versioning on చేయడం",
"తేలేము; శాశ్వతంగా పోయింది"
],
"e": "Versioned bucket లో సాధారణ delete కేవలం delete marker జోడిస్తుంది; పాత versions ఇంకా ఉన్నాయి.",
"w": [
"మునుపటి version మళ్ళీ current అవుతుంది.",
"అది ఎప్పుడూ archive కాలేదు.",
"Versioning ఇప్పటికే on; తర్వాత on చేయడం data ని తిరిగి తేలేదు.",
"నిర్దిష్ట version ID ని delete చేస్తేనే data శాశ్వతంగా పోతుంది."
]
},
"x0ejt9mlci": {
"q": "Overwrite అయిన files పాత versions ని శాశ్వతంగా ఉంచుతున్నందున versioned bucket ఖర్చు పెరుగుతూనే ఉంది. ఏమి జోడించాలి?",
"o": [
"కొన్ని రోజుల తర్వాత noncurrent versions ని expire చేసే lifecycle rule",
"Versioning suspend చేయడం",
"Object Lock",
"Transfer Acceleration"
],
"e": "Noncurrent-version expiration పాత versions ని automatic గా శుభ్రం చేస్తుంది.",
"w": [
"నిర్ణీత సమయం తర్వాత పాత versions తీసేస్తుంది.",
"Suspend చేస్తే కొత్త versions ఆగుతాయి, కానీ ఉన్నవి bill అవుతూనే ఉంటాయి.",
"Locking clean-up ని నిరోధిస్తుంది.",
"Uploads ని వేగం చేస్తుంది; సంబంధం లేదు."
]
},
"13gn9y3pk7o": {
"q": "ఈ రోజు Cross-Region Replication set up చేశారు, కానీ ఐదు సంవత్సరాల ఉన్న objects destination bucket లో లేవు. వాటిని ఏది copy చేస్తుంది?",
"o": [
"S3 Batch Replication",
"24 గంటలు వేచి ఉండటం",
"Versioning off చేసి మళ్ళీ on చేయడం",
"Destination storage class మార్చడం"
],
"e": "Replication rules enable అయిన తర్వాత రాసిన objects ని మాత్రమే copy చేస్తాయి; Batch Replication ఉన్నవాటిని copy చేస్తుంది.",
"w": [
"ఉన్న objects కోసం తయారు చేయబడింది.",
"Rule పాత objects ని ఎప్పుడూ copy చేయదు.",
"Versioning ఒకసారి on అయితే off చేయలేరు, ఇది copies ని trigger చేయదు.",
"ఏ objects copy అవుతాయో దానితో సంబంధం లేదు."
]
},
"2l2ri6l03p": {
"q": "S3 replication పని చేయడానికి ముందు ఏ రెండు తప్పనిసరి?",
"o": [
"Source, destination buckets రెండింటి మీద versioning",
"Source చదివి destination కి రాయడానికి S3 వాడగల IAM role",
"రెండు buckets మీద Object Lock",
"Source bucket మీద Transfer Acceleration",
"రెండు buckets ఒకే AWS account లో ఉండటం"
],
"e": "Replication కి రెండు buckets మీద versioning, S3 assume చేయగల role కావాలి.",
"w": [
"తప్పనిసరి.",
"తప్పనిసరి.",
"ఐచ్ఛికం.",
"సంబంధం లేదు.",
"Cross-account replication support అవుతుంది."
]
},
"n5qrqcp37i": {
"q": "Trade records ని root user తో సహా ఎవరూ 7 సంవత్సరాలు మార్చకూడదు, delete చేయకూడదని నిబంధనలు చెబుతాయి. ఏది దీన్ని తీరుస్తుంది?",
"o": [
"7-సంవత్సరాల retention period తో Compliance mode లో S3 Object Lock",
"Governance mode లో Object Lock",
"MFA Delete తో versioning",
"DeleteObject ని deny చేసే bucket policy"
],
"e": "Compliance mode లో retention ముగిసేవరకు ఎవరూ delete చేయలేరు, తగ్గించలేరు.",
"w": [
"ఎవరూ override చేయలేరు.",
"ప్రత్యేక permission ఉన్న users Governance mode ని override చేయగలరు.",
"అధికారం ఉన్న users ఇంకా versions తీసేయగలరు; ఇది retention lock కాదు.",
"Administrator policy ని మార్చగలరు."
]
},
"vr10e026bv": {
"q": "ఒక lawsuit లో ఉన్న files కేసు ముగిసేవరకు మారకుండా ఉంచాలి, అది ఎప్పుడో ఎవరికీ తెలియదు. ఏది సరిపోతుంది?",
"o": [
"Object Lock legal hold",
"1-సంవత్సరం retention period",
"Lifecycle expiration rule",
"వాటిని Glacier Deep Archive కి తరలించడం"
],
"e": "Legal hold కి ముగింపు తేదీ లేదు; permission ఉన్నవారు తీసేసేవరకు ఉంటుంది.",
"w": [
"తీసేసేవరకు ముగింపు తేదీ లేదు.",
"కేసు ముగియకముందే expire కావచ్చు.",
"Files ని delete చేస్తుంది.",
"అది ఖర్చుని మారుస్తుంది, రక్షణని కాదు."
]
},
"s57ukzdti1": {
"q": "ఒక S3 prefix నుంచి ఎక్కువగా చదివే application కి 503 Slow Down errors వస్తున్నాయి. ఏ రెండు actions సహాయపడతాయి?",
"o": [
"Exponential backoff తో retry చేయడం",
"Objects ని ఎక్కువ prefixes అంతటా పంచడం",
"Objects ని Glacier కి తరలించడం",
"Versioning off చేయడం",
"Prefixes సంఖ్య తగ్గించడం"
],
"e": "Request limits ప్రతి prefix కి వర్తిస్తాయి, S3 scale అవుతున్నప్పుడు backoff తాత్కాలిక throttling ని handle చేస్తుంది.",
"w": [
"Throttling ని సజావుగా handle చేస్తుంది.",
"ఎక్కువ prefixes మొత్తం request rate పెంచుతాయి.",
"Archive చేసిన objects ని అసలు నేరుగా చదవలేము.",
"Request rates తో సంబంధం లేదు.",
"తక్కువ prefixes మొత్తం limit తగ్గిస్తాయి."
]
},
"16dc7nuy8cj": {
"q": "నమ్మలేని link మీద 100 GB file upload చివరికి వచ్చేసరికి fail అవుతూనే ఉంది. ఏమి వాడాలి?",
"o": [
"Multipart upload, కాబట్టి fail అయిన parts వాటంతట అవే retry అవుతాయి",
"ఒకే PUT request",
"S3 Batch Operations",
"Requester Pays"
],
"e": "Multipart upload parts ని సమాంతరంగా పంపి, fail అయిన parts ని మాత్రమే retry చేస్తుంది. 5 GB దాటితే అది ఎలాగూ తప్పనిసరి.",
"w": [
"సమాంతర parts, చిన్న retries.",
"ఒకే PUT 5 GB కి పరిమితం, failure మీద సున్నా నుంచి మళ్ళీ మొదలవుతుంది.",
"ఉన్న objects మీద పని చేస్తుంది, uploads మీద కాదు.",
"ఎవరు చెల్లిస్తారో మారుస్తుంది, నమ్మకత్వాన్ని కాదు."
]
},
"1aezjaxc219": {
"q": "Europe లోని offices ap-south-1 లోని bucket కి పెద్ద files upload చేస్తాయి, uploads నెమ్మదిగా ఉన్నాయి. కనీస మార్పులతో వేగాన్ని ఏది మెరుగుపరుస్తుంది?",
"e": "Uploads దగ్గరి edge location వద్ద AWS లోకి ప్రవేశించి మిగతా దారి AWS network మీద ప్రయాణిస్తాయి.",
"w": [
"వేగవంతమైన దూరపు uploads.",
"వచ్చిన తర్వాత data ని copy చేస్తుంది; upload ని వేగం చేయదు.",
"Storage class; upload వేగం మీద ప్రభావం లేదు.",
"రక్షణ, వేగం కాదు."
]
},
"slb8nq8gfj": {
"q": "raw/orders/ లో .csv file దిగిన వెంటనే polling లేకుండా pipeline start కావాలి. దాన్ని ఏది trigger చేయాలి?",
"o": [
"Prefix, suffix మీద filter చేసి EventBridge (లేదా Lambda లేదా SQS) కి పంపిన S3 event",
"ప్రతి నిమిషం bucket check చేసే cron job",
"S3 Inventory",
"S3 Storage Lens"
],
"e": "S3 event notifications objects create అయినప్పుడు fire అవుతాయి, prefix, suffix మీద filter చేయగలవు.",
"w": [
"Event-driven, polling లేదు.",
"అది polling.",
"Inventory రోజువారీ లేదా వారపు reports ఇస్తుంది.",
"Storage Lens వాడకం dashboards చూపిస్తుంది."
]
},
"1pjbsf0x294": {
"q": "500 million ఉన్న objects కి tag జోడించాలి. దీని కోసం ఏ feature design చేయబడింది?",
"e": "Batch Operations చాలా పెద్ద scale లో ఉన్న objects list అంతటా ఒక action నడుపుతుంది.",
"w": [
"ఉన్న objects మీద bulk actions.",
"Lifecycle rules objects ని తరలిస్తాయి లేదా expire చేస్తాయి; tags జోడించవు.",
"Events కొత్త activity మీద fire అవుతాయి, ఉన్న objects మీద కాదు.",
"Uploads ని వేగం చేస్తుంది."
]
},
"12wxu8k9jsy": {
"q": "Table లో కొంత భాగానికి Athena errors ఇస్తోంది. ఆ objects S3 Glacier Flexible Retrieval లో store అయ్యాయి. Athena వాటిని చదవడానికి ముందు ఏమి జరగాలి?",
"o": [
"Objects ని restore చేయడం, లేదా నేరుగా చదవగల class కి తరలించడం",
"Versioning on చేయడం",
"Transfer Acceleration enable చేయడం",
"ఏమీ అక్కర్లేదు: Athena Glacier Flexible Retrieval ని నేరుగా చదువుతుంది"
],
"e": "ఏ service అయినా చదవడానికి ముందు Glacier Flexible Retrieval, Deep Archive objects restore చేయాలి.",
"w": [
"ముందు restore.",
"సంబంధం లేదు.",
"సంబంధం లేదు.",
"Restore అయ్యేవరకు వాటిని చదవలేము."
]
},
"1gm540sen5r": {
"q": "ఒక job object రాస్తుంది, ఇంకో job ఒక second తర్వాత దాన్ని చదువుతుంది. Reader ఏమి చూస్తుంది?",
"o": [
"కొత్త object, ఎందుకంటే S3 కి strong read-after-write consistency ఉంది",
"కొన్ని నిమిషాలు బహుశా పాత version",
"Replication పూర్తయ్యేవరకు 404 error",
"తర్వాతి రోజు వరకు ఏమీ కాదు"
],
"e": "December 2020 నుంచి S3 అన్ని reads, lists కి strongly consistent.",
"w": [
"Strongly consistent.",
"అది December 2020 కి ముందు S3 పాత ప్రవర్తన.",
"Bucket లోపల replication ఆలస్యం వర్తించదు.",
"నిజం కాదు."
]
},
"e34t5wt0g2": {
"q": "ఏ కనిపించే objects కీ సరిపోని S3 storage ని bill చూపిస్తోంది. చాలా పెద్ద uploads సగంలో fail అయ్యాయి. ఏమి జోడించాలి?",
"o": [
"కొన్ని రోజుల తర్వాత అసంపూర్ణ multipart uploads ని abort చేసే lifecycle rule",
"S3 Inventory మాత్రమే",
"Versioning",
"Object Lock"
],
"e": "పూర్తికాని multipart uploads parts తీసేసేవరకు bill అవుతాయి.",
"w": [
"కనిపించని parts ని శుభ్రం చేస్తుంది.",
"Inventory objects ని report చేస్తుంది కానీ ఏదీ శుభ్రం చేయదు.",
"సంబంధం లేదు.",
"సంబంధం లేదు."
]
},
"1fhb39i26w1": {
"q": "ఒక company 200 TB research dataset ని సొంత AWS accounts ఉన్న partner organizations తో share చేస్తుంది. Requests, data transfer కి partners చెల్లించాలని కోరుకుంటోంది. ఏమి enable చేయాలి?",
"e": "Requester Pays తో request చేసే AWS account requests, transfer కి చెల్లిస్తుంది.",
"w": [
"Requester చెల్లిస్తారు.",
"Uploads ని వేగం చేస్తుంది, యజమానికి ఎక్కువ ఖర్చు.",
"యజమాని ఖర్చుతో data copy చేస్తుంది.",
"Storage ఖర్చుని మాత్రమే మారుస్తుంది."
]
},
"1a44bauyyrp": {
"q": "S3 లోని data lake రోజువారీ sales ని ఒకే prefix లో uncompressed CSV గా store చేస్తుంది. Athena queries సాధారణంగా sale_date ద్వారా filter చేసి 40 లో 3 columns వాడతాయి. ఏ మార్పులు ఖర్చుని అత్యధికంగా తగ్గిస్తాయి? (రెండు ఎంచుకోండి)",
"o": [
"Parquet కి మార్చడం",
"sale_date ద్వారా partition చేయడం",
"transaction_id ద్వారా partition చేయడం",
"Data ని Glacier Deep Archive కి తరలించడం",
"View జోడించడం"
],
"e": "Parquet కావలసిన 3 columns మాత్రమే చదువుతుంది; date partitions Athena ని ఇతర రోజులు skip చేయనిస్తాయి. Transaction ID partitions millions చిన్న folders create చేస్తాయి; Glacier ని నేరుగా query చేయలేము."
},
"1e3x5ohzfo6": {
"q": "ఒక రాత్రిపూట job నిన్నటి data ని append చేస్తుంది. Fail అయిన run retry అయ్యాక totals రెట్టింపు అయ్యాయి. ఉత్తమ పరిష్కారం ఏమిటి?",
"o": [
"Job ని తక్కువసార్లు నడపడం",
"ఆ రోజు partition ని overwrite చేయడం ద్వారా (లేదా keys మీద MERGE వాడి) job ని idempotent చేయడం",
"S3 versioning on చేయడం",
"Parquet బదులు CSV వాడటం"
],
"e": "Idempotent jobs ఎన్నిసార్లు నడిచినా ఒకే result ఇస్తాయి. Partition overwrite లేదా key మీద merge duplicates ని నివారిస్తుంది."
},
"svhg6e05w": {
"q": "ఏ జత workload ని storage కి సరిగ్గా match చేస్తుంది?",
"e": "RDS (Aurora, DynamoDB కూడా) transactional apps కి సేవ చేస్తాయి; Redshift analytics కి సేవ చేస్తుంది."
},
"xfgia64rpp": {
"q": "Logic మారితే downstream tables మళ్ళీ build చేయడానికి ఒక company raw data ని వచ్చినట్టే ఖచ్చితంగా ఉంచాలి. ఈ data ఎక్కడికి చెందుతుంది?",
"o": [
"Curated (gold) zone",
"Raw (bronze) zone",
"Redshift లో మాత్రమే",
"ఎక్కడా కాదు; raw data delete చేయాలి"
],
"e": "Raw zone reprocessing కోసం మారని copy ఉంచుతుంది."
},
"1mi4qy4edjm": {
"q": "ఖచ్చితమైన గత reports కోసం ఒక dimension product category మార్పుల పూర్తి history ఉంచాలి. ఏ పద్ధతి?",
"o": [
"SCD Type 1",
"SCD Type 2",
"ప్రతి రోజు table ని delete చేసి మళ్ళీ load చేయడం",
"Category ని fact table లో మాత్రమే store చేయడం"
],
"e": "SCD Type 2 ప్రతి మార్పుకి చెల్లుబాటు తేదీలతో కొత్త row జోడిస్తుంది."
},
"ivzumil6t4": {
"q": "భారీ orders table ని చిన్న country lookup table తో join చేసే Spark job shuffling వల్ల నెమ్మదిగా ఉంది. ఏమి చేయాలి?",
"o": [
"చిన్న table ని broadcast చేయడం",
"Orders table ని driver కి collect చేయడం",
"Lookup table ని country name ద్వారా partition చేయడం",
"CSV కి మార్చడం"
],
"e": "చిన్న table ని broadcast చేయడం భారీ table ని network మీదుగా తరలించకుండా నివారిస్తుంది."
},
"ex9jnlc6r7": {
"q": "S3 లోని data కొన్ని వారాలు ఎక్కువగా చదవబడుతుంది, తర్వాత అరుదుగా, కానీ ఖచ్చితంగా ఎప్పుడో ఎవరికీ తెలియదు. Rules manage చేయకుండా team కి తక్కువ ఖర్చు కావాలి. ఏ storage class?",
"e": "Intelligent-Tiering నిజమైన access ఆధారంగా objects ని automatic గా తరలిస్తుంది, retrieval fees లేకుండా."
},
"1fofxdnioy7": {
"q": "S3 versioning గురించి ఏ statement సరైనది?",
"o": [
"ఒకసారి enable చేస్తే off చేయవచ్చు, bucket unversioned అవుతుంది",
"Version ID లేకుండా object delete చేస్తే delete marker జోడించి పాత versions ఉంచుతుంది",
"ఎన్ని versions ఉన్నా versioning ఉచితం",
"Lifecycle rules కి versioning తప్పనిసరి"
],
"e": "సాధారణ delete delete marker జోడిస్తుంది. Versioning ని suspend మాత్రమే చేయగలరు, తీసేయలేరు, ప్రతి version bill అవుతుంది."
},
"1dnsjzl5ax5": {
"q": "Administrators తో సహా ఎవరూ 7 సంవత్సరాలు delete చేయలేని విధంగా financial records store చేయాలి. ఏ S3 feature సరిపోతుంది?",
"o": [
"MFA Delete తో versioning",
"Compliance mode లో Object Lock",
"Lifecycle expiration",
"Same-Region Replication"
],
"e": "Retention ముగిసేవరకు root తో సహా ఏ user అయినా Compliance mode ని override చేయలేరు."
},
"qvdxiipb0i": {
"q": "ఒక source database delete అయిన rows తో సహా, database మీద కనీస ప్రభావంతో S3 తో sync లో ఉండాలి. ఏ పద్ధతి?",
"o": [
"గంటకు full export",
"updated_at ద్వారా query",
"AWS DMS తో log-based CDC",
"Manual CSV downloads"
],
"e": "Log-based CDC transaction log చదువుతుంది, deletes పట్టుకుంటుంది, తక్కువ load జోడిస్తుంది."
},
"je1s3ubqfw": {
"q": "S3 Glacier Deep Archive కి తరలించిన objects ని వచ్చే వారం Athena query చేయాలి. ముందు ఏమి జరగాలి?",
"o": [
"ఏమీ అక్కర్లేదు",
"Query చేసే ముందు objects ని restore చేయడం (తాత్కాలిక copy)",
"Transfer Acceleration enable చేయడం",
"Lifecycle rule జోడించడం"
],
"e": "ఏ service అయినా చదవడానికి ముందు Deep Archive, Glacier Flexible Retrieval objects restore చేయాలి."
},
"bttufi2qvh": {
"q": "Spark job లో data skew యొక్క స్పష్టమైన సంకేతం ఏది?",
"o": [
"అన్ని tasks కి సమాన సమయం పడుతుంది",
"చాలా tasks త్వరగా పూర్తవుతాయి కానీ కొన్నింటికి చాలా ఎక్కువ సమయం పడుతుంది",
"Job Parquet చదువుతుంది",
"Driver ఖాళీగా ఉంది"
],
"e": "Skewed keys కొన్ని partitions కి చాలా ఎక్కువ data ఇస్తాయి, కాబట్టి వాటి tasks చాలా ఎక్కువ సేపు నడుస్తాయి."
}
}
