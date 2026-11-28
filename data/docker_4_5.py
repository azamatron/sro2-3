"""Docker 4–5 тараулар (Packaging from source code, Sharing images) — 18 сұрақ."""

QUESTIONS = [
    # ==================== 4-ТАРАУ ====================
    {
        "id": "D04-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (multi-stage)", "content": """FROM python:3.12-slim AS prepare
WORKDIR /src
COPY calc.py test_calc.py ./
RUN echo "version=1.4" > build.txt

FROM python:3.12-slim AS check
COPY --from=prepare /src /src
WORKDIR /src
RUN python -m unittest test_calc && echo "tests: OK" >> build.txt

FROM python:3.12-alpine
WORKDIR /app
COPY --from=check /src/calc.py /src/build.txt ./
CMD ["cat", "/app/build.txt"]"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Қорытынды kz/calc образында бастапқы кодтың екі файлы да бар — calc.py және test_calc.py, өйткені check кезеңі (stage) prepare кезеңінен бүкіл /src каталогын алды.", "explanation": "Дұрыс емес. Қорытынды кезең check-тен ТЕК /src/calc.py және /src/build.txt файлдарын ғана көшірді; test_calc.py соңғы образда жоқ."},
            {"num": 2, "points": 5, "is_true": True, "text": "Егер test_calc.py ішіндегі тест өтпесе, docker image build командасы қатемен аяқталып, kz/calc образы құрылмас еді.", "explanation": "Дұрыс. Соңғы кезең check-тен файл көшіретіндіктен check кезеңі орындалады; RUN unittest қатемен аяқталса жинау тоқтайды."},
            {"num": 3, "points": 5, "is_true": False, "text": "check кезеңіндегі COPY --from=prepare /src /src нұсқаулығы src каталогын жинау контекстінен (build context), яғни хосттағы calc каталогынан көшіреді.", "explanation": "Дұрыс емес. --from=prepare жалаушасы хосттан емес, prepare жинау кезеңінің (stage) файлдық жүйесінен көшіреді."},
            {"num": 4, "points": 5, "is_true": True, "text": "docker container run kz/calc командасы екі жол шығарады: version=1.4 және tests: OK.", "explanation": "Дұрыс. prepare > арқылы 1-жолды, check >> арқылы 2-жолды build.txt-ге жазды, ал CMD соны басып шығарады."},
            {"num": 5, "points": 4, "is_true": True, "text": "RUN нұсқаулығындағы тест kz/calc образынан контейнер іске қосылған сайын емес, образды жинау кезінде орындалады.", "explanation": "Дұрыс. RUN жинау (build) кезінде, ал CMD контейнерді іске қосу (run) кезінде орындалады."},
        ],
    },
    {
        "id": "D04-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/quotes)", "content": """FROM python:3.12 AS builder
WORKDIR /usr/src/quotes
COPY requirements.txt .
RUN pip install --target /deps -r requirements.txt
COPY . .
RUN python -m zipapp app -o quotes.pyz

FROM python:3.12-slim
WORKDIR /srv
COPY --from=builder /deps ./deps
COPY --from=builder /usr/src/quotes/quotes.pyz .
ENV PYTHONPATH=/srv/deps
EXPOSE 5000
ENTRYPOINT ["python", "/srv/quotes.pyz"]"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Қорытынды kz/quotes образында app/server.py бастапқы коды бар /usr/src/quotes каталогы бар, өйткені ол builder кезеңінде COPY . . нұсқаулығымен сонда көшірілген.", "explanation": "Дұрыс емес. Қорытынды образға тек соңғы кезең (FROM python:3.12-slim) және COPY --from көшірген /srv/deps пен quotes.pyz ғана кіреді."},
            {"num": 2, "points": 5, "is_true": True, "text": "Егер тек app/server.py файлын өзгертіп, docker image build -t kz/quotes . командасын қайта орындаса, builder кезеңінде RUN pip install қадамы кэштен алынады, ал COPY . . және RUN python -m zipapp қайтадан орындалады.", "explanation": "Дұрыс. requirements.txt өзгермегендіктен pip install кэштен алынады, ал COPY . . сервер кодының өзгерісін көріп қайта орындалады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Егер requirements.txt файлына requests жолын қосып, образды қайта жинаса, builder кезеңінде тек RUN pip install қайтадан орындалады, ал COPY . . және RUN python -m zipapp кэштен алынады, өйткені app каталогындағы файлдар өзгермеген.", "explanation": "Дұрыс емес. requirements.txt өзгергенде COPY requirements.txt . кэші бұзылады да, одан КЕЙІНГІ барлық қадамдар (pip install, COPY . ., zipapp) қайта орындалады."},
            {"num": 4, "points": 5, "is_true": False, "text": "Егер Dockerfile-дан EXPOSE 5000 жолын өшіріп, образды қайта жинаса, -p 8085:5000 жалаушасы бар docker container run командасы контейнердің 5000 портын хосттың 8085 портына енді жариялай алмайды.", "explanation": "Дұрыс емес. EXPOSE тек ақпараттық метадерек; портты нақты жариялауды -p 8085:5000 жалаушасы орындайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "ENTRYPOINT нұсқаулығы да CMD сияқты контейнер іске қосылғанда орындалатын команданы береді: q1 контейнерінде python /srv/quotes.pyz жұмыс істеп тұр.", "explanation": "Дұрыс. ENTRYPOINT контейнердің негізгі орындалатын командасын анықтайды."},
        ],
    },
    {
        "id": "D04-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/gallery)", "content": """FROM python:3.12 AS builder
COPY main.py util.py /build/
RUN python -m zipapp /build -m "main:run" -o /gallery.pyz

FROM python:3.12-alpine
ENV QUOTES_URL="http://quotes:5000/quote"
CMD ["python", "/site/gallery.pyz"]
WORKDIR site
COPY index.html .
COPY --from=builder /gallery.pyz ."""},
            {"type": "code", "lang": "bash", "label": "Іске қосу командалары", "content": """> docker network create shop
> docker container run -d --name quotes --network shop kz/quotes-api
> docker container run -d --name gal1 -p 8090:8080 --network shop kz/gallery
> docker container run -d --name gal2 -p 8091:8080 kz/gallery"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "index.html файлы kz/gallery образында /site/index.html жолында орналасқан.", "explanation": "Дұрыс. Базалық образдың жұмыс каталогы «/» болғандықтан, салыстырмалы «WORKDIR site» /site каталогын орнатады."},
            {"num": 2, "points": 5, "is_true": False, "text": "gal2 контейнері де gal1 сияқты өз бетінде quotes контейнерінен алынған дәйексөзді көрсетеді, өйткені http://quotes:5000/quote мекенжайы образға QUOTES_URL айнымалысында жазылған.", "explanation": "Дұрыс емес. gal2 командасында --network shop ЖОҚ! Ол әдепкі bridge желісінде тұр, онда «quotes» DNS-атауы шешілмейді де, қате хабары шығады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Dockerfile-да CMD нұсқаулығы WORKDIR және COPY нұсқаулықтарынан бұрын тұр, сондықтан контейнер іске қосылғанда /site/gallery.pyz файлы әлі жоқ болады да, gal1 контейнері қатемен аяқталады.", "explanation": "Дұрыс емес. CMD жинау кезінде орындалмайды — ол тек метадерекке жазылып, бүкіл образ дайын болған соң контейнер іске қосылғанда ғана орындалады."},
            {"num": 4, "points": 5, "is_true": True, "text": "kz/gallery образы python:3.12 образынан әлдеқайда кіші, өйткені қорытынды образда тек соңғы кезең бар: builder кезеңінен оған тек gallery.pyz файлы түсті, ал python:3.12 қабаттары мен жинау құралдары онда жоқ.", "explanation": "Дұрыс. Көп кезеңді жинау (multi-stage build) өлшемді 1.02 ГБ-тан 57.6 МБ-қа дейін қысқартады."},
            {"num": 5, "points": 4, "is_true": True, "text": "gal1 контейнеріндегі қолданба бетін хосттағы браузерде http://localhost:8090 мекенжайы бойынша ашуға болады.", "explanation": "Дұрыс. -p 8090:8080 хосттың 8090 портын контейнердің 8080 портына жариялайды."},
        ],
    },
    {
        "id": "D04-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "kz/rates:v1 жиналған. Сосын requirements.txt файлына жаңа тәуелділік қосылды; Dockerfile және app өзгермеді. Команда: docker image build -t kz/rates:v2 ."},
        ],
        "table_headers": ["№", "Dockerfile нұсқауы", "Қайта жинау: CACHED немесе қайтадан, және неге", "Нұсқаудан кейін не бар (қай кезеңде)"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "FROM python:3.12-slim AS builder", "expected": ["жергілікті кэштен — базалық образ өзгермеген (builder кезеңі басталады)", "builder: python:3.12-slim базалық файлдары"]},
            {"num": 2, "code": "COPY requirements.txt /build/", "expected": ["қайтадан — requirements.txt мазмұны өзгерген", "builder: /build/requirements.txt (жаңа)"]},
            {"num": 3, "code": "RUN pip install --target /build/app -r /build/requirements.txt", "expected": ["қайтадан — 2-қадам кэшті бұзды", "builder: /build/requirements.txt, /build/app/ ішінде орнатылған тәуелділіктер"]},
            {"num": 4, "code": "COPY . /build/", "expected": ["қайтадан — алдыңғы қадам қайта орындалды", "builder: /build/app/__main__.py, /build/app/rates.py, тәуелділіктер, Dockerfile, requirements.txt"]},
            {"num": 5, "code": "RUN python -m zipapp /build/app -o /build/rates.pyz", "expected": ["қайтадан — алдыңғы қадам қайта орындалды", "builder: /build/rates.pyz архиві (жаңа тәуелділіктермен)"]},
            {"num": 6, "code": "FROM python:3.12-slim", "expected": ["жергілікті кэштен — қорытынды кезең басталады", "қорытынды кезең: python:3.12-slim базалық файлдары"]},
            {"num": 7, "code": "COPY --from=builder /build/rates.pyz /srv/", "expected": ["қайтадан — builder кезеңінен келген rates.pyz мазмұны өзгерді", "қорытынды кезең: /srv/rates.pyz"]},
            {"num": 8, "code": "ENTRYPOINT [\"python\", \"/srv/rates.pyz\"]", "expected": ["метадеректер, жеке жинау қадамы жоқ", "қорытынды образ: /srv/rates.pyz; ENTRYPOINT: python /srv/rates.pyz (builder кірмейді)"]},
        ],
        "summary": "requirements.txt 2-қадамда өзгерген соң builder кезеңі толық қайта орындалады, ал rates.pyz өзгергендіктен қорытынды кезеңдегі 7-қадам да қайта орындалады."
    },
    {
        "id": "D04-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "kz/orders:1.0 жиналған. Сосын тек src/server.py өзгертілді; Dockerfile және src/requirements.txt өзгермеді. Команда: docker image build -t kz/orders:1.1 ."},
        ],
        "table_headers": ["№", "Dockerfile нұсқауы", "Қайта жинау: CACHED немесе қайтадан, және неге", "Нұсқаудан кейін не бар (қай кезеңде)"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "FROM python:3.12-slim AS builder", "expected": ["жергілікті кэштен (builder кезеңі басталады)", "builder: python:3.12-slim"]},
            {"num": 2, "code": "COPY src/requirements.txt /tmp/", "expected": ["CACHED — src/requirements.txt өзгермеген", "builder: /tmp/requirements.txt"]},
            {"num": 3, "code": "RUN pip install --target /deps -r /tmp/requirements.txt", "expected": ["CACHED — 2-қадам кэштен алынды", "builder: /tmp/requirements.txt, /deps/ (орнатылған пакеттер)"]},
            {"num": 4, "code": "FROM python:3.12-slim", "expected": ["жергілікті кэштен (қорытынды кезең басталады)", "қорытынды кезең: python:3.12-slim"]},
            {"num": 5, "code": "CMD [\"python\", \"server.py\"]", "expected": ["метадеректер, жеке жинау қадамы жоқ", "CMD: python server.py"]},
            {"num": 6, "code": "WORKDIR /app", "expected": ["CACHED — нұсқау өзгермеген", "қорытынды кезең: WORKDIR /app"]},
            {"num": 7, "code": "COPY --from=builder /deps/ /app/deps/", "expected": ["CACHED — builder-дегі /deps/ өзгермеген", "қорытынды кезең: /app/deps/, WORKDIR /app"]},
            {"num": 8, "code": "COPY src/ .", "expected": ["қайтадан — src/server.py мазмұны өзгерді", "қорытынды образ: /app/deps/, /app/server.py (жаңа), /app/requirements.txt; WORKDIR /app; CMD: python server.py"]},
        ],
        "summary": "Бүкіл builder кезеңі (1–3) және 6–7 қадамдар CACHED! Тек соңғы «COPY src/ .» қадамы ғана қайта орындалады."
    },
    {
        "id": "D04-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "kz/gallery:v1 жиналған. Сосын тек index.html өзгертілді; Dockerfile, main.py, util.py өзгермеді. Команда: docker image build -t kz/gallery:v2 ."},
        ],
        "table_headers": ["№", "Dockerfile нұсқауы", "Қайта жинау: CACHED немесе қайтадан, және неге", "Нұсқаудан кейін не бар (қай кезеңде)"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "FROM python:3.12-slim AS builder", "expected": ["жергілікті кэштен (builder кезеңі)", "builder: python:3.12-slim"]},
            {"num": 2, "code": "COPY main.py util.py /build/", "expected": ["CACHED — main.py және util.py өзгермеген", "builder: /build/main.py, /build/util.py"]},
            {"num": 3, "code": "RUN python -m zipapp ...", "expected": ["CACHED — 2-қадам кэштен", "builder: /build/{main.py, util.py}, /server архиві"]},
            {"num": 4, "code": "FROM python:3.12-alpine", "expected": ["жергілікті кэштен (қорытынды кезең)", "қорытынды кезең: python:3.12-alpine"]},
            {"num": 5, "code": "CMD [\"/web/server\"]", "expected": ["метадеректер, жеке жинау қадамы жоқ", "CMD: /web/server"]},
            {"num": 6, "code": "WORKDIR web", "expected": ["CACHED — нұсқау өзгермеген", "қорытынды кезең: WORKDIR /web"]},
            {"num": 7, "code": "COPY index.html .", "expected": ["қайтадан — index.html мазмұны өзгерді", "қорытынды кезең: /web/index.html (жаңа)"]},
            {"num": 8, "code": "COPY --from=builder /server .", "expected": ["қайтадан — 7-қадамнан кейін қорытынды кезең кэші бұзылды", "қорытынды образ: /web/index.html (жаңа), /web/server; WORKDIR /web; CMD: /web/server"]},
        ],
        "summary": "Бүкіл builder кезеңі (1–3) CACHED, ал қорытынды кезеңде 7-қадам (index.html) өзгергендіктен 7 және 8-қадамдар қайта орындалады."
    },
    {
        "id": "D04-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/vat)", "content": """FROM python:3.12-slim AS builder
WORKDIR /src
COPY calc.py .
RUN python -m py_compile calc.py

FROM python:3.12-slim AS tester
WORKDIR /test
COPY --from=builder /src/calc.py .
COPY test_calc.py .
RUN python -m unittest -v test_calc

FROM python:3.12-alpine
WORKDIR /app
COPY --from=builder /src/calc.py .
CMD ["python", "calc.py"]"""},
        ],
        "requirement": "Әріптес: «tester кезеңі — сапа бақылауы: calc.py-да тест ұстайтын қате болса, жинау құлайды, kz/vat:v2 пайда болмайды» дейді. Осыны тексеретін 4 сценарий.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ (BuildKit!): Соңғы кезең «COPY --from=builder» деп жазылған, яғни «tester» кезеңінен ЕШТЕҢЕ көшірмейді! BuildKit соңғы кезеңге қатысы жоқ кезеңдерді (tester) ӨТКІЗІП ЖІБЕРЕДІ! Сондықтан calc.py-да логикалық қате болса да тесттер мүлде орындалмайды да, қатесі бар kz/vat:v2 сәтті жиналып шығады!",
        "scenarios": [
            {"num": 1, "input": "calc.py мен test_calc.py өзгертілмеді", "expected": "Жинау сәтті (builder және соңғы кезең — CACHED; tester өткізіледі); run -> «1000 тг с НДС: 1120.0»; ls /app -> тек calc.py (test_calc.py жоқ).", "checks": "Соңғы образда тесттер жоқ екенін және кэшті тексереді."},
            {"num": 2, "input": "calc.py-да логикалық қате жасау (1.12 орнына 1.20)", "expected": "Талап (әріптес): жинау unittest-те құлауы керек.\nНақты (BuildKit): tester кезеңі ӨТКІЗІЛЕДІ, жинау СӘТТІ өтіп, kz/vat:v2 «1200.0» шығарады (ҚАТЕ!).", "checks": "Соңғы кезең tester-ге сілтеме жасамағандықтан BuildKit тест кезеңін орындамайтынын анықтайды!"},
            {"num": 3, "input": "test_calc.py ішінде синтаксистік қате немесе сәтсіз assert жазу", "expected": "BuildKit tester кезеңін өткізіп жібергендіктен жинау бәрібір СӘТТІ өтеді (tester орындалмайды).", "checks": "test_calc.py өзгерісінің жинауға мүлде әсер етпейтінін растайды."},
            {"num": 4, "input": "calc.py-да синтаксистік қате жасау (мысалы, қос нүктені алып тастау)", "expected": "builder: COPY — қайта, builder: RUN py_compile — ҚҰЛАЙДЫ (жинау қатемен аяқталып, v2 құрылмайды).", "checks": "builder кезеңі соңғы кезеңге керек болғандықтан орындалатынын және синтаксис қатесін ұстайтынын тексереді."},
        ],
        "defense": "1) BuildKit граф бойынша тек соңғы кезеңге қажет кезеңдерді орындайды. Соңғы кезең calc.py-ды tester-ден алса (--from=tester), сонда ғана тест кезеңі міндетті түрде орындалады.\n2) Қазіргі күйде tester кезеңі мүлде босқа жазылған."
    },
    {
        "id": "D04-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/gallery)", "content": """FROM python:3.12 AS builder
WORKDIR /src
COPY . .
RUN python -m zipapp app -o server.pyz

FROM python:3.12-alpine
WORKDIR /web
COPY --from=builder /src/server.pyz .
COPY static/index.html .
CMD ["python", "server.pyz"]"""},
        ],
        "requirement": "Әріптес: «1) Тек static/index.html өзгертілсе, server.pyz қайта жиналмайды — тек соңғы қадам орындалады. 2) Соңғы образда тек server.pyz және index.html бар — бастапқы код та, README.md да жоқ».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: 2-тұжырым ДҰРЫС, бірақ 1-тұжырым ҚАТЕ! Себебі builder кезеңінде «COPY . .» тұр — ол бүкіл контексті (соның ішінде static/index.html мен README.md-ны да!) көшіреді! Сондықтан static/index.html немесе README.md өзгерсе де builder кезеңі қайтадан орындалады!",
        "scenarios": [
            {"num": 1, "input": "Файлдарды өзгертпей v2 жинап, ls /web тексеру", "expected": "Барлық қадам CACHED; ls /web -> тек server.pyz және index.html (README.md, app/ жоқ; 2-тұжырым РАСТАЛДЫ).", "checks": "Multi-stage соңғы образда артық бастапқы файлдар қалмайтынын тексереді."},
            {"num": 2, "input": "Тек static/index.html өзгертіліп, v2 жиналды және браузерде ашылды", "expected": "builder: COPY . . — ҚАЙТА, builder: RUN zipapp — ҚАЙТА (1-тұжырым ТЕРІСКЕ ШЫҒАРЫЛДЫ!); соңғы кезең: COPY index.html — қайта; браузерде жаңа бет.", "checks": "COPY . . кесірінен HTML өзгерісі server.pyz-ді қайта жинататынын анықтайды."},
            {"num": 3, "input": "Тек README.md өзгертілді", "expected": "builder: COPY . . — ҚАЙТА, builder: RUN zipapp — ҚАЙТА; соңғы кезең: COPY --from=builder және COPY index.html — CACHED (екеуі де өзгермеген).", "checks": "Қолданбаға қатысы жоқ README.md те builder кэшін бұзатынын тексереді (COPY app/ ./app/ керек еді)."},
            {"num": 4, "input": "Тек app/__main__.py өзгертілді", "expected": "builder: COPY . ., RUN zipapp — ҚАЙТА; соңғы кезең: COPY --from=builder — ҚАЙТА, COPY index.html — ҚАЙТА (алдыңғы қадам кэшті бұзды).", "checks": "Код өзгергенде екі кезеңнің де тиісті қадамдары қайта орындалуын тексереді."},
        ],
        "defense": "1) 1-тұжырым қате, себебі builder кезеңінде «COPY . .» орнына «COPY app/ ./app/» жазылуы керек еді (немесе .dockerignore қолдану).\n2) 2-тұжырым дұрыс: alpine негізіндегі соңғы образда тек server.pyz және index.html қалады."
    },
    {
        "id": "D04-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 4,
        "chapter_title": "4-тарау: Packaging applications from source code into Docker images",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "kz/quotes-api (5000-порт) және kz/gallery (8080-порт, ENV QUOTES_URL=\"http://quotes:5000/quote\").\nТізбек:\n  docker network create ?\n  docker container run -d --name ? --network ? kz/quotes-api\n  docker container run -d --name gallery -p ? --network ? ? kz/gallery"},
        ],
        "requirement": "Нәтижелері әртүрлі 4 сценарий: қолданба жұмыс істейді, дәйексөздер қызметі табылмайды, бет ашылмайды және т.б.",
        "bug_note": "Маңызды нүктелер: 1) Екі контейнер бір user-defined желіде болуы тиіс; 2) API контейнер атауы QUOTES_URL ішіндегі хостқа (quotes) сәйкес болуы немесе -e QUOTES_URL берілуі тиіс; 3) -p хост:8080 болуы тиіс.",
        "scenarios": [
            {"num": 1, "input": "network=shop; quotes (--name quotes --network shop); gallery (-p 8090:8080 --network shop); браузер: localhost:8090", "expected": "Екі контейнер Up; браузерде: «Цитата дня: Білім — бақыт кілті».", "checks": "Бір желідегі атау бойынша DNS-іздеу және портты дұрыс жариялауды тексереді."},
            {"num": 2, "input": "network=shop; API атауы --name api (--network shop); gallery (-p 8090:8080 --network shop, -e жоқ)", "expected": "Екі контейнер Up; браузерде 502: «Ошибка: сервис цитат недоступен (http://quotes:5000/quote)».", "checks": "Желі ортақ болса да контейнер атауы (api) QUOTES_URL-дегі атауға (quotes) сәйкес келмесе, байланыс болмайтынын тексереді."},
            {"num": 3, "input": "Алдыңғыдай --name api, бірақ gallery-ге -e QUOTES_URL=http://api:5000/quote қосу", "expected": "Екі контейнер Up; браузерде: «Цитата дня: Білім — бақыт кілті».", "checks": "-e арқылы қоршаған орта айнымалысын қайта анықтап, образды қайта жинамай-ақ баптауға болатынын тексереді."},
            {"num": 4, "input": "quotes --network shop ішінде, ал gallery --network-сыз (-p 8090:8080) НЕ -p 8090:5000", "expected": "Желісіз болса — браузерде 502 қатесі (DNS quotes табылмайды); -p 8090:5000 болса — браузер мүлде ашылмайды (gallery 8080-де тыңдайды).", "checks": "Әдепкі bridge желісінде DNS жұмыс істемейтінін / қате порт жариялау салдарын тексереді."},
        ],
        "defense": "1) Пайдаланушы желісінде (user-defined bridge) Docker кіріктірілген DNS контейнер атауын IP-ге айналдырады.\n2) Контейнер атауы өзгерсе, оны -e QUOTES_URL арқылы образды қайта жинамай түзетуге болады."
    },

    # ==================== 5-ТАРАУ ====================
    {
        "id": "D05-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "Наурыз және Сәуір командалары", "content": """# Наурыз:
> docker image build -t shop/api .
> docker image tag shop/api kzstudent/api:1.4
> docker image tag shop/api reg.school.kz:5010/shop/api:1.4
> docker image tag shop/api reg.school.kz:5010/shop/api:latest
> docker image push reg.school.kz:5010/shop/api:1.4
> docker image push reg.school.kz:5010/shop/api:latest
# Сәуір:
> docker image build -t shop/api:1.5 .
> docker image tag shop/api:1.5 reg.school.kz:5010/shop/api:1.5
> docker image push reg.school.kz:5010/shop/api:1.5"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Бірінші командадағы shop/api образ сілтемесі (image reference) — docker.io/shop/api:latest сілтемесінің қысқа түрі: тіркелгі домені көрсетілмесе, Docker Hub қойылады, ал тег (tag) көрсетілмесе — latest тегі.", "explanation": "Дұрыс. Docker әдепкі тіркелгі ретінде docker.io (Docker Hub) және әдепкі тег ретінде :latest қояды."},
            {"num": 2, "points": 5, "is_true": False, "text": "reg.school.kz:5010/shop/api:1.4 сілтемесіндегі reg.school.kz:5010 бөлігі — Docker Hub-тағы аккаунт атауы, сондықтан push командасы образды Docker Hub-қа жіберді.", "explanation": "Дұрыс емес. Нүктесі немесе порты бар бірінші бөлік (reg.school.kz:5010) — жеке тіркелгінің (registry) домендік мекенжайы, Docker Hub аккаунты емес."},
            {"num": 3, "points": 5, "is_true": True, "text": "docker image push kzstudent/api:1.4 командасы сол образды reg.school.kz:5010-ға емес, Docker Hub-қа — kzstudent аккаунтының api репозиторийіне (repository) жіберер еді.", "explanation": "Дұрыс. kzstudent-те нүкте/порт жоқ, сондықтан ол Docker Hub-тағы аккаунт/репозиторий ретінде танылады."},
            {"num": 4, "points": 5, "is_true": False, "text": "Мамырда басқа компьютерде docker image pull reg.school.kz:5010/shop/api командасы орындалды — ол 1.5 нұсқасын жүктеп алады, өйткені latest тегі әрқашан ең жаңа нұсқаны білдіреді.", "explanation": "Дұрыс емес. Сәуірде latest тегі 1.5-ке қайта тағайындалып push жасалмаған! Тіркелгіде latest әлі 1.4 нұсқасын көрсетіп тұр."},
            {"num": 5, "points": 4, "is_true": True, "text": "FROM python:3.12-slim жолында python — репозиторий атауы, 3.12-slim — тег; тіркелгі көрсетілмеген, сондықтан жергілікті кэште жоқ образды Docker Docker Hub-тан жүктеп алады.", "explanation": "Дұрыс. Ресми Docker Hub образы (library/python) Docker Hub-тан тартылады."},
        ],
    },
    {
        "id": "D05-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "Командалар", "content": """> docker image build -t shop/api:1.0 .
> docker image tag shop/api:1.0 reg.school.kz:5010/shop/api:1.0
> docker image tag shop/api:1.0 kzstudent/api:1.0
> docker image push reg.school.kz:5010/shop/api:1.0
> docker image push reg.school.kz:5010/shop/api:1.0
> docker image rm shop/api:1.0"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Екі docker image tag командасынан кейін компьютерде үш бөлек образ бар, әрқайсысында қабаттардың (layers) өз көшірмесі бар, сондықтан образдар дискіде shop/api:1.0-ден үш есе көп орын алады.", "explanation": "Дұрыс емес. tag командасы көшірме жасамайды — ол бірдей IMAGE ID-ге қосымша атау (сілтеме) ғана береді."},
            {"num": 2, "points": 5, "is_true": False, "text": "docker image rm shop/api:1.0 командасы образды қабаттарымен бірге жойды, сондықтан одан кейін kzstudent/api:1.0 сілтемесі енді жұмыс істемейді.", "explanation": "Дұрыс емес. Басқа тегтер (reg.school.kz:5010/shop/api:1.0, kzstudent/api:1.0) әлі бар болғандықтан, rm тек shop/api:1.0 тегін (untag) ғана өшіреді; образ бен қабаттар сақталады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Екінші (қайталанған) push образдың барлық қабаттарын тіркелгіге қайтадан жібереді, өйткені push образды әрқашан толығымен жібереді.", "explanation": "Дұрыс емес. Екінші push кезінде тіркелгіде барлық қабат бар («Layer already exists»), ештеңе қайта жүктелмейді."},
            {"num": 4, "points": 5, "is_true": True, "text": "Егер осы командалардан кейін тек app.py өзгертіліп, shop/api:1.1 образы жиналса, оған reg.school.kz:5010/shop/api:1.1 сілтемесі берілсе және ол үшін push орындалса, образ қабаттарының ішінен тіркелгіге тек COPY app.py . нұсқаулығының қабаты жіберіледі.", "explanation": "Дұрыс. Алдыңғы қадамдар (python:3.12-slim, pip install) кэштен алынып, тіркелгіде бұрыннан бар болады; тек жаңа app.py қабаты ғана Pushed болады."},
            {"num": 5, "points": 4, "is_true": True, "text": "Бірінші push бос тіркелгіге образдың барлық қабаттарын, соның ішінде python:3.12-slim базалық образының қабаттарын да жіберді.", "explanation": "Дұрыс. Бос жеке тіркелгіде базалық қабаттар да жоқ болғандықтан, бәрі бірінші рет жіберіледі."},
        ],
    },
    {
        "id": "D05-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "text", "content": "Релиздер: наурыз — 1.4.2, сәуір — 1.4.7, мамыр — 1.5.0, маусым — 2.0.1. Әр релизде [major].[minor].[patch], [major].[minor], [major], latest тегтері жаңартылып отырады."},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Мамыр релизінен кейін shop/web:1 тегі (tag) 1.5.0 нұсқасын, ал shop/web:1.4 тегі 1.4.7 нұсқасын көрсетеді.", "explanation": "Дұрыс. 1.5.0 кезінде :1.5, :1, :latest жаңарды, ал :1.4 тегіне тимегендіктен ол сәуірдегі 1.4.7-де қалды."},
            {"num": 2, "points": 5, "is_true": False, "text": "Маусым релизінен кейін shop/web:1 тегі 2.0.1 нұсқасын көрсетеді, өйткені бұл ең жаңа нұсқа.", "explanation": "Дұрыс емес. Маусымдағы 2.0.1 релизі :2.0, :2 және :latest тегтерін жаңартады, ал :1 тегі мамырдағы 1.5.0-де қалады."},
            {"num": 3, "points": 5, "is_true": True, "text": "FROM reg.school.kz:5010/shop/web:1.4.2 жазған тұтынушы маусымда қайта жинағанда наурыздағыдай базалық образды алады, бірақ 1.4.7 нұсқасындағы түзетулерді алмайды.", "explanation": "Дұрыс. Нақты patch тегі (1.4.2) ешқашан жылжымайды."},
            {"num": 4, "points": 5, "is_true": False, "text": "Тұтынушыға ең сенімдісі — FROM reg.school.kz:5010/shop/web:latest жазу: сонда наурыздағы және маусымдағы жинау бірдей нәтиже береді.", "explanation": "Дұрыс емес. latest наурызда 1.4.2-ге, ал маусымда 2.0.1-ге сілтейді (major нұсқасы да өзгеріп кетеді!). Тұрақтылық үшін нақты нұсқа (немесе дайджест) көрсету керек."},
            {"num": 5, "points": 4, "is_true": True, "text": "Маусым релизінен кейін орындалған docker image pull reg.school.kz:5010/shop/web командасы 2.0.1 нұсқасын жүктеп алады.", "explanation": "Дұрыс. Тегсіз pull әдепкі бойынша :latest тегін алады, ал маусымда latest 2.0.1-ге тең."},
        ],
    },
    {
        "id": "D05-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бастапқы күй: жергілікті кэште shop/web:v1 және registry:2 бар; контейнерлер жоқ; 5010 порты бос; registry:2 томсыз іске қосылады. ID-лер: 1-жол — 5a7c3e91d0b2, 7-жол — 8b14f6c2a9e0."},
        ],
        "table_headers": ["№", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker container run -d -p 5010:5000 --restart always registry:2", "expected": ["Жергілікті: shop/web:v1, registry:2; Контейнер: 5a7c: Up; Тіркелгі: бос", "5a7c3e91d0b2... ID-і шығады, тіркелгі іске қосылады"]},
            {"num": 2, "code": "docker image tag shop/web:v1 reg.school.kz:5010/shop/web:v1", "expected": ["Жергілікті: shop/web:v1, reg.school.kz:5010/shop/web:v1 (бір ID), registry:2; 5a7c: Up; Тіркелгі: бос", "Шығыс жоқ (тег сәтті қойылды)"]},
            {"num": 3, "code": "docker image push reg.school.kz:5010/shop/web:v1", "expected": ["Жергілікті: өзгеріссіз; 5a7c: Up; Тіркелгі: shop/web [v1]", "Барлық қабаттар «жіберілді» (Pushed)"]},
            {"num": 4, "code": "docker image push reg.school.kz:5010/shop/web:v1", "expected": ["өзгеріссіз", "Барлық қабаттар «бұрыннан бар» (Layer already exists)"]},
            {"num": 5, "code": "docker image push reg.school.kz:5010/shop/web:v2", "expected": ["өзгеріссіз", "Қате: мұндай жергілікті образ (v2 тегі) жоқ"]},
            {"num": 6, "code": "docker image rm reg.school.kz:5010/shop/web:v1", "expected": ["Жергілікті: shop/web:v1, registry:2 (reg.school.kz:5010/... тегі жойылды); 5a7c: Up; Тіркелгі: shop/web [v1]", "Untagged: reg.school.kz:5010/shop/web:v1 (қабаттар сақталды)"]},
            {"num": 7, "code": "docker container rm -f 5a; сосын қайта run ... registry:2", "expected": ["5a7c: жойылды; 8b14: Up; Тіркелгі: БОС (том болмаған соң дерек жоғалды!)", "5a7c жойылады, жаңа 8b14 ID-і шығады"]},
            {"num": 8, "code": "docker image pull reg.school.kz:5010/shop/web:v1", "expected": ["өзгеріссіз (тіркелгі бос, жергілікті кэште де :v1 тегі жоқ)", "Қате: тіркелгіде мұндай образ/манифест табылмады (manifest unknown)"]},
        ],
        "summary": "7-жолда registry:2 томсыз (volume) іске қосылғандықтан, 5a7c жойылғанда тіркелгідегі барлық образдар жоғалды, сондықтан 8-жолда pull қате береді."
    },
    {
        "id": "D05-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Тіркелгіде shop/api [1.0.3, 1.0, 1, latest] (бәрі 1.0.3). К1-де солар + жаңа app.py («api 1.1.0»). К2-де тек :1 (1.0.3). К2 ID-лері: 5-жол 2f6a, 7-жол 6d08, 8-жол a93c."},
        ],
        "table_headers": ["№", "Қайда", "Команда", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": True,
        "rows": [
            {"num": 1, "where": "К1", "code": "docker image build -t reg.school.kz:5010/shop/api:1.1.0 .", "expected": ["К1: ескі 4 тег (1.0.3, бір ID), жаңа :1.1.0 (жаңа ID); Тіркелгі: [1.0.3, 1.0, 1, latest]", "Образ жиналады (FROM/WORKDIR CACHED, COPY app.py қайта)"]},
            {"num": 2, "where": "К1", "code": "docker image tag ...:1.1.0 ...:1.1", "expected": ["К1: :1.1.0, :1.1 (жаңа бір ID) және ескі 1.0.3/1.0/1/latest", "Шығыс жоқ"]},
            {"num": 3, "where": "К1", "code": "docker image tag ...:1.1.0 ...:1", "expected": ["К1: :1.1.0, :1.1, :1 (жаңа бір ID) және :1.0.3, :1.0, :latest (ескі ID)", "Шығыс жоқ (:1 тегі жаңа образға көшті)"]},
            {"num": 4, "where": "К1", "code": "docker image push --all-tags reg.school.kz:5010/shop/api", "expected": ["Тіркелгі: 1.1.0, 1.1, 1 -> жаңа образ (1.1.0); 1.0.3, 1.0, latest -> ескі образ (1.0.3)!", "Жаңа app.py қабаты «жіберілді», базалық қабаттар «бұрыннан бар»"]},
            {"num": 5, "where": "К2", "code": "docker container run ...:1", "expected": ["К2: :1 (ескі ID); Контейнер: 2f6a: Exited (0)", "Кэштегі образ іске қосылады -> «api 1.0.3»"]},
            {"num": 6, "where": "К2", "code": "docker image pull ...:1", "expected": ["К2: :1 (жаңа ID, 1.1.0); ескі 1.0.3 кэште тегсіз/ескі болып қалады", "Тек жаңа app.py қабаты жүктеледі (базалықтар бар)"]},
            {"num": 7, "where": "К2", "code": "docker container run ...:1", "expected": ["К2: :1 (1.1.0); Контейнерлер: 2f6a, 6d08: Exited (0)", "«api 1.1.0»"]},
            {"num": 8, "where": "К2", "code": "docker container run ...:latest", "expected": ["К2: :1 (1.1.0), :latest (1.0.3); Контейнерлер: 2f6a, 6d08, a93c: Exited (0)", "К2-де latest жоқ болғандықтан тіркелгіден latest (1.0.3!) тартылады -> «api 1.0.3»"]},
        ],
        "summary": "4-жолда К1-де :latest қайта тағайындалмағандықтан, тіркелгіде latest әлі ескі 1.0.3 нұсқасында қалды!"
    },
    {
        "id": "D05-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Тіркелгі бос (жою қосулы). Жергілікті: A (:2.9.1 -> sha256:51c0…), B (:3.0.4, :3.0, :3, :latest -> sha256:7d1e…)."},
        ],
        "table_headers": ["№", "Команда немесе сұрау", "Командадан кейінгі күй", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "docker image push --all-tags reg.school.kz:5010/shop/ui", "expected": ["Жергілікті: өзгеріссіз; Тіркелгі: shop/ui [2.9.1 (A), 3.0.4, 3.0, 3, latest (B)]", "A және B образдарының қабаттары жіберіледі"]},
            {"num": 2, "code": "GET R/v2/shop/ui/tags/list", "expected": ["өзгеріссіз", "JSON: {\"name\": \"shop/ui\", \"tags\": [\"2.9.1\", \"3.0.4\", \"3.0\", \"3\", \"latest\"]}"]},
            {"num": 3, "code": "HEAD R/v2/shop/ui/manifests/3", "expected": ["өзгеріссіз", "200 OK; Docker-Content-Digest: sha256:7d1e…"]},
            {"num": 4, "code": "DELETE R/v2/shop/ui/manifests/sha256:7d1e…", "expected": ["Жергілікті: өзгеріссіз; Тіркелгі: shop/ui [2.9.1] (B-нің барлық 4 тегі жойылды!)", "202 Accepted (манифест жойылды)"]},
            {"num": 5, "code": "GET R/v2/shop/ui/tags/list", "expected": ["өзгеріссіз", "JSON: {\"name\": \"shop/ui\", \"tags\": [\"2.9.1\"]}"]},
            {"num": 6, "code": "docker image ls --filter reference=reg.school.kz:5010/shop/ui", "expected": ["өзгеріссіз", "Жергілікті барлық 5 сілтеме (2.9.1, 3.0.4, 3.0, 3, latest) көрсетіледі"]},
            {"num": 7, "code": "docker image pull reg.school.kz:5010/shop/ui:3.0", "expected": ["өзгеріссіз", "Қате: тіркелгіде :3.0 тегі табылмады (manifest unknown)"]},
            {"num": 8, "code": "docker image push reg.school.kz:5010/shop/ui:3", "expected": ["Тіркелгі: shop/ui [2.9.1, 3]", ":3 тегі тіркелгіге қайта жіберіледі"]},
        ],
        "summary": "Бір дайджестке (sha256:7d1e…) бірнеше тег (3.0.4, 3.0, 3, latest) байланғандықтан, дайджест бойынша DELETE жасау сол 4 тегтің БӘРІН тіркелгіден өшіреді!"
    },
    {
        "id": "D05-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "srv-reg серверінде: docker container run -d --name registry -p ?:5000 --restart always registry:2\ndev1 және test1 daemon.json файлы:\n  { \"insecure-registries\": [\"reg.school.kz:5000\"] }\ndev1-де команда: docker image push reg.school.kz:5010/shop/web:v1"},
        ],
        "requirement": "Әкімші: «Тіркелгі reg.school.kz:5010 мекенжайында жұмыс істейді, бәрі бапталған» дейді. Осыны тексеретін 4 сценарий.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: daemon.json ішінде рұқсат етілген тіркелгі порты 5000 («reg.school.kz:5000»), ал командалар 5010 («reg.school.kz:5010») портына жіберіліп жатыр! HTTP арқылы 5010 портына Docker HTTPS-пен кіруге тырысып ҚҰЛАЙДЫ!",
        "scenarios": [
            {"num": 1, "input": "srv-reg: -p 5010:5000; dev1-де daemon.json өзгертілмеген (онда :5000), push reg.school.kz:5010/shop/web:v1", "expected": "Push ҚАТЕМЕН аяқталады: HTTP арқылы тіркелгіге рұқсат жоқ (HTTPS сұрайды, http: server gave HTTP response to HTTPS client).", "checks": "daemon.json-дағы порт (5000) push портымен (5010) сәйкес келмегенде insecure-registries істемейтінін анықтайды."},
            {"num": 2, "input": "dev1 мен test1-де daemon.json-ға reg.school.kz:5010 жазып, Docker Engine қайта іске қосу; dev1 push, сосын test1 pull", "expected": "Push сәтті (қабаттар жүктеледі); test1 pull сәтті (образдар жүктеледі).", "checks": "Порт сәйкестендіріліп Engine қайта іске қосылғанда HTTP push/pull жұмыс істейтінін тексереді."},
            {"num": 3, "input": "dev1-де daemon.json-ды 5010-ға өзгерту, бірақ Docker Engine-ді қайта іске қоспау; push орындау", "expected": "Push ҚАТЕМЕН аяқталады (HTTPS қатесі) — Engine ескі баптаумен жұмыс істеп тұр.", "checks": "daemon.json өзгерісі күшіне енуі үшін Docker Engine-ді қайта іске қосу міндетті екенін тексереді."},
            {"num": 4, "input": "Сәтті push-тан кейін srv-reg-де registry контейнерін жойып (rm -f), томсыз қайта іске қосу; test1-де pull", "expected": "Pull ҚАТЕМЕН аяқталады (образ/тег табылмады) — томсыз контейнер жойылғанда /var/lib/registry өшті.", "checks": "Тіркелгі деректерін томсыз (volume) сақтаудың қауіптілігін тексереді."},
        ],
        "defense": "1) Әкімшінің тұжырымы қате: daemon.json ішінде 5010 орнына 5000 порты көрсетілген.\n2) Сондай-ақ registry:2 контейнеріне том қосылмаса, контейнер қайта жасалғанда барлық образдар жоғалады."
    },
    {
        "id": "D05-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "release.sh (1.3.0 шығарылымы)", "content": """R=reg.school.kz:5010/shop/api
docker image build -t $R:1.3.0 .
docker image tag $R:1.3.0 $R:1.2
docker image tag $R:1.3.0 $R:1
docker image tag $R:1.3.0 $R:latest
docker image push --all-tags $R"""},
        ],
        "requirement": "Басшы: «1.3.0 шығарылымы сәтті өтті: әр тұтынушы тег сызбасы уәде еткен нәрсені алады» дейді. 4 сценарий (компьютер А: таза, В: бұрын :1 тартқан).",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: release.sh ішінде «$R:1.2» (1.2.4-тен көшіргенде түзетілмей қалған!) жазылған, яғни $R:1.3 тегі МҮЛДЕ ҚҰРЫЛМАҒАН, ал 1.2 тегі 1.3.0-ге ауысып кеткен! Сонымен қатар В компьютерінде pull орындалмаса, ескі 1.2.4 іске қосылады.",
        "scenarios": [
            {"num": 1, "input": "А компьютері: pull ...:1.3, сосын run ...:1.3", "expected": "Pull ҚАТЕМЕН аяқталады (тег 1.3 тіркелгіде табылмады — release.sh қатесі!).", "checks": "release.sh скриптінде 1.3 тегі жасалмағанын анықтайды."},
            {"num": 2, "input": "А компьютері: pull ...:1.2, сосын run ...:1.2", "expected": "«shop-api 1.3.0» басып шығарады (1.2 тармағының соңғы 1.2.4 нұсқасының орнына 1.3.0 келіп тұр — ҚАТЕ!).", "checks": "1.2 тегі қате 1.3.0-ге бағытталғанын дәлелдейді."},
            {"num": 3, "input": "В компьютері (бұрын :1 тартқан): pull-сыз бірден run --rm ...:1", "expected": "«shop-api 1.2.4» басып шығарады (Docker жергілікті кэштегі ескі :1 тегін қолданады).", "checks": "Тіркелгіде :1 жаңарса да, pull орындамаса тұтынушы ескі нұсқада қалатынын тексереді."},
            {"num": 4, "input": "В компьютері: алдымен pull ...:1 (немесе А-да :latest), сосын run --rm ...:1", "expected": "Жаңа қабат жүктеледі; «shop-api 1.3.0» басып шығарады.", "checks": "pull орындаған соң ғана :1 (және :latest) тегтерінің жаңа 1.3.0 нұсқасын беретінін тексереді."},
        ],
        "defense": "1) release.sh-та «$R:1.2» орнына «$R:1.3» жазылуы керек еді.\n2) Бұл тег сызбасын бұзды: 1.3 мүлде жоқ, ал 1.2 қателесіп 1.3.0-ді көрсетіп тұр."
    },
    {
        "id": "D05-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Docker",
        "chapter": 5,
        "chapter_title": "5-тарау: Sharing images with Docker Hub and other registries",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "report/Dockerfile", "content": """FROM reg.school.kz:5010/golden/python-sdk:3.12 AS builder
WORKDIR /src
COPY app.py .
RUN python -m py_compile app.py && echo "$GOLDEN" > built-with.txt

FROM reg.school.kz:5010/golden/python
WORKDIR /app
COPY --from=builder /src/app.py /src/built-with.txt ./
CMD ["python", "app.py"]"""},
            {"type": "text", "content": "r2 жаңартуы тек :3.12 тегтерін push етті (:latest r1 күйінде қалды!). Компьютерлер: ci1 (таза), dev1 (жергілікті r1 кэші бар)."},
        ],
        "requirement": "Басшы: «r2 шығарылғаннан кейін report-тың кез келген жаңа жинауы қауіпсіздік түзетуін алады» дейді. 4 сценарий.",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) Қорытынды кезеңде «FROM .../golden/python» (тегсіз -> :latest!) жазылған, ал r2 жаңартуы :latest тегін жаңартпады! Сондықтан тіпті таза ci1-де де «build: r2, run: r1» шығады! 2) dev1-де кэш бар болғандықтан pull жасамаса екеуі де r1 қалады!",
        "scenarios": [
            {"num": 1, "input": "ci1 (таза кэш): Dockerfile өзгеріссіз build & run", "expected": "«build: r2» және «run: r1»! (ҚАТЕ: қорытынды образ r1 болып қалды!).", "checks": "FROM-да тег жазылмаса :latest тартылатынын, ал r2 push-ы :latest-ті жаңартпағанын анықтайды."},
            {"num": 2, "input": "dev1 (r1 кэші бар): pull-сыз build & run", "expected": "«build: r1» және «run: r1» (Docker жергілікті :3.12 және :latest кэшін қолданады, build кэші де r1-мен өтеді).", "checks": "Жергілікті кэші бар машинада Docker тіркелгіден жаңа нұсқаны өзі тексермейтінін тексереді."},
            {"num": 3, "input": "ci1 (немесе dev1 pull-мен): Dockerfile-да екінші FROM-ды «:3.12» етіп өзгерту, ал dev1-де алдымен екі :3.12 образын pull ету", "expected": "«build: r2» және «run: r2»! (Түзету сәтті алынды).", "checks": "Нақты :3.12 тегін көрсету және pull (немесе --pull) орындау r2-ні беретінін дәлелдейді."},
            {"num": 4, "input": "dev1: алдымен python-sdk:3.12 pull етіп, бірақ Dockerfile-ды өзгертпей build & run", "expected": "«build: r2», бірақ «run: r1» (sdk жаңарғанымен, runtime :latest әлі r1).", "checks": "Екі кезеңнің (sdk және runtime) тегтері бөлек екенін көрсетеді."},
        ],
        "defense": "1) Басшы тұжырымы екі себеппен бұзылады: біріншіден, r2 :latest-ті жаңартпады, ал Dockerfile :latest-ті қолданады; екіншіден, dev1-де жергілікті кэш pull-сыз жаңармайды.\n2) Шешім: FROM-да нақты тегті (:3.12) жазу және CI/dev-те --pull қолдану."
    },
]

