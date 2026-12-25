"""Read provincial yearbooks and collate material evidence for local landmarks."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from local_memory import sort_timeline
from map_and_inscription_research import HAMA_MAP

GEONAMES = "https://www.geonames.org/170934/dalluzah.html"
VICI = "https://vici.org/vici/24515/"
DALLOZA_SURVEY = "https://arab-ency.com.sy/archeology/details/167056"
BARA_CASTLE = "https://arab-ency.com.sy/archeology/details/166562"
SAL1295 = SAL_BASE + "129500000010"
SAL1310 = SAL_BASE + "131000000021"
CANBAZ = "https://fliphtml5.com/ecfsf/nstt/CANBAZ~1/"
CANBAZ_RECORD = CANBAZ + "300/"
CANBAZ_ARIHA = CANBAZ + "302/"
ISIK = "https://unis.karabuk.edu.tr/app_files/2026/01/Yayin_Pdf_2079_049ccae1.pdf#page=14"
NUR_YEK = "https://portal.yek.gov.tr/works/search/full/15510?lang_id=tr"
SAL1295_PERIOD = "١٢٩٥هـ / ١٨٧٨م"
SAL1310_PERIOD = "١٣١٠هـ / ١٨٩٢–١٨٩٣م"
AZIZ_PERIOD = "١٣١٥ رومي / ١٨٩٩م، تاريخ المراسلات"

MAP_1943 = (
    "في القطاع الشمالي من لوحة اللاذقية–حماة تظهر خربة اللوز، Kheurbet el Laouz، "
    "قرب خط الشبكة ٢٣ وإلى الجنوب من خط ٤٢، بين البارة إلى الغرب ودير سنبل إلى الشمال الشرقي. "
    "مقياس اللوحة ١:٢٠٠٬٠٠٠."
)
DALLOZA_MAP = (
    "تضع لوحة اللاذقية–حماة المطبوعة سنة ١٩٤٣ خربة اللوز، Kheurbet el Laouz، بين البارة ودير سنبل. "
    "وتتقارب نقطة دللوزة في GeoNames مع نقطة التجمع الأثري في Vici. تُعرض نقطة الفهرس مرجعًا "
    "لموضع التجمع، ويظل تعيين حدود مزرعة دير لوزة في تحرير ١٥٣٦ وموضع البيت المنقوش قيد البحث."
)
DALLOZA_BUILDINGS = (
    "تصف عفاف ليلا في موسوعة الآثار بيوت دللوزة المبنية بالحجر الكلسي وذات الباحات والأروقة، "
    "ومدافن أرضية منحوتة في الصخر تؤدي إليها أدراج، وبقايا كنيسة ذات بهو واحد. "
    "وتنشر صورًا للبيوت ومدفن أرضي وتفاصيل بناء. يحتاج ربط البيت المصوّر بالبابين اللذين رسمهما دو فوغويه إلى معاينة."
)
CASTLE = (
    "ينشر غازي علولو المسقط الأفقي لقلعة أبي سفيان في البارة، ويذكر اسمها المحلي «البريج»، "
    "وبرجين في زاويتَي السور الشماليتين، وبئرًا قريبة تسمى «جب علّون». "
    "يصف المقال مواضع البناء والترميم ويترك تاريخ الإنشاء واسم الباني قيد البحث. "
    "تعيين القلعة نفسها يحتاج إلى مقابلة بين البناء القائم والحصن الذي ذكره ياقوت في البارة."
)
CASTLE_DAMAGE = (
    "يُظهر مدخل غازي علولو أقواسًا مرمّمة في الطابق الثاني ويصف أعمال المديرية العامة للآثار في القلعة. "
    "وسجل مسح سنة ٢٠٢٣ انهيار جدران داخل القلعة وجدران في كنيسة الحصن. "
    "يلزم مخطط ضرر مصوّر لمطابقة الجدران المتضررة مع الأعمال السابقة."
)
BILAL = (
    "في نهاية ص٧٧ من سالنامة حلب ١٢٩٥هـ يرد «أريحا ناحيه‌سی مديری بلال آغا». "
    "تقع الخانة تحت قضاء إدلب. وفي الصفحة نفسها يرد أحمد أفندي بصفة مفتي قضاء إدلب. "
    "تخص الخانتان وظيفتين مختلفتين، وتبقى تواريخ بدء التولية ومطابقة الأشخاص بحاجة إلى أوامر التعيين."
)
ADMIN_1310 = (
    "تسمّي ص١٧١ من سالنامة حلب ١٣١٠هـ أحمد مختار أفندي مديرًا لناحية أريحا، والحاج محمد آغا "
    "والحاج ديبو آغا والحاج إسماعيل آغا وعبد الخالق آغا أعضاءً. وتتابع ص١٧٢ بدائرة البلدية "
    "تحت رئاسة محمد فؤاد أفندي وجدول يورد ٥١ قرية لأريحا ضمن قضاء إدلب. "
    "تؤرخ السنة للنشرة. وتحتاج مدد العمل والصلات بين أصحاب الأسماء المتكررة إلى وثائق أخرى."
)
CENSUS_1310 = (
    "تصف ص٢٠٦ من سالنامة حلب ١٣١٠هـ قصبة أريحا في قضاء إدلب بـ٦٥٣ خانة و٤٬١٠٦ نسمة، "
    "وتصف السكان المذكورين بأنهم مسلمون. ويخص رقم ٥١ قرية في ص١٧٢ الناحية. "
    "أما مجمل سكان قضاء إدلب في ص٢٠٧ فيخص القضاء بأكمله. لا يبيّن وصف القصبة تاريخ إجراء الحصر."
)
AZIZ = (
    "ينقل حمدي جان باز سجل أحوال عزيز عزت أفندي بن أحمد آميش جان باز زاده، "
    "برقم DH.SAİDd 81/199. يذكر النقل أن جواب ولاية حلب في ٢٢ آذار ١٣١٥ رومي "
    "أفاد بتعذّر العثور على قيد خدمته في أريحا. وأكّد جواب الولاية اللاحق رقم ٧٦٧، "
    "في ١٧ تشرين الثاني من السنة نفسها، أنه تولّى مديرية الناحية بالوكالة شهرين براتب ٥٤٠ قرشًا "
    "وانتهت الوكالة بعودة سلفه. تؤرخ المراسلتان للمراجعة، وتبقى تواريخ الشهرين بحاجة إلى صورة الملف."
)
NURI = (
    "يُحيل آيهان إيشيق إلى نسخة «النفحات الهداية على ورد السادات الأحمدية» لمحمد نوري أفندي "
    "في مكتبة أتاتورك برقم OE_Arp_0018، ويؤرخها إلى ١٣١٦هـ. ويحيل إلى ملف المشيخة "
    "١٢٨/٩ (القيد ١٦١٨) وينقل عن صاحبه الإفادة بعدم وجود وثيقة نسب. "
    "تعيّن الإحالة نسخة من تأليفه وتوضح حدود ما أورده ملف الأحوال في باب النسب."
)

SOURCES = [
    ("S246", "GeoNames، مدخل دللوزة ١٧٠٩٣٤", GEONAMES, GEONAMES, "geography",
     "Dallūzah، نقطة مرجعية في محافظة إدلب عند 35.69633 و36.58217.",
     "قوبلت الإحداثيات والمعرّف في بطاقة المكان.", "C244 C248", "G15", "L39 L40", "T80"),
    ("S247", "Vici، نقطة تجمع دير لوزة الأثري", VICI, VICI, "geography",
     "Deir Lhose، المدخل ٢٤٥١٥. يضع البطاقة على بعد نحو ٢٢ مترًا من نقطة GeoNames.",
     "قُرئت إحداثيات بطاقة التجمع. تعرّف القاعدة الكنيسة في بطاقة أخرى.",
     "C244 C248", "G15", "L39 L40", "T80"),
    ("S248", "عفاف ليلا، دللوزة في موسوعة الآثار في سورية", DALLOZA_SURVEY, DALLOZA_SURVEY, "study",
     "المجلد السابع، دمشق ٢٠٢٢، مادة دللوزة. صور للبيوت والمدافن الأثرية وتقنيات البناء.",
     "قُرئ وصف المباني والمدافن وبقايا الكنيسة. تاريخ صور المعاينة غير مذكور.",
     "C245", "G15", "L39 L40", "T189"),
    ("S249", "غازي علولو، قلعة أبي سفيان في البارة", BARA_CASTLE, BARA_CASTLE, "study",
     "موسوعة الآثار في سورية، المجلد الأول، دمشق ٢٠١٤، ص١٠٩، المسقط الأفقي وصور القلعة.",
     "قوبل المخطط والوصف واسم جب علّون وذكر أعمال الترميم.",
     "C246 C252", "G10 G15", "L09", "T190 T194"),
    ("S250", "سالنامة حلب ١٢٩٥هـ، قيد مدير أريحا", SAL1295, SAL1295 + "#page=77", "salname",
     "إسام D02458، العدد ١٠، ص٧٧ المطبوعة، الملف ص٧٧، أسفل صفحة قضاء إدلب.",
     "قرأ السطر بلال آغا مديرًا لناحية أريحا، وأحمد أفندي مفتيًا لقضاء إدلب.",
     "C247", "G04 G05 G06", "L01 L02", "T191"),
    ("S251", "سالنامة حلب ١٣١٠هـ، بلدة أريحا وناحيتها", SAL1310, SAL1310 + "#page=161", "salname",
     "إسام D02458، العدد ٢١، ص١٧١–١٧٢ وص٢٠٦–٢٠٧ المطبوعة، الملف ص١٦١–١٦٢ وص١٩٦–١٩٧.",
     "قوبل اسم المدير والأعضاء ودائرة البلدية وجدول القرى ووصف سكان القصبة.",
     "C26 C249 C250", "G04 G06 G15", "L01 L02", "T192"),
    ("S252", "حمدي جان باز، تفريغ ملف عزيز عزت أفندي ووكالته في أريحا", CANBAZ_RECORD, CANBAZ_ARIHA, "reference",
     "Bir Anadolu Türk Ailesinin Hikayesi: Canbazzâdeler، ص٣٠٠ للاسم ورقم الحفظ وص٣٠٢ للمراسلات.",
     "تحقّق رقم DH.SAİDd 81/199 في عنوان الوثيقة، وقُرئت خلاصتا جوابَي ولاية حلب في التفريغ.",
     "C251", "G04 G06", "L01 L02", "T193"),
    ("S253", "آيهان إيشيق، أثر محمد نوري ونسخة مكتبة أتاتورك", ISIK, ISIK, "study",
     "Meclis-i Meşâyih ve Seyyidlerin Tasavvuf Hayatındaki Etkinliği، ص١٢٨، الملف ص١٤، الحاشيتان ٧٩–٨٠.",
     "قُرئ رقم نسخة النفحات ورقم ملف الأحوال والمضمون المتعلق بوثيقة النسب.",
     "C253", "G04 G05", "L01 L02", "T195"),
    ("S254", "رئاسة هيئة المخطوطات التركية، نسخ نور الإنصاف في مكتبة الملّة", NUR_YEK, NUR_YEK, "catalog",
     "Ali Emiri Arabi، الرقم ١١٦٠ (القيد الببليوغرافي ١٤٧٧١٦) والرقم ١١٥٢ (القيد ١٤٧٧٠٨)، طبع ١٣٠٦هـ.",
     "تُميّز بطاقة الفهرس بين نسختين مطبوعتين. تحتاج صفحة تقريظ مفتي أريحا إلى المعاينة في إحداهما.",
     "C189", "G05", "L01", ""),
]


def add_ariha_yearbooks_and_landmarks(data, date):
    for key, title, url, direct, kind, detail, check, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق", detail=detail,
            access="رابط الحافظ أو الناشر", available=check, accessCode="partial" if kind == "catalog" else "read",
            statusDate=date, checkScope=check, workKey=key, sharedAccess=None, relatedClaims=claims.split(),
            relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    claims = {item[0]: item for item in data["claims"]}
    claims["C26"][4] += " وقوبل العدد نفسه في وصف القصبة ص٢٠٦ من سالنامة حلب ١٣١٠هـ بوصفه عدد السكان المسلمين."
    claims["C26"][6] += " S251"
    index = next(i for i, item in enumerate(data["claims"]) if item[0] == "C189")
    previous = data["claims"][index]
    data["claims"][index] = (*previous[:4], previous[4] + " وتعيّن هيئة المخطوطات نسخةً أخرى برقم ١١٦٠ وثانية برقم ١١٥٢ في مكتبة الملّة.", previous[5], previous[6] + " S254")
    data["claims"].extend([
        ("C244", "الجغرافيا التاريخية", "١٩٤٣م وفهارس مواضع حديثة", "نقطة دللوزة المرجعية بين البارة ودير سنبل",
         DALLOZA_MAP, "verified", "S109 S246 S247 S242"),
        ("C245", "الآثار والعمارة", "وصف منشور سنة ٢٠٢٢م", "البيوت والمدافن والكنيسة في دللوزة",
         DALLOZA_BUILDINGS, "verified", "S248 S245"),
        ("C246", "العمارة والموارد المائية", "العصور الوسطى، وتأريخ الإنشاء مفتوح", "البريج وجب علّون في البارة",
         CASTLE, "verified", "S249 S167"),
        ("C247", "الإدارة والإفتاء", SAL1295_PERIOD, "بلال آغا مديرًا لأريحا في سالنامة حلب",
         BILAL, "verified", "S250"),
        ("C248", "الخرائط والمسالك", "نيسان ١٩٤٣م", "خربة اللوز في لوحة اللاذقية–حماة",
         MAP_1943, "verified", "S109"),
        ("C249", "الإدارة البلدية", SAL1310_PERIOD, "أحمد مختار أفندي ومجلس أريحا ودائرة البلدية",
         ADMIN_1310, "verified", "S251"),
        ("C250", "السكان والإدارة", SAL1310_PERIOD, "٦٥٣ خانة و٤٬١٠٦ نسمة في القصبة و٥١ قرية في الناحية",
         CENSUS_1310, "verified", "S251 S17"),
        ("C251", "الإدارة وملفات الأحوال", AZIZ_PERIOD, "وكالة عزيز عزت أفندي في مديرية أريحا",
         AZIZ, "indirect", "S252"),
        ("C252", "حالة المعالم", "وصف منشور سنة ٢٠١٤م ومسح سنة ٢٠٢٣م", "الترميم ورصد الضرر في قلعة أبي سفيان",
         CASTLE_DAMAGE, "verified", "S249 S82"),
        ("C253", "الإفتاء وحفظ المؤلفات", "١٣١٦هـ، تاريخ النسخة في الإحالة", "نسخة النفحات وملف أحوال محمد نوري",
         NURI, "indirect", "S253 S189"),
    ])
    add_yearbook_records(data)
    add_location_and_timeline(data)
    add_comparisons_and_articles(data)
    apply_gap_reviews(data, Path("ariha-yearbooks-and-landmarks-reviews.json"))
    updates = {"G04": "C247 C249 C251 C253", "G05": "C189 C247 C253", "G06": "C247 C249 C250 C251",
               "G10": "C246 C252", "G15": "C244 C245 C246 C248 C249 C250 C252"}
    for gap in data["gaps"]:
        if gap["id"] in updates:
            gap["claims"] = " ".join(dict.fromkeys(gap["claims"].split() + updates[gap["id"]].split()))


def add_yearbook_records(data):
    records = [
        ("R37", SAL1295_PERIOD, "salname", "سالنامة ١٢٩٥هـ، مدير أريحا ومفتي إدلب", "ص٧٧ المطبوعة، الملف ص٧٧",
         BILAL, "نشرة للوظائف في سنة النشر. تاريخ التولية يحتاج إلى قرار مستقل.", SAL1295 + "#page=77", "S250", "facsimile"),
        ("R38", SAL1310_PERIOD, "salname", "إدارة ناحية أريحا وأعضاء مجلسها في سالنامة ١٣١٠هـ",
         "ص١٧١–١٧٢ المطبوعة، الملف ص١٦١–١٦٢", ADMIN_1310, "يفصل النص بين مدير الناحية ورئيس البلدية.",
         SAL1310 + "#page=161", "S251", "facsimile"),
        ("R39", AZIZ_PERIOD, "judicial", "عزيز عزت أفندي في وكالة مديرية أريحا", "DH.SAİDd 81/199؛ جان باز، ص٣٠٠ وص٣٠٢",
         AZIZ, "نقل منشور. يُطلب الأصل ومرفقات جواب حلب لتحديد تاريخَي بداية الوكالة ونهايتها.", CANBAZ_ARIHA, "S252", "text"),
        ("R40", SAL1310_PERIOD, "salname", "سالنامة ١٣١٠هـ، سكان القصبة وقرى الناحية",
         "ص١٧٢ وص٢٠٦–٢٠٧ المطبوعة، الملف ص١٦٢ وص١٩٦–١٩٧", CENSUS_1310,
         "يخص العدد ٤٬١٠٦ وصف سكان القصبة. تاريخ الحصر وطريقته غير مبيّنين.", SAL1310 + "#page=196", "S251", "facsimile"),
    ]
    for key, period, kind, title, locator, detail, limit, url, refs, state in records:
        data["lateRecords"].append(dict(id=key, period=period, kind=kind, title=title, locator=locator,
                                       detail=detail, limit=limit, url=url, refs=refs, state=state))
    record_by_id = {record["id"]: record for record in data["lateRecords"]}
    for key, record_id, name, latin, role, scope in [
        ("P59", "R37", "بلال آغا", "Bilâl Ağa", "مدير ناحية أريحا", "ناحية أريحا تحت قضاء إدلب"),
        ("P60", "R37", "أحمد أفندي", "Ahmed Efendi", "مفتي قضاء إدلب", "قضاء إدلب"),
        ("P61", "R38", "أحمد مختار أفندي", "Ahmed Muhtar Efendi", "مدير ناحية أريحا", "ناحية أريحا"),
        ("P62", "R38", "الحاج محمد آغا", "Hacı Mehmed Ağa", "عضو في إدارة الناحية", "ناحية أريحا"),
        ("P63", "R38", "الحاج ديبو آغا", "Hacı Dibo Ağa", "عضو في إدارة الناحية", "ناحية أريحا"),
        ("P64", "R38", "الحاج إسماعيل آغا", "Hacı İsmail Ağa", "عضو في إدارة الناحية", "ناحية أريحا"),
        ("P65", "R38", "عبد الخالق آغا", "Abdülhâlik Ağa", "عضو في إدارة الناحية", "ناحية أريحا"),
        ("P66", "R38", "محمد فؤاد أفندي", "Mehmed Fuad Efendi", "رئيس دائرة البلدية", "الدائرة التي تلي قيد ناحية أريحا"),
        ("P67", "R39", "عزيز عزت أفندي جان باز زاده", "Aziz İzzet Efendi Canbazzâde", "وكيل مدير أريحا لمدة شهرين", "ناحية أريحا"),
    ]:
        record = record_by_id[record_id]
        note = ("يسمّي النقل أحمد آميش أفندي والدًا له." if record_id == "R39"
                else "الاسم والوظيفة في النشرة. يحتاج ربطه بقيود أخرى إلى شاهد مستقل.")
        data["latePeople"].append(dict(
            id=key, record=record_id, name=name, latin=latin, role=role, scope=scope, note=note,
            period=record["period"], locator=record["locator"], refs=record["refs"], kind=record["kind"], state=record["state"],
        ))
    data["lateStats"].extend([
        dict(period=SAL1310_PERIOD, scope="بلدة أريحا", value="653 خانة؛ 4,106 نسمة", record="R40",
             note="ص٢٠٦ تصف العدد المذكور بأنه للمسلمين في القصبة."),
        dict(period=SAL1310_PERIOD, scope="ناحية أريحا", value="51 قرية", record="R40",
             note="ص١٧٢؛ صف أريحا في جدول نواحي قضاء إدلب."),
    ])
    data["archives"].append(dict(
        id="said81-199", year="١٨٩٩م، سنة مراسلات حلب", hijri="١٣١٧هـ تقريبًا",
        number="DH.SAİDd 81/199", page="جان باز ص٣٠٠ وص٣٠٢؛ جواب الولاية رقم ٧٦٧", description=AZIZ,
        level="indirect", refs="S252", gap="G06", originalReviewed=False,
    ))


def add_location_and_timeline(data):
    places = {item["id"]: item for item in data["places"]}
    places["L39"]["description"] += " " + DALLOZA_MAP
    places["L39"]["refs"] += " S109 S246 S247 S248"
    places["L39"]["claims"] += " C244 C245 C248"
    places["L39"]["coordState"] = "موضع التجمع في البطاقة L40؛ حدود المزرعة التاريخية غير معيّنة"
    places["L09"]["description"] += " " + CASTLE
    places["L09"]["refs"] += " S249 S82"
    places["L09"]["claims"] += " C246 C252"
    data["places"].append(dict(
        id="L40", name="دللوزة، نقطة التجمع في الفهرس", lat=35.69633, lon=36.58217, kind="context",
        coordSource="S246", coordURL=GEONAMES, period="لوحة ١٩٤٣م وفهارس مواضع حديثة",
        description=DALLOZA_MAP, refs="S109 S242 S246 S247 S248", claims="C244 C245 C248", gaps="G15",
        aliases="دللوزة Dallūzah Deir Lhose Kheurbet el Laouz 170934", state="verified",
        coordState="إحداثيات GeoNames المرجعية للتجمع ١٧٠٩٣٤، تقاربها نقطة Vici",
    ))
    events = {event["id"]: event for event in data["timeline"]}
    events["T80"]["places"] += " L40"
    events["T80"]["claims"] += " C248"
    events["T80"]["description"] += " وتضع اللوحة خربة اللوز بين البارة ودير سنبل."
    source = next(item for item in data["sources"] if item["id"] == "S109")
    source["relatedPlaces"].extend(["L39", "L40"])
    source["relatedClaims"].append("C248")
    map_record = next(item for item in data["evidence"] if item["id"] == "D13")
    map_record["detail"] += " وتظهر خربة اللوز بين البارة ودير سنبل."
    map_record["locator"] += "؛ خربة اللوز قرب تقاطع خطي الشبكة ٢٣ و٤٢"
    for key, era, period, years, title, detail, refs, claims, place, gaps, level, archive in [
        ("T189", "ancient", "آثار رومانية وبيزنطية بحسب التصنيف", None, "البيوت والكنيسة والمدافن في دللوزة",
         DALLOZA_BUILDINGS, "S248 S245", "C245", "L39 L40", "G15", "verified", ""),
        ("T190", "medieval", "العصور الوسطى، تأريخ الإنشاء قيد البحث", None, "البريج وجب علّون في البارة",
         CASTLE, "S249 S167", "C246", "L09", "G10 G15", "verified", ""),
        ("T191", "late", SAL1295_PERIOD, (1878, 1878), "بلال آغا مدير ناحية أريحا",
         BILAL, "S250", "C247", "L01 L02", "G04 G05 G06", "verified", ""),
        ("T192", "late", SAL1310_PERIOD, (1892, 1893), "إدارة أريحا وأعدادها في سالنامة ١٣١٠هـ",
         ADMIN_1310 + " " + CENSUS_1310, "S251", "C249 C250", "L01 L02", "G04 G06 G15", "verified", ""),
        ("T193", "late", AZIZ_PERIOD, (1899, 1899), "جواب ولاية حلب عن وكالة عزيز عزت أفندي",
         AZIZ, "S252", "C251", "L01 L02", "G04 G06", "indirect", "said81-199"),
        ("T194", "modern", "٢٠١٤م و٢٠٢٣م، تاريخا النشر", (2014, 2023), "الترميم والضرر في قلعة أبي سفيان",
         CASTLE_DAMAGE, "S249 S82", "C252", "L09", "G10 G15", "verified", ""),
        ("T195", "late", "١٣١٦هـ / ١٨٩٨–١٨٩٩م، تاريخ النسخة", (1898, 1899), "نسخة من تأليف محمد نوري أفندي",
         NURI, "S253 S189", "C253", "L01 L02", "G04 G05", "indirect", ""),
    ]:
        data["timeline"].append(dict(
            id=key, era=era, period=period, title=title, description=detail, level=level, refs=refs,
            claims=claims, places=place, gaps=gaps, archive=archive, topic=title, dateKind="تاريخ الشاهد أو نطاقه",
            gregorianRange=years,
        ))
    sort_timeline(data)
    data["evidence"].extend([
        dict(id="D37", category="survey-map", period="٢٠١٤م، تاريخ النشر", title="المسقط الأفقي لقلعة أبي سفيان",
             detail=CASTLE, refs="S249 S167", locator="موسوعة الآثار في سورية، ج١ ص١٠٩، المسقط الأفقي",
             url=BARA_CASTLE, state="linked-scan", limit="المخطط لدى الناشر. يبقى تاريخ الإنشاء قيد التحقيق.",
             rights="إحالة إلى المقال والصور لدى هيئة الموسوعة العربية."),
        dict(id="D38", category="salname", period=SAL1310_PERIOD, title="صورة قيد أريحا والبلدية في سالنامة حلب",
             detail=ADMIN_1310, refs="S251", locator="ص١٧١–١٧٢ المطبوعة، الملف ص١٦١–١٦٢",
             url=SAL1310 + "#page=161", state="linked-scan", limit="يعرض الصف الموظفين والقرى كما نُشروا في النشرة.",
             rights="رابط إلى نسخة مكتبة إسام الرقمية."),
    ])


def add_comparisons_and_articles(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    previous = comparisons["W02"]
    previous["title"] = "الخانات والسكان والقرى في ثلاث سالنامات لحلب"
    previous["finding"] += " تُرجع نشرة ١٣١٠هـ توثيق ٥١ قرية إلى عدد أسبق وتصف القصبة بـ٤٬١٠٦ نسمة."
    previous["links"].append(("late-ottoman.html#R40", "بيان سالنامة ١٣١٠"))
    previous["sides"].insert(0, (
        "S251", "ص١٧٢ لقائمة القرى وص٢٠٦ لوصف القصبة", "صورة النشرة المطبوعة",
        "٥١ قرية في الناحية و٦٥٣ خانة و٤٬١٠٦ نسمة في القصبة.", "تصف النشرة العدد المذكور لسكان القصبة بأنه للمسلمين.",
    ))
    comparisons["W44"]["links"].extend([("map.html#L40", "نقطة التجمع في الفهرس"), ("evidence.html#D13", "لوحة ١٩٤٣")])
    comparisons["W44"]["finding"] += " " + DALLOZA_MAP
    data["comparisons"].extend([
        dict(id="W46", title="قلعة أبي سفيان بين المخطط ورصد الأضرار",
             question="كيف ثبت اسم الموضع وما الذي رصده التقرير بعد الزلزال؟",
             finding=CASTLE + " " + CASTLE_DAMAGE, links=[("map.html#L09", "موضع البارة"), ("evidence.html#D37", "المسقط الأفقي")],
             sides=[
                 ("S167", "معجم البلدان، مدخل البارة", "وصف بلدة وحصن",
                  "يذكر الحصن والبساتين في وصف البارة.", "لا يصف أبراج المبنى القائم أو موضع البئر."),
                 ("S249", "المجلد الأول ص١٠٩", "مخطط ووصف وصور",
                  "يحدد وصف البريج والبرجين القائمين وبئر جب علّون.", "تأريخ الإنشاء ونسبة البناء قيد البحث."),
                 ("S82", "مسح ٢٠٢٣، ص٥–٦", "رصد آثار الزلزال",
                  "يذكر انهيار جدران في القلعة وكنيسة الحصن.", "تعيين كل عنصر متضرر يحتاج مخططًا إضافيًا."),
             ]),
        dict(id="W47", title="مديرو أريحا بين نشرات الولاية وملف الأحوال",
             question="ماذا تضيف النشرات وماذا يضيف ملف الوكالة؟", finding=BILAL + " " + ADMIN_1310 + " " + AZIZ,
             links=[("late-ottoman.html#R37", "قيد بلال آغا"), ("late-ottoman.html#R38", "قيد أحمد مختار"),
                    ("archive-access.html#A25", "طلب ملف الوكالة")],
             sides=[
                 ("S250", "ص٧٧ من سالنامة ١٢٩٥هـ", "قيد في نشرة",
                  "يسمّي بلال آغا مديرًا للناحية.", "السنة تخص النشر."),
                 ("S251", "ص١٧١–١٧٢ من سالنامة ١٣١٠هـ", "جدول المدير والأعضاء",
                  "يسمّي أحمد مختار أفندي ويورد قائمة أعضاء الإدارة ودائرة البلدية.", "تواريخ القرارات تحتاج إلى ملفات التعيين."),
                 ("S252", "ص٣٠٠ وص٣٠٢ من نشر جان باز", "نقل ملف أحوال",
                  "يذكر جواب حلب رقم ٧٦٧ وقيد الوكالة لمدة شهرين.", "تاريخ الوكالة نفسها وصور الملف والمراسلة مطلوبان."),
             ]),
    ])
    articles = {item["id"]: item for item in data["articles"]}
    for key, detail, refs, href, label in [
        ("ancient", DALLOZA_BUILDINGS, "S248 S245", "timeline.html#T189", "المدافن والكنيسة في دللوزة"),
        ("medieval", CASTLE, "S249 S167", "witnesses.html#W46", "البريج وجب علّون في البارة"),
        ("ottoman", BILAL + " " + ADMIN_1310 + " " + CENSUS_1310, "S250 S251", "witnesses.html#W47", "ناحية أريحا في سالنامتَي ١٢٩٥ و١٣١٠هـ"),
        ("ottoman", AZIZ, "S252", "late-ottoman.html#R39", "وكالة مديرية أريحا في ملف الأحوال"),
        ("ottoman", NURI, "S253 S189", "timeline.html#T195", "نسخة من مؤلفات محمد نوري"),
        ("modern", DALLOZA_MAP, "S109 S246 S247", "map.html#L40", "نقطة دللوزة وخريطة ١٩٤٣"),
        ("contemporary", CASTLE_DAMAGE, "S249 S82", "timeline.html#T194", "الترميم والضرر في قلعة أبي سفيان"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
