import kit
from kit import *
E = {}

FIXES = [
 ("--name x -p 8080:80", "--name web -p 8080:80", 1),
 ("docker ps -a | docker logs -f x | docker exec -it x sh | docker inspect x", "docker ps -a | docker logs -f web | docker exec -it web sh | docker inspect web", 1),
 ("docker stop x | docker start x | docker rm -f x | docker cp x:/path .", "docker stop web | docker start web | docker rm -f web | docker cp web:/path .", 1),
 ("16 vCPU / 120 GB, 200 GiB disk", "32 vCPU / 244 GB, 200 GiB disk", 1),
 ("Need GPU / &gt;120 GB / special instances?", "Need GPU / &gt;244 GB / special instances?", 1),
 ("≤16 vCPU/120 GB.", "≤32 vCPU/244 GB.", 1),
 ("<td>32–120 GB (8 GB steps)</td></tr>", "<td>32–120 GB (8 GB steps)</td></tr><tr><td>32</td><td>60, 120 or 244 GB (since June 2026, Linux on ECS)</td></tr>", 1),
 ("Up to 16 vCPU / 120 GB / 200 GiB disk per task", "Up to 32 vCPU / 244 GB / 200 GiB disk per task", 1),
 ("<td>10 GB</td><td>120 GB</td>", "<td>10 GB</td><td>244 GB</td>", 1),
 ("max 16 vCPU/120 GB, no GPUs", "max 32 vCPU/244 GB, no GPUs", 1),
 ("<td>16 vCPU / 120 GB / 200 GiB</td>", "<td>32 vCPU / 244 GB / 200 GiB</td>", 1),
 ('["4 vCPU / 30 GB", "8 vCPU / 60 GB", "16 vCPU / 120 GB", "64 vCPU / 512 GB"], 2, "Fargate tops out at 16 vCPU and 120 GB."', '["8 vCPU / 60 GB", "16 vCPU / 120 GB", "32 vCPU / 244 GB", "64 vCPU / 512 GB"], 2, "32 vCPU and 244 GB since June 2026. It was 16 vCPU and 120 GB before, so older articles still quote that."', 1),
 ("cut cost by about 70% and removed patching.", "cut cost by [your measured %] and removed patching.", 1),
 ("Aim for 22+.", "Aim for 22+. Finish the Coding practice chapter first.", 1),
 ("<div><h4>1. In plain English</h4><p>What the idea is and why a data engineer should care, with no jargon.</p></div>\n<div><h4>2. Picture it</h4><p>An analogy and a diagram. Animated diagrams have Back / Play / Next buttons.</p></div>\n<div><h4>3. Try it</h4><p>Commands, Dockerfiles, Compose files and AWS CLI calls you can paste, with the output you will see.</p></div>\n<div><h4>4. At work and in the interview</h4><p>How it shows up on a data team, common mistakes, a model interview answer and a \"Remember\" summary.</p></div>",
  "<div><h4>Tab 1. Understand</h4><p>" + bi(("A short explanation, a moving picture and a quick check. Read only this tab on your first pass.", "చిన్న explanation, కదిలే బొమ్మ, ఒక quick check. మొదటిసారి ఈ tab మాత్రమే చదవండి.")) + "</p></div>\n<div><h4>Tab 2. Details</h4><p>" + bi(("Commands, files and tables. Come back here when you need to build something.", "Commands, files, tables. ఏదైనా build చేయాల్సినప్పుడు ఇక్కడికి రండి.")) + "</p></div>\n<div><h4>Tab 3. Interview</h4><p>" + bi(("A model answer to say out loud, and the points to remember.", "బయటకు చెప్పి practice చేయడానికి model answer, గుర్తుంచుకోవాల్సిన points.")) + "</p></div>\n<div><h4>Coding practice</h4><p>" + bi(("Typing drills, tasks with hidden solutions, bug hunts and labs.", "Typing drills, solutions దాచి ఉంచిన tasks, bug hunts, labs.")) + "</p></div>", 1),
 ('<div><h4>Interview in 3 days</h4><ol><li>Day 1:', '<div><h4>First pass (2 evenings)</h4><ol><li>Tab 1 only of Foundations, Dockerfiles and ECS</li><li>Typing drills: "First commands"</li><li>Lab 1</li></ol></div>\n<div><h4>Interview in 3 days</h4><ol><li>Day 1:', 1),
 ("Day 3: System design, scenarios, question bank, quiz, cheat sheet", "Day 3: Coding practice, system design, scenarios, question bank, quiz", 1),
]

E["home"] = dict(te="<b>Docker Engine 29</b>, <b>Compose</b> (<code>docker compose</code>), <b>BuildKit/buildx</b> కోసం రాసిన guide ఇది. ECS Managed Instances, ECS Express Mode ఇప్పుడు ఉన్నాయి. App Runner కొత్త customers కి లేదు. AgentCore Runtime ARM64 containers ని run చేస్తుంది. ఉదాహరణల్లో AWS account ID <code>123456789012</code>. తెలుగులో ప్రతి lesson యొక్క మొదటి (“అర్థం”) tab ఉంటుంది; code, details, interview answers English లోనే ఉంటాయి.")
E["versions"] = dict(te="Container tools త్వరగా మారతాయి. ఏ Docker version కొత్తది, Engine 29 లో ఏం మారింది, AWS ఏ services ని చేర్చింది లేదా ఆపింది అనేది interviewers అడుగుతారు. ఆ ప్రస్తుత స్థితి ఈ page లో ఉంది.",
 q=[("A teammate suggests App Runner for a new API. What do you say?", ["Good choice", "It is closed to new customers; use ECS Express Mode", "Use EMR"], 1, "AWS itself points new users to ECS Express Mode."),
    ("What is the largest Fargate task on ECS today?", ["4 vCPU / 30 GB", "16 vCPU / 120 GB", "32 vCPU / 244 GB"], 2, "Raised in June 2026. Many blogs still say 16 / 120.")])

# ---------------- foundations ----------------
E["why"] = dict(te="Container అంటే మీ code ని, అది run అవ్వడానికి <b>కావాల్సిన ప్రతిదానితో కలిపి</b> ఒకే package చేయడం: Python version, libraries, system packages, config. అదే package మీ laptop, CI, EC2, Fargate, Lambda లో ఒకేలా run అవుతుంది. “నా machine లో పనిచేస్తోంది” అనే సమస్య పోతుంది.",
 k=("A Glue job with <code>--additional-python-modules</code> and a Lambda with layers are both ways of saying “run my code with these libraries”. A container image is the same idea, taken all the way: it carries the libraries, the Python version and the operating system files too.",
    "Glue job లో <code>--additional-python-modules</code>, Lambda లో layers — రెండూ “ఈ libraries తో నా code run చెయ్యి” అని చెప్పడమే. Container image కూడా అదే ఆలోచన, కానీ పూర్తిగా: libraries తో పాటు Python version, OS files కూడా తీసుకెళ్తుంది."),
 a=anim(("Same box, every machine", "ఒకే box, అన్ని machines లో"), 330, [
   B(20,14,160,62,"","Your laptop","Python 3.13|pyarrow 21","=1"), B(220,14,160,62,"r","Server","Python 3.9|no pyarrow","=1"), T(200,110,"ModuleNotFoundError","r","=1"),
   B(110,14,180,84,"a","Container image","your code|Python 3.13 + pyarrow|OS files","2"),
   L("M150 98 L70 196","a","3"),L("M200 98 V196","a","3"),L("M250 98 L330 196","a","3"),
   P("M150 98 L70 196","=3"),P("M200 98 V196","=3"),P("M250 98 L330 196","=3"),
   B(12,200,116,56,"t","Laptop","runs","3"),B(142,200,116,56,"t","Fargate","runs","3"),B(272,200,116,56,"t","Lambda","runs","3"),
   T(200,292,"Same image, same result","g","4"),T(200,312,"Test once, run anywhere","s","4")],
  [("Without containers, your script depends on whatever is installed on each machine.", "Container లేకపోతే, మీ script ఆ machine లో install అయి ఉన్న వాటి మీద ఆధారపడుతుంది."),
   ("Pack the code and everything it needs into one image.", "Code ని, దానికి కావాల్సినవన్నీ ఒకే image లో pack చేయండి."),
   ("Copy that image to any machine that can run containers.", "Containers run చేయగల ఏ machine కైనా ఆ image ని పంపండి."),
   ("It behaves the same everywhere, because nothing outside the image matters.", "Image బయట ఉన్నవేవీ ముఖ్యం కాదు కాబట్టి ప్రతిచోటా ఒకేలా పనిచేస్తుంది.")]),
 q=[("What does a container share with its host?", ["The Linux kernel", "Python libraries", "Nothing at all"], 0, "Only the kernel is shared. Everything else comes from the image."),
    ("Your Lambda zip is over 250 MB because of pyarrow. What helps?", ["More memory", "A container image (up to 10 GB)", "A longer timeout"], 1, "Same Lambda, different packaging.")])

E["internals"] = dict(te="Linux లోని మూడు features కలిస్తే container: <b>namespaces</b> process కి ఏం <i>కనిపించాలో</i>, <b>cgroups</b> అది ఎంత <i>వాడాలో</i> నిర్ణయిస్తాయి. <b>Layered filesystem</b> దానికి సొంత root folder ఇస్తుంది. Docker వీటిని మీ కోసం set చేస్తుంది.",
 k=("When a Glue worker dies because it ran out of memory, YARN killed it for crossing its limit. A container works the same way: cross the memory limit and the Linux kernel kills the process. You see <b>exit code 137</b>.",
    "Glue worker memory దాటితే YARN దాన్ని kill చేస్తుంది. Container లో కూడా అంతే: memory limit దాటితే Linux kernel process ని kill చేస్తుంది. మీకు <b>exit code 137</b> కనిపిస్తుంది."),
 a=anim(("A process becomes a container", "ఒక process container గా ఎలా మారుతుంది"), 340, [
   F(10,10,380,270,"zone","Linux host (one kernel)"),
   B(30,40,120,50,"","nginx","other process"),B(30,210,120,50,"","postgres","other process"),
   B(210,110,150,60,"a","python job.py","just a process"),
   R(190,84,188,150,"wall","2"),T(284,102,"namespaces: walls","o","2"),
   T(284,192,"sees only itself: PID 1","s","2"),
   R(206,202,156,14,"meter","3"),R(206,202,70,14,"m-ok","=3"),R(206,202,156,14,"m-bad","4"),T(284,230,"cgroup limit: 2 GB","s","3"),
   X(348,126,"=4"),T(200,306,"Killed. Exit code 137 (out of memory)","r","=4")],
  [("Your job starts as a normal Linux process next to others.", "మీ job మామూలు Linux process గానే మొదలవుతుంది."),
   ("Namespaces build walls. The job sees only its own files, network and processes.", "Namespaces గోడలు కడతాయి. Job కి సొంత files, network, processes మాత్రమే కనిపిస్తాయి."),
   ("A cgroup adds a meter. Here the job may use at most 2 GB.", "Cgroup ఒక meter పెడుతుంది. ఇక్కడ గరిష్టం 2 GB."),
   ("If the job loads a 5 GB file, the meter fills and the kernel kills it.", "Job 5 GB file load చేస్తే meter నిండి, kernel దాన్ని kill చేస్తుంది.")]),
 q=[("Which feature limits memory?", ["Namespaces", "cgroups", "Layers"], 1, "Namespaces = what it can see. cgroups = how much it can use."),
    ("A container is deleted. What happens to a file it wrote to /app/out.csv?", ["It is gone", "It stays on the host", "It goes to S3"], 0, "The writable layer is deleted with the container. Write results to S3 or a volume.")])

E["stack"] = dict(te="<b>Image</b> అంటే మార్చలేని template (layers + config). <b>Container</b> అంటే ఆ image యొక్క run అవుతున్న copy. <b>OCI</b> అనే standard వల్ల Docker తో build చేసిన image ECS, EKS, Lambda, Podman లో కూడా run అవుతుంది.",
 k=("Image and container are like a Glue <b>job definition</b> and a <b>job run</b>. One definition, many runs.", "Image, container అనేవి Glue <b>job definition</b>, <b>job run</b> లాంటివి. ఒక definition, ఎన్నో runs."),
 q=[("You start three containers from one image. How many copies of the image layers are on disk?", ["One, shared", "Three", "Six"], 0, "Read-only layers are shared. Each container adds only a thin writable layer."),
    ("Which reference can never point to different content later?", ["my-etl:latest", "my-etl:1.4", "my-etl@sha256:9f2c…"], 2, "A digest is the fingerprint of the content.")])
E["tools"] = dict(te="<b>Docker Engine</b> Linux లో containers run చేసే open-source program. <b>Docker Desktop</b> Mac, Windows కోసం app: లోపల చిన్న Linux VM లో Engine ని run చేస్తుంది, GUI కూడా ఇస్తుంది; పెద్ద companies కి licence కావాలి. EC2, CI లో Engine; laptop లో Desktop లేదా Finch/Podman వాడతారు.",
 q=[("You built on an M-series Mac and the x86 Fargate task says “exec format error”. Why?", ["Wrong IAM role", "The image is arm64, the task is amd64", "The image is too big"], 1, "Build with --platform linux/amd64, or run the task on ARM64."),])
E["install"] = dict(te="ఒకసారి install చేసి మూడు విషయాలు చూడండి: client పనిచేస్తుందా, daemon పనిచేస్తుందా, ఒక image pull చేసి run చేయగలరా.",
 q=[("“Cannot connect to the Docker daemon” usually means…", ["The image is missing", "The Docker service or Desktop is not running", "Your Dockerfile is wrong"], 1, "Start Docker Desktop, or on EC2: sudo systemctl start docker."),])

# ---------------- CLI ----------------
E["lifecycle"] = dict(te="Container కొన్ని stages లో వెళ్తుంది: <b>created → running → exited → removed</b>. కొన్ని commands దాన్ని ఒక stage నుంచి ఇంకోదానికి మారుస్తాయి. ఇవి అలవాటయ్యే వరకు practice చేయండి.",
 k=("<code>docker run</code> is like starting a Glue job run. <code>docker logs</code> is its CloudWatch log. <code>docker inspect</code> is the run details page with the final status.", "<code>docker run</code> అంటే Glue job run start చేయడం. <code>docker logs</code> అంటే దాని CloudWatch log. <code>docker inspect</code> అంటే final status ఉన్న run details page."),
 a=anim(("One container's life", "ఒక container జీవితం"), 300, [
   B(20,20,110,50,"g","Image","postgres:17"),L("M130 45 H258","o","1"),T(194,36,"docker run","m","1"),P("M130 45 H258","=1"),
   B(262,20,118,50,"t","Running","PID 1 alive","1 !1,2"),
   B(262,110,118,50,"p","psql","docker exec","=2"),L("M321 110 V74","","=2"),
   L("M321 70 V196","","3"),T(312,140,"docker stop","m","3","end"),
   B(262,200,118,54,"w","Exited","data still inside","3 !3"),
   L("M262 218 C170 210 200 70 258 58","","4"),T(150,170,"docker start","m","4"),
   L("M262 236 H138","o","5"),T(200,262,"docker rm","m","5"),B(20,206,114,50,"r","Removed","layer deleted","5 !5")],
  [("docker run takes an image, creates a container and starts it.", "docker run image నుంచి container create చేసి start చేస్తుంది."),
   ("docker exec runs an extra command inside the running container.", "docker exec run అవుతున్న container లోపల ఇంకో command run చేస్తుంది."),
   ("docker stop asks politely (SIGTERM), waits 10 seconds, then forces it.", "docker stop ముందు మర్యాదగా అడుగుతుంది (SIGTERM), 10 seconds ఆగి, తర్వాత బలవంతంగా ఆపుతుంది."),
   ("docker start brings the same container back with its files.", "docker start అదే container ని దాని files తో తిరిగి తెస్తుంది."),
   ("docker rm deletes it, including everything it wrote inside.", "docker rm దాన్ని, లోపల రాసినవన్నీ కలిపి delete చేస్తుంది.")]),
 q=[("Your job container finished and docker ps shows nothing. How do you see it?", ["docker images", "docker ps -a", "docker top"], 1, "docker ps lists only running containers."),
    ("What is the difference between docker run and docker exec?", ["None", "run makes a new container; exec uses a running one", "exec is faster"], 1, "This is a common first interview question.")])

E["runflags"] = dict(te="<code>docker run</code> లో వాడే దాదాపు ప్రతి option కి ECS task definition లో సమానమైన field ఉంటుంది. ఇక్కడ నేర్చుకుంటే AWS JSON సులభంగా అర్థమవుతుంది.",
 a=anim(("What -p 8080:80 does", "-p 8080:80 ఏం చేస్తుంది"), 280, [
   F(10,10,380,196,"zone","Your laptop"),B(24,70,96,60,"","Browser","localhost:8080"),
   F(196,40,180,150,"wall","container"),B(222,80,130,60,"t","Web server","listens on :80"),
   X(172,100,"=1"),T(200,234,"Port 80 is inside the walls: refused","r","=1"),
   B(150,82,44,36,"o","8080","","2"),L("M120 100 H148","o","2"),L("M194 100 H220","o","2"),P("M120 100 H222","=3"),
   T(200,234,"-p 8080:80  =  outside : inside","o","2"),T(200,256,"Left is your laptop. Right is the container.","s","3")],
  [("The server listens on port 80, but only inside the container.", "Server port 80 లో ఉంది, కానీ container లోపల మాత్రమే."),
   ("-p opens a door: port 8080 outside leads to port 80 inside.", "-p ఒక తలుపు తెరుస్తుంది: బయట 8080, లోపల 80."),
   ("Now the browser reaches the server through the door.", "ఇప్పుడు browser ఆ తలుపు ద్వారా server ని చేరుతుంది.")]),
 q=[("In -p 5433:5432, which port do you type on your laptop?", ["5432", "5433", "Both work"], 1, "Outside : inside. Use 5433 when 5432 is already taken on your laptop."),
    ("-v \"$PWD/src\":/app/src:ro. What does ro do?", ["Runs as root", "Makes the folder read-only in the container", "Removes it on exit"], 1, "Good for config and credentials folders.")])

E["images"] = dict(te="Images మీ laptop లో, registries లో ఉంటాయి. <b>pull</b> అంటే దింపుకోవడం, <b>tag</b> అంటే registry ని సూచించే పేరు పెట్టడం, <b>push</b> అంటే పైకి పంపడం.",
 a=anim(("Push sends only what is new", "Push కొత్తవాటిని మాత్రమే పంపుతుంది"), 300, [
   F(10,10,170,220,"zone","Laptop: sales-etl:1.5"),F(220,10,170,220,"zone","ECR"),
   B(24,180,142,38,"g","python:3.13-slim"),B(24,134,142,38,"g","pip packages"),B(24,88,142,38,"a","your code v1.4","","=1"),B(24,88,142,38,"o","your code v1.5","","2"),
   B(234,180,142,38,"g","python:3.13-slim"),B(234,134,142,38,"g","pip packages"),B(234,88,142,38,"a","your code v1.4"),
   T(200,200,"✓","g","3"),T(200,156,"✓","g","3"),T(200,258,"“Layer already exists”","g","=3"),
   L("M166 106 C190 60 200 56 232 58","o","4"),P("M166 106 C190 60 200 56 232 58","=4"),B(234,40,142,38,"o","your code v1.5","","4"),T(200,258,"Upload: 2 MB instead of 300 MB","o","4")],
  [("ECR already holds version 1.4.", "ECR లో 1.4 ఇప్పటికే ఉంది."),
   ("You change the code and build 1.5. Only the top layer is new.", "Code మార్చి 1.5 build చేశారు. పై layer మాత్రమే కొత్తది."),
   ("docker push compares fingerprints and skips layers ECR has.", "docker push fingerprints పోల్చి, ECR లో ఉన్న layers ని వదిలేస్తుంది."),
   ("Only the new layer travels.", "కొత్త layer మాత్రమే వెళ్తుంది.")]),
 q=[("What does docker tag do?", ["Copies the image", "Adds another name to the same image", "Uploads it"], 1, "No data is copied. That is why it is instant."),
    ("What does the latest tag mean?", ["The newest image", "Nothing special: it is the default name", "Production"], 1, "It only moves when someone pushes to it.")])
E["cleanup"] = dict(te="Docker పాత images, ఆగిపోయిన containers, build cache, వాడని volumes తో disk ని నింపేస్తుంది. ఎంత వాడుతోందో చూసి, జాగ్రత్తగా శుభ్రం చేయడం నేర్చుకోండి.",
 q=[("Which command can delete your local Postgres data?", ["docker image prune", "docker volume prune -a", "docker builder prune"], 1, "Named volumes hold your data."),
    ("An image crashes the moment it starts. How do you look inside?", ["docker run --rm -it --entrypoint sh IMAGE", "docker exec -it IMAGE sh", "docker logs IMAGE"], 0, "exec needs a running container, so replace the entrypoint with a shell.")])

# ---------------- Dockerfiles ----------------
E["dfbasics"] = dict(te="Dockerfile ఒక recipe. ప్రతి line ఒక instruction. Files ని మార్చే instructions (<code>RUN</code>, <code>COPY</code>, <code>ADD</code>) కొత్త layer తయారు చేస్తాయి. <code>docker build</code> ఆ recipe ని run చేసి image ఇస్తుంది.",
 k=("Think of how you would set up a new EC2 box for a script: pick an OS, make a folder, install packages, copy the script, set the start command. A Dockerfile is that checklist written down, in the same order.", "ఒక script కోసం కొత్త EC2 ని ఎలా set చేస్తారు? OS ఎంచుకోవడం, folder చేయడం, packages install, script copy, start command. Dockerfile అదే checklist, అదే order లో."),
 a=anim(("Each line adds a layer", "ప్రతి line ఒక layer చేర్చుతుంది"), 320, [
   T(12,40,"FROM python:3.13-slim","m","!1","start"),T(12,80,"WORKDIR /app","m","2","start"),T(12,120,"COPY requirements.txt .","m","2","start"),T(12,160,"RUN pip install -r …","m","3","start"),T(12,200,"COPY src/ ./src/","m","4","start"),T(12,240,'CMD ["python","job.py"]',"m","5","start"),
   B(232,226,156,40,"g","OS + Python","","1 !1"),B(232,182,156,40,"","requirements.txt","","2 !2"),B(232,138,156,40,"w","pandas, boto3","","3 !3"),B(232,94,156,40,"a","your code","","4 !4"),B(232,50,156,40,"p","start command","no files, only a note","5 !5"),T(310,30,"Image","b"),T(200,300,"Build runs top to bottom. The stack grows upward.","s")],
  [("FROM chooses the starting point: a small OS with Python.", "FROM మొదలుపెట్టే చోటు: Python ఉన్న చిన్న OS."),
   ("COPY brings the package list in first, on its own.", "ముందు package list ని మాత్రమే COPY చేస్తాం."),
   ("RUN executes at build time and saves the result.", "RUN build సమయంలోనే run అయి, result ని save చేస్తుంది."),
   ("Then your code is copied on top.", "తర్వాత మీ code పైన చేరుతుంది."),
   ("CMD runs nothing now. It records what to run when a container starts.", "CMD ఇప్పుడు ఏమీ run చేయదు. Container start అయినప్పుడు ఏం run చేయాలో రాసి పెడుతుంది.")]),
 q=[("When does RUN pip install execute?", ["Every time a container starts", "Once, when the image is built", "When you push"], 1, "RUN is build time. CMD and ENTRYPOINT are start time."),
    ("What does EXPOSE 8080 do?", ["Opens the port to your laptop", "Only documents the port", "Blocks other ports"], 1, "You still need -p, or portMappings in ECS.")])

E["cmdentry"] = dict(te="<b>ENTRYPOINT</b> అంటే ఎప్పుడూ run అయ్యే program. <b>CMD</b> అంటే దానికి default arguments. <code>docker run</code> లో image పేరు తర్వాత రాసింది, లేదా ECS <code>command</code>, CMD ని మాత్రమే మారుస్తుంది.",
 k=("A Glue job has a fixed script and default job parameters, and you can pass different parameters for one run. ENTRYPOINT is the script. CMD is the default parameters.", "Glue job లో script మారదు, default job parameters ఉంటాయి, ఒక run కి వేరే parameters ఇవ్వవచ్చు. ENTRYPOINT అంటే script. CMD అంటే default parameters."),
 a=anim(("Who gets replaced?", "ఏది మారుతుంది?"), 260, [
   B(14,40,170,50,"a","ENTRYPOINT","python job.py"),B(214,40,172,50,"w","CMD","--date today","=1,2"),
   T(200,24,"In the Dockerfile","s"),T(200,130,"$ docker run etl","m","=2"),T(200,130,"$ docker run etl --date 2026-12-01","m","=3,4"),
   X(300,65,"=3"),B(214,40,172,50,"o","your arguments","--date 2026-12-01","4"),
   L("M200 142 V176","","2"),B(40,180,320,46,"t","python job.py --date today","","=2"),B(40,180,320,46,"t","python job.py --date 2026-12-01","","=4")],
  [("The image says: always run job.py, and use “today” unless told otherwise.", "Image చెప్పేది: ఎప్పుడూ job.py run చెయ్యి; వేరే చెప్పకపోతే “today” వాడు."),
   ("No extra arguments: the default is used.", "Extra arguments లేవు: default వాడుతుంది."),
   ("You pass arguments: CMD is thrown away completely.", "Arguments ఇస్తే CMD పూర్తిగా పోతుంది."),
   ("ENTRYPOINT stays, your arguments take CMD's place.", "ENTRYPOINT అలాగే ఉంటుంది, CMD స్థానంలో మీ arguments వస్తాయి.")]),
 q=[('ENTRYPOINT ["python","job.py"], CMD ["--env","dev"]. You run: docker run etl --date 2026-12-01. Is --env passed?', ["Yes", "No, CMD was replaced as a whole"], 1, "CMD is replaced, not merged. Pass both if you need both."),
    ("Why write CMD as a JSON array?", ["It looks nicer", "So your program is PID 1 and receives the stop signal", "It is faster"], 1, "With the plain string form a shell sits in between.")])

E["caching"] = dict(te="ఒక instruction, దాని inputs మారకపోతే BuildKit పాత layer ని మళ్లీ వాడుతుంది. ఒక layer మారితే <b>దాని తర్వాత ఉన్నవన్నీ మళ్లీ build అవుతాయి</b>. అందుకే తక్కువగా మారేవి (dependencies) పైన, తరచుగా మారేది (మీ code) కింద పెట్టండి.",
 k=("It is like a Step Functions redrive: finished steps are skipped and work restarts from the first step that changed.", "Step Functions redrive లాంటిది: పూర్తైన steps వదిలేసి, మారిన మొదటి step నుంచి మొదలవుతుంది."),
 q=[("COPY . . comes before RUN pip install. You fix a typo in README. What happens?", ["Nothing rebuilds", "All packages are installed again", "Only README is rebuilt"], 1, "COPY . . changed, so every later step runs again."),
    ("CI builds are always slow even with a good order. Why?", ["CI machines start with an empty cache", "CI ignores Dockerfiles", "Wrong region"], 0, "Store the cache in ECR or the GitHub Actions cache.")])

E["multistage"] = dict(te="Multi-stage build లో ఒక stage compilers, build tools తో కావాల్సినవి తయారు చేస్తుంది. తర్వాత ఫలితాన్ని మాత్రమే శుభ్రమైన చిన్న final stage లోకి copy చేస్తాం. Image చిన్నగా ఉంటే త్వరగా pull అవుతుంది, security issues తక్కువ.",
 a=anim(("Cook in one kitchen, serve on a clean plate", "ఒక వంటగదిలో వండి, శుభ్రమైన ప్లేట్ లో వడ్డించడం"), 310, [
   F(10,10,180,230,"zone","Stage 1: builder"),B(24,40,152,40,"r","gcc, git, headers","","1"),B(24,90,152,40,"r","pip cache","","1"),B(24,150,152,46,"t","/app/.venv","installed packages","1 !2"),
   F(210,10,180,230,"zone","Stage 2: runtime"),B(224,180,152,46,"g","python:3.13-slim","clean","2"),
   L("M176 172 H222","o","3"),P("M176 172 H222","=3"),B(224,124,152,46,"t","/app/.venv","copied","3"),
   X(160,60,"4"),X(160,110,"4"),T(100,264,"Thrown away","r","4"),T(300,264,"Shipped to ECR","g","4"),T(200,294,"1.2 GB  →  about 300 MB","b","4")],
  [("The builder stage has heavy tools and installs the packages.", "Builder stage లో పెద్ద tools ఉంటాయి, packages install అవుతాయి."),
   ("A second FROM starts again from a clean, small base.", "రెండో FROM శుభ్రమైన చిన్న base నుంచి మళ్లీ మొదలవుతుంది."),
   ("COPY --from=builder takes only the finished packages.", "COPY --from=builder పూర్తైన packages ని మాత్రమే తీసుకుంటుంది."),
   ("The tools never reach the final image. The sizes are an example.", "ఆ tools final image లోకి రావు. Sizes ఉదాహరణ మాత్రమే.")]),
 q=[("Which stage ends up in ECR?", ["All of them", "The last one", "The largest one"], 1, "Unless you choose another with --target."),
    ("Why avoid alpine for pandas or pyarrow?", ["It has no Python", "Its C library differs, so prebuilt packages may not fit", "It costs more"], 1, "slim uses glibc, which most prebuilt wheels expect.")])

E["buildkit"] = dict(te="<code>docker build</code> వెనుక ఉన్న engine BuildKit. Senior engineers తెలుసుకోవాల్సిన మూడు: <b>cache mounts</b> (packages మళ్లీ download కాకుండా), <b>secret mounts</b> (password image లో మిగలకుండా), <b>multi-platform builds</b> (Intel, ARM రెండింటికీ).",
 a=anim(("One tag, two processors", "ఒక tag, రెండు processors"), 300, [
   B(110,10,180,46,"a","buildx build","--platform amd64,arm64"),L("M160 56 L90 96","","1"),L("M240 56 L310 96","","1"),
   B(20,100,150,46,"w","amd64 image","Intel / AMD","1"),B(230,100,150,46,"p","arm64 image","Graviton / Mac M","1"),
   L("M95 146 L170 176","","2"),L("M305 146 L230 176","","2"),B(110,180,180,46,"g","sales-etl:1.5","index: one name","2 !2"),
   B(230,250,150,40,"p","Graviton Fargate","","3"),L("M305 250 V148","o","=3"),P("M260 226 L305 148","=3"),
   B(20,250,150,40,"w","x86 Fargate","","4"),L("M95 250 V148","o","=4"),P("M140 226 L95 148","=4")],
  [("buildx builds the same Dockerfile twice, once per processor type.", "buildx అదే Dockerfile ని రెండుసార్లు, processor కి ఒకసారి build చేస్తుంది."),
   ("Both are pushed under one tag. The tag points to an index.", "రెండూ ఒకే tag కింద push అవుతాయి. Tag ఒక index ని సూచిస్తుంది."),
   ("A Graviton machine asks for the tag and gets the arm64 copy.", "Graviton machine అదే tag అడిగితే arm64 copy వస్తుంది."),
   ("An Intel machine asks for the same tag and gets amd64.", "Intel machine అదే tag అడిగితే amd64 వస్తుంది.")]),
 q=[("You pass a token with ARG. Is it safe?", ["Yes, ARG disappears", "No, it can be read from the image history"], 1, "Use RUN --mount=type=secret."),])
E["pyspark-image"] = dict(te="Data engineers Docker ని ఎక్కువగా AWS services ని local గా అనుకరించడానికి వాడతారు: Glue jobs offline run చేయడం, సరైన Spark version తో PySpark test చేయడం, MWAA లాంటి Airflow run చేయడం. వీటి కోసం AWS images ఇస్తుంది.",
 k=("You normally wait for a Glue run to find a typo. With the Glue image you run the same script and <code>pytest</code> on your laptop first.", "Typo కనుక్కోవడానికి కూడా Glue run కోసం ఆగాల్సి వస్తుంది కదా. Glue image తో అదే script ని, <code>pytest</code> ని ముందు మీ laptop లో run చేయవచ్చు."),
 q=[("Can you deploy a custom image to AWS Glue itself?", ["Yes, from ECR", "No. The Glue image is for local development and tests"], 1, "For custom Spark images in AWS, look at EMR Serverless or EMR on EKS."),])

# ---------------- volumes/networks/compose ----------------
E["storage"] = dict(te="Container ని remove చేస్తే దాని files కూడా పోతాయి. Data ఉంచుకోవాలన్నా, laptop తో files పంచుకోవాలన్నా storage ని <b>mount</b> చేయాలి: named volume (Docker చూసుకుంటుంది), bind mount (మీ folder), tmpfs (memory).",
 k=("Lambda's <code>/tmp</code> disappears with the execution environment, so you write results to S3. Containers follow the same rule.", "Lambda లో <code>/tmp</code> environment తో పాటే పోతుంది, అందుకే results ని S3 లో రాస్తారు. Containers కి కూడా అదే rule."),
 a=anim(("The container dies, the volume stays", "Container పోయినా volume ఉంటుంది"), 290, [
   B(30,20,150,60,"t","Postgres v1","container","=1,2"),X(105,50,"=3"),B(30,20,150,60,"r","removed","docker rm","=3"),B(220,20,150,60,"t","Postgres v2","new container","4"),
   B(110,190,180,64,"w","volume: pgdata","48,211 rows","1 !3"),L("M105 80 L160 188","a","=1,2"),P("M105 80 L160 188","=2"),L("M295 80 L240 188","a","4"),P("M240 188 L295 80","=4"),T(200,278,"-v pgdata:/var/lib/postgresql/data","m")],
  [("The database folder is mounted from a volume outside the container.", "Database folder container బయట ఉన్న volume నుంచి mount అయింది."),
   ("Rows are written into the volume.", "Rows ఆ volume లో రాస్తారు."),
   ("Remove the container. The volume is untouched.", "Container ని remove చేశారు. Volume కి ఏమీ కాలేదు."),
   ("A new container with the same volume finds all the rows.", "అదే volume తో కొత్త container కి rows అన్నీ దొరుకుతాయి.")]),
 q=[("You want code edits to show up in a running container at once. Use…", ["A named volume", "A bind mount", "tmpfs"], 1, "A bind mount maps your real folder into the container."),
    ("Where should a Fargate job write its result?", ["/app/output", "S3", "The task's ephemeral disk"], 1, "Task disk is deleted when the task stops.")])

E["networks"] = dict(te="ప్రతి container కి సొంత network ఉంటుంది. మీరు చేసిన ఒకే network లో ఉన్న containers ఒకదాన్ని ఒకటి <b>పేరుతో</b> పిలుచుకోగలవు. బయటి వాళ్ళు <b>publish చేసిన ports</b> ద్వారానే చేరగలరు.",
 a=anim(("The localhost trap", "localhost ఉచ్చు"), 300, [
   F(10,10,380,230,"zone","network: sales-dev"),B(30,60,140,70,"a","etl","container"),B(240,60,140,70,"t","postgres","container :5432"),
   T(100,160,"host=localhost","m","=1,2"),L("M60 60 C40 20 140 20 130 56","o","=2"),P("M60 60 C40 20 140 20 130 56","=2"),T(200,272,"Connection refused: etl is calling itself","r","=2"),
   T(100,160,"host=postgres","m","3"),L("M170 95 H238","o","4"),P("M170 95 H238","=4"),B(120,184,160,40,"p","Docker DNS","postgres → 172.18.0.3","=3"),T(200,272,"Connected","g","=4")],
  [("Your ETL code connects to localhost, as it did on your laptop.", "Laptop లో లాగే మీ ETL code localhost కి connect అవుతోంది."),
   ("Inside a container, localhost means this container. There is no database here.", "Container లోపల localhost అంటే ఆ container నే. అక్కడ database లేదు."),
   ("Use the service name. Docker's DNS turns it into an address.", "Service పేరు వాడండి. Docker DNS దాన్ని address గా మారుస్తుంది."),
   ("The request reaches the database container.", "Request database container కి చేరుతుంది.")]),
 q=[("Two containers are in the same ECS task. How do they talk?", ["By service name", "Over localhost", "Through a load balancer"], 1, "Containers in one task share one network interface. Different from Compose."),
    ("Your API works inside the container but the port mapping gives nothing. Likely cause?", ["It listens on 127.0.0.1 instead of 0.0.0.0", "The image is too large", "Wrong tag"], 0, "Listen on 0.0.0.0 inside containers.")])

E["compose"] = dict(te="చాలా containers ఉన్న app ని ఒకే YAML file లో రాస్తే అది Compose: services, images, env vars, ports, volumes. <code>docker compose up</code> మొత్తం stack ని start చేస్తుంది. Local data stack కి ఇదే standard పద్ధతి.",
 k=("A Compose file is to your laptop what a CloudFormation template is to an AWS account: one file describes everything, one command creates it, one command removes it.", "AWS account కి CloudFormation template ఎలాగో, మీ laptop కి Compose file అలాగ: ఒక file లో అన్నీ, ఒక command తో create, ఒక command తో remove."),
 a=anim(("Waiting for a healthy database", "Database healthy అయ్యే వరకు ఆగడం"), 280, [
   T(200,26,"$ docker compose up","m"),B(120,44,160,56,"w","postgres","starting…","=1,2"),B(120,44,160,56,"t","postgres","healthy","3"),
   T(200,124,"pg_isready ? no","r","=2"),T(200,124,"pg_isready ? yes","g","=3"),
   B(120,190,160,56,"","etl","waiting","=1,2,3"),L("M200 100 V188","o","4"),P("M200 100 V188","=4"),B(120,190,160,56,"a","etl","running","4"),T(200,270,"depends_on: condition: service_healthy","m")],
  [("Compose starts Postgres first. The ETL waits.", "Compose ముందు Postgres ని start చేస్తుంది. ETL ఆగుతుంది."),
   ("The container is running, but the database is not ready yet.", "Container run అవుతోంది కానీ database ఇంకా ready కాలేదు."),
   ("The healthcheck passes.", "Healthcheck pass అయింది."),
   ("Only now does the ETL start, so it never hits “connection refused”.", "ఇప్పుడే ETL start అవుతుంది, కాబట్టి “connection refused” రాదు.")]),
 q=[("depends_on without a condition waits for…", ["The database to be ready", "Only the container to start", "Nothing"], 1, "That is why jobs sometimes fail on the first run."),
    ("Which command also deletes the data volumes?", ["docker compose down", "docker compose down -v", "docker compose stop"], 1, "Use -v only when you want a clean start.")])
E["localstack"] = dict(te="LocalStack అనేది AWS లా ప్రవర్తించే container: S3, SQS, Lambda, DynamoDB మొదలైనవి <code>localhost:4566</code> లో. మీ boto3 code ని అక్కడికి point చేస్తే AWS bill లేకుండా integration tests run చేయవచ్చు.",
 q=[("How do you point boto3 at LocalStack without changing code?", ["Set AWS_ENDPOINT_URL", "Install another SDK", "Use a VPN"], 0, "Set it only on your laptop and in CI."),])

# ---------------- ECR ----------------
E["ecr"] = dict(te="Amazon ECR మీ AWS account లోపల images ని దాచే చోటు, IAM తో రక్షణ ఉంటుంది. ECS, Lambda, EKS, Batch, AgentCore అక్కడి నుంచే pull చేస్తాయి. ఒక <b>repository</b> లో ఒక image యొక్క tags అన్నీ ఉంటాయి.",
 k=("ECR is to images what S3 is to your Glue scripts: you upload the artefact there, and the service reads it when a run starts.", "Glue scripts కి S3 ఎలాగో, images కి ECR అలాగ: అక్కడ upload చేస్తారు, run start అయినప్పుడు service అక్కడి నుంచి చదువుతుంది."),
 a=anim(("From laptop to running task", "Laptop నుంచి running task వరకు"), 330, [
   B(120,10,160,50,"a","Laptop or CI","docker build","1 !1"),B(20,120,130,50,"w","IAM","12-hour token","2"),L("M150 60 L90 118","","=2"),L("M100 118 L170 62","o","=2"),
   L("M200 60 V198","a","3"),P("M200 60 V198","=3"),T(212,130,"docker push","m","3","start"),
   B(110,202,180,50,"p","ECR","data/sales-etl:1.5","1 !3"),L("M200 252 V276","a","4"),P("M200 252 V278","=4"),B(110,280,180,44,"t","Fargate task","","4 !4")],
  [("Build the image and give it the full ECR name.", "Image build చేసి పూర్తి ECR పేరు పెట్టండి."),
   ("aws ecr get-login-password gives a token that lasts 12 hours.", "aws ecr get-login-password 12 గంటలు పనిచేసే token ఇస్తుంది."),
   ("docker push uploads the layers.", "docker push layers ని upload చేస్తుంది."),
   ("When a task starts, ECS pulls the image using the execution role.", "Task start అయినప్పుడు ECS execution role తో image ని pull చేస్తుంది.")]),
 q=[("Push says “no basic auth credentials”. What is missing?", ["The tag", "docker login to ECR, or the token expired", "The Dockerfile"], 1, "Run get-login-password again and pipe it to docker login."),])
E["ecr-ops"] = dict(te="CI నెలకు వందల images push చేస్తుంది. <b>Lifecycle policy</b> పాతవాటిని తీసేస్తుంది, <b>scanning</b> security issues కనుక్కుంటుంది, <b>pull-through cache</b> Docker Hub images ని ECR లో దాస్తుంది, <b>replication</b> వేరే Region కి copy చేస్తుంది.",
 k=("A lifecycle policy in ECR works like an S3 lifecycle rule.", "ECR lifecycle policy, S3 lifecycle rule లాంటిదే."),
 q=[("CI fails with Docker Hub “toomanyrequests”. Best fix?", ["Retry forever", "ECR pull-through cache", "A bigger runner"], 1, "Each base image is fetched once, then served from your ECR."),])
E["tagging"] = dict(te="Tag అంటే మీరు పెట్టే పేరు, అది మారవచ్చు. Digest అంటే content యొక్క fingerprint, అది మారదు. మంచి tags ఏ code run అవుతుందో చెబుతాయి; digest అది మారలేదని హామీ ఇస్తుంది.",
 q=[("Production broke and everyone deployed :latest. Why is rollback hard?", ["latest is slow", "You cannot tell which image was running before", "ECR deletes it"], 1, "Tag with the git commit and roll back to the previous one."),])

# ---------------- choose / ECS ----------------
E["choose"] = dict(te="ఒకే image ని AWS లో చాలా చోట్ల run చేయవచ్చు. తేడా: job ఎంతసేపు run అవుతుంది, మీరు ఎంత manage చేయాలి, ఎలా scale అవుతుంది, ఎంత ఖర్చు. సరైనది ఎంచుకుని <b>కారణం</b> చెప్పడం interview లో ముఖ్యం.",
 k=("You already make this choice between Glue Python Shell, Glue Spark and Lambda. Containers add one main option: a long single-machine job on Fargate.", "Glue Python Shell, Glue Spark, Lambda మధ్య ఈ ఎంపిక మీరు ఇప్పటికే చేస్తున్నారు. Containers తో ఇంకో ముఖ్యమైన option వస్తుంది: ఒకే machine మీద ఎక్కువసేపు run అయ్యే job కి Fargate."),
 a=anim(("Four jobs, four homes", "నాలుగు jobs, నాలుగు చోట్లు"), 330, [
   B(100,10,200,50,"g","Check one S3 file","20 seconds, 1 GB","=1"),B(100,10,200,50,"g","Nightly Polars job","2 hours, 40 GB","=2"),B(100,10,200,50,"g","Join 2 TB of data","needs many machines","=3"),B(100,10,200,50,"g","Reprocess 5,000 files","independent, retryable","=4"),B(100,10,200,50,"g","AI agent","chat sessions","=5"),
   B(14,120,176,50,"o","Lambda","up to 15 min, 10 GB","!1"),B(210,120,176,50,"t","ECS Fargate","no time limit","!2"),B(14,190,176,50,"a","Glue / EMR","distributed Spark","!3"),B(210,190,176,50,"w","AWS Batch","queues, array jobs","!4"),B(112,260,176,50,"p","AgentCore Runtime","one microVM a session","!5"),
   P("M200 60 L102 118","=1"),P("M200 60 L298 118","=2"),P("M200 60 L102 188","=3"),P("M200 60 L298 188","=4"),P("M200 60 V258","=5")],
  [("Short and triggered by an event: Lambda.", "చిన్నది, event తో మొదలయ్యేది: Lambda."),
   ("Long, heavy, but fits on one machine: a Fargate task.", "ఎక్కువసేపు, పెద్దది, కానీ ఒకే machine లో సరిపోతుంది: Fargate."),
   ("Too big for one machine: Spark on Glue or EMR.", "ఒక machine కి సరిపోదు: Glue లేదా EMR లో Spark."),
   ("Thousands of separate jobs: AWS Batch.", "వేల సంఖ్యలో వేరువేరు jobs: AWS Batch."),
   ("An agent that holds conversations: AgentCore Runtime.", "సంభాషణలు నడిపే agent: AgentCore Runtime.")]),
 q=[("A pandas job needs 45 minutes and 30 GB. Where?", ["Lambda", "ECS Fargate", "App Runner"], 1, "Over 15 minutes and over 10 GB rules out Lambda."),
    ("What are the first two things to ask about a job?", ["Language and team", "How long it runs and how much memory it needs", "Region and account"], 1, "Those two answers remove most options.")])

E["ecs-concepts"] = dict(te="Amazon ECS అంటే containers ని run చేసి చూసుకునే AWS service. <b>Task definition</b> లో ఏం run చేయాలో రాస్తారు; ECS దాన్ని <b>task</b> గా run చేస్తుంది. <b>Service</b> ఎప్పుడూ N tasks run అవుతూ ఉండేలా చూస్తుంది. ఒకసారి run అయ్యే job కి standalone task.",
 k=("Map it to Glue: <b>task definition</b> = job definition, <b>task</b> = job run, <b>Fargate</b> = the workers you never see. A <b>service</b> is new: it is a job that should never end.", "Glue తో పోల్చండి: <b>task definition</b> = job definition, <b>task</b> = job run, <b>Fargate</b> = మీకు కనిపించని workers. <b>Service</b> కొత్తది: ఎప్పటికీ ఆగకూడని job."),
 a=anim(("A service heals itself", "Service తనంతట తానే సరిచేసుకుంటుంది"), 300, [
   B(110,10,180,50,"p","Task definition","ingest-worker:17","1 !1"),L("M200 60 V86","","2"),F(10,90,380,170,"zone","Service: keep 3 tasks running"),
   B(26,130,106,70,"t","Task 1","running","2"),B(147,130,106,70,"t","Task 2","running","=2,4"),B(268,130,106,70,"t","Task 3","running","2"),B(147,130,106,70,"r","Task 2","crashed","=3"),X(200,165,"=3"),
   T(200,238,"wanted 3, have 3","g","=2,4"),T(200,238,"wanted 3, have 2","r","=3"),P("M200 60 V130","=4"),T(200,286,"Nobody was paged","s","=4")],
  [("The task definition is the recipe: image, CPU, memory, roles.", "Task definition ఒక recipe: image, CPU, memory, roles."),
   ("The service starts three tasks from it.", "Service దాని నుంచి మూడు tasks start చేస్తుంది."),
   ("One task crashes. Wanted and actual no longer match.", "ఒక task crash అయింది. కావాల్సిన సంఖ్య, ఉన్న సంఖ్య సరిపోవడం లేదు."),
   ("ECS starts a replacement from the same recipe.", "ECS అదే recipe తో కొత్తది start చేస్తుంది.")]),
 q=[("A nightly ETL should be a…", ["Service with desired count 1", "Standalone task (RunTask)", "Cluster"], 1, "In a service, ECS would restart the job every time it finished."),
    ("What is a Kubernetes pod called in ECS?", ["Service", "Task", "Cluster"], 1, "Both are one or more containers that share a network.")])

E["taskdef"] = dict(te="<code>docker run</code> లో నేర్చుకున్నవన్నీ task definition లో కలుస్తాయి: image, CPU/memory, env, secrets, logs, user, health check. దీన్ని ఒక్కో line గా చదవండి.",
 k=("Read it in four groups: <b>what</b> to run (image, command), <b>how big</b> (cpu, memory), <b>who</b> it is (two roles), <b>where output goes</b> (logs). Everything else is optional.", "నాలుగు groups గా చదవండి: <b>ఏం</b> run చేయాలి (image, command), <b>ఎంత పెద్దది</b> (cpu, memory), <b>ఎవరి permissions</b> (రెండు roles), <b>logs ఎక్కడికి</b>. మిగతావి optional."),
 q=[("You change one environment variable. What happens to the task definition?", ["It is edited in place", "A new revision is created", "The cluster restarts"], 1, "Revisions never change, which makes rollback easy."),
    ("cpu: \"2048\" means…", ["2048 cores", "2 vCPU", "2 GB"], 1, "1024 units are one vCPU.")])

E["roles"] = dict(te="ECS లో ఎక్కువగా అడిగే ప్రశ్న ఇది. <b>Execution role</b> ని <b>ECS</b> మీ task ని <b>start</b> చేయడానికి వాడుతుంది. <b>Task role</b> ని <b>మీ code</b> <b>run</b> అవుతున్నప్పుడు వాడుతుంది.",
 k=("A Glue job has one IAM role for everything. ECS splits that role in two: one for setting up, one for your code.", "Glue job కి అన్నింటికీ ఒకే IAM role. ECS దాన్ని రెండుగా విడదీస్తుంది: setup కి ఒకటి, మీ code కి ఒకటి."),
 a=anim(("Two roles, two moments", "రెండు roles, రెండు సమయాలు"), 320, [
   B(14,14,180,50,"w","Execution role","used by ECS","!1,2"),B(206,14,180,50,"t","Task role","used by your code","!3,4"),
   L("M20 150 H384",""),T(20,142,"task starts","s","","start"),T(382,142,"code runs","s","","end"),R(196,120,3,60,"m-warn"),
   B(20,180,166,40,"w","1. pull image from ECR","","1"),B(20,228,166,40,"w","2. read the secrets","","2"),B(214,180,166,40,"t","3. read s3://raw","","3"),B(214,228,166,40,"t","4. write s3://curated","","4"),
   P("M104 64 V180","=1"),P("M104 64 V228","=2"),P("M296 64 V180","=3"),P("M296 64 V228","=4"),T(200,300,"Before your code | After it starts","b")],
  [("Before your code exists, ECS pulls the image with the execution role.", "మీ code మొదలవ్వకముందే ECS execution role తో image ని pull చేస్తుంది."),
   ("Still the execution role: ECS reads secrets and prepares logging.", "ఇంకా execution role నే: secrets చదివి, logging సిద్ధం చేస్తుంది."),
   ("Your code starts. boto3 now uses the task role.", "మీ code మొదలైంది. ఇప్పుడు boto3 task role ని వాడుతుంది."),
   ("AccessDenied in your logs? Fix the task role.", "మీ logs లో AccessDenied వస్తే task role ని సరిచేయండి.")]),
 q=[("CannotPullContainerError: not authorized. Which role?", ["Task role", "Execution role"], 1, "The task has not started, so your code is not involved."),
    ("boto3 raises AccessDenied on s3:PutObject. Which role?", ["Task role", "Execution role"], 0, "Your code is running, so it is the task role."),
    ("A value in the secrets block cannot be read. Which role?", ["Task role", "Execution role"], 1, "ECS reads it before your container starts.")])

E["fargate"] = dict(te="Fargate అంటే containers కి serverless compute. “2 vCPU, 8 GB కావాలి” అని చెబితే AWS మీ task ని సొంత microVM లో run చేస్తుంది. Instances, patching ఏమీ లేవు. వాడిన seconds కి మాత్రమే bill (కనీసం 1 నిమిషం).",
 k=("Fargate is to containers what Glue is to Spark: you ask for a size, AWS finds the machines and you pay while it runs.", "Spark కి Glue ఎలాగో containers కి Fargate అలాగ: size చెబితే AWS machines చూసుకుంటుంది, run అయినంతసేపే bill."),
 a=anim(("What happens after RunTask", "RunTask తర్వాత ఏం జరుగుతుంది"), 330, [
   B(90,10,220,46,"","PROVISIONING","microVM + network card","1 !1"),L("M200 56 V76","","2"),B(90,80,220,46,"w","PENDING","pull image, read secrets","2 !2"),L("M200 126 V146","","3"),B(90,150,220,46,"t","RUNNING","your code works","3 !3"),L("M200 196 V216","","4"),B(90,220,220,46,"g","STOPPED","exit code 0","4 !4"),
   T(330,38,"~10–30 s","s","1","start"),T(322,108,"image size","o","2","start"),T(200,300,"Billing: from image pull until STOPPED","b","4")],
  [("AWS finds space and attaches a network interface.", "AWS చోటు కనుక్కుని network interface తగిలిస్తుంది."),
   ("The image is pulled. A smaller image makes this step shorter.", "Image pull అవుతుంది. చిన్న image అయితే ఈ step త్వరగా అవుతుంది."),
   ("Your entrypoint runs.", "మీ entrypoint run అవుతుంది."),
   ("The process ends and the task stops. Exit code 0 means success.", "Process ముగిసి task ఆగుతుంది. Exit code 0 అంటే success.")]),
 q=[("A task sits in PENDING and then fails. Where do you look first?", ["Your Python code", "Image pull, secrets and network route", "Auto scaling"], 1, "Your code has not started yet."),
    ("Fargate Spot is a good fit for…", ["A payment API with one task", "A retryable nightly batch", "A database"], 1, "It can be interrupted with a 2-minute warning.")])
E["ec2cap"] = dict(te="కొన్నిసార్లు Fargate సరిపోదు: GPU కావాలి, చాలా ఎక్కువ RAM కావాలి, లేదా చిన్న tasks ని పెద్ద machine లో కుదిస్తే చవక. అప్పుడు రెండు options: మీరే చూసుకునే EC2, లేదా AWS చూసుకునే <b>ECS Managed Instances</b>.",
 q=[("You need a GPU but do not want to patch servers. Choose…", ["Fargate", "ECS Managed Instances", "Self-managed EC2"], 1, "Fargate has no GPUs. Managed Instances patches for you."),])
E["express"] = dict(te="Web app లేదా API ని AWS లో పెట్టడానికి అతి త్వరైన దారి Express Mode. Image, port, health check path, రెండు IAM roles ఇస్తే ECS మీ account లో Fargate service, HTTPS URL ఉన్న load balancer, auto scaling అన్నీ తయారు చేస్తుంది.",
 q=[("Is Express Mode right for a nightly batch job?", ["Yes", "No, it is for HTTP services"], 1, "Use RunTask from EventBridge Scheduler or Step Functions."),])

E["ecsnet"] = dict(te="awsvpc mode లో ప్రతి task కి మీ VPC లో సొంత IP, security group ఉంటాయి. Users నుంచి traffic load balancer ద్వారా, ఇతర services నుంచి Service Connect ద్వారా వస్తుంది.",
 k=("You have seen this with Glue connections: a job in a private subnet needs an S3 endpoint and a security group that allows the traffic. Fargate tasks have the same needs, plus a route to ECR.", "Glue connections తో ఇది చూసే ఉంటారు: private subnet లో job కి S3 endpoint, సరైన security group కావాలి. Fargate tasks కి కూడా అంతే, అదనంగా ECR కి దారి కావాలి."),
 a=anim(("Why the image pull times out", "Image pull ఎందుకు time out అవుతుంది"), 330, [
   F(10,10,260,210,"zone","VPC: private subnet"),B(30,90,110,56,"t","Fargate task","no public IP"),B(296,30,94,46,"p","ECR","api, dkr"),B(296,90,94,46,"w","S3","image layers"),B(296,150,94,46,"","Logs","CloudWatch"),
   L("M140 104 L250 60","","=1"),X(258,56,"=1"),T(200,250,"No route out: i/o timeout","r","=1"),
   B(176,38,80,30,"a","endpoint","","2"),L("M140 104 L176 62","a","2"),L("M256 53 H294","a","2"),P("M140 104 L176 58 L294 53","=2"),
   B(176,98,80,30,"a","gateway","","3"),L("M140 116 H174","a","3"),L("M256 113 H294","a","3"),P("M140 116 L294 113","=3"),
   B(176,158,80,30,"a","endpoint","","4"),L("M140 132 L176 166","a","4"),L("M256 173 H294","a","4"),P("M140 132 L176 173 L294 173","=4"),
   T(200,250,"ecr.api + ecr.dkr + S3 gateway + logs","g","=4"),T(200,274,"or one NAT gateway for everything","s","4")],
  [("The task has no path to ECR, so the pull hangs.", "Task కి ECR కి దారి లేదు, కాబట్టి pull ఆగిపోతుంది."),
   ("Add interface endpoints for ecr.api and ecr.dkr.", "ecr.api, ecr.dkr కి interface endpoints పెట్టండి."),
   ("Layers are stored in S3, so the S3 gateway endpoint is needed too. People forget this one.", "Layers S3 లో ఉంటాయి, కాబట్టి S3 gateway endpoint కూడా కావాలి. దీన్నే చాలామంది మర్చిపోతారు."),
   ("Add logs, and secretsmanager if you use secrets.", "Logs కి, secrets వాడితే secretsmanager కి కూడా పెట్టండి.")]),
 q=[("You added ecr.api and ecr.dkr endpoints and the pull still hangs. What is missing?", ["The S3 gateway endpoint", "A bigger task", "A public IP"], 0, "ECR hands out links to layers in S3."),
    ("An ALB target group for Fargate must use target type…", ["instance", "ip", "lambda"], 1, "Each task has its own IP.")])

E["scaling"] = dict(te="ECS service <b>tasks సంఖ్యని</b> పెంచడం, తగ్గించడం Application Auto Scaling చేస్తుంది. Fargate తో ఇంతే చాలు. EC2 అయితే capacity provider machines ని కూడా సరిపడా పెంచుతుంది.",
 a=anim(("Scaling on the queue", "Queue చూసి scale చేయడం"), 300, [
   T(200,24,"SQS queue","b"),R(40,36,320,26,"meter"),R(40,36,40,26,"m-ok","=1"),R(40,36,310,26,"m-bad","=2"),R(40,36,150,26,"m-warn","=3"),R(40,36,16,26,"m-ok","=4"),
   T(200,86,"100 messages","s","=1"),T(200,86,"2,000 messages","s","=2"),T(200,86,"700 messages","s","=3"),T(200,86,"20 messages","s","=4"),
   *[B(24+i%5*72,120+i//5*60,62,48,"t","task","", "1" if i==0 else "3" if i==0 else "=2,3" if i<5 else "=3") for i in range(10)],
   T(200,264,"1 task: 100 each","g","=1"),T(200,264,"2,000 ÷ 5 = 400 each: too many, add more","r","=2"),T(200,264,"10 tasks work together","o","=3"),T(200,264,"Back to 1 task: you stop paying for 9","g","=4")],
  [("A quiet day. One worker keeps up.", "ప్రశాంతమైన రోజు. ఒక worker చాలు."),
   ("A big load arrives. Messages per task go above the target.", "పెద్ద load వచ్చింది. ఒక్కో task కి messages target దాటాయి."),
   ("ECS keeps adding tasks until each has a fair share.", "ఒక్కోదానికి సరిపడా పని వచ్చే వరకు ECS tasks చేర్చుతుంది."),
   ("The queue drains and tasks are removed.", "Queue ఖాళీ అయ్యాక tasks తగ్గుతాయి.")]),
 q=[("Queue workers wait on a slow API, so CPU stays at 5%. Will CPU scaling help?", ["Yes", "No, scale on messages per task"], 1, "Pick the metric that shows waiting work."),])
E["deploys"] = dict(te="Deploy అంటే service ని కొత్త task definition revision కి మార్చడం. ECS పాత tasks ని కొత్తవాటితో మారుస్తుంది. కొత్తవి fail అయితే తనంతట తానే పాతదానికి తిరిగి వెళ్లగలదు.",
 q=[("New tasks keep failing after a deploy. What rolls back by itself?", ["Auto scaling", "The deployment circuit breaker with rollback on", "ECR"], 1, "Turn it on for every service."),])

E["batchtasks"] = dict(te="Data jobs ఎక్కువగా <b>standalone tasks</b>: start, process, exit. వాటిని ఎవరైనా start చేసి, result ని చూడాలి: EventBridge Scheduler, Step Functions, Airflow, లేదా AWS Batch.",
 k=("You already use <code>glue:startJobRun.sync</code> in Step Functions. <code>ecs:runTask.sync</code> is its twin. It waits, and it fails the state when the job fails.", "Step Functions లో <code>glue:startJobRun.sync</code> ఇప్పటికే వాడి ఉంటారు. <code>ecs:runTask.sync</code> దాని జంట. Job అయ్యే వరకు ఆగి, fail అయితే state ని fail చేస్తుంది."),
 a=anim(("Step Functions waits for the exit code", "Step Functions exit code కోసం ఆగుతుంది"), 310, [
   B(20,20,150,50,"a","Curate state","ecs:runTask.sync","1 !1,2"),L("M170 45 H226","o","1"),P("M170 45 H226","=1"),B(230,20,150,50,"t","Fargate task","running","1"),T(95,92,"waiting…","s","=2"),
   L("M305 70 V130","","3"),B(230,134,150,46,"g","exit code 0","","=3"),B(230,134,150,46,"r","exit code 1","","4"),L("M230 157 H174","","3"),
   B(20,134,150,46,"t","Next state","Glue crawler","=3"),B(20,134,150,46,"w","Retry","after 60 seconds","=4"),B(20,134,150,46,"r","Catch","send SNS alert","=5"),L("M95 134 V74","o","=4"),P("M95 134 V74","=4"),T(200,240,"Your only contract with the outside: the exit code","b"),T(200,262,"sys.exit(1) on failure, always","m")],
  [("The state starts a Fargate task.", "State ఒక Fargate task ని start చేస్తుంది."),
   ("With .sync it waits until the task stops.", ".sync తో task ఆగే వరకు ఎదురుచూస్తుంది."),
   ("Exit code 0: move on.", "Exit code 0: తర్వాత state కి వెళ్తుంది."),
   ("Exit code 1: the Retry rule starts it again.", "Exit code 1: Retry rule మళ్లీ start చేస్తుంది."),
   ("Still failing: Catch sends the alert.", "ఇంకా fail అయితే Catch alert పంపుతుంది.")]),
 q=[("Your job catches every exception, logs it and ends normally. What does Step Functions see?", ["A failure", "Success, because the exit code is 0"], 1, "A silent failure. Log it, then sys.exit(1)."),
    ("Why must batch jobs be idempotent?", ["To run faster", "Because retries will run them again"], 1, "Overwrite the date partition or use MERGE.")])

E["secrets"] = dict(te="Image అన్ని environments లో ఒకటే ఉండాలి; config, secrets run అయ్యేటప్పుడు ఇవ్వాలి. ECS Secrets Manager లేదా SSM నుంచి secrets చదివి environment variables గా ఇస్తుంది. Image లో గానీ, task definition లో గానీ password కనిపించదు.",
 q=[("A password was rotated at noon. A task started at 11:00 uses…", ["The new password", "The old one until the task is replaced"], 1, "Injected secrets are read once, at start."),
    ("You find ENV DB_PASSWORD=… in a Dockerfile. What now?", ["Delete the line and move on", "Rotate the password and remove the line"], 1, "The old image layers still contain it.")])
E["logging"] = dict(te="Container లు stdout/stderr కి log చేయాలి; వాటిని CloudWatch కి పంపడం platform పని. Metrics కోసం Container Insights ఆన్ చేయండి.",
 k=("The same as Lambda: you <code>print</code>, and CloudWatch has it.", "Lambda లాగే: మీరు <code>print</code> చేస్తే CloudWatch లో ఉంటుంది."),
 q=[("Your app writes to /var/log/app.log inside the container. What is the problem?", ["It is slower", "The file disappears with the task and never reaches CloudWatch"], 1, "Log to stdout."),])
E["ecsexec"] = dict(te="ECS Exec అంటే AWS లోని tasks కి <code>docker exec</code>. Fargate లో కూడా పనిచేస్తుంది. SSM ద్వారా వెళ్తుంది, కాబట్టి SSH, open ports అవసరం లేదు.",
 q=[("ECS Exec fails with a permission error. Which role needs ssmmessages?", ["Execution role", "Task role"], 1, "The session runs inside your running container."),])
E["ecscost"] = dict(te="Bill = compute size × time, దానికి NAT data, load balancers, logs కలుస్తాయి. ఎక్కువ savings: సరైన size, ARM, Spot, image pulls కి NAT బదులు endpoints.",
 q=[("Which change is usually free of risk for a retryable nightly job?", ["Fargate Spot on ARM64", "Removing logs", "Running it in a public subnet"], 0, "The job must be safe to retry and the image must support arm64."),])

# ---------------- lambda / agentcore / batch / eks ----------------
E["lambda-img"] = dict(te="Lambda code ని zip బదులు container image నుంచి run చేయగలదు. Image <b>10 GB</b> వరకు ఉండవచ్చు (zip అయితే 250 MB), కాబట్టి pandas, pyarrow, DuckDB సులభంగా పడతాయి. మిగతావన్నీ అలాగే: 15 నిమిషాలు, 10 GB memory.",
 a=anim(("Cold start, then warm", "Cold start, తర్వాత warm"), 300, [
   B(20,20,110,46,"g","Event 1","","1"),B(20,20,110,46,"g","Event 2","","=4"),
   F(170,10,220,220,"zone","Execution environment"),B(186,40,188,40,"w","Load image","","1 !1"),B(186,90,188,40,"w","Import pandas, boto3","code outside handler","2 !2"),B(186,150,188,56,"t","lambda_handler()","code inside handler","3 !3,4"),
   P("M130 43 H186","=1"),P("M130 43 L186 178","=4"),T(200,262,"Cold start: all three steps","o","=1,2,3"),T(200,262,"Warm: only the handler runs","g","=4"),T(200,284,"Create clients outside the handler","s","4")],
  [("The first event needs a new environment.", "మొదటి event కి కొత్త environment కావాలి."),
   ("Code outside the handler runs once.", "Handler బయట ఉన్న code ఒకసారి మాత్రమే run అవుతుంది."),
   ("Then the handler runs.", "తర్వాత handler run అవుతుంది."),
   ("The next event reuses the environment and skips the slow part.", "తర్వాతి event అదే environment ని వాడి, నెమ్మదైన భాగాన్ని వదిలేస్తుంది.")]),
 q=[("You pushed a fix to the same ECR tag, but Lambda still runs old code. Why?", ["Cache in ECR", "Lambda keeps the old digest until update-function-code"], 1, "Add that call to your pipeline."),])
E["lambda-vs"] = dict(te="“Files process చేయాలి; ఏ compute?” — ఈ ప్రశ్న తరచుగా వస్తుంది. Numbers తో సమాధానం చెప్పండి: ఎంతసేపు, ఎంత memory, ఒకే machine సరిపోతుందా.",
 q=[("6 GB CSV files arrive hourly; each takes 25 minutes on one machine. Pick…", ["Lambda", "Fargate task", "Glue with 50 workers"], 1, "Over 15 minutes, but one machine is enough."),
    ("A daily join of 800 GB. Pick…", ["Fargate", "Glue or EMR Serverless"], 1, "Distributed data needs Spark.")])

E["agentcore"] = dict(te="Bedrock AgentCore Runtime AI agents (LangGraph, Strands, మీ సొంత code), MCP servers ని host చేస్తుంది. లోపల మీ agent ఒక <b>container</b>, చిన్న contract పాటించాలి. ప్రతి user session కి వేరే microVM, 8 గంటల వరకు.",
 a=anim(("One request to your agent", "మీ agent కి ఒక request"), 330, [
   B(20,20,120,46,"","User A","session 1","1"),B(260,20,120,46,"","User B","session 2","4"),
   F(10,110,180,170,"wall","microVM 1","1"),F(210,110,180,170,"wall","microVM 2","4"),
   B(30,140,140,44,"p","Your container","arm64, port 8080","1"),B(230,140,140,44,"p","Same image","own memory","4"),
   T(100,212,"GET /ping","m","=2"),T(100,232,"Healthy","g","=2"),T(100,212,"POST /invocations","m","3"),T(100,232,"streams the answer","s","3"),
   P("M80 66 V140","=1,3"),P("M320 66 V140","=4"),T(200,310,"Users never share memory or files","b","4")],
  [("A session starts. AgentCore runs your image in a new microVM.", "Session మొదలైంది. AgentCore మీ image ని కొత్త microVM లో run చేస్తుంది."),
   ("It checks /ping to see if the container is healthy.", "Container బాగుందో లేదో /ping తో చూస్తుంది."),
   ("The prompt arrives at /invocations.", "Prompt /invocations కి వస్తుంది."),
   ("Another user gets a separate microVM from the same image.", "ఇంకో user కి అదే image నుంచి వేరే microVM వస్తుంది.")]),
 q=[("Your agent runs on an Intel laptop but fails on AgentCore. First check?", ["The prompt", "The image platform: it must be linux/arm64"], 1, "Build with --platform linux/arm64."),])

E["awsbatch"] = dict(te="AWS Batch అంటే ECS/EKS మీద నడిచే job queue. Jobs submit చేస్తే, Batch వాటిని queue లో పెట్టి, machines తెచ్చి, fail అయితే retry చేసి, పని లేనప్పుడు సున్నాకి తగ్గిస్తుంది.",
 a=anim(("An array job fans out", "Array job పని పంచుతుంది"), 300, [
   B(110,10,180,46,"a","submit-job","array size 4","1 !1"),L("M200 56 V82","","1"),B(110,86,180,40,"w","Job queue","","1"),
   *[L(f"M200 126 L{56+i*96} 160","","2") for i in range(4)],*[B(12+i*96,164,88,54,"t",f"index {i}",f"file {i}","2" if i!=2 else "=2,4") for i in range(4)],B(204,164,88,54,"r","index 2","Spot reclaimed","=3"),X(248,191,"=3"),
   *[P(f"M200 126 L{56+i*96} 164","=2") for i in range(4)],P("M200 126 L248 164","=4"),T(200,250,"Only the failed child runs again","g","=4")],
  [("One submit, four children.", "ఒకే submit, నాలుగు children."),
   ("Each child reads its index and picks its own file.", "ప్రతి child తన index చదివి తన file తీసుకుంటుంది."),
   ("One child loses its Spot machine.", "ఒక child Spot machine పోయింది."),
   ("Batch retries just that child.", "Batch ఆ child ని మాత్రమే retry చేస్తుంది.")]),
 q=[("How does a child know which file is its own?", ["AWS_BATCH_JOB_ARRAY_INDEX", "Random choice", "The job name"], 0, "Use it to pick a line from a manifest."),])
E["eks"] = dict(te="Kubernetes open-source orchestrator; Amazon EKS దాని control plane ని నడుపుతుంది. కావాల్సిన స్థితిని YAML లో రాస్తే controllers దాన్ని నిజం చేస్తాయి. Data teams కి Spark on K8s, EMR on EKS, Airflow ద్వారా ఎదురవుతుంది.",
 k=("Learn it by translation: pod = task, Deployment = service, Job = RunTask, Pod Identity = task role, node = the EC2 machine underneath.", "అనువాదంలా నేర్చుకోండి: pod = task, Deployment = service, Job = RunTask, Pod Identity = task role, node = కింద ఉన్న EC2 machine."),
 a=anim(("kubectl apply, step by step", "kubectl apply ఒక్కో step గా"), 320, [
   B(110,10,180,44,"a","kubectl apply","Job: curate-sales","1 !1"),L("M200 54 V76","","1"),B(110,80,180,44,"p","API server","saves what you want","1"),
   L("M200 124 V146","","2"),B(110,150,180,40,"w","Scheduler","who has 8 GB free?","2 !2"),
   B(14,230,176,64,"","Node 1","2 GB free"),B(210,230,176,64,"","Node 2","16 GB free","=1,2,3 !3"),B(210,230,176,64,"t","Node 2","pod running","=4"),L("M240 190 L290 228","o","3"),P("M240 190 L290 228","=3")],
  [("You send YAML. Kubernetes stores it as the wanted state.", "మీరు YAML పంపుతారు. Kubernetes దాన్ని కావాల్సిన స్థితిగా దాస్తుంది."),
   ("The scheduler looks for a node with enough room.", "Scheduler తగినంత చోటు ఉన్న node ని వెతుకుతుంది."),
   ("Node 2 fits.", "Node 2 సరిపోతుంది."),
   ("The node pulls the image and starts the pod. No room anywhere? The pod stays Pending.", "Node image pull చేసి pod ని start చేస్తుంది. ఎక్కడా చోటు లేకపోతే pod Pending లో ఉంటుంది.")]),
 q=[("A pod is stuck in Pending. First command?", ["kubectl logs", "kubectl describe pod", "kubectl delete"], 1, "The Events at the bottom say why. There are no logs yet."),])
E["emr"] = dict(te="కొన్ని AWS data services మీ సొంత image ని అనుమతిస్తాయి: EMR Serverless, EMR on EKS, SageMaker. Cluster ని AWS చూసుకుంటుంది, libraries మీవి. Glue, MWAA లో Docker local testing కి మాత్రమే.",
 q=[("Your Spark job needs a native library. Which service accepts your own image?", ["Glue", "EMR Serverless"], 1, "Extend the AWS EMR Serverless base image and push to ECR."),])

# ---------------- security / cicd ----------------
E["security"] = dict(te="Container security కి నాలుగు భాగాలు: image <b>లో ఏముంది</b>, అది <b>ఎలా run అవుతుంది</b>, అది <b>ఏం చేరుకోగలదు</b>, దాన్ని <b>ఎవరు మార్చగలరు</b>. Healthcare, pharma clients నాలుగింటినీ audit చేస్తారు.",
 q=[("Which one line improves almost any Dockerfile?", ["USER 1000", "EXPOSE 22", "FROM ubuntu:latest"], 0, "If the app is broken into, the attacker is not root."),
    ("Is it fine to mount /var/run/docker.sock into a container?", ["Yes", "No, it gives control of the host"], 1, "Anyone with the socket can start a privileged container.")])
E["cicd"] = dict(te="Standard pipeline: pull request లో image build చేసి test; main కి merge అయ్యాక build, scan, git commit tag తో ECR కి push, ECS కి deploy. GitHub AWS లోకి OIDC తో వెళ్తుంది, కాబట్టి AWS keys దాచాల్సిన పని లేదు.",
 a=anim(("From git push to production", "git push నుంచి production వరకు"), 380, [
   *[B(100,10+i*60,200,44,c,t,sub,f"{i+1} !{i+1}") for i,(c,t,sub) in enumerate([("a","git push","commit 3f9a1c2"),("p","OIDC","short-lived AWS login"),("w","Build and test","cached layers"),("r","Scan","stop on critical issues"),("g","Push to ECR","sales-api:3f9a1c2"),("t","ECS deploy","new revision, wait")])],
   *[L(f"M200 {54+i*60} V{68+i*60}","",str(i+2)) for i in range(5)],*[P(f"M320 {32+i*60} V{92+i*60}",f"={i+1}") for i in range(5)]],
  [("A merge to main starts the workflow.", "main కి merge అవ్వగానే workflow మొదలవుతుంది."),
   ("GitHub proves who it is and gets temporary AWS access. No stored keys.", "GitHub తానెవరో నిరూపించి తాత్కాలిక AWS access పొందుతుంది. Keys దాచడం లేదు."),
   ("The image is built once and tests run inside it.", "Image ఒకసారి build అవుతుంది, tests దాని లోపలే run అవుతాయి."),
   ("A critical vulnerability stops the pipeline.", "Critical vulnerability ఉంటే pipeline ఆగుతుంది."),
   ("The tag is the commit, so you always know what is running.", "Tag అంటే commit, కాబట్టి ఏది run అవుతుందో ఎప్పుడూ తెలుస్తుంది."),
   ("ECS rolls out the new revision and the job waits until it is stable.", "ECS కొత్త revision ని rollout చేస్తుంది, stable అయ్యే వరకు job ఆగుతుంది.")]),
 q=[("Why OIDC instead of access keys in GitHub secrets?", ["It is faster", "Nothing long-lived can leak"], 1, "Credentials expire after the job."),
    ("The deploy role gets AccessDenied on iam:PassRole. Why does it need that?", ["To create users", "To hand the task and execution roles to ECS"], 1, "Limit it to those two role ARNs.")])
E["iac"] = dict(te="Clusters, services, roles, schedules అన్నీ code లో ఉండాలి, pull request లో review అవ్వాలి. CDK, Terraform రెండింటిలో ఎక్కువ పని తగ్గించే ready-made constructs/modules ఉంటాయి.",
 q=[("CI deployed revision 43. Terraform apply puts the service back to 42. Fix?", ["Stop using CI", "ignore_changes on task_definition, and agree who owns the image tag"], 1, "Two tools must not both own the same field."),])

# ---------------- projects ----------------
E["p1"] = dict(te="లక్ష్యం: నిన్నటి raw files ని S3 నుంచి చదివి, శుభ్రం చేసి, partitioned Parquet గా రాసే Python job, రోజూ రాత్రి 2 గంటలకు; fail అయితే alert. Data engineering లో ఎక్కువగా కనిపించే container పని ఇదే.",
 a=anim(("The nightly run", "రాత్రి run"), 330, [
   B(100,10,200,44,"a","EventBridge Scheduler","02:00","1 !1"),L("M200 54 V74","","2"),B(100,78,200,44,"t","Fargate task","sales-etl:1.5","2 !2,3"),
   B(12,160,150,44,"g","S3 raw","dt=2026-12-22","2"),B(238,160,150,44,"g","S3 curated","dt=2026-12-22","3 !3"),P("M90 160 L160 122","=2"),P("M240 122 L310 160","=3"),L("M90 160 L158 124","","2"),L("M242 124 L310 158","","3"),
   B(100,240,200,44,"r","exit code 1","","4"),L("M200 122 V238","","4"),T(200,306,"EventBridge rule → SNS → your phone","r","4")],
  [("The schedule fires.", "Schedule మొదలవుతుంది."),
   ("The task starts and reads yesterday's files.", "Task start అయి నిన్నటి files చదువుతుంది."),
   ("It overwrites one date partition, so running twice is safe.", "ఒక date partition ని overwrite చేస్తుంది, కాబట్టి రెండుసార్లు run అయినా పర్వాలేదు."),
   ("If it fails, a rule on the exit code alerts you.", "Fail అయితే exit code మీద rule మీకు alert పంపుతుంది.")]))
E["p2"] = dict(te="లక్ష్యం: vendor file రాగానే Lambda లో త్వరగా validate చేసి, Fargate లో process చేసి, tables refresh చేయడం; retries, error routing తో, ప్రతి run ఒకేచోట కనిపించేలా.")
E["p3"] = dict(te="లక్ష్యం: SQS నుంచి requests తీసుకుని, vendor API ని పిలిచి, JSON ని S3 లో పెట్టే workers. Backlog ని బట్టి 0 నుంచి 40 tasks వరకు scale అవుతాయి.")
E["p4"] = dict(te="లక్ష్యం: Athena ని query చేసే చిన్న REST API ద్వారా sales metrics ని dashboard కి ఇవ్వడం. ECS Express Mode, GitHub Actions తో deploy.")
E["p5"] = dict(te="లక్ష్యం: “రాత్రి pipeline ఎందుకు fail అయింది?” కి సమాధానం చెప్పే agent. Step Functions history, ECS stopped reasons, CloudWatch Logs చదువుతుంది. AgentCore Runtime లో ARM64 container గా run అవుతుంది.")

# ---------------- troubleshooting / design ----------------
E["exitcodes"] = dict(te="Container ఆగినప్పుడు exit code మొదటి clue. 128 కంటే ఎక్కువ అయితే “signal తో kill అయింది” అని అర్థం (code − 128).",
 a=anim(("Polite stop, then forced stop", "ముందు మర్యాదగా, తర్వాత బలవంతంగా"), 290, [
   T(100,24,"Handles SIGTERM","b"),T(300,24,"Ignores SIGTERM","b"),
   B(30,40,140,46,"t","Running","","1"),B(230,40,140,46,"t","Running","","1"),
   L("M100 86 V116","o","2"),L("M300 86 V116","o","2"),T(200,106,"SIGTERM","o","2"),
   B(30,120,140,46,"w","Saves its work","","2"),B(230,120,140,46,"r","Keeps going","","2"),
   L("M100 166 V196","","3"),B(30,200,140,46,"g","Exits by itself","0 or 143","3"),
   T(300,188,"30 s pass…","s","=3"),L("M300 166 V196","o","4"),T(240,188,"SIGKILL","r","4"),B(230,200,140,46,"r","Killed","137","4")],
  [("Two tasks are running and ECS wants to stop them.", "రెండు tasks run అవుతున్నాయి, ECS వాటిని ఆపాలి."),
   ("Both get SIGTERM: please finish.", "రెండింటికీ SIGTERM వస్తుంది: దయచేసి ముగించండి."),
   ("The left one saves its work and leaves.", "ఎడమది పని save చేసుకుని ముగిస్తుంది."),
   ("The right one ignored it. After the timeout it is killed: 137, and half-written output.", "కుడిది పట్టించుకోలేదు. Time అయ్యాక kill: 137, సగం రాసిన output.")]),
 q=[("Exit code 137. What are the two usual reasons?", ["Bad arguments, or a missing file", "Out of memory, or it ignored SIGTERM", "Wrong role, or wrong region"], 1, "Check OOMKilled first."),
    ("Exit code 127?", ["Command not found", "Out of memory", "Success"], 0, "A typo, or the program is not on PATH.")])
E["errors"] = dict(te="Container సమస్యలు ఎక్కువగా కొన్ని errors నుంచే వస్తాయి. Message ని గుర్తుపట్టి, మూడు కారణాలు తెలుసుకుని, వరుసగా check చేయండి.",
 k=("Ask one question first: <b>did my code start?</b> If there are no logs from your code, look at the image, roles and network. If there are logs, look at the code, memory and task role.", "ముందు ఒక ప్రశ్న: <b>నా code మొదలైందా?</b> మీ code logs లేకపోతే image, roles, network చూడండి. Logs ఉంటే code, memory, task role చూడండి."))
E["design1"] = dict(te="ప్రశ్న: 20 data teams తమ containerised batch jobs ని AWS లో run చేసుకునే platform design చేయండి. పద్ధతి: requirements → design → లోతైన వివరాలు → trade-offs.")
E["design2"] = dict(te="ప్రశ్న: partners సెకనుకు 5,000 events పంపుతారు. వాటిని నష్టపోకుండా దాచి, 5 నిమిషాల్లో lake లోకి process చేయాలి, 10 రెట్లు ఎక్కువ వచ్చినా తట్టుకోవాలి.")
