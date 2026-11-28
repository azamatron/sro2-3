"""Docker 1–3 тараулар (Understanding Docker, Building your own Docker images) — 18 сұрақ."""

QUESTIONS = [
    # ==================== 1–2 ТАРАУЛАР ====================
    {
        "id": "D02-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "text", "content": "Жергілікті образдар кэшінде kz/greet:v3 образы жоқ. Терминалда бір команда қатарынан екі рет орындалды."},
            {"type": "code", "lang": "bash", "label": "Терминал шығысы", "content": """# Бірінші іске қосу:
> docker run kz/greet:v3
Unable to find image 'kz/greet:v3' locally
v3: Pulling from kz/greet
...
Greetings from kz/greet v3!
My name is:
7c1e0a9b42d1
I'm running on:
Linux 6.6.32 x86_64
My address is:
172.17.0.2

# Екінші іске қосу:
> docker run kz/greet:v3
---------------------
Greetings from kz/greet v3!
My name is:
e58b13f06a2c
I'm running on:
Linux 6.6.32 x86_64
My address is:
172.17.0.2"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Екінші іске қосуда жүктеп алу (pull) туралы жолдар жоқ, себебі Docker kz/greet:v3 образын (image) жергілікті образдар кэшінен тауып, оны қайта пайдаланды.", "explanation": "Дұрыс. Бірінші іске қосуда образ жүктеліп, жергілікті кэште сақталды, сондықтан екінші рет қайта жүктелмеді."},
            {"num": 2, "points": 5, "is_true": False, "text": "Екінші іске қосудағы IP-мекенжай біріншісімен сәйкес келді, демек, екінші docker run командасы біріншідегі сол контейнерді (container) қайта іске қосты.", "explanation": "Дұрыс емес. docker run әрқашан ЖАҢА контейнер құрады — мұны әртүрлі hostname-дер (7c1e0a9b42d1 және e58b13f06a2c) дәлелдейді. Бірінші контейнер аяқталған соң 172.17.0.2 IP-мекенжайы босап, екінші контейнерге берілді."},
            {"num": 3, "points": 5, "is_true": False, "text": "Образды жүктеп алатын және контейнерді құратын — команда терілген docker бағдарламасының өзі (командалық жол интерфейсі, CLI); бұл үшін Docker Engine қажет емес.", "explanation": "Дұрыс емес. Docker CLI тек Docker Engine API-ына сұрау жібереді; образды жүктеу, сақтау және контейнерді іске қосу жұмысын Docker Engine (демон) орындайды."},
            {"num": 4, "points": 5, "is_true": True, "text": "«My name is: 7c1e0a9b42d1» жолы — бірінші контейнер ішіндегі компьютер атауы (hostname); Docker оны контейнер ID-інен алады, сондықтан бұл контейнерге docker container ... командаларында ID-дің алғашқы таңбалары арқылы, мысалы 7c1 деп, жүгінуге болады.", "explanation": "Дұрыс. Docker контейнердің hostname-ін оның қысқа ID-іне теңейді, және бірегей префикс (7c1) арқылы жүгінуге рұқсат береді."},
            {"num": 5, "points": 4, "is_true": True, "text": "Осы екі командадан кейін компьютерде бір kz/greet:v3 образы және одан құрылған екі контейнер бар.", "explanation": "Дұрыс. Образ біреу, ал әр docker run аяқталған (Exited) бөлек контейнер қалдырды."},
        ],
    },
    {
        "id": "D02-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "text", "content": "Хост IP-і: 192.168.1.20. Контейнердегі веб-сервер 80-портты тыңдайды, виртуалды IP — 172.17.0.2."},
            {"type": "code", "lang": "bash", "label": "Командалар", "content": """> docker container run --detach --publish 8181:80 kz/site:v1
b7e20c41d9aa5f0c3e...
> docker container ls
CONTAINER ID   IMAGE        COMMAND              STATUS         PORTS
b7e20c41d9aa   kz/site:v1   "httpd-foreground"   Up 5 seconds   0.0.0.0:8181->80/tcp"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Сол жергілікті желідегі басқа компьютерден сайт бетін http://192.168.1.20:8181 мекенжайы бойынша ашуға болады.", "explanation": "Дұрыс. --publish 8181:80 хосттың 0.0.0.0:8181 портын контейнердің 80-портына бағыттайды, сондықтан желіде хост IP-і мен 8181 порты арқылы ашылады."},
            {"num": 2, "points": 5, "is_true": False, "text": "Сол жергілікті желідегі басқа компьютерден бетті тікелей http://172.17.0.2:80 мекенжайы бойынша да ашуға болады, өйткені контейнердің өз IP-мекенжайы бар.", "explanation": "Дұрыс емес. 172.17.0.2 — тек осы хост ішіндегі оқшауланған Docker желісінің виртуалды мекенжайы, жергілікті желідегі басқа компьютерлер оны көрмейді."},
            {"num": 3, "points": 5, "is_true": False, "text": "--detach жалаушасы веб-сервер сұрауларды қабылдауы үшін қажет: онсыз контейнердегі сервер 80-портты тыңдамас еді.", "explanation": "Дұрыс емес. --detach тек контейнерді фондық режимде іске қосып терминалды босатады; онсыз да сервер 80-портты тыңдайды, тек терминал бос болмайды."},
            {"num": 4, "points": 5, "is_true": True, "text": "Енді docker container run --detach --publish 8182:80 kz/site:v1 орындалса, ондағы сервер де 80-портты тыңдайтынына қарамастан, екінші контейнер іске қосылады.", "explanation": "Дұрыс. Әр контейнердің өз желілік кеңістігі бар (ішкі 80-порттар қақтығыспайды), ал хост порты 8182 бос."},
            {"num": 5, "points": 4, "is_true": False, "text": "Виртуалды машина (VM) сияқты, kz/site:v1 контейнерінің өз операциялық жүйесі бар, сондықтан әр жаңа контейнерге гигабайттаған жад қажет.", "explanation": "Дұрыс емес. Контейнерлер хосттың ОЖ ядросын (kernel) ортақ пайдаланады, сондықтан VM-ге қарағанда өте жеңіл және аз жад алады."},
        ],
    },
    {
        "id": "D02-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "text", "content": "Intel (x86_64) процессоры бар Linux-сервер. Барлық kz/... образдары Intel Linux үшін құрастырылған."},
            {"type": "code", "lang": "bash", "label": "docker container ls --all", "content": """CONTAINER ID   IMAGE          COMMAND               STATUS                      PORTS
e41c09b7aa10   kz/site:v1     "httpd-foreground"    Up 2 hours                  0.0.0.0:8090->80/tcp
93fd5d2b8c41   kz/tools:v2    "/bin/sh"             Exited (0) 10 minutes ago
2a06c7f1e3b5   kz/report:v1   "python report.py"    Exited (1) 1 hour ago"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "docker container ls командасы (--all-сыз) тек e41c09b7aa10 контейнерін көрсетеді.", "explanation": "Дұрыс. --all жалаушасынсыз docker container ls тек жұмыс істеп тұрған (Up) контейнерлерді ғана көрсетеді."},
            {"num": 2, "points": 5, "is_true": False, "text": "93fd... және 2a06... контейнерлері аяқталды, сондықтан Docker олардың файлдық жүйелерін дискіден жойып жіберді: олардан осы тізімдегі жолдар ғана қалды.", "explanation": "Дұрыс емес. Аяқталған контейнерлер rm командасымен жойылғанша дискідегі файлдық жүйесі мен журналдарын (logs) сақтайды."},
            {"num": 3, "points": 5, "is_true": True, "text": "2a06... контейнері қатемен аяқталды, бірақ docker container logs 2a06 командасымен қолданбаның қатеге дейін не шығарғанын көруге болады.", "explanation": "Дұрыс. Тоқтатылған контейнердің де stdout/stderr журналдарын docker container logs арқылы оқуға болады."},
            {"num": 4, "points": 5, "is_true": False, "text": "kz/report:v1 образы Windows Server-де Windows-контейнерлер режимінде де өзгеріссіз іске қосылады, себебі Docker кез келген ОЖ-де бірдей жұмыс істейді.", "explanation": "Дұрыс емес. Контейнерлер хост ядросын пайдаланатындықтан, Linux образы Windows-контейнерлер режимінде тікелей іске қосылмайды (ОЖ мен архитектура сәйкес болуы шарт)."},
            {"num": 5, "points": 4, "is_true": True, "text": "93fd... контейнерін --force жалаушасынсыз docker container rm 93fd командасымен жоюға болады, себебі ол жұмыс істеп тұрған жоқ.", "explanation": "Дұрыс. --force тек жұмыс істеп тұрған (Up) контейнерді жою үшін қажет, ал Exited контейнерді rm жалаушасыз жояды."},
        ],
    },
    {
        "id": "D02-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бастапқы күй: жергілікті кэште тек kz/hello:v1 бар; kz/hello:v2 кэште жоқ, бірақ Docker Hub-та бар; контейнерлер жоқ.\nID-лер: 1-команда — 3fa1c08e52d7, 2-команда — 7c02b9e4a113, 3-команда — 9e5bd7a06f48."},
        ],
        "table_headers": ["№", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker run kz/hello:v1", "expected": ["Образдар: kz/hello:v1; Контейнер: 3fa1: Exited (0)", "«Hello from v1» және hostname (3fa1c08e52d7) шығып, аяқталады"]},
            {"num": 2, "code": "docker run kz/hello:v2", "expected": ["Образдар: kz/hello:v1, kz/hello:v2; Контейнерлер: 3fa1: Exited (0), 7c02: Exited (0)", "v2 Hub-тан жүктеледі (pull), «Hello from v2» және hostname (7c02...) шығады"]},
            {"num": 3, "code": "docker run kz/hello:v2", "expected": ["Образдар: kz/hello:v1, kz/hello:v2; Контейнерлер: 3fa1, 7c02, 9e5b: Exited (0)", "v2 кэштен алынады (pull жоқ), «Hello from v2» және hostname (9e5b...) шығады"]},
            {"num": 4, "code": "docker container ls", "expected": ["өзгеріссіз (v1, v2; 3fa1, 7c02, 9e5b: Exited (0))", "Бос тізім (тек баған тақырыптары; жұмыс істеп тұрған контейнер жоқ)"]},
            {"num": 5, "code": "docker container ls --all", "expected": ["өзгеріссіз", "Үш Exited (0) контейнердің бәрі (3fa1, 7c02, 9e5b) көрсетіледі"]},
            {"num": 6, "code": "docker container logs 7c", "expected": ["өзгеріссіз", "7c02 контейнерінің журналы: «Hello from v2» және 7c02... hostname-і"]},
            {"num": 7, "code": "docker container rm --force $(docker container ls --all --quiet)", "expected": ["Образдар: kz/hello:v1, kz/hello:v2; Контейнерлер: жоқ (бәрі жойылды)", "Жойылған 3 контейнердің ID-лері шығады (образдар кэште қалады)"]},
            {"num": 8, "code": "docker run kz/hello:v2", "expected": ["Образдар: kz/hello:v1, kz/hello:v2; Контейнер: жаңа Exited (0)", "v2 кэштен іске қосылады (pull жоқ), «Hello from v2» және жаңа ID шығады"]},
        ],
        "summary": "7-жол барлық контейнерді жойғанымен образдар кэште сақталады, сондықтан 8-жолда kz/hello:v2 қайта жүктелмейді."
    },
    {
        "id": "D02-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бастапқы күй: kz/shell:v1 кэште бар (/bin/sh іске қосады); контейнерлер жоқ; екі терминал: Т1 және Т2. 1-жолдағы контейнер ID-і: b7e2c91d04aa."},
        ],
        "table_headers": ["№", "Қайда", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": True,
        "rows": [
            {"num": 1, "where": "Т1", "code": "docker run --interactive --tty kz/shell:v1", "expected": ["Образ: kz/shell:v1; Контейнер: b7e2: Up", "Контейнер ішіндегі /bin/sh интерактивті шақыруы (# немесе $) ашылады"]},
            {"num": 2, "where": "Т1", "code": "hostname", "expected": ["өзгеріссіз (b7e2: Up)", "b7e2c91d04aa (контейнер ID-і)"]},
            {"num": 3, "where": "Т1", "code": "echo \"Salem\" > /tmp/note.txt", "expected": ["b7e2: Up; контейнер ішінде /tmp/note.txt файлы пайда болды", "Шығыс жоқ (файл контейнердің жазуға болатын қабатына жазылады)"]},
            {"num": 4, "where": "Т2", "code": "docker container ls", "expected": ["өзгеріссіз (b7e2: Up)", "b7e2 контейнері Up күйінде көрсетіледі"]},
            {"num": 5, "where": "Т2", "code": "docker container top b7", "expected": ["өзгеріссіз (b7e2: Up)", "Контейнер ішінде орындалып жатқан процестер тізімі (/bin/sh)"]},
            {"num": 6, "where": "Т2", "code": "docker container logs b7", "expected": ["өзгеріссіз (b7e2: Up)", "Т1-дегі интерактивті сессия шығысы (hostname нәтижесі т.б.)"]},
            {"num": 7, "where": "Т1", "code": "exit", "expected": ["b7e2: Exited (0) (/tmp/note.txt сақталған)", "Shell аяқталады, Т1 хост терминалына қайтады"]},
            {"num": 8, "where": "Т2", "code": "docker container ls --all", "expected": ["өзгеріссіз (b7e2: Exited (0))", "b7e2 контейнері Exited (0) күйінде көрсетіледі"]},
        ],
        "summary": "Интерактивті сессиядан exit арқылы шыққанда негізгі процесс (/bin/sh) аяқталады да, контейнер Exited (0) күйіне өтеді, бірақ оның /tmp/note.txt файлы жойылмай сақталады."
    },
    {
        "id": "D02-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бастапқы күй: kz/site:v1 (80-порт, «Welcome to Astana» беретін /usr/local/apache2/htdocs/index.html). Хосттың ағымдағы каталогында «Жаңа бет» мәтіні бар index.html жатыр. ID-лер: 1-жол — 4d9a6e0b1f22, 8-жол — e31c57a2d880."},
        ],
        "table_headers": ["№", "Команда немесе әрекет", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker container run --detach --publish 5000:80 kz/site:v1", "expected": ["Образ: kz/site:v1; Контейнер: 4d9a: Up (5000->80)", "Терминалда 4d9a6e0b1f22... ID-і шығады, терминал бос"]},
            {"num": 2, "code": "docker container ls", "expected": ["өзгеріссіз (4d9a: Up)", "4d9a контейнері Up, PORTS: 0.0.0.0:5000->80/tcp"]},
            {"num": 3, "code": "браузерде http://localhost:5000 ашу", "expected": ["өзгеріссіз", "Браузерде «Welcome to Astana» беті ашылады"]},
            {"num": 4, "code": "браузерде http://localhost:80 ашу", "expected": ["өзгеріссіз", "Қате (байланыс орнатылмады): хосттың 80-портын ештеңе тыңдап тұрған жоқ"]},
            {"num": 5, "code": "docker container cp index.html 4d:/usr/local/apache2/htdocs/index.html", "expected": ["4d9a: Up; 4d9a ішіндегі index.html «Жаңа бет» болып жаңарды (kz/site:v1 образы өзгерген жоқ)", "Файл көшірілді (қатесіз аяқталады)"]},
            {"num": 6, "code": "браузерде http://localhost:5000 ашу", "expected": ["өзгеріссіз", "Браузерде «Жаңа бет» көрсетіледі"]},
            {"num": 7, "code": "docker container rm --force 4d", "expected": ["4d9a: жойылды («Жаңа бет» файлымен бірге); Образ: kz/site:v1 өзгеріссіз", "4d шығарылады, 5000-порт босайды"]},
            {"num": 8, "code": "docker container run --detach --publish 5000:80 kz/site:v1; браузерде http://localhost:5000 ашу", "expected": ["Контейнер: e31c: Up (5000->80)", "Браузерде қайтадан «Welcome to Astana» көрсетіледі!"]},
        ],
        "summary": "docker container cp тек нақты контейнердің жазуға болатын қабатын өзгертеді; образ өзгермейді, сондықтан жаңа e31c контейнері бастапқы «Welcome to Astana» бетін береді."
    },
    {
        "id": "D02-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "Бастапқы күй: 8080:80 портымен бір kz/site:v1 контейнері Up күйінде тұр.\nТексерілетін тізбек:\n  docker container run ? --publish ?:? kz/site:v1\n  docker container ls\n  браузерде: http://localhost:?"},
        ],
        "requirement": "? мәндері мен нәтижелері әртүрлі 4 сценарий: сәтті іске қосу және сайт ашылмайтын немесе команда қатемен аяқталатын жағдайлар.",
        "bug_note": "Порт жариялау ережелері: 1) Хост порты бос болуы шарт (8080 бос емес!); 2) Контейнер порты сервер тыңдайтын портқа (80) дәл келуі керек; 3) --detach болмаса терминал бұғатталады.",
        "scenarios": [
            {"num": 1, "input": "--detach --publish 8081:80; браузер: localhost:8081", "expected": "2-контейнер іске қосылады (Up, 0.0.0.0:8081->80/tcp); браузерде «Сайт v1» ашылады.", "checks": "Бос хост портымен (8081) екі контейнердің бір образ негізінде 80-портта қатар жұмыс істей алатынын тексереді."},
            {"num": 2, "input": "--detach --publish 8080:80; браузер: localhost:8080", "expected": "Қате: хосттың 8080 порты бос емес! Жаңа контейнер іске қосылмайды (Created/жоқ); localhost:8080 бұрынғы 1-контейнерді көрсетеді.", "checks": "Бір хост портын екі контейнерге бірдей жариялау мүмкін еместігін (port conflict) тексереді."},
            {"num": 3, "input": "--detach --publish 8082:81; браузер: localhost:8082", "expected": "Контейнер Up (0.0.0.0:8082->81/tcp), бірақ браузерде сайт ашылмайды (қате: байланыс үзілді / жауап жоқ).", "checks": "Контейнер ішіндегі сервер 80-портты тыңдайтындықтан, қате контейнер портына (81) бағыттау жұмыс істемейтінін тексереді."},
            {"num": 4, "input": "(бос, --detach жоқ) --publish 8083:80; браузер: localhost:8083", "expected": "Терминал бұғатталады (веб-сервер алдыңғы планда істейді); браузерде сайт ашылады (немесе Ctrl+C басылса контейнер Exited болып, сайт ашылмайды).", "checks": "--detach жалаушасының рөлін (терминалды босату/бұғаттау) тексереді."},
        ],
        "defense": "1) Хост порты бірегей болуы тиіс (8080 қайталанса қате), ал контейнер порты (80) ішкі қолданба тыңдайтын портқа сай болуы шарт.\n2) --detach веб-серверді қосу үшін емес, фондық режимде жүргізу үшін керек."
    },
    {
        "id": "D02-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "Әріптес нұсқаулығы:\n1) docker container run --detach --publish 7070:80 kz/site:v1 (ID 4e1...)\n2) docker container cp index.html 4e1:/usr/local/apache2/htdocs/index.html\n3) http://localhost:7070 ашу — «Акция!» көрсетіледі.\n4) Контейнерді жойып (rm --force 4e1), 1-қадамды қайта орындасаңыз, сайт бірден «Акция!» көрсетеді."},
        ],
        "requirement": "Әріптес нұсқаулығының дұрыстығын тексеретін 4 сценарий ойлап табыңыз.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Нұсқаулықтың 4-қадамы ЖАЛҒАН! docker container cp өзгерісті тек 4e1 контейнерінің жазуға болатын қабатына жазады, ал kz/site:v1 образы өзгермейді! Контейнерді жойып қайта іске қосқанда «Акция!» емес, қайтадан «Сайт v1» шығады!",
        "scenarios": [
            {"num": 1, "input": "1–3 қадамдарды дәл орындау (localhost:7070)", "expected": "Браузерде «Акция!» көрсетіледі.", "checks": "1–3 қадамдардың жұмыс істейтінін: docker cp жұмыс істеп тұрған контейнердегі файлды алмастыратынын растайды."},
            {"num": 2, "input": "4-қадамды орындау: rm --force 4e1, сосын жаңа run -p 7070:80 kz/site:v1", "expected": "Браузерде «Акция!» ЕМЕС, қайтадан «Сайт v1» көрсетіледі (әріптес тұжырымы ҚАТЕ!).", "checks": "cp командасы образды өзгертпейтінін — контейнер жойылғанда оның өзгерістері де жойылатынын дәлелдейді."},
            {"num": 3, "input": "4e1-ді жоймай, қатар екінші контейнерді -p 7071:80 іске қосып localhost:7071 ашу", "expected": "7070-те «Акция!», ал 7071-де «Сайт v1» көрсетіледі.", "checks": "Контейнерлердің файлдық жүйесі бір-бірінен оқшауланғанын (әр контейнерде өз writable layer) тексереді."},
            {"num": 4, "input": "cp кезінде жолда қате жіберу: 4e1:/usr/local/apache2/htdocs/promo.html (немесе жоқ каталог)", "expected": "localhost:7070 ашқанда бұрынғы «Сайт v1» көрсетіледі (басты бет index.html өзгермеген); жоқ каталог болса cp қате береді.", "checks": "cp командасының мақсатты жолы веб-сервер беретін файл жолымен дәл сәйкес болуы керегін тексереді."},
        ],
        "defense": "1) 4-қадам қате: контейнерде жасалған өзгерістер тек сол контейнердің writable layer-інде сақталады.\n2) Өзгерісті тұрақты ету үшін жаңа образ жинау (Dockerfile немесе commit) немесе volume/bind mount қолдану керек."
    },
    {
        "id": "D02-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 2,
        "chapter_title": "1–2 тараулар: Understanding Docker and running Hello World",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "Тазалау скрипті", "content": """docker container rm --force $(docker container ls --quiet)
docker image rm -f $(docker image ls -f reference='kz/*' -q)"""},
            {"type": "text", "content": "Образдар: kz/site:v1 (Up), kz/hello:v1 (Exited), kz/hello:v2 (Exited), py/tools:v1 (Up). Мақсат: барлық контейнерлерді (Up + Exited) және барлық kz/... образдарын жою."},
        ],
        "requirement": "Скрипт өз мақсатына жете ме — соны тексеретін 4 сценарий ойлап табыңыз.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: 1-командада «--all» (-a) жалаушасы ЖОҚ! Сондықтан тек Up контейнерлер ғана жойылады, ал Exited контейнерлер (kz/hello:v1, v2) ҚАЛЫП ҚОЯДЫ! Оның үстіне тоқтаған контейнер пайдаланып тұрған образды image rm жоя алмай қате береді (немесе -f болса да контейнер қалады)!",
        "scenarios": [
            {"num": 1, "input": "Бастапқы күй: тек kz/site:v1 контейнері Up (Exited контейнерлер жоқ)", "expected": "Контейнер жойылады; барлық kz/* образдары жойылады (py/tools:v1 образы қалады); қате жоқ.", "checks": "Барлық контейнер Up болғанда скрипт сәтті өтетін жағдайды тексереді."},
            {"num": 2, "input": "Бастапқы күй: kz/hello:v1 контейнері Exited (0) (Up контейнер жоқ)", "expected": "1-команда $(docker container ls --quiet) бос болғандықтан қатемен аяқталады (аргумент жоқ), kz/hello:v1 контейнері ЖОЙЫЛМАЙДЫ; 2-команда тоқтаған контейнер сілтейтін kz/hello:v1 образын жоя алмай қате береді (мақсат орындалмайды!).", "checks": "--all жалаушасының жоқтығынан Exited контейнерлер мен олардың образдары жойылмайтынын анықтайды."},
            {"num": 3, "input": "Бастапқы күй: kz/site:v1 (Up), kz/hello:v2 (Exited), py/tools:v1 (Up)", "expected": "kz/site:v1 және py/tools:v1 контейнерлері жойылады, бірақ kz/hello:v2 контейнері Exited күйінде қалады; kz/site:v1 образы жойылады, kz/hello:v2 образында қате, py/tools:v1 образы қалады.", "checks": "Аралас күйде Up контейнерлер жойылып, Exited контейнерлер қалатынын және py/* образына тимейтінін тексереді."},
            {"num": 4, "input": "Бастапқы күй: контейнерлер мүлде жоқ", "expected": "1-команда бос аргумент кесірінен қате береді; 2-команда барлық kz/* образдарын сәтті жояды (py/tools:v1 қалады).", "checks": "Шекара (0 контейнер): 1-команда қате берсе де 2-команда орындалып kz/* образдарын тазалайтынын тексереді."},
        ],
        "defense": "1) Скрипттің басты қатесі: «docker container ls --quiet» орнына «docker container ls --all --quiet» жазылуы керек еді.\n2) Тоқтатылған контейнер бар кезде ол өзіне тәуелді образды жоюға кедергі келтіреді."
    },

    # ==================== 3-ТАРАУ ====================
    {
        "id": "D03-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile", "content": """FROM python:3.12-slim
ENV TARGET="kaspi.kz"
ENV METHOD="GET"
ENV INTERVAL="5000"
WORKDIR /app-ping
COPY pinger.py .
CMD ["python", "/app-ping/pinger.py"]"""},
            {"type": "code", "lang": "bash", "label": "Хост терминалындағы командалар", "content": """> export METHOD=POST
> docker image build --tag kz/pinger .
> docker container run -d --name ping1 kz/pinger
> docker container run -d --name ping2 -e INTERVAL=1000 -e TARGET=egov.kz kz/pinger
> docker container run -d --name ping3 kz/pinger"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "ping2 контейнері әр 1000 мс сайын egov.kz мекенжайына GET әдісімен сұрау жібереді: -e жалаушаларында көрсетілмеген айнымалыларды контейнер образдағы (image) мәндермен алады.", "explanation": "Дұрыс. INTERVAL мен TARGET -e арқылы қайта анықталды, ал METHOD образдан (GET) алынады."},
            {"num": 2, "points": 5, "is_true": False, "text": "ping1 контейнері POST әдісімен сұрау жібереді, себебі іске қосудың алдында хост терминалында METHOD=POST айнымалысы орнатылған.", "explanation": "Дұрыс емес. Хосттың орта айнымалылары (export METHOD=POST) контейнерге автоматты түрде берілмейді (-e METHOD көрсетілмесе); ping1 образдағы GET мәнін қолданады."},
            {"num": 3, "points": 5, "is_true": False, "text": "ping2-ні -e TARGET=egov.kz жалаушасымен іске қосу командасы kz/pinger образындағы TARGET мәнін өзгертті, сондықтан ping3 контейнері де egov.kz мекенжайына сұрау жібереді.", "explanation": "Дұрыс емес. -e жалаушасы тек сол контейнерге ғана әсер етеді, образ өзгермейді. ping3 kaspi.kz мекенжайына жібереді."},
            {"num": 4, "points": 5, "is_true": True, "text": "pinger.py файлы образда /app-ping/pinger.py жолында орналасқан: COPY нұсқаулығы оны «.» жинау контекстінен (build context) алып, WORKDIR нұсқаулығы берген жұмыс каталогына көшіреді.", "explanation": "Дұрыс. WORKDIR /app-ping орнатылғаннан кейін «COPY pinger.py .» файлды /app-ping/pinger.py ретінде көшіреді."},
            {"num": 5, "points": 4, "is_true": False, "text": "Контейнерлер қолданбаны іске қосуы үшін docker container run командасында образ атауынан кейін міндетті түрде python /app-ping/pinger.py деп көрсету керек.", "explanation": "Дұрыс емес. CMD нұсқауы образда жазылған, сондықтан контейнер іске қосылғанда команданы бөлек жазудың қажеті жоқ."},
        ],
    },
    {
        "id": "D03-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "docker image ls & docker system df", "content": """REPOSITORY   TAG         IMAGE ID       CREATED          SIZE
kz/report    v1          5d1c7e0a92b4   2 minutes ago    131MB
kz/notify    v1          a83f60c1d2e7   10 minutes ago   124MB
python       3.12-slim   0e6f3a9b8c11   3 weeks ago      124MB

TYPE            TOTAL     ACTIVE    SIZE      RECLAIMABLE
Images          3         0         131.1MB   131.1MB (100%)"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Бұл компьютердегі образдар дискіде 124 + 124 + 131 = 379 МБ орын алады — бұл docker image ls шығысындағы SIZE бағанының қосындысы.", "explanation": "Дұрыс емес. Базалық python:3.12-slim қабаттары ортақ сақталады! Нақты дискідегі орын docker system df көрсеткендей 131.1 МБ қана."},
            {"num": 2, "points": 5, "is_true": True, "text": "python:3.12-slim образының қабаттары (layers) kz/notify:v1 образына да, kz/report:v1 образына да кіреді (мұны FROM нұсқаулығы береді), бірақ дискіде бір рет сақталады және үш образдың бәрі оларды пайдаланады.", "explanation": "Дұрыс. Docker қабаттарды хэш бойынша бір данада сақтап, қайта пайдаланады."},
            {"num": 3, "points": 5, "is_true": True, "text": "docker image history kz/notify:v1 командасы осы Dockerfile-дағы ENV, WORKDIR, COPY және CMD нұсқаулықтарының әрқайсысына бір жазба көрсетеді, ал олардың астында — python:3.12-slim базалық образы қабаттарының жазбалары.", "explanation": "Дұрыс. Image history барлық қабат пен метадеректер қадамдарын жоғарыдан төмен көрсетеді."},
            {"num": 4, "points": 5, "is_true": False, "text": "Егер kz/notify:v1 образынан құрылған контейнерде /usr/local/lib/python3.12/os.py файлын (ол базалық образдан келген) өзгертсе, бұл өзгерісті kz/report:v1 образынан құрылған жаңа контейнер де көреді, өйткені бұл файл бар қабат образдарға ортақ.", "explanation": "Дұрыс емес. Образ қабаттары тек оқуға арналған (read-only). Контейнердегі өзгерістер тек сол контейнердің жазуға болатын қабатына (writable layer) жазылады."},
            {"num": 5, "points": 4, "is_true": True, "text": "kz/report:v1 образы базалық образдан үлкен (124MB-қа қарсы 131MB), себебі онда python:3.12-slim қабаттарының үстінде report.py және data.csv файлдары бар қабаттар бар; kz/notify:v1 базалық образбен шамалас, себебі notify.py бірнеше килобайт қана.", "explanation": "Дұрыс. data.csv көлемі ~7 МБ болғандықтан, 124 + 7 = 131 МБ болады."},
        ],
    },
    {
        "id": "D03-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "Dockerfile-сыз образ жасау (commit)", "content": """> docker container run -it --name edit1 kz/lab:v1 sh
# echo "Aidana" >> /data/notes.txt
# exit
> docker container commit edit1 kz/lab:v2
> docker container run --name check1 kz/lab:v1 cat /data/notes.txt
> docker container run --name check2 kz/lab:v2 cat /data/notes.txt"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "exit-тен кейін edit1 контейнері тоқтады (Exited), бірақ оның өзгертілген /data/notes.txt файлы бар файлдық жүйесі сақталды, сондықтан commit командасын тоқтаған контейнер үшін де орындауға болады.", "explanation": "Дұрыс. Тоқтаған контейнердің жазуға болатын қабаты дискіде сақталады және commit оны жаңа образ қабатына айналдырады."},
            {"num": 2, "points": 5, "is_true": False, "text": "edit1 контейнеріндегі echo командасы kz/lab:v1 образындағы файлға жол қосты, сондықтан check1 контейнері екі жол шығарады: «Exam notes» және «Aidana».", "explanation": "Дұрыс емес. edit1 өзгерістері kz/lab:v1 образына әсер етпейді — check1 тек «Exam notes» шығарады."},
            {"num": 3, "points": 5, "is_true": True, "text": "check2 контейнері «Exam notes» және «Aidana» жолдарын шығарады: commit командасы kz/lab:v2 образын kz/lab:v1 қабаттарынан және edit1 контейнерінде жасалған өзгерістері бар жаңа қабаттан құрды.", "explanation": "Дұрыс. commit жаңа қабат ретінде edit1-дің өзгерістерін сақтайды."},
            {"num": 4, "points": 5, "is_true": False, "text": "Егер енді edit1 контейнерін жойса (docker container rm edit1), kz/lab:v2-ден құрылған жаңа контейнерлерде «Aidana» жолы болмайды, себебі бұл өзгеріс edit1-дің жазуға болатын қабатында сақталған еді.", "explanation": "Дұрыс емес. commit арқылы өзгерістер kz/lab:v2 образының тұрақты қабатына жазылып қойған, edit1-ді жою оған әсер етпейді."},
            {"num": 5, "points": 4, "is_true": False, "text": "docker container commit командасы тек жұмыс істеп тұрған (Up) контейнермен жұмыс істейді, сондықтан commit алдында edit1 контейнерін қайта іске қосу керек еді.", "explanation": "Дұрыс емес. commit тоқтатылған (Exited) контейнермен де толық жұмыс істейді."},
        ],
    },
    {
        "id": "D03-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "kz/pinger:v1 бұрын жиналған. Сосын config.ini өзгертілді; Dockerfile және app.py өзгермеді. Команда: docker image build -t kz/pinger:v2 ."},
        ],
        "table_headers": ["№", "Dockerfile нұсқауы", "Қайта жинау: CACHED немесе қайтадан, және неге", "Нұсқаудан кейін образда не бар"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "FROM python:3.12-slim", "expected": ["CACHED (немесе жергілікті кэштен) — базалық образ өзгермеген", "Базалық образ python:3.12-slim файлдары"]},
            {"num": 2, "code": "ENV TARGET=\"kaspi.kz\"", "expected": ["метадеректер, жеке жинау қадамы жоқ (өзгермеген)", "TARGET=\"kaspi.kz\""]},
            {"num": 3, "code": "ENV METHOD=\"GET\"", "expected": ["метадеректер, жеке жинау қадамы жоқ (өзгермеген)", "TARGET=\"kaspi.kz\", METHOD=\"GET\""]},
            {"num": 4, "code": "WORKDIR /pinger", "expected": ["CACHED — нұсқау өзгермеген, алдыңғы қадамдар кэштен", "Жұмыс каталогы: /pinger"]},
            {"num": 5, "code": "COPY config.ini .", "expected": ["қайтадан — config.ini мазмұны өзгерген (хэш сәйкес келмейді)", "Файл: /pinger/config.ini (жаңа нұсқа), жұмыс каталогы: /pinger"]},
            {"num": 6, "code": "COPY app.py .", "expected": ["қайтадан — алдыңғы қадам қайта орындалған соң кэш бұзылды", "Файлдар: /pinger/config.ini, /pinger/app.py"]},
            {"num": 7, "code": "ENV INTERVAL=\"5000\"", "expected": ["метадеректер, жеке жинау қадамы жоқ (метадеректерге жазылады)", "TARGET=\"kaspi.kz\", METHOD=\"GET\", INTERVAL=\"5000\"; файлдар: /pinger/config.ini, /pinger/app.py"]},
            {"num": 8, "code": "CMD [\"python\", \"/pinger/app.py\"]", "expected": ["метадеректер, жеке жинау қадамы жоқ", "Іске қосу командасы: python /pinger/app.py"]},
        ],
        "summary": "5-жолда config.ini өзгергендіктен 5-қадам да, одан кейінгі 6-қадам (app.py өзгермесе де!) қайта орындалады."
    },
    {
        "id": "D03-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бұрын 2-ші WORKDIR «WORKDIR /opt/pinger/src» болған. Енді тек ол «WORKDIR /opt/pinger/code» болып өзгертілді; файлдар өзгермеді. Команда: docker image build -t kz/pinger:v4 ."},
        ],
        "table_headers": ["№", "Dockerfile нұсқауы", "Қайта жинау: CACHED немесе қайтадан, және неге", "Нұсқаудан кейін образда не бар"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "FROM python:3.12-slim", "expected": ["жергілікті кэштен — базалық образ өзгермеген", "Базалық образ python:3.12-slim"]},
            {"num": 2, "code": "CMD [\"python\", \"app.py\"]", "expected": ["метадеректер, жеке жинау қадамы жоқ", "CMD: python app.py (ағымдағы каталогтан)"]},
            {"num": 3, "code": "ENV TARGET=\"egov.kz\" METHOD=\"HEAD\" INTERVAL=\"3000\"", "expected": ["метадеректер, жеке жинау қадамы жоқ", "Орта айнымалылары: TARGET=egov.kz, METHOD=HEAD, INTERVAL=3000"]},
            {"num": 4, "code": "WORKDIR /opt/pinger", "expected": ["CACHED — нұсқау мәтіні мен алдыңғы қадамдар өзгермеген", "Жұмыс каталогы: /opt/pinger"]},
            {"num": 5, "code": "COPY settings.json .", "expected": ["CACHED — settings.json өзгермеген, кэш жарамды", "Файл: /opt/pinger/settings.json; жұмыс каталогы: /opt/pinger"]},
            {"num": 6, "code": "WORKDIR /opt/pinger/code", "expected": ["қайтадан — нұсқау мәтіні өзгерген (src -> code)", "Жұмыс каталогы: /opt/pinger/code; /opt/pinger/settings.json бар (/opt/pinger/src жоқ)"]},
            {"num": 7, "code": "COPY helpers.py .", "expected": ["қайтадан — алдыңғы қадам кэшті бұзды", "Файлдар: /opt/pinger/settings.json, /opt/pinger/code/helpers.py"]},
            {"num": 8, "code": "COPY app.py .", "expected": ["қайтадан — кэш бұзылуы жалғасады", "Файлдар: /opt/pinger/settings.json, /opt/pinger/code/helpers.py, /opt/pinger/code/app.py; WORKDIR: /opt/pinger/code; CMD: python app.py"]},
        ],
        "summary": "6-жолда WORKDIR мәтіні өзгергендіктен 6, 7, 8-қадамдар қайта орындалады, ал 4–5 қадамдар кэштен алынады."
    },
    {
        "id": "D03-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "kz/ping:1.0 жиналған. Сосын каталогқа README.md қосылды, config.ini өзгертілді. Dockerfile және app.py өзгермеді. Команда: docker image build -t kz/ping:1.1 ."},
        ],
        "table_headers": ["№", "Dockerfile нұсқауы", "Қайта жинау: CACHED немесе қайтадан, және неге", "Нұсқаудан кейін образда не бар"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "FROM python:3.12-slim", "expected": ["жергілікті кэштен", "Базалық образ python:3.12-slim"]},
            {"num": 2, "code": "ENV TARGET=\"egov.kz\"", "expected": ["метадеректер, жеке жинау қадамы жоқ", "TARGET=\"egov.kz\""]},
            {"num": 3, "code": "WORKDIR /srv/ping", "expected": ["CACHED — нұсқау өзгермеген", "Жұмыс каталогы: /srv/ping"]},
            {"num": 4, "code": "COPY app.py .", "expected": ["CACHED — app.py өзгермеген (жаңа README.md көшірілмейді, хэшке әсер етпейді)", "Файл: /srv/ping/app.py"]},
            {"num": 5, "code": "COPY config.ini .", "expected": ["қайтадан — config.ini мазмұны өзгерген", "Файлдар: /srv/ping/app.py, /srv/ping/config.ini (жаңа)"]},
            {"num": 6, "code": "WORKDIR /srv/ping/logs", "expected": ["қайтадан — 5-қадамнан кейін кэш бұзылды", "Жұмыс каталогы: /srv/ping/logs; /srv/ping/{app.py, config.ini} бар"]},
            {"num": 7, "code": "ENV METHOD=\"HEAD\"", "expected": ["метадеректер, жеке жинау қадамы жоқ", "TARGET=\"egov.kz\", METHOD=\"HEAD\""]},
            {"num": 8, "code": "CMD [\"python\", \"/srv/ping/app.py\"]", "expected": ["метадеректер, жеке жинау қадамы жоқ", "CMD: python /srv/ping/app.py; WORKDIR: /srv/ping/logs"]},
        ],
        "summary": "Dockerfile ішінде «COPY . .» емес, нақты «COPY app.py .» жазылғандықтан, жаңа README.md 4-қадамның кэшін бұзбайды!"
    },
    {
        "id": "D03-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/pinger)", "content": """FROM python:3.12-slim
ENV TARGET="kaznu.kz"
ENV METHOD="HEAD"
ENV INTERVAL="5000"
WORKDIR /pinger
COPY ping.py .
CMD ["python", "/pinger/ping.py"]"""},
            {"type": "text", "content": "Хост терминалында TARGET=localhost берілген. Команда: docker container run ? kz/pinger"},
        ],
        "requirement": "Әдепкі баптаулар, ішінара қайта анықтау, сондай-ақ баптау қолданылмайтын немесе қолданба іске қосылмайтын 4 сценарий.",
        "bug_note": "1) Хост терминалындағы TARGET=localhost -e жалаушасынсыз контейнерге ӨТПЕЙДІ; 2) Образдан кейін команда жазылса CMD алмастырылады; 3) INTERVAL=abc берілсе int() ValueError береді.",
        "scenarios": [
            {"num": 1, "input": "-d --name p1 (орта айнымалыларынсыз)", "expected": "p1: Up; logs: «HEAD kaznu.kz every 5000 ms»", "checks": "Әдепкі образ баптауларын және хосттағы TARGET=localhost контейнерге өздігінен өтпейтінін тексереді."},
            {"num": 2, "input": "-d --name p2 -e METHOD=GET -e INTERVAL=1000", "expected": "p2: Up; logs: «GET kaznu.kz every 1000 ms»", "checks": "Ішінара қайта анықтау: METHOD пен INTERVAL -e арқылы, ал TARGET образдан (kaznu.kz) алынуын тексереді."},
            {"num": 3, "input": "-d --name p3 -e TARGET", "expected": "p3: Up; logs: «HEAD localhost every 5000 ms»", "checks": "Мәнсіз «-e TARGET» хост терминалындағы TARGET=localhost мәнін контейнерге өткізетінін тексереді."},
            {"num": 4, "input": "--name p4 -e INTERVAL=abc (немесе kz/pinger echo hello)", "expected": "Қолданба іске қосылмайды (ValueError: invalid literal for int()), контейнер Exited (1) күйінде тоқтайды.", "checks": "Қате орта айнымалысы берілгенде қолданбаның құлауын (немесе команда CMD-ді ауыстыруын) тексереді."},
        ],
        "defense": "1) Хосттағы айнымалылар оқшауланған: тек -e KEY=VAL (немесе -e KEY) арқылы ғана контейнерге беріледі.\n2) Образ атауынан кейінгі аргумент CMD-ді ауыстырады, сондықтан қолданба мүлде іске қосылмайды."
    },
    {
        "id": "D03-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (әріптес нұсқасы)", "content": """FROM python:3.12-slim
CMD ["python", "/app/report.py"]
ENV REPORT_LANG="ru" \\
    REPORT_DIR="/app/data"
WORKDIR /app
COPY report.py .
COPY data/ ./data/
COPY settings.ini ."""},
        ],
        "requirement": "Әріптес: «report.py түзетілгенде тек соңғы қадам қайта орындалады, қалғаны кэштен алынады» дейді. Осыны тексеретін 4 сценарий.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «COPY report.py .» ең соңғы емес, бірінші COPY болып тұр! Жиі өзгеретін report.py өзгерсе, одан кейінгі 300 МБ data/ мен settings.ini де қайта көшіріледі (кэш бұзылады)! Дұрыс тәртіп: data/ -> settings.ini -> report.py.",
        "scenarios": [
            {"num": 1, "input": "Бастапқы Dockerfile, тек report.py өзгертілді", "expected": "FROM, WORKDIR — CACHED; COPY report.py, COPY data/, COPY settings.ini — бәрі ҚАЙТА орындалады (300 МБ data/ қайта көшіріледі!). Әріптес тұжырымы ҚАТЕ.", "checks": "Жиі өзгеретін файл жоғарыда тұрса, төмендегі барлық ауыр COPY қадамдарының кэшін бұзатынын анықтайды."},
            {"num": 2, "input": "Бастапқы Dockerfile, тек settings.ini өзгертілді", "expected": "FROM, WORKDIR, COPY report.py, COPY data/ — CACHED; тек соңғы COPY settings.ini ҚАЙТА орындалады.", "checks": "Соңғы нұсқау өзгергенде ғана алдыңғы кэш сақталатынын тексереді."},
            {"num": 3, "input": "Бастапқы Dockerfile, тек README.md өзгертілді", "expected": "Барлық қадамдар (FROM, WORKDIR, үш COPY) — CACHED.", "checks": "Dockerfile-да көшірілмейтін файлдардың жинау кэшіне әсер етпейтінін тексереді."},
            {"num": 4, "input": "Dockerfile-да COPY тәртібін өзгерту (data/ -> settings.ini -> report.py), алдымен v1 жинап, сосын report.py өзгертіп v2 жинау", "expected": "FROM, WORKDIR, COPY data/, COPY settings.ini — CACHED; тек соңғы COPY report.py ҚАЙТА орындалады.", "checks": "Дұрыс оңтайландыру (сирек өзгеретіндер жоғарыда, жиі өзгеретін төменде) кезінде әріптес қалаған нәтижеге қол жеткізуді тексереді."},
        ],
        "defense": "1) Docker кэші жоғарыдан төмен жұмыс істейді: бір қадамда cache miss болса, одан кейінгі барлық қадамдар қайта орындалады.\n2) Сондықтан 300 МБ data/ ең жоғарыда, report.py ең соңында тұруы тиіс."
    },
    {
        "id": "D03-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 3,
        "chapter_title": "3-тарау: Building your own Docker images",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "Әріптес нұсқаулығы:\n1) docker run -it --name lab1 kz/lab:v1 -> echo \"Айгерим\" >> /data/notes.txt; exit\n2) docker run -it --name lab2 kz/lab:v1 -> cat /data/notes.txt («Тексеру: ат көрінуі керек — түзету kz/lab:v1 ішінде сақталды»)\n3) docker container commit ? kz/lab:v2\n4) docker container run kz/lab:v2 cat /data/notes.txt"},
        ],
        "requirement": "Әріптес нұсқаулығын тексеретін 4 сценарий ойлап табыңыз.",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) 2-қадамда lab2 kz/lab:v1-ден іске қосылатындықтан онда «Айгерим» ЖОҚ (тек «Глава 3» бар)! 2) 3-қадамда ? орнына lab2 қойылса, kz/lab:v2-де де «Айгерим» болмайды — ? орнына lab1 тұруы керек!",
        "scenarios": [
            {"num": 1, "input": "1- және 2-қадамдарды нұсқаулық бойынша орындау", "expected": "lab2 ішінде cat тек «Глава 3» басып шығарады («Айгерим» жоқ — әріптес тұжырымы ҚАТЕ).", "checks": "Контейнердегі өзгерістер kz/lab:v1 образына жазылмайтынын тексереді."},
            {"num": 2, "input": "3-қадамда ? = lab1 қойып, 4-қадамды орындау", "expected": "kz/lab:v2 образы сәтті құрылады; 4-қадам «Глава 3» және «Айгерим» жолдарын басып шығарады.", "checks": "Өзгеріс енгізілген (тіпті тоқтаған) lab1 контейнерінен commit жасау дұрыс нәтиже беретінін растайды."},
            {"num": 3, "input": "3-қадамда ? = lab2 (немесе kz/lab:v1) қойып, 4-қадамды орындау", "expected": "lab2 болса — kz/lab:v2 тек «Глава 3» шығарады; образ аты берілсе — commit қате береді (контейнер табылмады).", "checks": "Өзгертілмеген контейнерден commit жасау нәтиже бермейтінін және commit тек контейнерден жасалатынын тексереді."},
            {"num": 4, "input": "lab1-ден commit жасаған соң «docker container rm lab1», сосын 4-қадамды орындау", "expected": "kz/lab:v2 бұрынғыдай «Глава 3» және «Айгерим» шығарады.", "checks": "commit жасалғаннан кейін жаңа образ бастапқы контейнерге тәуелсіз болатынын тексереді."},
        ],
        "defense": "1) Бір контейнерде жасалған өзгеріс негізгі образды өзгертпейді (lab2 таза күйде ашылады).\n2) commit дәл өзгертілген контейнерге (lab1) орындалуы тиіс."
    },
]

