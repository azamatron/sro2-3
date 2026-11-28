"""Docker 9–10 тараулар (Monitoring with Prometheus/Grafana, Multiple environments) — 18 сұрақ."""

QUESTIONS = [
    # ==================== 9-ТАРАУ ====================
    {
        "id": "D09-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "python", "label": "app.py (/buy және /metrics)", "content": """tickets_sold = Counter("tickets_sold_total", "Tickets sold")
buy_requests = Counter("buy_requests_total", "Requests to /buy", ["code"])
buy_in_flight = Gauge("buy_in_flight", "Requests to /buy in progress")
# /metrics шығысы:
# tickets_sold_total 9.0
# buy_requests_total{code="200"} 4.0
# buy_requests_total{code="400"} 2.0
# buy_in_flight 1.0"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "code белгісі buy_requests_total метрикасын екі бөлек қатарға бөледі. Осы сәтке дейін қолданба /buy-ге 6 сұрауды аяқтады, оның 2-еуі 400 кодымен қабылданбады; Prometheus-та аяқталған барлық сұраулардың санын sum(buy_requests_total) without(code) сұрауы береді.", "explanation": "Дұрыс. 4.0 + 2.0 = 6.0; without(code) code белгісін алып тастап екі қатарды қосады."},
            {"num": 2, "points": 5, "is_true": False, "text": "Билеттердің қайтарылуын есепке алу үшін tickets_sold.dec() шақыратын /refund маршрутын қосу жеткілікті; сонда tickets_sold_total қайтарылғандарын шегергендегі сатылған билеттер санын көрсетеді.", "explanation": "Дұрыс емес. Counter метрикасында dec() әдісі ЖОҚ (тек inc(n>=0) бар). Азаятын шамалар үшін Gauge қолдану керек."},
            {"num": 3, "points": 5, "is_true": False, "text": "Әр тарту кезінде Prometheus өзіндегі tickets_sold_total ескі мәнін жаңасымен ауыстырады, сондықтан Prometheus-та тек сатылған билеттердің ағымдағы санын көруге болады, ал бір күндегі сатылым графигін құру мүмкін емес.", "explanation": "Дұрыс емес. Prometheus әр тартудың мәнін уақыт белгісімен (time series) сақтайды, сондықтан уақыт бойынша график (rate/increase) салуға толық болады."},
            {"num": 4, "points": 5, "is_true": True, "text": "docker container restart tickets-web командасынан кейін (одан кейін /buy-ге жаңа сұраулар болған жоқ) http://localhost:8090/metrics мекенжайы 9.0 емес, tickets_sold_total 0.0 көрсетеді.", "explanation": "Дұрыс. prometheus_client метрикаларды процестің жедел жадында сақтайды; процесс қайта іске қосылғанда санауыштар 0.0-ден басталады."},
            {"num": 5, "points": 4, "is_true": True, "text": "buy_in_flight Counter емес, Gauge ретінде жарияланған, өйткені оның мәні әрі өсуі (сұраудың басында inc()), әрі кемуі (сұрау аяқталғанда finally блогында dec()) керек.", "explanation": "Дұрыс. Ағымдағы белсенді сұраулар саны өсіп-кемитіндіктен Gauge қолданылады."},
        ],
    },
    {
        "id": "D09-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "prometheus.yml және docker-compose.yml", "content": """# prometheus.yml:
global: { scrape_interval: 15s }
scrape_configs:
  - job_name: "tickets-web"
    static_configs: [{ targets: ["tickets-web:5000"] }]
  - job_name: "tickets-worker"
    dns_sd_configs: [{ names: ["tickets-worker"], type: A, port: 5000 }]
# Іске қосу: docker compose up -d --scale tickets-worker=3"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Іске қосылғаннан кейін бір минуттан соң Prometheus-тың Status → Target health бетінде 4 нысана (target) болады: tickets-web job-ында біреу және tickets-worker job-ында үшеу — әр tickets-worker контейнеріне біреуден.", "explanation": "Дұрыс. dns_sd_configs (type: A) tickets-worker қызметінің барлық 3 IP-мекенжайын тауып, 3 бөлек нысана жасайды."},
            {"num": 2, "points": 5, "is_true": False, "text": "Егер tickets-worker job-ында dns_sd_configs-ты targets: [\"tickets-worker:5000\"] бар static_configs-қа ауыстырып, Prometheus образын қайта жинап, оның контейнерін қайта жасаса, Prometheus бұрынғыдай үш tickets-worker контейнерінің бәрінен метрикаларды жинай береді.", "explanation": "Дұрыс емес. static_configs тек БІР нысана (tickets-worker:5000) жасайды және әр тартуда DNS қайтарған бір ғана контейнерден алады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Сатып алушы билет сатып алды. Сатып алудан 1 секунд өткенде Prometheus-тағы tickets_sold_total сұрауы ұлғайған мәнді көрсетеді, өйткені қолданба санауышты сатып алу сәтінде арттырды.", "explanation": "Дұрыс емес. Prometheus pull үлгісімен әр scrape_interval (15 с) сайын ғана тартады; қолданба Prometheus-қа ештеңе жібермейді, сондықтан 1 с-тан соң мән әлі ескі болуы мүмкін."},
            {"num": 4, "points": 5, "is_true": True, "text": "Prometheus-тағы payments_processed_total сұрауы instance белгісімен (контейнердің IP-мекенжайы мен порты) ерекшеленетін үш қатарды қайтарады, ал sum(payments_processed_total) without(instance) сұрауы — бір қатарды: үш контейнер бойынша қосындыны.", "explanation": "Дұрыс. Әр нысанада өзінің instance (<IP>:5000) белгісі бар, ал without(instance) соларды қосады."},
            {"num": 5, "points": 4, "is_true": False, "text": "tickets-web job-ы үшін targets ішінде жарияланған портты — tickets-web:8090 көрсету керек еді, әйтпесе Prometheus сайттың метрикаларын ала алмайды.", "explanation": "Дұрыс емес. Prometheus пен tickets-web бір Compose желісінде (tickets-net) тұр, сондықтан ішкі контейнер порты 5000 қолданылады (8090 — тек хостқа арналған)."},
        ],
    },
    {
        "id": "D09-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "dockerfile", "label": "Dockerfile (kz/tickets-grafana:v1) және datasource", "content": """FROM grafana/grafana:11.2.0
COPY datasource-prometheus.yaml ${GF_PATHS_PROVISIONING}/datasources/
COPY dashboard-provider.yaml ${GF_PATHS_PROVISIONING}/dashboards/
COPY tickets-dashboard.json /var/lib/grafana/dashboards/
# datasource-prometheus.yaml: access: proxy, url: http://prometheus:9090"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Студент /home/student/tickets-grafana каталогындағы tickets-dashboard.json файлына жаңа панель (panel) қосып, docker compose restart grafana командасын орындады. Grafana іске қосылғанда бақылау тақталарының файлдарын қайта оқиды, сондықтан жаңа панель «Tickets» бақылау тақтасында пайда болады.", "explanation": "Дұрыс емес. tickets-dashboard.json контейнерге байланбаған (bind mount жоқ) — ол жинау кезінде образға COPY арқылы көшірілген. Контейнерді restart жасау образды жаңартпайды (образды қайта build етіп, up -d орындау керек)."},
            {"num": 2, "points": 5, "is_true": True, "text": "Prometheus деректер көзі (data source) мен «Tickets» бақылау тақтасы контейнер іске қосылғаннан кейін бірден Grafana-да бар — оларды веб-интерфейсте қолмен баптаудың қажеті жоқ.", "explanation": "Дұрыс. Provisioning файлдары образға салынғандықтан, Grafana оларды іске қосылғанда автоматты түрде жүктейді."},
            {"num": 3, "points": 5, "is_true": False, "text": "datasource-prometheus.yaml файлында url: http://localhost:9090 көрсетуге болар еді: Prometheus-тың 9090 порты хостта жарияланған және браузерде Prometheus осы мекенжай бойынша ашылады.", "explanation": "Дұрыс емес. access: proxy кезінде сұрауды браузер емес, Grafana сервері өз контейнерінің ішінен жібереді; Grafana контейнерінде localhost — Grafana-ның өзі, Prometheus емес."},
            {"num": 4, "points": 5, "is_true": True, "text": "engine_daemon_container_states_containers, process_resident_memory_bytes және tickets_sold_total метрикалары бақылау мүмкіндігінің (observability) үш түрлі деңгейіне жатады: инфрақұрылым, орындау ортасы (runtime), қолданба.", "explanation": "Дұрыс. Docker Engine -> инфрақұрылым; Python процесі -> runtime; tickets_sold_total -> қолданба."},
            {"num": 5, "points": 4, "is_true": True, "text": "FROM жолында latest емес, нақты 11.2.0 тегі көрсетілген, сонда kz/tickets-grafana:v1 образын әр қайта жинаған сайын оның негізінде Grafana-ның бір нұсқасы болады.", "explanation": "Дұрыс. Нақты нұсқа тегі қайталанатын (reproducible) жинауды қамтамасыз етеді."},
        ],
    },
    {
        "id": "D09-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "concert-tickets-1 (left=4 бастапқы, /buy: left--, SOLD++, /refund: left++; 409 when left==0). Prometheus: scrape_interval=10s (t=0, 10, 20, 30...), job=\"concert\", instance=\"tickets:5000\"."},
        ],
        "table_headers": ["№", "Оқиға және бақылау", "Метрика мәні (/metrics)", "Prometheus не көрсетеді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "t = 3: /buy екі рет; t = 5: QUERY", "expected": ["tickets_sold_total 2; tickets_left 2", "tickets_sold_total{instance=\"tickets:5000\", job=\"concert\"} 0; tickets_left{...} 4 (t=0 тартуынан)"]},
            {"num": 2, "code": "t = 12: QUERY", "expected": ["өзгеріссіз: tickets_sold_total 2; tickets_left 2", "tickets_sold_total 2; tickets_left 2 (t=10 тартуынан)"]},
            {"num": 3, "code": "t = 14: /buy үш рет; t = 16: QUERY", "expected": ["tickets_sold_total 4; tickets_left 0 (3-ші /buy -> 409 sold out)", "өзгеріссіз: tickets_sold_total 2; tickets_left 2 (t=10 тартуынан)"]},
            {"num": 4, "code": "t = 17: /refund бір рет; t = 22: QUERY", "expected": ["tickets_sold_total 4; tickets_left 1", "tickets_sold_total 4; tickets_left 1 (t=20 тартуынан)"]},
            {"num": 5, "code": "t = 23: kill concert-tickets-1; t = 24: QUERY", "expected": ["Қолданба жұмыс істемейді", "tickets_sold_total 4; tickets_left 1 (t=20 тартуынан, келесі тарту t=30-да)"]},
            {"num": 6, "code": "t = 25: start concert-tickets-1; t = 27: /buy бір рет; t = 28: QUERY", "expected": ["tickets_sold_total 1; tickets_left 3 (restart -> 0/4-тен басталды)", "tickets_sold_total 4; tickets_left 1 (әлі t=20 тартуынан)"]},
            {"num": 7, "code": "t = 32: QUERY; Status -> Target health", "expected": ["өзгеріссіз: tickets_sold_total 1; tickets_left 3", "tickets_sold_total 1; tickets_left 3 (t=30 тартуынан); Target health: tickets:5000 UP"]},
            {"num": 8, "code": "t = 35: Graph қойындысы (t=0, 10, 20, 30 мәндері)", "expected": ["өзгеріссіз: tickets_sold_total 1; tickets_left 3", "tickets_sold_total: 0, 2, 4, 1; tickets_left: 4, 2, 1, 3"]},
        ],
        "summary": "6-жолда контейнер қайта іске қосылғанда метрикалар нөлденеді (SOLD=0->1, LEFT=4->3), ал 5-жолда kill мен start екі тарту (t=20 мен t=30) арасында болғандықтан Prometheus нысананың өшкенін байқамай қалады."
    },
    {
        "id": "D09-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "checkout=3 (c1, c2, c3). Prometheus: dns_sd_configs (refresh 5s, scrape 10s). ALL=checkout_orders_total, SUM=sum(checkout_orders_total) without(hostname, instance)."},
        ],
        "table_headers": ["№", "Оқиға және бақылау", "Метрика мәні (c1, c2, c3)", "Prometheus не көрсетеді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "t = 2: Status -> Target health", "expected": ["c1: 0, c2: 0, c3: 0", "3 нысана: <IP1>:5000 UP, <IP2>:5000 UP, <IP3>:5000 UP (t=0 тартуынан)"]},
            {"num": 2, "code": "t = 4: 6 тапсырыс (c1:3, c2:2, c3:1); t = 6: ALL", "expected": ["c1: 3, c2: 2, c3: 1", "3 қатар (t=0): c1: 0, c2: 0, c3: 0"]},
            {"num": 3, "code": "t = 12: ALL", "expected": ["өзгеріссіз (c1: 3, c2: 2, c3: 1)", "3 қатар (t=10): c1: 3, c2: 2, c3: 1"]},
            {"num": 4, "code": "t = 13: 4 тапсырыс (c2); t = 15: SUM", "expected": ["c1: 3, c2: 6, c3: 1", "{job=\"checkout\"} 6 (t=10 тартуынан: 3+2+1)"]},
            {"num": 5, "code": "t = 22: SUM және {hostname=\"c2\"}", "expected": ["өзгеріссіз (c1: 3, c2: 6, c3: 1)", "SUM: {job=\"checkout\"} 10; c2: 6 (t=20 тартуынан)"]},
            {"num": 6, "code": "t = 24: kill shop-checkout-3; t = 26: SUM", "expected": ["c1: 3, c2: 6; c3: жұмыс істемейді", "SUM: {job=\"checkout\"} 10 (әлі t=20 тартуынан)"]},
            {"num": 7, "code": "t = 45: ALL және SUM", "expected": ["c1: 3, c2: 6; c3: жұмыс істемейді", "ALL (t=40): 2 қатар (c1: 3, c2: 6; c3 жоғалды); SUM: 9"]},
            {"num": 8, "code": "t = 47: start c3; t = 50: 2 тапсырыс (c3); t = 75: ALL және SUM", "expected": ["c1: 3, c2: 6, c3: 2", "ALL (t=70): 3 қатар (c1: 3, c2: 6, c3: 2); SUM: 11"]},
        ],
        "summary": "7-жолда c3 тоқтаған соң dns_sd оны нысаналардан алып тастайды да (не тарту сәтсіз болады), c3 қатары жоғалып SUM 9 болады. 8-жолда c3 қайта қосылып 2 тапсырысты санап, SUM 11 болады."
    },
    {
        "id": "D09-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Payments тақтасы: A=HTTP 200, B=HTTP 500, C=Өңделуде (in_flight), D=Барлық жауап. scrape=10s (t=0, 10, 20, 30, 40...)."},
        ],
        "table_headers": ["№", "Оқиға және бақылау", "Метрика мәні (/metrics)", "Prometheus / Grafana не көрсетеді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "t = 3: /pay үш рет; t = 5: DASH", "expected": ["http_requests_total{code=\"200\"} 3; http_in_flight 0", "DASH (t=0): A: No data, B: No data, C: 0, D: No data"]},
            {"num": 2, "code": "t = 12: Prometheus-та http_requests_total", "expected": ["өзгеріссіз: 200->3; in_flight->0", "1 қатар (t=10): http_requests_total{code=\"200\", ...} 3"]},
            {"num": 3, "code": "t = 14: қатар екі /pay?wait=20 (t=34 аяқт.); t = 16: DASH", "expected": ["200->3; in_flight->2", "DASH (t=10): A: 3, B: No data, C: 0, D: 3"]},
            {"num": 4, "code": "t = 17: /pay?card=bad екі рет; t = 22: DASH", "expected": ["200->3; 500->2; in_flight->2", "DASH (t=20): A: 3, B: 2, C: 2, D: 5"]},
            {"num": 5, "code": "t = 25: /pay?wait=2&card=bad (t=27 аяқт.); t = 28: DASH", "expected": ["200->3; 500->3; in_flight->2", "DASH (t=20): A: 3, B: 2, C: 2, D: 5"]},
            {"num": 6, "code": "t = 32: Prometheus-та http_requests_total және http_in_flight", "expected": ["өзгеріссіз: 200->3; 500->3; in_flight->2", "t=30: 200->3, 500->3; in_flight->2"]},
            {"num": 7, "code": "t = 34: екі wait=20 аяқталды; t = 36: DASH", "expected": ["200->5; 500->3; in_flight->0", "DASH (t=30): A: 3, B: 3, C: 2, D: 6"]},
            {"num": 8, "code": "t = 42: DASH", "expected": ["өзгеріссіз: 200->5; 500->3; in_flight->0", "DASH (t=40): A: 5, B: 3, C: 0, D: 8"]},
        ],
        "summary": "1-жолда t=0 сәтінде labels(...) әлі шақырылмағандықтан http_requests_total қатарлары болмайды (Grafana-да No data). 5-жолда wait=2 сұрауы t=25..27 арасында өтіп, t=20 мен t=30 тартулары арасында in_flight=3 уақытша көрінгенімен, Prometheus оны ұстамайды."
    },
    {
        "id": "D09-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "prometheus.yml (boxoffice)", "content": """scrape_configs:
  - job_name: "shop"
    static_configs: [{ targets: ["shop:8000"] }]
  - job_name: "tickets"
    static_configs: [{ targets: ["tickets:5000"] }]"""},
        ],
        "requirement": "Әзірлеуші: «docker compose up -d --scale tickets=3 кейін Status->Targets-те 3 tickets нысанасы болады, және sum(tickets_sold_total) == shop_orders_total болады».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: tickets тапсырмасында dns_sd_configs орнына «static_configs» жазылған! Масштабтағанда (tickets=3) Prometheus бәрібір ТЕК БІР нысана (tickets:5000) жасайды және әр тартуда 3 контейнердің біреуінен ғана оқиды! Сондықтан sum(tickets_sold_total) shop_orders_total-дан АЗ болады!",
        "scenarios": [
            {"num": 1, "input": "up -d --scale tickets=3, 15 с күту, 6 рет GET localhost:8090/buy, тағы 15 с күту", "expected": "Status->Targets: tickets-те тек 1 нысана (tickets:5000 UP) — 3 емес!; tickets_sold_total: 1 қатар (шамамен 2 мән); shop_orders_total: 6! (2 != 6 — ҚАТЕ!).", "checks": "static_configs масштабталған контейнерлердің бәрін тартпайтынын және сатылым саны жоғалатынын анықтайды."},
            {"num": 2, "input": "prometheus.yml-да tickets үшін dns_sd_configs (names: [tickets], type: A, port: 5000) жазып, образды қайта жинау -> up -d --scale tickets=3 -> 6 рет /buy -> 15 с күту", "expected": "Status->Targets: tickets-те 3 нысана (<IP1..3>:5000 UP); tickets_sold_total: 3 қатар (~2-ден); sum(tickets_sold_total) without(hostname,instance) == 6 == shop_orders_total!", "checks": "dns_sd_configs арқылы барлық 3 контейнерден толық метрика жиналатынын дәлелдейді."},
            {"num": 3, "input": "Масштабтаусыз up -d (tickets=1), 3 рет /buy, 15 с күту", "expected": "1 tickets нысанасы UP; tickets_sold_total == 3 == shop_orders_total.", "checks": "1 дана кезінде static_configs пен dns_sd арасындағы айырмашылық байқалмайтынын көрсетеді."},
            {"num": 4, "input": "Түзетілген (dns_sd) жүйеде 1 tickets контейнерін stop ету, 40 с күту", "expected": "Targets-те tickets нысаналары 2-ге азаяды (немесе тоқтағаны DOWN); қалған 2 контейнер арқылы /buy сәтті өтеді.", "checks": "dns_sd_configs (refresh_interval) контейнер өшкенде тізімді жаңартатынын тексереді."},
        ],
        "defense": "1) static_configs DNS жауабынан бір IP ғана алады; масштабталатын қызметтер үшін type: A бар dns_sd_configs міндетті.\n2) Сондықтан 3 контейнерде жүрген 6 тапсырыстың Prometheus-қа шамамен 2-еуі ғана көрінді."
    },
    {
        "id": "D09-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "prometheus/prometheus.yml және compose.yaml (todo)", "content": """# prometheus.yml:
scrape_configs:
  - job_name: "todo"
    static_configs: [{ targets: ["localhost:5000"] }]
# compose.yaml: prometheus ./prometheus:/etc/prometheus байланған; grafana образ ішінде COPY."""},
        ],
        "requirement": "Әзірлеуші: «up -d дайын мониторингті көтереді; баптауды не тақтаны өзгерту үшін файлды түзетіп, docker compose up -d орындау жеткілікті».",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) prometheus.yml-да «localhost:5000» жазылған — Prometheus контейнерінің ішінде localhost өзіне (9090) сілтейді, todo-web:5000 болуы керек! Сондықтан нысана DOWN, Grafana-да No data! 2) Баптау файлы өзгергенде «docker compose up -d» ештеңені қайта жасамайды (restart/rebuild керек)!",
        "scenarios": [
            {"num": 1, "input": "Бастапқы файлдармен up -d -> 2 рет /add -> 20 с күту -> Prometheus (9091) және Grafana (3001) ашу", "expected": "todo-web /metrics: todo_tasks_created_total 2.0; бірақ Prometheus Targets: todo (localhost:5000) DOWN! Todo тақтасы: No data (ҚАТЕ!).", "checks": "Контейнер ішінде localhost басқа контейнерді емес, өзін көрсететінін анықтайды."},
            {"num": 2, "input": "prometheus/prometheus.yml-да todo-web:5000 етіп түзетіп, тек docker compose up -d орындау (restart-сыз), 20 с күту", "expected": "Compose «Running» деп ештеңе істемейді; Prometheus ескі баптаумен (localhost:5000 DOWN) қала береді — ҚАТЕ!", "checks": "Монтаждалған файл өзгергенде up -d контейнерді қайта жасамайтынын және Prometheus баптауды тек стартапта оқитынын дәлелдейді."},
            {"num": 3, "input": "docker compose restart prometheus орындап, 20 с күту", "expected": "Prometheus Targets: todo-web:5000 UP! Grafana Todo тақтасы: Tasks created = 2, HTTP requests = 2, In progress = 0.", "checks": "Монтаждалған prometheus.yml restart-тан кейін күшіне енетінін тексереді."},
            {"num": 4, "input": "grafana/dashboard.json-ды өзгертіп docker compose up -d (немесе restart grafana) орындау", "expected": "Тақта өзгермейді, себебі dashboard.json образға COPY арқылы салынған! Тек docker image build -t todo-grafana:1 grafana && docker compose up -d арқылы жаңарады.", "checks": "Образ ішіндегі provisioning файлдарын қайта жинаусыз жаңарту мүмкін еместігін тексереді."},
        ],
        "defense": "1) Prometheus-та «localhost:5000» орнына қызмет атауы «todo-web:5000» болуы керек.\n2) Монтаждалған файл үшін restart, ал образға көшірілген файл үшін build + up -d қажет."
    },
    {
        "id": "D09-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 9,
        "chapter_title": "9-тарау: Adding observability with containerized monitoring",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "python", "label": "app.py (concert-tickets:1)", "content": """tickets_sold = Counter("tickets_sold_total", "Tickets sold")
seats_free = Gauge("seats_free", "Free seats")
sessions = Counter("active_sessions_total", "Users choosing seats now")
@app.get("/leave")
def leave():
    sessions.inc(-1)
    return "bye" """},
        ],
        "requirement": "Әзірлеуші: «Choosing seats now дәл қазір қанша пайдаланушы орын таңдап отырғанын көрсетеді; тақтадағы мәндер әр сұраудан кейін бірден өзгереді».",
        "bug_note": "ЕКІ ЖАСЫРЫН ҚАТЕ: 1) sessions Counter ретінде жарияланған, ал /leave ішінде sessions.inc(-1) шақырылады! Counter-де теріс өсім ValueError (HTTP 500) береді! (Gauge болуы тиіс еді). 2) Grafana мәндері сұраудан кейін «бірден» емес, Prometheus scrape_interval (10 с) өткен соң ғана жаңарады!",
        "scenarios": [
            {"num": 1, "input": "up -d -> /enter 2 рет -> /leave 1 рет", "expected": "/enter -> «welcome» (active_sessions_total = 2.0); /leave -> HTTP 500 Internal Server Error! (ValueError: Counter азая алмайды — ҚАТЕ!).", "checks": "Counter.inc(-1) қате беретінін және Choosing seats now кемімейтінін анықтайды."},
            {"num": 2, "input": "up -d -> /buy 2 рет, 2 секундтан кейін (t=2 с) Grafana тақтасын ашу; сосын 12 секундтан кейін ашу", "expected": "t=2 с: Tickets sold = 0 (немесе No data), Free seats = 5 (бірден өзгермейді — ҚАТЕ!); t=12 с (тартудан соң): Tickets sold = 2, Free seats = 3.", "checks": "Grafana мәндері сұраудан соң бірден емес, scrape_interval (10 с) кейін жаңаратынын дәлелдейді."},
            {"num": 3, "input": "/buy 6 рет қатарынан жіберу (SEATS=5)", "expected": "1..5-ші: «ticket 1..5»; 6-шы: 409 «sold out»; 10 с-тан кейін Grafana: Tickets sold = 5, Free seats = 0.", "checks": "Орын таусылғанда (sold >= 5) 409 қайтарылып, метрикалар бұзылмайтынын тексереді."},
            {"num": 4, "input": "app.py-да sessions-ты Gauge-ге ауыстырып (dec()), образды қайта жинау -> up -d -> /enter 3 рет, /leave 1 рет -> 12 с күту", "expected": "/enter -> 200, /leave -> 200 «bye»; тақтада Choosing seats now = 2.", "checks": "Gauge қолданылғанда /leave дұрыс жұмыс істеп, белсенді сессиялар азаятынын растайды."},
        ],
        "defense": "1) Өсіп-кемитін метрика (белсенді сессиялар) Counter емес, Gauge болуы шарт.\n2) Pull моделінде тақтадағы деректер scrape_interval (10 с) кідірісімен жаңарады."
    },

    # ==================== 10-ТАРАУ ====================
    {
        "id": "D10-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "bash", "label": "Команда", "content": """docker compose -f ./journal/docker-compose.yml -f ./journal/docker-compose-local.yml -f ./journal/docker-compose-prod.yml config"""},
            {"type": "text", "content": "docker-compose.yml: image 1.0, ports 8500, Storage=file, LogLevel=Information, networks app-net.\ndocker-compose-local.yml: image 1.0-dev, LogLevel=Debug.\ndocker-compose-prod.yml: image 1.2."},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "journal/docker-compose-local.yml override-файлында journal-web блогы services: бөлімінің ішінде жазылған — тек сондай ғана Compose override-файлын негізгі файлдағы сервис анықтамасымен сәйкестендіреді (services → сервис атауы → қасиет атауы) жолы бойынша.", "explanation": "Дұрыс. Override файлының иерархиясы негізгі файлдың құрылымымен (services -> journal-web) сәйкес болуы шарт."},
            {"num": 2, "points": 5, "is_true": False, "text": "Үш файл біріктірілгеннен кейін journal-web сервисінің соңғы образы d10k/q1-journal-web:1.0-dev болады, өйткені docker-compose-local.yml файлы -f тізімінде docker-compose-prod.yml файлынан бұрын көрсетілген.", "explanation": "Дұрыс емес. -f тізімінде оң жақта тұрған (соңғы) файл сол жақтағыларды жабады! Сондықтан соңғы образ docker-compose-prod.yml-ден алынған d10k/q1-journal-web:1.2 болады."},
            {"num": 3, "points": 5, "is_true": False, "text": "config командасы journal-web сервисін іске қосады, хостта 8500 портын жариялайды және app-net желісін жасайды — яғни қолданбаны «қуақ» іске қосуы (dry run).", "explanation": "Дұрыс емес. «docker compose config» тек біріктірілген YAML конфигурациясын тексеріп экранға шығарады; ол ешқандай контейнер немесе желі құрмайды."},
            {"num": 4, "points": 5, "is_true": False, "text": "Соңғы конфигурациядағы Journal__LogLevel айнымалысы Information мәнінде қалады, өйткені override-файлдар негізгі файлды тек толықтырады, бірақ environment бөлімінде әлдеқаштан белгіленген мәндерді қайта белгілей алмайды.", "explanation": "Дұрыс емес. Override-файлдар аттас environment кілттерінің мәнін қайта анықтайды (override), сондықтан Journal__LogLevel=Debug болады."},
            {"num": 5, "points": 4, "is_true": True, "text": "Override-файлде аталмаған қасиеттерді Compose негізгі файлдан алады: соңғы конфигурацияда journal-web сервисінде ports: - 8500 жолы, Journal__Storage=file айнымалысы және app-net желісі сақталады.", "explanation": "Дұрыс. Өзгертілмеген қасиеттер негізгі файлдан мұраға алынады."},
        ],
    },
    {
        "id": "D10-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "ini", "label": "tasks/.env", "content": """TASKS_WEB_PORT=8521
TASKS_DB_PORT=8543
COMPOSE_PATH_SEPARATOR=:
COMPOSE_FILE=docker-compose.yml:docker-compose-test.yml
COMPOSE_PROJECT_NAME=tasks-ch10"""},
            {"type": "text", "content": "tasks/ каталогынан: docker compose up -d (-f және -p кілттері жоқ)."},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": ".env файлы контейнер үшін ғана мәндерді белгілейді; оның ішіндегі COMPOSE_FILE және COMPOSE_PROJECT_NAME айнымалыларын Compose -f және -p кілттері берілмейін іске қосылғанда елемейді.", "explanation": "Дұрыс емес. Compose .env ішіндегі COMPOSE_FILE және COMPOSE_PROJECT_NAME айнымалыларын өзі оқып, -f пен -p орнына қолданады."},
            {"num": 2, "points": 5, "is_true": False, "text": "Compose ағымдағы каталогтағы .env файлын автоматты түрде оқиды және файл атауы тұрақты: .env файлын басқаша атауға және айнымалылар файлын басқа атаумен қосуға болмайды.", "explanation": "Дұрыс емес. Әдепкі атауы .env болғанымен, «docker compose --env-file my.env» жалаушасы арқылы басқа файлды да көрсетуге болады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Егер бірдей айнымалы environment ішінде де, env_file ішінде де белгіленген болса, контейнерге env_file мәні түседі, өйткені айнымалылар файлы кейін жүктеледі.", "explanation": "Дұрыс емес. Compose-та «environment» бөлімі «env_file»-дан БАСЫМ (жоғары приоритетті) болады."},
            {"num": 4, "points": 5, "is_true": True, "text": "tasks-db-connection секреті веб-қолданба контейнеріне /app/config/secrets.json жолы бойынша файл ретінде түседі: source мәнінде жоғарғы деңгейдегі secrets бөліміндегі секрет атауы көрсетілген, ал target файл контейнер ішінде пайда болатын жолды белгілейді.", "explanation": "Дұрыс. source — құпия атауы, target — контейнер ішіндегі мақсатты жол."},
            {"num": 5, "points": 4, "is_true": True, "text": ".env файлындағы TASKS_WEB_PORT=8521 мәні ports: - \"${TASKS_WEB_PORT}:8080\" жолына қойылады, сондықтан веб-қолданба хостта 8521 портында жарияланады.", "explanation": "Дұрыс. Айнымалыны қою (interpolation) арқылы 8521:8080 орнатылады."},
        ],
    },
    {
        "id": "D10-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "yaml", "label": "gallery/docker-compose-prod.yml", "content": """x-logging: &logging
  logging:
    options: { max-size: '50m', max-file: '5' }
x-labels: &labels
  app-name: photo-gallery
services:
  photos:
    ports: [8610:8080]
    <<: *logging
    labels:
      <<: *labels
      public: web"""},
            {"type": "text", "content": "GALLERY_METRICS_URL хостта берілмеген. Команда: docker compose -f docker-compose.yml -f docker-compose-prod.yml config"},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Кеңейтуді (extension field) x-logging негізгі docker-compose.yml файлында жариялап, содан кейін docker-compose-prod.yml override-файлында <<: *logging арқылы қолдануға болады: Compose файлдарды біріктіріп, жақындау мәнін қояды.", "explanation": "Дұрыс емес. YAML якорьлері (&) мен сілтемелері (*) тек БІР файлдың ішінде ғана жұмыс істейді — Compose файлдарды біріктірмес бұрын YAML парсері әр файлды бөлек оқиды."},
            {"num": 2, "points": 5, "is_true": True, "text": "Біріктіруден кейін photos сервисінде max-size: '50m' және max-file: '5' опциялары бар logging блогы және екі метка — app-name: photo-gallery және public: web пайда болады.", "explanation": "Дұрыс. Екі кеңейту де сол файл ішінде сәтті біріктіріледі."},
            {"num": 3, "points": 5, "is_true": False, "text": "<<: *logging жолын сервистің logging блогының ішінде жазу керек: x-logging кеңейтуында тек журналирование параметрлері бар, ал оның өзі logging бөлімі жоқ.", "explanation": "Дұрыс емес. x-logging ішінде «logging:» кілті БАР, сондықтан <<: *logging тікелей photos сервисінің ішінде жазылады."},
            {"num": 4, "points": 5, "is_true": False, "text": "GALLERY_METRICS_URL айнымалысы белгіленбеген туралы ескерту config командасының орындалуын үзді және соңғы конфигурация басылмайды.", "explanation": "Дұрыс емес. Compose тек ескерту (warning) шығарып, айнымалының орнына бос жол (\"\") қояды да, config нәтижесін сәтті басып шығарады."},
            {"num": 5, "points": 4, "is_true": True, "text": "Кеңейтулер compose-файлының бастапқы деңгейінде, services және networks бөлімдерінен тыс жарияланады және келісу бойынша x- префиксін алатын атау алады.", "explanation": "Дұрыс. x- префиксі Compose-та ресми extension fields белгісі."},
        ],
    },
    {
        "id": "D10-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Команда: docker compose -f ./docker-compose.yml -f ./docker-compose-dev.yml -p d10f-q1 up -d"},
        ],
        "table_headers": ["№", "Конфигурация параметрі", "Біріктіруден кейінгі нақты мәні", "Мән қайдан алынды"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "rng-api және rng-web қызметтерінің образдары", "expected": ["d10f/q1-rng-api:1.0 және d10f/q1-rng-web:1.0", "docker-compose.yml (ядродан, override-та жоқ)"]},
            {"num": 2, "code": "rng-api қызметінің жарияланған порты", "expected": ["8471 → 8080", "docker-compose-dev.yml"]},
            {"num": 3, "code": "rng-web қызметінің жарияланған порты", "expected": ["8472 → 8080", "docker-compose-dev.yml"]},
            {"num": 4, "code": "rng-api қызметінің health check күйі", "expected": ["өшірілген (disabled: true)", "docker-compose-dev.yml (ядродағы healthcheck-ті жабады)"]},
            {"num": 5, "code": "rng-web қызметінің кіру нүктесі (entrypoint)", "expected": ["python app.py ([\"python\", \"app.py\"])", "docker-compose-dev.yml (ядрода жоқ)"]},
            {"num": 6, "code": "Екі қызмет те қосылатын желінің аты", "expected": ["rng-dev", "docker-compose-dev.yml (networks.app-net.name)"]},
            {"num": 7, "code": "Қорытынды конфигурациядағы қызметтер саны", "expected": ["2 қызмет: rng-api және rng-web", "docker-compose.yml (override соларды толықтырады)"]},
            {"num": 8, "code": "rng-web-тің rng-api-ге жүгінетін DNS-аты", "expected": ["rng-api (http://rng-api:8080/rng)", "docker-compose.yml (RngApi__Url айнымалысы)"]},
        ],
        "summary": "docker-compose-dev.yml ядродағы healthcheck-ті өшіреді (disable: true), порттарды жариялайды және желі атын rng-dev етеді."
    },
    {
        "id": "D10-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "d10f-q2-app каталогында: docker compose up -d (-f/-p жоқ). .env: TODO_WEB_PORT=8477, TODO_DB_PORT=8478, COMPOSE_FILE=docker-compose.yml:docker-compose-test.yml, COMPOSE_PROJECT_NAME=d10f-q2."},
        ],
        "table_headers": ["№", "Конфигурация параметрі", "Біріктіруден кейінгі нақты мәні", "Мән қайдан алынды"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Біріктірілген compose-файлдар", "expected": ["docker-compose.yml және docker-compose-test.yml біріктірілді (docker-compose-dev.yml біріктірілмеді)", ".env файлындағы COMPOSE_FILE және COMPOSE_PATH_SEPARATOR"]},
            {"num": 2, "code": "Compose жобасының (project) аты", "expected": ["d10f-q2 (каталог аты d10f-q2-app емес!)", ".env файлындағы COMPOSE_PROJECT_NAME"]},
            {"num": 3, "code": "todo-web және todo-db жарияланған порттары", "expected": ["todo-web: 8477 → 8080; todo-db: 8478 → 5432", "docker-compose-test.yml + .env (TODO_WEB_PORT, TODO_DB_PORT)"]},
            {"num": 4, "code": "todo-web ішіндегі Database:Provider мәні", "expected": ["Postgres", "docker-compose-test.yml"]},
            {"num": 5, "code": "env_file және контейнерге түсетін айнымалылар", "expected": ["./config/logging.quiet.env: Default=Information, System=Warning, Microsoft=Warning", "docker-compose-test.yml -> config/logging.quiet.env"]},
            {"num": 6, "code": "Секрет (source, target, дисктегі файл)", "expected": ["source: todo-db-connection; target: /app/config/db.json; файл: ./config/db-connection.json", "source/target — docker-compose.yml; file — docker-compose-test.yml"]},
            {"num": 7, "code": "Жоба желісінің аты", "expected": ["d10f-q2-test", "docker-compose-test.yml (networks.app-net.name)"]},
            {"num": 8, "code": "Қорытынды конфигурациядағы қызметтер құрамы", "expected": ["2 қызмет: todo-web және todo-db", "todo-web — ядро+test; todo-db — docker-compose-test.yml"]},
        ],
        "summary": ".env файлы COMPOSE_FILE мен COMPOSE_PROJECT_NAME арқылы қай файлдар қосылатынын және жоба атауын басқарады, сондықтан docker-compose-dev.yml мүлде қосылмайды."
    },
    {
        "id": "D10-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Команда: docker compose -f ./docker-compose.yml -f ./docker-compose-test.yml -p d10f-q3 up -d"},
        ],
        "table_headers": ["№", "Конфигурация параметрі", "Біріктіруден кейінгі нақты мәні", "Мән қайдан алынды"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "wx-api және wx-web образдары", "expected": ["d10f/q3-wx-api:1.0 және d10f/q3-wx-web:1.0", "docker-compose.yml (ядродан)"]},
            {"num": 2, "code": "wx-web жарияланған порты", "expected": ["8480 → 8080", "docker-compose-test.yml"]},
            {"num": 3, "code": "wx-api жарияланған порты", "expected": ["Жарияланбаған (жоқ)", "Екі файлда да wx-api үшін ports көрсетілмеген"]},
            {"num": 4, "code": "wx-api health check параметрлері", "expected": ["test: python /app/healthcheck.py; interval: 25s; timeout: 12s; retries: 5; start_period: 20s", "docker-compose-test.yml (ядродағы 30s/10s/3 мәндерін жабады)"]},
            {"num": 5, "code": "wx-web health check", "expected": ["test: python /app/healthcheck.py; interval: 25s; timeout: 12s; retries: 5; start_period: 15s", "docker-compose-test.yml (ядрода жоқ)"]},
            {"num": 6, "code": "wx-web қайта іске қосу (restart) саясаты", "expected": ["on-failure", "docker-compose-test.yml (ядрода жоқ)"]},
            {"num": 7, "code": "Желінің аты", "expected": ["d10f-q3-test", "docker-compose-test.yml (networks.app-net.name)"]},
            {"num": 8, "code": "wx-web-тің wx-api-ге жүгінетін DNS-аты", "expected": ["wx-api (http://wx-api:8080/forecast)", "docker-compose.yml (WxApi__Url)"]},
        ],
        "summary": "Override файлы wx-api тексеру параметрлерін қайта анықтайды және wx-web-ке порт, healthcheck, restart: on-failure қосады."
    },
    {
        "id": "D10-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "notes-app/ каталогында: docker-compose.yml (ядро: notes-api 1.0, notes-web 1.0), docker-compose-v2.yml (notes-web: 1.1), docker-compose-dev.yml, docker-compose-test.yml (8473, notes-test), docker-compose-uat.yml (8474, 8475, notes-web: 1.2, notes-uat)."},
        ],
        "requirement": "4 тексеру сценарийі, кемінде біреуі жасырын қатені ұстауы керек (-f реті, down кезінде -p ұмыту, сервис атауының сәйкессіздігі).",
        "bug_note": "Қате түрлері: 1) -f файлдар ретін ауыстыру (-f v2 -f base -> 1.0 қалады); 2) down командасында -p жоба атауын ұмыту -> орта өшпейді; 3) override-та сервис атын қате жазу -> 3-ші сервис пайда болады.",
        "scenarios": [
            {"num": 1, "input": "test және uat орталарын қатар -p notes-test және -p notes-uat арқылы up -d жасау", "expected": "4 контейнер Up (notes-test-notes-web-1: 8473->8080; notes-uat-notes-api-1: 8474->8080, notes-uat-notes-web-1: 8475->8080, образ 1.2); екі желі (notes-test, notes-uat); екеуінде де db=Sqlite.", "checks": "Бөлек -p жоба атаулары мен порттар арқылы бір хостта екі ортаның қақтығыссыз қатар жұмыс істейтінін тексереді."},
            {"num": 2, "input": "Файлдар реті шатыстырылған: docker compose -f docker-compose-v2.yml -f docker-compose.yml config", "expected": "notes-web образы 1.1 емес, 1.0 болып қалады! (оң жақтағы ядро файлы v2-ні жауып тастады — ҚАТЕ!).", "checks": "-f жалаушасындағы файлдар тәртібі бұзылғанда override әсері жоғалатынын ұстайды."},
            {"num": 3, "input": "test ортасы -p notes-test-пен қосулы, ал тоқтатуда -p ұмытылған: docker compose -f yml -f test.yml down", "expected": "Compose «notes-app» жобасын іздейді, ештеңе таппайды; notes-test-notes-api-1, notes-test-notes-web-1 және notes-test желісі ЖҰМЫС ІСТЕП ҚАЛА БЕРЕДІ (ҚАТЕ!).", "checks": "up кезінде берілген -p атауы down кезінде де міндетті екенін тексереді."},
            {"num": 4, "input": "docker-compose-v2.yml ішінде notes-web орнына notes_web деп қате жазып config (немесе up) орындау", "expected": "Қорытынды конфигурацияда 2 емес, 3 сервис пайда болады (notes-api, notes-web:1.0, notes_web:1.1); image жоқ болса немесе жаңа сервис ретінде бөлек іске қосылады.", "checks": "Override-тағы сервис аты ядродағы сервис атымен дәл сәйкес болуы шарт екенін ұстайды."},
        ],
        "defense": "1) Override-файлдар солдан оңға қарай біріктіріледі (оң жақтағы басым).\n2) -p жоба атауы барлық командаларда (up, ps, down) бірдей көрсетілуі тиіс, әйтпесе әдепкі каталог аты қолданылады."
    },
    {
        "id": "D10-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "calendar/.env: CALENDAR_WEB_PORT=8482, CALENDAR_DB_PORT=5433, CALENDAR_DB_HOST=calendar-db, COMPOSE_PATH_SEPARATOR=:, COMPOSE_FILE=docker-compose.yml:docker-compose-test.yml, COMPOSE_PROJECT_NAME=calendar-svc.\nКоманда: cd ./calendar && docker compose up -d"},
        ],
        "requirement": "4 тексеру сценарийі, кемінде біреуі жасырын қатені ұстауы керек (COMPOSE_PATH_SEPARATOR=';', бос ${...}, env_file vs environment).",
        "bug_note": "Қате түрлері: 1) COMPOSE_PATH_SEPARATOR=; (COMPOSE_FILE ішінде : тұрғанда) -> файл табылмау қатесі; 2) CALENDAR_DB_HOST жойылса -> бос жол мен ДҚ қосылу қатесі; 3) environment env_file-дан басым.",
        "scenarios": [
            {"num": 1, "input": "Бастапқы файлдар: cd ./calendar && docker compose up -d", "expected": "calendar-svc-calendar-web-1 (8482->8080), calendar-svc-calendar-db-1 (5433->5432) Up; журналда: port=8080, db=Postgres, log=Information, dbhost=calendar-db.", "checks": ".env файлы COMPOSE_FILE, жоба атын және айнымалыларды сәтті орнататынын тексереді."},
            {"num": 2, "input": ".env ішінде COMPOSE_PATH_SEPARATOR=; деп өзгерту (COMPOSE_FILE=docker-compose.yml:docker-compose-test.yml қалсын)", "expected": "docker compose up -d ҚАТЕМЕН аяқталады: «docker-compose.yml:docker-compose-test.yml» файлы табылмады (Compose бөлгіш ретінде ; іздеді!).", "checks": "COMPOSE_PATH_SEPARATOR COMPOSE_FILE-дағы бөлгішке сәйкес болмаса, команда құлайтынын ұстайды."},
            {"num": 3, "input": ".env ішінен CALENDAR_DB_HOST жолын өшіру, docker compose up -d", "expected": "Compose ескерту береді (CALENDAR_DB_HOST орнатылмаған, бос жол қойылды); қолданба журналында dbhost=... орнына ДҚ-ға қосылу қатесі шығады.", "checks": "Әдепкі мәні жоқ ${VAR} бос жолға айналып, қолданба ДҚ-ға қосыла алмай қалатынын тексереді."},
            {"num": 4, "input": "docker-compose-test.yml-да calendar-web environment бөліміне Calendar__LogLevel=Error қосу (env_file logging.env-де Information тұр)", "expected": "Қолданба журналында log=Error шығады (environment бөлімі env_file-дан басым!).", "checks": "environment мен env_file қақтығысында environment жеңетінін тексереді."},
        ],
        "defense": "1) Linux-те COMPOSE_PATH_SEPARATOR=: болуы тиіс (Windows-та ; қолданылатындықтан шатасу жиі кездеседі).\n2) ${VAR:-default} болмаса, жоқ айнымалы үнсіз бос жол береді де, runtime қатеге әкеледі."
    },
    {
        "id": "D10-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Docker",
        "chapter": 10,
        "chapter_title": "10-тарау: Running multiple environments with Docker Compose",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "text", "content": "gallery/: docker-compose.yml (target=/app/config/secrets.json), docker-compose-dev.yml (8491, empty.json), docker-compose-prod.yml (8492, photo-db, x-logging/x-labels, connection.json)."},
        ],
        "requirement": "4 тексеру сценарийі, кемінде біреуі жасырын қатені ұстауы керек (жоқ секрет файлы, сәйкес емес target, ядродағы anchor, ортақ желі).",
        "bug_note": "Қате түрлері: 1) секрет файлы жоқ болса up құлайды; 2) target=/app/secrets.json болса -> secret=not found; 3) x-logging ядрода, *logging override-та -> YAML парсинг қатесі; 4) dev/prod бір желі атын алса.",
        "scenarios": [
            {"num": 1, "input": "prod ортасын іске қосу: -f yml -f prod.yml -p photo-prod up -d", "expected": "photo-prod-photo-web-1 (8492->8080) және photo-prod-photo-db-1 Up, photo-prod желісі мен photo-db-data томы құрылады; журналда secret=/app/config/secrets.json.", "checks": "prod ортасының YAML кеңейтулерімен, дерекқормен және connection.json секретімен сәтті іске қосылуын тексереді."},
            {"num": 2, "input": "docker-compose.yml-да target: /app/secrets.json деп өзгертіп (config ішінсіз) dev-ті up -d жасау", "expected": "Контейнер іске қосылады, бірақ қолданба журналында «secret=not found» шығады (қолданба /app/config/secrets.json жолын күтеді).", "checks": "secret target жолы қолданба ішіндегі нақты оқитын жолмен сәйкес болмаса, құпия табылмайтынын ұстайды."},
            {"num": 3, "input": "gallery/config/empty.json файлын өшіріп, dev ортасын up -d жасау", "expected": "Қате: секрет файлы (./config/empty.json) дискіде табылмады — контейнер құрылмайды.", "checks": "Секреттің бастапқы файлы болмағанда Compose іске қосуды тоқтататынын тексереді."},
            {"num": 4, "input": "x-logging: &logging блогын docker-compose.yml-ға көшіріп, prod.yml-да <<: *logging қалдыру -> config орындау", "expected": "YAML синтаксис/парсинг қатесі (белгісіз якорь/alias *logging) — конфигурация жиналмайды.", "checks": "YAML кеңейту якорьлері әртүрлі файлдар арасында жұмыс істемейтінін дәлелдейді."},
        ],
        "defense": "1) Секреттің file: жолы хостта нақты бар болуы, ал target: жолы қолданба оқитын жолға дәл келуі шарт.\n2) YAML якорьлері (& / *) тек сол файл ішінде ғана жарамды."
    },
]

