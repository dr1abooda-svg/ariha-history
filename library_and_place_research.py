"""Sources for the libraries, waterworks, and administrative geography of Ariha."""

from pathlib import Path

from cartography_research import add_cartography_research
from dating_research import MAARIF1316, MAARIF1321, TD397_TEXT
from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline


MAARIF_INDEX = "https://isamveri.org/salname/sayilar.php?sidno=D02473"
MAARIF_FILES = "https://isamveri.org/pdfsal/indir.php?kodno="
MAARIF_WITNESSES = [
    ("S74", "١٣١٦هـ", "١٠١٨–١٠١٩", "١٠٢٢–١٠٢٣", f"{MAARIF1316}#page=1022"),
    ("S116", "١٣١٧هـ", "١١٣٤–١١٣٥", "١١٤٥–١١٤٦", f"{MAARIF_FILES}D02473131700000002#page=1145"),
    ("S117", "١٣١٨هـ", "١٢٧٠–١٢٧٣", "١٢٨٠–١٢٨٣", f"{MAARIF_FILES}D02473131800000003#page=1280"),
    ("S118", "١٣١٩هـ", "٥٤٦–٥٤٧", "٥٤٨–٥٤٩", f"{MAARIF_FILES}D02473131900000004#page=548"),
    ("S75", "١٣٢١هـ", "٤٦٨", "٤٧٨", f"{MAARIF1321}#page=478"),
]
MAARIF_REFS = " ".join(item[0] for item in MAARIF_WITNESSES)
PHI684 = "https://epigraphy.packhum.org/text/242763?hs=48-54"
IGLS = "https://www.persee.fr/doc/bah_0768-2506_1939_cat_32_21"
AJAMI = "https://thahabi.org/book/1054/read/588"
OTTOMAN_NAMES = "https://www.devletarsivleri.gov.tr/cdn?fileId=231"
KURD_ALI = "https://books.rafed.net/view/2280/page/231"
MAATARAM_NOTICE = "https://syrianmemory.org/archive/documents/64a44897b7416b0001c348c0"
LIBRARY_SUMMARY = (
    "تذكر الأعداد الخمسة من ١٣١٦ إلى ١٣٢١هـ المكتبتين في ناحية أريحا ضمن قضاء إدلب، "
    "وتورد ٦٥٠ كتابًا لمكتبة شيخ ديب و٣٥٠ لمكتبة عبد الكريم زاده. "
    "يَرِد الحاج أحمد آغا في خانة باني المكتبة الثانية، وتصف النشرات التأسيس بأنه قديم."
)


def add_library_and_place_research(data, publication_date):
    add_cartography_research(data, publication_date)
    source_records = [
        ("S113", "جالابير وموترد، نقش منشأة كفرلاتا رقم ٦٨٤",
         IGLS, PHI684,
         "Inscriptions grecques et latines de la Syrie، ج٢، ١٩٣٩، رقم ٦٨٤. النص عبر فهرس PHI.",
         "قوبل النص المفهرس ورسم الاسم Kaperlat(a) (Ktellāta) مع نص برنتس؛ يؤرخ الفهرس النقش إلى ٤٤٩م.",
         "C79 C109", "G10 G15", "L03", "T61"),
        ("S114", "سبط ابن العجمي، كنوز الذهب، جبل أريحا وعين الكرساني",
         AJAMI, None,
         "كنوز الذهب في تاريخ حلب، مادة جبل أريحا، ص٥٩٠ بحسب ترقيم النص المعروض.",
         "يصف وصول ماء الكرساني إلى الجامع والآبار، ويذكر مسجدًا جامعًا ومساجد وخانقاه في البلدة.",
         "C23 C110", "G10 G15", "L01 L19", "T83"),
        ("S115", "الأرشيف العثماني، مدخل قرية عين لازور في معجم مواضع ١٥٣٠–١٥٥٦",
         OTTOMAN_NAMES, OTTOMAN_NAMES + "#page=170",
         "Osmanlı Yer Adları II، أنقرة ٢٠١٣، ص١٦٢، الملف ص١٧٠. أحال المدخل إلى TD 397 ص٥٦٢. قوبل التحقيق ص٣٤٠، الملف ص٣٤٨.",
         "يفهرس المعجم عين لازور قرية من ناحية الزاوية في قضاء أريحا، ويورد التحقيق قسمًا من أرضها وقفًا وقسمًا ميريًا.",
         "C111", "G09 G15", "L25", ""),
        ("S119", "محمد كرد علي، خطط الشام، نواحي قضاء إدلب في أوائل الانتداب",
         KURD_ALI, None,
         "خطط الشام، ج٣، ص٢٣٠–٢٣١ في طبعة مكتبة النوري، سياق وصف التقسيمات الإدارية.",
         "تُقرأ قائمة أقضية لواء حلب في آخر ص٢٣٠، ثم نواحي قضاء إدلب في أول ص٢٣١.",
         "C112", "G06 G15", "L01 L02", "T84"),
        ("S120", "مجلس مدينة أريحا، إعلان مشروع توسيع طريق معترم",
         MAATARAM_NOTICE, None,
         "الذاكرة السورية، الوثيقة ٧٣، SMI/A200/589902، تاريخ الفهرس ٢١ شباط ٢٠٢١.",
         "تسند بطاقة الحافظ إلى المجلس إعلان مشروع التوسيع وفتح باب الاعتراض. لم يتحدد تاريخ التنفيذ من البطاقة.",
         "C113", "G15", "L01 L27", "T85"),
        ("S121", "تحرير لواء حلب ٣٩٧، قيد قرية عين لازور",
         TD397_TEXT, TD397_TEXT + "#page=348",
         "الجزء الأول، أنقرة ٢٠١٠، ص٣٤٠ المطبوعة، الملف ص٣٤٨، عند حد صفحتَي الأصل ٥٦٢–٥٦٣.",
         "قُرئ نقل قيد القرية في ناحية الزاوية، وأعداد الفئات وأصل الفدادين والحصتين الوقفية والميرية.",
         "C111", "G09 G15", "L25", ""),
    ]
    for key, year, printed, pdf, direct in MAARIF_WITNESSES[1:4]:
        source_records.append((
            key, f"سالنامة نظارة المعارف {year}، مكتبتا أريحا", MAARIF_INDEX, direct,
            f"ISAM، D02473، ص{printed} المطبوعة، الملف ص{pdf}.",
            "قوبلت أسماء المكتبتين وموضعهما وأعداد الكتب واسم باني الثانية عبر أعمدة الجدول.",
            "C76", "G05 G06 G16", "L01 L02", "T57",
        ))
    for key, title, url, direct, detail, scope, claims, gaps, places, events in sorted(source_records):
        source = dict(
            id=key, title=title, type="reference", kind="شاهد موثّق", detail=detail, url=url,
            access="المصدر لدى الحافظ أو الناشر", available="الموضع المبيّن في البطاقة متاح.",
            accessCode="read", statusDate=publication_date, checkScope=scope, workKey=key,
            sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        )
        if direct:
            source["direct"] = direct
        if key == "S121":
            source.update(workKey="S01", sharedAccess="S01")
        data["sources"].append(source)

    data["claims"].extend([
        ["C109", "الآثار والمياه", "٤٤٩م بحسب فهرس النقش",
         "نقش كفرلاتا في مجموعة جالابير وموترد",
         "يرد نقش سقف منشأة النبع تحت اسم كفرلاتا برقم ٦٨٤ في نص مجموعة جالابير وموترد المفهرس. يظهر فيه العام ٤٩٧ والاندكتيون الثالث. يقابله نقش برنتس رقم ٢٧٣، وتعزو الدراسة الحديثة تأريخ المنشأة إلى أيلول ٤٤٩م.",
         "verified", "S113 S84 S79"],
        ["C110", "المياه والمنشآت", "القرن التاسع الهجري، عصر المؤلف",
         "جامع أريحا وآبارها وخانقاه في وصف سبط ابن العجمي",
         "يورد سبط ابن العجمي في مادة جبل أريحا أن الماء يأتي من عين تسمى الكرساني ويتوزع في جامع البلدة وآبارها. ويذكر جامعًا ومساجد وخانقاه للصوفية. مواضع المنشآت ومسار الماء في المدينة الحالية ما زالت تحتاج إلى تعيين.",
         "verified", "S114 S09 S60"],
        ["C111", "الجغرافيا والأوقاف", "٩٤٣هـ / ١٥٣٦م",
         "عين لازور في قيد ناحية الزاوية",
         "يحيل معجم المواضع العثماني إلى قيد عين لازور في TD 397 ص٥٦٢. يذكر التحقيق ٣١ خانة و٧ مجردين وإمامًا، ويسجل ٥ فدادين وقفًا من أصل ٢٠، والباقي ميري. تقع القرية في ناحية الزاوية من قضاء أريحا. تشابه الاسم مع عين لاروز في بطاقة ١٩٣٥ قرينة للمقابلة الجغرافية.",
         "verified", "S115 S121 S90"],
        ["C112", "الإدارة", "عشرينيات القرن العشرين، وصف التقسيم",
         "أريحا ضمن نواحي قضاء إدلب عند محمد كرد علي",
         "يعدّ كرد علي قضاء إدلب من أقضية لواء حلب، ويذكر نواحي أريحا وسرمين ومعرة مصرين. ويذكر مرسوم ١٩٣٣ أريحا وسراقب ومعرة مصرين تحت قضاء إدلب. تظهر المقابلة استمرار ذكر أريحا واختلاف القائمة.",
         "verified", "S119 S44"],
        ["C113", "الطرق والخدمات البلدية", "٢١ شباط ٢٠٢١",
         "إعلان بلدي عن مشروع توسيع طريق أريحا–معترم",
         "تسجل الذاكرة السورية إعلانًا من مجلس المدينة عن توسيع الطريق بين أريحا ومعترم وفتح باب الاعتراض. تحدد البطاقة رقم الإعلان وتاريخه، ويحتاج بدء الأشغال أو إنجازها إلى توثيق آخر.",
         "verified", "S120"],
    ])
    update_library_place_records(data)
    add_library_place_events(data)
    update_library_place_articles(data)
    apply_gap_reviews(data, Path("library-and-place-reviews.json"))


def update_library_place_records(data):
    claims = {item[0]: item for item in data["claims"]}
    claims["C76"][2] = "١٣١٦–١٣٢١هـ، خمسة أعداد متاحة"
    claims["C76"][4] = LIBRARY_SUMMARY + " يبقى موضع المبنيين وتاريخ تأسيسهما بحاجة إلى دليل."
    claims["C76"][6] = MAARIF_REFS
    claims["C79"][6] += " S113"
    claims["C23"][6] += " S114"
    claims["C89"][6] += " S115"
    claims["C89"][4] += " ويظهر اسم مماثل في قيد قرية عين لازور بالزاوية سنة ١٥٣٦."

    places = {item["id"]: item for item in data["places"]}
    places["L19"]["refs"] += " S114"
    places["L19"]["claims"] += " C110"
    places["L25"]["refs"] += " S115 S121"
    places["L25"]["claims"] += " C111"
    places["L25"]["period"] = "قيد سنة ١٥٣٦ ومقابلة مع لقطة ١٤ حزيران ١٩٣٥"
    places["L25"]["description"] += " وفي تحرير ١٥٣٦ يرد قيد قرية عين لازور في ناحية الزاوية. تشابه الاسم يحتاج إلى إسناد مكاني."
    data["places"].append(dict(
        id="L27", name="معترم", lat=None, lon=None, kind="context", coordSource="", coordURL="",
        period="٢١ شباط ٢٠٢١، إعلان بلدي",
        description="قرية في منطقة أريحا. تتناول وثيقة مفهرسة مشروع توسيع الطريق الواصل بينها وبين مدينة أريحا.",
        refs="S120", claims="C113", gaps="G15", aliases="Ma'taram Maataram",
        state="verified", coordState="موضع سياقي في الوثيقة",
    ))
    for place_id, sources, items in [
        ("L01", "S114 S119 S120", "C110 C112 C113"),
        ("L02", "S119", "C112"), ("L03", "S113", "C109"),
    ]:
        places[place_id]["refs"] += " " + sources
        places[place_id]["claims"] += " " + items
    for key, items in [
        ("G06", "C112"), ("G09", "C111"),
        ("G10", "C109 C110"), ("G15", "C108 C109 C110 C111 C112 C113"),
    ]:
        gap = next(item for item in data["gaps"] if item["id"] == key)
        gap["claims"] = " ".join(dict.fromkeys((gap["claims"] + " " + items).split()))


def add_library_place_events(data):
    events = {item["id"]: item for item in data["timeline"]}
    events["T57"].update(
        refs=MAARIF_REFS, period="١٣١٦–١٣٢١هـ، خمسة أعداد",
        gregorianRange=(1898, 1904), description=LIBRARY_SUMMARY,
    )
    events["T61"]["refs"] += " S113"
    events["T61"]["claims"] += " C109"
    for before, key, era, period, years, title, description, refs, claims, places, topic, kind, gaps in [
        ("T06", "T83", "medieval", "القرن التاسع الهجري",
         None, "الكرساني والجامع والآبار في وصف سبط ابن العجمي",
         "تذكر مادة جبل أريحا وصول الماء من عين الكرساني إلى جامع البلدة وآبارها. ويشير المؤلف إلى مساجد وخانقاه.",
         "S114", "C110", "L01 L19", "المياه والمنشآت", "عصر المؤلف", "G10 G15"),
        ("T38", "T84", "modern", "عشرينيات القرن العشرين", (1920, 1929),
         "أريحا في وصف التقسيم الإداري عند كرد علي",
         "يذكر كرد علي أريحا وسرمين ومعرة مصرين كنواحٍ في قضاء إدلب من لواء حلب.",
         "S119", "C112", "L01 L02", "الإدارة", "فترة وصف التقسيم", "G06 G15"),
        ("T82", "T85", "modern", "٢١ شباط ٢٠٢١", (2021, 2021),
         "إعلان توسيع طريق أريحا–معترم",
         "تفهرس الذاكرة السورية إعلان مجلس المدينة عن المشروع وفتح باب الاعتراض بتاريخ ٢١ شباط ٢٠٢١.",
         "S120", "C113", "L01 L27", "الطرق والخدمات البلدية", "تاريخ الإعلان بحسب الحافظ", "G15"),
    ]:
        index = next(i for i, item in enumerate(data["timeline"]) if item["id"] == before)
        data["timeline"].insert(index, dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=description,
            refs=refs, claims=claims, places=places, topic=topic, dateKind=kind, gaps=gaps,
            level="verified", archive="",
        ))
    sort_timeline(data)


def update_library_place_articles(data):
    articles = {item["id"]: item for item in data["articles"]}
    for key, copy, refs, href, label in [
        ("ancient", "يعطي النص المفهرس لنقش كفرلاتا رقم ٦٨٤ تاريخ ٤٤٩م، ويقابل رقم ٢٧٣ عند برنتس. يتصل النقش بمنشأة النبع ذات الأعمدة عند كفرلاتا.",
         "S113", "claims.html#C109", "النقش في مجموعة جالابير وموترد"),
        ("medieval", "يذكر سبط ابن العجمي في وصف أريحا ماء الكرساني الواصل إلى الجامع والآبار، ويضيف ذكر الخانقاه. يساعد وصفه في متابعة المعالم وموضع مجرى الماء.",
         "S114", "timeline.html#T83", "الكرساني والجامع في كنوز الذهب"),
        ("ottoman", "يسجل تحرير ١٥٣٦ عين لازور في ناحية الزاوية. وتورد خمسة أعداد من سالنامة المعارف مكتبتَي شيخ ديب وعبد الكريم زاده في ناحية أريحا مع أعداد الكتب.",
         "S115 S121 " + MAARIF_REFS, "late-ottoman.html#J03", "مقابلة أعداد سالنامة المعارف"),
        ("modern", "يضع كرد علي أريحا ضمن نواحي قضاء إدلب في وصفه أوائل الانتداب. وتُظهر مقابلة الخرائط اسم البلدة في أربع لوحات من ١٧٥٤ إلى ١٩١٣، ثم تفصيل جوارها في خريطة ١٩٤٣.",
         "S119 S32 S29 S30 S31 S109", "witnesses.html#W11", "أريحا على خمس خرائط"),
        ("contemporary", "تُفهرس الذاكرة السورية إعلان مجلس مدينة أريحا سنة ٢٠٢١ عن مشروع توسيع الطريق إلى معترم وفتح باب الاعتراض.",
         "S120", "timeline.html#T85", "إعلان طريق أريحا–معترم"),
    ]:
        article = articles[key]
        article["text"].append((copy, refs))
        article["refs"] = " ".join(dict.fromkeys((article["refs"] + " " + refs).split()))
        article["related"].append((href, label))
