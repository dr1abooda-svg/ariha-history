"""Reading historical maps and tracing published witnesses to their sources."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline


POCOCKE = "https://archive.org/details/bim_eighteenth-century_inscriptionum-antiquarum_1752"
CIG = "https://omekas.mom.fr/s/digimom/item/90"
CIG_PDF = "https://omekas.mom.fr/files/original/60c215372cd7a671f7ec5e124cf853e0322c6b6c.pdf"
KAMIL = "https://rosettalibrary.com/ar/read/al-kamil-fi-al-tarikh/ar/611"
OTTOMAN_PLACE_INDEX = "https://www.devletarsivleri.gov.tr/cdn?fileId=1244"
HAMA_SHEET = "txu-pclmaps-oclc-6634114-lattaquie-hama-ni-36-24-ni.jpg"
HAMA_MAP = "https://maps.lib.utexas.edu/maps/ams/syria_200k/" + HAMA_SHEET
HAMA_CATALOG = (
    "https://commons.wikimedia.org/wiki/File:Map_by_the_US_Army_Map_Service_"
    "-_Lattaquie_Hama_-_syria_200k_-_" + HAMA_SHEET
)
WATER_2020 = "https://syrianmemory.org/archive/documents/64a525a2df3e780001a7d79d"
WATER_2022 = "https://syrianmemory.org/archive/documents/64a335e1df3e780001a71254"
WAQF_BOOK = "https://archive.org/download/fnn03/fnn260.pdf"
MAP_PLACES = "L01 L02 L03 L04 L05 L06 L07 L08"


def add_map_and_inscription_research(data, publication_date):
    for key, title, kind, url, direct, detail, scope, claims, gaps, places, events in [
        ("S105", "ريتشارد بوكوك، نشر نقشين فوق مدافن ريحا",
         "reference", POCOCKE, POCOCKE + "/page/n72/mode/1up",
         "Inscriptionum antiquarum Graec. et Latin. liber، لندن، ١٧٥٢، ص٦٥، الورقة الرقمية n72.",
         "قوبل رأس الموضع Reah والنصان المرقمان ١ و٢ في الصورة. النقل الأول هو أصل المدخل ٩١٥٠.",
         "C86 C97 C102", "G10 G15", "L01", "T65"),
        ("S106", "مجموعة النقوش اليونانية، نقش ريحا رقم ٩١٥٠",
         "reference", CIG, CIG_PDF + "#page=490",
         "Corpus inscriptionum Graecarum، مج٤، القسم XL، ١٨٧٧ بحسب الحافظ، ص٤٤٤، الملف ص٤٩٠.",
         "يقابل المحرر نقل بوكوك عن المدفن، ويعرض اقتراحًا للنص مع فجوات واضحة. المدخل ٩١٥١ المجاور يخص الرويحة.",
         "C86 C97 C102", "G10 G15", "L01", "T65"),
        ("S107", "ابن الأثير، الكامل في التاريخ، حصار بصرفوت وكفرلاثا",
         "reference", KAMIL, None,
         "حوادث ٥٤٢هـ، فصل ذكر ملك نور الدين محمود بن زنكي عدة مواضع من بلدة الفرنج.",
         "يرد اسم بصرفوت في النص الرقمي إلى جانب كفرلاثا في جملة الحصار.",
         "C103", "G09 G15", "L03 L20", "T79"),
        ("S108", "الأرشيف العثماني، معجم أسماء المواضع، مدخل Eriha/Riha",
         "catalog", OTTOMAN_PLACE_INDEX, OTTOMAN_PLACE_INDEX + "#page=168",
         "Kaynaklarıyla Osmanlı Coğrafyası Yer Adları Sözlüğü، إسطنبول ٢٠٢٠، نشر ٨، ص١٦٢، الملف ص١٦٨.",
         "قوبلت صيَغ المدخل السوري وتصنيفاته الإدارية المجمعة مع مدخل أريحا فلسطين في السطر السابق.",
         "C104", "G03 G06 G13 G15", "L01", ""),
        ("S109", "خريطة اللاذقية–حماة، أريحا والقرى المجاورة",
         "historicmap", HAMA_CATALOG, HAMA_MAP,
         "Lattaquie–Hama، لوحتا NI 36-XXIV وNI 37-XIX، مقياس ١:٢٠٠٬٠٠٠. راجعها مكتب المسح وطبعتها سرية المسح ٥١٢ في نيسان ١٩٤٣.",
         "قُرئت أريحا وإدلب وكفرلاتا ومعربليت ومعرزاف ومنطف وسرجة ومجدليا في القطاع الشمالي من اللوحة، قرب خط الشبكة ٤٣.",
         "C105", "G15", MAP_PLACES, "T80"),
        ("S110", "مجلس مدينة أريحا، إعلان موعد ضخ المياه",
         "reference", WATER_2020, None,
         "الذاكرة السورية، SMI/A200/589928، الإعلان مفهرس في ٢٨ آب ٢٠٢٠.",
         "فُحصت بطاقة الأرشيف التي تسند الإعلان إلى مجلس المدينة. فيها عنوان الإعلان وتاريخه ونطاقه.",
         "C106", "G15", "L01", "T81"),
        ("S111", "مجلس مدينة أريحا، إعلان التسجيل على عدادات المياه",
         "reference", WATER_2022, None,
         "الذاكرة السورية، SMI/A200/589782، الإعلان رقم ٧٤٩، مفهرس في ٣١ تموز ٢٠٢٢.",
         "فُحصت بطاقة الإعلان التي تسند فتح التسجيل إلى مجلس المدينة وتحدد رقم الوثيقة وتاريخها.",
         "C106", "G15", "L01", "T82"),
        ("S112", "فهمي عبد العليم، ملحق وثيقة وقف المؤيد في كتاب جامع المؤيد شيخ",
         "reference", "https://ci.nii.ac.jp/ncid/BC15825655", WAQF_BOOK + "#page=116",
         "مطابع هيئة الآثار المصرية، القاهرة ١٩٩٤، ISBN 9772351706، ص١١٤، الملف ص١١٦.",
         "يذكر الباحث تاريخ الوثيقة ويحدد نطاق مقتطفاته المنشورة. تبدأ صور منتخبات الوثيقة بالشكل ١٢٧ في الملف ص٢٥٢.",
         "C84 C107", "G07", "L01", "T09"),
    ]:
        source = dict(
            id=key, title=title, type=kind, kind="شاهد موثّق", detail=detail, url=url,
            access="المصدر لدى الحافظ أو الناشر", available="الموضع المبيّن في البطاقة متاح.",
            accessCode="read", statusDate=publication_date, checkScope=scope, workKey=key,
            sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        )
        if direct:
            source["direct"] = direct
        data["sources"].append(source)

    data["claims"].extend([
        ["C102", "الآثار والنقوش", "١٧٥٢م وطبعات لاحقة",
         "تعيين أصل النقل المطبوع لنقش المدفن جنوب أريحا",
         "يظهر في ص٦٥ لبوكوك نقل نقشين مرقمين تحت عنوان مدافن Reah قرب حلب. يقابل النقش الأول المدخل ٩١٥٠ من مجموعة النقوش اليونانية ورقم ١٨٣٣ عند وادينغتون. ويطابقه برنتس برقمه ٢٨٢، ويقترح له تأريخ آب ٤٢٢م. تظل مطابقة النقش الثاني بمدفن بعينه بحاجة إلى بحث.",
         "verified", "S105 S106 S100 S84"],
        ["C103", "الجغرافيا والحصون", "٥٤٢هـ / ١١٤٧–١١٤٨م",
         "بصرفوت وكفرلاثا في سياق حصار نور الدين عند ابن الأثير",
         "يروي ابن الأثير في حوادث ٥٤٢هـ حصار موضع يسميه بصرفوت مع كفرلاثا. يتقارب الرسم مع بسرفوث عند ياقوت، وتتفق الإشارتان على سياق نور الدين. يبقى تاريخ فتح الحصن وموقعه الدقيق بحاجة إلى شاهد آخر.",
         "verified", "S107 S101 S93"],
        ["C104", "أسماء المواضع والإدارة", "الفهرس العثماني المنشور سنة ٢٠٢٠م",
         "أريحا السورية في معجم أسماء المواضع العثمانية",
         "يورد المعجم في ص١٦٢ مدخل Eriha/Riha في لواء حلب، ويرسم الاسم أريحا وأريحه وريحا وريحه، مع أوصاف مركز البلدة والناحية والقضاء. يضع أريحا فلسطين في مدخل مستقل يحيل إلى القدس. تجتمع الصفات الإدارية في المعجم بلا تاريخ منفرد لكل صفة في هذا المدخل.",
         "verified", "S108"],
        ["C105", "الخرائط والطرق", "نيسان ١٩٤٣",
         "أريحا وسبعة مواضع حولها في لوحة اللاذقية–حماة",
         "تظهر أريحا باسم ERIHA وإدلب إلى شمالها، وتظهر كفرلاتا ومعربليت ومعرزاف ومنطف وسرجة ومجدليا في محيطها. يرسم خط الطريق الرئيسي اتصال أريحا بإدلب. توثق اللوحة مواضع الأسماء والطرق بمقياس ١:٢٠٠٬٠٠٠ وتاريخ مراجعة الرسم.",
         "verified", "S109"],
        ["C106", "الخدمات البلدية", "آب ٢٠٢٠ وتموز ٢٠٢٢",
         "إعلانان بلديان عن ضخ المياه وعداداتها في مدينة أريحا",
         "تفهرس الذاكرة السورية إعلانين لمجلس المدينة عن موعد ضخ المياه في ٢٨ آب ٢٠٢٠ وفتح التسجيل على العدادات في ٣١ تموز ٢٠٢٢. تثبت البطاقتان موضوع الإعلان وتاريخه كما ورد في الفهرس. يبقى التنفيذ وعدد الاشتراكات خارج ما تثبته البطاقتان.",
         "verified", "S110 S111"],
        ["C107", "الأوقاف", "٤ جمادى الآخرة ٨٢٣هـ بحسب ملحق الوثيقة",
         "ملحق جامع المؤيد شيخ يحدد ما نشره من وثيقة الوقف",
         "يصف الملحق وثيقة تقع في ١٬١٤٢ سطرًا وتضم أملاكًا في مصر والشام. نشر الباحث مقتطفات لوصف الجامع ووظائفه وتاريخ الوثيقة. ويتجاوز النقل السطور ٦٣–٤٨٢ في القسم المعني. يبقى تعيين موضع ريحا في كامل الحجة ومقابلته بقيد تحرير ١٥٣٦ مطلوبًا.",
         "verified", "S112 S83 S03"],
    ])
    update_map_records(data)
    add_map_events(data)
    expand_inscription_comparison(data)
    update_map_articles(data)
    apply_gap_reviews(data, Path("map-and-inscription-reviews.json"))


def update_map_records(data):
    claims = {item[0]: item for item in data["claims"]}
    claims["C86"][6] += " S105 S106"
    claims["C97"][6] += " S105 S106"
    claims["C98"][6] += " S107"
    claims["C84"][6] += " S112"
    claims["C84"][4] += " وتوضح طبعة ١٩٩٤ نطاق المقتطفات المنشورة من وثيقة تذكر أملاك المؤيد في مصر والشام."
    next(item for item in data["sources"] if item["id"] == "S107")["relatedClaims"].append("C98")

    data["places"].append(dict(
        id="L26", name="منطقة أريحا", lat=None, lon=None, kind="context", coordSource="", coordURL="",
        period="٢٠٠٤م؛ إحالات خدمية معاصرة",
        description="وحدة تعداد تضم في جداول ٢٠٠٤ نواحي مركز أريحا وإحسم ومحمبل. يرد اسم أريحا أيضًا في نطاق تقرير إغاثة متعدد المناطق، وتبقى حصة كل موضع داخل المنطقة غير مفصّلة.",
        refs="S54 S55 S56 S103", claims="C27 C100", gaps="G12 G15",
        aliases="Ariha district منطقة اريحا", state="verified", coordState="وحدة إدارية موثقة نصيًا",
    ))
    for place in data["places"]:
        if place["id"] in MAP_PLACES.split():
            place["refs"] += " S109"
            place["claims"] += " C105"
    city = next(item for item in data["places"] if item["id"] == "L01")
    city["refs"] += " S105 S106 S108 S110 S111"
    city["claims"] += " C102 C104 C106"
    fort = next(item for item in data["places"] if item["id"] == "L20")
    fort["refs"] += " S107"
    fort["claims"] += " C103"

    sources = {item["id"]: item for item in data["sources"]}
    sources["S103"]["relatedPlaces"] = ["L26"]
    for key in ("S54", "S55", "S56"):
        sources[key]["relatedPlaces"].append("L26")

    data["evidence"].append(dict(
        id="D13", category="original-map", period="١٩٤٣م",
        title="أريحا في خريطة اللاذقية–حماة",
        detail="تظهر ERIHA على الطريق جنوب إدلب. وفي القطاع نفسه كفرلاتا ومعربليت ومعرزاف ومنطف وسرجة ومجدليا.",
        refs="S109", locator="القطاع الشمالي قرب خط الشبكة ٤٣؛ مقياس ١:٢٠٠٬٠٠٠",
        url=HAMA_MAP, state="linked-scan",
        limit="صورة تحققت فيها أسماء المواضع المذكورة. حدود البلدة وخط الطريق يعكسان رسم ١٩٤٣ ومقياسه.",
        rights="الخريطة لدى مكتبة جامعة تكساس، PCL Map Collection.",
    ))
    for key, added in [
        ("G06", "C104"), ("G07", "C107"), ("G09", "C103"), ("G10", "C102"),
        ("G13", "C104"), ("G15", "C102 C103 C104 C105 C106"),
    ]:
        gap = next(item for item in data["gaps"] if item["id"] == key)
        gap["claims"] = " ".join(dict.fromkeys((gap["claims"] + " " + added).split()))


def add_map_events(data):
    events = {item["id"]: item for item in data["timeline"]}
    events["T65"]["refs"] += " S105 S106"
    events["T65"]["claims"] += " C102"
    events["T09"]["refs"] += " S112"
    events["T09"]["claims"] += " C107"
    events["T24"]["places"] += " L26"
    events["T78"]["places"] = "L26"
    for before, key, era, period, years, title, description, refs, claims, places, topic, kind, gaps in [
        ("T66", "T79", "medieval", "٥٤٢هـ / ١١٤٧–١١٤٨م", (1147, 1148), "بصرفوت وكفرلاثا في خبر الحصار",
         "يذكر ابن الأثير بصرفوت وكفرلاثا في سياق حصار نور الدين، ضمن حوادث ٥٤٢هـ.",
         "S107", "C103", "L03 L20", "الجغرافيا والحصون", "سنة سياق الرواية", "G09 G15"),
        ("T24", "T80", "modern", "نيسان ١٩٤٣", (1943, 1943), "أريحا والقرى المحيطة في لوحة اللاذقية–حماة",
         "تسمي اللوحة أريحا وإدلب وست قرى مجاورة، وترسم طريقًا رئيسيًا بين أريحا وإدلب.",
         "S109", "C105", MAP_PLACES, "الخرائط والطرق", "تاريخ طبع اللوحة", "G15"),
        ("T78", "T81", "modern", "٢٨ آب ٢٠٢٠", (2020, 2020), "إعلان بلدي عن موعد ضخ المياه",
         "تفهرس الذاكرة السورية إعلانًا لمجلس مدينة أريحا حول موعد الضخ في المدينة.",
         "S110", "C106", "L01", "المياه والخدمات البلدية", "تاريخ الإعلان بحسب الحافظ", "G15"),
        ("T78", "T82", "modern", "٣١ تموز ٢٠٢٢", (2022, 2022), "إعلان بلدي عن التسجيل على عدادات المياه",
         "تفهرس الذاكرة السورية الإعلان رقم ٧٤٩ لمجلس مدينة أريحا عن فتح التسجيل.",
         "S111", "C106", "L01", "المياه والخدمات البلدية", "تاريخ الإعلان بحسب الحافظ", "G15"),
    ]:
        index = next(i for i, item in enumerate(data["timeline"]) if item["id"] == before)
        data["timeline"].insert(index, dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=description,
            refs=refs, claims=claims, places=places, topic=topic, dateKind=kind, gaps=gaps,
            level="verified", archive="",
        ))
    sort_timeline(data)


def expand_inscription_comparison(data):
    comparison = next(item for item in data["comparisons"] if item["id"] == "W10")
    comparison["title"] = "نقش مدفن جنوب ريحا من بوكوك إلى برنتس"
    comparison["finding"] = (
        "قوبلت صورة نقل بوكوك في ص٦٥ مع CIG 9150 ونشر وادينغتون وبرنتس. "
        "يتفق نشر النقش على موضعه عند مدافن ريحا. وصف وادينغتون ما رآه في زيارة ١٨٦١، "
        "ويظل تاريخ آب ٤٢٢م قراءة ترجيحية عند برنتس."
    )
    comparison["sides"].insert(0, (
        "S105", "ص٦٥، النقش الأول، الورقة الرقمية n72", "أقدم نقل مطبوع قوبل في الأرشيف",
        "يظهر نقل نقشين مرقمين تحت وصف مدافن فوق قرية Reah قرب حلب.",
        "النقش الأول هو المطابق للمدخل ٩١٥٠. بقيت هوية النقش الثاني قيد البحث.",
    ))
    comparison["sides"].insert(-1, (
        "S106", "ص٤٤٤، الملف ص٤٩٠، رقم ٩١٥٠", "مقابلة تحريريّة منشورة",
        "يحيل المدخل مباشرة إلى نقل بوكوك ص٦٥ ويترك فجوات في النص المقترح.",
        "يميز المدخل نقش ريحا من نقش الرويحة الذي يليه برقم ٩١٥١.",
    ))


def update_map_articles(data):
    articles = {item["id"]: item for item in data["articles"]}
    for key, copy, refs, href, label in [
        ("ancient", "تعيّن نقل بوكوك المطبوع في ص٦٥ سنة ١٧٥٢، وقوبل النقش الأول منه بالمدخل ٩١٥٠ في مجموعة النقوش اليونانية. ويبقى تأريخ آب ٤٢٢م اقتراحًا في قراءة برنتس.",
         "S105 S106", "witnesses.html#W10", "سلسلة نشر نقش المدفن"),
        ("medieval", "يورد ابن الأثير في حوادث ٥٤٢هـ حصار بصرفوت وكفرلاثا في خبر نور الدين. ويتقارب رسم بصرفوت مع بسرفوث التي يضعها ياقوت في جبال بني عليم.",
         "S107", "timeline.html#T79", "خبر بصرفوت وكفرلاثا"),
        ("ottoman", "يميّز معجم الأرشيف العثماني أريحا السورية في لواء حلب ويدوّن صيغًا مختلفة لاسمها. وفي متابعة قيد الوقف لسنة ١٥٣٦، تعيّن موضع الملحق المنشور لوثيقة المؤيد شيخ وأرقام السطور التي نقلها الباحث.",
         "S108 S112", "archive-access.html#A15", "مدخل الوثائق وملحق وقف المؤيد"),
        ("modern", "تظهر أريحا وإدلب وكفرلاتا والقرى المجاورة في لوحة اللاذقية–حماة المطبوعة سنة ١٩٤٣. تُقرأ من اللوحة أسماء المواضع ومسار الطريق المرسوم بين أريحا وإدلب.",
         "S109", "evidence.html#D13", "خريطة أريحا سنة ١٩٤٣"),
        ("contemporary", "تفهرس الذاكرة السورية إعلانين لمجلس مدينة أريحا عن ضخ المياه في آب ٢٠٢٠ والتسجيل على العدادات في تموز ٢٠٢٢. يخص الإعلانان نطاق المدينة.",
         "S110 S111", "timeline.html#T82", "إعلانات المياه البلدية"),
    ]:
        article = articles[key]
        article["text"].append((copy, refs))
        article["refs"] = " ".join(dict.fromkeys((article["refs"] + " " + refs).split()))
        article["related"].append((href, label))
