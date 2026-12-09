# Telugu quiz text for section cloud
Q = {
"2dzg10eq3nx": {
"q": "ఒక team ఏ servers ని set up లేదా manage చేయకుండా S3 లో store చేసిన files మీద SQL నడపాలనుకుంటోంది. ఏ రకం service ఉత్తమంగా సరిపోతుంది?",
"o": [
"IaaS",
"Serverless",
"తమ సొంత office లో servers నడపడం",
"ప్రత్యేక physical server"
],
"e": "Athena వంటి serverless service మీ కోసం query నడుపుతుంది. Set up చేయడానికి servers లేవు, ప్రతి query కి చెల్లిస్తారు."
},
"1ch44se0w2n": {
"q": "Amazon EC2 గురించి ఏ statement సరైనది?",
"o": [
"AWS మీ కోసం operating system updates install చేస్తుంది",
"ఇది IaaS: virtual server మీద operating system, software మీరు manage చేస్తారు",
"ఇది serverless query service",
"Scan చేసిన ప్రతి TB data కి charge చేస్తుంది"
],
"e": "EC2 (Elastic Compute Cloud) మీకు virtual servers ఇస్తుంది. AWS hardware చూసుకుంటుంది; operating system నుంచి పైన ఉన్నదంతా మీరు చూసుకుంటారు."
},
"17snnz867r": {
"q": "“ఎక్కువ load handle చేయడానికి ఎక్కువ machines జోడించడం” ని ఏమంటారు:",
"e": "Horizontal scaling (scaling out అని కూడా) ఎక్కువ machines జోడిస్తుంది. Vertical scaling ఒక machine ని పెద్దది చేస్తుంది."
},
"26vx5a64wbk": {
"q": "Disk fail అయినప్పుడు ఒక service అసలు అంతరాయం లేకుండా నడుస్తూనే ఉంటుంది. ఇది:",
"e": "Fault tolerance అంటే అసలు అంతరాయం లేదు. High availability కొద్దిసేపు ఆటంకాన్ని అనుమతిస్తుంది; durability అంటే save చేసిన data పోకుండా ఉండటం."
},
"qf3mtmudu8": {
"q": "ఒక company అన్ని customer data ని India లోపలే ఉంచాలి. అత్యంత ముఖ్యమైన step ఏమిటి?",
"o": [
"India లో edge locations వాడటం",
"Indian Regions లో మాత్రమే resources create చేసి, data ని ఇతర Regions కి copy చేయకపోవడం",
"Multi-AZ on చేయడం",
"IAM వాడటం, ఎందుకంటే అది global"
],
"e": "మీరు వేరే చోటికి copy చేయనంత వరకు మీరు ఎంచుకున్న Region లోనే data ఉంటుంది. Multi-AZ అదే Region లో availability ని మెరుగుపరుస్తుంది; దేశాన్ని నిర్ణయించదు."
},
"ng9n8tp0d9": {
"q": "ఒక data centre భవనానికి power పోతే application ని ఏది రక్షిస్తుంది?",
"o": [
"దాన్ని చాలా Availability Zones అంతటా నడపడం",
"పెద్ద server వాడటం",
"Edge locations వాడటం",
"IAM roles వాడటం"
],
"e": "ప్రతి AZ కి వేరు power, network ఉన్నాయి, కాబట్టి రెండు లేదా ఎక్కువ AZs లోని copies ఒకటి పోయినా నిలుస్తాయి."
},
"qsxfrpobxf": {
"q": "వీటిలో ఏది global service?",
"e": "IAM (Identity and Access Management) global. Buckets, Glue jobs, Athena workgroups ఒక Region లోపల create అవుతాయి."
},
"tbunuck8ir": {
"q": "Amazon Athena వాడుతున్నప్పుడు ఏ పని customer బాధ్యత?",
"o": [
"Query engine servers update చేయడం",
"Data centre physical security",
"ఏ tables ని ఎవరు query చేయగలరో నియంత్రించడం",
"Fail అయిన disks మార్చడం"
],
"e": "Athena serverless, కాబట్టి engine ని AWS నడుపుతుంది. ఏ data ని ఎవరు access చేయగలరో, results encrypt అవుతాయా అనేది మీరు నిర్ణయిస్తారు."
},
"x4d6xqtlo2": {
"q": "EC2 server మీద operating system updates ఎవరు install చేస్తారు?",
"o": [
"AWS",
"Customer",
"ఇద్దరూ సమానంగా",
"ఎవరూ కాదు; అవే install అవుతాయి"
],
"e": "EC2 అనేది IaaS. Operating system నుంచి పైకి updates తో సహా అన్నీ మీవే."
},
"54u6qyei43": {
"q": "ఒక EMR batch job అంతరాయాలను తట్టుకోగలదు, వీలైనంత చౌకగా ఉండాలి. దాని అదనపు worker servers కి ఏ option సరిపోతుంది?",
"e": "Spot అతిపెద్ద discount, AWS server ని వెనక్కి తీసుకుంటే మళ్ళీ start చేయగలిగే పనికి సరిపోతుంది."
},
"258w7nhaksl": {
"q": "Amazon Athena ప్రధానంగా ఎలా charge చేస్తుంది?",
"o": [
"Service on లో ఉన్న ప్రతి గంటకు",
"Queries scan చేసిన ప్రతి TB data కి",
"Tables సంఖ్య ప్రకారం",
"ప్రతి user కి"
],
"e": "Athena scan చేసిన data ద్వారా charge చేస్తుంది, కాబట్టి data compress చేయడం, Parquet వాడటం, partitioning ఖర్చుని నేరుగా తగ్గిస్తాయి."
},
"1aix6hosilj": {
"q": "ఏ data transfer సాధారణంగా ఉచితం?",
"o": [
"Internet నుంచి AWS లోపలికి",
"AWS నుంచి internet కి బయటికి",
"రెండు Regions మధ్య",
"రెండు Availability Zones మధ్య"
],
"e": "లోపలికి వచ్చే data (ingress) ఉచితం. Internet కి బయటికి, లేదా Regions లేదా AZs మధ్య వెళ్ళే data కి డబ్బు ఖర్చవుతుంది."
},
"1p9uk6zvdyn": {
"q": "ఒక policy arn:aws:s3:::logs/* మీద s3:ListBucket ని అనుమతిస్తుంది కానీ bucket list చేయడం fail అవుతుంది. ఎందుకు?",
"o": [
"ListBucket bucket మీద పని చేస్తుంది, కాబట్టి దానికి arn:aws:s3:::logs కావాలి",
"S3 global service",
"CLI install కాలేదు",
"ListBucket కి ARN లో Region కావాలి"
],
"e": "Listing అనేది bucket మీదే action, కాబట్టి resource bucket ARN అయి ఉండాలి. Files మీద actions bucket/* వాడతాయి."
},
"1q2gfgwz6v1": {
"q": "ఏ Python library AWS SDK?",
"e": "boto3 అనేది Python కోసం AWS SDK (Software Development Kit). Lambda functions, Glue scripts దీన్ని ఎక్కువగా వాడతాయి."
},
"1aui2ssjkj1": {
"q": "ఒక team రాత్రిపూట transformation నడుపుతుంది, దానికి 2 గంటలు సుమారు 40 vCPUs కావాలి, మిగతా రోజంతా ఏమీ అక్కర్లేదు. వారికి అతి తక్కువ ఖర్చు, manage చేయడానికి వీలైనంత తక్కువ కావాలి. ఏం చేయాలి?",
"o": [
"40 vCPUs కవర్ చేసే 3-సంవత్సరాల Reserved Instances కొనడం",
"ఆ 2 గంటల సమయంలో మాత్రమే serverless లేదా on-demand service మీద job నడపడం",
"Job త్వరగా start అయ్యేలా 40 vCPUs On-Demand EC2 ని రోజంతా నడుపుతూ ఉంచడం",
"Dedicated Hosts మీద job నడపడం"
],
"e": "Job నడిచినప్పుడే చెల్లించడం రోజుకు 22 ఖాళీ గంటలను నివారిస్తుంది, Glue వంటి serverless option server management ని కూడా తీసేస్తుంది.",
"w": [
"Job 2 గంటలు వాడుతుండగా commitment రోజుకు 24 గంటల capacity కి చెల్లిస్తుంది.",
"వాడిన 2 గంటలకే చెల్లింపు, manage చేయడానికి తక్కువ లేదా ఏమీ లేదు.",
"ఖాళీ servers ప్రతి రోజు 22 గంటలు డబ్బు ఖర్చు చేస్తాయి.",
"Dedicated Hosts అత్యంత ఖరీదైన option, licensing లేదా compliance అవసరాల కోసం."
]
},
"vo37h2u4z9": {
"q": "EC2 Spot Instances కి ఏ workload ఉత్తమంగా సరిపోతుంది?",
"o": [
"Production database primary node",
"Fail అయిన tasks ని retry చేసే రాత్రిపూట batch job కోసం EMR task nodes",
"ఎప్పుడూ అంతరాయం కలగకూడని payment API",
"ఆపితే మళ్ళీ start చేయలేని ఒకే పొడవైన job"
],
"e": "Spot capacity ని 2 నిమిషాల హెచ్చరికతో వెనక్కి తీసుకోవచ్చు, కాబట్టి అంతరాయాన్ని తట్టుకునే పనికి సరిపోతుంది. EMR task nodes HDFS data ఉంచవు, కాబట్టి ఒకటి పోతే కొన్ని tasks మళ్ళీ నడపడం మాత్రమే.",
"w": [
"హెచ్చరిక లేకుండా primary database పోతే outage వస్తుంది.",
"అంతరాయం కొన్ని retry tasks మాత్రమే ఖర్చు చేస్తుంది.",
"Spot ని ఎప్పుడైనా వెనక్కి తీసుకోవచ్చు, ఈ API దాన్ని అంగీకరించలేదు.",
"అంతరాయం మొత్తం progress ని పోగొడుతుంది."
]
},
"1s80jk451sd": {
"q": "ఒక healthcare company patient data ఎప్పుడూ India వదలకుండా చూసుకోవాలి. ఏ రెండు actions దీనికి సహాయపడతాయి?",
"o": [
"India లోని AWS Regions లో మాత్రమే buckets, databases create చేయడం",
"India బయటి Regions కి replication లేదా backups set up చేయకపోవడం",
"RDS database కి Multi-AZ on చేయడం",
"Raw patient files ని ప్రపంచవ్యాప్తంగా edge locations ద్వారా అందించడం",
"అన్ని analysts ని ఒక IAM group లో పెట్టడం"
],
"e": "మీరు copy చేయనంత వరకు store చేసిన Region లోనే data ఉంటుంది. Indian Regions ఎంచుకుని data ని బయటికి copy చేయకపోవడం దాన్ని దేశంలోనే ఉంచుతుంది.",
"w": [
"Data ఎక్కడ store అవుతుందో Region నిర్ణయిస్తుంది.",
"ఇతర Regions కి replication లేదా backups విదేశాల్లో copies పెడతాయి.",
"Multi-AZ అదే Region లోని ఇతర AZs లో copies ఉంచుతుంది. Availability కి సహాయపడుతుంది, location కి కాదు.",
"ప్రపంచవ్యాప్తంగా edge locations లో caching India బయట copies పెడుతుంది.",
"IAM groups permissions నియంత్రిస్తాయి, data ఎక్కడ store అవుతుందో కాదు."
]
},
"q7k8o33uyy": {
"q": "ఒక RDS database Multi-AZ on చేసి నడుస్తోంది. ఇది ఏ సమస్య నుంచి రక్షిస్తుంది?",
"o": [
"ఒక Availability Zone failure",
"ఒక user ప్రమాదవశాత్తు DROP TABLE నడపడం",
"మొత్తం Region outage",
"నెమ్మదైన analytical queries"
],
"e": "Multi-AZ ఇంకో AZ లో standby copy ఉంచి, primary AZ fail అయితే automatic గా దానికి మారుతుంది.",
"w": [
"ఇంకో AZ లోని standby బాధ్యత తీసుకుంటుంది.",
"DROP TABLE standby కి కూడా copy అవుతుంది. Backup లేదా snapshot నుంచి కోలుకోవాలి.",
"రెండు AZs ఒకే Region లో ఉన్నాయి; Region outage కి ఇంకో Region లో copy కావాలి.",
"Standby queries అందించదు. Analytics warehouse లేదా data lake కి చెందుతుంది."
]
},
"1yyvbf8joy9": {
"q": "Shared responsibility model ప్రకారం, AWS Glue jobs నడుపుతున్నప్పుడు ఏ రెండు పనులు customer కి చెందుతాయి?",
"o": [
"Job IAM role కి కావలసిన S3 access మాత్రమే ఇవ్వడం",
"Job output ని KMS key తో encrypt చేయాలని ఎంచుకోవడం",
"Glue workers మీద operating system patches install చేయడం",
"Data centre లో fail అయిన hardware మార్చడం",
"Data centre భవనాలకు కాపలా"
],
"e": "Glue serverless, కాబట్టి కింద ఉన్నదంతా AWS నడుపుతుంది. Permissions, encryption settings, data మీవి.",
"w": [
"Access control ఎప్పుడూ మీదే.",
"Encryption settings మీవి.",
"Workers operating system ని AWS manage చేస్తుంది.",
"Hardware AWS పని.",
"Physical security AWS పని."
]
},
"7j7l26t6nl": {
"q": "us-east-1 లో పని చేసే analysts ap-south-1 లోని S3 bucket నుంచి నేరుగా నెలకు 50 TB query చేస్తారు. వారు ఏ అదనపు ఖర్చు చూస్తారు?",
"o": [
"Regions మధ్య data transfer",
"ఏదీ లేదు: S3 నుంచి చదవడానికి ఎప్పుడూ transfer charge లేదు",
"us-east-1 లోకి ingress charge",
"Glacier retrieval fees"
],
"e": "ఒక Region నుంచి ఇంకో Region కి కదిలే data కి ప్రతి GB కి charge. Data ఉన్న Region లోనే analytics నడపడం దాన్ని నివారిస్తుంది.",
"w": [
"Inter-Region transfer కి ప్రతి GB కి charge.",
"అదే Region లోపల మాత్రమే S3 reads కి transfer charge ఉండదు.",
"Ingress charge లేదు.",
"Data S3 Standard లో ఉంది, కాబట్టి retrieval fees లేవు."
]
},
"285r3033641": {
"q": "ఏ data transfer కి సాధారణంగా transfer charge ఉండదు?",
"o": [
"Office నుంచి internet ద్వారా S3 కి 1 TB upload చేయడం",
"S3 నుంచి internet ద్వారా office కి 1 TB download చేయడం",
"రెండు Regions మధ్య 1 TB copy చేయడం",
"రెండు వేర్వేరు AZs లోని EC2 servers మధ్య 1 TB పంపడం"
],
"e": "Internet నుంచి AWS లోకి వచ్చే data (ingress) ఉచితం.",
"w": [
"Ingress ఉచితం.",
"Internet కి egress కి ప్రతి GB కి charge.",
"Cross-Region transfer కి ప్రతి GB కి charge.",
"Cross-AZ transfer కి ప్రతి దిశలో ప్రతి GB కి charge."
]
},
"1ynl26x9e94": {
"q": "ఒక team అవే buckets, IAM roles, Glue jobs ని development, test, production accounts లో ఒకేలా create చేసి, ప్రతి మార్పుని Git లో ఉంచాలి. ఏమి వాడాలి?",
"o": [
"ప్రతి account లో console లో click చేయడం",
"CloudFormation లేదా CDK వంటి infrastructure as code",
"Accounts మధ్య root user keys share చేయడం",
"ప్రతి engineer పాటించే రాసిన checklist"
],
"e": "Infrastructure as code resources ని version, review చేసి ప్రతిసారీ ఒకేలా deploy చేయగల files లో వివరిస్తుంది.",
"w": [
"Manual clicking environments మధ్య తేడాలు తెస్తుంది, history ఉండదు.",
"పదే పదే ఒకేలా, version-controlled deployments.",
"Root keys ఎప్పుడూ share చేయకూడదు, రోజువారీ పనికి వాడకూడదు.",
"Checklists ఇంకా manual steps మీద ఆధారపడతాయి, తేడాలు వస్తాయి."
]
},
"lgi79dtcba": {
"q": "ఒక policy bucket logs-prod లోని app/ prefix కింద ప్రతి object చదవడాన్ని అనుమతించాలి. ఏ Resource value సరైనది?",
"e": "S3 bucket, object ARNs కి Region లేదా account ఉండదు: arn:aws:s3:::bucket/key-pattern.",
"w": [
"ఆ prefix కి object pattern.",
"S3 bucket, object ARNs Region, account భాగాలను ఖాళీగా వదులుతాయి.",
"అది bucket నే, ListBucket వంటి actions కి వాడతారు, GetObject కి కాదు.",
"app అనేది prefix, bucket పేరు కాదు."
]
},
"bhfmroohbv": {
"q": "ఒక analyst వారానికి కొన్నిసార్లు S3 లోని files మీద SQL నడుపుతారు. Team కి manage చేయడానికి servers వద్దు, ఎవరూ query చేయనప్పుడు దాదాపు ఖర్చు ఉండకూడదు. ఏ service సరిపోతుంది?",
"o": [
"Amazon Athena",
"ఎప్పుడూ నడిచే provisioned Redshift cluster",
"EC2 మీద install చేసిన Presto",
"Files ని RDS PostgreSQL లోకి load చేయడం"
],
"e": "Athena serverless, scan చేసిన data కి charge చేస్తుంది, కాబట్టి ఖాళీ సమయానికి ఖర్చు లేదు.",
"w": [
"Serverless, ప్రతి query కి చెల్లింపు.",
"Provisioned cluster ఖాళీగా ఉన్నా నడిచే ప్రతి గంటకు charge చేస్తుంది.",
"Self-managed servers అంటే patching, ఖాళీగా ఉన్నప్పుడు కూడా చెల్లింపు.",
"RDS transactions కోసం నిర్మించబడింది, files ముందు load చేయాలి."
]
},
"196zocijbo": {
"q": "పండుగ sales సమయంలో ఒక retailer event volume కొన్ని రోజులు పది రెట్లు పెరుగుతుంది. Manual మార్పులు లేకుండా pipeline capacity ని load కి సరిపోయేలా చేసే cloud గుణం ఏది?",
"e": "Elasticity అంటే load మారుతున్న కొద్దీ automatic గా పెంచడం, మళ్ళీ తగ్గించడం.",
"w": [
"Capacity demand ని automatic గా అనుసరిస్తుంది.",
"Durability అంటే store చేసిన data పోకుండా ఉండటం.",
"Data sovereignty అంటే data ఎక్కడ ఉంచబడుతుందో.",
"Consistency అంటే write తర్వాత తాజా data చూడటం."
]
},
"197hpp0r4fw": {
"q": "ఒక database server తర్వాతి మూడు సంవత్సరాలు స్థిరమైన size లో రోజుకు 24 గంటలు నడవాలి. సాధారణంగా ఏ purchase option అత్యంత చౌక?",
"o": [
"On-Demand",
"3-సంవత్సరాల Savings Plan లేదా Reserved Instance",
"Spot Instances",
"ప్రతి query కి చెల్లింపు"
],
"e": "1–3 సంవత్సరాలు స్థిరమైన వాడకానికి commit చేయడం ఎప్పుడూ నడిచే workloads కి అతిపెద్ద discount ఇస్తుంది.",
"w": [
"On-Demand కి discount లేదు; చిన్న లేదా అంచనా వేయలేని పనికి సరిపోతుంది.",
"Commitment స్థిరమైన, ఎప్పుడూ నడిచే workload కి సరిపోతుంది.",
"Spot కి అంతరాయం కలగవచ్చు, database దాన్ని అంగీకరించలేదు.",
"ప్రతి query ధర Athena వంటి services కి వర్తిస్తుంది, server కి కాదు."
]
},
"1ge6vzzki3u": {
"q": "S3 Standard గురించి ఏ statement సరైనది?",
"o": [
"ఇది 99.999999999% durability కోసం design చేయబడింది, కనీసం మూడు AZs అంతటా data store చేస్తుంది",
"ఖర్చు తక్కువగా ఉంచడానికి ఒకే AZ లో data store చేస్తుంది",
"దాని durability, availability figures ఒకటే",
"Data ని automatic గా రెండో Region కి copy చేస్తుంది"
],
"e": "S3 Standard కనీసం మూడు AZs అంతటా redundant copies ఉంచుతుంది, పదకొండు తొమ్మిదుల durability కోసం design చేయబడింది.",
"w": [
"రెండు భాగాలూ సరైనవి.",
"అది One Zone-IA ని వివరిస్తుంది, Standard ని కాదు.",
"Durability (data పోకపోవడం) పదకొండు తొమ్మిదులు; availability (చేరగలగడం) 99.99% కోసం design చేయబడింది.",
"మీరు replication set up చేస్తేనే copies ఇంకో Region కి వెళ్తాయి."
]
},
"22poonanzqn": {
"q": "Hyderabad లోని ఒక team Region ఎంచుకుంటోంది. దాని users, data sources India లో ఉన్నాయి, location గురించి చట్టపరమైన rule లేదు. ఏ రెండు అంశాలు ఎంపికకు మార్గదర్శనం చేయాలి?",
"o": [
"Users, data sources కి latency",
"Pipeline కి కావలసిన ప్రతి service ఆ Region లో అందుబాటులో ఉందా",
"ఆ Region లో IAM అందుబాటులో ఉందా",
"United States లోని edge locations సంఖ్య",
"Region code ఎంత చిన్నది"
],
"e": "Compliance, latency, service availability, ధర Region ని నిర్ణయిస్తాయి.",
"w": [
"దగ్గరగా ఉంటే వేగం.",
"ప్రతి service, feature ఒకేసారి ప్రతి Region లో launch కాదు.",
"IAM global, కాబట్టి అన్ని చోట్లా అందుబాటులో ఉంది.",
"వేరే చోట edge locations pipeline ఎక్కడ నడుస్తుందో ప్రభావితం చేయవు.",
"Code పొడవు అసంబద్ధం."
]
},
"v70eh2chhq": {
"q": "నిన్న ఎవరో Glue table ని delete చేశారు. Call ఎవరు చేశారో, ఎప్పుడో ఏ service చూపిస్తుంది?",
"e": "ప్రతి console, CLI, SDK action ఒక API call, ప్రతిదాన్ని ఎవరు చేశారో CloudTrail record చేస్తుంది.",
"w": [
"Caller identity, సమయంతో API calls ని log చేస్తుంది.",
"S3 Inventory bucket లోని objects ని list చేస్తుంది.",
"Job bookmarks job ఇప్పటికే ఏ data process చేసిందో track చేస్తాయి.",
"Budgets ఖర్చుని track చేస్తాయి."
]
}
}
