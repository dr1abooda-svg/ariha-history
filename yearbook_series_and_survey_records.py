"""Publish yearbook collations and dated evidence across Ariha's historical periods."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from inscription_research import PRENTICE_PDF, SAL_BASE
from local_memory import sort_timeline
from quarters_and_ain_laruz import QUARTERS
from title_pages_and_historical_places import DESCHAMPS, IGLS_NEXT

REVIEW_DATE = "2026-12-26"
SAL1322 = SAL_BASE + "132200000032"
SAL1323 = SAL_BASE + "132300000033"
SAL1324 = SAL_BASE + "132400000034"
SAL1322_PERIOD = "١٣٢٢هـ / ١٩٠٤–١٩٠٥م"
SAL1323_PERIOD = "١٣٢٣هـ / ١٩٠٥–١٩٠٦م"
SAL1324_PERIOD = "١٣٢٤هـ / ١٩٠٦–١٩٠٧م"

DIRECTOR = "مدير الناحية"
DEPUTY = "نائب القضاء"
MUFTI = "مفتي القضاء"
HASAN = ("حسن حسني أفندي", "Hasan Hüsnü Efendi", DIRECTOR)
IBRAHIM = ("إبراهيم أدهم أفندي", "İbrahim Edhem Efendi", DIRECTOR)
NURI_DEPUTY = ("محمد نوري أفندي", "Mehmed Nuri Efendi", DEPUTY)
NURI_MUFTI = ("محمد نوري أفندي", "Mehmed Nuri Efendi", MUFTI)
TAHIR = ("محمد طاهر أفندي", "Mehmed Tahir Efendi", MUFTI)
ATAULLAH = ("عطاء الله أفندي", "Ataullah Efendi", DEPUTY)

# Pages for the district council, Ariha administration, town description, and town index.
YEARBOOKS = [
    ("S347", "C335", "T275", "R59", 93, "١٣٢٢", SAL1322, SAL1322_PERIOD, (1904, 1905),
     "٣٢", ("٢٨٣", "٢٨٦", "٢٨٨", "٢٩١"), (291, 294, 296, 299), HASAN, NURI_DEPUTY, TAHIR,
     "٧١٥", "٥٬٢٨٠"),
    ("S348", "C336", "T276", "R60", 96, "١٣٢٣", SAL1323, SAL1323_PERIOD, (1905, 1906),
     "٣٣", ("٣١٦", "٣١٩", "٣٢١", "٣٢٤"), (313, 316, 318, 321), HASAN, NURI_DEPUTY, TAHIR,
     "٧١٥", "٥٬٢٨٠"),
    ("S349", "C337", "T277", "R61", 99, "١٣٢٤", SAL1324, SAL1324_PERIOD, (1906, 1907),
     "٣٤", ("٣٠٢", "٣٠٦", "٣٠٨", "٣١١"), (288, 292, 294, 297), IBRAHIM, ATAULLAH, NURI_MUFTI,
     "٨٦٢", "٤٬٨٦٨"),
]

OFFICES = (
    "تسمي سالنامتا حلب ١٣٢٢ و١٣٢٣هـ حسن حسني أفندي مديرًا لناحية أريحا، "
    "وتسمي سالنامة ١٣٢٤هـ إبراهيم أدهم أفندي. ويظهر محمد نوري أفندي نائبًا في مجلس إدارة قضاء إدلب "
    "في العددين الأولين، ومفتيًا في الثالث. ويظهر محمد طاهر أفندي مفتيًا في الأولين "
    "وعطاء الله أفندي نائبًا في الثالث. تعيّن السلسلة سنوات ورود الأسماء في الوظائف."
)
QUARTER_SERIES = (
    f"يصف كل عدد من ١٣٢٢ إلى ١٣٢٤هـ القصبة بسبع محلات ويورد الفهرس ستًّا تحت «نفس أريحا»، وهي {QUARTERS}. "
    "يتكرر الفرق في الأعداد المقروءة ١٣٢١–١٣٢٤ و١٣٢٦هـ."
)
CENSUS_SERIES = (
    "يورد العددان ١٣٢٢ و١٣٢٣هـ ٧١٥ خانة و٥٬٢٨٠ نسمة لقصبة أريحا. "
    "ويورد عدد ١٣٢٤هـ ٨٦٢ خانة و٤٬٨٦٨ نسمة، وهما الرقمان الواردان أيضًا في ١٣٢٦هـ. "
    "هذه تواريخ النشرات. تاريخ الحصر وطريقة احتساب السكان قيد البحث."
)
PRENTICE_TOMB = PRENTICE_PDF + "#page=250"
TOMB_PERIOD = "مدفن صخري، تاريخ الحفر قيد البحث"
PRENTICE_READING = (
    "يضع برنتس في المدخل ٢٧٧ مدفنًا منحوتًا في الصخر على مسيرة ٢٥ دقيقة جنوبًا إلى الجنوب الشرقي من ريحا. "
    "يصف واجهة شمالية وخمس درجات نزولًا إلى باب صغير ثم ثلاث درجات إلى الحجرة، والكتابة إلى يمين الداخل."
)
IGLS_READING = (
    "تحيل طبعة النقوش IGLS في المدخل ٦٩٣ إلى مدخل برنتس ٢٧٧ وتضع المدفن على مسيرة ٢٥ دقيقة "
    "جنوبًا إلى الجنوب الغربي من ريحا. وتذكر مدخلًا شماليًا وموضع الكتابة على يمين الداخل. "
    "اتجاه المدفن مختلف في المرجعين وإحداثياته قيد البحث."
)
BESIRFUT_PAGE = TD397_IMAGE + "#page=130"
BESIRFUT = (
    "تظهر قيمة الحاصل ٢٬٢٥٠ في صورة قيد مزرعة بسرفوث في تحرير حلب ٣٩٧، تحت عبارة الحاصل. "
    "ويذكر القيد المزرعة في يد أهالي قرى. تتساوى القيمة مع ما نشره إنور تشاكار في تفريغ اسم Beserhun "
    "من إجمال ١٢٥، وتبقى مطابقة الرسمين رهينة مقابلة صورة ذلك القيد."
)
ALBERT = "https://www.thelatinlibrary.com/albertofaix/hist12.shtml"
ALBERT_COMPARISON = (
    "يرد في خبر ألبرت الآخي عن حملة سنة ١١١٥م، في الفصل التاسع عشر من الكتاب الثاني عشر، "
    "ذكر سهول Rossa وRoyda وFemie. وينقل ديشان الجملة عن طبعة ١٨٧٩ بصيغ Rossa وRoïda وFemiae، "
    "ويقارن الاسم الثاني بـRugia. يعطي الخبر شاهدًا آخر على تمييز الاسمين في النص. "
    "تبقى المطابقة بالأماكن الحالية قيد التحقيق."
)
BELL = "https://gertrudebell.ncl.ac.uk/p/gb-3-1-2-1-215"
BELL_PHOTO = (
    "تفهرس جامعة نيوكاسل صورة غيرترود بيل B_215 في ٢٣ آذار ١٩٠٥م لعتب منحوت في الباب الغربي "
    "من بازيليكا بيزوس في رويحة. يظهر تفصيل العتب في الصورة. يخص اليوم تاريخ التصوير بحسب البطاقة."
)
WATER_CARD = "https://syrianmemory.org/archive/multimedia/6223485c8d12120001401ff3"
WATER_REPORT = (
    "تفهرس الذاكرة السورية تقريرًا لإدلب برس في ١٤ آب ٢٠١٥م بعنوان التعاون بين المجلسين المحليين "
    "في أريحا والمسطومة لتوزيع المياه. يصف ملخص البطاقة تعاون المجلسين في تأمين المياه، "
    "ويبقى مقدار التوزيع ومدته بحاجة إلى سجل تشغيل."
)


def add_yearbooks(data, comparisons):
    census = comparisons["W50"]
    index = comparisons["W05"]
    index["title"] = "محلات أريحا وقراها في سالنامات ١٣٢١–١٣٢٤ و١٣٢٦هـ"
    index["finding"] += " " + QUARTER_SERIES
    index["links"].append(("evidence.html#D90", "صفحات المحلات في ثلاثة أعداد"))
    census["question"] = "ما نطاق أعداد قصبة أريحا في السالنامات المقروءة حتى ١٣٢٦هـ؟"
    census["finding"] += " " + CENSUS_SERIES
    offices = dict(
        id="W58", title="مديرو ناحية أريحا ونائب إدلب ومفتيها في ثلاثة أعداد",
        question="كيف ترد أسماء أصحاب الوظائف في سالنامات ١٣٢٢–١٣٢٤هـ؟",
        finding=OFFICES + " تاريخ المباشرة ومطابقة الأسماء بملفات التعيين قيد التحقيق.",
        direct={}, links=[("evidence.html#D89", "صورة مجلس إدلب في ١٣٢٤هـ"),
                          ("late-ottoman.html#R31", "إجراء الرتبة في يلديز"),
                          ("late-ottoman.html#R55", "تبادل المديرين في ١٩٠٨م")],
        sides=[],
    )
    data["comparisons"].append(offices)
    entries = []
    for (source, claim, event, record, person, year, url, period, years, issue,
         printed, pdf, director, deputy, mufti, houses, population) in YEARBOOKS:
        council_page, office_page, town_page, index_page = printed
        council_pdf, office_pdf, town_pdf, index_pdf = (url + f"#page={page}" for page in pdf)
        title = f"مدير أريحا ومجلس قضاء إدلب في سالنامة {year}هـ"
        roles = (f"تسمي السالنامة {director[0]} مديرًا لناحية أريحا. "
                 f"وفي مجلس إدارة قضاء إدلب تورد {deputy[0]} نائبًا و{mufti[0]} مفتيًا.")
        figures = f"{houses} خانة و{population} نسمة."
        detail = roles + f" وفي وصف قصبة أريحا سبع محلات و{figures} وفي فهرس القصبة ستّ محلات بأسمائها."
        locator = f"إسام D02458، العدد {issue}، ص{council_page} و{office_page} و{town_page} و{index_page}"
        scope = "قوبلت صفحات المجلس والناحية ووصف القصبة وفهرس المحلات بالصور."
        if source == "S349":
            scope += " تبدأ النسخة المتاحة من ص٩ المثبت عليها تقويم ١٣٢٤هـ."
        entries.append((source, claim, event, "late", "الإدارة والمحلات والسكان", period, years, title,
                        detail, url, office_pdf, "salname", locator, source, "S339 S67 S189",
                        "L01 L02", "G04 G05 G06 G15", "", "سنة النشرة", "verified", scope))
        data["lateRecords"].append(dict(
            id=record, kind="salname", title=title, period=period, locator=locator, url=office_pdf,
            detail=detail, limit="تاريخ المباشرة والحصر يحتاج إلى وثيقة مستقلة.", refs=source, state="facsimile",
        ))
        for offset, (name, latin, role) in enumerate((director, deputy, mufti)):
            is_director = role == DIRECTOR
            note = "السطر تحت عنوان ناحية أريحا." if is_director else "السطر في جدول مجلس إدارة قضاء إدلب."
            if role == DIRECTOR and source == "S349":
                note += " مطابقة هذا الاسم بأحد طرفي تبادل ١٩٠٨م تحتاج إلى وثائق التعيين."
            data["latePeople"].append(dict(
                id=f"P{person + offset}", record=record, name=name, latin=latin, role=role,
                scope="ناحية أريحا" if is_director else "قضاء إدلب", note=note, period=period,
                locator="ص" + (office_page if is_director else council_page),
                refs=source, kind="salname", state="facsimile",
            ))
        data["lateStats"].append(dict(
            period=period, scope="بلدة أريحا", value=figures, record=record,
            note=f"وصف القصبة ص{town_page}.",
        ))
        census["direct"][source] = town_pdf
        census["sides"].append((source, f"سالنامة {year}هـ، ص{town_page}", "وصف القصبة",
                                figures, "الأرقام من وصف القصبة في سنة النشرة."))
        census["links"].append((f"late-ottoman.html#{record}", f"قيد {year}هـ"))
        index["direct"][source] = index_pdf
        index["sides"].append((source, f"سالنامة {year}هـ، ص{town_page} و{index_page}",
                               "وصف القصبة وفهرس المحلات", f"سبع محلات في الوصف، وستّ في الفهرس، وهي {QUARTERS}.",
                               "تحت عنوان نفس أريحا. حدود المحلات قيد البحث."))
        offices["direct"][source] = council_pdf
        offices["sides"].append((source, f"سالنامة {year}هـ، ص{council_page} و{office_page}",
                                 "جدول مجلس القضاء وقيد الناحية", roles, "تعيّن الصفة كما وردت في سنة النشرة."))
    add_cited_entries(data, REVIEW_DATE, entries)


def add_survey_entries(data, comparisons):
    add_cited_entries(data, REVIEW_DATE, [
        ("S350", "C338", "T278", "ancient", "المدافن والنقوش", TOMB_PERIOD, None,
         "اتجاه المدفن الصخري في وصف برنتس", PRENTICE_READING, PRENTICE_PDF, PRENTICE_TOMB, "book",
         "برنتس، ١٩٠٨م، ص٢٣٠، رقم ٢٧٧، الملف ص٢٥٠", "S84", "S84 S113", "L01", "G10 G15",
         "", "وصف ميداني منشور، تاريخ المدفن قيد البحث"),
        ("S351", "C339", "T279", "ancient", "المدافن والنقوش", TOMB_PERIOD, None,
         "اتجاه المدفن الصخري في مدخل النقوش ٦٩٣", IGLS_READING, IGLS_NEXT, IGLS_NEXT, "book",
         "IGLS II، ١٩٣٩م، ص٣٧٧، رقم ٦٩٣", "S113", "S350 S113", "L01", "G10 G15",
         "", "وصف ميداني منشور، تاريخ المدفن قيد البحث"),
        ("S352", "C340", "T280", "early", "التحرير والإيرادات", "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "قيمة حاصل مزرعة بسرفوث في صورة تحرير ٣٩٧", BESIRFUT, TD397_IMAGE, BESIRFUT_PAGE, "edition",
         "تحرير حلب ٣٩٧، الأصل ص٥٧٨، الملف ص١٣٠", "S03", "S312 S324", "L20", "G03 G08", "",
         "تاريخ التحرير"),
        ("S353", "C341", "T281", "medieval", "القراءات والجغرافيا التاريخية", "١١١٥م، تاريخ الحملة",
         (1115, 1115), "ألبرت الآخي وصيغ Rossa وRoyda وFemie", ALBERT_COMPARISON,
         ALBERT, ALBERT, "book",
         "ألبرت الآخي، Historia Hierosolymitana، الكتاب XII، الفصل XIX؛ ديشان ص٨٥، حاشية ٨",
         "S353", "S346 S325 S335", "L25 L42", "G15", "", "تأريخ الحملة عند ديشان",
         "indirect", "قُرئ التفريغ اللاتيني وقوبل باقتباس ديشان عن طبعة ١٨٧٩."),
        ("S354", "C342", "T282", "modern", "الصور التاريخية", "٢٣ آذار ١٩٠٥م", (1905, 1905),
         "عتب باب بازيليكا بيزوس في صورة غيرترود بيل", BELL_PHOTO, BELL, BELL, "catalog",
         "أرشيف غيرترود بيل، جامعة نيوكاسل، B_215، South Syria Album B", "S354",
         "S59 S276", "L14", "G10 G15", "", "تاريخ الصورة في بطاقة الأرشيف",
         "verified", "قُرئت بطاقة الصورة التي يتيحها أرشيف نيوكاسل."),
        ("S355", "C343", "T283", "modern", "المياه والإدارة المحلية", "١٤ آب ٢٠١٥م", (2015, 2015),
         "التعاون بين أريحا والمسطومة لتوزيع المياه", WATER_REPORT, WATER_CARD, WATER_CARD, "catalog",
         "الذاكرة السورية، SMI/A100/2363724، تقرير إدلب برس", "S355", "S110 S301", "L01 L30",
         "G10", "", "تاريخ التقرير في بطاقة الفهرس",
         "indirect", "قُرئ عنوان التقرير وملخصه في بطاقة الفهرس."),
    ])
    next(source for source in data["sources"] if source["id"] == "S355").update(
        accessCode="partial", kind="وصف أرشيفي",
    )
    data["comparisons"].append(dict(
        id="W59", title="اتجاه المدفن الصخري في برنتس وطبعة النقوش",
        question="ما القرائن التي يمكن مقابلتها عند البحث عن المدفن؟",
        finding=PRENTICE_READING + " " + IGLS_READING,
        direct={"S350": PRENTICE_TOMB, "S351": IGLS_NEXT},
        links=[("evidence.html#D91", "صفحتا الوصف")],
        sides=[
            ("S350", "برنتس ٢٧٧، ص٢٣٠", "وصف مدفن منحوت", "جنوبًا إلى الجنوب الشرقي، ٢٥ دقيقة.",
             "واجهة شمالية وخمس درجات قبل عتبة الباب."),
            ("S351", "IGLS ٦٩٣، ص٣٧٧", "وصف مدفن وإحالة إلى برنتس",
             "جنوبًا إلى الجنوب الغربي، ٢٥ دقيقة.", "مدخل شمالي والكتابة على يمين الداخل."),
        ],
    ))
    fiscal = comparisons["W55"]
    fiscal["direct"]["S352"] = BESIRFUT_PAGE
    fiscal["finding"] += " " + BESIRFUT
    fiscal["sides"].append(("S352", "تحرير ٣٩٧، ص٥٧٨", "صورة القيد", "الحاصل ٢٬٢٥٠ في قيد المزرعة.",
                            "تُقابل القيمة مع تفريغ الإجمال ويظل رسم الاسم محتاجًا إلى صوره."))
    medieval = comparisons["W56"]
    medieval["direct"]["S353"] = ALBERT
    medieval["finding"] += " " + ALBERT_COMPARISON
    medieval["links"].append((DESCHAMPS + "#page=99", "نقل ديشان عن طبعة ١٨٧٩"))
    medieval["sides"].append(("S353", "ألبرت الآخي، XII.19", "تفريغ لاتيني ونقل مطبوع للمقابلة",
                              "يرد Rossa وRoyda وFemie في سياق واحد.",
                              "تُعزى صيغة Roïda إلى نقل ديشان عن طبعة ١٨٧٩."))


def add_evidence_and_articles(data):
    for key, category, title, period, detail, refs, locator, url, state, limit, rights in [
        ("D89", "salname", "نائب إدلب ومفتيها في سالنامة ١٣٢٤هـ", SAL1324_PERIOD, OFFICES,
         "S347 S348 S349", "العدد ٣٤، ص٣٠٢، الملف ص٢٨٨", SAL1324 + "#page=288", "linked-scan",
         "لقيد مدير أريحا في العدد نفسه راجع ص٣٠٦ المطبوعة.", ""),
        ("D90", "salname", "محلات أريحا في فهارس ١٣٢٢–١٣٢٤هـ", "١٣٢٢–١٣٢٤هـ", QUARTER_SERIES,
         "S347 S348 S349 S339 S67", "ص٢٩١ و٣٢٤ و٣١١ المطبوعة، على الترتيب",
         SAL1323 + "#page=321", "linked-scan", "روابط الفهارس الثلاثة في المقابلة W05.", ""),
        ("D91", "printed-book", "وصف المدفن الصخري في طبعتين", TOMB_PERIOD, PRENTICE_READING + " " + IGLS_READING,
         "S350 S351", "برنتس ٢٧٧، ص٢٣٠؛ IGLS ٦٩٣، ص٣٧٧", IGLS_NEXT, "linked-scan",
         "يحتاج الاتجاه إلى مقابلة ميدانية. ص٢٣٠ متاحة في المقابلة W59.", ""),
        ("D92", "manuscript", "صورة حاصل مزرعة بسرفوث في تحرير ٣٩٧", "٩٤٣هـ / ١٥٣٦م", BESIRFUT,
         "S352 S324", "الأصل ص٥٧٨، الملف ص١٣٠", BESIRFUT_PAGE, "linked-scan",
         "صورة تحرير ٣٩٧ متاحة. صورة إجمال ١٢٥ قيد البحث.", ""),
        ("D93", "historical-photo", "صورة عتب الباب الغربي لبازيليكا بيزوس", "٢٣ آذار ١٩٠٥م", BELL_PHOTO,
         "S354 S59", "أرشيف غيرترود بيل، B_215", BELL, "linked-scan",
         "تسمية الموضع وتاريخ التصوير بحسب بطاقة الحافظ.", "جامعة نيوكاسل · CC BY-SA 4.0."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, period=period, detail=detail, refs=refs, locator=locator,
            url=url, state=state, limit=limit, rights=rights or "رابط إلى المادة المنشورة لدى الحافظ.",
        ))
    articles = {article["id"]: article for article in data["articles"]}
    for key, detail, refs, target, label in [
        ("ancient", PRENTICE_READING + " " + IGLS_READING, "S350 S351", "witnesses.html#W59", "اتجاه المدفن في الطبعتين"),
        ("medieval", ALBERT_COMPARISON, "S353 S335", "witnesses.html#W56", "أسماء المواضع في خبر ألبرت"),
        ("ottoman", BESIRFUT, "S352 S324", "evidence.html#D92", "صورة قيد بسرفوث"),
        ("ottoman", OFFICES + " " + CENSUS_SERIES, "S347 S348 S349", "witnesses.html#W58", "مديرو أريحا ومجلس قضاء إدلب"),
        ("modern", BELL_PHOTO, "S354 S59", "evidence.html#D93", "صورة عتب بازيليكا بيزوس"),
        ("contemporary", WATER_REPORT, "S355 S110", "timeline.html#T283", "تقرير التعاون لتوزيع المياه"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))


def add_yearbook_series_and_survey_records(data):
    comparisons = {record["id"]: record for record in data["comparisons"]}
    add_yearbooks(data, comparisons)
    add_survey_entries(data, comparisons)
    add_evidence_and_articles(data)
    sort_timeline(data)
    apply_gap_reviews(data, Path("yearbook-series-and-survey-reviews.json"))
