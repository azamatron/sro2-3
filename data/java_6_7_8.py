"""Java 6–8 тараулар (Using the Java Library, Better Living in Objectville, Serious Polymorphism) — 27 сұрақ."""

QUESTIONS = [
    # ==================== 6-ТАРАУ ====================
    {
        "id": "J06-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Soreler.java", "content": """import java.util.ArrayList;
class Kitap { int bet; }
class Soreler {
  public static void main(String[] args) {
    Kitap k1 = new Kitap();
    Kitap k2 = new Kitap();
    Kitap[] sore = new Kitap[3];
    sore[0] = k1;
    sore[1] = k2;
    ArrayList<Kitap> tizim = new ArrayList<Kitap>();
    tizim.add(k1);
    tizim.add(k2);
    Kitap alyngan = sore[1];                 // A-жол
    sore[1] = null;                          // B-жол
    tizim.remove(1);                         // C-жол
    System.out.println(sore.length + " " + tizim.size());   // D-жол
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "A-жол (Kitap alyngan = sore[1];) k2 объектісін sore массивінен алып тастайды, сондықтан A-жолдан кейін sore[1] бос болады.", "explanation": "Дұрыс емес. Массивтен сілтемені оқу элементті өшірмейді — тек сілтеме көшіріледі. sore[1] B-жол орындалғанша k2-ні көрсете береді."},
            {"num": 2, "points": 5, "is_true": False, "text": "B-жолдан кейін sore.length мәні 2 болады, себебі бір ұяшыққа null меншіктелді.", "explanation": "Дұрыс емес. Массивтің өлшемі тұрақты: null меншіктеу sore.length мәнін өзгертпейді (бәрібір 3 болып қалады)."},
            {"num": 3, "points": 5, "is_true": True, "text": "C-жолдан кейін tizim.size() мәні 1 болады, себебі remove() әдісі (method) элементті ArrayList-тен шынымен алып тастайды және тізім кішірейеді.", "explanation": "Дұрыс. ArrayList динамикалық өлшемді: remove(1) элементті жояды және size() 2-ден 1-ге азаяды."},
            {"num": 4, "points": 5, "is_true": False, "text": "D-жолдағы sore.length орнына sore.size() жазуға болады, себебі массив те объект, сондықтан оның әдістері бар.", "explanation": "Дұрыс емес. Массивтерде size() әдісі жоқ — тек length өрісі бар (sore.length)."},
            {"num": 5, "points": 4, "is_true": True, "text": "tizim.add(k2); жолынан кейін tizim.add(\"Abai\"); жолын қоссақ, код компиляцияланбайды, себебі ArrayList<Kitap> тек Kitap типті объектілерді қабылдайды.", "explanation": "Дұрыс. Генерик ArrayList<Kitap> ішіне String қосу компиляция қатесін береді."},
        ],
    },
    {
        "id": "J06-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "TizimMagnit.java", "content": """import java.util.ArrayList;
class TizimMagnit {
  public static void main(String[] args) {
    ArrayList<String> t = new ArrayList<String>();
    t.add("alma");
    t.add("anar");
    t.add(0, "banan");                       // 1-жол
    t.add("shie");
    t.remove(1);                             // 2-жол
    int i = t.indexOf("alma");               // 3-жол
    boolean bar = t.contains("anar");
    if (t.indexOf("shie") != 2) {            // 4-жол
      t.add(2, "juzim");
    }
    korset(t);
  }
  static void korset(ArrayList<String> list) {
    for (String e : list) { System.out.print(e + " "); }
    System.out.println();
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол (t.add(0, \"banan\")) «banan» элементін тізімнің басына қояды да, бұрынғы элементтерді бір орынға ығыстырады, сондықтан 1-жолдан кейін t.get(1) «alma» қайтарады.", "explanation": "Дұрыс. 1-жолдан кейін тізім: [\"banan\", \"alma\", \"anar\"], сондықтан 1-индексте \"alma\" тұр."},
            {"num": 2, "points": 5, "is_true": False, "text": "2-жол (t.remove(1)) тізімнен «banan» элементін өшіреді, себебі ол тізімдегі бірінші элемент.", "explanation": "Дұрыс емес. Индекстер 0-ден басталады! \"banan\" 0-индексте, ал 1-индексте \"alma\" тұр — remove(1) \"alma\"-ны өшіреді."},
            {"num": 3, "points": 5, "is_true": False, "text": "3-жол орындалғанда бағдарлама қатемен (exception) тоқтайды, себебі «alma» бұл кезде тізімде жоқ.", "explanation": "Дұрыс емес. indexOf() элементті таппаса, ерекше жағдай тудырмайды — ол -1 мәнін қайтарады."},
            {"num": 4, "points": 5, "is_true": True, "text": "4-жолдағы if денесі орындалмайды, себебі осы сәтте «shie» элементінің индексі 2-ге тең.", "explanation": "Дұрыс. 2-жолдан кейін тізім [\"banan\", \"anar\", \"shie\"], сондықтан \"shie\" индексі 2 (2 != 2 false)."},
            {"num": 5, "points": 4, "is_true": True, "text": "bar айнымалысының мәні true болады, себебі «anar» элементі тізімде бар.", "explanation": "Дұрыс. \"anar\" тізімде болғандықтан contains(\"anar\") true қайтарады."},
        ],
    },
    {
        "id": "J06-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Dukan.java", "content": """class Kamera {
  int zoom;
  boolean jaramdy() { return zoom >= 3 && zoom <= 8; }
}
public class Dukan {
  java.util.ArrayList<Kamera> sore = new java.util.ArrayList<Kamera>();   // 1-жол
  boolean tekser(Kamera k) {
    if (k != null && k.jaramdy()) {          // 2-жол
      return true;
    }
    return false;
  }
  public static void main(String[] args) {
    Dukan d = new Dukan();
    Kamera bos = null;
    System.out.println(d.tekser(bos));       // 3-жол
    String atau = "Kodak";                   // 4-жол
    System.out.println(atau);
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол import java.util.ArrayList; жолынсыз компиляцияланады, себебі класс толық атымен (full name) — java.util.ArrayList — жазылған.", "explanation": "Дұрыс. Толық пакет атауымен жазғанда import қажет емес."},
            {"num": 2, "points": 5, "is_true": False, "text": "Файлдың басына import java.util.ArrayList; қоссақ, Dukan.class файлы үлкейеді, себебі import ArrayList класының кодын біздің класқа қосады.", "explanation": "Дұрыс емес. import тек компиляторға қысқа атауды түсінуге көмектеседі, ол байт-кодқа ешқандай код қоспайды."},
            {"num": 3, "points": 5, "is_true": True, "text": "3-жол false шығарады және NullPointerException болмайды, себебі && операторы сол жағы false болса, оң жағын (k.jaramdy()) тексермейді.", "explanation": "Дұрыс. && — қысқа тұйықталу (short-circuit) операторы."},
            {"num": 4, "points": 5, "is_true": False, "text": "2-жолдағы && операторын & операторына ауыстырсақ та, 3-жол бұрынғыдай false шығарады, себебі нәтиже бәрібір false.", "explanation": "Дұрыс емес. & операторы сол жағы false болса да оң жағын (k.jaramdy()) орындайды, ал k == null болғандықтан NullPointerException лақтырады."},
            {"num": 5, "points": 4, "is_true": False, "text": "4-жолдағы String класын пайдалану үшін файлдың басына import java.lang.String; жазу міндетті.", "explanation": "Дұрыс емес. java.lang пакеті (String, System, Math, Integer т.б.) әрбір Java файлына автоматты түрде импортталады."},
        ],
    },
    {
        "id": "J06-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "AlmaSebet.java", "content": """import java.util.ArrayList;
class Alma { int salmaq; }
class AlmaSebet {
  public static void main(String[] args) {
    ArrayList<Alma> sebet = new ArrayList<Alma>();
    Alma a1 = new Alma();
    sebet.add(a1);
    sebet.add(0, new Alma());
    int orny = sebet.indexOf(a1);
    sebet.get(0).salmaq = 7;
    sebet.remove(0);
    a1 = null;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "ArrayList<Alma> sebet = new ArrayList<Alma>();", "expected": ["main(): sebet→1", "1 ArrayList<Alma> объекті: бос"]},
            {"num": 2, "code": "Alma a1 = new Alma();", "expected": ["main(): sebet→1, a1→2", "1 ArrayList<Alma>: бос; 2 Alma (salmaq=0)"]},
            {"num": 3, "code": "sebet.add(a1);", "expected": ["main(): sebet→1, a1→2", "1 ArrayList<Alma>: [0]→2; 2 Alma (salmaq=0)"]},
            {"num": 4, "code": "sebet.add(0, new Alma());", "expected": ["main(): sebet→1, a1→2", "1 ArrayList<Alma>: [0]→3, [1]→2; 2 Alma (salmaq=0); 3 Alma (salmaq=0)"]},
            {"num": 5, "code": "int orny = sebet.indexOf(a1);", "expected": ["main(): sebet→1, a1→2, orny=1", "1 ArrayList<Alma>: [0]→3, [1]→2; 2 Alma (salmaq=0); 3 Alma (salmaq=0)"]},
            {"num": 6, "code": "sebet.get(0).salmaq = 7;", "expected": ["main(): sebet→1, a1→2, orny=1", "1 ArrayList<Alma>: [0]→3, [1]→2; 2 Alma (salmaq=0); 3 Alma (salmaq=7)"]},
            {"num": 7, "code": "sebet.remove(0);", "expected": ["main(): sebet→1, a1→2, orny=1", "1 ArrayList<Alma>: [0]→2; 2 Alma (salmaq=0); 3 Alma (salmaq=7) — GC кандидаты"]},
            {"num": 8, "code": "a1 = null;", "expected": ["main(): sebet→1, a1=null, orny=1", "1 ArrayList<Alma>: [0]→2; 2 Alma (salmaq=0); 3 Alma (salmaq=7) — GC кандидаты"]},
        ],
        "summary": "4-жолда add(0, new Alma()) ескі элементті 1-индекске жылжытады. 7-жолда 3-объект өшіріліп GC кандидаты болады, ал 8-жолда a1=null болса да 2-объект sebet[0] арқылы тірі қалады."
    },
    {
        "id": "J06-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "ItTizim.java", "content": """import java.util.ArrayList;
class It { int jas; }
class ItTizim {
  public static void main(String[] args) {
    It[] qora = new It[2];
    qora[0] = new It();
    ArrayList<It> tizim = new ArrayList<It>();
    tizim.add(qora[0]);
    It d = qora[0];
    qora[0] = null;
    tizim.remove(d);
    d = new It();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "It[] qora = new It[2];", "expected": ["main(): qora→1", "1 It[] массив объекті: [0]=null, [1]=null"]},
            {"num": 2, "code": "qora[0] = new It();", "expected": ["main(): qora→1", "1 It[]: [0]→2, [1]=null; 2 It (jas=0)"]},
            {"num": 3, "code": "ArrayList<It> tizim = new ArrayList<It>();", "expected": ["main(): qora→1, tizim→3", "1 It[]: [0]→2, [1]=null; 2 It (jas=0); 3 ArrayList<It>: бос"]},
            {"num": 4, "code": "tizim.add(qora[0]);", "expected": ["main(): qora→1, tizim→3", "1 It[]: [0]→2, [1]=null; 2 It (jas=0); 3 ArrayList<It>: [0]→2"]},
            {"num": 5, "code": "It d = qora[0];", "expected": ["main(): qora→1, tizim→3, d→2", "1 It[]: [0]→2, [1]=null; 2 It (jas=0); 3 ArrayList<It>: [0]→2"]},
            {"num": 6, "code": "qora[0] = null;", "expected": ["main(): qora→1, tizim→3, d→2", "1 It[]: [0]=null, [1]=null; 2 It (jas=0); 3 ArrayList<It>: [0]→2"]},
            {"num": 7, "code": "tizim.remove(d);", "expected": ["main(): qora→1, tizim→3, d→2", "1 It[]: [0]=null, [1]=null; 2 It (jas=0); 3 ArrayList<It>: бос"]},
            {"num": 8, "code": "d = new It();", "expected": ["main(): qora→1, tizim→3, d→4", "1 It[]: [0]=null, [1]=null; 2 It (jas=0) — GC кандидаты; 3 ArrayList<It>: бос; 4 It (jas=0)"]},
        ],
        "summary": "6-жолдан кейін 2 It объектісі tizim мен d арқылы, 7-жолдан кейін тек d арқылы қолжетімді; 8-жолда d жаңа 4-объектіге ауысқанда 2-объект GC кандидаты болады."
    },
    {
        "id": "J06-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Бастапқы жағдай (o.dayynda() орындалғаннан кейін):\n• Стек: main(): o→1\n• Үйінді: 1 Oiyn объекті (sanaq=0, startaptar→2); 2 ArrayList<Startap> объекті: [0]→3, [1]→4; 3 Startap объекті (orny=4); 4 Startap объекті (orny=7)"},
            {"type": "code", "lang": "java", "label": "Oiyn.java (boljamTekser(7))", "content": """  void boljamTekser(int boljam) {
    sanaq++;
    int natije = 0;
    for (Startap s : startaptar) {
      natije = s.tekser(boljam);
      if (natije == 2) {
        startaptar.remove(s);
        break;
      }
    }
  }"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "(boljamTekser ішінде) sanaq++;", "expected": ["boljamTekser(): boljam=7 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3, [1]→4; 3 Startap (orny=4); 4 Startap (orny=7)"]},
            {"num": 2, "code": "(boljamTekser ішінде) int natije = 0;", "expected": ["boljamTekser(): boljam=7, natije=0 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3, [1]→4; 3 (orny=4); 4 (orny=7)"]},
            {"num": 3, "code": "(tekser ішінде, 1-айналым) return 0;", "expected": ["tekser(): b=7 / boljamTekser(): boljam=7, natije=0, s→3 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3, [1]→4; 3 (orny=4); 4 (orny=7)"]},
            {"num": 4, "code": "(boljamTekser ішінде, 1-айналым) natije = s.tekser(boljam); (қайтқаннан кейін)", "expected": ["boljamTekser(): boljam=7, natije=0, s→3 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3, [1]→4; 3 (orny=4); 4 (orny=7)"]},
            {"num": 5, "code": "(tekser ішінде, 2-айналым) return 2;", "expected": ["tekser(): b=7 / boljamTekser(): boljam=7, natije=0, s→4 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3, [1]→4; 3 (orny=4); 4 (orny=7)"]},
            {"num": 6, "code": "(boljamTekser ішінде, 2-айналым) natije = s.tekser(boljam); (қайтқаннан кейін)", "expected": ["boljamTekser(): boljam=7, natije=2, s→4 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3, [1]→4; 3 (orny=4); 4 (orny=7)"]},
            {"num": 7, "code": "(boljamTekser ішінде) startaptar.remove(s);", "expected": ["boljamTekser(): boljam=7, natije=2, s→4 / main(): o→1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3; 3 (orny=4); 4 Startap (orny=7)"]},
            {"num": 8, "code": "int k = o.sanaq;", "expected": ["main(): o→1, k=1", "1 Oiyn (sanaq=1, startaptar→2); 2 ArrayList: [0]→3; 3 (orny=4); 4 Startap (orny=7) — GC кандидаты"]},
        ],
        "summary": "7-жолда startaptar.remove(s) орындалғанда 4-объектіге s айнымалысы әлі сілтеп тұр, ал 8-жолда boljamTekser() аяқталғанда s жойылып, 4-объект GC кандидаты болады. break болғандықтан ConcurrentModificationException туындамайды."
    },
    {
        "id": "J06-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "StartapTest", "content": """class Startap {
  private ArrayList<String> uyashyqtar;
  public void setUyashyqtar(ArrayList<String> u) { uyashyqtar = u; }
  public String tekser(String boljam) {
    String natije = "miss";
    int index = uyashyqtar.indexOf(boljam);
    if (index > 0) {
      uyashyqtar.remove(index);
      if (uyashyqtar.isEmpty()) { natije = "kill"; }
      else { natije = "hit"; }
    }
    return natije;
  }
}"""},
        ],
        "requirement": "Стартап 1-ден 3-ке дейін ұяшықты алады; атаулары «a0»–«g6», қайталанбайды. Тимесе немесе бұрын тиген болса — «miss»; тисе — «hit»; соңғы тиілмеген ұяшық болса — «kill».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «if (index > 0)» шарты 0-индекстегі ұяшықты (тізімнің бірінші элементін) елемейді! index == 0 болғанда «hit» не «kill» орнына «miss» қайтады (дұрысы: index >= 0).",
        "scenarios": [
            {"num": 1, "input": "u = {\"a1\", \"a2\", \"a3\"}, boljamdar = {\"b0\", \"a2\", \"a3\", \"a2\"}", "expected": "miss\nhit\nhit\nmiss", "checks": "1- және 2-индекстерге тиюді, бос атуды және қайта атуды («miss») тексереді."},
            {"num": 2, "input": "u = {\"b1\", \"b2\"}, boljamdar = {\"b1\", \"b2\"}", "expected": "Талап: hit, kill.\nНақты: «miss», «hit» (b1 0-индексте табылмайды — ҚАТЕ!).", "checks": "0-индекстегі элементке атылғанда index > 0 кесірінен «miss» болып, стартап өлмей қалатынын ұстайды."},
            {"num": 3, "input": "u = {\"c3\"}, boljamdar = {\"c3\"}", "expected": "Талап: kill.\nНақты: «miss» (ҚАТЕ!).", "checks": "1 ұяшықты стартап (шекара): жалғыз элемент әрқашан 0-индексте, сондықтан ешқашан тимейді."},
            {"num": 4, "input": "u = {\"d1\", \"d2\", \"d3\"}, boljamdar = {\"d3\", \"d2\", \"d1\"}", "expected": "Талап: hit, hit, kill.\nНақты: hit, hit, miss (ҚАТЕ!).", "checks": "Кері ретпен атқанда соңғы қалған элемент үнемі 0-индекске келетіндіктен, «kill» ешқашан шықпайтынын дәлелдейді."},
        ],
        "defense": "1) Басты қате: «if (index > 0)» орнына «if (index >= 0)» жазылуы тиіс.\n2) Тізім кішірейген сайын қалған жалғыз элемент міндетті түрде 0-индекске түсетіндіктен, бұл кодта «kill» нәтижесіне мүлде жету мүмкін емес!"
    },
    {
        "id": "J06-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "DukenshiTest", "content": """  public String tanda(Kamera k) {
    if (k.baga >= 300 && k.baga < 400) {
      return "X";
    }
    if ((k.zoomTuri.equals("optical") && (k.zoom >= 3 && k.zoom <= 8)) ||
        (k.zoomTuri.equals("digital") && (k.zoom > 5 && k.zoom <= 12))) {
      return "Y";
    }
    return "Z";
  }"""},
        ],
        "requirement": "Бағасы 300–399 (300 кіреді, 400 кірмейді) — «X». Әйтпесе: optical зум 3–8 (екі шегі де кіреді) немесе digital зум 5–12 (екі шегі де кіреді) — «Y». Қалған жағдайда — «Z».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: digital зум шартында «k.zoom > 5» (қатаң теңсіздік!) жазылған, яғни 5 кірмей қалған! Талап бойынша 5-те «Y» шығуы тиіс, ал бағдарлама «Z» береді.",
        "scenarios": [
            {"num": 1, "input": "baga=300, zoomTuri=\"optical\", zoom=5", "expected": "X", "checks": "Баға шартының басымдығын (300 шекарасы) — оптик зум сәйкес келсе де «X» қайтаруын тексереді."},
            {"num": 2, "input": "baga=400, zoomTuri=\"optical\", zoom=3", "expected": "Y", "checks": "400-дің «X»-ке кірмейтінін және optical төменгі 3 шекарасын тексереді."},
            {"num": 3, "input": "baga=500, zoomTuri=\"digital\", zoom=5", "expected": "Талап: «Y».\nНақты: «Z» (ҚАТЕ!).", "checks": "Digital зумның төменгі шекарасында (zoom=5) > 5 кесірінен «Z» шығатын қатені анықтайды."},
            {"num": 4, "input": "baga=250, zoomTuri=\"digital\", zoom=13", "expected": "Z", "checks": "Барлық шарт орындалмағанда else / «Z» қайтаруын тексереді."},
        ],
        "defense": "1) Қате: «k.zoom > 5» орнына «k.zoom >= 5» болуы керек.\n2) 300–399 бағасы барлық жағдайда бірінші тексеріледі (басымдығы жоғары)."
    },
    {
        "id": "J06-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 6,
        "chapter_title": "6-тарау: Using the Java Library",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "TorTest", "content": """class Tor {
  static final int UZYNDYQ = 7;
  static final int OLSHEM = 49;
  static final int KOLDENEN = 1;
  static final int TIK = UZYNDYQ;
  int qatar(int index) { return index / UZYNDYQ; }
  boolean syiady(int[] koord, int qadam) {
    int songy = koord[koord.length - 1];
    if (qadam == KOLDENEN) {
      return qatar(koord[0]) == qatar(songy);
    } else {
      return songy <= OLSHEM;
    }
  }
}"""},
        ],
        "requirement": "Тор 7×7 (ұяшықтар 0..48). Стартап 3 ұяшық алады. Көлденең (qadam=1) — 3 ұяшық бір қатарда болса true; тік (qadam=7) — бәрі 0..48 ішінде болса true, әйтпесе false.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «return songy <= OLSHEM;» (яғни <= 49)! Ұяшықтар 0-ден 48-ге дейін ғана нөмірленеді, ал 49 — тордан тыс (келесі жоқ қатар)! bastau=35, qadam=7 кезінде koord={35, 42, 49} болып, true қайтарып жібереді!",
        "scenarios": [
            {"num": 1, "input": "bastau=4, qadam=1 ({4, 5, 6})", "expected": "true", "checks": "Көлденең орналасу шекарасы: бір қатардың соңына дәл сыйуын тексереді."},
            {"num": 2, "input": "bastau=5, qadam=1 ({5, 6, 7})", "expected": "false", "checks": "Көлденең орналасуда келесі қатарға өтіп кетуді (0 != 1) тексереді."},
            {"num": 3, "input": "bastau=34, qadam=7 ({34, 41, 48})", "expected": "true", "checks": "Тік орналасудың максималды дұрыс шекарасын (соңғы ұяшық 48) тексереді."},
            {"num": 4, "input": "bastau=35, qadam=7 ({35, 42, 49})", "expected": "Талап: false (49 тордан тыс).\nНақты: true (ҚАТЕ!).", "checks": "songy <= 49 (OLSHEM) шарты 49-ұяшықты жарамды деп санайтын шекаралық қатені ұстайды."},
        ],
        "defense": "1) Торда 49 ұяшық болғанымен, нөмірлеу 0..48. Сондықтан шарт «songy < OLSHEM» (немесе <= 48) болуы тиіс.\n2) bastau=35, qadam=7 кезінде 49-ұяшық тордан шығып кетсе де бағдарлама true береді."
    },

    # ==================== 7-ТАРАУ ====================
    {
        "id": "J07-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Sahna.java", "content": """class Muzykant {
  boolean sahnada;
  void oinau() { System.out.println("Muzykant oinaidy"); }
}
class Dombyrashy extends Muzykant {
  int ishekSany;
  void oinau() { System.out.println("Dombyrashy kui tartady"); }
  void kuiShygaru() { System.out.println("jana kui"); }
}
class Barabanshy extends Muzykant {
  void yrgaqSoqu() { System.out.println("tars-turs"); }
}
public class Sahna {
  public static void main(String[] args) {
    Muzykant m = new Dombyrashy();
    m.sahnada = true;
    m.oinau();                               // 1-жол
    Barabanshy b = new Barabanshy();
    b.sahnada = true;                        // 2-жол
    b.yrgaqSoqu();
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "1-жол «Muzykant oinaidy» шығарады, себебі m айнымалысы Muzykant типті сілтеме ретінде жарияланған.", "explanation": "Дұрыс емес. Полиморфизм бойынша орындалу кезінде сілтеме типі емес, нақты объектінің (Dombyrashy) қайта анықталған әдісі шақырылады — «Dombyrashy kui tartady» шығады."},
            {"num": 2, "points": 5, "is_true": True, "text": "2-жол компиляцияланады, себебі Barabanshy класы sahnada дана айнымалысын (instance variable) Muzykant базалық класынан (superclass) мұра етеді (inheritance).", "explanation": "Дұрыс. sahnada өрісі Muzykant-та жарияланған және барлық туынды кластарға мұра болады."},
            {"num": 3, "points": 5, "is_true": False, "text": "Barabanshy класындағы yrgaqSoqu() әдісінің ішіне kuiShygaru(); жолын қоссақ, код компиляцияланады, себебі Barabanshy мен Dombyrashy бір базалық класс — Muzykant-тан туындаған.", "explanation": "Дұрыс емес. Бауырлас кластар (siblings) бір-бірінің әдістерін мұра етпейді; kuiShygaru() тек Dombyrashy класында ғана бар."},
            {"num": 4, "points": 5, "is_true": True, "text": "1-жолдан кейін m.kuiShygaru(); жолын қоссақ, код компиляцияланбайды, себебі m сілтемесінің типі Muzykant, ал Muzykant класында kuiShygaru() әдісі жоқ.", "explanation": "Дұрыс. Компилятор әдісті сілтеме типінен (Muzykant) тексереді."},
            {"num": 5, "points": 4, "is_true": False, "text": "Dombyrashy объектісінде бір ғана дана айнымалысы бар — ishekSany, себебі sahnada өрісі Dombyrashy класының ішінде жазылмаған.", "explanation": "Дұрыс емес. Dombyrashy объектісінде екі өріс бар: өзінің ishekSany және Muzykant-тан мұраға алған sahnada."},
        ],
    },
    {
        "id": "J07-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "AsUi.java", "content": """class Qurylgy {
  public boolean qosu() { System.out.println("Qurylgy qosyldy"); return true; }
  public boolean oshiru() { System.out.println("Qurylgy oshti"); return false; }
}
class Shainek extends Qurylgy {
  public boolean qosu(String rejim) {                  // A-жол
    System.out.println("Shainek qosyldy: " + rejim);
    return true;
  }
  public boolean oshiru() {                            // B-жол
    System.out.println("Shainek oshti");
    return false;
  }
}
public class AsUi {
  public static void main(String[] args) {
    Qurylgy q = new Shainek();
    q.qosu();                                          // C-жол
    q.oshiru();                                        // D-жол
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "A-жолдағы qosu(String rejim) әдісі Qurylgy класындағы qosu() әдісін қайта анықтайды (overriding), себебі екі әдістің аты бірдей.", "explanation": "Дұрыс емес. Параметрлер тізімі әртүрлі болғандықтан, бұл қайта анықтау (overriding) емес, қайта жүктеу (overloading)."},
            {"num": 2, "points": 5, "is_true": True, "text": "C-жол «Qurylgy qosyldy» шығарады, себебі Shainek класында параметрсіз qosu() әдісі жоқ, сондықтан Qurylgy класынан мұра етілген нұсқасы орындалады.", "explanation": "Дұрыс. Параметрсіз qosu() қайта анықталмаған."},
            {"num": 3, "points": 5, "is_true": True, "text": "B-жолда public сөзін private сөзіне ауыстырсақ, код компиляцияланбайды, себебі қайта анықталған әдістің қолжетімділігі (access level) базалық кластағы (superclass) әдістен төмен бола алмайды.", "explanation": "Дұрыс. public әдісті private етіп қайта анықтауға тыйым салынған."},
            {"num": 4, "points": 5, "is_true": False, "text": "D-жолдан кейін q.qosu(\"jyldam\"); жолын қоссақ, код компиляцияланады, себебі q шын мәнінде Shainek объектісін көрсетеді, ал Shainek класында qosu(String) әдісі бар.", "explanation": "Дұрыс емес. q сілтемесінің типі Qurylgy, ал Qurylgy класында qosu(String) әдісі жоқ — компиляцияланбайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "B-жолда boolean орнына int жазып, әдіс ішіндегі return false; жолын return 0; деп ауыстырсақ, код компиляцияланбайды, себебі қайта анықталған әдістің қайтару типі (return type) базалық кластағы әдістің қайтару типімен үйлесімді болуы керек.", "explanation": "Дұрыс. Сигнатурасы бірдей болғанда қайтару типін boolean-нан int-ке ауыстыруға болмайды."},
        ],
    },
    {
        "id": "J07-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "QaiyqTest.java", "content": """class Qaiyq {
  private int uzyndyq;
  public void setUzyndyq(int u) { uzyndyq = u; }
  public int getUzyndyq() { return uzyndyq; }
  public void jylju() { System.out.print("agyp barady "); }
}
class Eskekti extends Qaiyq {
  public void jylju() { System.out.print("eskekpen jyljidy "); }
}
class Jelkendi extends Qaiyq {
  public void jelkenKoteru() { System.out.print("jelken koterildi "); }
}
public class QaiyqTest {
  public static void main(String[] args) {
    Qaiyq q1 = new Jelkendi();
    Eskekti q2 = new Eskekti();
    q2.setUzyndyq(12);                       // 1-жол
    q1.jylju();                              // 2-жол
    q2.jylju();                              // 3-жол
    System.out.println(q2.getUzyndyq());
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол компиляцияланады, себебі setUzyndyq() — Qaiyq класының public әдісі, ал Eskekti оны мұра етеді (inheritance).", "explanation": "Дұрыс. public әдістер туынды класқа мұра болады."},
            {"num": 2, "points": 5, "is_true": False, "text": "Eskekti класына int olshem() { return uzyndyq; } әдісін қоссақ, код компиляцияланады, себебі Eskekti — Qaiyq класының туынды класы (subclass).", "explanation": "Дұрыс емес. uzyndyq өрісі private болғандықтан, туынды класс оған тікелей қол жеткізе алмайды (getUzyndyq() арқылы ғана алады)."},
            {"num": 3, "points": 5, "is_true": False, "text": "2-жол компиляцияланбайды, себебі Jelkendi класында jylju() әдісі жазылмаған.", "explanation": "Дұрыс емес. Jelkendi Qaiyq-тан jylju() әдісін мұра етеді, сондықтан компиляцияланады және «agyp barady » шығарады."},
            {"num": 4, "points": 5, "is_true": False, "text": "3-жолдан кейін q1.jelkenKoteru(); жолын қоссақ, код компиляцияланады, себебі q1 Jelkendi объектісін көрсетеді.", "explanation": "Дұрыс емес. q1 сілтемесінің типі Qaiyq, онда jelkenKoteru() әдісі жоқ — компиляцияланбайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "Qaiyq класындағы jylju() әдісін public final void jylju() деп өзгертсек, код компиляцияланбайды, себебі Eskekti класы final әдісті қайта анықтайды (overriding).", "explanation": "Дұрыс. final әдісті туынды класта қайта анықтауға тыйым салынған."},
        ],
    },
    {
        "id": "J07-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Otbasy.java", "content": """class Ata {
  int san = 5;
  void bir() { System.out.println("Ata bir"); }
  void eki() { System.out.println("Ata eki"); }
  void ush() { System.out.println("Ata ush " + san); }
}
class Ake extends Ata {
  void eki() { System.out.println("Ake eki " + (san * 2)); }
  void tort() { System.out.println("Ake tort"); }
}
class Bala extends Ake {
  void bir() { System.out.println("Bala bir"); }
  void ush() { System.out.println("Bala ush " + (san - 1)); }
}
// main: Ata a=new Ata(); Ake b=new Ake(); Bala c=new Bala(); Ata a2=new Bala(); Ake b2=new Bala();"""},
        ],
        "table_headers": ["№", "Код", "Компиляцияланады ма? Неге?", "Не орындалады (не шығады) немесе ерекше жағдай"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "a2.bir();", "expected": ["иә — Ata класында bir() бар; a2 IS-A Ata", "Bala.bir() орындалады -> «Bala bir»"]},
            {"num": 2, "code": "a2.tort();", "expected": ["жоқ — a2 сілтеме типі Ata, ал Ata-да tort() әдісі жоқ", "—"]},
            {"num": 3, "code": "c.eki();", "expected": ["иә — Bala класы Ake-ден eki() әдісін мұра етеді", "Ake.eki() орындалады -> «Ake eki 10»"]},
            {"num": 4, "code": "b.ush();", "expected": ["иә — Ake класы Ata-дан ush() әдісін мұра етеді", "Ata.ush() орындалады -> «Ata ush 5»"]},
            {"num": 5, "code": "Bala k = b2;", "expected": ["жоқ — b2 сілтеме типі Ake, оны cast-сыз Bala-ға меншіктеуге болмайды", "—"]},
            {"num": 6, "code": "a = b2;", "expected": ["иә — Ake IS-A Ata (жоғары келтіру заңды)", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 7, "code": "a.san = 9;", "expected": ["иә — Ata класында san өрісі бар", "ештеңе шықпайды (b2 объектісінде san=9), ерекше жағдай жоқ"]},
            {"num": 8, "code": "a.ush();", "expected": ["иә — Ata класында ush() бар, a нақты Bala объектісіне сілтейді", "Bala.ush() орындалады -> «Bala ush 8»"]},
        ],
        "summary": "6-жолдан кейін a сілтемесі b2-мен бірдей Bala объектісін көрсетеді. 7-жол сол объектідегі san-ды 9 етеді, ал 8-жолда Bala.ush() 9 - 1 = 8 шығарады."
    },
    {
        "id": "J07-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "QubyjyqTest.java", "content": """public class QubyjyqTest {
  public static void main(String[] args) {
    Qubyjyq[] qq = new Qubyjyq[3];
    qq[0] = new Aidahar(); qq[1] = new Qubyjyq(); qq[2] = new Jalmauyz();
    for (int i = 0; i < qq.length; i++) { qq[i].qorqyt(i); }
  }
}
class Qubyjyq {
  public boolean qorqyt(int d) { System.out.println("uu-uu " + d); return true; }
}
class Jalmauyz extends Qubyjyq { /* <-- нұсқа қойылады */ }
class Aidahar extends Qubyjyq {
  public boolean qorqyt(int kush) { System.out.println("ot " + (kush + 1)); return true; }
}"""},
        ],
        "table_headers": ["№", "Код (Jalmauyz класына қойылады)", "Компиляцияланады ма? Неге?", "Бағдарламаның толық шығысы"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "public boolean qorqyt(int z) { System.out.println(\"jalmauyz \" + z); return false; }", "expected": ["иә — заңды қайта анықтау (overriding)", "ot 1\nuu-uu 1\njalmauyz 2"]},
            {"num": 2, "code": "public boolean qorqyt(long x) { System.out.println(\"jalmauyz \" + x); return false; }", "expected": ["иә — қайта жүктеу (overloading: long vs int)", "ot 1\nuu-uu 1\nuu-uu 2 (Qubyjyq.qorqyt(int) шақырылады)"]},
            {"num": 3, "code": "public int qorqyt(int x) { System.out.println(\"jalmauyz \" + x); return 1; }", "expected": ["жоқ — параметрлері бірдей, бірақ қайтару типі сәйкес емес (int vs boolean)", "—"]},
            {"num": 4, "code": "public boolean qorqyt(int x) { super.qorqyt(x); System.out.println(\"jalmauyz \" + x); return false; }", "expected": ["иә — қайта анықтау + super арқылы базалық әдісті шақыру", "ot 1\nuu-uu 1\nuu-uu 2\njalmauyz 2"]},
            {"num": 5, "code": "private boolean qorqyt(int x) { System.out.println(\"jalmauyz \" + x); return false; }", "expected": ["жоқ — қайта анықтауда қолжетімділік деңгейін төмендетуге болмайды (public -> private)", "—"]},
            {"num": 6, "code": "public boolean shoshyt(int x) { System.out.println(\"jalmauyz \" + x); return false; }", "expected": ["иә — жаңа әдіс, qorqyt(int) мұра етіледі", "ot 1\nuu-uu 1\nuu-uu 2"]},
            {"num": 7, "code": "private int qorqyt(String s) { System.out.println(\"jalmauyz \" + s); return 0; }", "expected": ["иә — қайта жүктеу (overloading: String параметрі, қолжетімділік пен қайтару типі бөлек бола алады)", "ot 1\nuu-uu 1\nuu-uu 2"]},
            {"num": 8, "code": "public boolean qorqyt(int x) { System.out.println(\"jalmauyz \" + (x * 10)); return super.qorqyt(x + 1); }", "expected": ["иә — заңды қайта анықтау", "ot 1\nuu-uu 1\njalmauyz 20\nuu-uu 3"]},
        ],
        "summary": "2 және 7-нұсқаларда қайта жүктеу (overloading) болғандықтан, Qubyjyq сілтемесі арқылы бәрібір Qubyjyq.qorqyt(int) шақырылады."
    },
    {
        "id": "J07-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Emhana.java", "content": """class Januar {
  void dybys() { System.out.println("januar dybysy"); }
  void jeu() { System.out.println("januar jeidi"); }
}
class It extends Januar { void dybys() { System.out.println("hav-hav"); } }
class Mysyq extends Januar { void jeu() { System.out.println("mysyq sut ishedi"); } }
class Kitap { int bet = 100; }
class Dariger { void ekpe(Januar j) { j.dybys(); } }
// main: Januar[] janlar = new Januar[3]; Dariger d = new Dariger();"""},
        ],
        "table_headers": ["№", "Код", "Компиляцияланады ма? Неге?", "Не орындалады (не шығады) немесе ерекше жағдай"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "janlar[0] = new It();", "expected": ["иә — It IS-A Januar", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 2, "code": "janlar[2] = new Kitap();", "expected": ["жоқ — Kitap IS-A Januar емес (үйлесімсіз тип)", "— (janlar[2] null күйінде қалады)"]},
            {"num": 3, "code": "janlar[1] = new Mysyq();", "expected": ["иә — Mysyq IS-A Januar", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 4, "code": "d.ekpe(janlar[0]);", "expected": ["иә — janlar[0] Januar типті сілтеме, нақты объект It", "It.dybys() орындалады -> «hav-hav»"]},
            {"num": 5, "code": "d.ekpe(new Mysyq());", "expected": ["иә — Mysyq IS-A Januar", "Januar.dybys() (мұраға алынған) -> «januar dybysy»"]},
            {"num": 6, "code": "d.ekpe(janlar);", "expected": ["жоқ — ekpe() Januar күтеді, ал janlar типі Januar[]", "—"]},
            {"num": 7, "code": "for (Januar j : janlar) { d.ekpe(j); }", "expected": ["иә — массивтің әр элементі Januar типті", "«hav-hav», «januar dybysy», сосын janlar[2]==null кезінде NullPointerException"]},
            {"num": 8, "code": "d.ekpe(new It());", "expected": ["иә — It IS-A Januar", "It.dybys() -> «hav-hav»"]},
        ],
        "summary": "2-жол сызылған соң janlar[2] null болып қалады, сондықтан 7-жолдағы цикл алғашқы екі элементті сәтті басып шығарып, 3-ші элементте NullPointerException береді."
    },
    {
        "id": "J07-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "QubyjyqTest.java", "content": """class Qubyjyq {
  String qorqyt(double dareje) {
    if (dareje >= 5) { return "arrrgh"; }
    return "shhh";
  }
}
class Vampir extends Qubyjyq {
  String qorqyt(int dareje) {
    if (dareje >= 3) { return "tistedi"; }
    return "shhh";
  }
}
class Aidahar extends Qubyjyq { String qorqyt(double dareje) { return "ot"; } }
class Zombi extends Qubyjyq {}"""},
        ],
        "requirement": "nomer 0..3, dareje 0..10. Vampir — дәреже ≥ 3 болса «tistedi», әйтпесе «shhh»; Aidahar — кез келгенде «ot»; Zombi және жай Qubyjyq — дәреже ≥ 5 болса «arrrgh», әйтпесе «shhh».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: Vampir класындағы qorqyt(int dareje) әдісі Qubyjyq класындағы qorqyt(double dareje) әдісін ҚАЙТА АНЫҚТАМАЙДЫ — ол қайта жүктеу (overloading)! qubyjyqtar[0] сілтеме типі Qubyjyq болғандықтан, компилятор qorqyt(double)-ды байлайды да, Vampir үшін бәрібір Qubyjyq.qorqyt(double) орындалады!",
        "scenarios": [
            {"num": 1, "input": "nomer = 1 (Aidahar), dareje = 0", "expected": "ot", "checks": "Aidahar.qorqyt(double) дұрыс қайта анықталғанын тексереді."},
            {"num": 2, "input": "nomer = 2 (Zombi), dareje = 5", "expected": "arrrgh", "checks": "Zombi-дің Qubyjyq-тан qorqyt(double) мұра ететінін және 5 шекарасын тексереді."},
            {"num": 3, "input": "nomer = 0 (Vampir), dareje = 3", "expected": "Талап: «tistedi».\nНақты: «shhh» (ҚАТЕ!).", "checks": "Vampir.qorqyt(int) қайта анықтау емес (overloading) екенін, сондықтан Qubyjyq.qorqyt(double) шақырылатынын анықтайды."},
            {"num": 4, "input": "nomer = 0 (Vampir), dareje = 6", "expected": "Талап: «tistedi».\nНақты: «arrrgh» (ҚАТЕ!).", "checks": "Дәреже ≥ 5 кезінде де Vampir орнына Qubyjyq нұсқасы орындалатынын көрсетеді."},
        ],
        "defense": "1) Қайта анықтау (overriding) болуы үшін параметр типі дәл сәйкес (double) болуы керек. Vampir ішінде int тұрғандықтан, бұл overloading.\n2) Сілтеме типі Qubyjyq болғанда компилятор тек Qubyjyq.qorqyt(double) сигнатурасын көреді."
    },
    {
        "id": "J07-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "MaldarigerTest.java", "content": """class Januar {
  String dybys() { return "..."; }
  String ekpeler() { return "negizgi"; }
}
class Ittes extends Januar { String dybys() { return "ulu"; } }
class It extends Ittes {
  String dybys() { return "hav"; }
  String ekpeler() { return super.ekpeler() + "+keshendi"; }
}
class Qasqyr extends Ittes {
  String ekpeler() { return super.ekpeler() + "+kutyrma"; }
}
class Tulki extends Ittes {}
class Begemot extends Januar { String dybys() { return "gru"; } }"""},
        ],
        "requirement": "It — «hav: negizgi+kutyrma+keshendi», Qasqyr мен Tulki — «ulu: negizgi+kutyrma», Begemot — «gru: negizgi», Januar — «...: negizgi».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «+kutyrma» екпесі ортақ ата-анасы Ittes класында емес, тек Qasqyr класында жазылған! Сондықтан Tulki (Ittes-тен мұра алады) «negizgi» ғана алады, ал It (super.ekpeler() Ittes->Januar-ға барады) «negizgi+keshendi» алып, «+kutyrma»-дан қағылады!",
        "scenarios": [
            {"num": 1, "input": "new Qasqyr()", "expected": "ulu: negizgi+kutyrma", "checks": "Ittes-тен dybys() және Qasqyr.ekpeler() орындалуын тексереді (бұл жағдайда дұрыс көрінеді)."},
            {"num": 2, "input": "new Begemot()", "expected": "gru: negizgi", "checks": "Иттестерге жатпайтын жануардың тек негізгі екпе алуын тексереді."},
            {"num": 3, "input": "new Tulki()", "expected": "Талап: «ulu: negizgi+kutyrma».\nНақты: «ulu: negizgi» (ҚАТЕ!).", "checks": "Ittes класында ekpeler() жоқтығынан Tulki-дің құтырма екпесін алмайтынын ұстайды."},
            {"num": 4, "input": "new It()", "expected": "Талап: «hav: negizgi+kutyrma+keshendi».\nНақты: «hav: negizgi+keshendi» (ҚАТЕ!).", "checks": "It.ekpeler() ішіндегі super.ekpeler() тікелей Januar-ға өтіп кетіп, +kutyrma түсіп қалатынын анықтайды."},
        ],
        "defense": "1) Дұрыс ООП дизайны бойынша барлық Ittes-ке ортақ «+kutyrma» екпесі Ittes.ekpeler() әдісінде анықталуы тиіс, ал Qasqyr оны қайталамай мұра етуі керек.\n2) Сонда It-тің super.ekpeler() шақыруы да, Tulki де автоматты түрде «+kutyrma» алады."
    },
    {
        "id": "J07-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 7,
        "chapter_title": "7-тарау: Better Living in Objectville",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "TirkeuTest.java", "content": """class Tirkeu {
  String id = "jok";
  int qos(int a, int b) { return a + b; }
  double qos(double a, double b) { return a + b; }
  void setId(String jana) {
    if (jana.length() == 4) { id = jana; } else { id = "qate"; }
  }
  void setId(int nomer) {
    if (nomer > 1000) { String s = "" + nomer; setId(s); }
    else { id = "qate"; }
  }
}"""},
        ],
        "requirement": "1-жол: ID 1000..9999 аралығында (екі шеткі мән де кіреді) болса сол сан, әйтпесе «qate». 2-жол: x+y қосындысы; екеуі де int болса — int, кемінде біреуі double болса — double.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «if (nomer > 1000)» шарты 1000 санын өткізбейді (>= 1000 болуы тиіс еді)! nomer = 1000 кезінде «1000» орнына «qate» шығады.",
        "scenarios": [
            {"num": 1, "input": "nomer=9999; int x=3; int y=4;", "expected": "9999\n7", "checks": "Жоғарғы шекара (9999) және qos(int, int) таңдалуын тексереді."},
            {"num": 2, "input": "nomer=10000; int x=3; double y=4.0;", "expected": "qate\n7.0", "checks": "10000 (length==5 -> qate) және int+double -> qos(double, double) кеңейтілуін тексереді."},
            {"num": 3, "input": "nomer=1000; double x=2.5; double y=4.5;", "expected": "Талап: «1000\\n7.0».\nНақты: «qate\\n7.0» (ҚАТЕ!).", "checks": "Төменгі шекарада (1000) «nomer > 1000» қатесін ұстайды."},
            {"num": 4, "input": "nomer=999; int x=0; int y=0;", "expected": "qate\n0", "checks": "Төменгі шектен тыс (999) және нөлдік қосындыны тексереді."},
        ],
        "defense": "1) «if (nomer > 1000)» орнына «if (nomer >= 1000)» жазылуы керек (жоғарғы шекара 9999 length()==4 арқылы автоматты тексеріледі).\n2) Екінші бөлімде qos(int, int) және qos(double, double) қайта жүктеуі int пен double аралас берілгенде int->double widening арқылы жұмыс істейді."
    },

    # ==================== 8-ТАРАУ ====================
    {
        "id": "J08-К-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Garazh.java", "content": """abstract class Kolik {
  public abstract void jyljy();
  public abstract void toqtau();
  public void signal() { System.out.println("bip-bip"); }
}
abstract class Avtokolik extends Kolik {
  public void toqtau() { System.out.println("tejegish basyldy"); }
}
class Taksi extends Avtokolik {
  public void jyljy() { System.out.println("taksi jolga shyqty"); }
}
public class Garazh {
  public static void main(String[] args) {
    Kolik k = new Taksi();                   // 1-жол
    k.jyljy();
    k.toqtau();                              // 2-жол
    k.signal();
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": True, "text": "1-жол компиляцияланады, себебі абстрактілі класты (abstract class) сілтеме типі ретінде жариялауға болады, ал new арқылы нақты кластың (concrete class) — Taksi класының объектісі жасалады.", "explanation": "Дұрыс. Абстрактілі класс сілтеме типі (полиморфизм үшін) бола алады."},
            {"num": 2, "points": 5, "is_true": False, "text": "1-жолдан кейін Kolik k2 = new Kolik(); жолын қоссақ, код компиляцияланады, себебі Kolik класында денесі бар signal() әдісі бар.", "explanation": "Дұрыс емес. Абстрактілі кластан тікелей new арқылы объект құруға тыйым салынған."},
            {"num": 3, "points": 5, "is_true": False, "text": "Taksi класы компиляцияланбайды, себебі ол Kolik класының toqtau() абстрактілі әдісін (abstract method) іске асырмаған (implements).", "explanation": "Дұрыс емес. toqtau() әдісін аралық Avtokolik класы іске асырып қойған, сондықтан Taksi оны мұраға алады."},
            {"num": 4, "points": 5, "is_true": True, "text": "Kolik класындағы public abstract void jyljy(); жолын public abstract void jyljy() { } деп өзгертсек, код компиляцияланбайды, себебі абстрактілі әдістің денесі болмайды — оның жарияланымы нүктелі үтірмен (;) аяқталады.", "explanation": "Дұрыс. abstract әдісте фигуралы жақша { } болмайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "Kolik класы компиляцияланады, себебі абстрактілі класта абстрактілі әдістермен қатар денесі бар кәдімгі әдістер (мысалы, signal()) де бола алады.", "explanation": "Дұрыс. Абстрактілі класта нақты әдістер де, өрістер де бола береді."},
        ],
    },
    {
        "id": "J08-К-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Aula.java", "content": """interface Kuzetshi {
  public abstract void kuzetu();
  public abstract void dabylQagu();
}
interface Oiynshy { public abstract void oinau(); }
abstract class Januar { public abstract void jeu(); }
class It extends Januar implements Kuzetshi, Oiynshy {    // A-жол
  public void jeu() { System.out.println("It suiek jeidi"); }
  public void kuzetu() { System.out.println("It aulany kuzetedi"); }
  public void dabylQagu() { System.out.println("ham-ham"); }
  public void oinau() {                                    // B-жол
    System.out.println("It dop quady");
  }
}
class Robot { public void zariadtau() { System.out.println("Robot zariadtaldy"); } }
class RoboKuzet extends Robot implements Kuzetshi {
  public void kuzetu() { System.out.println("RoboKuzet kamerany qosty"); }
  public void dabylQagu() { System.out.println("bip-bip"); }
}
public class Aula {
  public static void main(String[] args) {
    Kuzetshi[] kuzet = new Kuzetshi[2];
    kuzet[0] = new It();
    kuzet[1] = new RoboKuzet();                            // C-жол
    for (Kuzetshi k : kuzet) { k.kuzetu(); }
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "C-жол компиляцияланбайды, себебі It пен RoboKuzet әртүрлі мұрагерлік ағаштарынан (Januar және Robot), ал бір массивке тек бір мұрагерлік ағашының объектілерін салуға болады.", "explanation": "Дұрыс емес. Интерфейстердің басты артықшылығы — әртүрлі кластар иерархиясындағы объектілерді (It және RoboKuzet) ортақ Kuzetshi типіне біріктіру."},
            {"num": 2, "points": 5, "is_true": True, "text": "B-жолда public сөзін алып тастасақ, код компиляцияланбайды, себебі интерфейс (interface) әдістері жасырын түрде public, ал оны іске асыратын (implements) әдістің қолжетімділігін төмендетуге болмайды.", "explanation": "Дұрыс. public сөзінсіз әдіс package-private болады да, компилятор қате береді."},
            {"num": 3, "points": 5, "is_true": False, "text": "A-жол компиляцияланбайды, себебі It класы бір класты кеңейтіп (extends), сонымен қатар екі интерфейсті іске асырады (implements), ал Java-да класс тек бір типтен мұра ала алады.", "explanation": "Дұрыс емес. Java-да класс тек БІР кластан extends, бірақ ҚАЛАҒАНЫНША КӨП интерфейстен implements жасай алады."},
            {"num": 4, "points": 5, "is_true": False, "text": "C-жолдан кейін Kuzetshi k2 = new Kuzetshi(); жолын қоссақ, код компиляцияланады, себебі Kuzetshi интерфейсіндегі әдістердің бәрі public.", "explanation": "Дұрыс емес. Интерфейстен new арқылы тікелей объект жасауға болмайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "Oiynshy интерфейсіндегі public abstract void oinau(); жолын void oinau(); деп жазсақ, код бұрынғыдай компиляцияланады, себебі интерфейс әдістері жасырын түрде public және abstract болып саналады.", "explanation": "Дұрыс. Интерфейс ішінде public abstract сөздері автоматты түрде қойылады."},
        ],
    },
    {
        "id": "J08-К-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "SumkaTest.java", "content": """import java.util.ArrayList;
class Kitap { public void oqu() { System.out.println("Kitap oqyldy"); } }
class Dapter { public void jazu() { System.out.println("Dapterge jazyldy"); } }
class Sumka { public Object alu(Object zat) { return zat; } }
public class SumkaTest {
  public static void main(String[] args) {
    Sumka s = new Sumka();
    ArrayList<Object> zattar = new ArrayList<Object>();
    zattar.add(new Dapter());
    zattar.add(new Kitap());
    Object o = s.alu(zattar.get(1));         // 1-жол
    Kitap k = (Kitap) o;                     // 2-жол
    k.oqu();
    Object d = zattar.get(0);
    if (d instanceof Kitap) {                // 3-жол
      Kitap k2 = (Kitap) d;
      k2.oqu();
    } else {
      System.out.println("bul kitap emes");
    }
  }
}"""},
        ],
        "statements": [
            {"num": 1, "points": 5, "is_true": False, "text": "1-жолды Kitap o = s.alu(zattar.get(1)); деп өзгертсек, код компиляцияланады, себебі zattar тізімінің [1] ұяшығында шынымен Kitap объектісі жатыр.", "explanation": "Дұрыс емес. alu() әдісінің қайтару типі Object; компилятор нақты ішінде не жатқанын білмейді, сондықтан (Kitap) тип келтіруінсіз компиляцияланбайды."},
            {"num": 2, "points": 5, "is_true": True, "text": "2-жолды Kitap k = (Kitap) zattar.get(0); деп өзгертсек, код компиляцияланады, бірақ орындалу кезінде ClassCastException ерекше жағдайы (exception) туындайды, себебі [0] ұяшығындағы объект — Dapter.", "explanation": "Дұрыс. Dapter объектісін Kitap-қа келтіру орындалу кезінде ClassCastException береді."},
            {"num": 3, "points": 5, "is_true": True, "text": "3-жолдағы шарт false болады, сондықтан бағдарлама екінші жол ретінде «bul kitap emes» шығарады, себебі instanceof операторы сілтеменің типін емес, объектінің нақты типін тексереді.", "explanation": "Дұрыс. d нақты түрде Dapter болғандықтан, d instanceof Kitap false болады."},
            {"num": 4, "points": 5, "is_true": False, "text": "2-жолдан кейін o.oqu(); жолын қоссақ, код компиляцияланады, себебі o сілтемесі Kitap объектісін көрсетеді.", "explanation": "Дұрыс емес. o сілтемесінің типі Object, ал Object класында oqu() әдісі жоқ — компиляцияланбайды."},
            {"num": 5, "points": 4, "is_true": True, "text": "2-жолдан кейін boolean birdei = o.equals(k); жолын қоссақ, код компиляцияланады, себебі equals() — Object класының әдісі, ал o — Object типті сілтеме.", "explanation": "Дұрыс. equals(Object) әдісі кез келген Object сілтемесінде қолжетімді."},
        ],
    },
    {
        "id": "J08-Ф-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Sahna.java", "content": """interface Belgi { int kod(); }
abstract class Suretshi implements Belgi { public int kod() { return 3; } }
class Sayqymazaq extends Suretshi { public int kod() { return 8; } }
class Akt extends Suretshi { }
class Korermen extends Akt { public int kod() { return super.kod() + 1; } }
public class Sahna extends Sayqymazaq { /* main төмендегі кестеде */ }"""},
        ],
        "table_headers": ["№", "Код", "Компиляцияланады ма? Неге?", "Не орындалады (не шығады) немесе ерекше жағдай"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Belgi[] b = new Belgi[3];", "expected": ["иә — интерфейс типті массив құруға болады", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 2, "code": "b[0] = new Suretshi();", "expected": ["жоқ — Suretshi абстрактілі класс (abstract), объект құруға болмайды", "—"]},
            {"num": 3, "code": "b[0] = new Akt();", "expected": ["иә — Akt нақты класс және Akt IS-A Belgi", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 4, "code": "b[1] = new Belgi();", "expected": ["жоқ — Belgi интерфейс, new Belgi() жасауға болмайды", "—"]},
            {"num": 5, "code": "b[1] = new Sahna();", "expected": ["иә — Sahna IS-A Sayqymazaq IS-A Suretshi IS-A Belgi", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 6, "code": "b[2] = new Korermen();", "expected": ["иә — Korermen IS-A Akt IS-A Suretshi IS-A Belgi", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 7, "code": "System.out.println(b[2].kod() + b[1].kod());", "expected": ["иә — Belgi интерфейсінде kod() бар", "Korermen.kod() (3+1=4) + Sayqymazaq.kod() (8) -> «12»"]},
            {"num": 8, "code": "for (int x = 0; x < 3; x++) { System.out.println(b[x].kod() + \" \" + b[x].getClass()); }", "expected": ["иә — kod() Belgi-ден, getClass() Object-тен", "3 class Akt\n8 class Sahna\n4 class Korermen"]},
        ],
        "summary": "2 және 4-жолдар абстрактілі класс пен интерфейстен объект құруға тырысқандықтан компиляцияланбайды. Қалғандары полиморфтық массив арқылы дұрыс орындалады."
    },
    {
        "id": "J08-Ф-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Garaj.java", "content": """class Kolik { void jur() { System.out.println("kolik juredi"); } }
class Mashina extends Kolik {
  void jur() { System.out.println("mashina zyrlaidy"); }
  void signal() { System.out.println("bip-bip"); }
}
class Velosiped extends Kolik { }
// ArrayList<Object> tizim: [0] = new Mashina(), [1] = new Velosiped()"""},
        ],
        "table_headers": ["№", "Код", "Компиляцияланады ма? Неге?", "Не орындалады (не шығады) немесе ерекше жағдай"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Mashina m = tizim.get(0);", "expected": ["жоқ — tizim.get(0) Object қайтарады, (Mashina) келтіруінсіз меншіктелмейді", "—"]},
            {"num": 2, "code": "Object o = tizim.get(0);", "expected": ["иә — Object сілтемесіне Object типі беріледі", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 3, "code": "o.signal();", "expected": ["жоқ — Object класында signal() әдісі жоқ", "—"]},
            {"num": 4, "code": "Mashina m2 = (Mashina) o;", "expected": ["иә — айқын келтіру (casting), o нақты Mashina объектісі", "ештеңе шықпайды, ерекше жағдай жоқ"]},
            {"num": 5, "code": "m2.jur();", "expected": ["иә — Mashina класында jur() бар", "Mashina.jur() -> «mashina zyrlaidy»"]},
            {"num": 6, "code": "if (tizim.get(1) instanceof Mashina) { System.out.println(\"mashina\"); } else { System.out.println(\"mashina emes\"); }", "expected": ["иә — instanceof кез келген сілтемеде заңды", "tizim.get(1) Velosiped болғандықтан -> «mashina emes»"]},
            {"num": 7, "code": "Kolik k = (Kolik) tizim.get(1); k.jur();", "expected": ["иә — Velosiped IS-A Kolik, келтіру сәтті", "Kolik.jur() (мұраға алынған) -> «kolik juredi»"]},
            {"num": 8, "code": "for (Object x : tizim) { Mashina mm = (Mashina) x; mm.signal(); }", "expected": ["иә — компилятор cast-қа сенеді", "1-қадамда «bip-bip» шығады, 2-қадамда (Velosiped) ClassCastException"]},
        ],
        "summary": "8-жолда циклдің бірінші айналымы сәтті өтіп «bip-bip» басып шығарады, ал екінші айналымда Velosiped-ті Mashina-ға келтіру ClassCastException тудырады."
    },
    {
        "id": "J08-Ф-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Aula.java", "content": """interface Oiynshy { void oina(); }
interface Dos { void erkele(); }
abstract class Januar {
  abstract void je();
  void jur() { System.out.println("januar juredi"); }
}
class Ansy { void anda() { System.out.println("ansy andidy"); } }
// main: Mysyq m = new Mysyq(); Januar j = m; Oiynshy o = m; j.je(); j.jur(); o.oina();"""},
        ],
        "table_headers": ["№", "Код (белгіленген орынға қойылады)", "Компиляцияланады ма? Неге?", "Бағдарламаның толық шығысы"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "class Mysyq extends Januar implements Oiynshy { void je() { System.out.println(\"mysyq balyq jeidi\"); } public void oina() { System.out.println(\"mysyq dop quady\"); } }", "expected": ["иә — барлық абстрактілі/интерфейс әдісі дұрыс іске асырылған", "mysyq balyq jeidi\njanuar juredi\nmysyq dop quady"]},
            {"num": 2, "code": "class Mysyq extends Januar implements Oiynshy { public void oina() { System.out.println(\"mysyq dop quady\"); } }", "expected": ["жоқ — Januar класының je() абстрактілі әдісі іске асырылмаған", "—"]},
            {"num": 3, "code": "class Mysyq extends Januar implements Oiynshy { void je() { ... } void oina() { ... } }", "expected": ["жоқ — Oiynshy.oina() жасырын түрде public; public сөзінсіз қолжетімділік төмендейді", "—"]},
            {"num": 4, "code": "class Mysyq extends Januar implements Oiynshy { abstract void je() { ... } public void oina() { ... } }", "expected": ["жоқ — abstract әдістің денесі { } болмайды және нақты класта abstract әдіс болмайды", "—"]},
            {"num": 5, "code": "class Mysyq extends Januar implements Oiynshy, Dos { public void je() { ... } void jur() { ... } public void oina() { erkele(); } public void erkele() { ... } }", "expected": ["иә — екі интерфейсті implements етіп, je() мен jur()-ды қайта анықтаған", "mysyq sut ishedi\nmysyq sekiredi\nmysyq erkeleidi"]},
            {"num": 6, "code": "class Mysyq extends Januar implements Oiynshy { void je(); public void oina() { ... } }", "expected": ["жоқ — abstract сөзінсіз әдістің денесі міндетті (немесе abstract класс болуы тиіс)", "—"]},
            {"num": 7, "code": "abstract class Mysyq extends Januar implements Oiynshy { void je() { ... } public void oina() { ... } }", "expected": ["жоқ — Mysyq abstract класс болғандықтан, main() ішіндегі new Mysyq() компиляцияланбайды", "—"]},
            {"num": 8, "code": "class Mysyq extends Januar, Ansy implements Oiynshy { ... }", "expected": ["жоқ — Java-да бір класс бірнеше кластан (Januar, Ansy) мұра ала алмайды", "—"]},
        ],
        "summary": "Тек 1 және 5-нұсқалар компиляцияланады; қалғандары абстрактілі әдіс, public қолжетімділік, abstract класс немесе көптік мұрагерлік ережелерін бұзады."
    },
    {
        "id": "J08-С-01",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "EsepTest.java", "content": """abstract class Esep {
  void jasau() { System.out.println("dayyndyq"); }
  void basu() { System.out.println("jalpy basu"); }
  abstract String atau();
}
class AilyqEsep extends Esep { String atau() { return "ailyq"; } }
class SozEsep extends Esep {
  void jasau() { super.jasau(); System.out.println("soz tekseru"); }
  String atau() { return "soz"; }
}
class QarjyEsep extends Esep {
  void jasau() { System.out.println("qarjy esepteu"); super.jasau(); }
  void basu() { System.out.println("keste basu"); }
  String atau() { return "qarjy"; }
}
class JedelEsep extends Esep {
  void jasau() { System.out.println("jedel tizim"); }
  String atau() { return "jedel"; }
}"""},
        ],
        "requirement": "JedelEsep-тен басқа барлық есеп «dayyndyq» қадамынан басталады (дайындық әрқашан бірінші!). Сосын өз қадамы (бар болса). Соңғы жол — QarjyEsep үшін «keste basu», қалғандарына «jalpy basu».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: QarjyEsep.jasau() ішінде алдымен «qarjy esepteu» басылады да, содан кейін барып «super.jasau()» («dayyndyq») шақырылады! Талап бойынша дайындық ӘРҚАШАН бірінші болуы тиіс.",
        "scenarios": [
            {"num": 1, "input": "new AilyqEsep()", "expected": "[ailyq]\ndayyndyq\njalpy basu", "checks": "Абстрактілі кластан jasau() және basu() әдістерін тікелей мұра етуді тексереді."},
            {"num": 2, "input": "new SozEsep()", "expected": "[soz]\ndayyndyq\nsoz tekseru\njalpy basu", "checks": "super.jasau() бірінші тұрған кездегі дұрыс кеңейтуді тексереді."},
            {"num": 3, "input": "new JedelEsep()", "expected": "[jedel]\njedel tizim\njalpy basu", "checks": "jasau() толық қайта анықталып (super шақырылмай), дайындықсыз орындалуын тексереді."},
            {"num": 4, "input": "new QarjyEsep()", "expected": "Талап: [qarjy], dayyndyq, qarjy esepteu, keste basu.\nНақты: [qarjy], qarjy esepteu, dayyndyq, keste basu (РЕТІ ҚАТЕ!).", "checks": "QarjyEsep.jasau() ішіндегі super.jasau() ретінің бұзылуын анықтайды."},
        ],
        "defense": "1) QarjyEsep.jasau() әдісінде super.jasau(); шақыруы System.out.println(\"qarjy esepteu\"); жолынан БҰРЫН тұруы тиіс.\n2) Барлық 4 нақты класс мұрагерліктің 4 түрлі нұсқасын көрсетеді: таза мұра, super алдында, super жоқ, super соңында (қате)."
    },
    {
        "id": "J08-С-02",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "QoraTest.java", "content": """class Qora {
  private Januar[] januarlar = new Januar[5];
  private int kelesi = 0;
  void qos(Januar j) {
    if (kelesi <= januarlar.length) {
      januarlar[kelesi] = j;
      System.out.println(kelesi + ": " + j.dybys());
      kelesi++;
    } else {
      System.out.println("oryn joq");
    }
  }
  int sany() { return kelesi; }
}"""},
        ],
        "requirement": "Қораға ең көбі 5 жануар сияды. Әр сәтті қосуда «нөмір: дыбыс» шығады. Толы болса «oryn joq» шығарып жұмысын жалғастырады. Соңында «barlygy: X».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «if (kelesi <= januarlar.length)» шарты 5-ке тең болғанда да true береді! 6-жануар қосылғанда (n >= 6) januarlar[5] сұралып ArrayIndexOutOfBoundsException лақтырады (дұрысы: kelesi < januarlar.length)!",
        "scenarios": [
            {"num": 1, "input": "n = 0", "expected": "barlygy: 0", "checks": "Шекара (0 жануар): цикл орындалмайтынын тексереді."},
            {"num": 2, "input": "n = 5, new It() (немесе Mysyq)", "expected": "0: hav ... 4: hav\nbarlygy: 5", "checks": "Қораны дәл толтыру шекарасын (0..4 индекстері) тексереді."},
            {"num": 3, "input": "n = 3, new Balyq()", "expected": "0: ...\n1: ...\n2: ...\nbarlygy: 3", "checks": "dybys() қайта анықталмаған Balyq класының базалық «...» мәнін мұраға алуын тексереді."},
            {"num": 4, "input": "n = 6, new Mysyq()", "expected": "Талап: 0..4 шығып, 6-шыда «oryn joq» және «barlygy: 5».\nНақты: 0..4 шығып, i=5 кезінде ArrayIndexOutOfBoundsException (ҚАТЕ!).", "checks": "kelesi <= 5 шарты кесірінен қора толғанда «oryn joq» орнына бағдарлама құлайтынын дәлелдейді."},
        ],
        "defense": "1) «kelesi <= januarlar.length» орнына «kelesi < januarlar.length» болуы керек.\n2) Соңғы орын (индекс 4) толған соң kelesi=5 болады, ал 5 < 5 false болып else («oryn joq») тармағына өтуі тиіс еді."
    },
    {
        "id": "J08-С-03",
        "sozh": "СӨЖ-3",
        "subject": "Java",
        "chapter": 8,
        "chapter_title": "8-тарау: Serious Polymorphism",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "QyzmetTest.java", "content": """class Qyzmetshi {
  void qyzmet(Object x) {
    if (x instanceof UiJanuar) {
      It p = (It) x;               // типті келтіру (casting)
      p.oinau();
    } else if (x instanceof Januar) {
      Januar j = (Januar) x;
      j.tamaq();
    } else {
      System.out.println("tanylmady");
    }
  }
}"""},
        ],
        "requirement": "UiJanuar интерфейсін іске асыратын кез келген объект — сол объектінің oinau() әдісі; үй жануары емес Januar — tamaq(); басқасы — «tanylmady». Соңғы жол — «boldy».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «It p = (It) x;» жолында UiJanuar орнына нақты It класына келтірілген! Сондықтан Mysyq немесе RoboIt берілгенде (x instanceof UiJanuar true болады да), (It) x орындалу кезінде ClassCastException тудырады!",
        "scenarios": [
            {"num": 1, "input": "new It()", "expected": "it dop quady\nboldy", "checks": "It объектісі үшін (It) x сәтті өтетінін тексереді."},
            {"num": 2, "input": "new Begemot()", "expected": "begemot jeidi\nboldy", "checks": "UiJanuar емес Januar тармағын (else if) тексереді."},
            {"num": 3, "input": "new Robot()", "expected": "tanylmady\nboldy", "checks": "else тармағын (екеуіне де жатпайтын объект) тексереді."},
            {"num": 4, "input": "new Mysyq() (немесе new RoboIt())", "expected": "Талап: «mysyq jip oinaidy\\nboldy» (немесе «roboit bi bileidi\\nboldy»).\nНақты: ClassCastException (ҚАТЕ!).", "checks": "«It p = (It) x;» қате келтіруін — басқа UiJanuar кластарында бағдарлама құлайтынын анықтайды."},
        ],
        "defense": "1) Дұрыс код: «UiJanuar p = (UiJanuar) x; p.oinau();» — интерфейс типіне келтіру.\n2) Сонда полиморфизм арқылы It те, Mysyq та, басқа мұрагерлік ағашындағы RoboIt те қатесіз жұмыс істейді."
    },
]

