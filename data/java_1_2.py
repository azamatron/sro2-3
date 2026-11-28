"""Java 1–2 тараулар (Breaking the Surface, A Trip to Objectville) — 18 сұрақ."""

QUESTIONS = [
    # ==================== 1-ТАРАУ ====================
    {
        "id": "J01-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "text", "content": "Төмендегі екі файлды мұқият оқыңыз."},
            {"type": "code", "lang": "java", "label": "1-файл: StepCounter.java", "content": """class StepCounter {
  public static void main(String[] args) {
    int steps = 9;
    while (steps < 6) {
      // цикл денесі
      if (steps > 3) {
        System.out.println("көп қадам");
      }
    }
    System.out.println("соңы");
  }
}"""},
            {"type": "code", "lang": "java", "label": "2-файл: StepCounter2.java", "content": """class StepCounter2 {
  int steps = 4;
  while (steps > 0) {
    steps = steps - 1;
  }
  public static void main(String[] args) {
    System.out.println("бастау");
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": False,
                "text": "StepCounter бағдарламасы шексіз циклге (infinite loop) түседі, себебі цикл ішінде steps мәні өзгермейді.",
                "explanation": "Дұрыс емес. Бастапқыда steps = 9, ал цикл шарты while (steps < 6). 9 < 6 шарты басынан-ақ false болғандықтан, цикл денесі бір рет те орындалмайды — бағдарлама тек «соңы» деп шығарып аяқталады."
            },
            {
                "num": 2, "points": 5, "is_true": True,
                "text": "StepCounter2.java файлы компиляцияланбайды (compile error).",
                "explanation": "Дұрыс. while (steps > 0) циклі кез келген әдістен (мысалы, main() әдісінен) тыс, тікелей кластың ішінде жазылған, ал Java-да операторлар мен циклдер тек әдіс, конструктор немесе блок ішінде ғана жазылады."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "StepCounter2 ішіндегі «int steps = 4;» жолы да компиляция қатесін тудырады, себебі айнымалыны (variable) әдістен (method) тыс жариялауға болмайды.",
                "explanation": "Дұрыс емес. «int steps = 4;» — дана айнымалысы (instance variable / өріс), оны кластың ішінде, әдістерден тыс жариялау толық заңды. Компиляция қатесін тек while циклі тудырады."
            },
            {
                "num": 4, "points": 5, "is_true": True,
                "text": "StepCounter ішіндегі «while (steps < 6)» жолын «while (steps)» деп өзгертсек, бағдарлама компиляцияланбайды.",
                "explanation": "Дұрыс. Java-да while/if шарты міндетті түрде boolean типті болуы керек. int типті steps айнымалысын тікелей шарт ретінде жазуға болмайды (incompatible types: int cannot be converted to boolean)."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "«javac StepCounter.java» командасынан кейін StepCounter.class файлы пайда болады.",
                "explanation": "Дұрыс. StepCounter.java синтаксистік қатесіз болғандықтан, javac компиляторы одан JVM-ге арналған байт-код файлын — StepCounter.class файлын жасайды."
            },
        ],
    },
    {
        "id": "J01-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "MenuOMatic.java", "content": """public class MenuOMatic {
  public static void main(String[] args) {
    // екі сөз тізімі (массив)
    String[] firstList = {"ыстық", "тәтті", "ащы", "жаңа"};
    String[] secondList = {"шай", "бәліш", "сорпа"};
    // әр тізімдегі сөз саны
    int firstLength = firstList.length;
    int secondLength = secondList.length;
    // екі кездейсоқ сан
    java.util.Random randomGenerator = new java.util.Random();
    int rand1 = randomGenerator.nextInt(firstLength);
    int rand2 = randomGenerator.nextInt(secondLength);
    // сөз тіркесін құрастыру
    String dish = firstList[rand1] + " " + secondList[rand2];
    System.out.println("Бүгінгі мәзір: " + dish);
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": False,
                "text": "rand2 айнымалысы 0, 1, 2 немесе 3 мәнін қабылдауы мүмкін.",
                "explanation": "Дұрыс емес. secondList массивінде 3 элемент бар (secondLength = 3). nextInt(3) әдісі 0-ден (қоса) 3-ке дейінгі (3 кірмейді) бүтін сандарды — яғни тек 0, 1 немесе 2 мәндерін қайтарады."
            },
            {
                "num": 2, "points": 5, "is_true": True,
                "text": "secondList массивіне (array) тағы бір сөз қоссақ (мысалы, \"палау\"), бағдарламаның басқа жолдарын өзгертпей-ақ жаңа сөз де кездейсоқ таңдала алады.",
                "explanation": "Дұрыс. secondLength = secondList.length автоматты түрде 4 болады, сондықтан nextInt(secondLength) енді 0..3 (соның ішінде 3-индекстегі \"палау\") мәндерін қайтара алады."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "firstList[rand1] орнына firstList[firstLength] деп жазсақ, әрдайым тізімнің соңғы сөзі \"жаңа\" таңдалады.",
                "explanation": "Дұрыс емес. Массив индекстері 0-ден басталады (0..3). firstLength = 4, сондықтан firstList[4] орындалу кезінде ArrayIndexOutOfBoundsException қатесін береді. Соңғы элемент — firstList[firstLength - 1]."
            },
            {
                "num": 4, "points": 5, "is_true": False,
                "text": "«firstList[rand1] + \" \" + secondList[rand2]» орнына «firstList[rand1] + secondList[rand2]» деп жазсақ, + операторы сөздердің арасына бос орынды (space) өзі қояды.",
                "explanation": "Дұрыс емес. String үшін + операторы жолдарды бос орынсыз біріктіреді (мысалы, «ыстықшай»)."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "firstLength айнымалысының мәні 4-ке тең.",
                "explanation": "Дұрыс. firstList массивінде 4 элемент бар (\"ыстық\", \"тәтті\", \"ащы\", \"жаңа\"), сондықтан firstList.length == 4."
            },
        ],
    },
    {
        "id": "J01-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "AppleSong.java", "content": """public class AppleSong {
  public static void main(String[] args) {
    int applesNum = 3;
    String word = "apples";
    while (applesNum > 0) {
      if (applesNum == 1) {
        word = "apple"; // жекеше түр (singular)
      }
      System.out.println(applesNum + " red " + word + " on the tree");
      applesNum = applesNum - 1;
      if (applesNum > 0) {
        System.out.println("Now " + applesNum + " red " + word);
      } else {
        System.out.println("No more apples");
      }
    } // while соңы
    System.out.println("The end");
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": True,
                "text": "while циклінің денесі (loop body) дәл 3 рет орындалады.",
                "explanation": "Дұрыс. applesNum 3, 2, 1 мәндерімен циклге кіреді; 0 болғанда applesNum > 0 false болып тоқтайды — барлығы 3 айналым."
            },
            {
                "num": 2, "points": 5, "is_true": False,
                "text": "Бағдарламаның шығысында (output) «Now 1 red apple» жолы (жекеше түрде) бар.",
                "explanation": "Дұрыс емес. Екінші айналымда applesNum = 2, word = \"apples\". Содан кейін applesNum = 1 болады да, «Now 1 red apples» (көпше түрде!) басылып шығады. word айнымалысы тек 3-айналымның басында ғана \"apple\" болады."
            },
            {
                "num": 3, "points": 5, "is_true": True,
                "text": "«if (applesNum == 1)» орнына «if (applesNum = 1)» деп жазсақ, бағдарлама компиляцияланбайды.",
                "explanation": "Дұрыс. = операторы меншіктеуді орындайды және int (1) қайтарады, ал if шарты тек boolean қабылдайды."
            },
            {
                "num": 4, "points": 5, "is_true": False,
                "text": "«int applesNum = 3;» орнына «int applesNum = 0;» деп жазсақ, бағдарлама ештеңе шығармайды.",
                "explanation": "Дұрыс емес. while циклі орындалмаса да, циклден кейінгі System.out.println(\"The end\"); жолы орындалып, «The end» шығады."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "«applesNum + \" red \"» өрнегінің (expression) нәтижесі жол (String) болады.",
                "explanation": "Дұрыс. + операторының бір операнды String болса, бүтін сан да жолға түрлендіріліп, нәтиже String болады."
            },
        ],
    },
    {
        "id": "J01-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Shuffle2.java", "content": """class Shuffle2 {
  public static void main(String[] args) {
    int x = 2;
    while (x > 0) {
      if (x > 1) {
        System.out.print("a");
      }
      x = x - 1;
      System.out.print("-");
      if (x == 2) {
        System.out.print("b c");
      }
      if (x == 1) {
        System.out.print("d");
        x = x - 1;
      }
    }
    System.out.println();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Айнымалылар мәндері", "Шығыс"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int x = 2;", "expected": ["x=2", "—"]},
            {"num": 2, "code": "while (x > 0)", "expected": ["x=2, шарт: true", "—"]},
            {"num": 3, "code": "if (x > 1) { System.out.print(\"a\"); }", "expected": ["x=2, шарт: true", "a"]},
            {"num": 4, "code": "x = x - 1;", "expected": ["x=1", "—"]},
            {"num": 5, "code": "System.out.print(\"-\");", "expected": ["x=1", "-"]},
            {"num": 6, "code": "if (x == 2) { System.out.print(\"b c\"); }", "expected": ["x=1, шарт: false", "—"]},
            {"num": 7, "code": "if (x == 1) { System.out.print(\"d\"); x = x - 1; }", "expected": ["x=0, шарт: true", "d"]},
            {"num": 8, "code": "while (x > 0)", "expected": ["x=0, шарт: false", "—"]},
        ],
        "summary": "Бағдарлама бір айналымда-ақ x-ті 2-ден 0-ге дейін азайтып (4-жолда x=1, 7-жолда x=0), экранға «a-d» шығарады да циклден шығады."
    },
    {
        "id": "J01-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "PoolPuzzle2.java", "content": """class PoolPuzzle2 {
  public static void main(String[] args) {
    int x = 0;
    while (x < 4) {
      if (x > 0) {
        System.out.print("oy");
        x = x + 2;
      } else {
        System.out.print("an ");
      }
      x = x + 1;
    }
    System.out.println();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Айнымалылар мәндері", "Шығыс"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int x = 0;", "expected": ["x=0", "—"]},
            {"num": 2, "code": "while (x < 4)", "expected": ["x=0, шарт: true", "—"]},
            {"num": 3, "code": "if (x > 0) {…} else {…}", "expected": ["x=0, шарт: false (else)", "an␣"]},
            {"num": 4, "code": "x = x + 1;", "expected": ["x=1", "—"]},
            {"num": 5, "code": "while (x < 4)", "expected": ["x=1, шарт: true", "—"]},
            {"num": 6, "code": "if (x > 0) {…} else {…}", "expected": ["x=3, шарт: true (if ішінде x=x+2)", "oy"]},
            {"num": 7, "code": "x = x + 1;", "expected": ["x=4", "—"]},
            {"num": 8, "code": "while (x < 4)", "expected": ["x=4, шарт: false", "—"]},
        ],
        "summary": "1-айналымда x=0 болып else тармағы «an␣» шығарады, соңында x=1. 2-айналымда x>0 true болып «oy» шығады да x=3, сосын x=x+1 арқылы x=4 болып цикл аяқталады. Толық шығыс: «an oy»."
    },
    {
        "id": "J01-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Test2.java", "content": """class Test2 {
  public static void main(String[] args) {
    int x = 1;
    int y = 3;
    while (x < 4) {
      y = y - x;
      x = x + y;
      System.out.print(x + "" + y + " ");
      x = x + 1;
    }
    System.out.println();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Айнымалылар мәндері", "Шығыс"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "int x = 1;", "expected": ["x=1", "—"]},
            {"num": 2, "code": "int y = 3;", "expected": ["x=1, y=3", "—"]},
            {"num": 3, "code": "while (x < 4)", "expected": ["x=1, y=3, шарт: true", "—"]},
            {"num": 4, "code": "y = y - x;", "expected": ["x=1, y=2", "—"]},
            {"num": 5, "code": "x = x + y;", "expected": ["x=3, y=2", "—"]},
            {"num": 6, "code": "System.out.print(x + \"\" + y + \" \");", "expected": ["x=3, y=2", "32␣"]},
            {"num": 7, "code": "x = x + 1;", "expected": ["x=4, y=2", "—"]},
            {"num": 8, "code": "while (x < 4)", "expected": ["x=4, y=2, шарт: false", "—"]},
        ],
        "summary": "x + \"\" + y өрнегінде \"\" бос жолы болғандықтан, x пен y қосылмай, жол ретінде біріктіріледі («32␣»). Сосын x=4 болып цикл тоқтайды."
    },
    {
        "id": "J01-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "BallSong.java", "content": """public class BallSong {
  public static void main(String[] args) {
    int balls = ?;          // жәшіктегі доптар саны (тест кірісі)
    String word = "balls";
    while (balls > 0) {
      if (balls == 1) {
        word = "ball";      // жекеше түр (singular)
      }
      System.out.println(balls + " " + word + " in the box");
      balls = balls - 1;
    }
    if (balls == 0) {
      System.out.println("Box is empty");
    }
  }
}"""},
        ],
        "requirement": "Бағдарлама доп санын бастапқы мәннен 1-ге дейін кері санайды. Әр сан үшін «N balls in the box» жолын шығарады, ал N = 1 болса «1 ball in the box» деп шығарады. Соңында ӘРҚАШАН «Box is empty» жолы шығуы керек — бастапқы сан 0 немесе теріс болса да.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: соңында «if (balls == 0)» шарты тұр. Егер бастапқы мән теріс болса (мысалы, balls = -2), while (balls > 0) цикліне кірмейді де, balls == 0 false болып, «Box is empty» мүлде шықпай қалады! (Шешімі: if шартын алып тастау керек).",
        "scenarios": [
            {
                "num": 1,
                "input": "balls = 3",
                "expected": "3 balls in the box\n2 balls in the box\n1 ball in the box\nBox is empty",
                "checks": "Қалыпты оң кіріс: көпше («balls») және жекеше («ball») түрлердің ауысуын, соңында «Box is empty» шығуын тексереді."
            },
            {
                "num": 2,
                "input": "balls = 1",
                "expected": "1 ball in the box\nBox is empty",
                "checks": "Циклдің минималды оң шекарасы (boundary): бірден жекеше түр «1 ball» шығуын тексереді."
            },
            {
                "num": 3,
                "input": "balls = 0",
                "expected": "Box is empty",
                "checks": "Нөлдік шекара: while цикліне кірмей, тек «Box is empty» шығуын тексереді."
            },
            {
                "num": 4,
                "input": "balls = -2",
                "expected": "Талап бойынша: «Box is empty».\nНақты бағдарлама: ЕШТЕҢЕ шығармайды (ҚАТЕ!).",
                "checks": "Теріс мән (талапқа сай келмейтін жағдай): соңғы if (balls == 0) шарты кесірінен теріс кірісте «Box is empty» шықпай қалатынын анықтайды."
            },
        ],
        "defense": "1) Негізгі қате — «if (balls == 0)» тексерісі. Талап бойынша бастапқы мән 0 немесе теріс болса да «Box is empty» әрқашан шығуы тиіс, бірақ теріс мән кезінде шарт false болады.\n2) Түзету жолы: if (balls == 0) шартын алып тастап, System.out.println(\"Box is empty\"); жолын сөзсіз орындау.\n3) 4 тест циклдің барлық тармақтарын (N>1, N=1, N=0, N<0) толық қамтиды."
    },
    {
        "id": "J01-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "PoolTest.java", "content": """class PoolTest {
  public static void main(String[] args) {
    int x = ?;              // бастапқы мән (тест кірісі)
    while (x < 3) {
      System.out.print("b");
      if (x < 1) {
        System.out.print("e");
      }
      if (x > 1) {
        System.out.print("ar");
        x = x + 2;
      }
      if (x == 1) {
        System.out.print("ee");
      }
      System.out.println();
      x = x + 1;
    }
  }
}"""},
        ],
        "requirement": "Бұл бағдарламаның жеке сипаттамасы жоқ. Күтілетін нәтиже — бағдарлама берілген кіріспен шын мәнінде не шығаратыны. Тесттер кодтың БАРЛЫҚ ТАРМАҚТАРЫН (branch) және цикл шекарасын қамтуы керек.",
        "bug_note": "Бұл тапсырмада жеке талаппен қайшылық жоқ — мақсат барлық 3 if тармағын (x < 1, x > 1, x == 1) және while (x < 3) шекарасын жабатын 4 түрлі тест құру. Назар аударыңыз: x = 2 кезінде x = x + 2 орындалып x=4 болады да, x == 1 өтпейді, сосын x=5 болып цикл аяқталады.",
        "scenarios": [
            {
                "num": 1,
                "input": "x = 0",
                "expected": "be\nbee\nbar",
                "checks": "Үш айналымда барлық тармақты басып өтеді: x=0 (x<1 -> «be»), x=1 (x==1 -> «bee»), x=2 (x>1 -> «bar», x=4 -> соңы)."
            },
            {
                "num": 2,
                "input": "x = 1",
                "expected": "bee\nbar",
                "checks": "x=1 (if x==1 true) және x=2 (if x>1 true) тармақтарын x<1 тармағынсыз тексереді."
            },
            {
                "num": 3,
                "input": "x = 2",
                "expected": "bar",
                "checks": "Тек x > 1 тармағын және x=x+2+1=5 арқылы циклден бірден шығуды тексереді."
            },
            {
                "num": 4,
                "input": "x = 3",
                "expected": "(ештеңе шықпайды / бос шығыс)",
                "checks": "Цикл шекарасы (while x < 3): x=3 кезінде шарт бірден false болып, цикл денесі мүлде орындалмайтынын тексереді."
            },
        ],
        "defense": "1) x=0 тесті бір іске қосуда-ақ 3 тармақтың үшеуін де (x<1, x==1, x>1) іске қосады.\n2) x=1 мен x=2 циклге ортасынан кіруді және x=x+2 қадамының цикл санына әсерін көрсетеді.\n3) x=3 — while (x < 3) шартының дәл шекарасы (0 айналым)."
    },
    {
        "id": "J01-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 1,
        "chapter_title": "1-тарау: Breaking the Surface",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Shuffle3.java", "content": """class Shuffle3 {
  public static void main(String[] args) {
    int x = ?;              // бастапқы мән (тест кірісі)
    while (x > 0) {
      if (x > 3) {
        System.out.print("z");
      }
      x = x - 1;
      System.out.print("+");
      if (x == 3) {
        System.out.print("y");
      }
      if (x == 1) {
        System.out.print("w");
        x = x - 1;
      }
    }
    System.out.println();
  }
}"""},
        ],
        "requirement": "x бастапқы мәні оң болса, бағдарлама әр айналымда (iteration) «+» шығарады және шығыс МІНДЕТТІ ТҮРДЕ «w» әрпімен аяқталады. x 3-тен үлкен айналымда «+» алдында «z» шығады, ал x 3-ке тең болған сәтте «+»-тан кейін «y» шығады. x ≤ 0 болса, тек бос жол шығады.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: x = 1 (немесе x=3 емес, тек x=1!) кірісінде: бірінші x = x - 1 орындалып, x = 0 болады, «+» шығады, бірақ if (x == 1) false болады! Сөйтіп «w» МҮЛДЕ шықпайды (шығыс «+» ғана болады), ал талап бойынша оң x үшін шығыс МІНДЕТТІ ТҮРДЕ «w»-мен аяқталуы тиіс.",
        "scenarios": [
            {
                "num": 1,
                "input": "x = 4",
                "expected": "z+y++w",
                "checks": "Барлық тармақты (x>3 -> z, x==3 -> y, x==1 -> w) қамтитын толық оң жолды тексереді."
            },
            {
                "num": 2,
                "input": "x = 2",
                "expected": "+w",
                "checks": "x=2 кезінде z пен y тармақтарына кірмей, тек +w шығуын тексереді."
            },
            {
                "num": 3,
                "input": "x = 0",
                "expected": "(тек бос жол)",
                "checks": "Шекаралық жағдай (x ≤ 0): циклге кірмей, System.out.println() арқылы бос жол шығуын тексереді."
            },
            {
                "num": 4,
                "input": "x = 1",
                "expected": "Талап бойынша: «+w».\nНақты бағдарлама: «+» («w» жоқ — ҚАТЕ!).",
                "checks": "Ең кіші оң мән (x=1): x=x-1 бірінші орындалатындықтан x=0 болып, if (x == 1) өтпей қалатын қатені ұстайды."
            },
        ],
        "defense": "1) x=1 болғанда x-ті азайту операторы (x = x - 1) if (x == 1) тексерісінен бұрын тұрғандықтан x=0 болып кетеді де, «w» басылмай қалады.\n2) x=4 (барлық әріп), x=2 (тек +w), x=0 (бос жол) талапқа сай, ал x=1 талапты бұзады."
    },

    # ==================== 2-ТАРАУ ====================
    {
        "id": "J02-К-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "Podcast.java / PodcastTestDrive", "content": """class Podcast {
  String host;
  int episodes;
  void listen() {
    System.out.println("Подкаст ойнап тұр");
  }
  void showInfo() {
    System.out.println("Жүргізуші: " + host + ", шығарылым: " + episodes);
  }
}
class PodcastTestDrive {
  public static void main(String[] args) {
    Podcast pod;
    pod.host = "Айдос";
    pod.episodes = 12;
    pod.listen();
    pod.showInfo();
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": True,
                "text": "Код компиляцияланбайды (compile error), себебі pod айнымалысы жарияланған (declared), бірақ оған new арқылы объект (object) құрылмаған.",
                "explanation": "Дұрыс. pod — main() әдісінің локальді айнымалысы; инициализацияланбаған (new Podcast() немесе null берілмеген) локальді айнымалыны қолдану компиляция қатесін береді."
            },
            {
                "num": 2, "points": 5, "is_true": False,
                "text": "host пен episodes — main() әдісінің (method) локальді айнымалылары (local variables).",
                "explanation": "Дұрыс емес. host және episodes Podcast класының ішінде, әдістерден тыс жарияланған — олар дана айнымалылары (instance variables / өрістер)."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "Podcast класында (class) main() әдісі жоқ болғандықтан, Podcast класы бөлек файлда тұрса да компиляцияланбайды.",
                "explanation": "Дұрыс емес. Кез келген класс main() әдісінсіз де сәтті компиляцияланады; main() тек бағдарламаны іске қосу (launcher) класында болуы жеткілікті."
            },
            {
                "num": 4, "points": 5, "is_true": False,
                "text": "«Podcast pod;» жолын «Podcast pod = new Podcast();» деп ауыстырып, «pod.host = \"Айдос\";» жолын өшірсек, код компиляцияланбайды, себебі host өрісіне мән берілмеген.",
                "explanation": "Дұрыс емес. Дана айнымалылары (instance variables) әдепкі мәндер алады: String host әдепкі бойынша null болады, код компиляцияланады және «Жүргізуші: null, шығарылым: 12» шығарады."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "listen() және showInfo() — Podcast класының әдістері (methods).",
                "explanation": "Дұрыс. Екеуі де Podcast класының денесінде жарияланған әдістер."
            },
        ],
    },
    {
        "id": "J02-К-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "LessonTestDrive", "content": """class Lesson {
  int number;
  int minutes;
  void start() {
    System.out.println("Сабақ басталды");
  }
  void finish() {
    System.out.println("Сабақ " + number + " аяқталды");
  }
}
class Quiz {
  int questions;
  void check() {
    System.out.println("Тест тексерілді: " + questions + " сұрақ");
  }
}
class LessonTestDrive {
  public static void main(String[] args) {
    Lesson les = new Lesson();
    les.number = 7;
    les.minutes = 45;
    les.start();
    les.check();
    les.finish();
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": True,
                "text": "Код компиляцияланбайды, себебі check() әдісі (method) Quiz класында жарияланған, ал les айнымалысы Lesson типті.",
                "explanation": "Дұрыс. Lesson класында check() әдісі жоқ, сондықтан les.check(); жолы компиляция қатесін береді."
            },
            {
                "num": 2, "points": 5, "is_true": False,
                "text": "«les.check();» жолын өшірсек, finish() әдісі «Сабақ 0 аяқталды» деп шығарады, себебі number өрісі әдепкі мәнінде (default value) қалады.",
                "explanation": "Дұрыс емес. Жоғарыда «les.number = 7;» арқылы мән берілген, сондықтан finish() «Сабақ 7 аяқталды» деп шығарады."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "«les.minutes = 45;» жолы Lesson класының барлық объектілерінде (objects) minutes өрісін 45-ке өзгертеді.",
                "explanation": "Дұрыс емес. minutes — дана айнымалысы (instance variable), әр объектіде өзінікі бөлек; бұл жол тек les сілтейтін объектінің minutes өрісін өзгертеді."
            },
            {
                "num": 4, "points": 5, "is_true": True,
                "text": "«les.check();» жолын «Quiz q = new Quiz(); q.check();» деп ауыстырсақ, код компиляцияланады және «Тест тексерілді: 0 сұрақ» жолын шығарады.",
                "explanation": "Дұрыс. Quiz объектісі жасалады, оның questions өрісі әдепкі 0 мәнін алады, ал check() «Тест тексерілді: 0 сұрақ» деп басып шығарады."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "les айнымалысы Lesson типті объектімен жұмыс істеу үшін қолданылады, ал оның өрістеріне нүкте операторы (dot operator) арқылы қол жеткізіледі.",
                "explanation": "Дұрыс. Сілтеме арқылы объектінің өрістері мен әдістеріне «.» (нүкте) операторымен жүгінеміз."
            },
        ],
    },
    {
        "id": "J02-К-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "К",
        "points": 24,
        "blocks": [
            {"type": "code", "lang": "java", "label": "RobotTestDrive", "content": """class Robot {
  int battery;
  String model;
  void beep() {
    System.out.println("Бип! Заряд: " + battery);
  }
}
class RobotTestDrive {
  public static void main(String[] args) {
    Robot r = new Robot();
    r.battery = 80;
    r.beep();
    Robot q = new Robot();
    q.model = "R2";
    q.beep();
    System.out.println(r.model);
  }
}"""},
        ],
        "statements": [
            {
                "num": 1, "points": 5, "is_true": False,
                "text": "q.beep() шақыруы «Бип! Заряд: 80» деп шығарады, себебі q объектісі battery мәнін r объектісінен алады.",
                "explanation": "Дұрыс емес. r мен q — үйіндідегі екі бөлек Robot объектісі. q.battery-ге мән берілмегендіктен, ол әдепкі 0 болады да, «Бип! Заряд: 0» шығады."
            },
            {
                "num": 2, "points": 5, "is_true": True,
                "text": "Соңғы жол null шығарады, себебі r объектісінің model өрісіне мән берілмеген.",
                "explanation": "Дұрыс. r.model инициализацияланбағандықтан, String өрісінің әдепкі мәні null шығады."
            },
            {
                "num": 3, "points": 5, "is_true": False,
                "text": "«r.battery = 80;» жолын «battery = 80;» деп жазсақ та, код компиляцияланады, себебі battery — Robot класының өрісі.",
                "explanation": "Дұрыс емес. main() RobotTestDrive класында орналасқан және battery локальді айнымалы емес; объектінің өрісіне сілтемесіз (r.) тікелей жүгіну компиляция қатесін береді."
            },
            {
                "num": 4, "points": 5, "is_true": False,
                "text": "Robot класынан тек бір объект құруға болады, сондықтан «Robot q = new Robot();» жолы компиляция қатесін (compile error) береді.",
                "explanation": "Дұрыс емес. Бір кластан new арқылы қалағаныңызша көп объект құруға болады."
            },
            {
                "num": 5, "points": 4, "is_true": True,
                "text": "battery және model — Robot класының дана айнымалылары (instance variables).",
                "explanation": "Дұрыс. Екеуі де Robot класының әр объектісіне тән өрістері."
            },
        ],
    },
    {
        "id": "J02-Ф-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "code", "lang": "java", "label": "FilmTestDrive", "content": """class Film {
  int year;
  int rating;
}
class FilmTestDrive {
  public static void main(String[] args) {
    Film one = new Film();
    one.rating = 3;
    Film two = new Film();
    two.year = 2020;
    two.rating = one.rating + 2;
    Film three = new Film();
    three.year = two.year - 5;
    one = new Film();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Film one = new Film();", "expected": ["main(): one→1", "1 Film объекті (year=0, rating=0)"]},
            {"num": 2, "code": "one.rating = 3;", "expected": ["main(): one→1", "1 Film объекті (year=0, rating=3)"]},
            {"num": 3, "code": "Film two = new Film();", "expected": ["main(): one→1, two→2", "1 Film объекті (year=0, rating=3); 2 Film объекті (year=0, rating=0)"]},
            {"num": 4, "code": "two.year = 2020;", "expected": ["main(): one→1, two→2", "1 Film объекті (year=0, rating=3); 2 Film объекті (year=2020, rating=0)"]},
            {"num": 5, "code": "two.rating = one.rating + 2;", "expected": ["main(): one→1, two→2", "1 Film объекті (year=0, rating=3); 2 Film объекті (year=2020, rating=5)"]},
            {"num": 6, "code": "Film three = new Film();", "expected": ["main(): one→1, two→2, three→3", "1 Film (year=0, rating=3); 2 Film (year=2020, rating=5); 3 Film (year=0, rating=0)"]},
            {"num": 7, "code": "three.year = two.year - 5;", "expected": ["main(): one→1, two→2, three→3", "1 Film (year=0, rating=3); 2 Film (year=2020, rating=5); 3 Film (year=2015, rating=0)"]},
            {"num": 8, "code": "one = new Film();", "expected": ["main(): one→4, two→2, three→3", "1 Film (year=0, rating=3) — GC кандидаты; 2 Film (year=2020, rating=5); 3 Film (year=2015, rating=0); 4 Film (year=0, rating=0)"]},
        ],
        "summary": "8-жолда one жаңа 4-объектіге сілтей бастағандықтан, ескі 1-объектіге сілтеме қалмайды және ол GC кандидатына айналады."
    },
    {
        "id": "J02-Ф-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "2-жол үшін start() әдісіне кірген сәттегі жағдайды, қалған жолдар үшін сол жол орындалғаннан кейінгі жағдайды жазыңыз."},
            {"type": "code", "lang": "java", "label": "ContestLauncher", "content": """class Player {
  int number;
}
class Contest {
  Player p1;
  Player p2;
  void start() {
    p1 = new Player();
    p2 = new Player();
    int guess1 = 0;
    p1.number = 7;
    guess1 = p1.number;
    p2 = p1;
  }
}
class ContestLauncher {
  public static void main(String[] args) {
    Contest game = new Contest();
    game.start();
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Contest game = new Contest();", "expected": ["main(): game→1", "1 Contest объекті (p1=null, p2=null)"]},
            {"num": 2, "code": "game.start();", "expected": ["start(): — / main(): game→1", "1 Contest объекті (p1=null, p2=null)"]},
            {"num": 3, "code": "p1 = new Player();", "expected": ["start(): — / main(): game→1", "1 Contest объекті (p1→2, p2=null); 2 Player объекті (number=0)"]},
            {"num": 4, "code": "p2 = new Player();", "expected": ["start(): — / main(): game→1", "1 Contest объекті (p1→2, p2→3); 2 Player объекті (number=0); 3 Player объекті (number=0)"]},
            {"num": 5, "code": "int guess1 = 0;", "expected": ["start(): guess1=0 / main(): game→1", "1 Contest объекті (p1→2, p2→3); 2 Player (number=0); 3 Player (number=0)"]},
            {"num": 6, "code": "p1.number = 7;", "expected": ["start(): guess1=0 / main(): game→1", "1 Contest объекті (p1→2, p2→3); 2 Player (number=7); 3 Player (number=0)"]},
            {"num": 7, "code": "guess1 = p1.number;", "expected": ["start(): guess1=7 / main(): game→1", "1 Contest объекті (p1→2, p2→3); 2 Player (number=7); 3 Player (number=0)"]},
            {"num": 8, "code": "p2 = p1;", "expected": ["start(): guess1=7 / main(): game→1", "1 Contest объекті (p1→2, p2→2); 2 Player (number=7); 3 Player (number=0) — GC кандидаты"]},
        ],
        "summary": "p1 мен p2 — Contest объектісінің өрістері, сондықтан олар стекте емес, үйіндідегі 1 Contest объектісінің ішінде сақталады. Ал guess1 — локальді айнымалы, ол start() фреймінде стекте болады."
    },
    {
        "id": "J02-Ф-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "Ф",
        "points": 32,
        "blocks": [
            {"type": "text", "content": "Әдіс шақырылатын жолдар (click()) үшін әдіс аяқталғаннан кейінгі жағдайды жазыңыз."},
            {"type": "code", "lang": "java", "label": "ClickerTestDrive", "content": """class Clicker {
  int count = 0;
  void click() {
    count = count + 1;
  }
}
class ClickerTestDrive {
  public static void main(String[] args) {
    Clicker c1 = new Clicker();
    Clicker c2 = new Clicker();
    c1.click();
    c2.count = c1.count + 2;
    c2 = c1;
    c2.click();
    c1.count = c1.count + c2.count;
    Clicker c3 = c2;
  }
}"""},
        ],
        "table_headers": ["№", "Код", "Стек", "Үйінді"],
        "has_where": False,
        "rows": [
            {"num": 1, "code": "Clicker c1 = new Clicker();", "expected": ["main(): c1→1", "1 Clicker объекті (count=0)"]},
            {"num": 2, "code": "Clicker c2 = new Clicker();", "expected": ["main(): c1→1, c2→2", "1 Clicker объекті (count=0); 2 Clicker объекті (count=0)"]},
            {"num": 3, "code": "c1.click();", "expected": ["main(): c1→1, c2→2", "1 Clicker объекті (count=1); 2 Clicker объекті (count=0)"]},
            {"num": 4, "code": "c2.count = c1.count + 2;", "expected": ["main(): c1→1, c2→2", "1 Clicker объекті (count=1); 2 Clicker объекті (count=3)"]},
            {"num": 5, "code": "c2 = c1;", "expected": ["main(): c1→1, c2→1", "1 Clicker объекті (count=1); 2 Clicker объекті (count=3) — GC кандидаты"]},
            {"num": 6, "code": "c2.click();", "expected": ["main(): c1→1, c2→1", "1 Clicker объекті (count=2); 2 Clicker (count=3) — GC кандидаты"]},
            {"num": 7, "code": "c1.count = c1.count + c2.count;", "expected": ["main(): c1→1, c2→1", "1 Clicker объекті (count=4); 2 Clicker (count=3) — GC кандидаты"]},
            {"num": 8, "code": "Clicker c3 = c2;", "expected": ["main(): c1→1, c2→1, c3→1", "1 Clicker объекті (count=4); 2 Clicker (count=3) — GC кандидаты"]},
        ],
        "summary": "5-жолдан бастап c1, c2 (және 8-жолда c3) бәрі бір 1 Clicker объектісіне сілтейді, сондықтан 7-жолда c1.count + c2.count == 2 + 2 = 4 болады."
    },
    {
        "id": "J02-С-01",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "RoundLauncher", "content": """class Player {
  int number;
}
class Round {
  Player p1;
  Player p2;
  Player p3;
  void play() {
    p1 = new Player();
    p2 = new Player();
    p3 = new Player();
    int target = ?;
    p1.number = ?;
    p2.number = ?;
    p3.number = ?;
    int guessp1 = p1.number;
    int guessp2 = p2.number;
    int guessp3 = p2.number;
    boolean p1isRight = false;
    boolean p2isRight = false;
    boolean p3isRight = false;
    if (guessp1 == target) { p1isRight = true; }
    if (guessp2 == target) { p2isRight = true; }
    if (guessp3 == target) { p3isRight = true; }
    if (p1isRight || p2isRight || p3isRight) {
      System.out.println("Жеңімпаз бар!");
      System.out.println("1-ойыншы тапты ма? " + p1isRight);
      System.out.println("2-ойыншы тапты ма? " + p2isRight);
      System.out.println("3-ойыншы тапты ма? " + p3isRight);
    } else {
      System.out.println("Ешкім таппады");
    }
  }
}"""},
        ],
        "requirement": "Болжамы target-ке тең ойыншы «тапты» (true), басқалары — false. Кем дегенде бір ойыншы тапса, «Жеңімпаз бар!» жолы және әр ойыншының нәтижесі (true/false) шығады. Ешкім таппаса — тек «Ешкім таппады».",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «int guessp3 = p2.number;» жолында p3.number орнына p2.number жазылып кеткен! Сондықтан 3-ойыншының нәтижесі үнемі 2-ойыншының болжамына тәуелді болып қалады.",
        "scenarios": [
            {
                "num": 1,
                "input": "target=5, p1=5, p2=1, p3=2",
                "expected": "Жеңімпаз бар!\n1-ойыншы тапты ма? true\n2-ойыншы тапты ма? false\n3-ойыншы тапты ма? false",
                "checks": "Тек 1-ойыншы тапқан жағдай (p2 мен p3 сәйкес келмесе, қате байқалмайды)."
            },
            {
                "num": 2,
                "input": "target=4, p1=1, p2=2, p3=3",
                "expected": "Ешкім таппады",
                "checks": "else тармағы: ешбір ойыншы таппаған жағдайды тексереді."
            },
            {
                "num": 3,
                "input": "target=7, p1=1, p2=2, p3=7",
                "expected": "Талап бойынша: Жеңімпаз бар! (false, false, true).\nНақты бағдарлама: «Ешкім таппады» (ҚАТЕ!).",
                "checks": "p3 тапса да guessp3 = p2.number кесірінен false болып қалатын қатені анықтайды."
            },
            {
                "num": 4,
                "input": "target=0, p1=0, p2=0, p3=9",
                "expected": "Талап бойынша: Жеңімпаз бар! (true, true, false).\nНақты бағдарлама: p3isRight=true шығады (ҚАТЕ!).",
                "checks": "Шекаралық мән (0) және p2 тапқанда p3 таппаса да true болып кету қатесін тексереді."
            },
        ],
        "defense": "1) Негізгі қате — «int guessp3 = p2.number;» (көшіру-қою қатесі; дұрысы: p3.number).\n2) 3- және 4-тесттер p2 мен p3 болжамдары әртүрлі және біреуі target-ке тең болғанда осы қатені нақты дәлелдейді."
    },
    {
        "id": "J02-С-02",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "ShoutTestDrive", "content": """class Shout {
  int count = 0;
  void hello() {
    System.out.println("сәлееем...");
  }
}
class ShoutTestDrive {
  public static void main(String[] args) {
    int times = ?;
    Shout e1 = new Shout();
    Shout e2 = new Shout();
    int x = 0;
    while (x < times) {
      e1.hello();
      e1.count = e1.count + 1;
      if (x == 3) {
        e2.count = e2.count + 4;
      }
      if (x > 0) {
        e2.count = e2.count + e1.count;
      }
      x = x + 1;
    }
    System.out.println(e1.count + " " + e2.count);
  }
}"""},
        ],
        "requirement": "Әр айқайда «сәлееем...» жолы шығады. e1.count — айқай саны. e2.count — ұпай: екінші айқайдан бастап әр айқайда ұпайға сол сәттегі айқай саны қосылады; үшінші айқайда қосымша +4 бонус беріледі. Соңында «айқай_саны ұпай» жолы шығады.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: x 0-ден басталады! Демек: x=0 — 1-айқай, x=1 — 2-айқай, x=2 — 3-айқай, x=3 — 4-айқай! Кодта «if (x == 3)» жазылған, яғни +4 бонус 3-айқайда емес, 4-айқайда беріледі!",
        "scenarios": [
            {
                "num": 1,
                "input": "times = 0",
                "expected": "0 0",
                "checks": "Шекара: 0 рет айқайлағанда цикл орындалмайтынын тексереді."
            },
            {
                "num": 2,
                "input": "times = 1",
                "expected": "сәлееем...\n1 0",
                "checks": "1-айқайда (x=0) x > 0 шарты орындалмайтынын (ұпай 0 қалатынын) тексереді."
            },
            {
                "num": 3,
                "input": "times = 2",
                "expected": "сәлееем...\nсәлееем...\n2 2",
                "checks": "2-айқайда (x=1) x > 0 тармағы қосылып, e2.count = 0 + 2 = 2 болуын тексереді."
            },
            {
                "num": 4,
                "input": "times = 3",
                "expected": "Талап бойынша: 3 рет «сәлееем...», соңында «3 9» (0 + 2 + 4 + 3 = 9).\nНақты бағдарлама: «3 5» (бонус қосылмайды — ҚАТЕ!).",
                "checks": "Үшінші айқайда +4 бонус берілуі тиіс талаптың бұзылуын (x==3 орнына x==2 болуы керегін) дәлелдейді."
            },
        ],
        "defense": "1) x 0-ден саналатындықтан, 3-айқай x == 2 кезінде болады.\n2) Кодта «if (x == 3)» тұр, сондықтан times=3 кезінде +4 бонус мүлде қосылмайды (9 орнына 5 шығады), ал times>=4 кезінде бонус 4-айқайда қате қосылады."
    },
    {
        "id": "J02-С-03",
        "sozh": "СӨЖ-2",
        "subject": "Java",
        "chapter": 2,
        "chapter_title": "2-тарау: A Trip to Objectville",
        "level": "С",
        "points": 44,
        "blocks": [
            {"type": "code", "lang": "java", "label": "MovieTestDrive", "content": """class Movie {
  int rating;
  void showStars() {
    if (rating < 0 || rating > 5) {
      System.out.println("Қате рейтинг: " + rating);
    } else {
      int i = 0;
      while (i < rating) {
        System.out.print("*");
        i = i + 1;
      }
      System.out.println();
    }
  }
}
class MovieTestDrive {
  public static void main(String[] args) {
    Movie one = new Movie();
    one.rating = ?;
    one.showStars();
  }
}"""},
        ],
        "requirement": "Рейтинг 1-ден 5-ке дейін болуы керек. Рейтинг дұрыс болса, бір жолда сонша жұлдыз (*) шығады. Әйтпесе «Қате рейтинг: N» жолы шығады, мұнда N — рейтинг мәні.",
        "bug_note": "ЖАСЫРЫН ҚАТЕ: «if (rating < 0 || rating > 5)» шарты 0 мәнін рұқсат етіп жібереді! Талап бойынша рейтинг 1-ден 5-ке дейін (rating < 1 || rating > 5) болуы керек, ал rating = 0 болса «Қате рейтинг: 0» шығуы тиіс.",
        "scenarios": [
            {
                "num": 1,
                "input": "one.rating = 1",
                "expected": "*",
                "checks": "Төменгі рұқсат етілген шекара (1): бір жұлдызша шығуын тексереді."
            },
            {
                "num": 2,
                "input": "one.rating = 5",
                "expected": "*****",
                "checks": "Жоғарғы рұқсат етілген шекара (5): 5 жұлдызша шығуын тексереді."
            },
            {
                "num": 3,
                "input": "one.rating = 6 (немесе -1)",
                "expected": "Қате рейтинг: 6",
                "checks": "Жоғарғы/төменгі шектен тыс мән кезінде қате хабарламасы шығуын тексереді."
            },
            {
                "num": 4,
                "input": "one.rating = 0",
                "expected": "Талап бойынша: «Қате рейтинг: 0».\nНақты бағдарлама: бос жол шығарады (ҚАТЕ!).",
                "checks": "Шекаралық қате (off-by-one): if (rating < 0 ...) шарты 0-ді жарамды деп санап, бос жол шығаратынын анықтайды."
            },
        ],
        "defense": "1) Қате — шекаралық тексеруде: «rating < 0» орнына «rating < 1» болуы тиіс.\n2) Рейтинг 0 болғанда (мысалы, мән берілмей қалған әдепкі 0) қате хабарламасының орнына бос жол басылып шығады."
    },
]

