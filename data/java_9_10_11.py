"""Java 9–11 тараулар (Life and Death of an Object, Numbers Matter, Data Structures) — 27 сұрақ."""

QUESTIONS = [
    # ==================== 9-ТАРАУ ====================
    {
        "id": "J09-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "BalyqTest.java", "content": """class Balyq {
  private int salmaq = 3;
  private float uzyndyq = 1.5F;
  private String aty = "Belgisiz";
  private int[] qabyrshaq = {1, 2, 3};
  private boolean juzedi = true;
  private int terendik = 10;
  public Balyq(boolean j) { juzedi = j; System.out.println("K1"); }
  public Balyq(String a, int[] q) { aty = a; qabyrshaq = q; System.out.println("K2"); }
  public Balyq(int s, float u) { salmaq = s; uzyndyq = u; System.out.println("K3"); }
  public Balyq(float u, int t) { uzyndyq = u; terendik = t; System.out.println("K4"); }
  public Balyq(String a, float u) { aty = a; uzyndyq = u; System.out.println("K5"); }
  public void korset() { System.out.println(aty + " " + salmaq + " " + uzyndyq + " " + terendik); }
}
// main: int s=5; float u=2.5F; String at="Sazan"; int[] q={4,5}; boolean j=false; int t=40;
// b[2] = new Balyq(u, t);       // 1-жол
// b[4] = new Balyq(at, 7);      // 2-жол
// b[6] = new Balyq(t, 0.5F);    // 3-жол
// b[2].korset();                // 4-жол"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жолда K4 конструкторы (constructor), ал 3-жолда K3 конструкторы орындалады, себебі қайта жүктелген (overloaded) конструкторлардың қайсысы шақырылатынын аргументтердің типтері мен реті анықтайды.", "explanation": "Дұрыс. (u, t) — (float, int) -> K4; (t, 0.5F) — (int, float) -> K3."},
            {"num": 2, "points": 5, "is_true": False, "text": "2-жол компиляцияланбайды, себебі 7 — int типті мән, ал K5 конструкторының екінші параметрі float, және Balyq класында (String, int) параметрлері бар конструктор жоқ.", "explanation": "Дұрыс емес. int (7) float-қа автоматты кеңейтіледі (widening), сондықтан 2-жол K5 конструкторын шақырып сәтті компиляцияланады."},
            {"num": 3, "points": 5, "is_true": False, "text": "4-жол «Belgisiz 0 2.5 40» шығарады, себебі K4 конструкторы salmaq дана айнымалысына (instance variable) мән бермейді, ал int типінің әдепкі мәні — 0.", "explanation": "Дұрыс емес. salmaq өрісі жариялану кезінде «= 3» мәнімен инициализацияланған! Сондықтан 4-жол «Belgisiz 3 2.5 40» шығарады."},
            {"num": 4, "points": 5, "is_true": True, "text": "4-жолдан кейін new Balyq(s, t); жолын қоссақ, код компиляцияланбайды, себебі екі int аргументі K3-ке (int, float) де, K4-ке (float, int) де сәйкес келеді және компилятор біреуін таңдай алмайды.", "explanation": "Дұрыс. Екі конструктор да бірдей деңгейде сәйкес келетіндіктен анықсыздық (ambiguous constructor call) қатесі шығады."},
            {"num": 5, "points": 4, "is_true": True, "text": "4-жолдан кейін Balyq b7 = new Balyq(); жолын қоссақ, код компиляцияланбайды, себебі класта конструктор жазылғандықтан, компилятор аргументсіз әдепкі конструкторды (default constructor) қоспайды.", "explanation": "Дұрыс. Өз конструкторы бар класқа компилятор аргументсіз конструктор жасамайды."},
        ],
    },
    {
        "id": "J09-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Mektep.java", "content": """class Ata {
  private String esim = "Ata";
  private int jas;
  public Ata(String e) { esim = e; }
  public Ata(int j, String e) { jas = j; esim = e; }
  public String getEsim() { return esim; }
}
class Bala extends Ata {
  private int synyp;
  public Bala() { this(1); }                 // A
  public Bala(int s) { super(s + 6, "Aidar"); synyp = s; } // B
  public Bala(String e, int s) { super(e); synyp = s; }    // C
}
public class Mektep {
  public static void main(String[] args) {
    Bala b = new Bala();
    System.out.println(b.getEsim());
    Bala c = new Bala("Asel", 3);
    System.out.println(c.getEsim());
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "C конструкторындағы super(e); жолын өшірсек, код компиляцияланады, себебі компилятор конструкторға super() шақыруын өзі қосады.", "explanation": "Дұрыс емес. Компилятор аргументсіз super() қосады, бірақ Ata класында аргументсіз Ata() конструкторы ЖОҚ — компиляция қатесі шығады."},
            {"num": 2, "points": 5, "is_true": False, "text": "B конструкторындағы super(s + 6, \"Aidar\"); жолын super(\"Aidar\", s + 6); деп өзгертсек, код компиляцияланады, себебі Ata класында int және String параметрлері бар конструктор бар.", "explanation": "Дұрыс емес. Ata(int j, String e) параметрлерінің реті (int, String), ал (String, int) конструкторы жоқ."},
            {"num": 3, "points": 5, "is_true": True, "text": "B конструкторында synyp = s; жолын super(s + 6, \"Aidar\"); жолының алдына ауыстырсақ, код компиляцияланбайды, себебі super() шақыруы конструктордың бірінші операторы болуы керек.", "explanation": "Дұрыс. super(...) немесе this(...) конструктор денесінің ең бірінші операторы болуы шарт."},
            {"num": 4, "points": 5, "is_true": False, "text": "main ішіне Bala d = new Bala(\"Marat\"); жолын қоссақ, код компиляцияланады, себебі Bala класы Ata(String) конструкторын Ata класынан мұраға алады (inheritance).", "explanation": "Дұрыс емес. Конструкторлар мұраға берілмейді! Bala класында Bala(String) конструкторы жоқ."},
            {"num": 5, "points": 4, "is_true": True, "text": "new Bala() шақырылғанда A конструкторы this(1) арқылы B конструкторын шақырады, сондықтан бағдарлама бірінші жол ретінде «Aidar» шығарады.", "explanation": "Дұрыс. A -> B -> Ata(7, \"Aidar\") тізбегі орындалып, esim = \"Aidar\" орнатылады."},
        ],
    },
    {
        "id": "J09-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Kun.java", "content": """class Sagat { int minut; }
public class Kun {
  int sanaq;
  public void tan() {
    int a = 3;
    oyanu(a + 2);                            // 1-жол
    sanaq = a;
  }
  public void oyanu(int p) {
    Sagat sg = new Sagat();
    sg.minut = p * 10;
    shai();                                  // 2-жол
    System.out.println(sg.minut);
  }
  public void shai() {
    boolean ystyq = true;                    // 3-жол
  }
  public static void main(String[] args) {
    Kun k = new Kun(); k.tan(); System.out.println(k.sanaq);
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "3-жол орындалып жатқанда oyanu() әдісінің sg айнымалысы өлі (стекте жоқ), себебі жергілікті айнымалы (local variable) тек өз әдісінің фреймі стектің (stack) ең жоғарғы фреймі болғанда ғана өмір сүреді.", "explanation": "Дұрыс емес. 3-жолда oyanu() фреймі әлі стекте (shai() фреймінің астында), сондықтан sg айнымалысы әлі тірі (өмір сүреді), тек shai() ішінде көрінбейді (out of scope)."},
            {"num": 2, "points": 5, "is_true": True, "text": "3-жолдан кейін sg.minut = 0; жолын қоссақ, код компиляцияланбайды, себебі sg — oyanu() әдісінің жергілікті айнымалысы, ал shai() ішінде ол көріну аймағында (scope) емес.", "explanation": "Дұрыс. Басқа әдістің локальді айнымалысына қол жеткізуге болмайды."},
            {"num": 3, "points": 5, "is_true": True, "text": "oyanu() әдісінің p параметрі де жергілікті айнымалы болып саналады: ол oyanu() фреймімен бірге стекке қосылады және oyanu() аяқталғанда фреймімен бірге жойылады.", "explanation": "Дұрыс. Әдіс параметрлері локальді айнымалы ретінде стек фреймінде сақталады."},
            {"num": 4, "points": 5, "is_true": False, "text": "tan() аяқталып, оның фреймі стектен алынғанда, sanaq айнымалысы да жойылады, сондықтан бағдарлама соңғы жол ретінде 0 шығарады.", "explanation": "Дұрыс емес. sanaq — Kun объектісінің дана айнымалысы, ол үйіндіде (heap) сақталады; tan() оны 3-ке теңейді және соңғы жол 3 шығарады."},
            {"num": 5, "points": 4, "is_true": True, "text": "oyanu() аяқталып, оның фреймі стектен алынғанда, үйіндідегі (heap) Sagat объектісі қоқыс жинаушы (garbage collector) үшін кандидат болады, себебі оған сілтейтін жалғыз sg айнымалысы фреймімен бірге жойылды.", "explanation": "Дұрыс. Sagat объектісіне ешбір сілтеме қалмайды."},
        ],
    },
    {
        "id": "J09-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Hayvanat.java", "content": """class Januar {
  private int jas;
  Januar(int j) { jas = j; }
}
class Mysyq extends Januar {
  private int salmaq;
  Mysyq(int m, int s) { super(m + 1); int x = s * 3; salmaq = x; }
}
class Barys extends Mysyq {
  int daq;
  Barys(int d) { super(d * 2, d); daq = d + 10; }
}
// main: Barys b = new Barys(4); Januar a = b; b = null; a = null;"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "(Januar(…) ішінде) jas = j;", "expected": ["Januar(): j=9 / Mysyq(): m=8, s=4 / Barys(): d=4 / main(): —", "1 Barys объекті (jas=9, salmaq=0, daq=0)"]},
            {"num": 2, "code": "(Mysyq(…) ішінде) int x = s * 3;", "expected": ["Mysyq(): m=8, s=4, x=12 / Barys(): d=4 / main(): —", "1 Barys объекті (jas=9, salmaq=0, daq=0)"]},
            {"num": 3, "code": "(Mysyq(…) ішінде) salmaq = x;", "expected": ["Mysyq(): m=8, s=4, x=12 / Barys(): d=4 / main(): —", "1 Barys объекті (jas=9, salmaq=12, daq=0)"]},
            {"num": 4, "code": "(Barys(…) ішінде) daq = d + 10;", "expected": ["Barys(): d=4 / main(): —", "1 Barys объекті (jas=9, salmaq=12, daq=14)"]},
            {"num": 5, "code": "Barys b = new Barys(4); (қайтқаннан кейін)", "expected": ["main(): b→1", "1 Barys объекті (jas=9, salmaq=12, daq=14)"]},
            {"num": 6, "code": "Januar a = b;", "expected": ["main(): b→1, a→1", "1 Barys объекті (jas=9, salmaq=12, daq=14)"]},
            {"num": 7, "code": "b = null;", "expected": ["main(): b=null, a→1", "1 Barys объекті (jas=9, salmaq=12, daq=14)"]},
            {"num": 8, "code": "a = null;", "expected": ["main(): b=null, a=null", "1 Barys объекті (jas=9, salmaq=12, daq=14) — GC кандидаты"]},
        ],
        "summary": "Конструкторлар тізбегі (constructor chaining) жоғарыдан төмен орындалады: алдымен Januar (jas=9), сосын Mysyq (salmaq=12), соңында Barys (daq=14)."
    },
    {
        "id": "J09-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Otbasy.java", "content": """class Tus { int kod; Tus(int k) { kod = k; } }
class Ata { private int olshem; Ata(int n) { olshem = n; } }
class Bala extends Ata {
  Tus tus;
  int jyl;
  Bala() { this(new Tus(7)); jyl = jyl + 1; }
  Bala(Tus t) { super(t.kod + 1); tus = t; jyl = t.kod * 2; }
}
// main: Bala b = new Bala(); Tus tk = b.tus; b = null;"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "(Tus(…) ішінде) kod = k;", "expected": ["Tus(): k=7 / Bala(): — / main(): —", "1 Bala объекті (olshem=0, tus=null, jyl=0); 2 Tus объекті (kod=7)"]},
            {"num": 2, "code": "(Ata(…) ішінде) olshem = n;", "expected": ["Ata(): n=8 / Bala(Tus): t→2 / Bala(): — / main(): —", "1 Bala (olshem=8, tus=null, jyl=0); 2 Tus (kod=7)"]},
            {"num": 3, "code": "(Bala(Tus t) ішінде) tus = t;", "expected": ["Bala(Tus): t→2 / Bala(): — / main(): —", "1 Bala (olshem=8, tus→2, jyl=0); 2 Tus (kod=7)"]},
            {"num": 4, "code": "(Bala(Tus t) ішінде) jyl = t.kod * 2;", "expected": ["Bala(Tus): t→2 / Bala(): — / main(): —", "1 Bala (olshem=8, tus→2, jyl=14); 2 Tus (kod=7)"]},
            {"num": 5, "code": "(Bala() ішінде) jyl = jyl + 1;", "expected": ["Bala(): — / main(): —", "1 Bala (olshem=8, tus→2, jyl=15); 2 Tus (kod=7)"]},
            {"num": 6, "code": "Bala b = new Bala(); (қайтқаннан кейін)", "expected": ["main(): b→1", "1 Bala (olshem=8, tus→2, jyl=15); 2 Tus (kod=7)"]},
            {"num": 7, "code": "Tus tk = b.tus;", "expected": ["main(): b→1, tk→2", "1 Bala (olshem=8, tus→2, jyl=15); 2 Tus (kod=7)"]},
            {"num": 8, "code": "b = null;", "expected": ["main(): b=null, tk→2", "1 Bala (olshem=8, tus→2, jyl=15) — GC кандидаты; 2 Tus (kod=7)"]},
        ],
        "summary": "8-жолда b=null болғанда 1 Bala объектісі GC кандидаты болады, бірақ 2 Tus объектісіне main ішіндегі tk сілтеп тұрғандықтан ол тірі қалады."
    },
    {
        "id": "J09-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Qorap.java", "content": """public class Qorap {
  int belgi;
  public static Qorap jasa() {
    Qorap jana = new Qorap();
    belgile(jana);
    return jana;
  }
  public static void belgile(Qorap koshirme) {
    Qorap jergilikti = new Qorap();
    koshirme.belgi = 5;
  }
  public static void main(String[] args) {
    Qorap q1 = new Qorap();
    Qorap q2 = q1;
    Qorap q3 = jasa();
    q1 = q3;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Qorap q1 = new Qorap();", "expected": ["main(): q1→1", "1 Qorap объекті (belgi=0)"]},
            {"num": 2, "code": "Qorap q2 = q1;", "expected": ["main(): q1→1, q2→1", "1 Qorap объекті (belgi=0)"]},
            {"num": 3, "code": "(jasa ішінде) Qorap jana = new Qorap();", "expected": ["jasa(): jana→2 / main(): q1→1, q2→1", "1 Qorap (belgi=0); 2 Qorap (belgi=0)"]},
            {"num": 4, "code": "(belgile ішінде) Qorap jergilikti = new Qorap();", "expected": ["belgile(): koshirme→2, jergilikti→3 / jasa(): jana→2 / main(): q1→1, q2→1", "1 Qorap (belgi=0); 2 Qorap (belgi=0); 3 Qorap (belgi=0)"]},
            {"num": 5, "code": "(belgile ішінде) koshirme.belgi = 5;", "expected": ["belgile(): koshirme→2, jergilikti→3 / jasa(): jana→2 / main(): q1→1, q2→1", "1 Qorap (belgi=0); 2 Qorap (belgi=5); 3 Qorap (belgi=0)"]},
            {"num": 6, "code": "(jasa ішінде) return jana;", "expected": ["jasa(): jana→2 / main(): q1→1, q2→1", "1 Qorap (belgi=0); 2 Qorap (belgi=5); 3 Qorap (belgi=0) — GC кандидаты"]},
            {"num": 7, "code": "Qorap q3 = jasa(); (қайтқаннан кейін)", "expected": ["main(): q1→1, q2→1, q3→2", "1 Qorap (belgi=0); 2 Qorap (belgi=5); 3 Qorap (belgi=0) — GC кандидаты"]},
            {"num": 8, "code": "q1 = q3;", "expected": ["main(): q1→2, q2→1, q3→2", "1 Qorap (belgi=0); 2 Qorap (belgi=5); 3 Qorap (belgi=0) — GC кандидаты"]},
        ],
        "summary": "6-жолда belgile() аяқталғанда jergilikti жойылып 3-объект GC кандидаты болады. 8-жолда 1-объект q2 арқылы тірі қалады."
    },
    {
        "id": "J09-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "JuieTest.java", "content": """class SalqynV2 {
  SalqynV2(ArrayList<Bolshek> tizim) {
    for (int i = 0; i < 2; i++) { tizim.add(new Bolshek("V2")); }
  }
}
class SalqynV3 extends SalqynV2 {
  SalqynV3(ArrayList<Bolshek> tizim) {
    super(tizim);
    for (int i = 0; i < 3; i++) { tizim.add(new Bolshek("V3")); }
  }
}
class JylyBot { JylyBot(ArrayList<Bolshek> tizim) { tizim.add(new Bolshek("jyly")); } }"""},
        ],
        "requirement": "SalqynV2 — 2 «V2» бөлшегі; SalqynV3 — тек 3 «V3» бөлшегі (ескі «V2» қоспайды!); JylyBot — 1 «jyly» бөлшегі. Қуат: jyly=3, V2=5, V3=5.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «SalqynV3» класы «SalqynV2»-ден мұра алып, конструкторында «super(tizim);» шақырады! Соның кесірінен әр SalqynV3 объектісі 3 «V3»-пен бірге артық 2 «V2» бөлшегін де қосып жібереді!",
        "scenarios": [
            {"num": 1, "input": "a=0, b=0, c=0", "expected": "V2=0 V3=0 jyly=0 quat=0", "checks": "Шекара (0 объект): барлық циклдер орындалмай нөл шығуын тексереді."},
            {"num": 2, "input": "a=2, b=0, c=1", "expected": "V2=4 V3=0 jyly=1 quat=23", "checks": "SalqynV3-сіз SalqynV2 (2*2=4) және JylyBot (1) дұрыс санауын тексереді (4*5 + 1*3 = 23)."},
            {"num": 3, "input": "a=0, b=1, c=0", "expected": "Талап: «V2=0 V3=3 jyly=0 quat=15».\nНақты: «V2=2 V3=3 jyly=0 quat=25» (ҚАТЕ!).", "checks": "SalqynV3 конструкторындағы super(tizim) артық 2 «V2» қосатынын ұстайды."},
            {"num": 4, "input": "a=1, b=2, c=3", "expected": "Талап: V2=2, V3=6, jyly=3, quat=49.\nНақты: V2=6, V3=6, jyly=3, quat=69 (ҚАТЕ!).", "checks": "Бірнеше SalqynV3 кезінде артық V2 саны еселеніп кететінін (2 + 2*2 = 6) тексереді."},
        ],
        "defense": "1) SalqynV3 SalqynV2-ден мұра алмауы керек (немесе SalqynV2-де бос super() конструкторы болуы тиіс).\n2) super(tizim) міндетті түрде ата-ана конструкторын орындайтындықтан, SalqynV2 коды да қоса жүреді."
    },
    {
        "id": "J09-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "QazTest.java", "content": """class Qaz {
  private int salmaq = 6;
  private float qalqu = 2.1F;
  private int jyldamdyq = 25;
  private boolean ushady = true;
  public Qaz(int s, float q) { salmaq = s; qalqu = q; System.out.println("1-tip qaz"); }
  public Qaz(float q, int jyldamdyq) {
    qalqu = q;
    jyldamdyq = jyldamdyq;
    System.out.println("2-tip qaz");
  }
  public Qaz(boolean u, int s) { ushady = u; salmaq = s; System.out.println("3-tip qaz"); }
  public Qaz(int j, boolean u) { jyldamdyq = j; ushady = u; System.out.println("4-tip qaz"); }
}"""},
        ],
        "requirement": "4 конструктордың біріне сәйкес екі литерал беріледі. Алдымен тип нөмірі, сосын өрістер шығады (қалған өрістер: salmaq=6, qalqu=2.1, jyldamdyq=25, ushady=true).",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: 2-конструкторда «jyldamdyq = jyldamdyq;» жазылған — параметр аты өріс атын көлегейлейді (shadowing)! this.jyldamdyq жазылмағандықтан, өріс 25 күйінде қалады!",
        "scenarios": [
            {"num": 1, "input": "new Qaz(9, 3.5F)", "expected": "1-tip qaz\nsalmaq=9 qalqu=3.5 jyldamdyq=25 ushady=true", "checks": "1-tip (int, float) конструкторын және қалған өрістердің әдепкі мәндерін тексереді."},
            {"num": 2, "input": "new Qaz(false, 4)", "expected": "3-tip qaz\nsalmaq=4 qalqu=2.1 jyldamdyq=25 ushady=false", "checks": "3-tip (boolean, int) конструкторын тексереді."},
            {"num": 3, "input": "new Qaz(40, false)", "expected": "4-tip qaz\nsalmaq=6 qalqu=2.1 jyldamdyq=40 ushady=false", "checks": "4-tip (int, boolean) конструкторын (3-пен реті кері) тексереді."},
            {"num": 4, "input": "new Qaz(1.5F, 40)", "expected": "Талап: 2-tip qaz, jyldamdyq=40.\nНақты: «jyldamdyq=25» (ҚАТЕ!).", "checks": "2-конструктордағы «jyldamdyq = jyldamdyq» (this жоқтығы) қатесін анықтайды."},
        ],
        "defense": "1) 2-конструкторда параметр мен өрістің аты бірдей болғандықтан, «this.jyldamdyq = jyldamdyq;» деп жазу қажет еді.\n2) 4-тест (1.5F, 40) арқылы жылдамдық 40 орнына әдепкі 25 болып қалатыны көрінеді."
    },
    {
        "id": "J09-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 9,
        "chapter_title": "9-тарау: Life and Death of an Object",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "UirekTest.java", "content": """class Qus { Qus(String turi) { System.out.println(turi + " jasaldy"); } }
class Uirek extends Qus {
  int olshem;
  Uirek() { this(12); System.out.println("adepki uirek"); }
  Uirek(int o) {
    super("uirek");
    if (o < 3) { olshem = 3; System.out.println("kishi: 3 qoiyldy"); }
    else if (o < 30) { olshem = o; }
    else { olshem = 30; System.out.println("ulken: 30 qoiyldy"); }
    System.out.println("olshem = " + olshem);
  }
}"""},
        ],
        "requirement": "Рұқсат етілген өлшем — 3..30 (екі шегі де кіреді!). 3-тен кіші болса «kishi: 3 qoiyldy», 30-дан үлкен болса «ulken: 30 qoiyldy», сосын «olshem = X». Аргументсіз — 12 және соңында «adepki uirek».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «else if (o < 30)» шарты 30 шекарасын қоспайды (<= 30 болуы тиіс еді)! o = 30 берілгенде артық «ulken: 30 qoiyldy» хабарламасы шығып кетеді!",
        "scenarios": [
            {"num": 1, "input": "new Uirek() (бос)", "expected": "uirek jasaldy\nolshem = 12\nadepki uirek", "checks": "this(12) арқылы конструкторлар тізбегін және «adepki uirek» шығуын тексереді."},
            {"num": 2, "input": "new Uirek(2)", "expected": "uirek jasaldy\nkishi: 3 qoiyldy\nolshem = 3", "checks": "Төменгі шектен кіші мән (2 < 3) өңделуін тексереді."},
            {"num": 3, "input": "new Uirek(3)", "expected": "uirek jasaldy\nolshem = 3", "checks": "Төменгі рұқсат етілген шекара (3): ескертусіз 3 сақталуын тексереді."},
            {"num": 4, "input": "new Uirek(30)", "expected": "Талап: uirek jasaldy\\nolshem = 30.\nНақты: «ulken: 30 qoiyldy» жолы артық шығады (ҚАТЕ!).", "checks": "Жоғарғы шекара (30): o < 30 қатаң теңсіздігінің кесірінен 30-ды шектен тыс деп қабылдайтынын анықтайды."},
        ],
        "defense": "1) «else if (o < 30)» орнына «else if (o <= 30)» жазылуы керек.\n2) 30 саны рұқсат етілген аралыққа кіретіндіктен, «ulken: 30 qoiyldy» тек 31-ден бастап шығуы тиіс еді."
    },

    # ==================== 10-ТАРАУ ====================
    {
        "id": "J10-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "DukkenTest.java", "content": """class Dukken {
  static int sany;
  static final int MAX_SANY = 50;
  final int nomir;                             // 1-жол
  int bagha = 7;
  Dukken(int n) { nomir = n; sany++; }
  int baghaAl() { return bagha; }
  static void esepte() { System.out.println(sany + baghaAl()); } // 2-жол
  void ozgert(int jana) { bagha = jana; MAX_SANY = jana; }       // 3-жол
  static int ulgai(final int k) { k = k * 2; return k; }         // 4-жол
}
public class DukkenTest {
  public static void main(String[] args) {
    Dukken d = new Dukken(5);
    d.ozgert(9);
    Dukken.esepte();
    System.out.println(d.ulgai(3));            // 5-жол
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "1-жол компиляцияланбайды, себебі nomir — final дана айнымалысы (instance variable), ал оған жариялау кезінде мән берілмеген.", "explanation": "Дұрыс емес. final дана айнымалысына жариялау кезінде емес, конструкторда (Dukken(int n) { nomir = n; }) мән беруге толық рұқсат етілген."},
            {"num": 2, "points": 5, "is_true": True, "text": "2-жол компиляцияланбайды, себебі esepte() — статикалық әдіс (static method), ал ол baghaAl() дана әдісін (instance method) объектіге сілтемесіз шақыра алмайды.", "explanation": "Дұрыс. Статикалық контекстен дана әдісіне/өрісіне тікелей жүгінуге болмайды."},
            {"num": 3, "points": 5, "is_true": False, "text": "3-жол компиляцияланады, себебі ozgert() — дана әдісі, ал дана әдісі өз класының статикалық өрістерінің (static variable) мәнін өзгерте алады.", "explanation": "Дұрыс емес. MAX_SANY — static final тұрақтысы; final айнымалының мәнін еш жерде өзгертуге болмайды (compile error)."},
            {"num": 4, "points": 5, "is_true": True, "text": "4-жол компиляцияланбайды, себебі k параметрі final деп белгіленген, сондықтан әдіс ішінде оған жаңа мән беруге болмайды.", "explanation": "Дұрыс. final параметрге қайта мән беруге тыйым салынған."},
            {"num": 5, "points": 4, "is_true": False, "text": "5-жол компиляцияланбайды, себебі ulgai() — статикалық әдіс, ал статикалық әдісті тек класс атымен (Dukken.ulgai(3)) шақыруға болады.", "explanation": "Дұрыс емес. Статикалық әдісті объектіге сілтеме (d.ulgai(3)) арқылы да шақыруға болады (компиляцияланады, бірақ класс атымен шақырған дұрыс стиль)."},
        ],
    },
    {
        "id": "J10-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Kitaphana.java", "content": """class Kitap {
  static final int MAX_BET;
  final int bet;
  final String avtor = "Abai";
  static { MAX_BET = 900; }                    // 1-жол
  Kitap(int b) { bet = b; }                    // 2-жол
  final void oqu() { System.out.println(avtor + " " + bet + "/" + MAX_BET); }
  void jabu() { System.out.println("kitap jabyldy"); }
}
final class Oqulyq extends Kitap {
  Oqulyq() { super(120); }
  void jabu() { System.out.println("oqulyq jabyldy"); } // 3-жол
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "static блогын (static initializer) өшіріп, 1-жолды (MAX_BET = 900;) Kitap конструкторына ауыстырсақ, код компиляцияланады, себебі final өріске конструкторда мән беруге болады.", "explanation": "Дұрыс емес. MAX_BET — static final өріс! Статикалық final өріске тек жариялау кезінде немесе static { } блогында мән беріледі, конструкторда беруге болмайды."},
            {"num": 2, "points": 5, "is_true": True, "text": "2-жолды конструктордан өшіріп, оның орнына oqu() әдісінің басына bet = 10; жолын жазсақ, код компиляцияланбайды, себебі final дана айнымалысына (instance variable) мән тек жариялау кезінде немесе конструкторда берілуі мүмкін.", "explanation": "Дұрыс. Қарапайым әдіс ішінде final өрісті инициализациялауға болмайды."},
            {"num": 3, "points": 5, "is_true": True, "text": "Oqulyq класына void oqu() { System.out.println(\"oqulyq\"); } әдісін қоссақ, код компиляцияланбайды, себебі Kitap класындағы oqu() — final әдіс, оны қайта анықтауға (overriding) болмайды.", "explanation": "Дұрыс. final әдісті туынды класта қайта анықтау мүмкін емес."},
            {"num": 4, "points": 5, "is_true": False, "text": "3-жол компиляцияланбайды, себебі Oqulyq — final класс, ал final кластың әдістері базалық кластың (superclass) әдістерін қайта анықтай алмайды.", "explanation": "Дұрыс емес. final класс мұрагерлікке (кеңейтуге) тыйым салады, бірақ өзі базалық класстан мұра алып, оның final емес әдістерін (jabu()) қайта анықтай алады."},
            {"num": 5, "points": 4, "is_true": True, "text": "Кодқа class Anyqtamalyq extends Oqulyq { } класын қоссақ, код компиляцияланбайды, себебі final класты кеңейтуге (extend), яғни одан туынды класс (subclass) жасауға болмайды.", "explanation": "Дұрыс. final кластан туынды класс жасауға болмайды."},
        ],
    },
    {
        "id": "J10-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Qorap.java", "content": """import java.util.ArrayList;
public class Qorap {
  private Integer sany;
  private int salmaq;
  public Integer ekiEse(int x) { return x * 2; } // 1-жол
  public void qos(Integer a) { salmaq = salmaq + a; }
  public void go() {
    ArrayList<Integer> tizim = new ArrayList<Integer>();
    tizim.add(salmaq);
    qos(7);                                    // 2-жол
    Integer k = ekiEse(salmaq);
    k++;                                       // 3-жол
    System.out.println(salmaq + " " + k + " " + tizim.get(0));
    salmaq = sany;                             // 4-жол
    System.out.println(salmaq);
  }
  public static void main(String[] args) { new Qorap().go(); }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Код компиляцияланады, бірақ 4-жолда бағдарлама NullPointerException-мен құлайды, себебі sany — Integer типті өріс, оның әдепкі мәні null, ал null мәнін int-ке айналдыру мүмкін емес.", "explanation": "Дұрыс. sany = null кезінде автоораудан шығару (unboxing) NullPointerException береді."},
            {"num": 2, "points": 5, "is_true": False, "text": "1-жол компиляцияланбайды, себебі ekiEse() әдісі Integer қайтаруы керек, ал x * 2 өрнегі int типті.", "explanation": "Дұрыс емес. Автоорау (autoboxing) int нәтижесін автоматты түрде Integer объектісіне айналдырады."},
            {"num": 3, "points": 5, "is_true": False, "text": "3-жол компиляцияланбайды, себебі ++ операторы тек примитив типтерге қолданылады, ал k — Integer объектісіне сілтеме.", "explanation": "Дұрыс емес. Java 5-тен бастап k++ кезінде k авто-ашылып (unboxing), 1 қосылып, қайтадан Integer-ге оралады (autoboxing)."},
            {"num": 4, "points": 5, "is_true": True, "text": "2-жол компиляцияланады, себебі qos() әдісінің параметрі Integer болса да, оған int мәнін беруге болады: компилятор 7-ні Integer объектісіне автоматты түрде орайды (autoboxing).", "explanation": "Дұрыс. Бұл autoboxing ережесі."},
            {"num": 5, "points": 4, "is_true": False, "text": "Екі жердегі ArrayList<Integer> жазуын ArrayList<int> деп өзгертсек, код компиляцияланады, себебі ArrayList-ке int мәндерін салуға болады.", "explanation": "Дұрыс емес. Генериктерде (ArrayList<...>) тек сілтемелік типтер (Integer) ғана бола алады, примитивтер (int) жазуға болмайды."},
        ],
    },
    {
        "id": "J10-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Uy.java", "content": """class Ata {
  static int sany;
  int jas;
  static { sany = 3; }
  Ata(int j) { jas = j; sany = sany + 1; }
}
class Bala extends Ata {
  static int kod;
  int boy;
  static { kod = Ata.sany * 2; }
  Bala(int b) { super(b + 1); boy = b * kod; kod = kod + 1; }
}
public class Uy {
  public static void main(String[] args) {
    Bala b = new Bala(2);
    Ata a = new Ata(5);
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді және статикалық өрістер"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "(Ata static блогы ішінде) sany = 3;", "expected": ["Ata static блогы: — / main(): —", "Статикалық өрістер: Ata.sany=3"]},
            {"num": 2, "code": "(Bala static блогы ішінде) kod = Ata.sany * 2;", "expected": ["Bala static блогы: — / main(): —", "Статикалық өрістер: Ata.sany=3, Bala.kod=6"]},
            {"num": 3, "code": "(Ata(…) ішінде) jas = j;", "expected": ["Ata(): j=3 / Bala(): b=2 / main(): —", "1 Bala объекті (jas=3, boy=0); Статикалық өрістер: Ata.sany=3, Bala.kod=6"]},
            {"num": 4, "code": "(Ata(…) ішінде) sany = sany + 1;", "expected": ["Ata(): j=3 / Bala(): b=2 / main(): —", "1 Bala (jas=3, boy=0); Статикалық өрістер: Ata.sany=4, Bala.kod=6"]},
            {"num": 5, "code": "(Bala(…) ішінде) boy = b * kod;", "expected": ["Bala(): b=2 / main(): —", "1 Bala (jas=3, boy=12); Статикалық өрістер: Ata.sany=4, Bala.kod=6"]},
            {"num": 6, "code": "(Bala(…) ішінде) kod = kod + 1;", "expected": ["Bala(): b=2 / main(): —", "1 Bala (jas=3, boy=12); Статикалық өрістер: Ata.sany=4, Bala.kod=7"]},
            {"num": 7, "code": "Bala b = new Bala(2); (қайтқаннан кейін)", "expected": ["main(): b→1", "1 Bala (jas=3, boy=12); Статикалық өрістер: Ata.sany=4, Bala.kod=7"]},
            {"num": 8, "code": "Ata a = new Ata(5);", "expected": ["main(): b→1, a→2", "1 Bala (jas=3, boy=12); 2 Ata (jas=5); Статикалық өрістер: Ata.sany=5, Bala.kod=7"]},
        ],
        "summary": "Алдымен базалық Ata класының static блогы, содан кейін туынды Bala класының static блогы (1 рет қана!) орындалады, тек содан соң конструкторлар жүреді."
    },
    {
        "id": "J10-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Kol.java", "content": """class Qus {
  int salmaq;
  static int sany;
  Qus(int s) { salmaq = s; sany++; }
}
public class Kol {
  public static void main(String[] args) {
    Qus q1 = new Qus(3);
    Qus q2 = new Qus(5);
    int k = q1.sany;
    q1 = q2;
    Qus q3 = new Qus(q1.salmaq + 1);
    k = q1.sany + q3.sany;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді және статикалық өрістер"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Qus q1 = new Qus(3);", "expected": ["main(): q1→1", "1 Qus (salmaq=3); Статикалық өрістер: Qus.sany=1"]},
            {"num": 2, "code": "(Qus(…) ішінде) salmaq = s;", "expected": ["Qus(): s=5 / main(): q1→1", "1 Qus (salmaq=3); 2 Qus (salmaq=5); Статикалық өрістер: Qus.sany=1"]},
            {"num": 3, "code": "(Qus(…) ішінде) sany++;", "expected": ["Qus(): s=5 / main(): q1→1", "1 Qus (salmaq=3); 2 Qus (salmaq=5); Статикалық өрістер: Qus.sany=2"]},
            {"num": 4, "code": "Qus q2 = new Qus(5); (қайтқаннан кейін)", "expected": ["main(): q1→1, q2→2", "1 Qus (salmaq=3); 2 Qus (salmaq=5); Статикалық өрістер: Qus.sany=2"]},
            {"num": 5, "code": "int k = q1.sany;", "expected": ["main(): q1→1, q2→2, k=2", "1 Qus (salmaq=3); 2 Qus (salmaq=5); Статикалық өрістер: Qus.sany=2"]},
            {"num": 6, "code": "q1 = q2;", "expected": ["main(): q1→2, q2→2, k=2", "1 Qus (salmaq=3) — GC кандидаты; 2 Qus (salmaq=5); Статикалық өрістер: Qus.sany=2"]},
            {"num": 7, "code": "Qus q3 = new Qus(q1.salmaq + 1);", "expected": ["main(): q1→2, q2→2, k=2, q3→3", "1 Qus (salmaq=3) — GC; 2 Qus (salmaq=5); 3 Qus (salmaq=6); Статикалық өрістер: Qus.sany=3"]},
            {"num": 8, "code": "k = q1.sany + q3.sany;", "expected": ["main(): q1→2, q2→2, k=6, q3→3", "1 Qus (salmaq=3) — GC; 2 Qus (salmaq=5); 3 Qus (salmaq=6); Статикалық өрістер: Qus.sany=3"]},
        ],
        "summary": "sany — статикалық өріс, барлық Qus объектілеріне ортақ! 8-жолда q1.sany да, q3.sany да Qus.sany = 3 мәнін оқиды, сондықтан k = 3 + 3 = 6."
    },
    {
        "id": "J10-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Oiyn.java", "content": """class Oiynshy {
  static int sany;
  static Oiynshy songy;
  int nomer;
  Oiynshy() { nomer = ++sany; songy = this; }
}
public class Oiyn {
  public static void main(String[] args) {
    int bas = Oiynshy.sany;
    Oiynshy o = new Oiynshy();
    o = new Oiynshy();
    o = null;
    int k = Oiynshy.songy.nomer;
    Oiynshy.songy = null;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді және статикалық өрістер"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int bas = Oiynshy.sany;", "expected": ["main(): bas=0", "Статикалық өрістер: Oiynshy.sany=0, Oiynshy.songy=null"]},
            {"num": 2, "code": "(Oiynshy() ішінде) nomer = ++sany;", "expected": ["Oiynshy(): — / main(): bas=0", "1 Oiynshy (nomer=1); Статикалық өрістер: Oiynshy.sany=1, Oiynshy.songy=null"]},
            {"num": 3, "code": "(Oiynshy() ішінде) songy = this;", "expected": ["Oiynshy(): — / main(): bas=0", "1 Oiynshy (nomer=1); Статикалық өрістер: Oiynshy.sany=1, Oiynshy.songy→1"]},
            {"num": 4, "code": "Oiynshy o = new Oiynshy(); (қайтқаннан кейін)", "expected": ["main(): bas=0, o→1", "1 Oiynshy (nomer=1); Статикалық өрістер: Oiynshy.sany=1, Oiynshy.songy→1"]},
            {"num": 5, "code": "o = new Oiynshy();", "expected": ["main(): bas=0, o→2", "1 Oiynshy (nomer=1) — GC кандидаты; 2 Oiynshy (nomer=2); Статикалық өрістер: Oiynshy.sany=2, Oiynshy.songy→2"]},
            {"num": 6, "code": "o = null;", "expected": ["main(): bas=0, o=null", "1 Oiynshy — GC; 2 Oiynshy (nomer=2); Статикалық өрістер: Oiynshy.sany=2, Oiynshy.songy→2"]},
            {"num": 7, "code": "int k = Oiynshy.songy.nomer;", "expected": ["main(): bas=0, o=null, k=2", "1 Oiynshy — GC; 2 Oiynshy (nomer=2); Статикалық өрістер: Oiynshy.sany=2, Oiynshy.songy→2"]},
            {"num": 8, "code": "Oiynshy.songy = null;", "expected": ["main(): bas=0, o=null, k=2", "1 Oiynshy — GC; 2 Oiynshy (nomer=2) — GC кандидаты; Статикалық өрістер: Oiynshy.sany=2, Oiynshy.songy=null"]},
        ],
        "summary": "6-жолда o=null болғанымен, 2 Oiynshy объектісіне статикалық Oiynshy.songy сілтеп тұр. Тек 8-жолда songy=null болғанда ғана 2-объект GC кандидатына айналады."
    },
    {
        "id": "J10-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "BagaTest.java", "content": """class Baga {
  static int tuzet(float x) {
    int b = Math.round(x);
    int t = Math.min(Math.max(b, 0), 100);
    if (t != b) { System.out.println("shekteldi: " + b + " -> " + t); }
    return t;
  }
}"""},
        ],
        "requirement": "x ең жақын бүтін санға дөңгелектенеді; бөлшек бөлігі дәл 0.5 болса, нөлден алыс жаққа (модулі бойынша үлкенге) дөңгелектенеді. Баға [0; 100] аралығына шектеледі; шектелсе «shekteldi: Б -> Ш» шығады. Соңында «baga = …».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Java-дағы Math.round(float) теріс сандарда .5-ті нөлден алыс жаққа ЕМЕС, +шексіздікке қарай (floor(x + 0.5)) дөңгелектейді! Мысалы, Math.round(-0.5F) == 0 (талап бойынша -1 болып «shekteldi: -1 -> 0» шығуы керек еді!), ал Math.round(-1.5F) == -1 (талап бойынша -2 -> 0!).",
        "scenarios": [
            {"num": 1, "input": "x = 75.5F", "expected": "baga = 76", "checks": "Оң .5 дөңгелектеуін (75.5 -> 76) және аралық ішінде shekteldi шықпауын тексереді."},
            {"num": 2, "input": "x = 100.4F", "expected": "baga = 100", "checks": "100.4 -> 100 шекарасына дәл түсіп, шектеу хабарламасы шықпайтынын тексереді."},
            {"num": 3, "input": "x = 100.5F", "expected": "shekteldi: 101 -> 100\nbaga = 100", "checks": "Жоғарғы шектен асуды (101 -> 100) тексереді."},
            {"num": 4, "input": "x = -0.5F (немесе -1.5F)", "expected": "Талап (-0.5F): shekteldi: -1 -> 0\\nbaga = 0.\nНақты (-0.5F): тек «baga = 0» (shekteldi жоқ — ҚАТЕ!).", "checks": "Math.round(-0.5F) == 0 беретінін, теріс .5 нөлден алысқа (-1-ге) дөңгелектенбейтінін анықтайды."},
        ],
        "defense": "1) Math.round(x) формуласы (int) Math.floor(x + 0.5f) сияқты жұмыс істейді, сондықтан -0.5F -> 0, -1.5F -> -1 береді.\n2) Талап бойынша нөлден алысқа дөңгелектеу (round half away from zero) теріс .5 сандарында орындалмайды."
    },
    {
        "id": "J10-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "BaptauTest.java", "content": """class Baptau {
  static void ornat(String dengei, String qosuly) {
    int d = Integer.parseInt(dengei);
    boolean q = Boolean.parseBoolean(qosuly);
    if (!q) { System.out.println("dybys oshik"); }
    else if (d >= 1 && d <= 10) { System.out.println("dybys: " + d); }
    else { System.out.println("qate dengei: " + d); }
  }
}"""},
        ],
        "requirement": "dengei бүтін сан болмаса — NumberFormatException. qosuly «true» (кез келген регистр), «1» немесе «иә» болса — қосулы; басқасы — өшік («dybys oshik»). Қосулы болса: 1..10 — «dybys: D», әйтпесе «qate dengei: D».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «Boolean.parseBoolean(qosuly)» тек «true» сөзін (регистрге қарамай) ғана true деп таниды! Ал «1» және «иә» мәндерін ол false деп қайтарып, дыбыс қосулы болса да «dybys oshik» шығарады!",
        "scenarios": [
            {"num": 1, "input": "dengei = \"10\", qosuly = \"TRUE\"", "expected": "dybys: 10", "checks": "TRUE регистрін және 1..10 жоғарғы шекарасын тексереді."},
            {"num": 2, "input": "dengei = \"0\", qosuly = \"true\"", "expected": "qate dengei: 0", "checks": "Қосулы күйде деңгей шектен тыс (0) болғандағы тармақты тексереді."},
            {"num": 3, "input": "dengei = \"abc\", qosuly = \"false\"", "expected": "NumberFormatException ерекше жағдайымен құлайды", "checks": "Integer.parseInt() жарамсыз жолда NumberFormatException лақтыруын тексереді (талапқа сай)."},
            {"num": 4, "input": "dengei = \"5\", qosuly = \"1\" (немесе \"иә\")", "expected": "Талап: «dybys: 5».\nНақты: «dybys oshik» (ҚАТЕ!).", "checks": "Boolean.parseBoolean() «1» мен «иә» жолдарын false деп оқитын қатені ұстайды."},
        ],
        "defense": "1) Boolean.parseBoolean() тек \"true\" (ignore case) үшін true береді.\n2) \"1\" және \"иә\" мәндерін қолдау үшін қосымша шарт жазу керек: \"true\".equalsIgnoreCase(qosuly) || \"1\".equals(qosuly) || \"иә\".equalsIgnoreCase(qosuly)."
    },
    {
        "id": "J10-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 10,
        "chapter_title": "10-тарау: Numbers Matter",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "OrynTest.java", "content": """class Oryn {
  static final int SHEK = 3;
  int sany = 0;                    // жасалған Oryn объектілерінің саны
  boolean ruqsat;
  Oryn() {
    sany++;
    ruqsat = boluMumkin(sany);
  }
  static boolean boluMumkin(int s) { return s <= SHEK; }
}"""},
        ],
        "requirement": "Барлығы SHEK = 3 орын бар: алғашқы 3 Oryn объектісі орын алады (ruqsat = true), одан кейінгілері алмайды («i-oryn: shek tolyp qaldy»). Соңында «qabyldandy: K».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «int sany = 0;» өрісі static ЕМЕС! Сондықтан әр жаңа Oryn объектісінде sany 0-ден басталып 1 болады да, 1 <= 3 әрқашан true болады! n > 3 кезінде де бәрі қабылданып кетеді!",
        "scenarios": [
            {"num": 1, "input": "n = 0", "expected": "qabyldandy: 0", "checks": "Шекара (0 объект): цикл орындалмайтынын тексереді."},
            {"num": 2, "input": "n = 3", "expected": "qabyldandy: 3", "checks": "Шекара (дәл 3 объект): барлық орын толуын тексереді (бұл кезде қате білінбейді)."},
            {"num": 3, "input": "n = 4", "expected": "Талап: «4-oryn: shek tolyp qaldy\\nqabyldandy: 3».\nНақты: «qabyldandy: 4» (ҚАТЕ!).", "checks": "sany static болмағандықтан 4-ші объект те ruqsat=true алатын қатені ұстайды."},
            {"num": 4, "input": "n = 5", "expected": "Талап: «4-oryn: ...», «5-oryn: ...», «qabyldandy: 3».\nНақты: «qabyldandy: 5» (ҚАТЕ!).", "checks": "Бірнеше артық объект құрылғанда шек мүлде жұмыс істемейтінін дәлелдейді."},
        ],
        "defense": "1) Объектілердің жалпы санын санау үшін sany өрісі «static int sany = 0;» болуы тиіс.\n2) Дана айнымалысы әр объектіде 0-ден басталатындықтан sany үнемі 1 болып қалады."
    },

    # ==================== 11-ТАРАУ ====================
    {
        "id": "J11-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Kitaphana.java", "content": """class Kitap implements Comparable<Kitap> {
  private String atau, avtor;
  Kitap(String atau, String avtor) { this.atau = atau; this.avtor = avtor; }
  public String getAtau() { return atau; }
  public String getAvtor() { return avtor; }
  public int compareTo(Kitap k) { return atau.compareTo(k.getAtau()); }
  public String toString() { return atau; }
}
class AvtorCompare implements Comparator<Kitap> {
  public int compare(Kitap bir, Kitap eki) { return bir.getAvtor().compareTo(eki.getAvtor()); }
}
// main: Collections.sort(tizim); // 1-жол
//       tizim.sort(ac);          // 2-жол"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "Kitap класының жариялауынан «implements Comparable<Kitap>» бөлігін өшірсек (compareTo() әдісі класта қалады), 1-жол компиляцияланбайды, себебі Collections.sort(tizim) тек Comparable интерфейсін іске асыратын (implements) элементтердің тізімін қабылдайды.", "explanation": "Дұрыс. Тек compareTo() әдісінің болуы жеткіліксіз — класс Comparable<Kitap> интерфейсін ресми іске асыруы тиіс."},
            {"num": 2, "points": 5, "is_true": False, "text": "2-жол орындалғанда кітаптарды салыстыру үшін Kitap класының compareTo() әдісі шақырылады, себебі Kitap Comparable интерфейсін іске асырады.", "explanation": "Дұрыс емес. tizim.sort(ac) шақыруына сыртқы салыстырғыш (Comparator) берілген, сондықтан AvtorCompare.compare() әдісі шақырылады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Kitap класынан «implements Comparable<Kitap>» бөлігін де, compareTo() әдісін де өшіріп, 1-жолды алып тастасақ, 2-жол компиляцияланбайды, себебі тізімді сұрыптау үшін оның элементтері Comparable болуы керек.", "explanation": "Дұрыс емес. Comparator берілгенде (tizim.sort(ac)) элементтердің Comparable болуы МІНДЕТТІ ЕМЕС."},
            {"num": 4, "points": 5, "is_true": True, "text": "AvtorCompare жариялауындағы Comparator<Kitap> жазуын Comparator<String> деп өзгертсек (compare(Kitap bir, Kitap eki) әдісі өзгеріссіз қалады), код компиляцияланбайды, себебі салыстырғыштың (Comparator) compare() әдісі Comparator<T> жазуындағы T типті екі параметр қабылдауы керек.", "explanation": "Дұрыс. Comparator<String> compare(String, String) әдісін талап етеді."},
            {"num": 5, "points": 4, "is_true": True, "text": "1-жолдың алдына tizim.add(\"Ulpan\"); жолын қоссақ, код компиляцияланбайды, себебі tizim — List<Kitap>, ал генериктер (generics) оған тек Kitap объектілерін салуға рұқсат береді.", "explanation": "Дұрыс. Типтік қауіпсіздік (type safety) String қосуға жол бермейді."},
        ],
    },
    {
        "id": "J11-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Synyp.java", "content": """class Oqushy {
  private int id; private String aty;
  Oqushy(int id, String aty) { this.id = id; this.aty = aty; }
  public int getId() { return id; }
  public boolean equals(Object o) { Oqushy basqa = (Oqushy) o; return id == basqa.getId(); }
  public int hashCode() { return id % 10; }
  public String toString() { return aty; }
}
// tizim: (12,"Asel"), (25,"Bolat"), (12,"Aset"), (22,"Dana"), (25,"Bolat")
// Set<Oqushy> jiyn = new HashSet<>(tizim);"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол «5 3» шығарады, себебі HashSet жиыны (Set) қайталанатын (duplicate) объектіні — hashCode() мәні бірдей және equals() true қайтаратын объектіні — қайта қоспайды.", "explanation": "Дұрыс. 12, 25, 22 id-лері бойынша 3 бірегей оқушы қалады (tizim.size()=5, jiyn.size()=3)."},
            {"num": 2, "points": 5, "is_true": False, "text": "Oqushy класынан hashCode() әдісін өшірсек (equals() қалады), 1-жол бәрібір «5 3» шығарады, себебі HashSet қайталануды тек equals() арқылы тексереді.", "explanation": "Дұрыс емес. HashSet алдымен hashCode() тексереді! hashCode() өшірілсе, Object.hashCode() әр объектіге әртүрлі хэш береді де, «5 5» шығады."},
            {"num": 3, "points": 5, "is_true": False, "text": "2-жол true шығарады, себебі a мен b-ның id мәндері бірдей (12), ал Oqushy класында equals() әдісі id бойынша қайта анықталған (overriding).", "explanation": "Дұрыс емес. 2-жолда «a == b» жазылған! == операторы объектілердің сілтемесін (жадыдағы орнын) салыстырады — a мен b екі бөлек объект болғандықтан false шығады."},
            {"num": 4, "points": 5, "is_true": True, "text": "4-жол true шығарады, бірақ бұдан a мен c тең деген қорытынды шықпайды: a.equals(c) false қайтарады, сондықтан jiyn жиынында олар екі бөлек элемент.", "explanation": "Дұрыс. 12 % 10 == 22 % 10 == 2 (хэш-коллизия), бірақ equals() 12 != 22 -> false береді."},
            {"num": 5, "points": 4, "is_true": False, "text": "5-жол true шығарады, себебі «Erlan» есімді оқушы jiyn жиынында жоқ.", "explanation": "Дұрыс емес. Жаңа оқушының id = 22, ал жиында id = 22 («Dana») бар! hashCode() (2) да, equals() (22==22 -> true) та сәйкес келетіндіктен, add() false қайтарады."},
        ],
    },
    {
        "id": "J11-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Parking.java", "content": """interface Kolik { void jur(); }
class Avtobus implements Kolik { public void jur() { System.out.println("avtobus jurdi"); } }
public class Parking {
  public void go() {
    List<Avtobus> avtobustar = new ArrayList<>();
    avtobustar.add(new Avtobus()); avtobustar.add(new Avtobus());
    tekser(avtobustar);                                    // 1-жол
    List<Avtobus> dayar = tazala(avtobustar);              // 2-жол
    System.out.println(dayar.size());
  }
  public void tekser(List<? extends Kolik> kolikter) {     // 3-жол
    for (Kolik k : kolikter) { k.jur(); }                  // 4-жол
  }
  public <T extends Kolik> List<T> tazala(List<T> tizim) { // 5-жол
    List<T> natije = new ArrayList<>();
    for (T k : tizim) { natije.add(k); }
    return natije;
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "3-жолдағы параметрді List<Kolik> kolikter деп өзгертсек, 1-жол компиляцияланады, себебі Avtobus Kolik интерфейсін іске асырады (implements), яғни Avtobus IS-A Kolik.", "explanation": "Дұрыс емес. Java-да генериктер инвариантты: List<Avtobus> типі List<Kolik> болып саналмайды — 1-жол компиляцияланбайды."},
            {"num": 2, "points": 5, "is_true": False, "text": "tekser() әдісінің соңына kolikter.add(new Avtobus()); жолын қоссақ, код компиляцияланады, себебі 1-жолда tekser()-ге шынымен Avtobus тізімі беріледі.", "explanation": "Дұрыс емес. List<? extends Kolik> ішіне жаңа элемент қосуға (add) тыйым салынған (себебі оған List<Poiyz> та берілуі мүмкін!)."},
            {"num": 3, "points": 5, "is_true": True, "text": "2-жол компиляцияланады, себебі tazala(avtobustar) шақыруында T = Avtobus болады, сондықтан әдіс List<Avtobus> қайтарады.", "explanation": "Дұрыс. Генерик әдіс T типін аргументтен (Avtobus) автоматты шығарады."},
            {"num": 4, "points": 5, "is_true": False, "text": "Kolik — класс емес, интерфейс, сондықтан 5-жолда <T extends Kolik> орнына <T implements Kolik> деп жазу керек; қазіргі түрінде 5-жол компиляцияланбайды.", "explanation": "Дұрыс емес. Генерик шектеулерінде (bounds) класс үшін де, интерфейс үшін де ТЕК «extends» сөзі қолданылады."},
            {"num": 5, "points": 4, "is_true": True, "text": "4-жол компиляцияланады, себебі қойылмалы таңбасы (wildcard) бар тізімнің элементтерін Kolik ретінде оқып, олардың әдістерін шақыруға болады; бағдарлама «avtobus jurdi» жолын екі рет, содан кейін 2 шығарады.", "explanation": "Дұрыс. List<? extends Kolik> элементтерін оқуға болады және олар кем дегенде Kolik типіне жатады."},
        ],
    },
    {
        "id": "J11-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Ozender.java", "content": """class Ozen {
  String aty; int uzyndyq;
  Ozen(String aty, int uzyndyq) { this.aty = aty; this.uzyndyq = uzyndyq; }
  public String toString() { return aty + " " + uzyndyq; }
}
// main төмендегі кестеде"""},
        ],
        "table_headers": ["№", "Код", "Коллекция мазмұны", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "List<Ozen> ozender = new ArrayList<>();", "expected": ["ozender: бос", "—"]},
            {"num": 2, "code": "ozender.add(new Ozen(\"Oral\", 2428));", "expected": ["ozender: [Oral 2428]", "true"]},
            {"num": 3, "code": "ozender.add(new Ozen(\"Esil\", 2450));", "expected": ["ozender: [Oral 2428, Esil 2450]", "true"]},
            {"num": 4, "code": "ozender.add(new Ozen(\"Ile\", 1439));", "expected": ["ozender: [Oral 2428, Esil 2450, Ile 1439]", "true"]},
            {"num": 5, "code": "ozender.sort((o1, o2) -> o1.aty.compareTo(o2.aty));", "expected": ["ozender: [Esil 2450, Ile 1439, Oral 2428]", "—"]},
            {"num": 6, "code": "ozender.sort((o1, o2) -> o1.uzyndyq - o2.uzyndyq);", "expected": ["ozender: [Ile 1439, Oral 2428, Esil 2450]", "—"]},
            {"num": 7, "code": "ozender.sort((o1, o2) -> o2.aty.compareTo(o1.aty));", "expected": ["ozender: [Oral 2428, Ile 1439, Esil 2450]", "—"]},
            {"num": 8, "code": "System.out.println(ozender);", "expected": ["өзгеріссіз ([Oral 2428, Ile 1439, Esil 2450])", "[Oral 2428, Ile 1439, Esil 2450]"]},
        ],
        "summary": "5-жол аты бойынша өсу (Esil < Ile < Oral), 6-жол ұзындық бойынша өсу (1439 < 2428 < 2450), 7-жол o2.compareTo(o1) арқылы аты бойынша кему ретімен (Oral > Ile > Esil) сұрыптайды."
    },
    {
        "id": "J11-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Soreler.java", "content": """class Kitap {
  String ataua; int bet;
  Kitap(String ataua, int bet) { this.ataua = ataua; this.bet = bet; }
  public String toString() { return ataua + " (" + bet + ")"; }
}"""},
        ],
        "table_headers": ["№", "Код", "Коллекция мазмұны", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Set<Kitap> sore = new TreeSet<>((k1, k2) -> k1.bet - k2.bet);", "expected": ["sore: бос", "—"]},
            {"num": 2, "code": "sore.add(new Kitap(\"Abai joly\", 320));", "expected": ["sore: [Abai joly (320)]", "true"]},
            {"num": 3, "code": "sore.add(new Kitap(\"Kokserek\", 96));", "expected": ["sore: [Kokserek (96), Abai joly (320)]", "true"]},
            {"num": 4, "code": "sore.add(new Kitap(\"Qan men ter\", 320));", "expected": ["өзгеріссіз ([Kokserek (96), Abai joly (320)])", "false (320 - 320 = 0, қосылмайды)"]},
            {"num": 5, "code": "sore.add(new Kitap(\"Kokserek\", 150));", "expected": ["sore: [Kokserek (96), Kokserek (150), Abai joly (320)]", "true"]},
            {"num": 6, "code": "sore.add(new Kitap(\"Abai\", 100));", "expected": ["sore: [Kokserek (96), Abai (100), Kokserek (150), Abai joly (320)]", "true"]},
            {"num": 7, "code": "System.out.println(sore.size());", "expected": ["өзгеріссіз", "4"]},
            {"num": 8, "code": "Set<String> ataular = new TreeSet<>(List.of(\"Kokserek\", \"Abai joly\", \"Abai\", \"Kokserek\"));", "expected": ["sore: [Kokserek (96), Abai (100), Kokserek (150), Abai joly (320)]; ataular: [Abai, Abai joly, Kokserek]", "—"]},
        ],
        "summary": "4-жолда TreeSet салыстырғышы тек bet бойынша 0 қайтарғандықтан «Qan men ter (320)» қосылмайды (false). 8-жолда String-тер әліпби ретімен сұрыпталып, дубликат «Kokserek» жойылады."
    },
    {
        "id": "J11-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Upailar.java", "content": """import java.util.*;
public class Upailar {
  public static void main(String[] args) {
    /* 8 жол кестеде */
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Коллекция мазмұны", "Шығыс немесе нәтиже"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Map<String, Integer> upailar = new HashMap<>();", "expected": ["upailar: бос", "—"]},
            {"num": 2, "code": "upailar.put(\"Aruzhan\", 42);", "expected": ["upailar: {Aruzhan=42} (ретсіз)", "null (бұрынғы мән болған жоқ)"]},
            {"num": 3, "code": "upailar.put(\"Bolat\", 35);", "expected": ["upailar: {Aruzhan=42, Bolat=35} (ретсіз)", "null"]},
            {"num": 4, "code": "upailar.put(\"Aruzhan\", 50);", "expected": ["upailar: {Aruzhan=50, Bolat=35} (ретсіз)", "42 (ескі мәнді қайтарады)"]},
            {"num": 5, "code": "System.out.println(upailar.get(\"Dana\"));", "expected": ["өзгеріссіз", "null"]},
            {"num": 6, "code": "System.out.println(upailar.size());", "expected": ["өзгеріссіз", "2"]},
            {"num": 7, "code": "Map<String, Integer> turaqty = Map.of(\"Erlan\", 10, \"Gulnar\", 20);", "expected": ["upailar: {Aruzhan=50, Bolat=35} (ретсіз); turaqty: {Erlan=10, Gulnar=20} (ретсіз)", "—"]},
            {"num": 8, "code": "turaqty.put(\"Erlan\", 15);", "expected": ["өзгеріссіз", "бағдарлама тоқтайды: UnsupportedOperationException"]},
        ],
        "summary": "HashMap.put() бар кілтті жаңартса ескі мәнді (42) қайтарады. Map.of() өзгертуге болмайтын (immutable) сөздік жасайды, сондықтан put() UnsupportedOperationException береді."
    },
    {
        "id": "J11-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "SynypTest.java", "content": """class Oqushy {
  int id; String aty;
  Oqushy(int id, String aty) { this.id = id; this.aty = aty; }
  public boolean equals(Object o) { Oqushy basqa = (Oqushy) o; return id == basqa.id; }
  public int hashCode() { return aty.hashCode(); }
}
class Synyp {
  static int unikal(List<Oqushy> tizim) {
    Set<Oqushy> jiyn = new HashSet<>(tizim);
    return jiyn.size();
  }
}"""},
        ],
        "requirement": "Оқушы id бойынша анықталады: id-і бірдей екі жазба (есімі әртүрлі жазылса да) — бір оқушы; id-і әртүрлі болса (есімі бірдей болса да) — әртүрлі оқушылар. Бағдарлама «unikal: N» шығарады; бос тізім — 0.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: equals() id бойынша салыстырады, ал hashCode() aty.hashCode() қайтарады (equals/hashCode келісімшарты бұзылған)! Бірдей id-лі, бірақ есімі өзгеше екі жазбаның hashCode() мәндері әртүрлі болады да, HashSet оларды бөлек санап жібереді!",
        "scenarios": [
            {"num": 1, "input": "tizim: бос (0 жол)", "expected": "unikal: 0", "checks": "Шекара (бос тізім): 0 қайтаруын тексереді."},
            {"num": 2, "input": "tizim: [1 Asel, 2 Asel]", "expected": "unikal: 2", "checks": "Есімдері бірдей, бірақ id-і әртүрлі оқушылар (хэш-коллизия кезінде equals false -> екеуі де сақталады)."},
            {"num": 3, "input": "tizim: [1 Asel, 1 Asel]", "expected": "unikal: 1", "checks": "Толық қайталанатын жазба (hashCode тең, equals true -> біреуі ғана қалады)."},
            {"num": 4, "input": "tizim: [1 Asel, 1 Assel]", "expected": "Талап: «unikal: 1».\nНақты: «unikal: 2» (ҚАТЕ!).", "checks": "id бірдей, бірақ аты басқа болғанда hashCode() әртүрлі болып HashSet дубликатты ұстамай қалатын қатені анықтайды."},
        ],
        "defense": "1) Java-да equals() тең деп таныған объектілердің hashCode() мәндері МІНДЕТТІ ТҮРДЕ тең болуы тиіс.\n2) Сондықтан hashCode() әдісі «return id;» (немесе Objects.hash(id)) қайтаруы керек еді."
    },
    {
        "id": "J11-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "OinatqyshTest.java", "content": """class Oinatqysh {
  static TreeSet<Kui> rette(List<Kui> tizim) {
    TreeSet<Kui> jiyn = new TreeSet<>((a, b) -> a.bpm - b.bpm);
    jiyn.addAll(tizim);
    return jiyn;
  }
}"""},
        ],
        "requirement": "Күйлер bpm өсу ретімен сұрыпталады. Аты да, bpm-і де бірдей жазбалар — бір күй. Аттары әртүрлі күйлер bpm-дері бірдей болса да жоғалмауы керек; bpm бірдей болса, аты бойынша әліпби ретімен (compareTo) тұрады.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Салыстырғыш «(a, b) -> a.bpm - b.bpm» тек bpm-ді салыстырады! Егер аттары әртүрлі екі күйдің bpm-і бірдей болса (мысалы, Adai 120 және Balbyrauyn 120), Comparator 0 қайтарады да, TreeSet екінші күйді дубликат деп лақтырып тастайды!",
        "scenarios": [
            {"num": 1, "input": "tizim: бос (0 жол)", "expected": "0 []", "checks": "Шекара (бос тізім): бос жиын шығуын тексереді."},
            {"num": 2, "input": "tizim: [Adai 144, Aqqu 72]", "expected": "2 [Aqqu 72, Adai 144]", "checks": "bpm өсу ретімен (72, 144) сұрыпталуын тексереді."},
            {"num": 3, "input": "tizim: [Adai 144, Adai 144]", "expected": "1 [Adai 144]", "checks": "Толық дубликат күйдің жиыннан алынып тасталуын тексереді."},
            {"num": 4, "input": "tizim: [Balbyrauyn 120, Adai 120]", "expected": "Талап: «2 [Adai 120, Balbyrauyn 120]».\nНақты: «1 [Balbyrauyn 120]» (екінші күй жоғалады — ҚАТЕ!).", "checks": "bpm-дері тең, аттары бөлек күйлерде Comparator 0 қайтарып, дерек жоғалатын қатені ұстайды."},
        ],
        "defense": "1) TreeSet теңдікті equals() емес, Comparator-дың 0 қайтаруы арқылы анықтайды.\n2) Дұрыс Comparator: bpm тең болғанда (a.bpm == b.bpm) міндетті түрде a.aty.compareTo(b.aty) қайтаруы тиіс."
    },
    {
        "id": "J11-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 11,
        "chapter_title": "11-тарау: Data Structures",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "KartaTest.java", "content": """class Karta {
  static String engBiik(List<Tau> taular) {
    taular.sort((a, b) -> a.biiktik - b.biiktik);
    return taular.get(0).aty;
  }
}"""},
        ],
        "requirement": "Ең биік таудың атын қайтарады; ең үлкен биіктік бірнеше тауда болса — тізімде бірінші тұрғаны. Бос тізімде IndexOutOfBoundsException-мен құлайды — талапқа сай.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «(a, b) -> a.biiktik - b.biiktik» тізімді ӨСУ ретімен (кішіден үлкенге) сұрыптайды, ал return taular.get(0).aty ең БІРІНШІ элементті — яғни ең АЛАСА тауды қайтарады! (Кему реті «b.biiktik - a.biiktik» болуы керек еді, сонда List.sort тұрақты болғандықтан тең максималдылардың біріншісі 0-орынға келеді).",
        "scenarios": [
            {"num": 1, "input": "taular: бос (0 жол)", "expected": "IndexOutOfBoundsException ерекше жағдайымен құлайды (талапқа сай)", "checks": "Бос тізім шекарасын және талаптағы ерекше жағдайды тексереді."},
            {"num": 2, "input": "taular: [KhanTengri 7010]", "expected": "eng biik: KhanTengri", "checks": "Бір элементті тізім шекарасы (сұрыптау бағыты әсер етпейтін жалғыз дұрыс жағдай)."},
            {"num": 3, "input": "taular: [Alatau 4000, KhanTengri 7010, Belukha 4506]", "expected": "Талап: «eng biik: KhanTengri».\nНақты: «eng biik: Alatau» (ең аласасы — ҚАТЕ!).", "checks": "Өсу ретімен сұрыптау кесірінен ең биік таудың орнына ең аласа тау қайтарылатынын дәлелдейді."},
            {"num": 4, "input": "taular: [Shyn1 5000, Shyn2 5000, Aspan 3000]", "expected": "Талап: «eng biik: Shyn1».\nНақты: «eng biik: Aspan» (ҚАТЕ!).", "checks": "Тең максималды таулармен қатар кіші тау болғанда Aspan 0-орынға шығып кететінін тексереді."},
        ],
        "defense": "1) «a.biiktik - b.biiktik» өсу ретін береді; кему реті үшін «b.biiktik - a.biiktik» (немесе Integer.compare(b.biiktik, a.biiktik)) қажет.\n2) List.sort() тұрақты (stable) сұрыптау болғандықтан, кему ретінде тең максималдылардың біріншісі 0-индексте сақталады."
    },
]

