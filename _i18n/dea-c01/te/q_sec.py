# Telugu quiz text for section sec
Q = {
"9qhkcxnzo4": {
"q": "Analysts customers table లో email, phone తప్ప అన్ని columns చూడవచ్చు. Athena, Redshift Spectrum కోసం దీన్ని ఎలా అమలు చేయాలి?",
"o": [
"ఆ columns ని మినహాయించే Lake Formation column-level grant (లేదా data filter)",
"S3 bucket policy",
"Table యొక్క వేరే copy",
"CloudTrail"
],
"e": "Integrated engines లో Lake Formation column పరిమితులను అమలు చేస్తుంది."
},
"sy402k2r9i": {
"q": "Sensitivity ఆధారంగా 2,000 tables కి permissions manage చేయాలి. ఏది ఉత్తమంగా scale అవుతుంది?",
"o": [
"Tag-based grants తో LF-Tags",
"ప్రతి table మీద వ్యక్తిగత grants",
"ప్రతి table కి ఒక IAM policy",
"S3 ACLs"
],
"e": "Tag expressions మీద grant చేయండి; కొత్త tables తమ tags ద్వారా access పొందుతాయి."
},
"dr3ld0dxdv": {
"q": "Data copy చేయకుండా ఇంకో account మీ Lake Formation tables ని ఎలా query చేస్తుంది?",
"o": [
"Cross-account grant; consumer resource link create చేసి locally grant చేస్తాడు",
"CSV కి export చేసి email చేయడం",
"S3 replication",
"Root user ని share చేయడం"
],
"e": "Resource links shared catalog objects కి point చేస్తాయి."
},
"1dvd35pw2h6": {
"q": "Lake Formation grants set చేశాక కూడా users అన్ని data చూస్తున్నారు. సంభావ్య కారణం ఏమిటి?",
"o": [
"IAMAllowedPrincipals కి ఇంకా resources మీద permissions ఉన్నాయి",
"CloudTrail disable అయి ఉంది",
"Table Parquet",
"Bucket versioned"
],
"e": "Lake Formation అమలు కావడానికి IAMAllowedPrincipals default ని తీసేయండి."
},
"4hyhp4c3ba": {
"q": "Account A లోని customer managed key తో encrypt చేసిన S3 objects ని account B decrypt చేయడానికి ఏమి కావాలి?",
"o": [
"A లోని key policy B ని allow చేయాలి, B IAM policy key మీద kms:Decrypt allow చేయాలి",
"Bucket policy మాత్రమే",
"B IAM policy మాత్రమే",
"ఏమీ అవసరం లేదు; KMS keys public"
],
"e": "Key policy, caller IAM permissions రెండూ allow చేయాలి."
},
"1u0k1h5tdi9": {
"q": "Millions objects ఉన్న S3 workload KMS request limits ని తాకుతోంది. KMS calls ని ఏది తగ్గిస్తుంది?",
"o": [
"S3 Bucket Keys enable చేయడం",
"SSE-C కి మారడం",
"Versioning disable చేయడం",
"Multipart upload వాడటం"
],
"e": "Bucket Keys KMS requests ని భారీగా తగ్గిస్తాయి."
},
"25le80ty1dw": {
"q": "Bucket కి వచ్చే అన్ని requests HTTPS వాడేలా ఎలా బలవంతం చేస్తారు?",
"o": [
"aws:SecureTransport false అయిన requests ని deny చేసే bucket policy",
"Default encryption enable చేయడం",
"SSE-KMS వాడటం",
"Object Lock enable చేయడం"
],
"e": "aws:SecureTransport condition key TLS కాని requests ని గుర్తిస్తుంది."
},
"1dq7ikcqv2d": {
"q": "Envelope encryption లో encrypted object తో పాటు ఏమి store అవుతుంది?",
"o": [
"Encrypted data key",
"Plaintext data key",
"KMS key material",
"ఏమీ కాదు"
],
"e": "Encrypted data key మాత్రమే store అవుతుంది; అవసరమైనప్పుడు KMS దాన్ని decrypt చేస్తుంది."
},
"9ee6fz8wx2": {
"q": "Glue jobs వాడే Redshift password ప్రతి 30 రోజులకు ఆటోమేటిక్‌గా rotate కావాలి. ఏమి వాడాలి?",
"o": [
"Rotation తో AWS Secrets Manager",
"Parameter Store standard parameter",
"Environment variables",
"S3 లో text file"
],
"e": "Secrets Manager built-in function తో Redshift credentials ని rotate చేస్తుంది."
},
"nzqrvu94ff": {
"q": "S3 buckets అంతటా passport numbers వంటి sensitive data ని ఏ service కనుగొంటుంది?",
"e": "Macie sensitive data కోసం S3 ని scan చేస్తుంది."
},
"1aflawrpfyo": {
"q": "Analysts నిజమైన email addresses ఎప్పుడూ చూడకుండా email మీద tables join చేయాలి. ఏ technique సరిపోతుంది?",
"o": [
"Secret salt తో email ని స్థిరంగా hash చేయడం",
"ప్రతి row కి domain తప్ప అన్నిటినీ randomly mask చేయడం",
"Column delete చేయడం",
"ప్రతి row కి వేరే key తో encrypt చేయడం"
],
"e": "స్థిరమైన hashing value ని దాచుతూ join చేయగలిగేలా ఉంచుతుంది."
},
"pm72i3okou": {
"q": "Rotate కాని, కొన్ని encrypt అయిన configuration values ఉంచడానికి చౌకైన చోటు ఏది?",
"e": "Standard parameters ఉచితం; SecureString KMS వాడుతుంది."
},
"14fz8upf5ad": {
"q": "S3 bucket నుంచి ఒక object delete అయింది. CloudTrail Event history ఏమీ చూపించడం లేదు. ఎందుకు?",
"o": [
"S3 object-level actions data events, అవి default గా record కావు",
"CloudTrail EC2 ని మాత్రమే cover చేస్తుంది",
"Bucket versioned కాదు",
"Event history disable అయింది"
],
"e": "Object-level actions capture చేయడానికి trail లేదా event data store మీద data events enable చేయండి."
},
"2g9ocxuq7gl": {
"q": "ప్రతి S3 bucket కి encryption enable అయిందో నిరంతరం check చేసి, compliant కాని buckets ని సరిచేయగల service ఏది?",
"o": [
"Remediation తో AWS Config rules",
"CloudTrail Insights",
"Amazon Macie",
"CloudWatch Logs"
],
"e": "Config resource configuration ని rules తో పోల్చి evaluate చేస్తుంది."
},
"1jjttssv3zg": {
"q": "Glue job logs లో ERROR అనే పదం కనిపిస్తే alarm ఎలా ఇవ్వవచ్చు?",
"o": [
"Log group మీద metric filter create చేసి ఆ metric మీద alarm",
"AWS Config వాడటం",
"CloudTrail Lake వాడటం",
"Macie వాడటం"
],
"e": "Metric filters log patterns ని metrics గా మారుస్తాయి."
},
"2djkaoy0s2i": {
"q": "Delivery తర్వాత log files మార్చబడలేదని ఏ CloudTrail feature నిరూపిస్తుంది?",
"o": [
"Log file integrity validation",
"Insights",
"Event history",
"Data events"
],
"e": "Validation hashes, signatures ఉన్న digest files వాడుతుంది."
},
"23tnvgot2bu": {
"q": "Business analysts business terms ద్వారా datasets search చేసి, owner approve చేసే access request చేయాలి. ఏ service సరిపోతుంది?",
"e": "SageMaker Catalog discovery, subscription, approval workflows అందిస్తుంది."
},
"7d4dswxbw4": {
"q": "SageMaker Catalog లో subscription request approve అయినప్పుడు ఏమి జరుగుతుంది?",
"o": [
"Grants ఆటోమేటిక్‌గా వర్తిస్తాయి, ఉదా: Lake Formation లో",
"Data requester కి email అవుతుంది",
"Table యొక్క కొత్త copy తయారవుతుంది",
"ఏమీ కాదు; access చేతితో set చేయాలి"
],
"e": "Subscription fulfilment అంతర్లీన permissions ని manage చేస్తుంది."
},
"ahh95d8ldr": {
"q": "Data mesh లో ప్రతి dataset ని ఎవరు own చేస్తారు?",
"o": [
"దాన్ని ఉత్పత్తి చేసి అర్థం చేసుకునే domain team",
"ఒక central data team మాత్రమే",
"Cloud provider",
"ప్రతి consumer"
],
"e": "Domains data products ని own చేస్తాయి; governance federated."
},
"1kg2ypzx102": {
"q": "Athena, Spark table schemas ని ఏ catalog నుంచి చదువుతాయి?",
"o": [
"Glue Data Catalog",
"SageMaker Catalog business glossary",
"CloudTrail",
"Macie"
],
"e": "Technical metadata Glue Data Catalog లో ఉంటుంది."
},
"2e1hsx3dcau": {
"q": "Athena వాడే data scientists ssn column లేకుండా, EU rows మాత్రమే customers table లో చూడాలి. EMR వాడే engineers అన్నీ చూడాలి. దీన్ని స్థిరంగా అమలు చేయడానికి అతి తక్కువ effort మార్గం ఏమిటి?",
"o": [
"Data scientists కి grant చేసిన Lake Formation data filter (row filter + column exclusion), engineers కి పూర్తి grant",
"Table యొక్క రెండు copies maintain చేయడం",
"Bucket policies తో వేరే buckets",
"Athena లో మాత్రమే view"
],
"e": "Lake Formation integrated engines అంతటా అవే rules అమలు చేస్తుంది.",
"w": [
"కేంద్రీకృతం, స్థిరం, copies లేవు.",
"Duplicate data, pipelines.",
"Files లోపల rows లేదా columns filter చేయలేదు.",
"ఇతర engines లేదా S3 ద్వారా access ని రక్షించదు."
]
},
"184kz9ldbt6": {
"q": "ఒక company కి 3,000 catalog tables ఉన్నాయి. Access sensitivity classification (public, internal, pii) మీద ఆధారపడాలి. అత్యంత scalable approach ఏమిటి?",
"o": [
"Sensitivity కోసం LF-Tags assign చేసి tag expressions మీద permissions grant చేయడం",
"ప్రతి table ని వ్యక్తిగతంగా grant చేయడం",
"ప్రతి table కి IAM policy రాయడం",
"S3 object tags మాత్రమే వాడటం"
],
"e": "LF-TBAC scale అవుతుంది: కొత్త tables తమ tags ద్వారా access పొందుతాయి.",
"w": [
"Tags తో scale అవుతుంది.",
"Manage చేయలేనిది.",
"Manage చేయలేనిది, fine-grained కాదు.",
"Lake Formation engines అమలు చేయవు."
]
},
"1p7z2d1tbtg": {
"q": "ఒక central account consumer account తో Lake Formation table ని share చేస్తుంది. Consumer analysts Athena లో దాన్ని చూడలేకపోతున్నారు. Consumer admin share ని accept చేశారు. ఏమి missing?",
"o": [
"Consumer catalog లో resource link, దాని మీద (shared table మీద) analysts కి grant",
"Data యొక్క copy",
"S3 bucket ACL",
"కొత్త KMS key"
],
"e": "Consumers locally grant చేసిన resource links ద్వారా shared tables ని access చేస్తారు.",
"w": [
"Setup ని పూర్తి చేస్తుంది.",
"అనవసరం.",
"ACLs mechanism కాదు.",
"ఇక్కడ కారణం కాదు."
]
},
"fw7qvopvs": {
"q": "Lake Formation enable చేశాక కొందరు users కి column పరిమితులు వర్తించడం లేదు. ముందు ఏమి check చేయాలి?",
"o": [
"Database లేదా tables మీద IAMAllowedPrincipals కి ఇంకా permissions ఉన్నాయా",
"S3 versioning on ఉందా",
"Data compress అయిందా",
"Athena engine version"
],
"e": "IAMAllowedPrincipals grants Lake Formation fine-grained control ని bypass చేస్తాయి.",
"w": [
"సాధారణ కారణం.",
"సంబంధం లేదు.",
"సంబంధం లేదు.",
"సంబంధం లేదు."
]
},
"1hzwt6dv293": {
"q": "Lake data యొక్క ప్రతి decryption audit చేయగలగాలని, security team key access ని రద్దు చేయగలగాలని compliance కోరుతోంది. ఏ S3 encryption వాడాలి?",
"o": [
"Customer managed key తో SSE-KMS",
"SSE-S3",
"SSE-C",
"కఠినమైన bucket policy తో encryption లేకుండా"
],
"e": "KMS వాడకం CloudTrail లో log అవుతుంది, key policy ద్వారా నియంత్రించబడుతుంది.",
"w": [
"Audit, నియంత్రణ.",
"ప్రతి వాడకం audit లేదా key నియంత్రణ లేదు.",
"Customer keys manage చేయాలి; KMS audit లేదు.",
"అవసరాన్ని తీర్చదు."
]
},
"1vebl8bcsva": {
"q": "Analytics account Glue job ఇంకో account bucket లోని objects చదువుతున్నప్పుడు AccessDenied వస్తోంది. Bucket policy job role ని allow చేస్తుంది. Objects owner customer managed key తో SSE-KMS వాడతాయి. ఏది సరిచేస్తుంది?",
"o": [
"Key policy లో role ని allow చేయడం (kms:Decrypt), role IAM policy కి ఆ key కోసం kms:Decrypt జోడించడం",
"Bucket ని public చేయడం",
"Job ని Python shell కి మార్చడం",
"Glue crawler జోడించడం"
],
"e": "Cross-account KMS కి key policy, IAM permission రెండూ కావాలి.",
"w": [
"KMS access యొక్క రెండు వైపులా.",
"ప్రమాదకరం, ఇంకా KMS మీద fail అవుతుంది.",
"సంబంధం లేదు.",
"సంబంధం లేదు."
]
},
"1okrn4w3spy": {
"q": "SSE-KMS తో millions చిన్న objects రాయడం KMS నుంచి ThrottlingException, ఎక్కువ KMS ఖర్చుకు కారణమవుతోంది. ఏమి చేయాలి?",
"o": [
"Bucket మీద S3 Bucket Keys enable చేయడం",
"SSE-C కి మారడం",
"DSSE-KMS వాడటం",
"Lambda memory పెంచడం"
],
"e": "Bucket Keys KMS requests ని 99% వరకు తగ్గిస్తాయి.",
"w": [
"తక్కువ KMS calls.",
"అప్పుడు keys ని మీరే manage చేయాలి.",
"రెండు పొరలు: ఎక్కువ KMS పని.",
"సంబంధం లేదు."
]
},
"b75b9i69n2": {
"q": "ఒక నిర్దిష్ట KMS key తో encrypt కాని ఏ upload నైనా, HTTPS కాని ఏ access నైనా bucket కి block చేయాలని security కోరుతోంది. ఏమి జోడించాలి?",
"o": [
"s3:x-amz-server-side-encryption-aws-kms-key-id mismatch, aws:SecureTransport false మీద Deny statements తో bucket policy",
"AWS Config rule మాత్రమే",
"Macie",
"CloudTrail data events"
],
"e": "Bucket policy denies request సమయంలో rules ని అమలు చేస్తాయి.",
"w": [
"ఉల్లంఘనలను నివారిస్తుంది.",
"జరిగిన తర్వాత గుర్తిస్తుంది.",
"Sensitive data కనుగొంటుంది, uploads ని block చేయదు.",
"Record చేస్తుంది, block చేయదు."
]
},
"90ypdjwy9c": {
"q": "Glue jobs RDS database కి connect అవుతాయి. Password scripts లో కనిపించకూడదు, ప్రతి నెల rotate కావాలి. ఏమి వాడాలి?",
"o": [
"Glue connection reference చేసే, rotation తో Secrets Manager secret",
"Parameter Store standard parameter",
"Plain text లో job parameters",
"Script లో environment variables"
],
"e": "Secrets Manager database credentials ని store చేసి rotate చేస్తుంది; Glue connections దాన్ని వాడగలవు.",
"w": [
"సురక్షితం, rotate అవుతుంది.",
"Rotation లేదు.",
"Console, logs లో కనిపిస్తుంది.",
"Code లో store అవుతుంది."
]
},
"1zm8l3yf7jb": {
"q": "400 S3 buckets లో ఏవి passport numbers వంటి personal data కలిగి ఉన్నాయో company కనుక్కోవాలి, కొత్త findings కనిపించినప్పుడు alert కావాలి. ఏమి వాడాలి?",
"o": [
"EventBridge కి findings తో Amazon Macie automated sensitive data discovery",
"AWS Config",
"Glue crawlers",
"IAM Access Analyzer"
],
"e": "Macie S3 లో sensitive data కనుగొని findings publish చేస్తుంది.",
"w": [
"దీని కోసమే నిర్మించబడింది.",
"Configuration check చేస్తుంది, contents కాదు.",
"Schemas ని ఊహిస్తుంది, sensitivity కాదు.",
"బయటి access కనుగొంటుంది, PII కాదు."
]
},
"2a1fungm3wm": {
"q": "Analysts తో share చేసిన dataset లో customer emails ఉన్నాయి. Analysts distinct customers లెక్కించి email మీద datasets join చేయాలి, కానీ నిజమైన addresses చూడకూడదు. ETL ఏమి చేయాలి?",
"o": [
"Email ని salted hash తో మార్చడం (datasets అంతటా స్థిరంగా)",
"Email column తీసేయడం",
"ప్రతి row కి emails ని randomly mask చేయడం",
"ప్రతి run కి కొత్త random key తో encrypt చేయడం"
],
"e": "స్థిరమైన hashing joins, distinct counts పని చేసేలా ఉంచుతుంది.",
"w": [
"దాగి ఉంటుంది కానీ join చేయవచ్చు.",
"Join లేదా count చేయలేము.",
"Joins ని పాడు చేస్తుంది.",
"Runs మధ్య values మారతాయి; joins పాడవుతాయి."
]
},
"ls0q0p12ng": {
"q": "రెండు నెలల క్రితం bucket policy ని ఎవరు మార్చారని auditor అడుగుతున్నారు. జవాబు ఎక్కడ ఉంది?",
"o": [
"CloudTrail management events (S3 లో trail లేదా CloudTrail Lake), లేదా bucket కోసం Config history",
"CloudWatch metrics",
"Macie findings",
"S3 server access logs మాత్రమే"
],
"e": "CloudTrail PutBucketPolicy calls ని record చేస్తుంది; Config కాలక్రమంలో configuration చూపిస్తుంది.",
"w": [
"ఎవరు, ఎప్పుడు చూపిస్తుంది.",
"API history లేదు.",
"Sensitive data మాత్రమే.",
"Caller identity ని ఉపయోగకరమైన రూపంలో ఇవ్వకపోవచ్చు, ముందే enable చేయాలి."
]
},
"qyy7li7w3o": {
"q": "Organization లోని ఏ S3 bucket అయినా unencrypted లేదా public అయినప్పుడు team కి తెలియాలి, ఆటోమేటిక్‌గా సరిచేయాలి. ఏది ఉత్తమంగా సరిపోతుంది?",
"o": [
"Accounts అంతటా aggregate చేసిన, automatic remediation తో AWS Config managed rules",
"CloudTrail Event history",
"నెలకు ఒకసారి Athena queries",
"ప్రతి గంట ప్రతి bucket ని poll చేసే Lambda"
],
"e": "Config నిరంతరం evaluate చేసి remediate చేయగలదు.",
"w": [
"నిరంతర compliance, పరిష్కారాలు.",
"Compliance checks లేవు.",
"చాలా నెమ్మది.",
"Config భర్తీ చేసే custom code."
]
},
"1wmkrqrxgkz": {
"q": "Glue job logs లో 'DataQualityFailure' అనే పదం కనిపిస్తే team కి alert రావాలి. అత్యంత సులభమైన solution ఏమిటి?",
"o": [
"Job log group మీద SNS కి alarm తో CloudWatch Logs metric filter",
"AWS Config rule",
"CloudTrail Insights",
"Macie custom identifier"
],
"e": "Metric filters log patterns ని alarm చేయగల metrics గా మారుస్తాయి.",
"w": [
"సులభం, నేరుగా.",
"Log content కోసం కాదు.",
"API anomalies కోసం.",
"S3 content కోసం."
]
},
"9qxm0n1op7": {
"q": "చాలా business units ఒకరి datasets ని ఒకరు business terms లో కనుగొని, access request చేసి, approve అయిన requests ఆటోమేటిక్‌గా Lake Formation grants గా మారాలి. ఏమి వాడాలి?",
"o": [
"Subscription workflows తో Amazon SageMaker Catalog (DataZone)",
"Tables యొక్క shared spreadsheet",
"Glue crawlers",
"IAM Identity Center మాత్రమే"
],
"e": "SageMaker Catalog discovery, approval, automatic fulfilment అందిస్తుంది.",
"w": [
"దీని కోసమే నిర్మించబడింది.",
"Manual, తప్పులు జరిగే అవకాశం.",
"Technical metadata మాత్రమే.",
"Identity, catalog లేదా access workflow కాదు."
]
}
}
