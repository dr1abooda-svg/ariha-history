"""Add new readings of inscriptions, fiscal entries and local institutional records."""

from pathlib import Path

from archival_dates_and_ariha_administration import DECREE_386
from comparative_plates_and_registers import TD397, TD397_SCAN
from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from local_memory import sort_timeline
from source_collations_and_scans import IGLS, IGLS_RIHA

IGLS_RAMADAN = IGLS_RIHA.replace("_0374_", "_0376_")
DURR = "https://albabtainlibrary.org/wp-content/uploads/2020/05/225.pdf"
BESAMIS_SCAN = TD397_SCAN.split("#")[0] + "#page=139"
SAL1306 = SAL_BASE + "130600000017"
SAL1306_PERIOD = "١٣٠٦هـ / ١٨٨٨–١٨٨٩م"
SCHOOL = DECREE_386.split("#")[0] + "#page=76"
GAZETTE_CATALOG = "https://www.servicehistorique.sga.defense.gouv.fr/sites/default/files/notices_files/SHDGR_REP_4H.pdf#page=52"
GAZETTE_FILE = "GR 4 H 172، الملف ١"
MOSAIC_REPORT = (
    "https://hpi.tda-sy.org/uploads/reports/pdf/rCimEWJ9nnDNoBlYpFVLQ0CZxnpMKwrS7aVsf3LB.pdf"
)

RAMADAN = (
    "تضع طبعة النقوش IGLS II المدخلين ٦٨٩ و٦٩٠ في مغر رمضان شرق ريحا. "
    "الكتابات تحت رواق واحد وتخص حجرتين جنائزيتين. وتقرأ الطبعة اسم الحرفي سيكوندينوس في كلتيهما، "
    "وتؤرخ كتابة الحجرة اليسرى إلى اليوم التاسع والعشرين من بانيموس سنة ٤٣٤ بأنطاكية، الموافق ٣٨٦م."
)
SARJA = (
    "يورد ابن خطيب الناصرية في ترجمة عبس بن عيسى بن علي بن علوان الحلبي وفاته في سرجة سنة ٧٠٧هـ. "
    "ينقل عن ابن حبيب وصف إقامته في سرجة من عمل معرة النعمان، ثم يذكر في ختام الترجمة تبعيتها لعمل ريحا من مضافات حلب. "
    "يختلف زمن الوصفين، وتبقى سنة انتقال التبعية وحدودها بحاجة إلى تحديد."
)
BESAMIS = (
    "يسجّل تحرير ٣٩٧ في بسامس بناحية الزاوية ديموسًا قدره ١٤٬٠٠٠، يقسمه مناصفة بين الوقف والميري. "
    "ويجمع حصة الميري البالغة ٧٬٠٠٠ مع رسوم مقدارها ١٬٧٩٢. ينص التحقيق على استثناء البادهوا من مجموع حصة الخاص ورسومها البالغ ٨٬٧٩٢، "
    "الذي يرد بعده بمبلغ ٣٧٠. يفيد هذا القيد في معرفة ما شمله المجموع في بسامس، وتحتاج فئات حاصل ريحا إلى مقابلتها الخاصة."
)
POPULATION = (
    "تسجل سالنامة حلب سنة ١٣٠٦هـ لقصبة أريحا ٦٥٣ خانة و٤٬١٥٠ نسمة وتصف السكان بالمسلمين. "
    "وتضع البلدة عند سفح جبل الزاوية وجبل الأربعين في وصف قضاء إدلب وتذكر مياهها الجارية. "
    "يتكرر الرقمان في عددَي ١٣٠٥ و١٣٠٧هـ، وتكرار الأرقام في النشرات لا يكفي لإثبات إجراء تعداد مستقل في كل سنة."
)
MUFTI = (
    "تسجل سالنامة حلب ١٣٠٦هـ محمد طاهر أفندي مفتيًا في صدر قيد قضاء إدلب في ص١٤٩. "
    "تُعين الصفحة نطاق الوظيفة، وتبقى مدة التولية وأمر التعيين قيد البحث."
)
SCHOOL_FINDING = (
    "يرد اسم مقبولة حلبي في سطر أريحا المخصص للإناث في جدول نشره علي صالح ميراني ضمن وثائق سنة ١٩٣٧. "
    "يحيل الجدول إلى العدد ٤ من الجريدة الرسمية للجمهورية السورية، ص٦٠–٦٢. "
    "يفهرس الأرشيف العسكري الفرنسي أعدادًا من النصف الأول لسنة ١٩٣٧ في الملف ١ من الحفظ GR 4 H 172. "
    "تعيين تاريخ القرار وصيغة التكليف الكاملة يحتاج إلى العدد الأصلي."
)
MOSAIC = (
    "تصف مبادرة حماية التراث التابعة لمنظمة اليوم التالي معاينةً ميدانية في البارة يوم ٨ آب ٢٠١٧. "
    "رصد الفريق أرضية فسيفساء بزخارف نباتية وحيوانية داخل حجرة في مبنى وصفه بأنه قصر، ووثّق حالة انكشافها بالصور. "
    "يورد التقرير توصية بنقلها إلى متحف معرة النعمان، ويبقى تنفيذ النقل ومكان حفظها الحالي بحاجة إلى وثيقة لاحقة."
)


def add_tomb_and_local_register_readings(data, date):
    # Each row is one dated claim with its new source and any earlier witnesses.
    entries = [
        ("S302", "C298", "T238", "ancient", "الآثار والنقوش", "٣٨٦م، بحسب تأريخ الكتابة ٦٨٩", (386, 386),
         "حجرتا مغر رمضان وعمل الحرفي سيكوندينوس", RAMADAN, IGLS, IGLS_RAMADAN, "reference",
         "جالابير وموترد، IGLS II ص٣٧٥–٣٧٦، المدخلان ٦٨٩ و٦٩٠", "S113", "S84",
         "L23 L01", "G10 G15", "تاريخ الكتابة ٦٨٩"),
        ("S303", "C299", "T239", "medieval", "الجغرافيا الإدارية", "٧٠٧هـ / ١٣٠٧–١٣٠٨م", (1307, 1308),
         "سرجة بين عمل المعرة وريحا في ترجمة عبس بن عيسى", SARJA, DURR, DURR + "#page=61", "book",
         "ابن خطيب الناصرية، الدر المنتخب، تحقيق أحمد فوزي الهيب، ج٤ ص١٥٤٨–١٥٤٩، ملف ص٦٠–٦١، الترجمة ٨٧٧",
         "S303", "", "L07 L01", "G15", "سنة الوفاة في الترجمة"),
        ("S304", "C300", "T240", "early", "الجباية والتحرير", "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "مجموع رسوم بسامس في ناحية الزاوية", BESAMIS, TD397, TD397 + "#page=348", "edition",
         "تحرير ٣٩٧، الأصل ص٥٦٠–٥٦١، المصوّر ص١٣٩، النقل ص٣٤٠، الملف ص٣٤٨",
         "S01", "S03", "", "G08 G15", "سنة التحرير"),
        ("S305", "C301", "T241", "late", "السكان والجغرافيا", SAL1306_PERIOD, (1888, 1889),
         "أريحا وخاناتها وسكانها في سالنامة ١٣٠٦هـ", POPULATION, SAL1306, SAL1306 + "#page=180", "salname",
         "إسام، D02458، العدد ١٧، ص١٧٨ المطبوعة، الملف ص١٨٠، ذيل وصف قضاء إدلب",
         "S305", "S259 S292", "L01 L02", "G04 G06 G15", "سنة النشرة"),
        ("S306", "C302", "T242", "late", "الإفتاء والإدارة", SAL1306_PERIOD, (1888, 1889),
         "محمد طاهر أفندي، مفتي قضاء إدلب في سالنامة ١٣٠٦هـ", MUFTI, SAL1306, SAL1306 + "#page=151", "salname",
         "إسام، D02458، العدد ١٧، ص١٤٩ المطبوعة، الملف ص١٥١، صدر قيد قضاء إدلب",
         "S305", "", "L02", "G05 G06", "سنة النشرة"),
        ("S307", "C303", "T243", "modern", "التعليم", "١٩٣٧م", (1937, 1937),
         "مقبولة حلبي في جدول مدرسة إناث أريحا", SCHOOL_FINDING, SCHOOL.split("#")[0], SCHOOL, "reference",
         "علي صالح ميراني، الوثائق السورية لسنة ١٩٣٧، ص٧٣، الملف ص٧٦؛ الجريدة الرسمية، العدد ٤، ص٦٠–٦٢",
         "S260", "S309", "L01", "G15", "سنة النشر في الجريدة الرسمية"),
        ("S308", "C304", "T244", "modern", "حالة صون الآثار", "٨ آب ٢٠١٧م", (2017, 2017),
         "معاينة أرضية فسيفساء في البارة سنة ٢٠١٧", MOSAIC, MOSAIC_REPORT, MOSAIC_REPORT + "#page=2", "reference",
         "مبادرة حماية التراث، تقرير حالة لوحة فسيفساء في البارة، ص٢ للنص، ص٣–٦ للصور",
         "S308", "", "L09", "G10 G15", "يوم المعاينة"),
    ]
    places = {row["id"]: row for row in data["places"]}
    gaps = {row["id"]: row for row in data["gaps"]}
    for (source, claim, event, era, topic, period, years, title, finding, url, direct, kind,
         locator, work, previous, place_ids, gap_ids, date_kind) in entries:
        refs = " ".join(filter(None, (source, previous)))
        scope = (
            "قُرئ سطر أريحا وإحالة الجريدة الرسمية في النص المفهرس لصفحة إعادة النشر."
            if source == "S307" else "قُرئ الموضع المشار إليه في المصدر."
        )
        data["sources"].append(dict(
            id=source, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=scope,
            accessCode="partial" if source == "S307" else "read",
            statusDate=date, checkScope=scope, workKey=work, sharedAccess=None, relatedClaims=[claim],
            relatedGaps=gap_ids.split(), relatedPlaces=place_ids.split(), relatedEvents=[event],
        ))
        data["claims"].append((claim, topic, period, title, finding, "verified", refs))
        data["timeline"].append(dict(
            id=event, era=era, topic=topic, title=title, period=period, description=finding,
            refs=refs, claims=claim, places=place_ids, gaps=gap_ids, archive="td397" if era == "early" else "",
            level="verified", dateKind=date_kind, gregorianRange=years,
        ))
        for place in place_ids.split():
            places[place]["refs"] += " " + source
            places[place]["claims"] += " " + claim
        for gap in gap_ids.split():
            gaps[gap]["claims"] += " " + claim
    data["sources"].append(dict(
        id="S309", title="فهرس الأرشيف العسكري الفرنسي، جريدة الجمهورية السورية لسنة ١٩٣٧",
        url=GAZETTE_CATALOG.split("#")[0], direct=GAZETTE_CATALOG, type="catalog", kind="إحالة أرشيفية",
        detail=f"{GAZETTE_FILE}، فهرس محفوظات جيش المشرق، ص٣٨ المطبوعة، الملف ص٥٢",
        access="فهرس الحافظ", available="يذكر الملف الجريدة الرسمية السورية من ١ كانون الثاني إلى ٢٤ حزيران ١٩٣٧.",
        accessCode="partial", statusDate=date, checkScope="قُرئ وصف الملف وتاريخه؛ صور الأعداد قيد الطلب.",
        workKey="S309", sharedAccess=None, relatedClaims=["C303"], relatedGaps=["G15"],
        relatedPlaces=["L01"], relatedEvents=["T243"],
    ))
    sort_timeline(data)
    add_local_yearbook(data)
    add_document_cards(data)
    apply_gap_reviews(data, Path("tomb-and-local-register-reviews.json"))


def add_local_yearbook(data):
    for key, title, locator, page, refs, finding, limit in [
        ("R48", "خانات أريحا وسكانها في سالنامة ١٣٠٦هـ", "ص١٧٨ المطبوعة، الملف ص١٨٠",
         180, "S305", POPULATION, "القيد يخص القصبة؛ فصل النشرة بين الوصف وبين أسماء الموظفين."),
        ("R49", "مفتي إدلب في سالنامة ١٣٠٦هـ", "ص١٤٩ المطبوعة، الملف ص١٥١",
         151, "S306", MUFTI, "سطر في قسم قضاء إدلب؛ يعود تاريخ التولية إلى دفتر المشيخة."),
    ]:
        data["lateRecords"].append(dict(
            id=key, kind="salname", period=SAL1306_PERIOD, title=title, locator=locator,
            url=SAL1306 + f"#page={page}", detail=finding, limit=limit, refs=refs, state="facsimile",
        ))
    data["latePeople"].append(dict(
        id="P79", record="R49", name="محمد طاهر أفندي", latin="Mehmed Tahir Efendi",
        role="مفتي القضاء", scope="قضاء إدلب", note="موضع ذكر في صدر قسم القضاء.",
        period=SAL1306_PERIOD, locator="ص١٤٩ المطبوعة، الملف ص١٥١", refs="S306",
        kind="salname", state="facsimile",
    ))
    data["lateStats"].append(dict(
        period=SAL1306_PERIOD, scope="بلدة أريحا", value="653 خانة؛ 4,150 نسمة", record="R48",
        note="في فقرة القصبة من وصف قضاء إدلب.",
    ))
    census = next(row for row in data["comparisons"] if row["id"] == "W50")
    census["question"] = "ما نطاق أعداد أريحا في سالنامات ١٣٠٥–١٣٠٧ و١٣٠٩ و١٣١٠هـ؟"
    census["finding"] += " " + POPULATION
    census["sides"].insert(1, (
        "S305", "سالنامة ١٣٠٦هـ، ص١٧٨", "وصف القصبة", "٦٥٣ خانة و٤٬١٥٠ نسمة.",
        "يتكرر الرقمان نفسيهما في عددَي ١٣٠٥ و١٣٠٧هـ.",
    ))
    census["links"].append(("late-ottoman.html#R48", "وصف القصبة في ١٣٠٦هـ"))


def add_document_cards(data):
    data["comparisons"].append(dict(
        id="W53", title="موضع البادهوا بعد المجاميع في بسامس وريحا",
        question="أين يذكر دفتر ٣٩٧ أن البادهوا خارج المجموع صراحة؟",
        finding=BESAMIS,
        direct={"S304": TD397 + "#page=348", "S03": TD397_SCAN.split("#")[0] + "#page=150"},
        links=[("evidence.html#D70", "صورة قيد بسامس"), ("research.html#G08", "سؤال مجموع ريحا")],
        sides=[
            ("S304", "بسامس، الأصل ص٥٦١؛ النقل ص٣٤٠", "استثناء مطبوع",
             "ينص النقل على استثناء البادهوا من مجموع حصة الخاص والرسوم.",
             "جمع ٧٬٠٠٠ + ١٬٠٤٠ + ٤٣٢ + ٨٤ + ٢٠٠ + ٣٦ = ٨٬٧٩٢."),
            ("S03", "ريحا، الأصل ص٥٣٧", "فئتان بمجموعين", "يظهر قيد البادهوا بعد المجموعين.",
             "لا يرد مجموع جامع للفئات الثلاث في نهاية قيد ريحا."),
        ],
    ))
    for key, category, title, period, detail, refs, locator, url, state, limit in [
        ("D68", "printed-book", "مدخلا مغر رمضان في طبعة النقوش اليونانية", "٣٨٦م بحسب الكتابة ٦٨٩",
         RAMADAN, "S302 S84", "IGLS II ص٣٧٥–٣٧٦", IGLS_RAMADAN, "linked-scan",
         "تاريخ ٣٨٦م في كتابة الحجرة اليسرى؛ اسم الحرفي في الحجرتين."),
        ("D69", "printed-book", "ترجمة عبس بن عيسى في الدر المنتخب", "٧٠٧هـ، سنة الوفاة",
         SARJA, "S303", "ج٤ ص١٥٤٨–١٥٤٩، الملف ص٦٠–٦١", DURR + "#page=61", "linked-scan",
         "يخص تاريخ الوفاة صاحب الترجمة، وتبعية سرجة في زمن المؤلف عبارة منفصلة."),
        ("D70", "manuscript", "صورة قيد بسامس في تحرير ٣٩٧", "٩٤٣هـ / ١٥٣٦م",
         BESAMIS, "S304 S03", "ص٥٦٠–٥٦١، المصوّر ص١٣٩", BESAMIS_SCAN, "linked-scan",
         "يُقرأ استثناء البادهوا في النقل الرسمي ص٣٤٠، وترتيب المقادير ظاهر في الأصل."),
        ("D71", "salname", "وصف أريحا في سالنامة ١٣٠٦هـ", SAL1306_PERIOD,
         POPULATION, "S305", "ص١٧٨ المطبوعة، الملف ص١٨٠", SAL1306 + "#page=180", "linked-scan",
         "ترد الأعداد للقصبة في وصف قضاء إدلب."),
        ("D72", "printed-book", "إعادة نشر جدول مدرسة إناث أريحا", "١٩٣٧م",
         SCHOOL_FINDING, "S307 S309", "ص٧٣؛ الملف ص٧٦؛ العدد ٤ من الجريدة الرسمية ص٦٠–٦٢", SCHOOL, "text-only",
         "الصفحة من تجميع منشور، ويُطلب العدد الأصلي لقراءة رأس القرار."),
        ("D73", "condition-report", "تقرير معاينة فسيفساء البارة", "٨ آب ٢٠١٧م",
         MOSAIC, "S308", "ص٢ للنص، ص٣–٦ للصور", MOSAIC_REPORT + "#page=2", "linked-scan",
         "توصية النقل في التقرير تحتاج إلى محضر تنفيذ لتعيين مكان الحفظ."),
    ]:
        data["evidence"].append(dict(id=key, category=category, title=title, period=period, detail=detail,
                                     refs=refs, locator=locator, url=url, state=state, limit=limit,
                                     rights="رابط إلى نسخة الحافظ أو الناشر."))

    articles = {row["id"]: row for row in data["articles"]}
    for key, detail, refs, target, label in [
        ("ancient", RAMADAN, "S302 S84", "evidence.html#D68", "حجرتا مغر رمضان ونقش الحرفي"),
        ("medieval", SARJA, "S303", "evidence.html#D69", "سرجة في الدر المنتخب"),
        ("ottoman", BESAMIS, "S304 S03", "witnesses.html#W53", "حدود المجموع في بسامس"),
        ("ottoman", POPULATION, "S305 S259 S292", "late-ottoman.html#R48", "أريحا في سالنامة ١٣٠٦هـ"),
        ("ottoman", MUFTI, "S306", "late-ottoman.html#R49", "مفتي إدلب في سالنامة ١٣٠٦هـ"),
        ("modern", SCHOOL_FINDING, "S307 S309", "evidence.html#D72", "مدرسة إناث أريحا في ١٩٣٧"),
        ("contemporary", MOSAIC, "S308", "evidence.html#D73", "معاينة فسيفساء البارة سنة ٢٠١٧"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))
    articles["modern"]["related"].append(("archive-access.html#A32", "رقم حفظ الجريدة الرسمية"))
