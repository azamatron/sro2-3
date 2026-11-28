"""Java 3–5 тараулар (Know Your Variables, How Objects Behave, Extra-Strength Methods) — 27 сұрақ."""

QUESTIONS = [
    # ==================== 3-ТАРАУ ====================
    {
        "id": "J03-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Kassa.java", "content": """class Kassa {
  public static void main(String[] args) {
    int bilet = 1500;          // 1-жол
    short zal = 300;           // 2-жол
    byte qatar = 12;           // 3-жол
    long tabys = bilet;        // 4-жол
    zal = bilet;               // 5-жол
    int oryn = qatar;          // 6-жол
    byte vip = 127;            // 7-жол
    boolean bosOryn = zal;     // 8-жол
    double baga = bilet;       // 9-жол
    float zhenildik = 0.15;    // 10-жол
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": False,
                "text": "5-жол (zal = bilet;) компиляцияланады, себебі bilet мәні 1500, ал бұл сан short ауқымына (−32768…32767) сыяды.",
                "explanation": "Дұрыс емес. Компилятор айнымалының нақты мәнін емес, типін тексереді. int (32 бит) типін short (16 бит) типіне (short) түрлендірусіз меншіктеу компиляция қатесін береді."
            },
            {
                "num": 2, "points": 5, "is_true": False,
                "text": "7-жол (byte vip = 127;) компиляцияланбайды, себебі 127 саны byte ауқымына сыймайды.",
                "explanation": "Дұрыс емес. byte типінің ауқымы −128-ден +127-ге дейін (қоса), сондықтан 127 сыяды және код компиляцияланады."
            },
            {
                "num": 3, "points": 5, "is_true": True,
                "text": "8-жол (boolean bosOryn = zal;) компиляцияланбайды, себебі сан мәнін boolean айнымалысына меншіктеуге болмайды.",
                "explanation": "Дұрыс. Java-да boolean типі тек true/false қабылдайды; сандық типтермен үйлесімді емес."
            },
            {
                "num": 4, "points": 5, "is_true": False,
                "text": "10-жол (float zhenildik = 0.15;) компиляцияланады, себебі 0.15 саны float ауқымына сыяды.",
                "explanation": "Дұрыс емес. Java-да 0.15 сияқты бөлшек литералдар әдепкі бойынша double (64 бит) типінде болады. Оны float-қа беру үшін 0.15f деп жазу керек, әйтпесе compile error."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "4-жол (long tabys = bilet;) компиляцияланады, себебі int мәні long айнымалысына әрқашан сыяды.",
                "explanation": "Дұрыс. Кіші бүтін типтен үлкен бүтін типке (int → long) автоматты түрлендіру (widening) рұқсат етілген."
            },
        ],
    },
    {
        "id": "J03-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Tulpar.java", "content": """class Tulpar {
  String laqap;
  public static void main(String[] args) {
    Tulpar t1 = new Tulpar();
    t1.kisne();
    t1.laqap = "Ақбоз";
    Tulpar[] uyir = new Tulpar[4];
    uyir[0] = new Tulpar();
    uyir[1] = t1;
    uyir[2] = new Tulpar();
    uyir[0].laqap = "Құлагер";
    uyir[1].laqap = "Тайбурыл";
    System.out.println(t1.laqap);
    System.out.println(uyir.length);
  }
  void kisne() {
    System.out.println(laqap + " кісінейді!");
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": True,
                "text": "t1.kisne(); алғашқы шақыруы экранға «null кісінейді!» деп шығарады.",
                "explanation": "Дұрыс. Жаңа Tulpar объектісінде laqap өрісінің әдепкі мәні null, сондықтан null + \" кісінейді!\" болып басылады."
            },
            {
                "num": 2, "points": 5, "is_true": False,
                "text": "«uyir[1] = t1;» жолы t1 объектісінің (object) көшірмесін жасайды, сондықтан «uyir[1].laqap = \"Тайбурыл\";» жолы t1.laqap мәнін өзгертпейді.",
                "explanation": "Дұрыс емес. uyir[1] = t1; объектіні көшірмейді, сілтемені (reference) көшіреді — екеуі де бір объектіні көрсетеді. Сондықтан t1.laqap мәні «Тайбурыл» болып өзгереді."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "new Tulpar[4] өрнегі үйіндіде (heap) 4 Tulpar объектісін жасайды.",
                "explanation": "Дұрыс емес. new Tulpar[4] үйіндіде 4 сілтемелік ұяшықтан тұратын (бастапқыда бәрі null) 1 массив объектісін ғана жасайды, Tulpar объектілерін жасамайды."
            },
            {
                "num": 4, "points": 5, "is_true": True,
                "text": "main() соңына «uyir[3].kisne();» жолын қоссақ, код компиляцияланады, бірақ орындалу кезінде (runtime) NullPointerException қатесі шығады.",
                "explanation": "Дұрыс. uyir[3] ұяшығына ешбір объект меншіктелмеген (null), оған әдіс шақыру NullPointerException тудырады."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "Соңғы жол экранға 4 санын шығарады.",
                "explanation": "Дұрыс. uyir массивінің ұзындығы (length) 4, ішінде null ұяшық болса да length өзгермейді."
            },
        ],
    },
    {
        "id": "J03-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "AlbumTest", "content": """class Album {
  String atauy;
  int jyl;
}
class AlbumTest {
  public static void main(String[] args) {
    Album[] tizim = new Album[3];
    int x = 0;
    while (x < 2) {
      tizim[x] = new Album();
      tizim[x].jyl = 2020 + x;
      x = x + 1;
    }
    tizim[0].atauy = "Дала";
    tizim[1].atauy = "Түн";
    x = 0;
    while (x < 3) {
      System.out.println(tizim[x].atauy + " " + tizim[x].jyl);
      x = x + 1;
    }
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": False,
                "text": "Код компиляцияланбайды (compile error), себебі tizim[2] элементіне объект меншіктелмеген.",
                "explanation": "Дұрыс емес. Массив элементінің null болып қалуы компиляция қатесі емес — код сәтті компиляцияланады, ал қате орындалу кезінде (runtime) шығады."
            },
            {
                "num": 2, "points": 5, "is_true": True,
                "text": "Бағдарлама алдымен «Дала 2020» және «Түн 2021» жолдарын шығарады, содан кейін x = 2 болғанда NullPointerException қатесімен тоқтайды.",
                "explanation": "Дұрыс. 0 және 1 индекстерде объектілер бар, ал tizim[2] == null болғандықтан tizim[2].atauy NullPointerException береді."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "Бірінші while циклі аяқталғанда үйіндіде (heap) тек 2 объект бар — екі Album объектісі.",
                "explanation": "Дұрыс емес. Үйіндіде 3 объект бар: 1 Album[] массив объектісі және 2 Album объектісі."
            },
            {
                "num": 4, "points": 5, "is_true": True,
                "text": "Бірінші циклдің шартын «x < 3» деп өзгертсек, бағдарлама қатесіз аяқталады, ал үшінші шығыс жолы «null 2022» болады.",
                "explanation": "Дұрыс. tizim[2] үшін де Album объектісі құрылып, jyl = 2022 орнатылады, ал atauy әдепкі null күйінде қалады."
            },
            {
                "num": 5, "points": 4, "is_true": False,
                "text": "tizim[1].jyl мәні 2020-ға тең.",
                "explanation": "Дұрыс емес. x = 1 болғанда tizim[1].jyl = 2020 + 1 = 2021 болады."
            },
        ],
    },
    {
        "id": "J03-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Kitap.java", "content": """class Kitap {
  int bet;
  public static void main(String[] args) {
    Kitap a = new Kitap();
    a.bet = 120;
    Kitap b = new Kitap();
    Kitap c = a;
    c.bet = 300;
    a = b;
    b.bet = c.bet + 5;
    c = b;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Kitap a = new Kitap();", "expected": ["main(): a→1", "1 Kitap объекті (bet=0)"]},
            {"num": 2, "code": "a.bet = 120;", "expected": ["main(): a→1", "1 Kitap объекті (bet=120)"]},
            {"num": 3, "code": "Kitap b = new Kitap();", "expected": ["main(): a→1, b→2", "1 Kitap объекті (bet=120); 2 Kitap объекті (bet=0)"]},
            {"num": 4, "code": "Kitap c = a;", "expected": ["main(): a→1, b→2, c→1", "1 Kitap объекті (bet=120); 2 Kitap объекті (bet=0)"]},
            {"num": 5, "code": "c.bet = 300;", "expected": ["main(): a→1, b→2, c→1", "1 Kitap объекті (bet=300); 2 Kitap объекті (bet=0)"]},
            {"num": 6, "code": "a = b;", "expected": ["main(): a→2, b→2, c→1", "1 Kitap объекті (bet=300); 2 Kitap объекті (bet=0)"]},
            {"num": 7, "code": "b.bet = c.bet + 5;", "expected": ["main(): a→2, b→2, c→1", "1 Kitap объекті (bet=300); 2 Kitap объекті (bet=305)"]},
            {"num": 8, "code": "c = b;", "expected": ["main(): a→2, b→2, c→2", "1 Kitap объекті (bet=300) — GC кандидаты; 2 Kitap объекті (bet=305)"]},
        ],
        "summary": "6-жолда a ауысқанымен c әлі 1-объектіге сілтеп тұрды. Тек 8-жолда c = b орындалғаннан кейін ғана 1-объектіге ешбір сілтеме қалмай, ол GC кандидаты болады."
    },
    {
        "id": "J03-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Цикл аяқталғандағы бастапқы күй:\n• Стек: main(): q→1, i=3\n• Үйінді: 1 Oiynshy[] массив объекті: [0]→2, [1]→3, [2]→4, [3]=null; 2 Oiynshy (nomer=1); 3 Oiynshy (nomer=2); 4 Oiynshy (nomer=3)"},
            {"type": "code", "lang": "java", "label": "Oiynshy.java", "content": """    q[3] = q[2];
    q[2] = null;
    q[0] = q[3];
    Oiynshy k = q[1];
    q[1] = q[0];
    q[3] = null;
    k.nomer = q[0].nomer + 10;
    k = q[2];"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "q[3] = q[2];", "expected": ["main(): q→1, i=3", "1 Oiynshy[]: [0]→2, [1]→3, [2]→4, [3]→4; 2 (nomer=1); 3 (nomer=2); 4 (nomer=3)"]},
            {"num": 2, "code": "q[2] = null;", "expected": ["main(): q→1, i=3", "1 Oiynshy[]: [0]→2, [1]→3, [2]=null, [3]→4; 2 (nomer=1); 3 (nomer=2); 4 (nomer=3)"]},
            {"num": 3, "code": "q[0] = q[3];", "expected": ["main(): q→1, i=3", "1 Oiynshy[]: [0]→4, [1]→3, [2]=null, [3]→4; 2 (nomer=1) — GC кандидаты; 3 (nomer=2); 4 (nomer=3)"]},
            {"num": 4, "code": "Oiynshy k = q[1];", "expected": ["main(): q→1, i=3, k→3", "1 Oiynshy[]: [0]→4, [1]→3, [2]=null, [3]→4; 2 (nomer=1) — GC; 3 (nomer=2); 4 (nomer=3)"]},
            {"num": 5, "code": "q[1] = q[0];", "expected": ["main(): q→1, i=3, k→3", "1 Oiynshy[]: [0]→4, [1]→4, [2]=null, [3]→4; 2 (nomer=1) — GC; 3 (nomer=2); 4 (nomer=3)"]},
            {"num": 6, "code": "q[3] = null;", "expected": ["main(): q→1, i=3, k→3", "1 Oiynshy[]: [0]→4, [1]→4, [2]=null, [3]=null; 2 (nomer=1) — GC; 3 (nomer=2); 4 (nomer=3)"]},
            {"num": 7, "code": "k.nomer = q[0].nomer + 10;", "expected": ["main(): q→1, i=3, k→3", "1 Oiynshy[]: [0]→4, [1]→4, [2]=null, [3]=null; 2 (nomer=1) — GC; 3 (nomer=13); 4 (nomer=3)"]},
            {"num": 8, "code": "k = q[2];", "expected": ["main(): q→1, i=3, k=null", "1 Oiynshy[]: [0]→4, [1]→4, [2]=null, [3]=null; 2 (nomer=1) — GC; 3 (nomer=13) — GC; 4 (nomer=3)"]},
        ],
        "summary": "2-жолда 4-объект q[3] арқылы сақталады. 3-жолда 2-объект GC болады. 5-жолда 3-объектіге k сілтеп тұр, ал 8-жолда k=null болғанда 3-объект те GC кандидаты болады."
    },
    {
        "id": "J03-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Mysyq.java", "content": """class Mysyq {
  int salmaq;
  public static void main(String[] args) {
    Mysyq[] uy;
    uy = new Mysyq[3];
    uy[0] = new Mysyq();
    uy[0].salmaq = 4;
    Mysyq m = new Mysyq();
    uy[2] = m;
    m = uy[0];
    uy = new Mysyq[2];
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Mysyq[] uy;", "expected": ["main(): uy (мән берілмеген)", "—"]},
            {"num": 2, "code": "uy = new Mysyq[3];", "expected": ["main(): uy→1", "1 Mysyq[] массив объекті: [0]=null, [1]=null, [2]=null"]},
            {"num": 3, "code": "uy[0] = new Mysyq();", "expected": ["main(): uy→1", "1 Mysyq[]: [0]→2, [1]=null, [2]=null; 2 Mysyq (salmaq=0)"]},
            {"num": 4, "code": "uy[0].salmaq = 4;", "expected": ["main(): uy→1", "1 Mysyq[]: [0]→2, [1]=null, [2]=null; 2 Mysyq (salmaq=4)"]},
            {"num": 5, "code": "Mysyq m = new Mysyq();", "expected": ["main(): uy→1, m→3", "1 Mysyq[]: [0]→2, [1]=null, [2]=null; 2 Mysyq (salmaq=4); 3 Mysyq (salmaq=0)"]},
            {"num": 6, "code": "uy[2] = m;", "expected": ["main(): uy→1, m→3", "1 Mysyq[]: [0]→2, [1]=null, [2]→3; 2 Mysyq (salmaq=4); 3 Mysyq (salmaq=0)"]},
            {"num": 7, "code": "m = uy[0];", "expected": ["main(): uy→1, m→2", "1 Mysyq[]: [0]→2, [1]=null, [2]→3; 2 Mysyq (salmaq=4); 3 Mysyq (salmaq=0)"]},
            {"num": 8, "code": "uy = new Mysyq[2];", "expected": ["main(): uy→4, m→2", "1 Mysyq[] — GC; 2 Mysyq (salmaq=4); 3 Mysyq (salmaq=0) — GC; 4 Mysyq[]: [0]=null, [1]=null"]},
        ],
        "summary": "7-жолда 3-объект uy[2] арқылы әлі қолжетімді, бірақ 8-жолда 1 Mysyq[] массивіне сілтеме жоғалғанда, 1-массив те, оның ішіндегі 3-объект те GC кандидатына айналады (ал 2-объект m арқылы тірі қалады)."
    },
    {
        "id": "J03-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Batyr.java", "content": """class Batyr {
  String esim;
  public static void main(String[] args) {
    int n = ?;
    Batyr[] top = new Batyr[n];
    int z = 0;
    while (z < n) {
      z = z + 1;
      top[z] = new Batyr();
      top[z].esim = "сарбаз";
      if (z == 1) { top[z].esim = "Қабанбай"; }
      if (z == 2) { top[z].esim = "Бөгенбай"; }
      System.out.println(z + ": " + top[z].esim);
    }
  }
}"""},
        ],
        "requirement": "Бағдарлама top массивінің барлық n элементін толтырып, әр элемент үшін «индекс: есім» жолын шығаруы керек. 1-индексті элементтің есімі — Қабанбай, 2-индекстісі — Бөгенбай, қалғандарының (0-индексті қоса) есімі — сарбаз. Бағдарлама қатесіз аяқталуы тиіс. n — теріс емес бүтін сан.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «z = z + 1;» цикл басында тұр! Сондықтан 0-индекс (top[0]) атталып кетеді, ал соңғы айналымда z == n болып, top[n] кез келген n >= 1 үшін ArrayIndexOutOfBoundsException қатесімен құлайды! Тек n = 0 ғана қатесіз өтеді.",
        "scenarios": [
            {"num": 1, "input": "n = 0", "expected": "(ештеңе шықпайды, қатесіз аяқталады)", "checks": "Шекара (бос массив): цикл орындалмайтын жалғыз қатесіз жағдай."},
            {"num": 2, "input": "n = 1", "expected": "Талап: «0: сарбаз».\nНақты: z=1 болып top[1] сұралады -> ArrayIndexOutOfBoundsException (ҚАТЕ!).", "checks": "Минималды оң өлшемде-ақ z=z+1 цикл басында тұрған қатені ұстайды."},
            {"num": 3, "input": "n = 2", "expected": "Талап: 0: сарбаз, 1: Қабанбай.\nНақты: «1: Қабанбай» шығып, келесі қадамда z=2 -> ArrayIndexOutOfBoundsException (ҚАТЕ!).", "checks": "1-индекс пен 0-индекстің өткізіліп кетуін және индекс шегінен шығуын тексереді."},
            {"num": 4, "input": "n = 4", "expected": "Талап: 0: сарбаз, 1: Қабанбай, 2: Бөгенбай, 3: сарбаз.\nНақты: 1..3 шығып, z=4 кезінде ArrayIndexOutOfBoundsException (ҚАТЕ!).", "checks": "Барлық тармақтарды (Қабанбай, Бөгенбай, сарбаз) және соңғы элементтегі апатты тексереді."},
        ],
        "defense": "1) «z = z + 1;» жолы циклдің басында емес, соңында тұруы керек.\n2) Соның салдарынан n >= 1 барлық жағдайда 0-индекс бос қалып, top[n] индексі шектен шығып кетеді."
    },
    {
        "id": "J03-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Ushburysh.java", "content": """class Ushburysh {
  double audan;
  int biiktik;
  int negiz;
  public static void main(String[] args) {
    int[] b = {?};
    int[] t = {?};
    Ushburysh[] tizim = new Ushburysh[b.length];
    int x = 0;
    while (x < b.length) {
      tizim[x] = new Ushburysh();
      tizim[x].biiktik = b[x];
      tizim[x].negiz = t[x];
      tizim[x].audanEsepte();
      System.out.println("үшбұрыш " + x + ", аудан = " + tizim[x].audan);
      x = x + 1;
    }
  }
  void audanEsepte() {
    audan = (biiktik * negiz) / 2;
  }
}"""},
        ],
        "requirement": "Бағдарлама әр үшбұрыштың ауданын (биіктік × табан ÷ 2) дәл есептеп, «үшбұрыш индекс, аудан = мән» деп шығаруы керек. b мен t массивтерінің ұзындығы бірдей, мәндері — теріс емес бүтін сандар. Массивтер бос болуы мүмкін.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «(biiktik * negiz) / 2» — бүтін санды бөлу (integer division)! Көбейтінді тақ сан болса (мысалы 3 × 5 = 15), 15 / 2 = 7 береді, сонда audan 7.5 емес, 7.0 болып қалады! (Шешімі: 2.0-ге бөлу).",
        "scenarios": [
            {"num": 1, "input": "b = {}, t = {}", "expected": "(ештеңе шықпайды, қатесіз аяқталады)", "checks": "Шекара: бос массивтер кезінде цикл 0 рет орындалуын тексереді."},
            {"num": 2, "input": "b = {4}, t = {6}", "expected": "үшбұрыш 0, аудан = 12.0", "checks": "Көбейтіндісі жұп сан болатын бір элементті қалыпты жағдайды тексереді."},
            {"num": 3, "input": "b = {3, 0}, t = {5, 7}", "expected": "Талап: «үшбұрыш 0, аудан = 7.5», «үшбұрыш 1, аудан = 0.0».\nНақты: 0-үшбұрыш үшін 7.0 шығады (ҚАТЕ!).", "checks": "Тақ көбейтінді кезінде бүтін бөлу кесірінен .5 жоғалатынын және нөлдік шекараны тексереді."},
            {"num": 4, "input": "b = {1, 2, 5}, t = {1, 4, 3}", "expected": "Талап: 0.5, 4.0, 7.5.\nНақты: 0.0, 4.0, 7.0 (1-ші және 3-ші үшбұрышта ҚАТЕ!).", "checks": "Бірнеше элементпен жұп және тақ нәтижелердің аралас өңделуін тексереді."},
        ],
        "defense": "1) biiktik, negiz және 2 бәрі int болғандықтан, Java бүтін санды бөлу жасайды да бөлшек бөлігін тастап кетеді, сосын барып double-ға айналдырады.\n2) Түзету: «/ 2.0» немесе «(double) (biiktik * negiz) / 2»."
    },
    {
        "id": "J03-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 3,
        "chapter_title": "3-тарау: Know Your Variables",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Saiahat.java", "content": """class Saiahat {
  public static void main(String[] args) {
    int[] index = {?};
    String[] qalalar = new String[4];
    qalalar[0] = "Алматы"; qalalar[1] = "Астана";
    qalalar[2] = "Шымкент"; qalalar[3] = "Түркістан";
    int y = 0;
    int ref;
    while (y < 4) {
      ref = index[y];
      System.out.print("қала = ");
      System.out.println(qalalar[ref]);
      y = y + 1;
    }
  }
}"""},
        ],
        "requirement": "index массивіндегі әр сан — qalalar массивіндегі индекс. Бағдарлама index ішіндегі барлық сандар бойынша қалаларды ретімен «қала = …» деп шығаруы керек. index ұзындығы кез келген болуы мүмкін (0-ді қоса), мәндері 0…3 аралығында.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «while (y < 4)» шарты index.length орнына 4 санына байланған! index ұзындығы 4-тен аз болса — ArrayIndexOutOfBoundsException; 4-тен көп болса — соңғы қалалар шықпай қалады!",
        "scenarios": [
            {"num": 1, "input": "index = {3, 0, 2, 1}", "expected": "қала = Түркістан\nқала = Алматы\nқала = Шымкент\nқала = Астана", "checks": "Ұзындығы дәл 4 болғандағы қалыпты жағдайды (0..3 шекара индекстерімен) тексереді."},
            {"num": 2, "input": "index = {}", "expected": "Талап: ештеңе шықпауы тиіс.\nНақты: y=0 кезінде index[0] сұралып ArrayIndexOutOfBoundsException (ҚАТЕ!).", "checks": "Бос массив (ұзындық 0): циклдің 4-ке байлануынан болатын апатты тексереді."},
            {"num": 3, "input": "index = {1, 2}", "expected": "Талап: Астана, Шымкент.\nНақты: 2 қала шығып, y=2 кезінде ArrayIndexOutOfBoundsException (ҚАТЕ!).", "checks": "Ұзындығы 4-тен кіші массивтегі қатені тексереді."},
            {"num": 4, "input": "index = {0, 1, 2, 3, 0}", "expected": "Талап: 5 қала шығуы керек.\nНақты: алғашқы 4 қала ғана шығады (ҚАТЕ!).", "checks": "Ұзындығы 4-тен үлкен массивте соңғы элементтердің жоғалуын тексереді."},
        ],
        "defense": "1) «while (y < 4)» орнына «while (y < index.length)» жазылуы керек.\n2) Сонда ғана кез келген ұзындықтағы (0, <4, =4, >4) массив дұрыс өңделеді."
    },

    # ==================== 4-ТАРАУ ====================
    {
        "id": "J04-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Dukan.java", "content": """class Dukan {
  int jalpy(int sany, int baga) {
    return sany * baga;
  }
  void tekser() {
    long t = jalpy(2, 3);        // 1-жол
    double d = 2.0;              // 2-жол
    int e = jalpy(d, 3);         // 3-жол
    short s = jalpy(3, 7);       // 4-жол
    jalpy(6, 2);                 // 5-жол
    int g = jalpy(4);            // 6-жол
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол (long t = jalpy(2, 3);) компиляцияланады, себебі әдіс қайтарған int мәні long айнымалысына сыяды.", "explanation": "Дұрыс. int нәтижесін long айнымалысына автоматты түрде меншіктеуге (widening) болады."},
            {"num": 2, "points": 5, "is_true": False, "text": "3-жол (int e = jalpy(d, 3);) компиляцияланады, себебі d айнымалысының мәні 2.0 — бүтін сан.", "explanation": "Дұрыс емес. d айнымалысының типі double, ал jalpy() бірінші параметр ретінде int күтеді. double-ды int-ке автоматты беру компиляция қатесін береді."},
            {"num": 3, "points": 5, "is_true": False, "text": "4-жол (short s = jalpy(3, 7);) компиляцияланады, себебі нәтиже 21 short ауқымына сыяды.", "explanation": "Дұрыс емес. jalpy() қайтару типі int, ал int-ті short-қа (short) түрлендірусіз меншіктеу компиляцияланбайды."},
            {"num": 4, "points": 5, "is_true": False, "text": "5-жол (jalpy(6, 2);) компиляцияланбайды, себебі әдіс қайтарған мән (return value) ешбір айнымалыға сақталмаған.", "explanation": "Дұрыс емес. Java-да мән қайтаратын әдісті шақырып, қайтарған мәнін елемеу (сақтамау) толық заңды."},
            {"num": 5, "points": 4, "is_true": True, "text": "6-жол (int g = jalpy(4);) компиляцияланбайды, себебі әдіс екі параметр күтеді, ал оған бір аргумент (argument) берілген.", "explanation": "Дұрыс. Аргументтер саны параметрлер санына дәл сәйкес болуы шарт."},
        ],
    },
    {
        "id": "J04-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "MysyqTest", "content": """class Mysyq {
  private int salmaq;
  public int getSalmaq() { return salmaq; }
  public void setSalmaq(int s) {
    if (s > 0) { salmaq = s; }
  }
}
class MysyqTest {
  public static void main(String[] args) {
    Mysyq m = new Mysyq();
    System.out.println(m.getSalmaq());   // A-жол
    m.setSalmaq(-3);
    int artyq = 2 + m.getSalmaq();       // B-жол
    System.out.println(artyq);
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "A-жол экранға 0 шығарады, себебі salmaq дана айнымалысы (instance variable) инициализацияланбаса да, әдепкі (default) 0 мәнін алады.", "explanation": "Дұрыс. Дана айнымалылары үйіндіде әдепкі мән алады (int үшін 0)."},
            {"num": 2, "points": 5, "is_true": False, "text": "main() ішіне «m.salmaq = 7;» жолын қоссақ, код компиляцияланады, себебі m сілтемесі (reference) арқылы объектінің кез келген дана айнымалысына нүкте операторымен қол жеткізуге болады.", "explanation": "Дұрыс емес. salmaq өрісі private деп жарияланған, сондықтан Mysyq класынан тыс жерден оған тікелей жүгіну компиляцияланбайды (инкапсуляция)."},
            {"num": 3, "points": 5, "is_true": True, "text": "Соңғы жол экранға 2 шығарады, себебі setSalmaq(-3) шақыруы salmaq мәнін өзгертпейді.", "explanation": "Дұрыс. -3 > 0 false болғандықтан salmaq 0 болып қалады, сонда artyq = 2 + 0 = 2."},
            {"num": 4, "points": 5, "is_true": False, "text": "main() соңына «int sany;» және «int jana = sany + 1;» жолдарын қоссақ, код компиляцияланады, себебі жергілікті айнымалы (local variable) да дана айнымалысы сияқты әдепкі 0 мәнін алады.", "explanation": "Дұрыс емес. Жергілікті айнымалылар әдепкі мән АЛМАЙДЫ; мән берілмеген локальді айнымалыны оқу компиляция қатесін тудырады."},
            {"num": 5, "points": 4, "is_true": True, "text": "setSalmaq(int s) әдісіндегі s параметрі — жергілікті айнымалы, ол тек осы әдістің ішінде қолданылады.", "explanation": "Дұрыс. Әдіс параметрлері сол әдістің локальді айнымалылары болып саналады."},
        ],
    },
    {
        "id": "J04-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Esep.java", "content": """class Esep {
  int kobeit(int san) {
    san = san * 3;
    return san;
  }
  void korset(int san) {
    System.out.println("Мән: " + san);
  }
  public static void main(String[] args) {
    int bastapqy = 5;
    Esep e = new Esep();
    int natije = e.kobeit(bastapqy);
    e.korset(bastapqy);
    System.out.println(bastapqy + " " + natije);
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "Соңғы жол экранға «15 15» шығарады, себебі kobeit() ішінде san өзгергенде bastapqy айнымалысы да өзгереді.", "explanation": "Дұрыс емес. Java аргументтерді мән бойынша (pass-by-value) береді. san — bastapqy мәнінің көшірмесі; bastapqy 5 күйінде қалады, соңғы жол «5 15» шығарады."},
            {"num": 2, "points": 5, "is_true": True, "text": "main() соңына «int x = e.korset(natije);» жолын қоссақ, код компиляцияланбайды, себебі korset() әдісінің қайтару типі (return type) void.", "explanation": "Дұрыс. void әдіс ештеңе қайтармайды, сондықтан оны айнымалыға меншіктеуге болмайды."},
            {"num": 3, "points": 5, "is_true": False, "text": "korset() әдісінің денесінің соңына «return san;» жолын қоссақ, код компиляцияланады, себебі san — int айнымалысы.", "explanation": "Дұрыс емес. korset() қайтару типі void болғандықтан, одан мән қайтару (return san;) компиляция қатесін тудырады."},
            {"num": 4, "points": 5, "is_true": True, "text": "kobeit() әдісінен «return san;» жолын алып тастасақ, код компиляцияланбайды.", "explanation": "Дұрыс. Қайтару типі void емес (int) әдіс міндетті түрде int мән қайтаруы тиіс."},
            {"num": 5, "points": 4, "is_true": True, "text": "Аргумент ретінде берілетін айнымалының аты (bastapqy) параметрдің атымен (san) бірдей болуы міндетті емес.", "explanation": "Дұрыс. Тек типі сәйкес (не үйлесімді) болуы керек."},
        ],
    },
    {
        "id": "J04-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "TazyTest", "content": """class Tazy {
  private int jas;
  public void setJas(int j) { jas = j; }
  public int getJas() { return jas; }
}
class TazyTest {
  public static void main(String[] args) {
    Tazy[] top = new Tazy[3];
    top[0] = new Tazy();
    top[2] = new Tazy();
    top[2].setJas(6);
    top[0] = top[2];
    int x = top[0].getJas();
    top[2] = null;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Tazy[] top = new Tazy[3];", "expected": ["main(): top→1", "1 Tazy[] массив объекті: [0]=null, [1]=null, [2]=null"]},
            {"num": 2, "code": "top[0] = new Tazy();", "expected": ["main(): top→1", "1 Tazy[]: [0]→2, [1]=null, [2]=null; 2 Tazy (jas=0)"]},
            {"num": 3, "code": "top[2] = new Tazy();", "expected": ["main(): top→1", "1 Tazy[]: [0]→2, [1]=null, [2]→3; 2 Tazy (jas=0); 3 Tazy (jas=0)"]},
            {"num": 4, "code": "(setJas ішінде) jas = j;", "expected": ["setJas(): j=6 / main(): top→1", "1 Tazy[]: [0]→2, [1]=null, [2]→3; 2 Tazy (jas=0); 3 Tazy (jas=6)"]},
            {"num": 5, "code": "top[0] = top[2];", "expected": ["main(): top→1", "1 Tazy[]: [0]→3, [1]=null, [2]→3; 2 Tazy (jas=0) — GC кандидаты; 3 Tazy (jas=6)"]},
            {"num": 6, "code": "(getJas ішінде) return jas;", "expected": ["getJas(): — / main(): top→1", "1 Tazy[]: [0]→3, [1]=null, [2]→3; 2 Tazy (jas=0) — GC; 3 Tazy (jas=6)"]},
            {"num": 7, "code": "int x = top[0].getJas(); (қайтқаннан кейін)", "expected": ["main(): top→1, x=6", "1 Tazy[]: [0]→3, [1]=null, [2]→3; 2 Tazy (jas=0) — GC; 3 Tazy (jas=6)"]},
            {"num": 8, "code": "top[2] = null;", "expected": ["main(): top→1, x=6", "1 Tazy[]: [0]→3, [1]=null, [2]=null; 2 Tazy (jas=0) — GC; 3 Tazy (jas=6)"]},
        ],
        "summary": "6-жолда getJas() әдісінің локальді айнымалысы жоқ (тек jas өрісін оқиды), сондықтан стек фреймі «getJas(): —». 8-жолда top[2]=null болса да, 3 Tazy объектісіне top[0] сілтеп тұр."
    },
    {
        "id": "J04-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Sanaq.java", "content": """class Sanaq {
  int jalpy;
  int ekiese(int arg) {
    arg = arg * 2;
    jalpy = jalpy + arg;
    return arg;
  }
  public static void main(String[] args) {
    int orig = 7;
    Sanaq s = new Sanaq();
    int y = s.ekiese(orig);
    orig = s.jalpy + y;
    s = new Sanaq();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int orig = 7;", "expected": ["main(): orig=7", "—"]},
            {"num": 2, "code": "Sanaq s = new Sanaq();", "expected": ["main(): orig=7, s→1", "1 Sanaq объекті (jalpy=0)"]},
            {"num": 3, "code": "(ekiese ішінде) arg = arg * 2;", "expected": ["ekiese(): arg=14 / main(): orig=7, s→1", "1 Sanaq объекті (jalpy=0)"]},
            {"num": 4, "code": "(ekiese ішінде) jalpy = jalpy + arg;", "expected": ["ekiese(): arg=14 / main(): orig=7, s→1", "1 Sanaq объекті (jalpy=14)"]},
            {"num": 5, "code": "(ekiese ішінде) return arg;", "expected": ["ekiese(): arg=14 / main(): orig=7, s→1", "1 Sanaq объекті (jalpy=14)"]},
            {"num": 6, "code": "int y = s.ekiese(orig); (қайтқаннан кейін)", "expected": ["main(): orig=7, s→1, y=14", "1 Sanaq объекті (jalpy=14)"]},
            {"num": 7, "code": "orig = s.jalpy + y;", "expected": ["main(): orig=28, s→1, y=14", "1 Sanaq объекті (jalpy=14)"]},
            {"num": 8, "code": "s = new Sanaq();", "expected": ["main(): orig=28, s→2, y=14", "1 Sanaq (jalpy=14) — GC кандидаты; 2 Sanaq объекті (jalpy=0)"]},
        ],
        "summary": "arg өзгергенде (7->14) main ішіндегі orig 7 күйінде қалады (pass-by-value). 7-жолда orig = 14 + 14 = 28 болады."
    },
    {
        "id": "J04-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бастапқы күй:\n• Стек: main(): count=0, a→1, i=0\n• Үйінді: 1 Aralas[] массив объекті: [0]=null, [1]=null"},
            {"type": "code", "lang": "java", "label": "Aralas.java", "content": """    while (i < 2) {
      a[i] = new Aralas();
      a[i].sanaq = a[i].sanaq + 1;
      count = count + a[i].mumkin(i);
      i = i + 1;
    }
  }
  public int mumkin(int index) {
    if (index < 1) {
      Aralas m = new Aralas();
      m.sanaq = m.sanaq + 1;
      return 1;
    }
    return 0;
  }"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "a[i] = new Aralas();", "expected": ["main(): count=0, a→1, i=0", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=0)"]},
            {"num": 2, "code": "a[i].sanaq = a[i].sanaq + 1;", "expected": ["main(): count=0, a→1, i=0", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=1)"]},
            {"num": 3, "code": "(mumkin ішінде) Aralas m = new Aralas();", "expected": ["mumkin(): index=0, m→3 / main(): count=0, a→1, i=0", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=1); 3 Aralas (sanaq=0)"]},
            {"num": 4, "code": "(mumkin ішінде) m.sanaq = m.sanaq + 1;", "expected": ["mumkin(): index=0, m→3 / main(): count=0, a→1, i=0", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=1); 3 Aralas (sanaq=1)"]},
            {"num": 5, "code": "(mumkin ішінде) return 1;", "expected": ["mumkin(): index=0, m→3 / main(): count=0, a→1, i=0", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=1); 3 Aralas (sanaq=1)"]},
            {"num": 6, "code": "count = count + a[i].mumkin(i); (қайтқаннан кейін)", "expected": ["main(): count=1, a→1, i=0", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=1); 3 Aralas (sanaq=1) — GC кандидаты"]},
            {"num": 7, "code": "i = i + 1;", "expected": ["main(): count=1, a→1, i=1", "1 Aralas[]: [0]→2, [1]=null; 2 Aralas (sanaq=1); 3 Aralas (sanaq=1) — GC"]},
            {"num": 8, "code": "a[i] = new Aralas();", "expected": ["main(): count=1, a→1, i=1", "1 Aralas[]: [0]→2, [1]→4; 2 Aralas (sanaq=1); 3 Aralas (sanaq=1) — GC; 4 Aralas (sanaq=0)"]},
        ],
        "summary": "mumkin(0) әдісінен қайтқаннан кейін (6-жол) оның локальді айнымалысы m жойылады да, 3 Aralas объектісі GC кандидатына айналады."
    },
    {
        "id": "J04-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "TobetTest", "content": """class Tobet {
  private int salmaq;
  public void setSalmaq(int s) { salmaq = s; }
  public void ure() {
    if (salmaq > 60) {
      System.out.println("Арс! Арс!");
    } else if (salmaq > 15) {
      System.out.println("Ауп! Ауп!");
    } else {
      System.out.println("Қаңқ!");
    }
  }
}"""},
        ],
        "requirement": "Төбеттің салмағы 60 кг-нан артық болса — «Арс! Арс!»; 15 кг-нан 60 кг-ға дейін (15 және 60 қоса) — «Ауп! Ауп!»; 15 кг-нан жеңіл болса — «Қаңқ!». Салмақ — теріс емес бүтін сан.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «else if (salmaq > 15)» шарты 15 кг мәнін қамтымайды (>= 15 болуы керек еді)! Салмақ = 15 болғанда «Ауп! Ауп!» орнына «Қаңқ!» шығады.",
        "scenarios": [
            {"num": 1, "input": "salmaq = 61", "expected": "Арс! Арс!", "checks": "Бірінші тармақ (salmaq > 60) және 60-тан үлкен шекараны тексереді."},
            {"num": 2, "input": "salmaq = 60", "expected": "Ауп! Ауп!", "checks": "Жоғарғы 60 шекарасы: 60 кг кезінде екінші тармақ орындалатынын тексереді."},
            {"num": 3, "input": "salmaq = 15", "expected": "Талап: «Ауп! Ауп!».\nНақты: «Қаңқ!» (ҚАТЕ!).", "checks": "Төменгі 15 шекарасы: 15 қоса берілген талаптың бұзылуын («> 15» орнына «>= 15» керегін) анықтайды."},
            {"num": 4, "input": "salmaq = 0 (немесе 14)", "expected": "Қаңқ!", "checks": "Минималды шекара (0) және else тармағын тексереді."},
        ],
        "defense": "1) Талапта «15 және 60 қоса» делінген. 60 шекарасы дұрыс («> 60» болмаған соң else if-ке түседі), бірақ 15 шекарасында «salmaq > 15» орнына «salmaq >= 15» жазылуы тиіс еді.\n2) Сондықтан 15 кг кезінде бағдарлама қателесіп «Қаңқ!» шығарады."
    },
    {
        "id": "J04-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Oiynshy.java", "content": """class Oiynshy {
  int upai;
  int bonus(int dengei) {
    if (upai > 100) {
      return upai * dengei;
    } else {
      return upai * (5 - dengei);
    }
  }
}"""},
        ],
        "requirement": "Ұпайы 100-ден көп ойыншы бонусты «ұпай × деңгей» ретінде алады. Ұпайы 100 немесе одан аз ойыншының бонусы — «ұпай × (5 − деңгей)», бірақ бонус ешқашан теріс болмайды: есептеу теріс сан берсе, бонус 0-ге тең. Ұпай — теріс емес бүтін сан, деңгей — 1-ден 10-ға дейінгі бүтін сан.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: else тармағында нәтиженің теріс болуын тексеретін/0-ге шектейтін шарт жоқ! upai <= 100 (және > 0) болып, dengei > 5 болса (мысалы 50 және 7), бонус -100 шығады!",
        "scenarios": [
            {"num": 1, "input": "upai = 101, dengei = 3", "expected": "Бонус: 303", "checks": "Бірінші тармақ (upai > 100) және 100 шекарасынан сәл үлкен мәнді тексереді."},
            {"num": 2, "input": "upai = 100, dengei = 2", "expected": "Бонус: 300", "checks": "Шекара (upai == 100) — else тармағына түсіп, 100*(5-2)=300 есептеуін тексереді."},
            {"num": 3, "input": "upai = 50, dengei = 5", "expected": "Бонус: 0", "checks": "Нөлдік шекара (dengei == 5 -> 5-5=0) жағдайын тексереді."},
            {"num": 4, "input": "upai = 50, dengei = 7", "expected": "Талап: «Бонус: 0».\nНақты: «Бонус: -100» (ҚАТЕ!).", "checks": "dengei > 5 болғанда теріс бонус қайтаратын қатені ұстайды."},
        ],
        "defense": "1) else тармағында Math.max(0, upai * (5 - dengei)) немесе теріс санды 0-ге ауыстыру қарастырылмаған.\n2) dengei = 6..10 және 0 < upai <= 100 болған кез келген тестте бағдарлама талапты бұзып, теріс сан шығарады."
    },
    {
        "id": "J04-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 4,
        "chapter_title": "4-тарау: How Objects Behave",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "MysyqTest", "content": """class Mysyq {
  private int biiktik;
  public int getBiiktik() { return biiktik; }
  public void setBiiktik(int b) {
    if (b >= 10 && b <= 50) {
      biiktik = b;
    } else {
      biiktik = 0;
    }
  }
}
// main: m.setBiiktik(?); m.setBiiktik(?); sout("Биіктік: " + m.getBiiktik());"""},
        ],
        "requirement": "Мысықтың биіктігі тек 10-нан 50 см-ге дейінгі (10 және 50 қоса) мәнге өзгереді. Жарамсыз мән берілсе, объектідегі бұрынғы биіктік өзгермей сақталады. Жаңа объектінің биіктігі — 0 (әлі орнатылмаған).",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «else { biiktik = 0; }» блогы жарамсыз мән берілгенде бұрынғы биіктікті сақтаудың орнына оны 0-ге түсіріп тастайды!",
        "scenarios": [
            {"num": 1, "input": "1-кіріс: 10, 2-кіріс: 50", "expected": "Биіктік: 50", "checks": "Екі рұқсат етілген шекараны (10 және 50) және мәннің сәтті жаңаруын тексереді."},
            {"num": 2, "input": "1-кіріс: 9, 2-кіріс: 51", "expected": "Биіктік: 0", "checks": "Екі жарамсыз шекарада жаңа объектінің бастапқы 0 мәнінде қалуын тексереді."},
            {"num": 3, "input": "1-кіріс: 25, 2-кіріс: 5", "expected": "Талап: «Биіктік: 25».\nНақты: «Биіктік: 0» (ҚАТЕ!).", "checks": "Алдымен жарамды мән (25) орнатып, сосын жарамсыз мән (5) бергенде бұрынғы 25 жоғалып кететін қатені анықтайды."},
            {"num": 4, "input": "1-кіріс: 30, 2-кіріс: 60", "expected": "Талап: «Биіктік: 30».\nНақты: «Биіктік: 0» (ҚАТЕ!).", "checks": "Жоғарғы шектен асқан жарамсыз мәннің де бұрынғы күйді нөлдеп жіберетінін тексереді."},
        ],
        "defense": "1) Дұрыс инкапсуляцияда (setter ішінде) жарамсыз мән келгенде else бөлігі МҮЛДЕ болмауы тиіс.\n2) Қазіргі else { biiktik = 0; } бұрын орнатылған дұрыс мәнді жойып жібереді."
    },

    # ==================== 5-ТАРАУ ====================
    {
        "id": "J05-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Turlendir.java", "content": """class Turlendir {
  public static void main(String[] args) {
    long qadam = 75;
    int a = qadam;                         // 1-жол
    int b = (int) qadam;                   // 2-жол
    float baga = 9.87f;
    int c = (int) baga;                    // 3-жол
    int d = (int) (Math.random() * 6);     // 4-жол
    boolean e = (boolean) b;               // 5-жол
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол (int a = qadam;) компиляцияланбайды, себебі long мәнін int айнымалысына айқын түрлендірусіз (cast) меншіктеуге болмайды.", "explanation": "Дұрыс. long (64 бит) типін int (32 бит) типіне автоматты тарылтуға (narrowing) болмайды."},
            {"num": 2, "points": 5, "is_true": False, "text": "3-жол орындалғаннан кейін c айнымалысының мәні 10 болады, себебі (int) түрлендіруі бөлшек санды ең жақын бүтін санға дөңгелектейді.", "explanation": "Дұрыс емес. (int) түрлендіруі дөңгелектемейді, бөлшек бөлігін кесіп тастайды (truncate), сондықтан c = 9 болады."},
            {"num": 3, "points": 5, "is_true": False, "text": "4-жолдан кейін d айнымалысы 0-ден 6-ға дейінгі кез келген бүтін мәнді (6-ны қоса) ала алады.", "explanation": "Дұрыс емес. Math.random() 0.0 <= r < 1.0 аралығын береді, 6-ға көбейтіп (int) алғанда 0..5 сандары ғана шығады (6 ешқашан шықпайды)."},
            {"num": 4, "points": 5, "is_true": True, "text": "5-жол (boolean e = (boolean) b;) компиляцияланбайды, себебі сандық типті boolean типіне түрлендіруге болмайды.", "explanation": "Дұрыс. Java-да сан мен boolean арасында тіпті айқын cast арқылы да түрлендіру жасалмайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "2-жол компиляцияланады және b айнымалысының мәні 75 болады, себебі мұнда айқын түрлендіру (int) жазылған.", "explanation": "Дұрыс. (int) qadam 75-ті int-ке заңды түрде түрлендіреді."},
        ],
    },
    {
        "id": "J05-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Sanaq.java", "content": """class Sanaq {
  public static void main(String[] args) {
    int[] upaylar = {4, 7, 2};
    int jinaq = 0;
    for (int u : upaylar) {
      jinaq = jinaq + u;
      u = 0;                               // A-жол
    }
    int k = 5;
    int m = k++ + 2;                       // B-жол
    int n = ++k;                           // C-жол
    System.out.println(jinaq + " " + upaylar[0] + " " + m + " " + k + " " + n);
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "A-жол (u = 0;) upaylar массивінің элементтерін өзгертеді, сондықтан соңғы жолда upaylar[0] мәні ретінде 0 шығады.", "explanation": "Дұрыс емес. Enhanced for циклінде u — массив элементінің көшірмесі; u = 0 массивтің өзін өзгертпейді (upaylar[0] 4 күйінде қалады)."},
            {"num": 2, "points": 5, "is_true": True, "text": "B-жолдан кейін m = 7, ал k = 6, себебі k++ (постинкремент, post-increment) алдымен k-ның ескі мәнін өрнекке береді, содан кейін k-ны 1-ге арттырады.", "explanation": "Дұрыс. k=5 кезінде m = 5 + 2 = 7 есептеледі, сосын k = 6 болады."},
            {"num": 3, "points": 5, "is_true": False, "text": "C-жолдан кейін n = 6, себебі ++k (преинкремент, pre-increment) өрнекке k-ның ескі мәнін береді, ал k кейін ғана артады.", "explanation": "Дұрыс емес. ++k алдымен k-ны 1-ге арттырады (6->7), сосын жаңа мәнін (7) береді, сондықтан n = 7 болады."},
            {"num": 4, "points": 5, "is_true": True, "text": "Цикл тақырыбын «for (String u : upaylar)» деп өзгертсек, код компиляцияланбайды, себебі цикл айнымалысының типі массив элементтерінің типімен үйлесімді (compatible) болуы керек.", "explanation": "Дұрыс. int[] массивін String айнымалысымен аралау компиляцияланбайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "Цикл денесі 3 рет орындалады, сондықтан циклден кейін jinaq мәні 13 болады.", "explanation": "Дұрыс. 4 + 7 + 2 = 13."},
        ],
    },
    {
        "id": "J05-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Sanau.java", "content": """class Sanau {
  public static void main(String[] args) {
    for (int j = 3; j < 7; j++) {
      System.out.print(j + " ");
    }
    System.out.println();
    int t = 10;
    while (t < 7) {
      System.out.print(t + " ");
      t++;
    }
    System.out.println("t = " + t);
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "for циклі экранға «3 4 5 6 7» сандарын шығарады, себебі итерация өрнегі (iteration expression) j++ шарт (j < 7) тексерілмес бұрын орындалады.", "explanation": "Дұрыс емес. Шарт j < 7 дене алдында тексеріледі, ал j++ цикл денесінен кейін орындалады. 7 < 7 false болғандықтан тек «3 4 5 6 » шығады."},
            {"num": 2, "points": 5, "is_true": True, "text": "for циклінен кейін «System.out.println(j);» жолын қоссақ, код компиляцияланбайды, себебі for тақырыбында жарияланған j айнымалысы тек цикл ішінде көрінеді.", "explanation": "Дұрыс. j көріну аймағы (scope) тек for циклімен шектеледі."},
            {"num": 3, "points": 5, "is_true": False, "text": "while циклінің денесі кем дегенде бір рет орындалады, себебі while шартты дене орындалғаннан кейін тексереді.", "explanation": "Дұрыс емес. while шартты БАСЫНДА тексереді (t=10, 10<7 false болғандықтан 0 рет орындалады). Соңында тексеретін — do-while."},
            {"num": 4, "points": 5, "is_true": True, "text": "Осы for циклін мағынасын өзгертпей while арқылы жазуға болады: «int j = 3;» циклге дейін, шарт «while (j < 7)», ал j++ цикл денесінің соңында.", "explanation": "Дұрыс. Бұл for циклінің дәл баламасы."},
            {"num": 5, "points": 4, "is_true": False, "text": "for тақырыбындағы «j < 7» бөлігі — инициализация (initialization).", "explanation": "Дұрыс емес. Инициализация — «int j = 3», ал «j < 7» — логикалық шарт (boolean test)."},
        ],
    },
    {
        "id": "J05-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Shygys.java (go() әдісі)", "content": """  void go() {
    int value = 9;
    for (int i = 2; i < 6; i++) {
      System.out.print(++value + " ");
      if (value++ > 11) {
        System.out.println("i = " + i);
        break;
      }
    }
    System.out.println("value = " + value);
  }"""},
        ],
        "table_headers": ["№", "Код", "Айнымалылар мәндері", "Шығыс"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int value = 9;", "expected": ["value=9", "—"]},
            {"num": 2, "code": "for (int i = 2; i < 6; …) — кіру", "expected": ["value=9, i=2, шарт: true", "—"]},
            {"num": 3, "code": "System.out.print(++value + \" \");", "expected": ["value=10, i=2", "10␣"]},
            {"num": 4, "code": "if (value++ > 11) {…}", "expected": ["value=11, i=2, шарт: false (10 > 11 false)", "—"]},
            {"num": 5, "code": "i++; i < 6", "expected": ["value=11, i=3, шарт: true", "—"]},
            {"num": 6, "code": "System.out.print(++value + \" \");", "expected": ["value=12, i=3", "12␣"]},
            {"num": 7, "code": "if (value++ > 11) {…}", "expected": ["value=13, i=3, шарт: true (12 > 11 true, break)", "i = 3"]},
            {"num": 8, "code": "System.out.println(\"value = \" + value);", "expected": ["value=13 (i көріну аймағынан шықты)", "value = 13"]},
        ],
        "summary": "4-жолда value++ алдымен 10-ды салыстырады (false), сосын 11 болады. 7-жолда 12 > 11 true болып «i = 3» шығады да value=13 болып break арқылы цикл үзіледі."
    },
    {
        "id": "J05-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "MultiSikl.java", "content": """class MultiSikl {
  public static void main(String[] args) {
    for (int i = 0; i < 2; i++) {
      for (int j = 5; j > 3; j--) {
        System.out.println(i + " " + j);
      }
      if (i == 0) {
        i++;
      }
    }
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Айнымалылар мәндері", "Шығыс"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "for (int i = 0; i < 2; …) — кіру", "expected": ["i=0, шарт: true", "—"]},
            {"num": 2, "code": "for (int j = 5; j > 3; …) — кіру", "expected": ["i=0, j=5, шарт: true", "—"]},
            {"num": 3, "code": "System.out.println(i + \" \" + j);", "expected": ["i=0, j=5", "0␣5"]},
            {"num": 4, "code": "j--; j > 3", "expected": ["i=0, j=4, шарт: true", "—"]},
            {"num": 5, "code": "System.out.println(i + \" \" + j);", "expected": ["i=0, j=4", "0␣4"]},
            {"num": 6, "code": "j--; j > 3", "expected": ["i=0, j=3, шарт: false", "—"]},
            {"num": 7, "code": "if (i == 0) { i++; }", "expected": ["i=1, шарт: true (j жоқ)", "—"]},
            {"num": 8, "code": "i++; i < 2", "expected": ["i=2, шарт: false", "—"]},
        ],
        "summary": "7-жолда i = 1 болады да, 8-жолда сыртқы циклдің i++-ы оны 2 етеді (2 < 2 false). Сондықтан цикл бар болғаны «0 5» және «0 4» шығарып аяқталады."
    },
    {
        "id": "J05-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "«Айнымалылар мәндері» бағанына orny, r айнымалыларын және k объектісінің soqqy өрісін — k.soqqy — жазыңыз."},
            {"type": "code", "lang": "java", "label": "KemaTest", "content": """class Kema {
  private int[] torlar;
  private int soqqy = 0;
  public void setTorlar(int[] t) { torlar = t; }
  public String tekser(int boljam) {
    String natije = "miss";
    for (int tor : torlar) {
      if (boljam == tor) { natije = "hit"; soqqy++; break; }
    }
    if (soqqy == torlar.length) { natije = "kill"; }
    System.out.println(natije);
    return natije;
  }
}
class KemaTest {
  public static void main(String[] args) {
    int[] orny = {5, 6};
    Kema k = new Kema();
    k.setTorlar(orny);
    String r = k.tekser(6);
    r = k.tekser(4);
    r = k.tekser(6);
    if (r.equals("hit")) { System.out.println("passed"); }
    else { System.out.println("failed"); }
    r = k.tekser(5);
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Айнымалылар мәндері", "Шығыс"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int[] orny = {5, 6};", "expected": ["orny={5, 6}", "—"]},
            {"num": 2, "code": "Kema k = new Kema();", "expected": ["orny={5, 6}, k.soqqy=0", "—"]},
            {"num": 3, "code": "k.setTorlar(orny);", "expected": ["orny={5, 6}, k.soqqy=0", "—"]},
            {"num": 4, "code": "String r = k.tekser(6);", "expected": ["orny={5, 6}, k.soqqy=1, r=\"hit\"", "hit"]},
            {"num": 5, "code": "r = k.tekser(4);", "expected": ["orny={5, 6}, k.soqqy=1, r=\"miss\"", "miss"]},
            {"num": 6, "code": "r = k.tekser(6);", "expected": ["orny={5, 6}, k.soqqy=2, r=\"kill\"", "kill"]},
            {"num": 7, "code": "if (r.equals(\"hit\")) {…} else {…}", "expected": ["orny={5, 6}, k.soqqy=2, r=\"kill\", шарт: false", "failed"]},
            {"num": 8, "code": "r = k.tekser(5);", "expected": ["orny={5, 6}, k.soqqy=3, r=\"hit\"", "hit"]},
        ],
        "summary": "6-жолда 6-ға қайта тигенде soqqy=2 == torlar.length болып «kill» шығады. 8-жолда soqqy=3 болады (3 == 2 false!), сондықтан «hit» шығады."
    },
    {
        "id": "J05-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "KemaTest", "content": """class Kema {
  private int[] torlar;
  private int soqqy = 0;
  public void setTorlar(int[] t) { torlar = t; }
  public String tekser(int boljam) {
    String natije = "miss";
    for (int tor : torlar) {
      if (boljam == tor) { natije = "hit"; soqqy++; break; }
    }
    if (soqqy == 3) { natije = "kill"; }
    System.out.println(natije);
    return natije;
  }
}"""},
        ],
        "requirement": "Кеме бір қатардағы 1-ден 4-ке дейін ұяшықты (cell) алады; ұяшық нөмірлері 0–6, қайталанбайды. Әр болжам (guess) үшін: тимесе — «miss»; тисе — «hit», соңғы тиілмеген ұяшық болса — «kill». Ойыншы бір ұяшықты екі рет атпайды, «kill»-ден кейін болжам берілмейді.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «if (soqqy == 3)» жолында 3 саны қатып жазылған (hardcode)! Кеме 1 немесе 2 ұяшықтан тұрса, «kill» мүлде шықпайды; ал 4 ұяшықтан тұрса, 3-ші соққыда-ақ «kill» шығып кетеді! Дұрысы: soqqy == torlar.length.",
        "scenarios": [
            {"num": 1, "input": "orny = {1, 2, 3}, boljamdar = {0, 2, 1, 3}", "expected": "miss\nhit\nhit\nkill", "checks": "3 ұяшықты кеме: miss, hit және 3-соққыда kill болуын тексереді."},
            {"num": 2, "input": "orny = {0, 1}, boljamdar = {0, 1}", "expected": "Талап: hit, kill.\nНақты: hit, hit («kill» шықпайды — ҚАТЕ!).", "checks": "Ұзындығы 2 кемеде soqqy==3 шартына жетпейтінін анықтайды."},
            {"num": 3, "input": "orny = {5}, boljamdar = {5}", "expected": "Талап: kill.\nНақты: hit (ҚАТЕ!).", "checks": "Минималды шекара (1 ұяшықты кеме): бірден kill болмауын тексереді."},
            {"num": 4, "input": "orny = {2, 3, 4, 5}, boljamdar = {2, 3, 4}", "expected": "Талап: hit, hit, hit.\nНақты: hit, hit, kill (ерте kill — ҚАТЕ!).", "checks": "Максималды шекара (4 ұяшықты кеме): 4-ұяшық атылмай жатып kill шығуын тексереді."},
        ],
        "defense": "1) Қате — «if (soqqy == 3)» орнына «if (soqqy == torlar.length)» жазылмағанында.\n2) Тек 3 ұяшықты кемеде ғана дұрыс істейді, ал 1, 2 және 4 ұяшықты кемелерде талап бұзылады."
    },
    {
        "id": "J05-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "OiynTest", "content": """class Oiyn {
  void go(int value) {
    for (int i = 1; i < 5; i++) {
      value++;
      if (i > 3) {
        System.out.print(++value + " ");
      }
      if (value > 12) {
        System.out.println("i = " + i);
        break;
      }
    }
    System.out.println("соңы");
  }
}"""},
        ],
        "requirement": "Ойыншы бастапқы ұпаймен (0-ден 20-ға дейін) бастайды. Ойын 5 раундтан (1-ден 5-ке дейін) тұрады. Әр раундта ұпай 1-ге артады. 4- және 5-раундтарда ұпай тағы 1-ге (бонус) артады да, жаңа ұпай мен бос орын шығады. Раунд соңында ұпай 12-ден асса, «i = <раунд нөмірі>» шығып, ойын тоқтайды. Ойын соңында әрқашан «соңы» шығады.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «for (int i = 1; i < 5; i++)» циклі тек i = 1, 2, 3, 4 раундтарын ғана орындайды — 5-раунд мүлде орындалмайды (шарты i <= 5 немесе i < 6 болуы тиіс еді)!",
        "scenarios": [
            {"num": 1, "input": "value = 12", "expected": "i = 1\nсоңы", "checks": "1-раундта-ақ value=13 > 12 болып, ойынның break арқылы бірден тоқтауын тексереді."},
            {"num": 2, "input": "value = 7", "expected": "13 i = 4\nсоңы", "checks": "4-раундта бонуспен value=13 болып, шығып кетуін тексереді."},
            {"num": 3, "input": "value = 6", "expected": "Талап: 4-раундта «12 », 5-раундта «14 i = 5\\nсоңы».\nНақты: «12 соңы» (5-раунд жоқ — ҚАТЕ!).", "checks": "5-раундтың орындалмай қалатынын (i < 5 кесірінен) дәлелдейді."},
            {"num": 4, "input": "value = 0", "expected": "Талап: «6 8 \\nсоңы».\nНақты: «6 соңы» (5-раунд бонусы мен мәні жоқ — ҚАТЕ!).", "checks": "Төменгі шекара (value=0) және барлық 5 раундты break-сіз өту жағдайын тексереді."},
        ],
        "defense": "1) «i < 5» шарты 5-раундты қоспайды («i <= 5» болуы тиіс).\n2) Егер 1..4 раундтарында value > 12 болып үлгермесе (мысалы value=0 немесе 6), 5-раунд орындалмай қате нәтиже шығады."
    },
    {
        "id": "J05-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 5,
        "chapter_title": "5-тарау: Extra-Strength Methods",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "TiegishTest", "content": """class Tiegish {
  void tie(int salmaq) {
    int jalpy = 0;
    int qoraptar = 0;
    for (int raund = 0; raund < 2; raund++) {
      int raundSalmaq = 0;
      for (int qalgan = 3; qalgan > 0; qalgan--) {
        raundSalmaq = raundSalmaq + salmaq;
        qoraptar++;
        if (raundSalmaq == 6) {
          break;
        }
      }
      jalpy = jalpy + raundSalmaq;
    }
    System.out.println(jalpy + " " + qoraptar);
  }
}"""},
        ],
        "requirement": "Жүк 2 раундта тиеледі. Әр раундта қораптар бір-бірлеп тиеледі, бір раундта ең көбі 3 қорап. Барлық қораптың салмағы бірдей — 1-ден 10 кг-ға дейін. Раундта тиелген салмақ 6 кг-ға жеткенде немесе асқанда (≥ 6), осы раундта тиеу тоқтайды да, келесі раунд басталады. Соңында жалпы салмақ (jalpy) және қораптар саны (qoraptar) шығады.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «if (raundSalmaq == 6)» тек дәл 6-ға тең болғанда ғана тоқтайды! Егер 6-дан асып кетсе (мысалы salmaq = 4 -> 8, немесе salmaq = 7 -> 7), цикл тоқтамай 3 қорапты да тиеп тастайды (>= 6 болуы керек еді)!",
        "scenarios": [
            {"num": 1, "input": "salmaq = 1", "expected": "6 6", "checks": "Шекке (6 кг) жетпей, 3 қорап лимитімен тоқтауды тексереді (1+1+1=3 кг/раунд)."},
            {"num": 2, "input": "salmaq = 2 (немесе 3)", "expected": "salmaq=2 -> 12 6; salmaq=3 -> 12 4", "checks": "Дәл 6 кг-ға жетіп break болатын жағдайды (salmaq=3 кезінде 2 қораптан тоқтау) тексереді."},
            {"num": 3, "input": "salmaq = 4", "expected": "Талап: «16 4» (раундта 2 қорап: 4+4=8 ≥ 6 -> break).\nНақты: «24 6» (8 == 6 false болып 3 қорап тиеледі — ҚАТЕ!).", "checks": "6 кг-нан асқанда (8 >= 6) тоқтамай қалатын қатені анықтайды."},
            {"num": 4, "input": "salmaq = 10", "expected": "Талап: «20 2» (1 қораптан 10 ≥ 6 -> break).\nНақты: «60 6» (ҚАТЕ!).", "checks": "Жоғарғы шекара (10 кг): бірінші қораптан кейін-ақ ≥ 6 болып тоқтамау қатесін тексереді."},
        ],
        "defense": "1) «if (raundSalmaq == 6)» шарты «if (raundSalmaq >= 6)» болуы керек еді.\n2) 6-ның бөлгіші емес (және 1-ден үлкен) кез келген салмақта (4, 5, 7, 8, 9, 10) тиеу тоқтамай, әр раундта артық қорап тиеледі."
    },
]

