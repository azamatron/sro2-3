"""Docker 6–8 тараулар (Volumes, Docker Compose, Health checks) — 27 сұрақ."""

QUESTIONS = [
    # ==================== 6-ТАРАУ ====================
    {
        "id": "D06-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/notes:v1)", "content": """FROM python:3.12-slim
WORKDIR /app
COPY notes.py .
RUN mkdir /data && echo "start" > /data/readme.txt
VOLUME /data
CMD ["python", "notes.py"]"""},
            {"type": "code", "lang": "bash", "label": "Командалар", "content": """> docker container run --name n1 kz/notes:v1
> docker container run --name n2 kz/notes:v1
> docker container run --name n3 -v notes-data:/data kz/notes:v1
> docker container rm -f n1"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "n1 және n2 контейнерлерінің екеуі де notes: 1 шығарды: VOLUME нұсқауы бойынша Docker олардың әрқайсысына өз анонимді томын (anonymous volume) құрды, сондықтан n2 n1 жазған жолды көрмейді.", "explanation": "Дұрыс. VOLUME /data болғандықтан, -v көрсетілмесе әр контейнерге бөлек жаңа анонимді том жасалады."},
            {"num": 2, "points": 5, "is_true": True, "text": "n3 контейнері үшін Docker notes-data томын құрды, ал анонимді том құрмады: -v жалаушасы томды VOLUME-да көрсетілген /data жолына қосып, образ томын соның орнына қойды.", "explanation": "Дұрыс. Қолдан берілген атаулы том VOLUME /data орнын басады."},
            {"num": 3, "points": 5, "is_true": False, "text": "docker container rm -f n1 командасы n1 контейнерін оның анонимді томымен бірге жойды, сондықтан n1 жазған notes.txt файлы енді еш жерде сақталмайды.", "explanation": "Дұрыс емес. «docker container rm -f» контейнердің томдарын жоймайды! Анонимді томды жою үшін «-v» жалаушасы (rm -v) керек."},
            {"num": 4, "points": 5, "is_true": False, "text": "n3 контейнері files: ['notes.txt'] шығарды: жаңа notes-data томында readme.txt файлы жоқ, себебі қосылған том образдың /data каталогын алмастырады.", "explanation": "Дұрыс емес. Ереже бойынша жаңа БОС том образда файлдары бар каталогқа қосылса, Docker алдымен образдағы файлдарды (readme.txt) томға көшіреді! Сондықтан files: ['notes.txt', 'readme.txt'] шығады."},
            {"num": 5, "points": 4, "is_true": True, "text": "Егер Dockerfile-да VOLUME /data жолы болмаса да, -v notes-data:/data бар команда томды /data-ға бәрібір қосар еді: -v жалаушасы VOLUME нұсқауына тәуелсіз жұмыс істейді.", "explanation": "Дұрыс. Іске қосу кезінде -v арқылы кез келген жолға том қосуға болады."},
        ],
    },
    {
        "id": "D06-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "text", "content": "Образда /etc/app/: base.conf, theme.conf. Хостта ./conf/: theme.conf, local.conf. show.py /etc/app ішіндегі файлдарды шығарады."},
            {"type": "code", "lang": "bash", "label": "Командалар", "content": """> docker container run -d --name s1 --mount type=bind,source=$(pwd)/conf,target=/etc/app kz/site:v1
> docker container run -d --name s2 --mount type=bind,source=$(pwd)/conf/local.conf,target=/etc/app/local.conf kz/site:v1
> docker container run -d --name s3 --mount type=bind,source=$(pwd)/conf,target=/etc/app,readonly kz/site:v1
> docker container run -d --name s4 -v conf:/etc/app kz/site:v1"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "s1 контейнерінің журналы (docker container logs s1) ['base.conf', 'local.conf', 'theme.conf'] көрсетеді: хосттағы conf каталогының файлдары образдағы /etc/app файлдарына қосылады, ал theme.conf хосттан алынады.", "explanation": "Дұрыс емес. Каталогты байлау (bind mount) образдағы бүкіл /etc/app каталогын жауып тастайды (base.conf көрінбейді) -> ['local.conf', 'theme.conf'] шығады."},
            {"num": 2, "points": 5, "is_true": True, "text": "s2 контейнерінің журналы ['base.conf', 'local.conf', 'theme.conf'] көрсетеді: байланған жалғыз файл образдың /etc/app каталогына қосылады, образдың қалған файлдары көрінуін жалғастырады.", "explanation": "Дұрыс. Жеке файлды байлағанда тек сол жол ғана қосылады/алмастырылады, қалған файлдар образдан көрінеді."},
            {"num": 3, "points": 5, "is_true": True, "text": "docker container exec s3 sh -c \"echo x > /etc/app/new.conf\" командасы қатемен аяқталады және хосттағы conf каталогында new.conf файлы пайда болмайды.", "explanation": "Дұрыс. readonly жалаушасы контейнер ішінен жазуға тыйым салады (Read-only file system)."},
            {"num": 4, "points": 5, "is_true": False, "text": "s4 командасындағы conf сөзі хосттың ағымдағы каталогындағы conf каталогын білдіреді, сондықтан s4 журналы s1 сияқты ['local.conf', 'theme.conf'] көрсетеді.", "explanation": "Дұрыс емес. / немесе ./ жоқ болғандықтан «-v conf:/etc/app» хост каталогы емес, «conf» атты АТАУЛЫ ТОМ құрады! Ол бос болған соң образдан base.conf пен theme.conf көшіріледі -> ['base.conf', 'theme.conf']."},
            {"num": 5, "points": 4, "is_true": False, "text": "s1 жұмыс істеп тұрғанда хостта /home/student/site/conf/extra.conf файлын құрса, s1 контейнері оны тек қайта іске қосылғаннан кейін көреді.", "explanation": "Дұрыс емес. Bind mount хост каталогына тікелей сілтейді, сондықтан жаңа файл контейнерді қайта іске қоспай-ақ бірден көрінеді."},
        ],
    },
    {
        "id": "D06-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "Командалар (r1)", "content": """> docker container run -d --name r1 \\
    -v rates-data:/data \\
    --mount type=bind,source=/srv/rates/config,target=/app/config,readonly \\
    --mount type=bind,source=/mnt/nfs/reports,target=/reports \\
    kz/rates:v1
> docker container exec r1 sh -c "echo '# patched' >> /app/app.py" """},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Егер docker container stop r1 және docker container start r1 орындалса, қолданба cache: hit шығарады; ал егер docker container rm -f r1 орындалып, сол run командасы қайта орындалса, cache: miss шығарады.", "explanation": "Дұрыс. /tmp/cache/rates.json контейнердің жазуға болатын қабатында сақталады: stop/start кезінде ол сақталады, ал rm -f кезінде жойылады."},
            {"num": 2, "points": 5, "is_true": False, "text": "exec командасы kz/rates:v1 образының қабатындағы /app/app.py файлын өзгертті, сондықтан kz/rates:v1-ден іске қосылған жаңа контейнерде де # patched жолы болады.", "explanation": "Дұрыс емес. exec тек r1 контейнерінің жазуға болатын қабатын өзгертті (copy-on-write), образ қабаты өзгерген жоқ."},
            {"num": 3, "points": 5, "is_true": False, "text": "/reports каталогы контейнерде кәдімгі каталог сияқты көрінеді, сондықтан қолданбаға онда жергілікті дискінің барлық файлдық жүйе операциялары (мысалы, файлға сілтеме құру) сол жылдамдықпен міндетті түрде қолжетімді.", "explanation": "Дұрыс емес. /reports хосттағы NFS желілік қалтасына байланған, сондықтан желілік кідіріс болады және NFS шектеулері (құқықтар, symlink т.б.) сақталады."},
            {"num": 4, "points": 5, "is_true": True, "text": "Егер docker container rm -f r1, содан кейін сол run командасы, бірақ kz/rates:v2 образымен орындалса, жаңа контейнер history: 2 шығарады.", "explanation": "Дұрыс. /data каталогы атаулы rates-data томында сақталады, ол r1 жойылса да сақталып, жаңа контейнерге беріледі."},
            {"num": 5, "points": 4, "is_true": True, "text": "Баптауларды өзгерту үшін образды қайта жинаудың қажеті жоқ: хосттағы /srv/rates/config/settings.json файлын өзгертіп, r1-ді қайта іске қосу жеткілікті; readonly жалаушасы /app/config-қа тек контейнер ішінен жазуға тыйым салады.", "explanation": "Дұрыс. readonly тек контейнер тарапынан жазуды шектейді, хостта файлды өзгертуге болады."},
        ],
    },
    {
        "id": "D06-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "notes:v1 /data ішінде readme.txt бар және VOLUME /data жазылған. notes.py /data/notes.txt-ге жол қосып, санын басады."},
        ],
        "table_headers": ["№", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker container run --name n1 notes:v1", "expected": ["n1: Exited (0) (анон. том №1); анон. том №1: [readme.txt, notes.txt (1 жол)]", "v1 notes: 1"]},
            {"num": 2, "code": "docker container start --attach n1", "expected": ["n1: Exited (0) (анон. том №1); анон. том №1: [readme.txt, notes.txt (2 жол)]", "v1 notes: 2"]},
            {"num": 3, "code": "docker container run --name n2 notes:v1", "expected": ["n1: Exited (0), n2: Exited (0); анон. том №1: [readme.txt, notes.txt (2 жол)]; анон. том №2: [readme.txt, notes.txt (1 жол)]", "v1 notes: 1"]},
            {"num": 4, "code": "docker container run --name n3 --volumes-from n1 notes:v1", "expected": ["n1, n2, n3: Exited (0) (n3 анон. том №1-ді бөліседі); анон. том №1: [readme.txt, notes.txt (3 жол)]; анон. том №2: [1 жол]", "v1 notes: 3"]},
            {"num": 5, "code": "docker volume create notes-data", "expected": ["Контейнерлер өзгеріссіз; Томдар: анон. №1 (3 жол), анон. №2 (1 жол), notes-data: бос", "notes-data"]},
            {"num": 6, "code": "docker container run --name n4 -v notes-data:/data notes:v1", "expected": ["n4: Exited (0) (notes-data); notes-data: [readme.txt, notes.txt (1 жол)]", "v1 notes: 1"]},
            {"num": 7, "code": "docker container rm n4 n1", "expected": ["n4, n1: жойылды; n2 (анон. №2), n3 (анон. №1): Exited (0); томдардың бәрі сақталды (notes-data: 1 жол)", "n4, n1 жойылды"]},
            {"num": 8, "code": "docker container run --name n5 -v notes-data:/data notes:v2", "expected": ["n5: Exited (0) (notes-data); notes-data: [readme.txt, notes.txt (2 жол)]", "v2 notes: 2"]},
        ],
        "summary": "6-жолда бос notes-data томына образдан readme.txt көшіріледі. 7-жолда rm n4 n1 томдарды жоймайды, сондықтан 8-жолда v2 сол 1 жазбаның үстіне 2-шісін қосады."
    },
    {
        "id": "D06-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "lister:v1 образында /srv/init/[a.txt, b.txt]. Хостта ./new: [c.txt, d.txt]; ./logs жоқ. lister.py /srv/init файлдарын шығарып, run.log-қа жазады."},
        ],
        "table_headers": ["№", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker container run --rm lister:v1", "expected": ["Контейнерлер/томдар: жоқ (--rm жойды); ./new: [c.txt, d.txt]", "files: a.txt b.txt\nsaved"]},
            {"num": 2, "code": "docker container run --rm --mount type=bind,source=$(pwd)/new,target=/srv/init lister:v1", "expected": ["Контейнер жойылды; ./new: [c.txt, d.txt, run.log (1 жол)]", "files: c.txt d.txt\nsaved"]},
            {"num": 3, "code": "docker container run --rm --mount type=bind,source=$(pwd)/new/c.txt,target=/srv/init/c.txt lister:v1", "expected": ["Контейнер жойылды (--rm writable layer-дегі run.log-ты жойды); ./new: [c.txt, d.txt, run.log (1 жол)]", "files: a.txt b.txt c.txt\nsaved"]},
            {"num": 4, "code": "docker container run --rm --mount type=bind,source=$(pwd)/new,target=/srv/init,readonly lister:v1", "expected": ["Контейнер жойылды; ./new: [c.txt, d.txt, run.log (1 жол)] өзгеріссіз", "files: c.txt d.txt run.log\nсосын қате: файлдық жүйе тек оқуға арналған (Read-only file system)"]},
            {"num": 5, "code": "Хостта: echo E > new/e.txt; сосын run --rm --mount ...new->/srv/init", "expected": ["Контейнер жойылды; ./new: [c.txt, d.txt, e.txt, run.log (2 жол)]", "files: c.txt d.txt e.txt run.log\nsaved"]},
            {"num": 6, "code": "docker container run --rm --mount type=bind,source=$(pwd)/logs,target=/srv/init lister:v1", "expected": ["Контейнер құрылмады; ./logs әлі жоқ", "Қате: монтаждау көзі ($(pwd)/logs) табылмады (--mount жоқ каталогты құрмайды)"]},
            {"num": 7, "code": "docker container run --rm -v $(pwd)/logs:/srv/init lister:v1", "expected": ["Контейнер жойылды; хостта ./logs: [run.log (1 жол)] пайда болды!", "files: (бос)\nsaved (-v жоқ хост каталогын құрады, бірақ a.txt, b.txt-ні көшірмейді!)"]},
            {"num": 8, "code": "docker container run --rm -v new:/srv/init lister:v1", "expected": ["Контейнер жойылды; жаңа атаулы том new: [a.txt, b.txt, run.log (1 жол)]; ./new өзгеріссіз", "files: a.txt b.txt\nsaved (new сөзі хост каталогы емес, атаулы том ретінде құрылды!)"]},
        ],
        "summary": "6 және 7-жолдар маңызды айырмашылықты көрсетеді: --mount жоқ хост каталогында қате береді, ал -v оны бос күйде өзі жасайды. 8-жолда «new» (./ жоқ!) атаулы том болады."
    },
    {
        "id": "D06-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "logbook:1 образында VOLUME /var/logbook. logbook.py /var/logbook/entries.txt-ге жол қосып, санын шығарады."},
        ],
        "table_headers": ["№", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker container run --name a1 logbook:1", "expected": ["a1: Exited (0) (анон. том №1); анон. том №1: [entries.txt (1 жол)]", "entries: 1"]},
            {"num": 2, "code": "docker container run --name a2 -v lb-data:/var/logbook logbook:1", "expected": ["a1, a2: Exited (0); анон. №1: [1 жол]; lb-data: [entries.txt (1 жол)]", "entries: 1"]},
            {"num": 3, "code": "docker container run --rm logbook:1", "expected": ["a1, a2: Exited (0); --rm контейнер мен анон. №2 томды жойды; анон. №1 және lb-data сақталды", "entries: 1"]},
            {"num": 4, "code": "docker container rm a1", "expected": ["a1: жойылды; a2: Exited (0); анон. №1 (иесіз қалды) және lb-data сақталды", "a1"]},
            {"num": 5, "code": "docker volume rm lb-data", "expected": ["өзгеріссіз (a2: Exited (0), анон. №1, lb-data)", "Қате: lb-data томы a2 контейнеріне қосылған, жою мүмкін емес"]},
            {"num": 6, "code": "docker container rm -v a2", "expected": ["a2: жойылды; анон. №1 және lb-data екеуі де сақталды (-v тек анонимді томды жояды, атаулыны емес!)", "a2"]},
            {"num": 7, "code": "docker volume prune -f", "expected": ["анон. №1: жойылды (иесіз анонимді том); lb-data: сақталды!", "Анонимді том №1 жойылады"]},
            {"num": 8, "code": "docker volume prune -a -f", "expected": ["lb-data: жойылды; томдар мен контейнерлер жоқ", "lb-data жойылады"]},
        ],
        "summary": "«rm -v» атаулы томдарды жоймайды; «volume prune» (-a-сыз) тек иесіз анонимді томдарды жояды, ал «-a» атаулы томдарды да жояды."
    },
    {
        "id": "D06-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "upgrade.sh", "content": """docker volume create notes-data
docker container run --name notes -v notes-data:/app/data notes:v1
docker container start -a notes
docker container rm -f notes
docker container run --name notes -v notes-data:/app/data notes:v2"""},
            {"type": "text", "content": "app.py «/data/notes.txt» жолына жазады, ал Dockerfile-да VOLUME /data."},
        ],
        "requirement": "Әзірлеуші: «Жазбалар notes-data атаулы томында сақталады, сондықтан v1 -> v2 жаңартуында сақталады» дейді. 4 сценарий.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Қолданба «/data/notes.txt» файлына жазады (және Dockerfile VOLUME /data), ал upgrade.sh томды «:/app/data» жолына қосқан! Сондықтан v1 жазбалары анонимді томға түсіп, rm -f notes кезінде жоғалады, ал notes-data бос қалады!",
        "scenarios": [
            {"num": 1, "input": "upgrade.sh скриптін өзгеріссіз орындау", "expected": "v1 1-ші рет: «notes v1 entries=1», start -a: «entries=2», бірақ v2: «notes v2 entries=1» (3 емес! notes-data БОС, анонимді томдар қалады — ҚАТЕ!).", "checks": "-v notes-data:/app/data жолы қате болғандықтан деректер v2-ге өтпейтінін анықтайды."},
            {"num": 2, "input": "upgrade.sh-та -v notes-data:/data деп түзетіп орындау", "expected": "v1: entries=1, start -a: entries=2, v2: «notes v2 entries=3»! notes-data томында 3 жол сақталады.", "checks": "Том жолы қолданба жолымен (/data) сәйкес болғанда v1->v2 жаңартуында деректер толық сақталатынын растайды."},
            {"num": 3, "input": "Түзетілген скриптте «rm -f notes» орнына «rm -v notes» қолдану", "expected": "Бәрібір v2: «notes v2 entries=3» (rm -v атаулы томды жоймайды).", "checks": "docker rm -v тек анонимді томды жоятынын, атаулы томға тимейтінін тексереді."},
            {"num": 4, "input": "v1-ден соң rm орнына stop, сосын notes-data:/data арқылы басқа контейнер (--name reader) қосу", "expected": "notes контейнері Exited (0), ал reader контейнері сол notes-data томынан бар жазбаларды көріп, entries санын арттырады.", "checks": "Бір атаулы томды бірнеше контейнер (бірінен кейін бірі) ортақ пайдалана алатынын тексереді."},
        ],
        "defense": "1) Скрипттің басты қатесі: /app/data орнына /data көрсетілуі керек еді.\n2) Жол қате болғандықтан VOLUME /data өзіне бөлек анонимді том құрып, жазбалар жаңарту кезінде жоғалды."
    },
    {
        "id": "D06-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "Образда: /app/config/settings.json (data_file=/app/data/notes.txt) және /app/data/notes.txt (3 demo жазба).\nХостта: ./config/settings.json -> {\"log_level\": \"debug\", \"data_file\": \"/app/config/notes.txt\"}.\nКоманда: docker container run --name notes-lab --mount type=bind,source=$(pwd)/config,target=/app/config? -v notes-store:? notes:2"},
        ],
        "requirement": "Талап: тізім бос басталуы тиіс (entries=1), жазбалар notes-store томында сақталады, хост баптауы өзгермейді.",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) Хосттағы settings.json ішінде data_file=\"/app/config/notes.txt\"! ,readonly қойса жазу қатесі (Read-only file system), ал ,readonly алып тастаса хосттың ./config каталогына жазылып кетеді! 2) Егер data_file=\"/app/data/notes.txt\" етіп -v notes-store:/app/data десек, бос томға образдағы 3 demo жазба КӨШІРІЛІП, entries=1 орнына entries=4 шығады! (Бос бастау үшін басқа каталог, мыс. /var/notes қолдану керек).",
        "scenarios": [
            {"num": 1, "input": "Бастапқы settings.json, ,readonly және -v notes-store:/app/data", "expected": "DEBUG data_file=/app/config/notes.txt; сосын ҚАТЕ: файлдық жүйе тек оқуға арналған (Read-only file system); контейнер Exited (1); notes-store бос (тек 3 demo файл көшірілді).", "checks": "settings.json-дағы data_file /app/config ішін көрсеткендіктен readonly кезінде қолданба құлайтынын анықтайды."},
            {"num": 2, "input": "Бастапқы settings.json, readonly-сыз (бос) және -v notes-store:/app/data", "expected": "«notes entries=1» шығады, БІРАҚ хосттағы ./config/notes.txt пайда болады! (хост каталогы өзгертілді — ҚАТЕ!).", "checks": "readonly болмаса жазбалар томға емес, хосттың баптау каталогына түсіп кететінін тексереді."},
            {"num": 3, "input": "Хостта settings.json-да data_file=\"/app/data/notes.txt\" ету, ,readonly және -v notes-store:/app/data", "expected": "«notes entries=4» шығады (entries=1 ЕМЕС! Бос notes-store томына образдағы 3 demo жазба көшірілді!).", "checks": "Бос том образдағы /app/data demo файлдарын көшіріп алатынын (entries=1 талабы бұзылатынын) көрсетеді."},
            {"num": 4, "input": "Хостта data_file=\"/var/notes/notes.txt\", ,readonly және -v notes-store:/var/notes (сосын контейнерді rm етіп қайта қосу)", "expected": "1-іске қосу: «notes entries=1»; 2-іске қосу: «notes entries=2»; хост ./config өзгермейді!", "checks": "Барлық талапты (entries=1, сақталу, readonly config) орындайтын дұрыс конфигурацияны растайды."},
        ],
        "defense": "1) Әзірлеушінің нұсқасы екі жерден қате: біріншіден, data_file /app/config ішінде (readonly кезінде құлайды), екіншіден, /app/data томы образдағы 3 demo жазбаны көшіріп алады.\n2) Шешім: томды образда жоқ жаңа каталогқа (мыс. /var/notes) қосу."
    },
    {
        "id": "D06-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 6,
        "chapter_title": "6-тарау: Using Docker volumes for persistent storage",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (notes-web:dev)", "content": """FROM python:3.12-slim
WORKDIR /app
COPY assets/ ./static/
COPY src/ .
CMD ["python", "app.py"]"""},
            {"type": "text", "content": "app.py static/logo.txt файлын оқиды. Әзірлеуші: --mount type=bind,source=$(pwd)/src,target=/app"},
        ],
        "requirement": "Әзірлеуші: «src/app.py түзетемін, контейнерді қайта іске қосамын, қолданба образдағыдай жұмыс істейді» дейді. 4 сценарий.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Бүкіл /app каталогына хосттың ./src каталогын байлау (bind mount) образдағы /app/static/logo.txt каталогын жауып тастайды! Қолданба FileNotFoundError: 'static/logo.txt' қатесімен құлайды! Дұрысы: жеке файлды (src/app.py -> /app/app.py) немесе assets-ті де қоса байлау.",
        "scenarios": [
            {"num": 1, "input": "Әзірлеушінің бастапқы командасы (source=$(pwd)/src,target=/app)", "expected": "«notes-web 1.0» шығады, сосын ҚАТЕ: файл табылмады (FileNotFoundError: static/logo.txt), контейнер Exited (1) (әріптес тұжырымы ҚАТЕ!).", "checks": "Каталогты bind mount жасау образдағы /app/static каталогын жауып тастайтынын анықтайды."},
            {"num": 2, "input": "Жеке файлды байлау: source=$(pwd)/src/app.py,target=/app/app.py; сосын хостта VERSION=\"2.0\" етіп start -a web-dev", "expected": "1-іске қосу: «notes-web 1.0\\nlogo: NOTES»; түзетіп start -a-дан кейін: «notes-web 2.0\\nlogo: NOTES» (образ қайта жиналмай!).", "checks": "Жеке файлды монтаждау /app/static-ті сақтап қалатынын және өзгерістер start кезінде бірден көрінетінін дәлелдейді."},
            {"num": 3, "input": "Екі монтаждау: $(pwd)/src -> /app және $(pwd)/assets -> /app/static", "expected": "Сәтті жұмыс істейді: «notes-web 1.0\\nlogo: NOTES»; екеуін де хосттан түзетуге болады.", "checks": "Бірнеше bind mount арқылы статиканы да, кодты да хосттан беруді тексереді."},
            {"num": 4, "input": "Каталог атауында қате: --mount source=$(pwd)/source,target=/app (немесе -v $(pwd)/source:/app)", "expected": "--mount кезінде контейнер құрылмайды (қате: монтаждау көзі жоқ); -v кезінде хостта бос ./source каталогы құрылып, python app.py файл таппай Exited (2).", "checks": "Жоқ каталогпен --mount және -v мінез-құлқының айырмашылығын тексереді."},
        ],
        "defense": "1) Бүкіл каталогты байлау (/app) ішіндегі образ файлдарын (static/logo.txt) жасырып тастайды.\n2) Тек өзгертетін файлды (/app/app.py) ғана байлау немесе static-ті бөлек байлау керек."
    },

    # ==================== 7-ТАРАУ ====================
    {
        "id": "D07-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/quotes/docker-compose.yml", "content": """services:
  quotes-web:
    image: kz/quotes-web:v1
    ports:
      - "8090:5000"
    networks:
      - front
networks:
  front:
    name: school-net
    external: true"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Егер docker network create school-net командасы орындалмаған болса, docker compose up -d командасы қатемен аяқталып, контейнер құрылмас еді: external: true деп белгіленген желіні Compose өзі құрмайды.", "explanation": "Дұрыс. external: true желінің алдын ала бар болуын талап етеді."},
            {"num": 2, "points": 5, "is_true": False, "text": "Compose quotes-web қызметінің контейнерін quotes-web деп атады, сондықтан қолданба журналын docker container logs quotes-web командасымен көруге болады.", "explanation": "Дұрыс емес. Compose v5 ережесі бойынша контейнер атауы <жоба>-<қызмет>-<нөмір>, яғни quotes-quotes-web-1."},
            {"num": 3, "points": 5, "is_true": False, "text": "docker compose down командасы quotes-web қызметінің контейнерін және school-net желісін жояды, сондықтан келесі docker compose up -d алдында желіні docker network create командасымен қайта құру керек.", "explanation": "Дұрыс емес. external: true желісін docker compose down ЖОЙМАЙДЫ."},
            {"num": 4, "points": 5, "is_true": True, "text": "Хосттағы браузерде қолданба http://localhost:8090 мекенжайы бойынша ашылады: Docker сұрауларды хосттың 8090 портынан қолданба тыңдайтын контейнердің 5000 портына жібереді.", "explanation": "Дұрыс. ports: \"8090:5000\" хосттың 8090 портын контейнердің 5000 портына бағыттайды."},
            {"num": 5, "points": 4, "is_true": False, "text": "Егер қолданбаны -d (--detach) жалаушасынсыз docker compose up командасымен іске қосса, Compose контейнерді фондық режимде іске қосып, терминалды бірден қайтарады; қолданба журналдарын тек docker compose logs командасымен көруге болады.", "explanation": "Дұрыс емес. -d жалаушасынсыз docker compose up алдыңғы планда (foreground) іске қосылып, терминалда барлық қызметтің логтарын тікелей көрсетіп тұрады."},
        ],
    },
    {
        "id": "D07-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/rates/docker-compose.yml", "content": """services:
  collector:
    image: kz/collector:v1
  rates-api:
    image: kz/rates-api:v1
    ports: ["5000"]
  portal:
    image: kz/portal:v1
    ports: ["8015:8080"]
    depends_on: [collector, rates-api]"""},
            {"type": "code", "lang": "bash", "label": "Командалар", "content": """> docker compose up -d
> docker compose up -d --scale rates-api=3
> docker compose stop
> docker compose start"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Бірінші docker compose up -d командасынан кейін portal сайты rates: none емес, бағамдарды көрсетеді: depends_on болғандықтан Compose portal контейнерін rates-api сұрауларға жауап бере бастағанда ғана іске қосады.", "explanation": "Дұрыс емес. Қысқа depends_on тек іске қосу ретін реттейді, ал rates-api 10 секунд жүктелетіндіктен portal сұрау жібергенде ол әлі дайын болмайды -> rates: none шығады."},
            {"num": 2, "points": 5, "is_true": True, "text": "Әр rates-api контейнерінің 5000 порты хосттың кездейсоқ портында жарияланған, үш контейнердің әрқайсысында — өз порты; порт нөмірлері docker container ls шығысында көрінеді.", "explanation": "Дұрыс. «5000» (хост порты көрсетілмеген) болғандықтан, Docker әр данаға бос кездейсоқ хост портын береді."},
            {"num": 3, "points": 5, "is_true": False, "text": "Егер енді docker compose up -d (--scale-сіз) орындалса, rates-api қызметінде үш контейнер қалады: up тек жетіспейтін контейнерлерді құрады және жұмыс істеп тұрғандарына тимейді.", "explanation": "Дұрыс емес. --scale жалаушасы берілмесе, Compose compose.yaml файлындағы әдепкі 1 данаға қайтарып, артық 2 rates-api контейнерін тоқтатып жояды!"},
            {"num": 4, "points": 5, "is_true": True, "text": "docker compose stop және docker compose start командаларынан кейін бұрын құрылған сол 5 контейнер жұмыс істейді (docker container ls шығысында олар ертерек құрылған, ал жақында іске қосылған): stop контейнерлерді тек тоқтатады, ал start оларды қайта іске қосады.", "explanation": "Дұрыс. stop/start контейнерлерді жоймайды және жаңасын құрмайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "Егер контейнерді docker container rm -f rates-collector-1 командасымен жойса, Compose оны өзі қалпына келтірмейді: collector қызметінің жаңа контейнері тек келесі docker compose up -d командасынан кейін пайда болады.", "explanation": "Дұрыс. Compose үнемі бақылап тұратын оркестратор емес — қалаған күйді тек «docker compose up» қалпына келтіреді."},
        ],
    },
    {
        "id": "D07-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/notes/docker-compose.yml", "content": """services:
  notes-store:
    image: kz/notes-store:v1
    ports: ["6433:6000"]
  notes-web:
    image: kz/notes-web:v1
    ports: ["8030:8080"]
    environment:
      - STORE_URL=http://notes-store:6000
      - DB_PROVIDER=remote
    depends_on: [notes-store]
    secrets:
      - source: api-key
        target: /app/secret/key.json
secrets:
  api-key:
    file: ./config/key.json"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "notes-web контейнерінде хосттағы config/key.json файлының мазмұны бар /app/secret/key.json файлы бар: кластерсіз бір компьютерде Compose құпияны (secret) хосттағы файлдан алып, оны контейнерде көрсетеді, мәні бойынша хост каталогын байлау (bind mount) сияқты.", "explanation": "Дұрыс. Бір машинада Compose file: құпиясын read-only bind mount ретінде қосады."},
            {"num": 2, "points": 5, "is_true": False, "text": "notes-web сайты қоймаға http://notes-store:6433 мекенжайы бойынша жүгінуі керек, себебі 6433 — жарияланған порт; STORE_URL-дегі 6000 порты бар мекенжай жұмыс істемейді.", "explanation": "Дұрыс емес. Бір Compose желісіндегі контейнерлер ішкі контейнер порты (6000) арқылы тікелей сөйлеседі; 6433 тек хосттан кіруге арналған."},
            {"num": 3, "points": 5, "is_true": True, "text": "STORE_URL-дегі notes-store атауын Docker-дің кіріктірілген DNS-і notes-store қызметі контейнерінің IP-мекенжайына түрлендіреді; егер бұл контейнерді жойып, docker compose up -d командасымен қайта құрса (жаңа контейнердің IP-мекенжайы басқа болуы мүмкін), STORE_URL-ді өзгертудің қажеті жоқ.", "explanation": "Дұрыс. Қызмет атауы (notes-store) жаңа контейнердің IP-іне автоматты түрде жаңарады."},
            {"num": 4, "points": 5, "is_true": False, "text": "docker compose down және docker compose up -d командаларынан кейін екі жазба да сақталады: down контейнерлерді stop сияқты тек тоқтатады, сондықтан /data/notes.txt файлы қалады.", "explanation": "Дұрыс емес. down контейнерлерді ТОҚТАТЫП ЖОЯДЫ! Ал notes-store-да том (volume) болмағандықтан /data/notes.txt жазбалары жоғалады."},
            {"num": 5, "points": 4, "is_true": True, "text": "Сол kz/notes-web:v1 образын тест ортасында басқа compose-файлмен (хосттың басқа порты, DB_PROVIDER=local, басқа кілт файлы) образды қайта жинамай іске қосуға болады: бұл баптаулар образда сақталмайды, іске қосу кезінде беріледі.", "explanation": "Дұрыс. Орта айнымалылары, порттар және құпиялар runtime кезінде беріледі."},
        ],
    },
    {
        "id": "D07-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "gallery/compose.yaml", "content": """services:
  log: { image: gallery/log:v1 }
  api: { image: gallery/api:v1, ports: ["8080"] }
  web: { image: gallery/web:v1, ports: ["8040:8080"], depends_on: [api, log] }"""},
        ],
        "table_headers": ["№", "Команда немесе оқиға", "Қызметтердің күйі", "Compose нәтижесі немесе әрекеті"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker compose up -d", "expected": ["gallery_default: бар; gallery-log-1: Up; gallery-api-1: Up (кездейсоқ порт); gallery-web-1: Up (8040->8080)", "Желі құрылды; log, api Created/Started, содан кейін web Created/Started"]},
            {"num": 2, "code": "docker compose up -d --scale api=3", "expected": ["gallery_default: бар; log-1: Up; api-1, api-2, api-3: Up (әрқайсысы кездейсоқ порт); web-1: Up", "log-1, api-1, web-1: Running; api-2, api-3: Created, Started"]},
            {"num": 3, "code": "docker compose up -d", "expected": ["gallery_default: бар; log-1: Up; api-1: Up; web-1: Up (api-2, api-3: жойылды)", "log-1, api-1, web-1: Running; api-2, api-3: Stopped, Removed"]},
            {"num": 4, "code": "docker compose stop", "expected": ["gallery_default: бар; log-1, api-1, web-1: Exited", "web-1, api-1, log-1: Stopped (шамамен 10 с күту)"]},
            {"num": 5, "code": "docker container rm -f gallery-log-1", "expected": ["gallery_default: бар; log-1: жойылды; api-1, web-1: Exited", "gallery-log-1 жойылды"]},
            {"num": 6, "code": "docker compose start", "expected": ["gallery_default: бар; log-1: жоқ; api-1, web-1: Up", "Тек бар api-1, web-1: Started (start жойылған log-1-ді қайта құрмайды!)"]},
            {"num": 7, "code": "docker compose up -d", "expected": ["gallery_default: бар; log-1, api-1, web-1: Up", "api-1, web-1: Running; жетіспейтін log-1: Created, Started"]},
            {"num": 8, "code": "docker compose down", "expected": ["Барлық контейнерлер жойылды; gallery_default: жойылды", "log-1, api-1, web-1: Stopped, Removed; желі жойылды"]},
        ],
        "summary": "3-жолда --scale-сіз up -d даналар санын 1-ге қайтарады. 6-жолда «start» жойылған log-1-ді құра алмайды, оны тек 7-жолдағы «up -d» қалпына келтіреді."
    },
    {
        "id": "D07-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "shop/compose.yaml", "content": """services:
  front: { image: shop/front:v1, ports: ["8050:8080"], depends_on: [cart, audit] }
  cart:  { image: shop/cart:v1 }
  audit: { image: shop/audit:v1 }"""},
        ],
        "table_headers": ["№", "Команда немесе оқиға", "Қызметтердің күйі", "Compose нәтижесі немесе әрекеті"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker compose up -d", "expected": ["shop_default: бар; shop-cart-1, shop-audit-1, shop-front-1: Up", "Желі құрылды; cart, audit Created/Started, сосын front Created/Started"]},
            {"num": 2, "code": "front ішінен DNS сұрауы: cart", "expected": ["өзгеріссіз", "1 IP-мекенжай (shop-cart-1 IP-і)"]},
            {"num": 3, "code": "docker compose up -d --scale cart=3", "expected": ["shop_default: бар; cart-1, cart-2, cart-3, audit-1, front-1: Up", "cart-1, audit-1, front-1: Running; cart-2, cart-3: Created, Started"]},
            {"num": 4, "code": "front ішінен DNS сұрауы: cart (қатарынан екі рет)", "expected": ["өзгеріссіз", "3 IP-мекенжай қайтарады (реттілігі round-robin бойынша ауысуы мүмкін)"]},
            {"num": 5, "code": "docker container rm -f shop-audit-1", "expected": ["shop_default: бар; audit-1: жойылды; cart-1..3, front-1: Up", "shop-audit-1 жойылды"]},
            {"num": 6, "code": "front ішінен DNS сұрауы: audit", "expected": ["өзгеріссіз", "Атау табылмады (NXDOMAIN)"]},
            {"num": 7, "code": "docker compose up -d", "expected": ["shop_default: бар; cart-1, audit-1, front-1: Up (cart-2, cart-3: жойылды)", "cart-1, front-1: Running; audit-1: Created, Started; cart-2, cart-3: Stopped, Removed"]},
            {"num": 8, "code": "front ішінен DNS: cart, сосын shop-cart-3", "expected": ["өзгеріссіз", "cart -> 1 IP-мекенжай; shop-cart-3 -> атау табылмады (ол 7-жолда жойылды)"]},
        ],
        "summary": "Docker DNS қызмет атауы (cart) бойынша барлық тірі даналардың IP-мекенжайын қайтарады (round-robin)."
    },
    {
        "id": "D07-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "todo каталогы; todo-net желісі бар (external: true); ./config/api-key.txt (k1); todo_todo-data атаулы томы (volumes: todo-data:)."},
        ],
        "table_headers": ["№", "Команда немесе оқиға", "Қызметтердің күйі", "Compose нәтижесі немесе әрекеті"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker compose up -d", "expected": ["todo-net: бар; todo_todo-data: бос; todo-store-1, todo-web-1: Up", "Желі бұрыннан бар (құрмайды); том құрылды; todo-store-1, сосын todo-web-1 Created/Started"]},
            {"num": 2, "code": "http://localhost:8061/add екі рет", "expected": ["todo-store-1, todo-web-1: Up; todo_todo-data: [items.txt (2 жол)]", "1-ші: «items: 1»; 2-ші: «items: 2»"]},
            {"num": 3, "code": "compose.yaml-да DB_MODE=prod; docker compose up -d", "expected": ["todo-store-1: Up; todo-web-1: Up (қайта құрылды); todo_todo-data: [items.txt (2 жол)]", "todo-store-1: Running (өзгермеді); todo-web-1: Recreated (Stopped, Removed, Created, Started)"]},
            {"num": 4, "code": "http://localhost:8060/", "expected": ["өзгеріссіз", "«mode: prod, key: k1, items: 2»"]},
            {"num": 5, "code": "docker compose down", "expected": ["Контейнерлер: жойылды; todo-net: бар (external); todo_todo-data: [items.txt (2 жол)] (сақталды!)", "Контейнерлер Stopped, Removed; external желі мен томға тимейді"]},
            {"num": 6, "code": "docker compose up -d; http://localhost:8061/add", "expected": ["todo-store-1, todo-web-1: Up; todo_todo-data: [items.txt (3 жол)]", "Құрылып іске қосылады; браузерде «items: 3»"]},
            {"num": 7, "code": "docker compose down -v", "expected": ["Контейнерлер: жойылды; todo_todo-data: жойылды (-v!); todo-net: бар (external!)", "Контейнерлер мен атаулы том жойылды"]},
            {"num": 8, "code": "docker compose up -d; http://localhost:8060/", "expected": ["todo-store-1, todo-web-1: Up; todo_todo-data: бос (жаңадан құрылды)", "«mode: prod, key: k1, items: 0»"]},
        ],
        "summary": "down атаулы томды да, external желіні де жоймайды; down -v атаулы томды жояды, бірақ external: true желіні бәрібір жоймайды."
    },
    {
        "id": "D07-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/report/compose.yaml", "content": """services:
  report-web:
    image: report-web:1
    ports: ["8040:80"]
    networks: [office]
networks:
  office:
    name: office-net
    external: true"""},
            {"type": "text", "content": "app.py Flask 8080 портын тыңдайды!"},
        ],
        "requirement": "Әзірлеуші: «docker compose up -d қажеттінің бәрін көтереді: localhost:8040 ашылады, office-net контейнерлері http://report-web:8080 алады».",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) compose.yaml ішінде ports: \"8040:80\" жазылған, ал app.py 8080 портын тыңдайды! Сондықтан хосттан localhost:8040 ЖҰМЫС ІСТЕМЕЙДІ! 2) office-net желісі external: true болғандықтан, docker network create office-net алдын ала орындалмаса, up -d қате береді!",
        "scenarios": [
            {"num": 1, "input": "office-net жоқ; docker compose up -d", "expected": "Қате: office-net желісі табылмады (external: true желіні Compose өзі құрмайды); контейнер құрылмайды.", "checks": "external: true желісі болмаса up -d сәтсіз аяқталатынын анықтайды."},
            {"num": 2, "input": "docker network create office-net -> up -d; хосттан http://localhost:8040 және office-net-тегі басқа контейнерден http://report-web:8080", "expected": "report-report-web-1: Up; localhost:8040 — байланыс үзілді / жауап жоқ (ҚАТЕ: 8040->80, ал сервер 8080-де!); office-net ішінен report-web:8080 — «report ok».", "checks": "Қате контейнер портын (80 орнына 8080) жариялау хосттан кіруді бұзатынын, бірақ ішкі DNS 8080-де істейтінін дәлелдейді."},
            {"num": 3, "input": "compose.yaml-да ports: \"8040:8080\" етіп түзетіп up -d -> хосттан http://localhost:8040", "expected": "report-report-web-1: Recreated, Up; localhost:8040 — «report ok».", "checks": "Порт сәйкестендірілгенде хосттан сәтті ашылатынын тексереді."},
            {"num": 4, "input": "docker compose down орындап, docker network ls тексеру", "expected": "report-report-web-1 жойылады, бірақ office-net желісі САҚТАЛАДЫ (external: true).", "checks": "external: true желісін down жоймайтынын тексереді."},
        ],
        "defense": "1) Әзірлеуші тұжырымы екі жерден қате: external желіні алдын ала құру керек, және ports-та «8040:80» орнына «8040:8080» болуы тиіс.\n2) Дегенмен ішкі желіде report-web:8080 адресі ports-қа тәуелсіз жұмыс істейді."
    },
    {
        "id": "D07-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/ticket/compose.yaml", "content": """services:
  ticket-api: { image: ticket-api:1 }    # іске қосуда time.sleep(5)!
  ticket-web:
    image: ticket-web:1
    ports: ["8050:8080"]
    depends_on: [ticket-api]"""},
        ],
        "requirement": "Әзірлеуші: «depends_on арқасында Compose ticket-web-ті ticket-api жұмыс істеп тұрғанда ғана іске қосады, сондықтан localhost:8050 categories=3 береді».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Қысқа depends_on тек контейнердің ІСКЕ ҚОСЫЛУЫН (Started) күтеді, оның 5 секундтық инициализациясын күтпейді! Сондықтан ticket-web бірден сұрау жіберіп «catalog unavailable» деп Exited (1) күйінде тоқтайды!",
        "scenarios": [
            {"num": 1, "input": "docker compose up -d, сосын logs пен localhost:8050 тексеру", "expected": "ticket-api-1: Up; ticket-web-1: Exited (1)! Журналда: «catalog unavailable»; localhost:8050 ашылмайды (ҚАТЕ!).", "checks": "depends_on қолданбаның дайын болуын күтпейтінін және ticket-web 1-ретте құлайтынын анықтайды."},
            {"num": 2, "input": "6+ секунд күтіп, docker compose up -d (немесе docker compose start ticket-web) қайта орындау", "expected": "ticket-api дайын болған соң ticket-web-1: Up; журнал: «catalog loaded: 3»; localhost:8050 -> «categories=3».", "checks": "API инициализациясы біткен соң қайта іске қосу сәтті өтетінін тексереді."},
            {"num": 3, "input": "compose.yaml-да ticket-web-ке «restart: on-failure» қосып up -d орындау, 10 с күту", "expected": "ticket-web-1 алғашқы секундтарда құлайды, Docker оны қайта іске қосады; 5 с-тан кейін Up және «categories=3».", "checks": "restart: on-failure арқылы уақытша іске қосылу жарысын (race condition) шешуді тексереді."},
            {"num": 4, "input": "ticket-web жұмыс істеп тұрғанда ticket-api-ді тоқтату (stop ticket-api), сосын localhost:8050 ашу", "expected": "ticket-api-1: Exited, ticket-web-1: Up және әлі «categories=3» жауап береді (анықтамалық іске қосылғанда 1 рет жүктелген!).", "checks": "ticket-web деректі тек стартапта кэштейтінін тексереді."},
        ],
        "defense": "1) Қысқа depends_on (condition: service_started) қолданбаның порт тыңдай бастауын күтпейді.\n2) Шешімі — restart: on-failure қосу немесе healthcheck + depends_on (condition: service_healthy) қолдану."
    },
    {
        "id": "D07-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 7,
        "chapter_title": "7-тарау: Running multi-container apps with Docker Compose",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/diary/compose.yaml", "content": """services:
  diary-store:
    image: diary-store:1
    restart: always
    environment: [DATA_FILE=/data/entries.txt]
    volumes: [./diary-data:/var/diary]
  diary-web:
    image: diary-web:1
    restart: always
    ports: ["80:8080"]
    environment: [STORE_URL=http://diary-store:6000]
    depends_on: [diary-store]
    secrets: [{source: diary-token, target: /app/secret/token.txt}]"""},
        ],
        "requirement": "Әзірлеуші: «ақауда қайта іске қосылады; жазбалар diary-data хост каталогында жатады және down/up-тан кейін сақталады; 80-порт; токенді контейнер ішінен өзгерту мүмкін емес».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: diary-store ішінде DATA_FILE=/data/entries.txt, ал compose.yaml хосттың ./diary-data каталогын /var/diary жолына байлаған (жолдар сәйкес емес)! Сондықтан ./diary-data БОС қалады, ал жазбалар контейнердің writable layer-інде сақталып, down кезінде ЖОҒАЛАДЫ!",
        "scenarios": [
            {"num": 1, "input": "up -d -> дұрыс токенмен (s3cret-42) POST /add -> GET /count -> down -> up -d -> GET /count", "expected": "down-ға дейін «entries=1», ./diary-data БОС! down+up-тан кейін «entries=0» (жазбалар жоғалды — ҚАТЕ: /var/diary орнына /data немесе DATA_FILE=/var/diary/entries.txt болуы керек еді!).", "checks": "DATA_FILE мен bind mount мақсаты сәйкес келмегендіктен деректер сақталмайтынын анықтайды."},
            {"num": 2, "input": "POST /add қате X-Token (немесе жоқ токен); және exec арқылы /app/secret/token.txt-ке жазуға тырысу", "expected": "POST /add -> 403 «forbidden»; exec жазу -> қате (Read-only file system).", "checks": "Құпия токеннің жұмысын және secret файлының контейнер ішінен тек оқуға арналғанын растайды."},
            {"num": 3, "input": "diary-web ішінен POST http://diary-store:6000/crash жіберу (os._exit(1)), 5 с кейін ps және GET /count тексеру", "expected": "diary-store-1 апатты аяқталады, restart: always арқасында автоматты қайта іске қосылады (Up); writable layer сақталғандықтан бұрынғы entries қалады.", "checks": "restart: always ақаудан кейін контейнерді қалпына келтіретінін тексереді."},
            {"num": 4, "input": "docker compose stop diary-store, 10 с күту, ps тексеру", "expected": "diary-store-1 Exited күйінде қалады (restart: always stop-пен тоқтатылған контейнерді Docker Engine қайта іске қосылғанша көтермейді).", "checks": "restart: always саясатының stop командасына қатысты ережесін тексереді."},
        ],
        "defense": "1) Негізгі қате: volumes ішінде «./diary-data:/data» (немесе DATA_FILE=/var/diary/entries.txt) болуы тиіс еді.\n2) Басқа талаптар (80-порт, read-only secret, crash кезіндегі restart: always) дұрыс жұмыс істейді."
    },

    # ==================== 8-ТАРАУ ====================
    {
        "id": "D08-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/proverbs-api:v2)", "content": """FROM python:3.12-slim
WORKDIR /app
RUN pip install flask
COPY app.py healthcheck.py ./
EXPOSE 5000
HEALTHCHECK --interval=10s --retries=3 CMD ["python", "healthcheck.py"]
CMD ["python", "app.py"]"""},
            {"type": "text", "content": "4-ші /proverb сұрауынан бастап /proverb пен /health 500 береді, бірақ процесс жұмысын жалғастырады. python:3.12-slim ішінде curl жоқ."},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "docker container run командасынан 3 секунд өткен соң docker container ls командасы proverbs контейнерінің күйін Up 3 seconds (health: starting) деп көрсетеді: бірінші тексеру әлі орындалған жоқ.", "explanation": "Дұрыс. Бірінші тексеру interval (10 с) өткенде ғана орындалады; оған дейін күй (health: starting)."},
            {"num": 2, "points": 5, "is_true": False, "text": "http://localhost:8094/proverb мекенжайына төрт сұрау жіберілді. Осыдан бір минут өткен соң Docker proverbs контейнерін өзі қайта іске қосады, себебі ол (unhealthy) күйін алды, және /proverb қайтадан мақалдармен жауап бере бастайды.", "explanation": "Дұрыс емес. Docker (unhealthy) күйін алған контейнерді ЕШҚАШАН өзі қайта іске қоспайды (тіпті restart саясаты болса да — restart тек процесс аяқталғанда істейді)."},
            {"num": 3, "points": 5, "is_true": False, "text": "python healthcheck.py тексеру командасын Docker хостта орындайды, сондықтан healthcheck.py ішінде жарияланған портты көрсету керек еді: http://localhost:8094/health; localhost:5000 мекенжайымен тексеру әрдайым сәтсіз болады.", "explanation": "Дұрыс емес. HEALTHCHECK контейнердің ІШІНДЕ орындалады, сондықтан контейнер ішіндегі 5000-портқа (localhost:5000) жүгіну дұрыс."},
            {"num": 4, "points": 5, "is_true": True, "text": "Егер Dockerfile-дағы HEALTHCHECK жолын HEALTHCHECK --interval=10s --retries=3 CMD curl --fail http://localhost:5000/health жолымен ауыстырып, образды қайта жинаса, одан құрылған жаңа контейнер қолданба сұрауларға дұрыс жауап беріп тұрса да (unhealthy) күйін алады.", "explanation": "Дұрыс. python:3.12-slim образында curl жоқ, сондықтан әр тексеру қате кодымен (127) аяқталып, 3 реттен соң контейнер (unhealthy) болады."},
            {"num": 5, "points": 4, "is_true": True, "text": "healthcheck.py тексеру нәтижесін Docker-ге шығу кодымен (exit code) хабарлайды: 0 — тексеру өтті (200 OK жауабы), 1 — тексеру өтпеді (жауап жоқ немесе 500 коды).", "explanation": "Дұрыс. Docker тексеру сәттілігін дәл шығу коды (0 vs !=0) арқылы анықтайды."},
        ],
    },
    {
        "id": "D08-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "/home/student/proverbs/docker-compose.yml", "content": """services:
  proverbs-api:
    image: kz/proverbs-api:v3   # образда HEALTHCHECK CMD ["python", "healthcheck.py"] бар!
    restart: on-failure
    ports: ["8094:5000"]
    healthcheck:
      interval: 10s
      timeout: 2s
      retries: 3
      start_period: 20s
  proverbs-web:
    image: kz/proverbs-web:v3   # CMD python depcheck.py && python app.py
    restart: on-failure
    ports: ["8095:8080"]
    healthcheck:
      test: ["CMD", "python", "healthcheck.py"]
      interval: 10s
      timeout: 2s
      retries: 3
      start_period: 10s"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "proverbs-api қызметінің healthcheck бөлімінде test өрісі жоқ, сондықтан Docker бұл контейнердің жұмысқа қабілеттілігін тексермейді, ал interval, timeout, retries және start_period баптаулары ештеңеге әсер етпейді.", "explanation": "Дұрыс емес. kz/proverbs-api:v3 образында HEALTHCHECK CMD бар; Compose-та test көрсетілмесе, образдағы тексеру командасы сақталады да, Compose тек уақыт параметрлерін қайта анықтайды."},
            {"num": 2, "points": 5, "is_true": True, "text": "proverbs-api контейнері іске қосылғаннан кейінгі алғашқы 20 секундта (қолданба деректерді жүктеп жатқанда) сәтсіз тексерулер retries санына қосылмайды; бірінші сәтті тексеру контейнерге бірден (healthy) күйін береді.", "explanation": "Дұрыс. start_period: 20s ішінде сәтсіздіктер саналмайды, ал алғашқы сәтті тексеру (healthy) береді."},
            {"num": 3, "points": 5, "is_true": True, "text": "Егер proverbs-web контейнері API сұрауларды қабылдай бастағаннан бұрын іске қосылса, depcheck.py 1 кодымен аяқталады, python app.py іске қосылмайды және контейнер тоқтайды; restart: on-failure салдарынан Docker оны қайта іске қосады, ал API қолжетімді болғанда сайт жұмыс істей бастайды.", "explanation": "Дұрыс. && операторы салдарынан depcheck.py құласа app.py іске қосылмайды, контейнер 1 кодымен шығып, restart: on-failure арқылы қайта қосылады."},
            {"num": 4, "points": 5, "is_true": False, "text": "http://localhost:8094/proverb мекенжайына төрт сұраудан кейін proverbs-api контейнері (unhealthy) күйін алады, және Docker оны қайта іске қосады, себебі қызметте restart: on-failure көрсетілген.", "explanation": "Дұрыс емес. Қолданба процесі аяқталмағандықтан (500 қайтарып жұмысын жалғастырады), restart: on-failure іске қосылмайды — контейнер Up (unhealthy) күйінде қалады."},
            {"num": 5, "points": 4, "is_true": False, "text": "Compose proverbs-web контейнерін proverbs-api (healthy) күйін алғаннан кейін ғана құрып, іске қосады: файлдағы healthcheck бөлімдері дәл осы үшін берілген.", "explanation": "Дұрыс емес. Compose-та depends_on (condition: service_healthy) жазылмаған, сондықтан екі қызмет те бір уақытта іске қосылады."},
        ],
    },
    {
        "id": "D08-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/proverbs-web:v2)", "content": """FROM python:3.12-slim
WORKDIR /app
RUN pip install flask
COPY app.py depcheck.py ./
ENV API_URL=http://proverbs-api:5000/health
EXPOSE 8080
CMD python depcheck.py && python app.py"""},
            {"type": "code", "lang": "bash", "label": "Іске қосу реті", "content": """> docker network create proverbs-net
> docker container run -d --name web --network proverbs-net -p 8095:8080 kz/proverbs-web:v2
> docker container run -d --name proverbs-api --network proverbs-net kz/proverbs-api:v2"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "docker container run ... --name web командасынан кейін web контейнері Exited (1) күйінде болады: proverbs-api контейнері әлі жоқ, depcheck.py 1 кодымен аяқталады, және && салдарынан python app.py командасы орындалмайды.", "explanation": "Дұрыс. DNS-те proverbs-api жоқ болғандықтан depcheck.py 1 кодымен тоқтайды."},
            {"num": 2, "points": 5, "is_true": True, "text": "Егер соңғы команда API-ды сол proverbs-net желісінде басқа атаумен (--name api) іске қосқанда, API жұмыс істеп тұрса да, web контейнеріндегі тәуелділікті тексеру (dependency check) өтпес еді.", "explanation": "Дұрыс. API_URL http://proverbs-api:5000/health атауын іздейді, ал желіде «api» ғана бар."},
            {"num": 3, "points": 5, "is_true": False, "text": "Соңғы командадан кейін бірнеше секундтан соң Docker web контейнерін өзі қайта іске қосады, себебі тәуелділік қолжетімді болды, және http://localhost:8095 сайты жұмыс істей бастайды.", "explanation": "Дұрыс емес. web контейнерінде --restart саясаты жоқ, сондықтан Exited (1) күйінде қала береді."},
            {"num": 4, "points": 5, "is_true": False, "text": "Басқа рет: алдымен proverbs-api контейнері, содан кейін web іске қосылды (екеуі де Up). Егер кейін API бұзылса (/health 500 деп жауап берсе), depcheck.py мұны анықтайды, және web контейнері 1 кодымен аяқталады.", "explanation": "Дұрыс емес. depcheck.py тек контейнер іске қосылғанда БІР РЕТ орындалады (startup check); app.py жұмыс істеп тұрғанда ол қайта тексерілмейді."},
            {"num": 5, "points": 4, "is_true": True, "text": "Кластерде (мысалы, Kubernetes) web-тің мұндай мінез-құлқы пайдалы: платформа аяқталған контейнерді қайта іске қосады немесе жаңасымен алмастырады, ал оған дейін API, сірә, қолжетімді болады; сондықтан аяқталған контейнер жұмыс істеп тұрған, бірақ пайдасыз контейнерден жақсы (тез құлау, fail-fast).", "explanation": "Дұрыс. Fail-fast үлгісі оркестраторға ақауды бірден көріп, контейнерді қайта іске қосуға мүмкіндік береді."},
        ],
    },
    {
        "id": "D08-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "proverbs/api:v1: HEALTHCHECK --interval=10s --retries=3. 3 мақалдан кейін /proverb пен /health 500 береді. Тексерулер t = 10, 20, 30, 40, 50, ... сәттерінде орындалады."},
        ],
        "table_headers": ["№", "Команда немесе оқиға", "Қызметтердің күйі", "Docker нәтижесі немесе әрекеті"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "t = 0: docker container run -d --name prov -p 8090:5000 proverbs/api:v1", "expected": ["prov: Up (health: starting)", "Контейнер құрылып іске қосылады, ID шығады"]},
            {"num": 2, "code": "t = 5: docker container ls", "expected": ["өзгеріссіз — prov: Up (health: starting)", "Бірінші тексеру t=10-да болады, әлі нәтиже жоқ -> (health: starting)"]},
            {"num": 3, "code": "t = 15: docker container ls", "expected": ["prov: Up (healthy)", "t=10 тексеруі 200 OK (exit 0) берді -> күй (healthy), FailingStreak=0"]},
            {"num": 4, "code": "t = 16: /proverb-ке қатарынан 4 сұрау", "expected": ["өзгеріссіз — prov: Up (healthy) (FailingStreak=0)", "1..3-ші: «proverb #1», «#2», «#3»; 4-ші: «error» (HTTP 500); calls=3"]},
            {"num": 5, "code": "t = 25: docker container ls", "expected": ["prov: Up (healthy) (FailingStreak=1)", "t=20 тексеруі 500 (exit 1) берді, бірақ retries=3 болғандықтан әлі (healthy)"]},
            {"num": 6, "code": "t = 45: docker container ls", "expected": ["prov: Up (unhealthy) (FailingStreak=3)", "t=30 (2-ші сәтсіз) және t=40 (3-ші сәтсіз == retries) -> (unhealthy)"]},
            {"num": 7, "code": "t = 55: INSPECT командасы", "expected": ["prov: Up (unhealthy) (FailingStreak=4)", "Шығыс: «running unhealthy 4» (t=50-де 4-ші сәтсіздік өтті)"]},
            {"num": 8, "code": "t = 60: rm -f prov; run ... prov; t = 75: docker container ls", "expected": ["Ескі prov жойылды; жаңа prov: Up (healthy)", "t=60-та жаңа контейнер starting, t=70-те тексеру сәтті (calls=0) -> t=75-те Up (healthy)"]},
        ],
        "summary": "retries=3 болғандықтан, қатарынан 3 сәтсіздік (t=20, 30, 40) өткен соң ғана (unhealthy) болады, ал t=50-де FailingStreak=4 болады (қайта іске қосылмайды)."
    },
    {
        "id": "D08-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "proverbs жобасы: api (proverbs/api:v2, healthcheck interval=10s, retries=2), web (proverbs/web:v1, restart: on-failure, CMD depcheck.py && web.py, healthcheck жоқ)."},
        ],
        "table_headers": ["№", "Команда немесе оқиға", "Қызметтердің күйі", "Docker / Compose нәтижесі немесе әрекеті"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker compose up -d web", "expected": ["proverbs_default: бар; proverbs-web-1: Exited (1) / Restarting (1) (api жоқ)", "web depcheck.py 1 кодымен құлайды, restart: on-failure қайта-қайта қосуға тырысады"]},
            {"num": 2, "code": "docker compose up -d api; 2 минуттан кейін ls", "expected": ["proverbs-api-1: Up (healthy); proverbs-web-1: Up", "api іске қосылып healthy болады; web-тің кезекті restart-ында depcheck сәтті өтіп web.py іске қосылады"]},
            {"num": 3, "code": "http://localhost:8092/ қатарынан 4 рет", "expected": ["өзгеріссіз (proverbs-api-1: Up (healthy), proverbs-web-1: Up)", "1..3-ші: «web: proverb #1», «#2», «#3»; 4-ші: «web: api error» (API 500 берді)"]},
            {"num": 4, "code": "30 с кейін — docker container ls", "expected": ["proverbs-api-1: Up (unhealthy); proverbs-web-1: Up", "2 рет сәтсіз тексеруден кейін (2×10s=20s) api unhealthy болады; web жұмыс істей береді (restart болмайды)"]},
            {"num": 5, "code": "http://localhost:8092/", "expected": ["өзгеріссіз", "«web: api error»"]},
            {"num": 6, "code": "web.py процесі 1 кодымен апатты аяқталды; 1 минуттан кейін ls -a", "expected": ["proverbs-api-1: Up (unhealthy); proverbs-web-1: Exited (1) / Restarting (1)", "restart: on-failure web-ті қайта қосады, бірақ api /health 500 беріп тұрғандықтан depcheck.py FAILED болып web іске қосыла алмайды!"]},
            {"num": 7, "code": "docker compose restart api; 2 минуттан кейін ls", "expected": ["proverbs-api-1: Up (healthy); proverbs-web-1: Up", "api таза күйде (calls=0) қайта қосылып healthy болады; web кезекті restart-та depcheck-тен өтіп Up болады"]},
            {"num": 8, "code": "http://localhost:8092/", "expected": ["өзгеріссіз", "«web: proverb #1»"]},
        ],
        "summary": "6-жолда web қайта іске қосылғанда depcheck.py қайта орындалады да, бұзылған (/health=500) api кесірінен web.py іске қосыла алмай қалады."
    },
    {
        "id": "D08-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "wisdom жобасы: api (13 с-тан кейін ғана тыңдайды, interval=5s, retries=2, start_period=30s), web (depends_on api condition: service_healthy)."},
        ],
        "table_headers": ["№", "Команда немесе оқиға", "Қызметтердің күйі", "Compose нәтижесі немесе әрекеті"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker compose up -d", "expected": ["wisdom_default: бар; wisdom-api-1: Up (healthy); wisdom-web-1: Up", "Екеуі Created; api Started; t=5,10 сәтсіз (start_period ішінде саналмайды); t=15 сәтті -> Healthy -> web Started!"]},
            {"num": 2, "code": "бірден http://localhost:8094/ қатарынан 4 рет", "expected": ["өзгеріссіз (api: Up (healthy), web: Up)", "«web: proverb #1», «#2», «#3», «web: api error» (up -d api healthy болған соң ғана аяқталды)"]},
            {"num": 3, "code": "30 с кейін — docker container ls", "expected": ["wisdom-api-1: Up (unhealthy); wisdom-web-1: Up", "2-жолдан кейін /health 500 береді; t=5,10 тексерулері (2 рет == retries) api-ді unhealthy етеді (алғашқы сәтті тексеруден соң start_period қорғамайды!)"]},
            {"num": 4, "code": "down; «start_period: 30s» өшіру; docker compose up -d", "expected": ["wisdom-api-1: Up (unhealthy); wisdom-web-1: Created (іске қосылмады!)", "t=5 (1-сәтсіз), t=10 (2-сәтсіз == retries -> unhealthy); up «dependency failed to start» қатесімен құлайды!"]},
            {"num": 5, "code": "up аяқталған соң 10 с өткенде — docker container ls -a", "expected": ["wisdom-api-1: Up (healthy!); wisdom-web-1: Created", "t=13-те api дайын болып, t=15 тексеруінен өтіп healthy болады; бірақ web бұрын құлаған up кесірінен Created күйінде қалады"]},
            {"num": 6, "code": "docker compose up -d", "expected": ["wisdom-api-1: Up (healthy); wisdom-web-1: Up", "api қазір healthy болғандықтан Compose web-ті сәтті іске қосады"]},
            {"num": 7, "code": "http://localhost:8094/", "expected": ["өзгеріссіз", "«web: proverb #1»"]},
            {"num": 8, "code": "down; service_healthy -> service_started; up -d; бірден http://localhost:8094/", "expected": ["wisdom-api-1: Up (health: starting); wisdom-web-1: Up", "api 13 с жүктелуін күтпей web іске қосылады -> бірден сұрау «web: api error» береді"]},
        ],
        "summary": "3-жолда start_period=30s болса да, бір рет healthy болған соң сәтсіздіктер саналады! 4-5 жолдарда start_period алынып тасталса, up unhealthy деп үзіледі, бірақ кейін api өзі healthy болады."
    },
    {
        "id": "D08-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (proverbs-api:1)", "content": """FROM python:3.12-slim
WORKDIR /app
RUN pip install flask
COPY app.py healthcheck.py ./
HEALTHCHECK --interval=10s --retries=3 CMD curl --fail http://localhost:5000/health
CMD ["python", "app.py"]"""},
            {"type": "text", "content": "python:3.12-slim образында curl ЖОҚ (бірақ healthcheck.py бар)!"},
        ],
        "requirement": "Әзірлеуші: «Іске қосылғаннан кейін бірден (healthy) көрсетеді; 3 сұраудан кейін 30 с-та (unhealthy); процесс тоқтаса да (unhealthy)».",
        "bug_note": "ҮШ ҚАТЕ ТҰЖЫРЫМ: 1) Образда curl жоқ болғандықтан, контейнер сұрауларға жауап берсе де 30 с-тан кейін (unhealthy) болады! 2) Іске қосылғаннан кейін бірден (healthy) емес, алғашқы 10 с (health: starting) болады! 3) Процесс тоқтаса, контейнер Up (unhealthy) емес, Exited болады!",
        "scenarios": [
            {"num": 1, "input": "Бастапқы Dockerfile, контейнерді іске қосып t=2 с және t=35 с кезінде ls/inspect және /proverb тексеру", "expected": "t=2 с: Up (health: starting) (бірден healthy емес!); /proverb 200 OK береді; бірақ t=35 с: Up (unhealthy) (curl жоқ, exit code != 0 — ҚАТЕ!).", "checks": "curl жоқтығынан жұмыс істеп тұрған контейнер unhealthy болатынын және бастапқы starting күйін анықтайды."},
            {"num": 2, "input": "Dockerfile-да CMD [\"python\", \"healthcheck.py\"] деп түзетіп, қайта жинап іске қосу; t=15 с тексеру", "expected": "t=15 с (1-тексеру t=10-да 0 кодымен өтті): Up (healthy).", "checks": "Дұрыс healthcheck.py қойылғанда 10 с-тан соң healthy болатынын растайды."},
            {"num": 3, "input": "Түзетілген образда /proverb-ке 4 сұрау жіберіп, t=45 с кезінде ls/inspect тексеру", "expected": "4-ші сұрауда 500 error; 3 сәтсіз тексеруден (3×10=30 с) кейін Up (unhealthy), FailingStreak=3.", "checks": "Қолданба іштей бұзылғанда healthcheck 30 с-та unhealthy күйін беретінін растайды."},
            {"num": 4, "input": "docker container stop proverbs жасап, docker container ls -a тексеру", "expected": "Күйі: Exited (unhealthy емес! Тоқтаған контейнерде healthcheck жүрмейді).", "checks": "«Қолданба процесі тоқтаса (unhealthy) болады» деген әзірлеуші тұжырымын теріске шығарады."},
        ],
        "defense": "1) Басты қате — slim образда жоқ curl-ды шақыру (healthcheck.py-ды қолдану керек).\n2) Сонымен қатар іске қосылғанда бірден healthy болмайды (health: starting), ал процесс тоқтаса Exited болады."
    },
    {
        "id": "D08-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "compose.yaml: proverbs-api PORT=8080; proverbs-web API_URL=http://proverbs-api:8080, restart: on-failure.\nБірақ web/depcheck.py ішінде: URL = \"http://proverbs-api:5000/health\" (5000 порт қатып жазылған!)."},
        ],
        "requirement": "Әзірлеуші: «depends_on керек емес, restart: on-failure арқасында proverbs-web бірнеше секундта proverb ok береді; API тоқтаса web қайта қосыла береді».",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) depcheck.py API_URL орта айнымалысын оқымай, 5000-портты тексереді, ал api 8080-де тыңдайды! Сондықтан proverbs-web ЕШҚАШАН іске қосылмайды (Restarting (1))! 2) Тіпті depcheck түзетілсе де, API кейін тоқтаса, depcheck қайта орындалмайды — web Up күйінде 503 «api unavailable» беріп тұра береді!",
        "scenarios": [
            {"num": 1, "input": "Бастапқы файлдармен docker compose up -d, 15 с күтіп ps -a, logs, localhost:8072 тексеру", "expected": "proverbs-api-1: Up; proverbs-web-1: Restarting (1) / Exited (1)! Журналда: «dependency check failed»; localhost:8072 жауап бермейді (ҚАТЕ!).", "checks": "depcheck.py-дағы 5000 порт compose.yaml-дағы PORT=8080-мен сәйкес келмейтінін анықтайды."},
            {"num": 2, "input": "compose.yaml-да API портарын 5000 ету (немесе depcheck.py-да API_URL + \"/health\" қолданып қайта жинау) -> up -d, 15 с күту", "expected": "Алғашқы 5 с-та web қайта қосылады (dependency check failed), сосын api дайын болғанда passed -> екеуі Up, localhost:8072 -> «proverb ok».", "checks": "Порт сәйкес болғанда ғана restart: on-failure уақытша күтуді шешетінін дәлелдейді."},
            {"num": 3, "input": "Сәтті іске қосудан кейін docker compose stop proverbs-api, сосын localhost:8072 сұрау", "expected": "proverbs-web-1 ҚАЙТА ІСКЕ ҚОСЫЛМАЙДЫ (Up күйінде қалады!); localhost:8072 -> 503 «api unavailable».", "checks": "«API тоқтаса web те аяқталады» деген әзірлеуші тұжырымын теріске шығарады (depcheck тек стартапта істейді)."},
            {"num": 4, "input": "1-ші сценарийде compose.yaml-дан restart: on-failure алып тастап up -d орындау", "expected": "proverbs-web-1 Exited (1) күйінде тоқтап қалады (қайта іске қосу әрекеті де болмайды).", "checks": "restart: on-failure саясатының рөлін тексереді."},
        ],
        "defense": "1) depcheck.py 5000-портқа қатты байланғандықтан PORT=8080 кезінде web мүлде көтерілмейді.\n2) depcheck тек контейнер қосылғанда 1 рет орындалады, сондықтан жұмыс барысында API өшсе web тоқтамайды (503 қайтарады)."
    },
    {
        "id": "D08-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 8,
        "chapter_title": "8-тарау: Supporting reliability with health checks and dependency checks",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "quota:1 (time.sleep(8), сосын әр с 10 МБ, memcheck startup + health). compose.yaml: restart: always, MEMORY_LIMIT_MB=300, MEMORY_AVAILABLE_MB=500, healthcheck interval=5s, retries=1 (start_period жоқ!)."},
        ],
        "requirement": "Әзірлеуші: «Лимит асқанда және ТЕК сонда ғана (unhealthy) болады; restart: always арқасында Docker unhealthy контейнерді бірден жаңасымен ауыстырады (self-healing)».",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) start_period жоқ және app.py 8 с ұйықтайды, ал interval=5s, retries=1! Сондықтан t=5 с кезінде-ақ (лимит аспай тұрып!) контейнер (unhealthy) болады! 2) t=40 с-та жады > 300 МБ болып (unhealthy) болса да, restart: always ОНЫ ҚАЙТА ІСКЕ ҚОСА АЛМАЙДЫ (RestartCount=0, процесс тірі!).",
        "scenarios": [
            {"num": 1, "input": "Бастапқы compose.yaml: up -d; t=2 с, t=6 с, t=12 с кездерінде ps/inspect тексеру", "expected": "t=2 с: Up (health: starting); t=6 с: Up (unhealthy) — 8 с ұйқы кезінде t=5 тексеруі құлады (лимит аспаса да unhealthy — 1-ҚАТЕ!); t=12 с (t=10 тексеруі өтті): Up (healthy).", "checks": "start_period жоқтығынан баяу стартап кезінде жалған unhealthy болатынын анықтайды."},
            {"num": 2, "input": "Сол контейнерді t=45 с дейін күту; /memory, inspect (RestartCount, State.Health) тексеру", "expected": "/memory > 300 (шамамен 370); t=40-та (unhealthy); бірақ RestartCount = 0 — Docker контейнерді қайта іске ҚОСПАЙДЫ (self-healing ЖОҚ — 2-ҚАТЕ!).", "checks": "restart: always саясатының unhealthy күйіне әсер етпейтінін дәлелдейді."},
            {"num": 3, "input": "compose.yaml-да start_period: 15s қосып up -d; t=6 с, t=12 с, t=45 с тексеру", "expected": "t=6 с: Up (health: starting) (unhealthy болмайды!); t=12 с: Up (healthy); t=45 с: Up (unhealthy).", "checks": "start_period стартап кезіндегі жалған дабылды жоятынын тексереді."},
            {"num": 4, "input": "compose.yaml-да MEMORY_AVAILABLE_MB=200 (LIMIT=300-ден аз) етіп up -d", "expected": "memcheck startup 1 кодымен құлайды, журналда «not enough memory»; restart: always контейнерді үздіксіз қайта іске қосады (Restarting / RestartCount өседі).", "checks": "Startup тексерісі өтпегенде контейнер шынымен аяқталып, restart: always іске қосылатынын тексереді."},
        ],
        "defense": "1) Әзірлеушінің екі тұжырымы да қате: start_period болмаған соң стартапта да unhealthy болады, және Docker unhealthy контейнерді restart: always-пен де қайта іске қоспайды.\n2) Self-healing үшін Docker Swarm/Kubernetes немесе процестің өзін тоқтату (exit) қажет."
    },
]

