"""Collated place-name, excavation, cartographic and endowment witnesses."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from fiscal_geography_research import TD397
from local_memory import sort_timeline

IBN_SAD = (
    "https://scribetools.com/en/library/sira-history/"
    "%D9%85%D9%83%D8%AA%D8%A8%D8%A9-%D8%A7%D9%84%D8%AE%D8%A7%D9%86%D8%AC%D9%8A"
    "-%D8%A8%D8%A7%D9%84%D9%82%D8%A7%D9%87%D8%B1%D8%A9/a66aba9at_06-0c9627c7/text/0016"
)
MOUNTAIN_DESCRIPTION = "https://turath.io/book/1160?page=543"
WAQF_TABLE = TD397 + "#page=62"
WAQF_INDEX = TD397 + "#page=72"
MASTUMA_PAPER = "https://doi.org/10.5356/orient.47.91"
MASTUMA_PLAN = "https://www.jstage.jst.go.jp/article/orient/47/0/47_91/_pdf#page=4"
ISTAMAK_TEXT = "https://turath.io/book/1160?page=541"
ARROWSMITH = (
    "https://www.davidrumsey.com/luna/servlet/detail/"
    "RUMSEY~8~1~233561~5509706%3AUpper-Sheet--A-Sketch-of-the-Countr"
)
ARROWSMITH_DETAIL = (
    "https://www.davidrumsey.com/luna/servlet/iiif/RUMSEY~8~1~233561~5509706/"
    "7700,3700,1500,1450/1500,/0/default.jpg"
)
LEVANT_HISTORY = "https://www.les-tirailleurs.fr/documents/55171138-f900-44e5-a1dc-8d8f1744a6a2/telecharger"
FIGS_REPORT = "https://sana.sy/economy/2274891/"
MARKET_REPORT = "https://sana.sy/locals/2326817/"

MOUNTAIN_FINDING = (
    "ينسب ابن العديم اسم الجبل إلى بني عليم من كلب ويعزوه إلى نزولهم فيه. ويكتب في ترجمة حمل بن سعدانة "
    "على سبيل الظن أنه من الجبل. تذكر ترجمة ابن سعد نسب حمل ووفادته، وتورد ترجمة ابن حجر دومة الجندل. "
    "ويظهر اسم جبل بني عليم في دفتر حلب سنة ١٥٣٦ عنوانًا لناحية. يبقى موضع إقامة حمل بحاجة إلى شاهد صريح."
)
WAQF_FINDING = (
    "ينصّ رأس قيد ريحا سنة ١٥٣٦ على أن نفس ريحا كلها وقف على جامع السلطان المؤيد في مصر. "
    "وفي السطر ٦٩ من جدول منشور عن دفتر أوقاف KKA 556، يظهر مبلغ ٦٤٬٤٦١ في خانة إيراد الجامع. "
    "يعرض الجدول الإيراد باسم الجامع، وتحتاج حصة ريحا إلى بنود الإيراد في صفحات الدفتر الأصلية."
)
MASTUMA_FINDING = (
    "يسجل نيشياما مجمّع المبنى b4-1 في القطاع الرابع من تل المسطومة، جنوب التل، في الطبقة I-2 من العصر الحديدي الثاني. "
    "يعرض مخطط التل موضع المبنى. ويذكر أن التقرير النهائي رجّح وظيفة سكنية لشخص ذي مكانة، "
    "بينما يطرح في إعادة التحليل احتمال المعبد المحلي ووظيفة عامة."
)
ISTAMAK_FINDING = (
    "يذكر ابن العديم في وصف جبل السماق قرية إصطمك ويصف فيها منشأة كبيرة للماء من الحجر على قناطر، "
    "وينسب البناء إلى الروم. تعرّف حاشية طبعة الفرقان إصطمك بقرية المسطومة بين إدلب وأريحا. "
    "تضع خريطة أوتشا المسطومة شمال أريحا ضمن ناحية مركز إدلب. ويبقى موضع المنشأة وتأريخها الميداني مطلوبين."
)
MAP_FINDING = (
    "يقرأ في اللوحة الشمالية المنشورة سنة ١٨١٥ اسم Rhia or Rea جنوب غربي Edlip or Eglib، "
    "وتظهر Nachliah بين الموضعين وSturmin إلى الشرق من ريحا. تحمل اللوحة سنة ١٨١٤ في عنوانها. "
    "تفيد مواضع الأسماء في المقارنة وتبقى المسافات والمسارات التقريبية رهن المقابلة."
)
MODERN_FINDING = (
    "يضع إريك دو فلوريان في تجميعه المنشور سنة ٢٠٢٣ أريحا باسم Eriha ونحليا باسم Nahliya على رسم "
    "مرافق لأخبار آذار ١٩٢١، ويذكر واقعة أريحا في ١٤ آذار. تاريخ الرسم يعود إلى التجميع الحديث. "
    "ولم تُقابل يوميات تلك الواقعة من سلسلة 4H."
)
FIGS_FINDING = (
    "في ٣٠ آب ٢٠٢٥، نقلت سانا عن مندوب اتحاد فلاحي إدلب في معرض دمشق الدولي ذكر التين المجفف ضمن منتجات "
    "مناطق أريحا وجبل الزاوية المعروضة. يذكر ابن العديم التين بين أشجار جبل السماق، ويورده الغزي ضمن أشجار جبل الزاوية. "
    "تصف الشواهد محصولًا في ثلاثة أزمنة، وتحتاج متابعة حجم الإنتاج وأساليب التجفيف إلى بيانات محلية."
)
MARKET_FINDING = (
    "في ١١ تشرين الثاني ٢٠٢٥، قال رئيس مجلس مدينة أريحا لسانا إن البلدية وجّهت إنذارات لأصحاب المحال "
    "المخالفة وأعطتهم أسبوعًا لتسوية أوضاعهم. يتناول الخبر تنظيم الشوارع والأرصفة والسوق. "
    "وتحتاج نتائج الحملة إلى متابعة بوثائق البلدية أو رصد لاحق."
)

SOURCES = [
    ("S134", "ابن سعد، الطبقات الكبير، ترجمة حمل بن سعدانة", IBN_SAD, IBN_SAD,
     "تحقيق علي محمد عمر، مكتبة الخانجي، ج٦، الترجمة ١٣٤٩.",
     "تذكر الترجمة نسب حمل ووفادته. وسند الخبر عند ابن العديم يحيل إلى ابن سعد.",
     "C19 C125", "G09", "L15", "T02", "S134", None),
    ("S135", "دفتر ٣٩٧، جدول إيراد جامع المؤيد في مصر", TD397, WAQF_TABLE,
     "مقدمة المجلد الأول، ص٥٤ (الملف ص٦٢)، سطر ٦٩. منهج تأريخ KKA 556 في ص٥٢ (الملف ص٦٠).",
     "نقل تحريري لجدول مبني على KKA 556 نحو ١٥٥٠. خانة الإيراد ٦٤٬٤٦١، وخانتا المصاريف والباقي شرطة.",
     "C126", "G07", "L01", "T12", "S01", "S01"),
    ("S136", "نيشياما، مجمّع مبنى العصر الحديدي في تل المسطومة", MASTUMA_PAPER, MASTUMA_PLAN,
     "Shin’ichi Nishiyama، ORIENT 47 (2012)، ص٩١–١٢٣، خصوصًا ص٩٣–٩٥ والشكل ٢. DOI 10.5356/orient.47.91.",
     "مخطط طبقة I-2 ومقابلة تفسير وظيفة المبنى بالتقرير النهائي. تُعامل وظيفة المعبد على أنها تفسير الباحث.",
     "C127", "G10 G15", "L30", "T92", "S136", None),
    ("S137", "ابن العديم، منشأة الماء في إصطمك", ISTAMAK_TEXT, ISTAMAK_TEXT,
     "بغية الطلب، طبعة الفرقان، ج١، ص٥٥٣، خبر جبل السماق. الحاشية ٦ تعرّف الموضع بالمسطومة.",
     "يصف النص بناءً حجريًا على قناطر وينسبه إلى الروم. تعيين إصطمك بالمسطومة في الحاشية من عمل المحقق.",
     "C128 C131", "G10 G15", "L16 L30", "T93", "S09", "S09"),
    ("S138", "آرَون أروسمِث، أريحا في اللوحة الشمالية المنشورة ١٨١٥", ARROWSMITH, ARROWSMITH_DETAIL,
     "A Sketch of the Countries between Jerusalem and Aleppo، اللوحة الشمالية، لندن. مجموعة ديفيد رمزي، 6730.001.",
     "قرئت صيغ Rhia or Rea وEdlip or Eglib وNachliah وSturmin في صورة من اللوحة. يظهر ١٨١٤ في العنوان، وسنة النشر ١٨١٥.",
     "C129", "G15", "L01 L02", "T94", "S138", None),
    ("S139", "إريك دو فلوريان، أريحا في تجميع أخبار آذار ١٩٢١", LEVANT_HISTORY, LEVANT_HISTORY + "#page=16",
     "Levant 1917–1939، 19e RTA، النسخة الثانية بتاريخ ١٧ آذار ٢٠٢٣، ص١٥ (الملف ص١٦). قائمة المصادر ص٢٧.",
     "قُرئ الرسم الحديث والخبر من التجميع. تحيل قائمته إلى سجلات العمليات في سلسلة 4H لدى الأرشيف العسكري الفرنسي.",
     "C130", "G15", "L01", "T95", "S139", None),
    ("S140", "سانا، ذكر تين أريحا وجبل الزاوية في معرض دمشق", FIGS_REPORT, FIGS_REPORT,
     "خبر ٣٠ آب ٢٠٢٥، قسم الاقتصاد، تصريح مندوب اتحاد فلاحي إدلب.",
     "يثبت الخبر ذكر التين المجفف في المشاركة. بيانات المساحة والإنتاج والتوزيع خارج نطاق التصريح.",
     "C131", "G15", "L01 L12", "T96", "S140", None),
    ("S141", "سانا، تنظيم الأرصفة والسوق في أريحا", MARKET_REPORT, MARKET_REPORT,
     "خبر ١١ تشرين الثاني ٢٠٢٥، إدلب، فقرتا التصريح ومهلة الأسبوع.",
     "نقل تصريح رئيس مجلس المدينة عن الإجراء والمهلة وشهادة صاحب محل عن الازدحام.",
     "C132", "G15", "L01", "T97", "S141", None),
]

CLAIMS = [
    ["C125", "الأنساب والجغرافيا", "القرن الأول الهجري في الترجمة، والقرن السابع الهجري في الوصف",
     "نسبة اسم جبل بني عليم في المصادر المقابلة", MOUNTAIN_FINDING, "verified", "S134 S11 S69 S60 S27 S17"],
    ["C126", "الأوقاف", "١٥٣٦م ونحو ١٥٥٠م",
     "إيراد جامع المؤيد في جدول الأوقاف المنشور", WAQF_FINDING, "verified", "S03 S135 S04 S112"],
    ["C127", "الآثار القديمة", "العصر الحديدي الثاني، نشر التحليل سنة ٢٠١٢",
     "مجمّع مبنى في تل المسطومة", MASTUMA_FINDING, "verified", "S136"],
    ["C128", "الجغرافيا والتراث", "القرن السابع الهجري في النص",
     "منشأة الماء في إصطمك عند ابن العديم", ISTAMAK_FINDING, "verified", "S137 S131"],
    ["C129", "الحدود والخرائط", "١٨١٥م، نشر اللوحة",
     "ريحا وإدلب في اللوحة الشمالية لأروسمث", MAP_FINDING, "verified", "S138"],
    ["C130", "الجغرافيا التاريخية", "آذار ١٩٢١م، من تجميع سنة ٢٠٢٣",
     "أريحا ونحليا في رسم مرافق لتجميع أخبار سنة ١٩٢١", MODERN_FINDING, "indirect", "S139"],
    ["C131", "الزراعة والاقتصاد", "القرن السابع الهجري ومطلع القرن العشرين و٢٠٢٥م",
     "ذكر التين في وصف الجبل وفي مشاركة معاصرة", FIGS_FINDING, "verified", "S137 S17 S140"],
    ["C132", "الخدمات البلدية", "١١ تشرين الثاني ٢٠٢٥م",
     "إجراء بلدي لتنظيم شوارع السوق وأرصفته", MARKET_FINDING, "verified", "S141"],
]


def add_place_name_and_waqf_research(data, publication_date):
    for key, title, url, direct, detail, scope, claims, gaps, places, events, work, shared in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=detail,
            type="reference", kind="شاهد موثّق", access="المصدر لدى الحافظ أو الناشر",
            available="الموضع المبيّن في البطاقة متاح.", accessCode="read", statusDate=publication_date,
            checkScope=scope, workKey=work, sharedAccess=shared, relatedClaims=claims.split(),
            relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend(CLAIMS)
    claims = {item[0]: item for item in data["claims"]}
    claims["C19"][4] = (
        "يذكر ابن سعد نسب حمل بين بني عليم من كلب ووفادته. ويذكر ابن حجر دومة الجندل. "
        "يرجح ابن العديم أن حملًا كان من جبل بني عليم، وتبقى الإقامة في الجبل أو في ريحا بحاجة إلى شاهد."
    )
    claims["C19"][6] = "S134 S11 S69"
    claims["C20"][4] = "ينسب ابن العديم اسم الجبل إلى بني عليم من كلب. يبقى سكن حمل بن سعدانة فيه أو في ريحا غير مثبت."
    claims["C20"][6] = "S60 S11 S69 S134 S27"
    claims["C33"][2:5] = [
        "نحو ١٥٥٠م",
        "ريحا في فهرس دفتر أوقاف TK KKA 556",
        "يفهرس الدليل «سرمين وريحا» في خانة القضاء عند الورقة ١٤٢أ، ويجمع ريحا والزاوية والروج في خانة النواحي "
        "بين ١٣ب و١٤أ. ويذكر ناحية جبل بني عليم عند ١٤٥ب. رجّح المحقق تاريخ الدفتر بمقابلته مع TD 454.",
    ]
    sources = {item["id"]: item for item in data["sources"]}
    sources["S11"].update(
        title="ابن العديم، بغية الطلب، ترجمة حمل بن سعدانة",
        detail="ج٦ ص٢٩٦٤. يرجح المؤلف صلة حمل بجبل بني عليم. نقل خبر الوفادة بإسناد يمر بابن سعد.",
        accessCode="read", access="نص رقمي", available="نص ترجمة ابن العديم متاح.",
        checkScope="قوبل موضع الترجيح بترجمة ابن سعد (S134) ونسبة ابن حجر (S69).",
        statusDate=publication_date,
    )
    sources["S11"]["relatedClaims"].append("C125")
    sources["S60"]["relatedClaims"].append("C125")
    sources["S131"]["relatedClaims"].append("C128")
    sources["S131"]["relatedPlaces"].append("L30")
    next(item for item in data["archives"] if item["id"] == "tk-kka556").update(
        year="نحو ١٥٥٠", page="١٤٢أ للقضاء، ١٣ب–١٤أ للنواحي، ١٤٥ب لجبل بني عليم",
        description="فهرس المواضع ونقل جدول إيراد جامع المؤيد. أوراق الدفتر الأصلية مطلوبة.", refs="S08 S04 S135",
    )
    next(item for item in data["timeline"] if item["id"] == "T02").update(
        description=claims["C19"][4], refs="S134 S11 S69", claims="C19 C20 C125",
    )
    next(item for item in data["timeline"] if item["id"] == "T12").update(
        period="نحو ١٥٥٠م", description=claims["C33"][4] + " " + WAQF_FINDING,
        refs="S04 S08 S135", claims="C33 C126", dateKind="تأريخ مرجّح بمقابلة الدفاتر",
    )
    add_places_and_timeline(data)
    add_comparisons(data)
    update_period_articles(data)

    gaps = {item["id"]: item for item in data["gaps"]}
    for key, added in [("G07", "C126"), ("G09", "C125"), ("G10", "C127 C128"),
                       ("G15", "C127 C128 C129 C130 C131 C132")]:
        gaps[key]["claims"] += " " + added
    gaps["G07"]["known"] += " ويورد جدول الأوقاف إيراد جامع المؤيد في KKA 556 ويرشد الفهرس إلى أوراق ريحا."
    gaps["G07"]["missing"] = "كامل حجة ٩٣٨ وأصول أوراق KKA 556، وبنود حساب الإيراد التي تعيّن حصة ريحا."
    gaps["G09"].update(
        known=MOUNTAIN_FINDING,
        missing="شاهد مستقل يعيّن موطن حمل بن سعدانة. حدود الجبل والناحية موضوع الفجوة G15.",
        reason="يفرّق الوصف الجغرافي عند ابن العديم بين أصل التسمية في نصه، وموطن حمل الذي رجّحه في ترجمته.",
    )
    gaps["G10"]["known"] += " ووصف ابن العديم منشأة ماء في إصطمك، وبيّن مخطط التنقيب موضع مبنى العصر الحديدي في تل المسطومة."
    apply_gap_reviews(data, Path("place-name-and-waqf-reviews.json"))


def add_places_and_timeline(data):
    data["places"].append(dict(
        id="L30", name="المسطومة وتلّها", lat=None, lon=None, kind="context", coordSource="", coordURL="",
        period="العصر الحديدي الثاني، والقرن السابع الهجري، وخريطة سنة ٢٠١٧",
        description="تقع المسطومة شمال أريحا في خريطة أوتشا. يعرض تقرير التنقيب مخطط تل المسطومة، "
                    "وتصف رواية ابن العديم منشأة ماء في القرية التي تعرّفها حاشية التحقيق بالمسطومة.",
        refs="S136 S137 S131", claims="C127 C128", gaps="G10 G15",
        aliases="إصطمك تل المسطومة Mastuma Mastumeh Istamak", state="verified",
        coordState="القرية على خريطة مرجعية والتل في مخطط أثري",
    ))
    city = next(item for item in data["places"] if item["id"] == "L01")
    city["refs"] += " S135 S138 S139 S140 S141"
    city["claims"] += " C126 C129 C130 C131 C132"
    mountain = next(item for item in data["places"] if item["id"] == "L15")
    mountain["refs"] += " S134"
    mountain["claims"] += " C125"
    data["evidence"].append(dict(
        id="D15", category="original-map", period="١٨١٥م",
        title="ريحا وإدلب على اللوحة الشمالية لأروسمث", detail=MAP_FINDING, refs="S138",
        locator="مجموعة ديفيد رمزي، 6730.001، تفصيل حول ريحا وإدلب",
        url=ARROWSMITH_DETAIL, state="linked-scan",
        limit="تبيّن اللوحة صيغة اسم ريحا وموضعه النسبي. حدود الناحية وتاريخ المسالك يحتاجان إلى مصادر أخرى.",
        rights="رابط للصورة لدى مجموعة ديفيد رمزي للخرائط، مكتبات ستانفورد.",
    ))
    events = [
        ("T92", "ancient", "T01", "العصر الحديدي الثاني", None, "مبنى تل المسطومة في مخطط التنقيب",
         MASTUMA_FINDING, "S136", "C127", "L30", "G10 G15", "الآثار", "طبقة أثرية", "verified"),
        ("T93", "medieval", "T04", "القرن السابع الهجري", None, "منشأة الماء في إصطمك",
         ISTAMAK_FINDING, "S137 S131", "C128", "L16 L30", "G10 G15", "المياه والمعالم", "عصر المؤلف", "verified"),
        ("T94", "late", "T20", "١٨١٥م", (1815, 1815), "ريحا على خريطة أروسمث",
         MAP_FINDING, "S138", "C129", "L01 L02", "G15", "الخرائط", "سنة نشر الخريطة", "verified"),
        ("T95", "modern", None, "١٤ آذار ١٩٢١م", (1921, 1921), "أريحا في تجميع أخبار آذار ١٩٢١",
         MODERN_FINDING, "S139", "C130", "L01", "G15", "الجغرافيا", "تاريخ الخبر في تجميع حديث", "indirect"),
        ("T96", "modern", None, "٣٠ آب ٢٠٢٥م", (2025, 2025), "تين أريحا وجبل الزاوية في معرض دمشق",
         FIGS_FINDING, "S140 S137 S17", "C131", "L01 L12", "G15", "الزراعة", "تاريخ نشر التصريح", "verified"),
        ("T97", "modern", None, "١١ تشرين الثاني ٢٠٢٥م", (2025, 2025), "تنظيم الأرصفة والسوق في أريحا",
         MARKET_FINDING, "S141", "C132", "L01", "G15", "الخدمات البلدية", "تاريخ نشر التصريح", "verified"),
    ]
    for key, era, successor, period, years, title, copy, refs, claims, places, gaps, topic, date_kind, level in events:
        index = next((i for i, item in enumerate(data["timeline"]) if item["id"] == successor), len(data["timeline"]))
        data["timeline"].insert(index, dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=copy,
            refs=refs, claims=claims, places=places, gaps=gaps, topic=topic, dateKind=date_kind, level=level, archive="",
        ))
    sort_timeline(data)


def add_comparisons(data):
    data["comparisons"].extend([
        dict(
            id="W15", title="من أين أخذ جبل بني عليم اسمه؟",
            question="ماذا تقول التراجم والنصوص الجغرافية عن اسم الجبل وموطن حمل بن سعدانة؟",
            finding=MOUNTAIN_FINDING,
            links=[("research.html#G09", "نتيجة التحقيق"), ("claims.html#C19", "درجة إثبات الموطن"),
                   ("map.html#L15", "جبل بني عليم"), ("research.html#G15", "تتبّع حدود الناحية")],
            direct={"S60": MOUNTAIN_DESCRIPTION},
            sides=[
                ("S134", "الطبقات الكبير، الترجمة ١٣٤٩", "ترجمة",
                 "يدرج ابن سعد حملًا في بني عليم من كلب ويذكر وفادته.", "تبقى الإقامة في الجبل بحاجة إلى شاهد صريح."),
                ("S11", "بغية الطلب، ج٦ ص٢٩٦٤", "ترجمة",
                 "رجّح ابن العديم أن حملًا من جبل بني عليم.", "أورد المؤلف صلته بالجبل بصيغة الظن."),
                ("S60", "بغية الطلب، طبعة الفرقان، ج١ ص٥٥٥", "وصف الجبل",
                 "يعزو ابن العديم اسم الجبل إلى نزول بني عليم فيه.", "هذا بيان أصل الاسم عند المؤلف."),
                ("S27", "تحرير ٣٩٧، ص٣٤٣، الأصل ص٥٧٣", "قيد ناحية",
                 "يستخدم التحرير اسم جبل بني عليم عنوانًا لناحية.", "يثبت القيد الاستعمال الإداري سنة ١٥٣٦."),
                ("S17", "نهر الذهب، ج١ ص٤٠٤", "وصف من مطلع القرن العشرين",
                 "يورد الغزي جبل بني عليم اسمًا قديمًا، ويذكر تداول الزاوية والأربعين.", "تمتد مقارنة نطاق التسميات إلى الخرائط المؤرخة."),
            ],
        ),
        dict(
            id="W16", title="وقف جامع المؤيد بين قيد ريحا وجدول الأوقاف",
            question="أين يرد وقف ريحا؟ وكيف يحدد الجدول المنشور نطاق رقم الإيراد؟",
            finding=WAQF_FINDING,
            links=[("archives.html#tk-kka556", "بطاقة دفتر الأوقاف"), ("research.html#G07", "الأوراق المطلوبة"),
                   ("claims.html#C107", "ملحق حجة الوقف المنشور")],
            direct={"S03": TD397_IMAGE + "#page=151", "S04": WAQF_INDEX},
            sides=[
                ("S03", "الأصل ص٥٣٥، الجزء المصور ص١٥١", "رأس قيد ريحا",
                 "تخص عبارة الوقف نفس ريحا كلها لجامع السلطان المؤيد في مصر.", "القيد من سنة ١٥٣٦."),
                ("S135", "ص٥٤، الملف ص٦٢، سطر ٦٩", "جدول عن KKA 556",
                 "يورد الجدول اسم جامع المؤيد في مصر وإيرادًا قدره ٦٤٬٤٦١.", "تعيين حصة ريحا يتطلب بنود الإيراد في الدفتر."),
                ("S04", "ص٦٤، الملف ص٧٢", "فهرس دفتر الأوقاف",
                 "يضع الفهرس سرمين وريحا عند ١٤٢أ، ويذكر ريحا والزاوية والروج عند ١٣ب–١٤أ.",
                 "مواضع فهرسية للبدء بطلب النسخ."),
                ("S112", "مقدمة ملحق حجة الوقف، ص١١٤", "وصف ملحق منشور",
                 "يذكر المؤلف أن الملحق مقتطف مما يتصل بالجامع.", "يلزم كامل الحجة لتعيين نص أملاك الشام وموضع ريحا."),
            ],
        ),
        dict(
            id="W17", title="تل المسطومة وقرية إصطمك ومنشأة الماء",
            question="إلى أي فترة يعود كل شاهد من شواهد المسطومة؟",
            finding="يعيّن مخطط التنقيب مبنى من العصر الحديدي الثاني. وفي نص من القرن السابع الهجري وصف لمنشأة مياه في إصطمك. "
                    "تربط حاشية التحقيق اسم إصطمك بالمسطومة، وتظهر القرية شمال أريحا على خريطة أوتشا.",
            links=[("map.html#L30", "بطاقة المسطومة وتلها"), ("research.html#G10", "التحقق من موضع المنشأة")],
            sides=[
                ("S136", "ص٩٤–٩٥، الشكل ٢", "مخطط التنقيب",
                 "يعيّن مخطط طبقة I-2 موضع المبنى b4-1.", "وظيفة المبنى محل تفسيرين في التقرير وإعادة التحليل."),
                ("S137", "ج١ ص٥٥٣، خبر جبل السماق والحاشية ٦", "وصف وسيط وتعليق محقق",
                 "يصف ابن العديم منشأة ماء في إصطمك، وتربط الحاشية الاسم بالمسطومة.", "تبقى المنشأة بحاجة إلى تعيين ميداني."),
                ("S131", "لوحة ٢٩، أعلى الخريطة إلى شمال أريحا", "خريطة مرجعية",
                 "تظهر قرية المسطومة على اللوحة في ناحية مركز إدلب.", "تحدد اللوحة التجمع السكني في زمن إعدادها."),
            ],
        ),
    ])


def update_period_articles(data):
    articles = {item["id"]: item for item in data["articles"]}
    for key, copy, refs, href, label in [
        ("ancient", MASTUMA_FINDING, "S136", "witnesses.html#W17", "شواهد تل المسطومة"),
        ("medieval", MOUNTAIN_FINDING + " " + ISTAMAK_FINDING, "S134 S11 S69 S60 S27 S17 S137 S131",
         "witnesses.html#W15", "مقابلة اسم جبل بني عليم"),
        ("ottoman", WAQF_FINDING + " " + MAP_FINDING, "S03 S135 S04 S138",
         "witnesses.html#W16", "مقابلة وقف جامع المؤيد"),
        ("modern", MODERN_FINDING, "S139", "timeline.html#T95", "خبر أريحا في آذار ١٩٢١"),
        ("contemporary", FIGS_FINDING + " " + MARKET_FINDING, "S140 S137 S17 S141",
         "timeline.html#T96", "تين أريحا في معرض دمشق"),
    ]:
        article = articles[key]
        article["text"].append((copy, refs))
        article["refs"] = " ".join(dict.fromkeys((article["refs"] + " " + refs).split()))
        article["related"].append((href, label))
    articles["ottoman"]["related"].append(("evidence.html#D15", "لوحة أروسمث المنشورة سنة ١٨١٥"))
    articles["medieval"]["related"].append(("witnesses.html#W17", "نص إصطمك ومخطط التل"))
    articles["contemporary"]["related"].append(("timeline.html#T97", "تنظيم سوق أريحا سنة ٢٠٢٥"))
