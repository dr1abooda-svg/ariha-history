"""Collate the printed endorsement, Ariha appointments, and al-Bara witnesses."""

from pathlib import Path
from urllib.parse import quote

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from mufti_register_and_water_research import NURI_EDITION
from yearbook_series_and_survey_records import REVIEW_DATE


NUR_ITEM = "https://archive.org/details/AAlexandrina-094127"
NUR_DATE = "١٣٠٦هـ / ١٨٨٨–١٨٨٩م، السنة في خاتمة التقريظ"
NUR_LOCATOR = "ص٣٩–٤٠ المطبوعة، نسخة الإسكندرية 094127، الملف ص٤٦–٤٧"


def nur_page(copy, page):
    filename = quote(f"{copy}_كتاب_نور_الانصاف_فى_كشف_ظلمة_الخلاف.pdf")
    return f"https://archive.org/download/AAlexandrina-{copy}/{filename}#page={page}"


NUR_IMAGES = [
    (nur_page("094127", 46), "ص٣٩، صدر التقريظ · 094127"),
    (nur_page("094127", 47), "ص٤٠، التاريخ والتوقيع · 094127"),
    (nur_page("084993", 52), "ص٣٩–٤٠ في النسخة 084993 · الملف ص٥٢–٥٣"),
    (nur_page("121793", 48), "ص٣٩–٤٠ في النسخة 121793 · الملف ص٤٨–٤٩"),
]
URKMEZ = "https://eski.atauni.edu.tr/yuklemeler/3019dc8fa73bbe00dce40b5ee797c21e.pdf"
EFE = "https://doi.org/10.18560/cukurova.1064"
EFE_PAGE = (
    "https://arastirmax.com/en/system/files/dergiler/260436/makaleler/4/1/"
    "arastirmax-islevsel-bir-toplumsal-gecis-formu-reyhanli-asireti-ornegi.pdf#page=13"
)
APPOINTMENT_CODES = "İ.MVL 431/18989؛ İ.MVL 436/19288؛ MVL 757/48؛ A.MKT.MVL 120/12 و120/77"
BATH_ARTICLE = "https://al-qantara.revistas.csic.es/index.php/al-qantara/article/view/719"
BATH_FIGURE = (
    "https://backoffice.biblio.ugent.be/download/01H90WC2CBZ2JC3F7HEAVX8EJ9/"
    "01H90WHRMJ8ZVPE9WKH24AVKCC#page=4"
)
COMMONS = "https://commons.wikimedia.org/wiki/"
SOUBAT_1996, SOUBAT_DOOR = (
    COMMONS + quote(f"File:Deir_Sobat,_al-Bara_(البارة),_Syria_-_{scene}_-_PHBZ024_2016_{number}_-_Dumbarton_Oaks.jpg",
                   safe=":(),")
    for scene, number in [("General_view", "6919"), ("Medallion_above_south_doorway_to_main_space", "6922")]
)
QALAMOUN = (
    "https://damascusinstitute.org/wp-content/uploads/2024/03/"
    + quote("الآثار-السورية-في-العدد-السابع-والعشرين-من-مجلة-قلمون.pdf")
)

NURI_FACSIMILE = (
    "يقدّم صدر التقريظ في ص٣٩ من طبعة «نور الإنصاف» محمد نوري أفندي ابن المرحوم الحاج مصطفى أفندي "
    "ويأتي وصف «مفتي أريحاء» بعد اسم الحاج مصطفى أفندي. وفي ص٤٠ تظهر سنة ١٣٠٦هـ في خاتمة الأبيات، "
    "ويوقّع محمد نوري باسمه واسم أبيه ونسبته الريحاوية. قوبل الموضع في صور طبعة مقتنيات الإسكندرية. "
    "يذكر التقديم والده بصفة المفتي بحسب موضع اللقب. ويبقى تعيين محمد نوري في إفتاء أريحا بحاجة إلى سند مستقل."
)
DIRECTORS = (
    "ينقل نعيم أوركمز تعيين سعد الله بك في مديرية قضاء أريحا ابتداءً من ١٣ آذار ١٨٦٠، ويعزو ذلك إلى إرادة "
    "مؤرخة في ٤ أيار. ويذكر انتقال سعد الدين أفندي من مديرية إسكلة الإسكندرونة إلى أريحا ابتداءً من ١٣ آب. "
    "يظهر ١٨٧٦ في قوس التاريخ عند ذكر آذار إلى جانب ١٨٦٠ في المتن. تُراجع صيغة التاريخ في الإرادة الأصلية."
)
SUCCESSION = (
    "يذكر آيدن إفه سعد الله بك مديرًا لأريحا في توصية مجلس إيالة حلب بنقله إلى قائمقامية الريحانية في ٩ آب ١٨٦٠، "
    "ثم يشير إلى خلاصة موافقة على تعيينه بالوكالة في أيلول. وتورد الحاشية ٧٠ خلو مديرية أريحا في قيد ١٦ أيلول، "
    "وتُحيل إلى مراسلة ٧ تشرين الأول التي تذكر سعد الدين أفندي مديرًا بالوكالة. "
    "تتعدد تواريخ التوصية والإحالة والإجراء، ويبقى ترتيب المباشرة وصفتها بحاجة إلى مقابلة الأصول."
)
BATH_PLAN = (
    "يقابل سادي ماريشال في الشكل ٢ بين مخططي حمّام البارة قبل التعديل وبعده، اعتمادًا على رسمَي شاربانتييه "
    "في ص٤٨٦ و٤٩٠. يُظهر المخطط الأقدم حوضًا متصلًا بقاعة الحمّام، ويُظهر مخطط المرحلة الإسلامية نافورة "
    "في موضعه وتوزيع أحواض الغسل. ويذكر ماريشال إدخال البخار إلى الحجرة الساخنة ضمن التعديل."
)
KIDNER = (
    "تتضمن مجموعة فرانك كِدنر في دمبارتون أوكس لقطتين لدير سوباط مؤرختين في ١٩٩٦. "
    "رقم 6919 مشهد عام، ورقم 6922 يُعيّن الزخرفة الدائرية فوق المدخل الجنوبي للقاعة الرئيسة. "
    "تتيح الصورتان مقابلة مشهد المبنى وتفصيل معماري مؤرّخ قبل أعمال الصون الحديثة."
)
COMMUNITY = (
    "يعرض منير القسقاس في «قلمون» أعمال مركز آثار إدلب في دير سوباط، ومنها استكمال أجزاء مفقودة من حجارة "
    "الجدار الداخلي سنة ٢٠١٧ والتصوير والرفع الهندسي. ويذكر تدخلات لتدعيم الجدار الخارجي وإشراك عمال القرى "
    "وتنظيم أنشطة توعية للطلاب. وتستند دراسته لحالة البارة إلى الرصد الميداني و١٦ مقابلة مع سكان وآثاريين."
)
DIRECTORS_PERIOD = "آذار–تشرين الأول ١٨٦٠م، تواريخ وردت في الدراسات"


def add_nuri_and_ariha_appointments(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S459", "C445", "T384", "late", "الإفتاء والآثار المطبوعة",
         NUR_DATE, (1888, 1889), "تقريظ محمد نوري في صور طبعة نور الإنصاف",
         NURI_FACSIMILE, NUR_ITEM, NUR_IMAGES[0][0], "edition",
         f"أبو الهدى الصيادي، نور الإنصاف، مطبعة محمد أفندي مصطفى، ١٣٠٦هـ، {NUR_LOCATOR}",
         "S130", "S130 S192 S189", "L01", "G04 G05", "", "السنة المثبتة في خاتمة التقريظ",
         "verified", "قوبل صدر التقريظ وخاتمته والتوقيع بصور ص٣٩–٤٠ من ثلاث نسخ رقمية."),
        ("S460", "C446", "T385", "late", "مديرو أريحا العثمانيون",
         "آذار–آب ١٨٦٠م، تواريخ نفاذ في الدراسة", (1860, 1860), "سعد الله بك وسعد الدين أفندي في مديرية أريحا",
         DIRECTORS, URKMEZ, URKMEZ + "#page=64", "study",
         "نعيم أوركمز، الإسكندرونة من التنظيمات إلى الحرب العالمية الأولى، جامعة أتاتورك، ٢٠١٢، ص٣٩؛ الملف ص٦٤، الحاشيتان ١٦٨ و١٦٩",
         "S460", "S461 S39", "L01", "G06", "", "تواريخ منقولة في الدراسة",
         "indirect", "قُرئ المتن ورقم الإرادة وإحالتا نقل سعد الدين. صور وثائق التعيين قيد البحث."),
        ("S461", "C447", "T386", "late", "المراسلات الإدارية",
         "آب–تشرين الأول ١٨٦٠م، تواريخ المراسلات بحسب الدراسة", (1860, 1860),
         "شغور مديرية أريحا والتعيين بالوكالة في مراسلات ١٨٦٠",
         SUCCESSION, EFE, EFE_PAGE, "study",
         "آيدن إفه، مجلة دراسات تشوكوروفا، ج٣ ع١، ٢٠١٧، ص٨٠، الملف ص١٣، الحاشيتان ٦٨ و٧٠",
         "S461", "S460 S39 S88", "L01", "G06", "", "تواريخ المراسلات بحسب الناقل",
         "indirect", "قُرئت أوصاف المراسلات وحواشيها وقوبلت بإحالات أوركمز."),
        ("S462", "C448", "T387", "medieval", "عمارة حمّام البارة",
         "العصور الإسلامية الأولى، مرحلة التعديل", (661, 900), "مسقطا حمّام البارة قبل تعديل نظام الاستحمام وبعده",
         BATH_PLAN, BATH_ARTICLE, BATH_FIGURE, "study",
         "سادي ماريشال، من الحمّامات القديمة إلى الحمّامات الإسلامية، القنطرة، ج٤٤ ع١، ٢٠٢٣، ص٣–٤، الشكل ٢",
         "S462", "S454 S455 S445", "L09", "G10 G15", "", "مرحلة التعديل بحسب الدراسة المقارنة",
         "verified", "قوبلت مواضع الحوض والنافورة وأحواض الغسل في الرسمين، وقُرئت إحالة الرسمين إلى شاربانتييه."),
        ("S463", "C449", "T388", "modern", "توثيق معماري مصور",
         "١٩٩٦م، سنة الالتقاط المفهرسة", (1996, 1996), "دير سوباط ومدخل قاعته في صور فرانك كِدنر",
         KIDNER, SOUBAT_1996, SOUBAT_1996, "reference",
         "مجموعة فرانك كِدنر، دمبارتون أوكس، PHBZ024_2016_6919 وPHBZ024_2016_6922، بطاقتا الصورتين",
         "S463", "S426 S456 S427", "L09 L50", "G15", "", "سنة التصوير في بيانات البطاقتين",
         "verified", "قُرئ تاريخ الصورتين وعنواناهما ورقما الحفظ في بطاقات مجموعة دمبارتون أوكس."),
        ("S464", "C450", "T389", "modern", "مشاركة الأهالي في صون المعالم",
         "٢٠١٧–٢٠٢٤م، التدخّل ونشر دراسة الرصد", (2017, 2024), "تدخلات مركز آثار إدلب في سوباط وتوثيقها",
         COMMUNITY, QALAMOUN + "#page=81", QALAMOUN + "#page=89", "study",
         "منير القسقاس، موقع البارة أنموذجًا، مجلة قلمون ع٢٧، نيسان ٢٠٢٤، ص٧٧ و٧٩ و٨٥–٨٦؛ الملف ص٨١ و٨٣ و٨٩–٩٠",
         "S464", "S419 S428 S458", "L09 L50", "G15", "", "سنة التدخل وتاريخ نشر الدراسة",
         "verified", "قُرئت مبادرات صون المبنى ومنهج المقابلات الميدانية في دراسة عضو فريق الصون."),
    ])
    update_nuri_evidence(data)
    add_late_records(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", "يُظهر مسقط حمّام البارة الأقدم قاعةً وحوضًا متصلًا بها وسلسلة من حجرات الاستحمام.",
         "S462", "witnesses.html#W77", "مسقط حمّام البارة قبل التعديل"),
        ("medieval", BATH_PLAN, "S462", "witnesses.html#W77", "الماء والبخار في مرحلتَي الحمّام"),
        ("ottoman", NURI_FACSIMILE, "S459", "late-ottoman.html#R70", "تقريظ محمد نوري سنة ١٣٠٦هـ"),
        ("ottoman", DIRECTORS + " " + SUCCESSION, "S460 S461",
         "late-ottoman.html#R69", "مديرية أريحا في مراسلات ١٨٦٠"),
        ("modern", KIDNER, "S463", "witnesses.html#W73", "صورتا دير سوباط سنة ١٩٩٦"),
        ("contemporary", COMMUNITY, "S464", "witnesses.html#W73", "مبادرات الصون في البارة"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("nuri-and-ariha-reviews.json"))


def update_nuri_evidence(data):
    claims = {claim[0]: i for i, claim in enumerate(data["claims"])}
    claim = data["claims"][claims["C120"]]
    data["claims"][claims["C120"]] = (*claim[:2], NUR_DATE, claim[3], NURI_FACSIMILE,
                                     "verified", "S459 S130 S62 S66 S63")
    claim = data["claims"][claims["C189"]]
    edition_finding = (
        "تُفهرس طبعة ١٣٠٦هـ لدى مكتبة الإسكندرية ومكتبة أتاتورك ومكتبة الملّة. "
        + NURI_FACSIMILE
    )
    data["claims"][claims["C189"]] = (*claim[:4], edition_finding, "verified", "S192 S459 S130 S254")
    source = next(item for item in data["sources"] if item["id"] == "S192")
    source["available"] = "بطاقة الطبعة لدى الحافظ، وصور ص٣٩–٤٠ في بطاقة الشاهد S459."
    source["checkScope"] = source["available"]
    source["relatedClaims"].append("C445")
    gap = next(item for item in data["gaps"] if item["id"] == "G05")
    gap["known"] += " وقوبلت صفتُه وتاريخُ خاتمة تقريظه بصور ص٣٩–٤٠ من طبعة ١٣٠٦هـ."
    gap["next"] = (
        "قابل ورقة ٥٦أ من الدفتر ٠٣٥ وص١٤٣ من الدفتر ٠٣٦، واطلب ملف الأحوال ١٢٨/٩ "
        "وبطاقة مخطوط تعطير النادي تاريخ – طلعت 2083."
    )


def add_late_records(data):
    data["lateRecords"].extend([
        dict(id="R69", kind="appointment", title="مديرا أريحا في مراسلات سنة ١٨٦٠", period=DIRECTORS_PERIOD,
             locator=APPOINTMENT_CODES, refs="S460 S461", state="text",
             detail=DIRECTORS + " " + SUCCESSION, url=URKMEZ + "#page=64",
             limit="إحالات من دراستين. تلزم صور الوثائق لضبط تاريخ نفاذ كل تعيين وبداية العمل ونهايته."),
        dict(id="R70", kind="appointment", title="تقريظ محمد نوري وذكر والده الحاج مصطفى مفتي أريحا", period=NUR_DATE,
             locator=NUR_LOCATOR, refs="S459 S192 S130", state="facsimile",
             detail=NURI_FACSIMILE, url=NUR_IMAGES[0][0], limit="تثبت الصيغة المطبوعة. منشور تولية محمد نوري في أريحا قيد البحث."),
    ])
    for person, name, latin, role, note in [
        ("P114", "سعد الله بك", "Sadullah Bey", "مدير قضاء أريحا ومرشح لقائمقامية الريحانية",
         "يذكره مجلس إيالة حلب مديرًا لأريحا عند توصيته بنقله في ٩ آب ١٨٦٠."),
        ("P115", "سعد الدين أفندي", "Saadettin / Sadeddin Efendi", "مدير لأريحا بالوكالة بحسب إحدى المراسلات",
         "تحتاج المقابلة بين تاريخ النفاذ وتاريخ المراسلة وتحديد صفة التكليف إلى الأصول."),
    ]:
        data["latePeople"].append(dict(
            id=person, record="R69", name=name, latin=latin, period=DIRECTORS_PERIOD, role=role,
            scope="مديرية قضاء أريحا بحسب المراسلات المنقولة.", note=note, refs="S460 S461",
            locator=APPOINTMENT_CODES, state="text", kind="appointment",
        ))


def add_comparisons(data):
    entries = {item["id"]: item for item in data["comparisons"]}
    nuri = entries["W30"]
    nuri["finding"] = nuri["finding"].replace(NURI_EDITION, NURI_FACSIMILE)
    nuri["direct"]["S459"] = NUR_IMAGES[0][0]
    nuri["sides"][:2] = [
        ("S459", NUR_LOCATOR, "صورة الطبعة",
         "يذكر صدر التقريظ لقبه واسم والده، وتحمل خاتمته سنة ١٣٠٦هـ ونسبة الريحاوي.",
         "تاريخ التعيين في الإفتاء يحتاج منشور التولية."),
        ("S130", "ص٩ من التحقيق الحديث، الملف ص١٣", "نقل عن الطبعة القديمة",
         "يوافق النقل اسم محمد نوري ولقبه واسم والده في صدر التقريظ.", "قوبل النص بص٣٩ من الطبعة."),
        ("S192", "مكتبة الإسكندرية، DAF-Job:94127", "بطاقة الطبعة",
         "تسجّل سنة ١٣٠٦هـ ومطبعة محمد أفندي مصطفى.", "تعيّن البطاقة النسخة التي قوبلت صورها."),
    ]
    nuri["links"].append(("late-ottoman.html#R70", "تقريظ سنة ١٣٠٦هـ"))
    administration = entries["W21"]
    administration["finding"] += " " + SUCCESSION
    administration["links"].append(("late-ottoman.html#R69", "مراسلات المديرية في ١٨٦٠"))
    administration["direct"].update({"S460": URKMEZ + "#page=64", "S461": EFE_PAGE})
    administration["sides"].extend([
        ("S460", "ص٣٩، الحاشيتان ١٦٨ و١٦٩", "دراسة تنقل قرارات تعيين",
         "تذكر انتقال سعد الله بك وسعد الدين أفندي إلى أريحا في ١٨٦٠.", "يُطلب أصل الإرادة لضبط التاريخ."),
        ("S461", "ص٨٠، الحاشية ٧٠", "إحالات إلى مراسلات",
         "يذكر خلو المديرية في أيلول ووكالة سعد الدين في مراسلة تشرين الأول.", "تُقابل تواريخ الطلب والبت والنفاذ."),
    ])
    bath = entries["W77"]
    bath["finding"] += " " + BATH_PLAN
    bath["direct"]["S462"] = BATH_FIGURE
    bath["sides"].append((
        "S462", "ص٣–٤، الشكل ٢", "رسمان عن الحفريات",
        "الحوض في الرسم الأقدم والنافورة وأحواض الغسل في الرسم الإسلامي.", "الرسمان عن لوحتَي شاربانتييه.",
    ))
    soubat = entries["W73"]
    soubat["finding"] += " " + KIDNER + " " + COMMUNITY
    soubat["direct"].update({"S463": SOUBAT_1996, "S464": QALAMOUN + "#page=89"})
    soubat["sides"].extend([
        ("S463", "١٩٩٦، الصورتان 6919 و6922", "صورتان من مجموعة دمبارتون أوكس",
         "مشهد عام وزخرفة المدخل الجنوبي للقاعة.", "سنة الالتقاط في بيانات المجموعة."),
        ("S464", "٢٠٢٤، ص٨٥–٨٦", "رصد ميداني ومقابلات",
         "ترميم الجدار الداخلي وتوثيق المبنى ومبادرات توعية محلية.", "نُشرت الدراسة بعد أعمال الصون."),
    ])
    soubat["links"].append((SOUBAT_DOOR, "صورة زخرفة المدخل الجنوبي، ١٩٩٦"))
