# Telugu quiz text for section net
Q = {
"1o43pdi9rjf": {
"q": "ఏ CIDR range లో అత్యధిక IP addresses ఉన్నాయి?",
"e": "Slash తర్వాత చిన్న number అంటే పెద్ద range. /16 అంటే 65,536 addresses; /24 అంటే 256; /28 అంటే 16; /32 అంటే ఒక address."
},
"27bksiu3hsb": {
"q": "ఒక application PostgreSQL database ని చేరాలి. Database వైపు ఏ port open గా ఉండాలి?",
"e": "PostgreSQL 5432 మీద వింటుంది. 5439 Redshift, 443 HTTPS, 22 SSH."
},
"8svtblctm2": {
"q": "Firewall rule లో 0.0.0.0/0 అంటే ఏమిటి?",
"o": [
"ఏ addresses కాదు",
"Private addresses మాత్రమే",
"ఏ IP address అయినా",
"AWS addresses మాత్రమే"
],
"e": "0.0.0.0/0 ప్రతి IP address కి match అవుతుంది. Inbound rule లో source గా అంటే internet లో ఎవరైనా."
},
"5oem9yiw63": {
"q": "Database అడిగిన application కి query results తిరిగి పంపుతుంది. Database దృష్టిలో ఈ reply:",
"o": [
"Inbound traffic",
"Outbound traffic",
"Traffic కాదు",
"DNS traffic"
],
"e": "Request లోపలికి వచ్చింది (inbound). Reply database నుంచి బయలుదేరుతుంది, కాబట్టి database దృష్టిలో outbound."
},
"14miv0f2gkn": {
"q": "ఒక RDS database ని internet నుంచి చేరకూడదు. అది ఎక్కడ ఉండాలి?",
"o": [
"Public subnet",
"Private subnet",
"Edge location",
"NAT Gateway లోపల"
],
"e": "Private subnet కి Internet Gateway కి route లేదు, కాబట్టి internet లో ఏదీ database ని చేరలేదు."
},
"1l1aiyae2o6": {
"q": "Private subnet లోని Lambda function public third-party API ని call చేయాలి. దానికి ఏమి కావాలి?",
"o": [
"దాని subnet నుంచి public subnet లోని NAT Gateway కి route",
"S3 కోసం gateway endpoint",
"VPC peering",
"ఏమీ అక్కర్లేదు; private subnets automatic గా internet ని చేరతాయి"
],
"e": "NAT Gateway private resources internet కి outbound connections మొదలుపెట్టి replies పొందనిస్తుంది."
},
"14vcbq98cu8": {
"q": "ఒక subnet ఎన్ని Availability Zones లో విస్తరిస్తుంది?",
"o": [
"సరిగ్గా ఒకటి",
"రెండు",
"Region లోని అన్ని AZs",
"ఏదీ కాదు; subnets global"
],
"e": "Subnet ఎప్పుడూ ఒకే AZ లో ఉంటుంది. High availability కోసం చాలా AZs లో subnets create చేయండి."
},
"px596or2bs": {
"q": "ఒక subnet ని “public” గా చేసేది ఏమిటి?",
"o": [
"దాని పేరు",
"దాని route table 0.0.0.0/0 ని Internet Gateway కి పంపుతుంది",
"దానిలో NAT Gateway ఉంది",
"అది /16 range వాడుతుంది"
],
"e": "Route table internet traffic ని Internet Gateway వైపు చూపడం వల్లనే subnet public అవుతుంది."
},
"1w3oivtj6k7": {
"q": "Security group కి “stateful” అంటే ఏమిటి?",
"o": [
"మీ data ని save చేస్తుంది",
"అనుమతించిన connections ని గుర్తుంచుకుని వాటి replies ని automatic గా తిరిగి అనుమతిస్తుంది",
"Rules ని number క్రమంలో check చేస్తుంది",
"నిర్దిష్ట IPs ని deny చేయగలదు"
],
"e": "Stateful firewall connection ని గుర్తుంచుకుంటుంది, కాబట్టి అనుమతించిన request కి reply అదనపు rule లేకుండా అనుమతించబడుతుంది."
},
"1cv6r8l2js": {
"q": "RDS database కి JDBC connection వాడే Glue job network timeout తో fail అవుతోంది. Security group Glue subnet IP range నుంచి database port ని మాత్రమే అనుమతిస్తుంది. ఏమి లేదు?",
"o": [
"NAT Gateway",
"అదే security group నుంచి అన్ని TCP ని అనుమతించే inbound rule (self-referencing)",
"Internet Gateway",
"Direct Connect link"
],
"e": "Glue workers ఒకదానితో ఒకటి మాట్లాడాలి, కాబట్టి వాటి security group కి తన నుంచే అన్ని TCP traffic ని అనుమతించే rule కావాలి."
},
"12ypo9l2j2i": {
"q": "ఒక దురుద్దేశ IP address నుంచి మొత్తం subnet కి traffic ని block చేయాలి. ఏమి వాడతారు?",
"o": [
"Security group deny rule",
"NACL deny rule",
"IAM policy",
"Route table"
],
"e": "NACLs మాత్రమే deny rules support చేస్తాయి. Security groups allow మాత్రమే చేయగలవు."
},
"2czn08s8rl": {
"q": "ఒక custom NACL ఎక్కడి నుంచైనా inbound port 443 ని అనుమతిస్తుంది కానీ outbound rules లేవు. Users HTTPS requests server ని చేరుతున్నాయి కానీ response రావడం లేదు. ఎందుకు?",
"o": [
"NACLs stateless, కాబట్టి ports 1024–65535 మీద replies కి outbound allow rule కావాలి",
"Security groups అన్ని replies ని block చేస్తాయి",
"HTTPS కి port 443 తప్పు",
"Subnet private"
],
"e": "NACLs connections ని గుర్తుంచుకోవు. తిరిగి బయటికి వెళ్ళే reply ని వేరుగా అనుమతించాలి, సాధారణంగా ephemeral ports 1024–65535 మీద."
},
"25vzn0miewt": {
"q": "Security groups గురించి ఏ statements నిజం? (రెండు ఎంచుకోండి)",
"o": [
"అవి stateful",
"Deny rules support చేస్తాయి",
"ఇంకో security group ని source గా వాడగలవు",
"మొత్తం subnet కి వర్తిస్తాయి",
"Rules number క్రమంలో check అవుతాయి"
],
"e": "Security groups stateful, ఇతర security groups ని సూచించగలవు. Deny rules, subnet scope, numbered rules NACLs ని వివరిస్తాయి."
},
"ao9ijsucq7": {
"q": "Private subnet లోని EMR cluster internet మీదుగా వెళ్ళకుండా S3 చదవడానికి అత్యంత చౌకైన మార్గం ఏమిటి?",
"e": "S3 gateway endpoints ఉచితం, traffic ని private గా ఉంచుతాయి. NAT Gateways ప్రతి GB కి charge చేస్తాయి."
},
"hhbuv4g56m": {
"q": "Private subnet లోని Lambda function internet access లేకుండా Secrets Manager నుంచి secret చదవాలి. ఏమి జోడిస్తారు?",
"e": "Gateway endpoints S3, DynamoDB కి మాత్రమే ఉన్నాయి. ఇతర services interface endpoints (PrivateLink) వాడతాయి."
},
"19kuj4ikg68": {
"q": "ఒక bucket మీ VPC నుంచి మాత్రమే వాడబడుతుందని ఎలా నిర్ధారించవచ్చు?",
"o": [
"Versioning on చేయడం",
"మీ endpoint నుంచి రాని requests ని deny చేసే bucket policy (aws:SourceVpce)",
"పెద్ద subnet వాడటం",
"Bucket ని public చేయడం"
],
"e": "aws:SourceVpce condition మీ VPC endpoint ద్వారా రాని requests ని bucket policy తిరస్కరించేలా చేస్తుంది."
},
"5ul5lh2xkw": {
"q": "Private subnet లోని EMR cluster public internet నుంచి Python packages download చేయాలి. Internet లో ఏదీ cluster కి connection మొదలుపెట్టకూడదు. ఏమి కావాలి?",
"o": [
"Public subnet లో NAT Gateway, private subnet route 0.0.0.0/0 దాని వైపు చూపుతూ",
"S3 gateway endpoint",
"Private subnet నుంచి నేరుగా Internet Gateway కి route",
"0.0.0.0/0 నుంచి inbound 443 ని అనుమతించే security group rule"
],
"e": "NAT Gateway private resources outbound connections మొదలుపెట్టి replies పొందనిస్తుంది, బయటి నుంచి ఏదీ లోపలికి connect కాలేదు.",
"w": [
"Outbound access మాత్రమే.",
"Gateway endpoint S3 (లేదా DynamoDB) ని మాత్రమే చేరుతుంది, విస్తృత internet ని కాదు.",
"అది subnet ని public చేసి cluster ని బహిర్గతం చేస్తుంది.",
"Cluster మొదలుపెట్టే connections కి inbound rules అవసరం లేదు, ఇది cluster ని internet కి తెరుస్తుంది."
]
},
"1itox1fl0jg": {
"q": "ఒక Glue job private subnet లోని RDS database కి JDBC connection వాడుతుంది. Job నడవడానికి ఏ రెండు తప్పనిసరి?",
"o": [
"అన్ని TCP కి self-referencing inbound rule తో connection మీద security group",
"Subnet నుంచి S3 చేరే మార్గం, ఉదా. S3 gateway endpoint",
"RDS database మీద public IP address",
"Private subnet నుంచి Internet Gateway కి route",
"అన్ని inbound traffic ని deny చేసే NACL rule"
],
"e": "Glue workers ఒకదానితో ఒకటి మాట్లాడగలగాలి (self-referencing rule), scripts, తాత్కాలిక files కోసం S3 ని చేరాలి.",
"w": [
"Glue workers కమ్యూనికేట్ అవ్వడానికి అనుమతిస్తుంది.",
"VPC లోని Glue కి S3 చేరడానికి S3 endpoint లేదా NAT Gateway కావాలి.",
"Database private గా ఉండాలి.",
"అది subnet ని public చేస్తుంది.",
"Deny-all rule job సొంత traffic ని block చేస్తుంది."
]
},
"1rpdw2ljk83": {
"q": "Private subnets లోని Glue jobs NAT Gateway ద్వారా S3 నుంచి నెలకు 20 TB చదువుతాయి, NAT bill ఎక్కువగా ఉంది. Traffic ని internet కి దూరంగా ఉంచుతూ team ఈ ఖర్చుని ఎలా తగ్గించగలదు?",
"o": [
"S3 traffic దాని గుండా route అయ్యేలా S3 gateway endpoint జోడించడం",
"Jobs ని public subnet కి తరలించడం",
"రెండో NAT Gateway జోడించడం",
"NAT Gateway లో compression on చేయడం"
],
"e": "S3 కోసం gateway endpoints ఉచితం, traffic ని AWS network మీద ఉంచుతాయి.",
"w": [
"ఉచితం, private.",
"Public subnets workers ని బహిర్గతం చేస్తాయి, S3 traffic ఇంకా internet దారిలోనే వెళ్తుంది.",
"ఎక్కువ NAT Gateways ఖర్చు పెంచుతాయి.",
"NAT Gateways traffic ని compress చేయవు."
]
},
"22mihgszxu5": {
"q": "Internet access లేని private subnet లోని Lambda function Secrets Manager నుంచి database password చదవాలి. ఏమి జోడించాలి?",
"o": [
"Secrets Manager కోసం interface VPC endpoint",
"Secrets Manager కోసం gateway VPC endpoint",
"Private subnet కి Internet Gateway route",
"Port 5432 ని అనుమతించే NACL rule"
],
"e": "Interface endpoints (PrivateLink) చాలా AWS services కి private access ఇస్తాయి.",
"w": [
"మీ subnet లోపల IP తో private access.",
"Gateway endpoints S3, DynamoDB కి మాత్రమే.",
"అది subnet ని public చేస్తుంది.",
"Port 5432 PostgreSQL కోసం, Secrets Manager ని చేరడానికి కాదు."
]
},
"2ezd489j5q0": {
"q": "ఒక subnet NACL లో 0.0.0.0/0 నుంచి HTTPS ని అనుమతించే rule #100 ఉంది. Security 203.0.113.0/24 ని subnet నుంచి block చేయాలనుకుంటోంది. ఏమి జోడించాలి?",
"o": [
"100 కంటే తక్కువ number ఉన్న 203.0.113.0/24 కి DENY rule, ఉదా. #90",
"#200 number తో 203.0.113.0/24 కి DENY rule",
"Security group లో deny rule",
"203.0.113.0/24 కి route table entry"
],
"e": "NACLs తక్కువ number నుంచి rules check చేసి మొదటి match వద్ద ఆగుతాయి, కాబట్టి deny allow కంటే ముందు రావాలి.",
"w": [
"#100 కంటే ముందు check అవుతుంది, కాబట్టి range ని block చేస్తుంది.",
"Rule #100 ముందు match అయి traffic ని అనుమతిస్తుంది.",
"Security groups deny చేయలేవు.",
"Route tables traffic ఎక్కడికి వెళ్తుందో నిర్ణయిస్తాయి, లోపలికి అనుమతించాలో కాదు."
]
},
"ph8u7fk0uy": {
"q": "ఒక custom NACL inbound TCP 443, outbound TCP 443 ని మాత్రమే అనుమతిస్తుంది. Clients web server ని చేరుతున్నారు కానీ responses రావడం లేదు. ఎందుకు?",
"o": [
"Replies clients ephemeral ports (1024–65535) కి వెళ్తాయి, outbound rules వాటిని అనుమతించవు",
"Security group replies ని block చేస్తోంది",
"HTTPS port 80 వాడాలి",
"Subnet కి NAT Gateway కావాలి"
],
"e": "NACLs stateless: reply ని దానికదే check చేస్తాయి, అది 443 కి కాకుండా client తాత్కాలిక port కి వెళ్తుంది.",
"w": [
"Reply destination port 443 కాదు.",
"Security groups stateful, replies ని automatic గా అనుమతిస్తాయి.",
"HTTPS port 443 వాడుతుంది.",
"NAT subnet లోపల మొదలయ్యే outbound connections కోసం."
]
},
"9z2lzw474m": {
"q": "Private subnet లోని Redshift cluster BI servers నుంచి మాత్రమే connections స్వీకరించాలి, వాటి IP addresses scale అయినప్పుడు మారతాయి. ఉత్తమ inbound rule ఏది?",
"o": [
"BI servers security group నుంచి TCP 5439",
"0.0.0.0/0 నుంచి TCP 5439",
"BI servers security group నుంచి TCP 22",
"BI servers ప్రస్తుత IP addresses నుంచి TCP 5439"
],
"e": "Security group ని source గా వాడితే దాని IP address ఏదైనా ప్రతి సభ్యుడు కవర్ అవుతారు.",
"w": [
"ఇప్పుడూ తర్వాత ప్రతి BI server కీ పని చేస్తుంది.",
"Network ని చేరగల ఎవరినైనా అనుమతిస్తుంది.",
"Port 22 SSH; Redshift 5439 మీద వింటుంది.",
"Servers scale అయినప్పుడు IPs మారతాయి, కాబట్టి rule పని చేయదు."
]
},
"umyjpcut79": {
"q": "ఒక bucket company VPC endpoint ద్వారా వచ్చే requests ని మాత్రమే స్వీకరించాలి. ఏమి వాడాలి?",
"o": [
"aws:SourceVpce endpoint ID కాని requests ని deny చేసే bucket policy",
"S3 Block Public Access మాత్రమే",
"Subnet మీద NACL",
"S3 versioning"
],
"e": "aws:SourceVpce condition key access ని ఒక నిర్దిష్ట VPC endpoint కి కట్టివేస్తుంది.",
"w": [
"ఆ endpoint ద్వారా రానిది ఏదైనా తిరస్కరించబడుతుంది.",
"Public access ని block చేస్తుంది, కానీ ఇతర AWS principals ఎక్కడి నుంచైనా bucket ని చేరగలరు.",
"NACLs subnet traffic ని filter చేస్తాయి, వేరే చోటి నుంచి S3 కి వచ్చే requests ని కాదు.",
"Versioning పాత versions ఉంచుతుంది; access ని నియంత్రించదు."
]
},
"14mf7bwnhvx": {
"q": "ఒక company తన data centre నుంచి S3 కి రోజుకు 10 TB copy చేస్తుంది, స్థిరమైన, private network performance కావాలి. ఏమి వాడాలి?",
"o": [
"AWS Direct Connect",
"Internet మీద Site-to-Site VPN",
"ప్రతి రోజు Snowball device పంపడం",
"Encryption లేకుండా public internet మీద upload చేయడం"
],
"e": "Direct Connect స్థిరమైన bandwidth తో ప్రత్యేక private connection.",
"w": [
"ప్రత్యేకం, స్థిరం.",
"VPN internet మీద నడుస్తుంది, కాబట్టి వేగం మారుతుంది.",
"Snow devices ఒకసారి లేదా అప్పుడప్పుడు bulk తరలింపులకు సరిపోతాయి, రోజువారీ transfers కి కాదు.",
"Private కాదు, స్థిరం కాదు."
]
},
"15zyfik3iy2": {
"q": "ఒక VPC 10.0.0.0/16 వాడుతుంది. కొత్త subnet కి కనీసం 1,000 వాడగల IP addresses కావాలి. పని చేసే అతి చిన్న size ఏది?",
"e": "/22 కి 1,024 addresses; AWS ప్రతి subnet లో 5 reserve చేస్తుంది, 1,019 మిగులుతాయి.",
"w": [
"1,019 వాడగల addresses.",
"/24 కి 256 addresses.",
"/26 కి 64.",
"/28 కి 16, AWS అనుమతించే అతి చిన్నది."
]
},
"2fyw5b83jtx": {
"q": "Subnets గురించి ఏ రెండు statements నిజం?",
"o": [
"ప్రతి subnet సరిగ్గా ఒక Availability Zone లో ఉంటుంది",
"Route table 0.0.0.0/0 ని Internet Gateway కి పంపినప్పుడు subnet public",
"ఒక subnet Region లోని అన్ని AZs లో విస్తరించవచ్చు",
"NAT Gateway కి route జోడిస్తే private subnet public అవుతుంది",
"Subnets IAM లాగా global"
],
"e": "Subnets ఒక AZ లో ఉంటాయి, అవి public లేదా private అనేది route table నిర్ణయిస్తుంది.",
"w": [
"ఒక subnet, ఒక AZ.",
"Internet Gateway కి route దాన్ని public చేస్తుంది.",
"ప్రతి subnet ఒక AZ లోనే.",
"NAT route outbound connections ని మాత్రమే అనుమతిస్తుంది; subnet private గానే ఉంటుంది.",
"Subnets ఒక Region లోని VPC కి చెందుతాయి."
]
},
"ouradq09ys": {
"q": "Office servers Direct Connect ద్వారా VPC ని చేరతాయి. అవి VPC ద్వారా private గా S3 ని చేరాలి. ఏ endpoint రకం పని చేస్తుంది?",
"o": [
"S3 కోసం interface endpoint",
"S3 కోసం gateway endpoint",
"Endpoint లేదు: VPC ద్వారా traffic తనంతట తాను private గా S3 చేరుతుంది",
"NAT Gateway"
],
"e": "Gateway endpoints VPC లోపల మొదలయ్యే traffic కి మాత్రమే సేవ చేస్తాయి. Interface endpoints కి on-premises networks చేరగల private IPs ఉంటాయి.",
"w": [
"On-premises నుంచి చేరవచ్చు.",
"VPC బయట నుంచి వాడలేము.",
"Endpoint లేకుండా S3 కి private దారి లేదు.",
"NAT traffic ని internet దారిలో బయటికి పంపుతుంది."
]
},
"1j0bcweid5k": {
"q": "VPC లోని Lambda function security group కి outbound rules లేవు, ఇప్పుడు gateway endpoint ద్వారా S3 ని చేరలేకపోతోంది. అతి తక్కువ access తో ఏ outbound rule దీన్ని సరిచేస్తుంది?",
"o": [
"S3 managed prefix list కి TCP 443 అనుమతించడం",
"ఎక్కడి నుంచైనా inbound TCP 443 అనుమతించడం",
"ఎక్కడికైనా outbound TCP 5432 అనుమతించడం",
"ఎక్కడికైనా outbound TCP 22 అనుమతించడం"
],
"e": "S3 API calls port 443 మీద HTTPS వాడతాయి, prefix list Region లోని S3 addresses ని సరిగ్గా కవర్ చేస్తుంది.",
"w": [
"HTTPS మాత్రమే, S3 కి మాత్రమే.",
"Function మొదలుపెట్టే connections కి inbound rules సహాయపడవు.",
"5432 PostgreSQL.",
"22 SSH."
]
},
"jz6zunon12": {
"q": "ఇంకో subnet నుంచి traffic private subnet లోని database ని చేరుతుంది. అది ఏ క్రమంలో check అవుతుంది?",
"o": [
"Subnet NACL, తర్వాత database security group",
"Security group, తర్వాత NACL",
"Security group మాత్రమే",
"NACL మాత్రమే"
],
"e": "NACL subnet అంచుని కాపాడుతుంది; security group resource ని కాపాడుతుంది. రెండూ traffic ని అనుమతించాలి.",
"w": [
"ముందు subnet gate, తర్వాత resource.",
"Subnet gate ముందు వస్తుంది.",
"రెండు firewalls వర్తిస్తాయి.",
"రెండు firewalls వర్తిస్తాయి."
]
},
"10vncjp4cd9": {
"q": "కొత్త security group create చేసి ఏ rules మార్చకుండా attach చేశారు. అది ఏమి అనుమతిస్తుంది?",
"o": [
"Inbound traffic ఏదీ కాదు, అన్ని outbound traffic",
"అన్ని inbound, outbound traffic",
"అసలు traffic లేదు",
"రెండు దిశల్లో HTTPS మాత్రమే"
],
"e": "కొత్త security group మీరు మార్చేవరకు అన్ని inbound traffic ని block చేస్తుంది, అన్ని outbound traffic ని అనుమతిస్తుంది.",
"w": [
"అదే default.",
"అది default కాదు.",
"Default గా outbound అనుమతించబడుతుంది.",
"HTTPS-only default లేదు."
]
}
}
