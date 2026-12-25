"""Cross-check historical buildings, archival dates and the administration of Ariha."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from local_memory import sort_timeline

BUTLER = "https://archive.org/details/h-c-butler-early-churches-in-syria-fourth-to-seventh-centuries"
BUTLER_PAGE = BUTLER + "/page/n54/mode/1up"
FOURDRIN = "https://www.persee.fr/doc/acths_1260-8726_1995_act_118_1_6747"
SYRIA = "https://www.persee.fr/doc/syria_0039-7946_1998_num_75_1_7557"
KKA_VIEWER = (
    "https://viewer.joomag.com/kuy%C3%9Bd-i-kad%C3%8Eme-ar%C5%9E%C4%B0v-katalo%C4%9Eu/"
    "0078088001440537970/"
)
KKA = KKA_VIEWER + "p166"
KKA_CODE = "TKG. KK.TTd.389"
SAL1305 = SAL_BASE + "130500000016"
SAL1305_PAGE = SAL1305 + "#page=183"
DECREE_386 = "https://democraticac.de/wp-content/uploads/2021/06/%D8%A7%D9%84%D9%88%D8%AB%D8%A7%D8%A6%D9%82-%D8%A7%D9%84%D8%B3%D9%88%D8%B1%D9%8A%D8%A9-%D8%A7%D9%84%D9%85%D8%B1%D8%A7%D8%B3%D9%8A%D9%85-%D9%88%D8%A7%D9%84%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%A7%D9%84%D8%B5%D8%A7%D8%AF%D8%B1%D8%A9-%D9%81%D9%8A-%D8%B9%D8%A7%D9%85-1937.pdf#page=139"
IHR = "https://ihrelief.org/en/water/"

DALLOZA = (
    "يذكر هوارد كروسبي بتلر كنيسة دللوزة في جبل ريحا في فصل كنائس القرن الرابع. "
    "ويصفها في ص٣٧ بأنها شبه مهدّمة وبأن مخططها وأبعادها قريبان من كنيسة سرجيلا، "
    "مع غياب الجناحين العرضيين غير البارزين. وتحيل الحاشية ٥٠ إلى ص١٣٣ والشكل ١٥١ "
    "من منشورات بعثة برنستون، العمارة، شمال سورية. التأريخ تصنيف معماري، وتحتاج مطابقة المبنى "
    "بالكنيسة ذات البهو الواحد في وصف عفاف ليلا إلى مقابلة المخطط."
)
BARA = (
    "رجّح جان باسكال فوردران في دراسة ١٩٩٥ أن الأطلال التي درسها في البارة تضم بناءً فرنجيًا، "
    "وعرض في دراسة ١٩٩٨ رسم القاعة العليا لبرجها وصورة من سنة ١٩٨٢. ويذكر وصف البارة في "
    "سالنامة ١٣٠٥هـ أن حصنها اشتهر إبان الحروب الصليبية. يترك غازي علولو تاريخ إنشاء المبنى "
    "المسمّى قلعة أبي سفيان قيد البحث. تحتاج مطابقة نطاق التحصينات وبرج فوردران بمسقط القلعة "
    "وبحصن ياقوت إلى مقابلة مواضع الأبنية."
)
WAQF_REGISTER = (
    f"يقيد فهرس قيود قديمة الرسمي دفتر أوقاف حلب بالرمز {KKA_CODE} "
    "والرقم القديم 564/556 في ٣٧٦ ورقة، ويؤرخه بسنة ٩٩٢هـ. "
    "ويرجّح محررو نشر دفتر ٣٩٧ سنة ٩٥٧هـ بمطابقة قيود الأوقاف مع دفتر ٤٥٤، "
    "ويذكرون أن تاريخ تحريره غير مدوّن عليه. يُطلب صدر الدفتر وخاتمته مع أوراق أريحا "
    "لتمييز تاريخ مادته من تاريخ النسخة أو الفهرسة."
)
CENSUS_1305 = (
    "تصف ص١٧٥ من سالنامة حلب ١٣٠٥هـ قصبة أريحا داخل قضاء إدلب بـ٦٥٣ خانة و٤٬١٥٠ نسمة، "
    "وتصف سكانها المذكورين بأنهم مسلمون. وتضعها عند جبل الزاوية المذكور أيضًا باسم جبل الأربعين. "
    "وفي نشر ١٣١٠هـ العدد نفسه للخانات و٤٬١٠٦ نسمة. يخص الرقمان وصف القصبة، "
    "وتبقى سنتا الحصر ومنهج العد غير معيّنة."
)
TRANSFER = (
    "يسمّي القرار رقم ٣٨٦ المؤرخ في ٢٢ آب ١٩٣٧ أبا الهدى الجندي مديرًا لناحية أريحا، "
    "وينقله إلى ناحية رأس العين برتبته وراتبه. النص في إعادة نشر القرارات، ص١٣٦، "
    "بإحالة إلى العدد ٣٤ من الجريدة الرسمية في ٩ أيلول ١٩٣٧، ص٧٤٣–٧٤٤. "
    "تبقى صورة العدد الأصلي وقرار تعيينه الأول في أريحا قيد الطلب."
)
WATER = (
    "تسجل منظمة الإغاثة الإنسانية الدولية مشروعًا بين ١٤ كانون الثاني و١٥ تموز ٢٠٢٣ "
    "شمل أريحا ومحَمبل ومعترم. وتذكر تأهيل محطات مياه الشرب بالطاقة النظيفة وإصلاح خطوط "
    "الصرف وتوسيع شبكة في معترم. العدد المعلن ٣٤٬٠٠٠ مستفيد للمشروع بمجمله، وتوزيع "
    "المستفيدين والمحطات بين المواقع الثلاثة غير مبيّن في البطاقة."
)
YEARBOOK_PERIOD = "١٣٠٥هـ / ١٨٨٧–١٨٨٨م"
REGISTER_PERIOD = "٩٥٧هـ في نشر تحرير ٣٩٧؛ ٩٩٢هـ في فهرس الحافظ"
TRANSFER_DATE = "٢٢ آب ١٩٣٧م"
DALLOZA_PERIOD = "القرن الرابع في تصنيف بتلر"
WATER_PERIOD = "كانون الثاني–تموز ٢٠٢٣م"

SOURCES = [
    ("S255", "هوارد كروسبي بتلر، كنيسة دللوزة في جبل ريحا", BUTLER, BUTLER_PAGE, "study",
     "Early Churches in Syria، برنستون ١٩٢٩، ص٣٧ وحاشية ٥٠؛ الملف ص٥٥.",
     "قُرئ وصف الكنيسة وموضعه في فصل القرن الرابع. الرسم في الصفحة نفسها لكنيسة خربة حاس.",
     "C254", "G15", "L39 L40", "T196"),
    ("S256", "جان باسكال فوردران، تحصينات البارة في القرن الثاني عشر", FOURDRIN, FOURDRIN, "study",
     "Pèlerinages et croisades، باريس ١٩٩٥، ص٣٥١–٤٠٦؛ مقدمة ص٣٥١ والإحالات إلى الأشكال ٢–٤.",
     "قُرئت مقدمة الدراسة المنشورة وموضع ترجيح المرحلة الفرنجية.",
     "C255", "G10 G15", "L09", "T197"),
    ("S257", "فوردران، رسم برج البارة وصورته", SYRIA, SYRIA + "?pageId=T1_291", "study",
     "Syria، المجلد ٧٥، ١٩٩٨، ص٢٧٩–٢٩٤؛ ص٢٩١، الأشكال ٢٣أ–٢٥.",
     "قوبلت تسميات الأشكال، ومنها صورة القاعة العليا للبرج من سنة ١٩٨٢.",
     "C255", "G10 G15", "L09", "T197"),
    ("S258", "فهرس قيود قديمة، الرقم الجاري لدفتر أوقاف حلب ٥٥٦", KKA, KKA, "catalog",
     "المديرية العامة للطابو والمساحة، فهرس الأوقاف ص١٥٥، الملف ص١٦٦، العمود ٣٨٩.",
     "قوبل رمز الصندوق والرقم القديم وعدد الأوراق والتاريخ المفهرس. الأصل مطلوب.",
     "C33 C126 C256", "G07", "L01", "T12"),
    ("S259", "سالنامة حلب ١٣٠٥هـ، وصف قصبة أريحا والبارة", SAL1305, SAL1305_PAGE, "salname",
     "إسام D02458، العدد ١٦؛ ص١٧٤–١٧٥ المطبوعة، الملف ص١٨٢–١٨٣، قسم قضاء إدلب.",
     "قُرئ سطر خانات القصبة وسكانها، وذكر جبل الزاوية والأربعين عقب السطر، ثم البارة وحصنها.",
     "C255 C257", "G06 G15 G16", "L01 L02 L09", "T197 T198"),
    ("S260", "القرار ٣٨٦ لسنة ١٩٣٧، نقل مدير ناحية أريحا", DECREE_386, DECREE_386, "reference",
     "الوثائق السورية، قرارات ١٩٣٧، ص١٣٦؛ الملف ص١٣٩. الجريدة الرسمية، العدد ٣٤، ص٧٤٣–٧٤٤ بالإحالة.",
     "قُرئ البند الثالث في النص المنشور، مع اسم أريحا ورأس العين وتاريخ القرار. صورة الجريدة الأصلية مطلوبة.",
     "C258", "G06 G15", "L01 L02", "T199"),
    ("S261", "الإغاثة الإنسانية الدولية، مشروع المياه في أريحا ومحَمبل ومعترم", IHR, IHR, "reference",
     "Water Sanitation & Hygiene، بطاقة إعادة تأهيل محطات مياه الشرب بالطاقة النظيفة، ١٤ كانون الثاني–١٥ تموز ٢٠٢٣.",
     "قوبل نطاق المشروع الزمني والجغرافي والعدد الإجمالي الذي ذكره المنفّذ.",
     "C259", "G15", "L01 L02", "T200"),
]


def add_archival_dates_and_ariha_administration(data, date):
    for key, title, url, direct, kind, locator, check, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=check,
            accessCode="partial" if kind == "catalog" else "read", statusDate=date,
            checkScope=check, workKey=key, sharedAccess=None, relatedClaims=claims.split(),
            relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend([
        ("C254", "آثار المباني", DALLOZA_PERIOD, "كنيسة دللوزة في تصنيف بتلر",
         DALLOZA, "verified", "S255 S248"),
        ("C255", "عمارة العصور الوسطى", "القرن الثاني عشر عند فوردران",
         "شواهد تأريخ تحصينات البارة ومطابقتها", BARA, "verified", "S256 S257 S259 S249"),
        ("C256", "الأوقاف وفهرسة السجلات", REGISTER_PERIOD, "رقم دفتر الأوقاف واختلاف تأريخه",
         WAQF_REGISTER, "verified", "S258 S08 S135"),
        ("C257", "السكان والجغرافيا", YEARBOOK_PERIOD, "٦٥٣ خانة و٤٬١٥٠ نسمة في قصبة أريحا",
         CENSUS_1305, "verified", "S259 S251"),
        ("C258", "الإدارة", TRANSFER_DATE, "نقل مدير ناحية أريحا أبي الهدى الجندي",
         TRANSFER, "indirect", "S260 S64"),
        ("C259", "المياه والخدمات", WATER_PERIOD, "نطاق مشروع المياه في أريحا ومحَمبل ومعترم",
         WATER, "verified", "S261 S132 S125"),
    ])
    add_register_and_timeline(data)
    add_comparisons_and_articles(data)
    apply_gap_reviews(data, Path("archival-dates-and-administration-reviews.json"))
    gap_claims = {"G06": "C257 C258", "G07": "C256", "G10": "C255",
                  "G15": "C254 C255 C257 C258 C259"}
    for gap in data["gaps"]:
        if gap["id"] in gap_claims:
            gap["claims"] += " " + gap_claims[gap["id"]]


def add_register_and_timeline(data):
    archive = next(item for item in data["archives"] if item["id"] == "tk-kka556")
    archive.update(number=f"TK KKA 556 / {KKA_CODE}", year="نحو ١٥٥٠ / ١٥٨٤ في فهرس الحافظ",
                   hijri="٩٥٧ / ٩٩٢هـ", refs=archive["refs"] + " S258",
                   description=archive["description"] + " " + WAQF_REGISTER)
    existing = next(item for item in data["timeline"] if item["id"] == "T12")
    existing.update(period=REGISTER_PERIOD, description=existing["description"] + " " + WAQF_REGISTER,
                    refs=existing["refs"] + " S258", claims=existing["claims"] + " C256",
                    dateKind="تأريخان في فهرس الحافظ والنشر التحقيقي")
    data["lateRecords"].append(dict(
        id="R41", period=YEARBOOK_PERIOD, kind="salname", title="سكان قصبة أريحا في سالنامة ١٣٠٥هـ",
        locator="ص١٧٥ المطبوعة، الملف ص١٨٣، ضمن وصف قضاء إدلب", detail=CENSUS_1305,
        limit="تاريخ النشرة معلوم. تاريخ الحصر وطريقته غير مبيّنين.",
        url=SAL1305_PAGE, refs="S259 S251", state="facsimile",
    ))
    data["lateStats"].append(dict(period=YEARBOOK_PERIOD, scope="بلدة أريحا", value="653 خانة؛ 4,150 نسمة",
                                   record="R41", note="ص١٧٥، عدد السكان المسلمين في وصف القصبة."))
    for key, era, period, years, title, detail, refs, claim, places, gaps, level, date_kind in [
        ("T196", "ancient", DALLOZA_PERIOD, (301, 400), "كنيسة دللوزة في كتاب بتلر",
         DALLOZA, "S255 S248", "C254", "L39 L40", "G15", "verified", "تصنيف معماري"),
        ("T197", "medieval", "١٠٩٨–١١٤٨م، نطاق دراسة التحصينات", (1098, 1148),
         "تحصينات البارة في دراسة فوردران", BARA, "S256 S257 S259 S249", "C255",
         "L09", "G10 G15", "verified", "نطاق الدراسة"),
        ("T198", "late", YEARBOOK_PERIOD, (1887, 1888), "وصف سكان قصبة أريحا في سالنامة ١٣٠٥هـ",
         CENSUS_1305, "S259 S251", "C257", "L01 L02", "G06 G15 G16", "verified", "سنة النشرة"),
        ("T199", "modern", TRANSFER_DATE, (1937, 1937), "نقل مدير ناحية أريحا إلى رأس العين",
         TRANSFER, "S260 S64", "C258", "L01 L02", "G06 G15", "indirect", "تاريخ القرار"),
        ("T200", "modern", WATER_PERIOD, (2023, 2023), "مشروع تأهيل المياه في ثلاثة مواضع منها أريحا",
         WATER, "S261 S132 S125", "C259", "L01 L02", "G15", "verified", "مدة المشروع في بطاقة الجهة المنفّذة"),
    ]:
        data["timeline"].append(dict(id=key, era=era, period=period, title=title, description=detail,
                                     refs=refs, claims=claim, places=places, gaps=gaps, level=level,
                                     archive="", topic=title, dateKind=date_kind, gregorianRange=years))
    sort_timeline(data)
    data["evidence"].extend([
        dict(id="D39", category="printed-book", period="١٩٢٩م، تاريخ النشر", title="صفحة وصف كنيسة دللوزة عند بتلر",
             detail=DALLOZA, refs="S255 S248", locator="ص٣٧، يمين الصفحة، الحاشية ٥٠؛ الملف ص٥٥",
             url=BUTLER_PAGE, state="linked-scan",
             limit="الشكل ٣٦ في الصفحة لكنيسة خربة حاس. مخطط دللوزة في إحالة الحاشية.",
             rights="رابط إلى النسخة الرقمية لدى Internet Archive."),
        dict(id="D40", category="printed-book", period=REGISTER_PERIOD, title="صف دفتر أوقاف حلب في فهرس الحافظ",
             detail=WAQF_REGISTER, refs="S258 S08 S135", locator="ص١٥٥ المطبوعة، الملف ص١٦٦، العمود ٣٨٩",
             url=KKA, state="linked-scan", limit="الصف من فهرس الحافظ؛ أوراق الدفتر الأصلية مطلوبة.",
             rights="رابط إلى الفهرس المنشور لدى المديرية العامة للطابو والمساحة."),
        dict(id="D41", category="salname", period=YEARBOOK_PERIOD, title="صورة وصف قصبة أريحا في سالنامة ١٣٠٥هـ",
             detail=CENSUS_1305, refs="S259 S251", locator="ص١٧٥ المطبوعة، الملف ص١٨٣",
             url=SAL1305_PAGE, state="linked-scan", limit="الأعداد تخص وصف القصبة في النشرة.",
             rights="رابط إلى النسخة الرقمية لدى مكتبة إسام."),
    ])
    places = {item["id"]: item for item in data["places"]}
    for key, refs, claim, note in [
        ("L40", "S255", "C254", "وصف بتلر للكنيسة شاهد على المبنى، ولم يحدد إحداثياته."),
        ("L09", "S256 S257 S259", "C255", "تتطلب مطابقة برج فوردران بالمسقط تعيين مواضع التحصينات."),
        ("L01", "S259 S260 S261", "C257 C258 C259", ""),
    ]:
        place = places[key]
        place["refs"] += " " + refs
        place["claims"] += " " + claim
        if note:
            place["description"] += " " + note


def add_comparisons_and_articles(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    census = comparisons["W02"]
    census["title"] = "الخانات والسكان والقرى في أربع سالنامات لحلب"
    census["finding"] += " " + CENSUS_1305
    census["links"].insert(0, ("late-ottoman.html#R41", "قيد سالنامة ١٣٠٥هـ"))
    census["sides"].insert(0, ("S259", "ص١٧٥", "صورة النشرة المطبوعة",
                             "٦٥٣ خانة و٤٬١٥٠ نسمة في القصبة.", "تاريخ الحصر غير مبيّن."))
    comparisons["W46"]["finding"] += " " + BARA
    comparisons["W46"]["sides"].append((
        "S257", "ص٢٩١، الأشكال ٢٣أ–٢٥", "مسح ومخطط وصورة",
        "يحدّد عناصر من برج البارة في الدراسة.", "مطابقته بمبنى البريج تحتاج إلى خريطة للمجموعة.",
    ))
    data["comparisons"].append(dict(
        id="W48", title="تأريخ دفتر أوقاف حلب بين الفهرس والنشر التحقيقي",
        question="أي رقم يحدد الدفتر وما أساس التاريخين؟", finding=WAQF_REGISTER,
        links=[("evidence.html#D40", "صورة صف الفهرس"), ("archive-access.html#A26", "مواضع طلب الدفتر")],
        sides=[
            ("S258", "العمود ٣٨٩ في ص١٥٥", "فهرس الحافظ", "564/556؛ ٣٧٦ ورقة؛ ٩٩٢هـ.",
             "رقم الحفظ الجاري مفيد للطلب. مُستند تاريخ الفهرس غير مبيّن في الجدول."),
            ("S135", "ص٥٢ وص٥٤ من مقدمة نشر دفتر ٣٩٧", "نشر تحقيقي",
             "يُرجَّح ٩٥٧هـ بالمقابلة مع تحرير ٤٥٤، ويُنقل جدول إيراد الجامع.",
             "يلزم الأصل لإثبات تاريخ النسخة وموضع إيراد أريحا."),
        ],
    ))
    articles = {item["id"]: item for item in data["articles"]}
    for key, detail, refs, href, label in [
        ("ancient", DALLOZA, "S255 S248", "evidence.html#D39", "وصف كنيسة دللوزة في ص٣٧"),
        ("medieval", BARA, "S256 S257 S259 S249", "timeline.html#T197", "تأريخ تحصينات البارة"),
        ("ottoman", WAQF_REGISTER, "S258 S08 S135", "witnesses.html#W48", "رقم دفتر الأوقاف وتأريخه"),
        ("ottoman", CENSUS_1305, "S259 S251", "late-ottoman.html#R41", "سكان أريحا في سالنامة ١٣٠٥هـ"),
        ("modern", TRANSFER, "S260 S64", "timeline.html#T199", "نقل مدير ناحية أريحا عام ١٩٣٧"),
        ("contemporary", WATER, "S261 S132 S125", "timeline.html#T200", "مشروع مياه أريحا ومحَمبل ومعترم"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
