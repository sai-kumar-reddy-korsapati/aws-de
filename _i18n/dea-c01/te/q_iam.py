# Telugu quiz text for section iam
Q = {
"1ilmu0hawbi": {
"q": "ఒక Glue job S3 నుంచి files చదవాలి. దానికి access ఇవ్వడానికి సూచించిన మార్గం ఏమిటి?",
"o": [
"Script లో IAM user access keys పెట్టడం",
"S3 permissions ఉన్న IAM role ని job కి attach చేయడం",
"Root user keys వాడటం",
"Bucket ని public చేయడం"
],
"e": "Services ఎప్పుడూ roles వాడాలి. Role temporary credentials ఇస్తుంది, code లో రహస్యం ఏదీ store కాదు."
},
"mrqorzr7b2": {
"q": "ఏ identity AWS STS నుంచి temporary credentials పొందుతుంది?",
"o": [
"IAM group",
"IAM role",
"Root user",
"ప్రతి IAM user"
],
"e": "Role ని assume చేస్తే STS (Security Token Service) నుంచి temporary credentials వస్తాయి."
},
"1howouszd7r": {
"q": "Root user తో ఏం చేయాలి?",
"o": [
"రోజువారీ admin పనికి వాడటం",
"Team తో share చేయడం",
"MFA on చేసి, దాన్ని తప్పనిసరి చేసే కొన్ని పనులకు మాత్రమే వాడటం",
"దాన్ని delete చేయడం"
],
"e": "Root user అన్నీ చేయగలదు. MFA తో రక్షించి రోజువారీ పనికి ఇతర identities వాడండి."
},
"1cl8r15wtib": {
"q": "“మీరు ఎవరో నిరూపించడం” ని ఏమంటారు:",
"e": "Authentication identity ని నిరూపిస్తుంది. Authorisation ఆ identity ఏం చేయవచ్చో నిర్ణయిస్తుంది."
},
"19jd9vgcfbn": {
"q": "ఏ policy element resource-based policies లో మాత్రమే కనిపిస్తుంది?",
"e": "Resource-based policies ఒక Principal (access ఎవరికి) ని పేర్కొంటాయి. Identity-based policies కి అది అవసరం లేదు, ఎందుకంటే అవి attach అయిన identity నే principal."
},
"cwsp874rc1": {
"q": "ఒక role మీద permissions boundary S3 actions ని మాత్రమే అనుమతిస్తుంది. Role సొంత policy S3, Glue actions ని అనుమతిస్తుంది. Role ఏం చేయగలదు?",
"o": [
"S3, Glue",
"S3 మాత్రమే",
"Glue మాత్రమే",
"ఏమీ కాదు"
],
"e": "రెండూ అనుమతించేది మాత్రమే role చేయగలదు: boundary, policy ల overlap, అంటే S3."
},
"1vc0xxj7vos": {
"q": "HTTPS వాడని ఏ request నైనా bucket తిరస్కరించేలా ఎలా చేస్తారు?",
"o": [
"aws:SecureTransport false అయిన requests ని deny చేసే bucket policy",
"Versioning on చేయడం",
"S3 gateway endpoint వాడటం",
"IAM group వాడటం"
],
"e": "aws:SecureTransport = false condition తో Deny encrypt కాని requests ని block చేస్తుంది."
},
"vk8o2okoi3": {
"q": "Action \"s3:Get*\" దేనికి match అవుతుంది?",
"o": [
"s3:GetObject మాత్రమే",
"Get తో మొదలయ్యే పేరున్న ప్రతి S3 action",
"అన్ని S3 actions",
"ప్రతి service లోని అన్ని actions"
],
"e": "* పేరు మిగతా భాగానికి match అయ్యే wildcard, కాబట్టి Get తో మొదలయ్యే ప్రతి S3 action."
},
"2f88m43id6f": {
"q": "ఒక role policy bucket మీద s3:* ని అనుమతిస్తుంది. Bucket policy లో ఆ role కి s3:DeleteObject కి explicit Deny ఉంది. Role ఒక file ని delete చేసినప్పుడు ఏమవుతుంది?",
"o": [
"Allowed, ఎందుకంటే role policy గెలుస్తుంది",
"Denied, ఎందుకంటే explicit Deny ఎప్పుడూ గెలుస్తుంది",
"MFA తో మాత్రమే allowed",
"Region మీద ఆధారపడుతుంది"
],
"e": "వర్తించే ఏ policy లోనైనా explicit Deny ప్రతి Allow ని override చేస్తుంది."
},
"1ywqig3lhd5": {
"q": "Account A bucket policy account B ని objects చదవనిస్తుంది. Account B లోని role సొంత policy లో S3 permissions లేవు. అది objects చదవగలదా?",
"o": [
"అవును",
"కాదు: accounts మధ్య bucket policy, B సొంత IAM policy రెండూ అనుమతించాలి",
"Console ద్వారా మాత్రమే",
"Bucket public అయితే మాత్రమే"
],
"e": "Cross-account access కి resource policy, caller identity policy రెండూ action ని అనుమతించాలి."
},
"vtq486hdh8": {
"q": "ఒక user కి ఏ policy glue:DeleteTable ని ప్రస్తావించదు. వారు ప్రయత్నిస్తే ఏమవుతుంది?",
"o": [
"Default గా allowed",
"Implicit deny వల్ల denied",
"Explicit deny వల్ల denied",
"Group లో ఉంటే allowed"
],
"e": "ఏదైనా అనుమతించకపోతే అన్నీ deny. Action ని ప్రస్తావించే policy లేకపోతే అది implicit deny."
},
"2e1fxr7eqmk": {
"q": "Execution role తో Lambda function create చేస్తున్నప్పుడు ఒక developer కి iam:PassRole కి AccessDenied వస్తోంది. Least-privilege పరిష్కారం ఏమిటి?",
"o": [
"Developer కి AdministratorAccess ఇవ్వడం",
"ఆ execution role ARN మీద మాత్రమే iam:PassRole అనుమతించడం",
"Execution role తీసేయడం",
"Root user వాడటం"
],
"e": "ఆ ఒక్క role ARN కి పరిమితమైన PassRole సమస్యను సరిచేసే అతి చిన్న permission."
},
"u04douca74": {
"q": "Role మీద ఏ policy దాన్ని ఎవరు assume చేయగలరో నిర్ణయిస్తుంది?",
"e": "Trust policy role మీద sts:AssumeRole call చేయడానికి అనుమతి ఉన్న principals ని పేర్కొంటుంది."
},
"1b14agzoqja": {
"q": "Account B లోని analysts కి account A లోని చాలా buckets, Glue tables కి read access కావాలి. Manage చేయడానికి ఏ పద్ధతి అత్యంత సులభం?",
"o": [
"ప్రతి రాత్రి data ని account B కి copy చేయడం",
"అవసరమైన read permissions తో account B ని నమ్మే account A లోని role",
"ప్రతి analyst కి account A లో IAM user",
"Buckets ని public చేయడం"
],
"e": "ఒక cross-account role temporary credentials వాడి చాలా resources కి access ని ఒకే చోట manage చేయనిస్తుంది."
},
"17ey8ttvsgj": {
"q": "ఒక company కి 200 project teams ఉన్నాయి, ప్రతిదానికి కొత్త policy రాయకుండా ఉండాలనుకుంటోంది. ఏమి వాడాలి?",
"o": [
"ప్రతి team కి ఒక IAM user",
"Tags తో attribute-based access control (ABAC)",
"ప్రతి user మీద inline policies",
"Root user"
],
"e": "ABAC ఒకే policy తో ప్రజలు, resources మీద tags పోల్చనిస్తుంది, కాబట్టి కొత్త projects కి tags మాత్రమే కావాలి."
},
"798hjoklgd": {
"q": "s3://lake/curated/ కింద files మాత్రమే చదివే job కి ఏ policy least privilege పాటిస్తుంది?",
"e": "ఖచ్చితమైన folder మీద ఖచ్చితమైన action అదే least privilege."
},
"2597475e0zj": {
"q": "ఒక role యొక్క నిజమైన activity నుంచి least-privilege policy generate చేయగల tool ఏది?",
"e": "IAM Access Analyzer CloudTrail activity నుంచి policy build చేయగలదు, account బయట share చేసిన resources ని కూడా గుర్తిస్తుంది."
},
"v55ev2bv1v": {
"q": "ఒక developer S3 చదవడానికి Glue script లో IAM user access keys ని hard-code చేశారు. ఉత్తమ పరిష్కారం ఏమిటి?",
"o": [
"Keys తీసేసి Glue job కి అవసరమైన S3 permissions ఉన్న IAM role ఇవ్వడం",
"ప్రతి నెల keys rotate చేయడం",
"Keys ని script లో comment లోకి తరలించడం",
"Keys అవసరం లేకుండా bucket ని public చేయడం"
],
"e": "Roles services కి temporary credentials ఇస్తాయి, కాబట్టి code లో రహస్యం ఏదీ store కాదు.",
"w": [
"Code లో secrets లేవు, credentials automatic గా expire అవుతాయి.",
"Rotation ఇంకా దీర్ఘకాల keys ని code లోనే ఉంచుతుంది.",
"Comments కూడా code లోనే ఉంటాయి.",
"Public bucket data ని అందరికీ బహిర్గతం చేస్తుంది."
]
},
"m7big7uldi": {
"q": "Account B లోని role account A లోని bucket objects చదవాలి. Objects account A లోని customer managed KMS key తో encrypt అయ్యాయి. ఏ మూడు కావాలి?",
"o": [
"Role చదవడానికి అనుమతించే account A లోని bucket policy",
"s3:GetObject, kms:Decrypt ని అనుమతించే account B లోని role మీద policy",
"Decryption కి account B దాన్ని వాడనిచ్చే KMS key మీద key policy",
"Bucket ని public చేయడం",
"Account A root user credentials share చేయడం"
],
"e": "Cross-account access కి రెండు వైపులా permission కావాలి, customer managed KMS key కి దాని సొంత key policy permission కూడా కావాలి.",
"w": [
"Resource వైపు.",
"Caller వైపు.",
"Key access లేకుండా objects decrypt కావు.",
"ఎప్పుడూ అవసరం లేదు, data ని బహిర్గతం చేస్తుంది.",
"Root credentials ఎప్పుడూ share చేయకండి."
]
},
"1cbwo9n9j5y": {
"q": "ఒక engineer Glue jobs create చేయగలరు కానీ job role ఎంచుకునేటప్పుడు “not authorized to perform iam:PassRole” వస్తోంది. Least-privilege పరిష్కారం ఏమిటి?",
"o": [
"ఆ నిర్దిష్ట role ARN మీద iam:PassRole అనుమతించడం",
"Engineer కి AdministratorAccess attach చేయడం",
"అన్ని resources మీద iam:* అనుమతించడం",
"Role లేకుండా job నడవనివ్వడం"
],
"e": "ఒక role ARN మీద PassRole engineer ఆ role ని మాత్రమే attach చేయనిస్తుంది.",
"w": [
"సరిగ్గా అవసరమైన permission.",
"అవసరానికి చాలా ఎక్కువ.",
"అవసరానికి చాలా ఎక్కువ, శక్తివంతమైన roles create చేయనిస్తుంది.",
"Glue jobs కి role తప్పనిసరి."
]
},
"vfyzs2u2xo": {
"q": "ఒక role identity policy s3:* ని అనుమతిస్తుంది. దాని permissions boundary s3:GetObject ని మాత్రమే అనుమతిస్తుంది. SCP అన్నిటినీ అనుమతిస్తుంది, bucket policy role గురించి ఏమీ చెప్పదు. Role objects upload (s3:PutObject) చేయగలదా?",
"o": [
"కాదు, ఎందుకంటే boundary PutObject ని అనుమతించదు",
"అవును, ఎందుకంటే identity policy s3:* ని అనుమతిస్తుంది",
"అవును, ఎందుకంటే SCP అన్నిటినీ అనుమతిస్తుంది",
"MFA వాడితే మాత్రమే"
],
"e": "Identity policy, boundary రెండూ అనుమతించేది మాత్రమే role చేయగలదు: GetObject.",
"w": [
"Boundary role ని పరిమితం చేస్తుంది.",
"Boundary ఇంకా పరిమితం చేస్తుంది.",
"SCPs పరిమితం మాత్రమే చేస్తాయి; ఎప్పుడూ ఇవ్వవు, boundary ఇంకా వర్తిస్తుంది.",
"MFA ఈ policies లో భాగం కాదు."
]
},
"f651ehx1n6": {
"q": "ఒక bucket policy aws:SecureTransport false అయినప్పుడు అన్ని actions ని deny చేస్తుంది. ఒక script సాధారణ HTTP మీద file upload చేస్తుంది. ఏమవుతుంది?",
"o": [
"Deny అవుతుంది, ఎందుకంటే explicit Deny match అవుతుంది",
"Script role PutObject ని అనుమతిస్తే allowed",
"Allowed, కానీ file encrypt కాదు",
"Allowed, S3 దాన్ని HTTPS కి upgrade చేస్తుంది"
],
"e": "Explicit Deny ప్రతి Allow ని override చేస్తుంది.",
"w": [
"Deny గెలుస్తుంది.",
"ఏ Allow explicit Deny ని override చేయలేదు.",
"Request తిరస్కరించబడుతుంది, store కాదు.",
"S3 request ని upgrade చేయదు; policy దాన్ని block చేస్తుంది."
]
},
"13of336vqqw": {
"q": "ఒక company కి 300 project teams ఉన్నాయి. ప్రతి team తన project S3 prefixes, Glue tables ని మాత్రమే access చేయవచ్చు, ప్రతి వారం కొత్త projects మొదలవుతాయి. ఏ పద్ధతికి అతి తక్కువ policy మార్పులు కావాలి?",
"o": [
"ప్రజలు, resources కి వారి project tag వేసి tags పోల్చే ఒకే policy వాడటం (ABAC)",
"ప్రతి project కి వేరే IAM policy రాయడం",
"Inline policies తో ప్రతి team కి ఒక IAM user create చేయడం",
"అందరికీ అన్నిటికీ read access ఇవ్వడం"
],
"e": "ABAC తో కొత్త project కి tags మాత్రమే కావాలి; ఒకే policy అలాగే ఉంటుంది.",
"w": [
"ఒక policy, మిగతాది tags చేస్తాయి.",
"రాయడానికి, maintain చేయడానికి వందల policies.",
"దీర్ఘకాల users, ప్రతి team policies manage చేయడం అత్యంత కష్టం.",
"అది least privilege ని ఉల్లంఘిస్తుంది."
]
},
"m9xbvf0mx9": {
"q": "ఒక job s3://lake/clean/ కింద కొత్త files మాత్రమే రాయాలి. ఏ permission least privilege పాటిస్తుంది?",
"e": "అవసరమైన action మాత్రమే, అవసరమైన prefix మీద మాత్రమే.",
"w": [
"Job కి సరిగ్గా కావలసినది.",
"మొత్తం bucket మీద ప్రతి action.",
"ప్రతి bucket కి writes.",
"Delete చేయడం అవసరం లేదు."
]
},
"7b9dicrjgd": {
"q": "ఒక role s3://reports/2026/ లోని objects చదవగలదు కానీ ఆ folder ని list చేయడం fail అవుతుంది. దాని policy arn:aws:s3:::reports/* మీద s3:ListBucket ని అనుమతిస్తుంది. తప్పేమిటి?",
"o": [
"ListBucket bucket మీద పని చేస్తుంది, కాబట్టి resource arn:aws:s3:::reports అయి ఉండాలి",
"ListBucket కి ARN లో Region కావాలి",
"Role కి s3:PutObject కూడా కావాలి",
"Listing కి bucket public అయి ఉండాలి"
],
"e": "Bucket actions bucket ARN వాడతాయి; object actions bucket/* వాడతాయి.",
"w": [
"/* లేకుండా bucket ARN.",
"S3 ARNs కి Region ఉండదు.",
"List చేయడానికి రాయడం అవసరం లేదు.",
"సాధారణ IAM permissions తో listing పని చేస్తుంది."
]
},
"13lgbuinzof": {
"q": "ఒక Step Functions state machine తన execution role ని assume చేయలేక fail అవుతోంది. Role permissions policy సరైనది. ముందు ఏమి check చేయాలి?",
"o": [
"Role trust policy states.amazonaws.com service ని అనుమతిస్తుందో",
"S3 bucket policy",
"Subnet మీద NACL",
"Glue job bookmarks"
],
"e": "Role ని ఎవరు assume చేయవచ్చో role trust policy నియంత్రిస్తుంది.",
"w": [
"Role ని ఎవరు assume చేయగలరో trust policy నిర్ణయిస్తుంది.",
"Bucket policies role assume చేయడాన్ని ప్రభావితం చేయవు.",
"NACLs network traffic ని filter చేస్తాయి, IAM ని కాదు.",
"Roles assume చేయడంతో సంబంధం లేదు."
]
},
"12r5x8uf2di": {
"q": "ఒక partner application partner సొంత AWS account లో నడుస్తుంది, మీ bucket లోని ఒక prefix కి files upload చేయాలి. అత్యంత సురక్షితమైన పద్ధతి ఏమిటి?",
"o": [
"Partner account ని నమ్మి ఆ prefix మీద మాత్రమే PutObject ని అనుమతించే మీ account లోని role",
"Partner కి email చేసిన దీర్ఘకాల keys ఉన్న IAM user",
"Bucket మీద public writes అనుమతించడం",
"మీ root user credentials share చేయడం"
],
"e": "Cross-account role మీరు నియంత్రించే ఇరుకైన permissions తో temporary credentials ఇస్తుంది.",
"w": [
"Temporary credentials, ఇరుకైన పరిధి.",
"దీర్ఘకాల keys leak అవ్వవచ్చు, manage చేయడం కష్టం.",
"ఎవరైనా bucket కి రాయగలరు.",
"Root credentials ఎప్పుడూ share చేయకండి."
]
},
"1yplis41eo5": {
"q": "ఒక company తన 40 accounts లో దేనిలోనూ administrators తో సహా ఎవరూ ap-south-1 బయట resources create చేయకుండా చూసుకోవాలి. దీన్ని ఏది అమలు చేస్తుంది?",
"o": [
"aws:RequestedRegion ap-south-1 కాకపోతే actions ని deny చేసే AWS Organizations లోని SCP",
"ప్రతి user మీద IAM policy",
"ప్రతి VPC లో NACL",
"AWS Budgets alerts"
],
"e": "SCPs అవి వర్తించే accounts లోని ప్రతి user, role కి గరిష్ట permissions నిర్ణయిస్తాయి.",
"w": [
"Admins తో సహా ఆ accounts లోని అందరికీ వర్తిస్తుంది.",
"Admins తమ సొంత IAM policies మార్చగలరు.",
"NACLs network traffic ని filter చేస్తాయి, API calls ని కాదు.",
"Budgets ఖర్చు మీద alert చేస్తాయి; actions ని block చేయవు."
]
},
"2abrxibsw3h": {
"q": "Team leads తమ Glue jobs కోసం IAM roles create చేయవచ్చు, కానీ వారు create చేసే ఏ role కీ S3, Glue permissions కంటే ఎక్కువ రాకూడదు. ఏమి వాడాలి?",
"o": [
"వారు create చేసే roles మీద S3, Glue ని మాత్రమే అనుమతించే permissions boundary తప్పనిసరి చేయడం",
"Team leads కి AdministratorAccess ఇచ్చి నమ్మడం",
"S3 bucket policy",
"Security group"
],
"e": "Permissions boundaries ఒక role ఎప్పుడైనా చేయగలదాన్ని పరిమితం చేస్తాయి, ఇది role creation ని delegate చేయడం సురక్షితం చేస్తుంది.",
"w": [
"వారు create చేసే ప్రతి role మీద కఠినమైన పైకప్పు.",
"అసలు guardrail లేదు.",
"Bucket policy ఒక bucket ని మాత్రమే నియంత్రిస్తుంది.",
"Security groups network firewalls."
]
},
"1ta4s3lynqa": {
"q": "ఎక్కడా ఏ policy ఒక user కి athena:StartQueryExecution ని ప్రస్తావించదు. వారు query నడిపితే ఏమవుతుంది?",
"o": [
"Implicit deny వల్ల denied",
"ఏదీ deny చేయనందున allowed",
"Read-only queries కి allowed",
"Explicit deny వల్ల denied"
],
"e": "ఏదైనా policy అనుమతించకపోతే అన్నీ deny.",
"w": [
"Allow లేదంటే access లేదు.",
"Deny లేకపోవడం Allow కాదు.",
"అలాంటి మినహాయింపు లేదు.",
"ఏ policy Deny అనదు, కాబట్టి deny implicit."
]
},
"224pledv9wi": {
"q": "ఒక AWS account లో bucket policy ఒక role ని objects చదవనిస్తుంది. Role సొంత policies S3 గురించి ఏమీ చెప్పవు. Role objects చదవగలదా?",
"o": [
"అవును: ఒక account లోపల resource policy లో Allow సరిపోతుంది",
"కాదు: role identity policy కూడా అనుమతించాలి",
"కాదు: bucket policies ఇతర accounts కి మాత్రమే వర్తిస్తాయి",
"Bucket public అయితే మాత్రమే"
],
"e": "అదే account లోపల ఏ వైపు Allow అయినా సరిపోతుంది, Deny లేదా KMS key policy అడ్డుపడకపోతే.",
"w": [
"ఒక account లో ఏ వైపు Allow అయినా సరిపోతుంది.",
"అది cross-account access rule.",
"Bucket policies అదే account లోని principals కీ వర్తిస్తాయి.",
"Public access అవసరం లేదు."
]
},
"24o2bsmhgmj": {
"q": "ఏ రకం policy లో Principal element ఉంటుంది?",
"o": [
"S3 bucket policy వంటి resource-based policy",
"Role కి attach చేసిన identity-based policy",
"Permissions boundary",
"User మీద inline policy"
],
"e": "Resource-based policies అవి ఎవరికి వర్తిస్తాయో చెప్పాలి.",
"w": [
"Access ఎవరికో పేర్కొంటుంది.",
"అది attach అయిన identity నే principal, కాబట్టి ఏదీ రాయరు.",
"Boundaries identity కి attach అవుతాయి, Principal ఉండదు.",
"Inline identity policies కి Principal ఉండదు."
]
},
"1fqf1cgec1z": {
"q": "AWS account root user కి ఏ పద్ధతి సరైనది?",
"o": [
"MFA on చేసి, access keys create చేయకుండా, అవసరమైన కొన్ని పనులకు మాత్రమే వాడటం",
"ప్రతి రోజు admin పనికి వాడటం",
"Automation scripts కోసం access keys create చేయడం",
"Team lead తో password share చేయడం"
],
"e": "IAM policies root user ని పరిమితం చేయలేవు, కాబట్టి దాన్ని lock చేయాలి.",
"w": [
"Lock చేసి, అరుదుగా వాడటం.",
"రోజువారీ పనికి ఇతర identities వాడండి.",
"Root access keys పెద్ద ప్రమాదం.",
"Root credentials ఎప్పుడూ share చేయకండి."
]
},
"1k0gzjzqafy": {
"q": "200 analysts వారి కోసం IAM users create చేయకుండా, తమ company login తో AWS లోకి sign in అవ్వాలి. ఏమి వాడాలి?",
"o": [
"AWS IAM Identity Center (single sign-on)",
"అన్ని analysts కి ఒక shared IAM user",
"ప్రతి analyst కి ఒక IAM group",
"MFA తో root user"
],
"e": "Identity Center company directory కి connect అయి ప్రజలకు temporary role credentials ఇస్తుంది.",
"w": [
"Company login, temporary credentials.",
"Shared users జవాబుదారీతనాన్ని, least privilege ని ఉల్లంఘిస్తాయి.",
"Groups IAM users ని ఉంచుతాయి, company వాటిని నివారించాలనుకుంటోంది.",
"Root ఎప్పుడూ share చేయకూడదు."
]
},
"zei7dp0w0z": {
"q": "SSE-KMS encryption request చేయని ఏ upload నైనా bucket తిరస్కరించాలి. ఏమి జోడించాలి?",
"o": [
"s3:x-amz-server-side-encryption aws:kms కాకపోతే s3:PutObject ని deny చేసే bucket policy",
"Lifecycle rule",
"IAM group",
"S3 versioning"
],
"e": "Condition key తో Deny rule పాటించని requests ని bucket తిరస్కరించనిస్తుంది.",
"w": [
"KMS కాని uploads ని తిరస్కరిస్తుంది.",
"Lifecycle rules objects ని తరలిస్తాయి లేదా delete చేస్తాయి; uploads ని check చేయవు.",
"Groups requests మీద conditions పెట్టవు.",
"Versioning పాత versions ఉంచుతుంది."
]
},
"27n1vsnmr2q": {
"q": "Organization బయటి principals తో share చేసిన buckets, KMS keys, roles list ని security కోరుతోంది. ఏ tool ఎక్కువగా సహాయపడుతుంది?",
"o": [
"IAM Access Analyzer",
"Amazon Inspector",
"AWS Budgets",
"S3 Transfer Acceleration"
],
"e": "Access Analyzer resource policies ని review చేసి మీ నమ్మక పరిధి బయట share చేసిన ఏదైనా report చేస్తుంది.",
"w": [
"బయటి access కనుక్కుంటుంది.",
"Inspector software vulnerabilities కోసం workloads ని scan చేస్తుంది.",
"Budgets ఖర్చుని track చేస్తాయి.",
"Transfer Acceleration uploads ని వేగం చేస్తుంది."
]
},
"1fbllp70av": {
"q": "ఒక data team private subnet లో S3 నుంచి చదివే రాత్రిపూట EMR job నడుపుతుంది. NAT Gateway bill ఎక్కువగా ఉంది. ఏది ఖర్చుని అత్యధికంగా తగ్గిస్తుంది?",
"o": [
"EMR ని public subnet కి తరలించడం",
"S3 gateway endpoint జోడించడం",
"పెద్ద servers వాడటం",
"Multi-AZ on చేయడం"
],
"e": "NAT Gateway ద్వారా S3 traffic కి ప్రతి GB కి charge. Gateway endpoint ఉచితం, traffic ని private గా ఉంచుతుంది."
},
"15pntpbrt9s": {
"q": "ఒక Lambda function వేరే AWS account లోని Secrets Manager లో store చేసిన secret చదవాలి. ఏమి తప్పనిసరి? (రెండు ఎంచుకోండి)",
"o": [
"Lambda role ని అనుమతించే secret మీద resource policy",
"secretsmanager:GetSecretValue ని అనుమతించే Lambda role మీద policy",
"Secret ని public చేయడం",
"Root user keys",
"NAT Gateway"
],
"e": "Accounts మధ్య resource policy, caller సొంత policy రెండూ అనుమతించాలి. (Customer-managed KMS key secret ని encrypt చేస్తే, key policy కూడా అనుమతించాలి.)"
},
"220uok82du5": {
"q": "Shared responsibility model ప్రకారం Glue వాడుతున్నప్పుడు AWS ఏమి secure చేస్తుంది?",
"o": [
"Glue job IAM role",
"Glue jobs నడిపే servers",
"Job output కోసం encryption settings",
"S3 bucket policy"
],
"e": "Glue నడిపే infrastructure ని AWS secure చేస్తుంది. Roles, encryption settings, bucket policies మీవి."
},
"1zl0o1tqphr": {
"q": "ఒక role policy అన్ని resources మీద s3:GetObject ని అనుమతిస్తుంది. Account మీద SCP అన్ని S3 actions ని deny చేస్తుంది. ఫలితం?",
"o": [
"Allowed",
"Denied",
"Root user కి మాత్రమే allowed",
"ఒక Region లో allowed"
],
"e": "SCP (Service Control Policy) account లో ఎవరైనా ఏం చేయగలరో పరిమితం చేస్తుంది. దాని deny role Allow ని override చేస్తుంది."
},
"1j75342aqn1": {
"q": "NACLs గురించి ఏ statement సరైనది?",
"o": [
"అవి stateful",
"వ్యక్తిగత servers ని రక్షిస్తాయి",
"Rules number క్రమంలో check అవుతాయి, traffic ని deny చేయగలవు",
"Security groups ని source గా వాడగలవు"
],
"e": "NACLs (Network Access Control Lists) stateless, మొత్తం subnets ని రక్షిస్తాయి, numbered rules వాడతాయి, deny support చేస్తాయి."
},
"1zu8xibcu1p": {
"q": "Redshift cluster COPY తో S3 నుంచి files load చేయనివ్వడానికి ఉత్తమ మార్గం ఏమిటి?",
"o": [
"COPY command లో IAM user keys పెట్టడం",
"Cluster కి IAM role attach చేసి COPY లో దాని పేరు చెప్పడం",
"Bucket ని public చేయడం",
"Root user వాడటం"
],
"e": "COPY cluster తో అనుబంధించిన IAM role వాడుతుంది. Commands లో keys పెట్టడం నివారించండి."
},
"cafh0le1v4": {
"q": "ఒక company తన ఏ account లోనూ ap-south-1 బయట resources ఎప్పుడూ create కాకుండా చూసుకోవాలి. దీన్ని ఏది అమలు చేస్తుంది?",
"o": [
"IAM group",
"aws:RequestedRegion ap-south-1 కాని actions ని deny చేసే SCP",
"NACL",
"Security group"
],
"e": "SCPs అవి attach అయిన accounts లోని admins తో సహా ప్రతి user, role కి వర్తిస్తాయి."
},
"av0fnnndp9": {
"q": "Glue ETL వాడే production RDS database ఎక్కడ ఉంచాలి?",
"o": [
"Public IP తో public subnet",
"Glue connection ని అనుమతించే security group తో private subnet",
"Edge location",
"ఏ subnet అయినా; security groups ముఖ్యం కాదు"
],
"e": "Databases private subnets లోకి వెళ్తాయి, ఎవరు connect అవ్వగలరో security groups ఖచ్చితంగా నిర్ణయిస్తాయి."
},
"940vc7jma4": {
"q": "Database queries server ని చేరుతున్నాయి, కానీ replies clients కి తిరిగి రావడం లేదు. Security group సరైనది. అత్యంత సంభావ్య కారణం ఏమిటి?",
"o": [
"Subnet custom NACL లో ephemeral ports 1024–65535 కి outbound rule లేదు",
"Security group stateless",
"IAM role లేదు",
"Bucket policy access ని deny చేస్తోంది"
],
"e": "NACLs stateless, కాబట్టి replies కి సొంత outbound rule కావాలి. Security groups stateful, replies ని automatic గా అనుమతిస్తాయి."
},
"1dur66hdbzr": {
"q": "Glue job create చేయడం “not authorized to perform iam:PassRole” తో fail అవుతోంది. ఏమి లేదు?",
"o": [
"glue:CreateJob",
"User కి job role మీద iam:PassRole",
"NAT Gateway",
"S3 endpoint"
],
"e": "ఒక service కి role attach చేయడానికి ఆ role మీద iam:PassRole కావాలి."
}
}
