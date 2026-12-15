# Domains, task statements, trap patterns and the method page.
# Source for domains, weights and tasks: AWS Certified Data Engineer - Associate (DEA-C01) exam guide, version 1.2 (26 Nov 2026).

DOMAINS = [
    {'w': 34, 'name': {'en': 'Domain 1 · Data Ingestion and Transformation', 'te': 'Domain 1 · Data Ingestion and Transformation'},
     'short': {'en': 'D1 Ingestion & Transformation', 'te': 'D1 Ingestion & Transformation'},
     'desc': {'en': 'Streaming and batch ingestion, choosing a transformation engine, orchestration, and programming concepts such as Lambda tuning, IaC and CI/CD.',
              'te': 'Streaming, batch ingestion, సరైన transformation engine ఎంచుకోవడం, orchestration, Lambda tuning, IaC, CI/CD వంటి programming concepts.'}},
    {'w': 26, 'name': {'en': 'Domain 2 · Data Store Management', 'te': 'Domain 2 · Data Store Management'},
     'short': {'en': 'D2 Data Store Management', 'te': 'D2 Data Store Management'},
     'desc': {'en': 'Choosing stores (including vector indexes and open table formats), catalogs and partitions, the data lifecycle, and data models with schema evolution.',
              'te': 'Data store ఎంచుకోవడం (vector indexes, open table formats తో సహా), catalogs, partitions, data lifecycle, data models, schema evolution.'}},
    {'w': 22, 'name': {'en': 'Domain 3 · Data Operations and Support', 'te': 'Domain 3 · Data Operations and Support'},
     'short': {'en': 'D3 Operations & Support', 'te': 'D3 Operations & Support'},
     'desc': {'en': 'Automating processing, querying and analysing data, monitoring and troubleshooting pipelines, and data quality.',
              'te': 'Processing ని automate చేయడం, data query, analyse చేయడం, pipelines monitor, troubleshoot చేయడం, data quality.'}},
    {'w': 18, 'name': {'en': 'Domain 4 · Data Security and Governance', 'te': 'Domain 4 · Data Security and Governance'},
     'short': {'en': 'D4 Security & Governance', 'te': 'D4 Security & Governance'},
     'desc': {'en': 'Authentication, authorization, encryption and masking, audit logs, and privacy, residency and data sharing.',
              'te': 'Authentication, authorization, encryption, masking, audit logs, privacy, data residency, data sharing.'}},
]

# task: (English name, Telugu name, English description, Telugu description)
TASKS = {
    '1.1': ('Perform data ingestion', 'Data ingestion',
            'Kinesis, MSK, Firehose, DMS, AppFlow, Transfer Family, DataSync; S3 and EventBridge triggers, Lambda from Kinesis, rate limits, fan-out, replay.',
            'Kinesis, MSK, Firehose, DMS, AppFlow, Transfer Family, DataSync; S3, EventBridge triggers, Kinesis నుంచి Lambda, rate limits, fan-out, replay.'),
    '1.2': ('Transform and process data', 'Data transform, process చేయడం',
            'Glue (DynamicFrames, Flex, bookmarks, sizing), EMR and EMR on EKS, Lambda, Batch, formats and small files, JDBC, data APIs, LLMs with Bedrock.',
            'Glue (DynamicFrames, Flex, bookmarks, sizing), EMR, EMR on EKS, Lambda, Batch, formats, small files, JDBC, data APIs, Bedrock తో LLMs.'),
    '1.3': ('Orchestrate data pipelines', 'Data pipelines orchestrate చేయడం',
            'Step Functions (.sync, Retry/Catch, Distributed Map), MWAA, Glue workflows, EventBridge, SNS and SQS alerts.',
            'Step Functions (.sync, Retry/Catch, Distributed Map), MWAA, Glue workflows, EventBridge, SNS, SQS alerts.'),
    '1.4': ('Apply programming concepts', 'Programming concepts',
            'Lambda memory and concurrency, EFS in Lambda, SAM, CloudFormation and CDK, CI/CD, Redshift UDFs, graphs and DAGs.',
            'Lambda memory, concurrency, Lambda లో EFS, SAM, CloudFormation, CDK, CI/CD, Redshift UDFs, graphs, DAGs.'),
    '2.1': ('Choose a data store', 'Data store ఎంచుకోవడం',
            'Redshift design and Spectrum, DynamoDB, DocumentDB, MemoryDB, Keyspaces, Neptune, vector indexes (HNSW, IVF), Iceberg and S3 Tables, locks.',
            'Redshift design, Spectrum, DynamoDB, DocumentDB, MemoryDB, Keyspaces, Neptune, vector indexes (HNSW, IVF), Iceberg, S3 Tables, locks.'),
    '2.2': ('Understand data cataloging systems', 'Data catalogs',
            'Glue Data Catalog, crawlers and classifiers, partition sync, partition indexes and projection, SageMaker Catalog as a business catalog.',
            'Glue Data Catalog, crawlers, classifiers, partition sync, partition indexes, projection, business catalog గా SageMaker Catalog.'),
    '2.3': ('Manage the lifecycle of data', 'Data lifecycle',
            'COPY and UNLOAD, S3 storage classes and Lifecycle rules, versioning, DynamoDB TTL, Object Lock, replication.',
            'COPY, UNLOAD, S3 storage classes, Lifecycle rules, versioning, DynamoDB TTL, Object Lock, replication.'),
    '2.4': ('Design data models and schema evolution', 'Data models, schema evolution',
            'Redshift and DynamoDB schema design, Iceberg schema evolution, slowly changing dimensions, lineage, vectorization with Bedrock Knowledge Bases.',
            'Redshift, DynamoDB schema design, Iceberg schema evolution, slowly changing dimensions, lineage, Bedrock Knowledge Bases తో vectorization.'),
    '3.1': ('Automate data processing', 'Data processing automate చేయడం',
            'DataBrew, SDK calls, the Redshift Data API, MWAA troubleshooting, EventBridge Scheduler, Lambda automation.',
            'DataBrew, SDK calls, Redshift Data API, MWAA troubleshooting, EventBridge Scheduler, Lambda automation.'),
    '3.2': ('Analyze data', 'Data analyse చేయడం',
            'Athena tuning and cost controls, Amazon Quick (QuickSight) SPICE, window functions, Athena Spark notebooks, provisioned vs serverless.',
            'Athena tuning, cost controls, Amazon Quick (QuickSight) SPICE, window functions, Athena Spark notebooks, provisioned vs serverless.'),
    '3.3': ('Maintain and monitor data pipelines', 'Pipelines maintain, monitor చేయడం',
            'CloudWatch alarms and metric filters, Logs Insights, EMR and Glue logs, Redshift WLM and concurrency scaling, CloudTrail.',
            'CloudWatch alarms, metric filters, Logs Insights, EMR, Glue logs, Redshift WLM, concurrency scaling, CloudTrail.'),
    '3.4': ('Ensure data quality', 'Data quality',
            'Glue Data Quality rules and anomaly detection, fail vs quarantine, DataBrew rules, sampling, data skew.',
            'Glue Data Quality rules, anomaly detection, fail vs quarantine, DataBrew rules, sampling, data skew.'),
    '4.1': ('Apply authentication mechanisms', 'Authentication',
            'Security groups, VPC endpoints and PrivateLink, IAM Identity Center, S3 Access Points, SageMaker Unified Studio domains and projects.',
            'Security groups, VPC endpoints, PrivateLink, IAM Identity Center, S3 Access Points, SageMaker Unified Studio domains, projects.'),
    '4.2': ('Apply authorization mechanisms', 'Authorization',
            'Lake Formation grants, LF-Tags, hybrid access mode, ABAC, Redshift roles, least-privilege policies, Secrets Manager.',
            'Lake Formation grants, LF-Tags, hybrid access mode, ABAC, Redshift roles, least-privilege policies, Secrets Manager.'),
    '4.3': ('Ensure data encryption and masking', 'Encryption, masking',
            'KMS key policies and cross-account use, S3 Bucket Keys, TLS enforcement, Redshift row-level security and dynamic masking, hashing.',
            'KMS key policies, cross-account వాడకం, S3 Bucket Keys, TLS enforcement, Redshift row-level security, dynamic masking, hashing.'),
    '4.4': ('Prepare logs for audit', 'Audit కోసం logs',
            'CloudTrail management and data events, CloudTrail Lake, CloudWatch Logs, analysing logs with Athena and OpenSearch.',
            'CloudTrail management, data events, CloudTrail Lake, CloudWatch Logs, Athena, OpenSearch తో logs analyse.'),
    '4.5': ('Understand data privacy and governance', 'Data privacy, governance',
            'Data residency, Macie for PII, Redshift data sharing, Data Exchange, SageMaker Catalog subscriptions, AWS Config.',
            'Data residency, PII కోసం Macie, Redshift data sharing, Data Exchange, SageMaker Catalog subscriptions, AWS Config.'),
}

TRAPS = {
    'capacity': {'en': {'n': 'More capacity for a design problem', 'd': 'Adding nodes, workers, shards or people feels safe, but the scenario’s cause is the design. Capacity makes the same mistake run faster or costs more.'},
                 'te': {'n': 'Design problem కి ఎక్కువ capacity', 'd': 'Nodes, workers, shards లేదా మనుషులను పెంచడం సురక్షితంగా అనిపిస్తుంది, కానీ అసలు కారణం design. Capacity అదే తప్పును వేగంగా లేదా ఎక్కువ ఖర్చుతో నడుపుతుంది.'}},
    'namesounds': {'en': {'n': 'A setting whose name sounds right', 'd': 'The option names a real feature with a relevant-sounding name, but it controls something else.'},
                   'te': {'n': 'పేరు సరిగ్గా అనిపించే setting', 'd': 'Option లో ఉన్న feature నిజమైనదే, పేరు సంబంధం ఉన్నట్టు అనిపిస్తుంది, కానీ అది వేరే దాన్ని control చేస్తుంది.'}},
    'wronglayer': {'en': {'n': 'Fixing the wrong layer', 'd': 'The change is real but acts on a layer the problem doesn’t live in, like a storage class for a scan-cost problem.'},
                   'te': {'n': 'తప్పు layer ని సరిచేయడం', 'd': 'మార్పు నిజమైనదే కానీ సమస్య లేని layer మీద పనిచేస్తుంది, ఉదాహరణకు scan cost సమస్యకి storage class మార్చడం.'}},
    'automate': {'en': {'n': 'Automating a poor design', 'd': 'Scripts, schedules or generators that keep a bad design running instead of replacing it with the built-in feature.'},
                 'te': {'n': 'చెడ్డ design ని automate చేయడం', 'd': 'Built-in feature తో మార్చకుండా, చెడ్డ design ని నడిపించే scripts, schedules, generators.'}},
    'removectl': {'en': {'n': 'Removing a required control', 'd': 'Solves cost or friction by dropping encryption, logging or a permission the scenario said must stay.'},
                  'te': {'n': 'అవసరమైన control ని తీసేయడం', 'd': 'Scenario ఉండాలి అని చెప్పిన encryption, logging లేదా permission ని తీసేసి cost లేదా ఇబ్బందిని తగ్గించడం.'}},
    'timing': {'en': {'n': 'Timing posing as a dependency', 'd': 'Wider gaps between schedules hope the earlier step finishes. A real dependency waits for it.'},
               'te': {'n': 'Dependency లా కనిపించే timing', 'd': 'Schedules మధ్య gap పెంచడం ముందు step పూర్తవుతుందని ఆశించడం మాత్రమే. నిజమైన dependency దాని కోసం ఆగుతుంది.'}},
    'detect': {'en': {'n': 'Detection instead of prevention', 'd': 'An alert or report after the damage, when the scenario asks you to stop it from happening.'},
               'te': {'n': 'Prevention బదులు detection', 'd': 'Scenario జరగకుండా ఆపమని అడిగితే, నష్టం జరిగిన తర్వాత వచ్చే alert లేదా report.'}},
    'mode': {'en': {'n': 'Right service, wrong mode', 'd': 'The service fits but the option picks the wrong mode, integration pattern or tier (Serverless vs provisioned, request-response vs .sync).'},
             'te': {'n': 'సరైన service, తప్పు mode', 'd': 'Service సరిపోతుంది కానీ option తప్పు mode, integration pattern లేదా tier ఎంచుకుంటుంది (Serverless vs provisioned, request-response vs .sync).'}},
    'half': {'en': {'n': 'Half of a two-step answer', 'd': 'The option does one of the two things the scenario needs. Incomplete answers are wrong answers.'},
             'te': {'n': 'రెండు-step answer లో సగం', 'd': 'Scenario కి కావాల్సిన రెండు పనుల్లో ఒకటే చేస్తుంది. అసంపూర్ణ answer తప్పు answer.'}},
    'moveaway': {'en': {'n': 'Moving data away from a built-in feature', 'd': 'Copies data to another service to get a capability the current one already has.'},
                 'te': {'n': 'Built-in feature నుంచి data ని దూరం జరపడం', 'd': 'ఇప్పటి service లోనే ఉన్న capability కోసం data ని వేరే service కి copy చేయడం.'}},
    'custom': {'en': {'n': 'Custom code when a managed feature exists', 'd': 'Writing and running your own code where a managed feature does the job with less operational overhead.'},
               'te': {'n': 'Managed feature ఉన్నా custom code', 'd': 'Managed feature తక్కువ operational overhead తో పని చేస్తుంటే, సొంత code రాసి నడపడం.'}},
    'limit': {'en': {'n': 'Breaks a hard limit', 'd': 'The option cannot work at all because of a fixed limit, like Lambda’s 15-minute timeout.'},
              'te': {'n': 'Hard limit ని దాటుతుంది', 'd': 'Lambda 15-నిమిషాల timeout లాంటి fixed limit వల్ల ఆ option అసలు పనిచేయదు.'}},
    'retired': {'en': {'n': 'Retired or closed service', 'd': 'The service or feature no longer accepts new customers or has been retired. Older material still recommends it.'},
                'te': {'n': 'Retire అయిన లేదా మూసేసిన service', 'd': 'ఆ service కొత్త customers ని తీసుకోవడం లేదు లేదా retire అయింది. పాత material ఇంకా దాన్నే చెబుతుంది.'}},
    'overkill': {'en': {'n': 'A heavier tool than the job needs', 'd': 'Works, but adds clusters, startup time or cost the workload doesn’t need.'},
                 'te': {'n': 'పనికి మించిన భారీ tool', 'd': 'పనిచేస్తుంది కానీ workload కి అవసరం లేని clusters, startup time లేదా ఖర్చు జోడిస్తుంది.'}},
    'lossy': {'en': {'n': 'A fix that loses something you need', 'd': 'Solves the stated pain but throws away a capability, data or guarantee the scenario still needs.'},
              'te': {'n': 'అవసరమైనదాన్ని పోగొట్టే fix', 'd': 'చెప్పిన సమస్యను తీరుస్తుంది కానీ scenario కి ఇంకా కావాల్సిన capability, data లేదా guarantee ని పోగొడుతుంది.'}},
}

def _method(lang):
    import html
    E = lang == 'en'
    def L(en, te): return en if E else te
    rows_q = [
        ('LEAST operational overhead', L('Managed or serverless feature; no servers, clusters or custom code to run.', 'Managed లేదా serverless feature; నడపాల్సిన servers, clusters, custom code లేవు.')),
        ('MOST cost-effective', L('First remove wasted work (columnar formats, partitions, bookmarks, caching). Buy capacity last.', 'ముందు వృథా పనిని తీసేయండి (columnar formats, partitions, bookmarks, caching). Capacity కొనడం చివర.')),
        ('LOWEST latency / within seconds', L('Streaming or in-memory paths; anything that stages files in S3 or runs on a schedule is out.', 'Streaming లేదా in-memory paths; S3 లో files stage చేసేవి, schedule మీద నడిచేవి పనికిరావు.')),
        ('No code changes / cannot rewrite', L('Protocol- or API-compatible managed service (MSK for Kafka, DocumentDB for MongoDB, Keyspaces for Cassandra, MWAA for Airflow).', 'Protocol లేదా API-compatible managed service (Kafka కి MSK, MongoDB కి DocumentDB, Cassandra కి Keyspaces, Airflow కి MWAA).')),
        ('Prevent / must not', L('A control that blocks (SCP, policy, scan limit, Object Lock), not an alert.', 'అడ్డుకునే control (SCP, policy, scan limit, Object Lock), alert కాదు.')),
        ('Audit / recorded', L('CloudTrail, CloudTrail Lake, catalog subscription records, Config history.', 'CloudTrail, CloudTrail Lake, catalog subscription records, Config history.')),
    ]
    retired = [
        ('Kinesis Data Analytics for SQL', L('Retired. Use Amazon Managed Service for Apache Flink (Flink SQL, Studio notebooks).', 'Retire అయింది. Amazon Managed Service for Apache Flink (Flink SQL, Studio notebooks) వాడండి.')),
        ('S3 Select / Glacier Select', L('Closed to new customers. Query in place with Athena or Redshift Spectrum.', 'కొత్త customers కి మూసేశారు. Athena లేదా Redshift Spectrum తో అక్కడే query చేయండి.')),
        ('Snowball Edge for new customers', L('No longer offered to new customers. Online transfer with DataSync (plus Direct Connect for big volumes).', 'కొత్త customers కి ఇక ఇవ్వడం లేదు. DataSync తో online transfer (పెద్ద volumes కి Direct Connect తో).')),
        ('Redshift Python UDFs', L('End of support after 30 June 2026. Use SQL UDFs or Lambda UDFs (external functions).', '30 June 2026 తర్వాత support లేదు. SQL UDFs లేదా Lambda UDFs (external functions) వాడండి.')),
        ('Glue for Ray', L('Reached end of support. Use Glue for Spark, Python shell jobs or Lambda.', 'Support ముగిసింది. Glue for Spark, Python shell jobs లేదా Lambda వాడండి.')),
        ('Kinesis Data Firehose', L('Renamed Amazon Data Firehose (same service).', 'Amazon Data Firehose గా పేరు మారింది (అదే service).')),
        ('Amazon QuickSight', L('Now part of Amazon Quick, listed as “Amazon Quick” in the guide. SPICE still works the same way.', 'ఇప్పుడు Amazon Quick లో భాగం, guide లో “Amazon Quick” అని ఉంది. SPICE అలాగే పనిచేస్తుంది.')),
        ('Amazon DataZone / SageMaker Catalog', L('Business catalog and subscriptions now live in Amazon SageMaker Catalog inside SageMaker Unified Studio.', 'Business catalog, subscriptions ఇప్పుడు SageMaker Unified Studio లోని Amazon SageMaker Catalog లో ఉన్నాయి.')),
    ]
    new = L(
        ['LLMs for data processing (Bedrock, batch inference)', 'Vector index types HNSW and IVF, vectorization and Bedrock Knowledge Bases', 'Apache Iceberg management and Amazon S3 Tables',
         'Business catalogs and lineage with Amazon SageMaker Catalog', 'SageMaker Unified Studio domains, domain units and projects', 'CloudTrail Lake for centralised log queries',
         'Aurora, MemoryDB, Neptune, Keyspaces, Bedrock, Kendra, Amazon Q and Data Exchange in the service list'],
        ['Data processing కోసం LLMs (Bedrock, batch inference)', 'Vector index types HNSW, IVF, vectorization, Bedrock Knowledge Bases', 'Apache Iceberg management, Amazon S3 Tables',
         'Amazon SageMaker Catalog తో business catalogs, lineage', 'SageMaker Unified Studio domains, domain units, projects', 'Centralised log queries కోసం CloudTrail Lake',
         'Service list లో Aurora, MemoryDB, Neptune, Keyspaces, Bedrock, Kendra, Amazon Q, Data Exchange'])
    h = []
    h.append('<h2 style="margin-top:0">' + L('How to read a DEA-C01 question', 'DEA-C01 question ని ఎలా చదవాలి') + '</h2>')
    h.append('<div class="callout">' + L('<b>The exam right now:</b> exam guide <b>version 1.2</b>, published <b>26 November 2026</b> (v1.1 was 12 December 2025). 65 questions (50 scored, 15 unscored and unmarked), 130 minutes, pass at 720 of 1000, compensatory scoring, no penalty for guessing. Weights: D1 34%, D2 26%, D3 22%, D4 18%. v1.2 only tidied the out-of-scope list, so the content outline is the one from December 2025.',
        '<b>ఇప్పటి exam:</b> exam guide <b>version 1.2</b>, <b>26 November 2026</b> న publish అయింది (v1.1 12 December 2025). 65 questions (50 కి score, 15 unscored, ఏవో చెప్పరు), 130 నిమిషాలు, 1000 లో 720 వస్తే pass, compensatory scoring, guess చేస్తే penalty లేదు. Weights: D1 34%, D2 26%, D3 22%, D4 18%. v1.2 లో out-of-scope list మాత్రమే మారింది, content outline December 2025 దే.') + '</div>')
    h.append('<h3 style="margin-top:20px">' + L('Five steps for every question', 'ప్రతి question కి ఐదు steps') + '</h3><ol>')
    for s in L(
        ['Read the <b>question line first</b> (the last sentence). Know what you are choosing before you read the story.',
         'Hunt for the <b>constraint sentence</b>: the one that refuses something. “No code changes”, “no capacity to run infrastructure”, “within seconds”, “partial figures are worse than none”. It usually decides the answer.',
         '<b>Eliminate by impossibility</b>: options that break a hard limit (Lambda 15 minutes), are retired, or violate the constraint go first.',
         '<b>Then apply the qualifier</b> (least overhead, most cost-effective, lowest latency) to choose between what is left.',
         'Be able to say <b>why each wrong option fails</b>. That is what survives a differently worded question on the same decision.'],
        ['ముందు <b>question line</b> (చివరి sentence) చదవండి. కథ చదివే ముందే మీరు ఏం ఎంచుకోవాలో తెలుసుకోండి.',
         '<b>Constraint sentence</b> కోసం వెతకండి: ఏదో ఒకటి వద్దు అని చెప్పే sentence. “No code changes”, “infrastructure నడిపే సామర్థ్యం లేదు”, “seconds లోనే”, “సగం figures కంటే అసలు లేకపోవడమే మేలు”. సాధారణంగా answer దీనితోనే తేలుతుంది.',
         '<b>అసాధ్యమైనవి ముందు తీసేయండి</b>: hard limit దాటేవి (Lambda 15 నిమిషాలు), retire అయినవి, constraint ని ఉల్లంఘించేవి.',
         'మిగిలిన వాటిలో <b>qualifier</b> (least overhead, most cost-effective, lowest latency) తో ఎంచుకోండి.',
         'ప్రతి <b>తప్పు option ఎందుకు fail అవుతుందో</b> చెప్పగలగాలి. అదే decision వేరే మాటల్లో వచ్చినా అదే మీకు సహాయపడుతుంది.']):
        h.append('<li>' + s + '</li>')
    h.append('</ol>')
    h.append('<h3>' + L('Qualifier words and what they point to', 'Qualifier words, అవి దేని వైపు చూపిస్తాయి') + '</h3>')
    h.append('<table class="t"><thead><tr><th>' + L('Words in the question', 'Question లోని మాటలు') + '</th><th>' + L('Usually means', 'సాధారణంగా అర్థం') + '</th></tr></thead><tbody>')
    for a, b in rows_q: h.append(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>')
    h.append('</tbody></table>')
    h.append('<h3 style="margin-top:20px">' + L('Traps the wrong answers set', 'తప్పు answers పెట్టే traps') + '</h3><ul>')
    for k, v in TRAPS.items():
        t = v['en' if E else 'te']; h.append(f'<li><b>{t["n"]}:</b> {t["d"]}</li>')
    h.append('</ul>')
    h.append('<h3>' + L('Retired, closed or renamed: don’t pick these from old notes', 'Retire, close లేదా rename అయినవి: పాత notes నుంచి ఎంచుకోకండి') + '</h3>')
    h.append('<table class="t"><thead><tr><th>' + L('Service', 'Service') + '</th><th>' + L('Now', 'ఇప్పుడు') + '</th></tr></thead><tbody>')
    for a, b in retired: h.append(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>')
    h.append('</tbody></table>')
    h.append('<h3 style="margin-top:20px">' + L('New in the current syllabus (since v1.1)', 'ప్రస్తుత syllabus లో కొత్తవి (v1.1 నుంచి)') + '</h3><ul>')
    for s in new: h.append('<li>' + s + '</li>')
    h.append('</ul>')
    h.append('<h3>' + L('Removed from scope', 'Scope నుంచి తీసేసినవి') + '</h3><p>' + L(
        'AWS Cloud9, AWS CodeCommit and AWS SCT as a standalone tool are gone from the service list (schema conversion is now DMS Schema Conversion). Out of scope for the candidate: training and running ML models, language-specific syntax, and drawing business conclusions from data.',
        'AWS Cloud9, AWS CodeCommit, standalone AWS SCT service list నుంచి తీసేశారు (schema conversion ఇప్పుడు DMS Schema Conversion). Candidate కి out of scope: ML models train, run చేయడం, language-specific syntax, data నుంచి business conclusions తీయడం.') + '</p>')
    h.append('<h3>' + L('When you review a miss, name the cause', 'Miss అయిన question review చేసేటప్పుడు కారణం గుర్తించండి') + '</h3><ul>')
    for s in L(['<b>Didn’t know a fact:</b> a limit, a feature or a retirement. Go to that topic’s revision notes.',
                '<b>Missed the constraint:</b> you knew the services but skipped the sentence that refused something. Slow down on the scenario.',
                '<b>Picked the “production” answer:</b> you chose what you would build at work, not what the scenario allows. Re-read the qualifier.'],
               ['<b>ఒక fact తెలియలేదు:</b> limit, feature లేదా retirement. ఆ topic revision notes చూడండి.',
                '<b>Constraint ని miss అయ్యారు:</b> services తెలుసు కానీ ఏదో వద్దన్న sentence ని దాటేశారు. Scenario ని నెమ్మదిగా చదవండి.',
                '<b>“Production” answer ఎంచుకున్నారు:</b> office లో మీరు build చేసేదాన్ని ఎంచుకున్నారు, scenario అనుమతించేదాన్ని కాదు. Qualifier మళ్లీ చదవండి.']):
        h.append('<li>' + s + '</li>')
    h.append('</ul><p class="small muted">' + L(
        'Sources: the official DEA-C01 exam guide v1.2 and its in-scope service list on docs.aws.amazon.com, and the teaching method from the YouTube course <a href="https://youtu.be/GS-3l-hqsY4" target="_blank" rel="noopener">“AWS Certified Data Engineer Associate DEA-C01 Full Course”</a> by sthithapragna.',
        'Sources: docs.aws.amazon.com లోని అధికారిక DEA-C01 exam guide v1.2, దాని in-scope service list, sthithapragna గారి YouTube course <a href="https://youtu.be/GS-3l-hqsY4" target="_blank" rel="noopener">“AWS Certified Data Engineer Associate DEA-C01 Full Course”</a> లోని బోధనా పద్ధతి.') + '</p>')
    return ''.join(h)

METHOD = {'en': _method('en'), 'te': _method('te')}
