"""Locate parallel registers and collate historical and recent site documentation."""

from pathlib import Path

from archival_dates_and_ariha_administration import KKA_VIEWER
from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from local_memory import sort_timeline
from page_and_table_research import IBN_ADIM

SUMMARY_422 = "https://www.devletarsivleri.gov.tr/cdn?fileId=135#page=71"
SUMMARY_279 = "https://www.devletarsivleri.gov.tr/cdn?fileId=135#page=70"

KKA3 = KKA_VIEWER + "p58"
KKA3_CODE = "TKG. KK.TTd.75"
KAZCI = "https://dergipark.org.tr/tr/download/article-file/5830008#page=8"
BARA_PAGE = IBN_ADIM + "#page=157"
FOURDRIN_CONVENTS = "https://www.persee.fr/doc/topoi_1764-0733_2013_mel_12_1_2708"
BELL = "https://gertrudebell.ncl.ac.uk/d/gb-2-9-3-22"
SAL1308 = SAL_BASE + "130800000019"
SAL1308_PAGE = SAL1308 + "#page=152"
TURAN = "https://media.hal.science/hal-03206650v1"
TURAN_FILE = "https://media.hal.science/hal-03206650/file/ifpo_27632.jpg"
EARTHQUAKE = (
    "https://ansch.heritageforpeace.org/wp-content/uploads/2023/03/"
    "Report-of-the-impact-of-Eathquake-in-North-West-Syria-Dead-Cities.pdf#page=10"
)
DGAM = "https://whc.unesco.org/document/224511#page=18"

COPY_397 = (
    f"يفهرس أرشيف قيود قديمة مفصّل حلب الموازي لتحرير ٣٩٧ بالرمز {KKA3_CODE}، "
    "والرقم القديم 568/3، مؤرخًا بسنة ٩٤٣هـ وفي ٣٣٣ ورقة. يعيّن الفهرس بدء جبل السماق "
    "عند الورقة ٢١٠ب وجبل بني عليم عند ٢٢٥ب، ويذكر ٣٣ ورقة غير مرقّمة في مطلع الدفتر. "
    "يفهرس نشر الأرشيف نفس ريحا في الصفحات ٤٨٢–٤٨٤. يلزم طلب الوجهين وجدول الترقيم "
    "من الحافظ قبل مقابلة صفوف الأسماء مع تحرير ٣٩٧."
)
SUMMARY_REGISTERS = (
    "يضع فهرس منشورات الأرشيف نفس ريحا في ص٨٩ من إجمال ٤٢٢ لسنة ٩٤٣هـ، "
    "ويعرّفه بأنه مجمل الدفترين ٣٩٧ و٣ من تحرير ١٥٣٦. ويعيّن ص٩٤–٩٥ لجبل بني عليم. "
    "ويقيد ريحا في ص٧٤ من إجمال ٢٧٩ وص٢٥٠ من إجمال ٢٨٠ (٩٥٩هـ)، "
    "وهما من مجملات قسم خواص السلطان في مفصّل ٤٥٤. "
    "صور القيود مطلوبة لاختبار فئات الإيراد ومقارنة الزيت والمجاميع."
)
CENSUS_WITNESS = (
    "ينشر أوزغور قازجي في ٢٠٢٦ نماذج قيود سبع خانات من دفتر النفوس ٣٧٢٤، "
    "ويحيل إلى ص١٠٧ و١٠٨ من الدفتر. ينسبها إلى جوار محلة شهر كُسْتي في مركز عينتاب. "
    "تعضد الإحالتان تحديد موضع صفحات عينتاب في الأطروحة، بينما يبقى موضع قسم أريحا في الدفتر غير معيّن."
)
BARA_CHRONICLE = (
    "يروي ابن العديم في ص١٤١ من زبدة الحلب استيلاء صنجيل على البارة بعد حصارها، "
    "ويذكر ذي الحجة في سياق خبر سنة ٤٩١هـ، بينما يحمل رأس الصفحة ٤٩٢هـ. "
    "ويتابع الخبر الانتقال إلى معرة النعمان في آخر ذي الحجة. "
    "يؤرخ النص انتقال السيطرة بحسب الرواية، وتبقى نسبة بناء قلعة أبي سفيان وتحديد مرحلتها موضع مقابلة مع المسح."
)
MONASTERY = (
    "يضع جان باسكال فوردران منشأة رهبانية قرب عمران دللوزة، في أمثلة منشآت تبعد نحو ٢٥٠ مترًا "
    "عن قراها، ويذكر أن ديرَي البارة الشمالي والجنوبي صارا داخل الكتلة العمرانية. "
    "يلزم مخطط للموضع لمقابلة مبنى الدير بكنيسة دللوزة التي وصفها بتلر وبمعالم الصورة الجوية."
)
BELL_BARA = (
    "دوّنت غيرترود بيل في ٢٢ آذار ١٩٠٥ زيارتها للبارة ومجليا بمرافقة حوّاش بن الشيخ يونس. "
    "تذكر تصوير إفريز الكنيسة الشمالية، ونقل نقش يوناني وآخر لاتيني في البارة، "
    "ثم تصف حالة فسيفساء قاعة حمّام سرجيلا بعد كشفها. تحتاج مطابقة النقشين بصور اللوحات إلى مقابلتهما بدفترها."
)
ADMIN_1308 = (
    "تسمي سالنامة حلب ١٣٠٨هـ مختار أفندي مديرًا لناحية أريحا ورئيسًا لمجلسها، "
    "وتذكر الحاج محمد آغا والحاج ديبو آغا والحاج إسماعيل آغا وخواجه عبد الخالق أعضاءً. "
    "وتسمّي فؤاد أفندي رئيسًا لمجلس البلدية والحاج محمد أبو هلال أحد أعضائه. "
    "يسرد عدد ١٣١٠هـ أسماءً متقاربة في المجلسين، ومدد الوظائف وتعيين أصحاب الأسماء تحتاج إلى قرارات التولية. "
    "رقم ١١٧ قرية وناحية واحدة مطبوع في ختام قسم قضاء إدلب."
)
TURAN_PHOTO = (
    "يفهرس المعهد الفرنسي للشرق الأدنى الصورة ٢٧٦٣٢ بعنوان Tur’an في جبل الزاوية، بتاريخ ١٩٤٠. "
    "ويحيل وصف الحفظ إلى ص١٠٦ من المجلد الثالث لتشالنكو لتقدير الموضع على مسافة ستة كيلومترات "
    "جنوب شرقي أريحا. يصرّح الوصف بأن الإحداثيات الدقيقة لم تكن معلومة عند الفهرسة. "
    "يُعرض الموضع باسم البطاقة مع الإحالة إلى الصورة ودون إحداثيات."
)
DALLOZA_DAMAGE = (
    "يعدد تقرير معاينة سنة ٢٠٢٣ أضرارًا سابقة للزلزال في دللوزة، منها التنقيب غير المرخّص "
    "وتجريف الأراضي الزراعية. ولم تسجل المعاينة أضرارًا من الزلزال في هذه البطاقة. "
    "يؤرخ التقرير الكنيسة بالقرن الخامس، ويضعها بتلر في فصل كنائس القرن الرابع. "
    "يبقى تاريخ البناء ومطابقة المبنى قيد البحث."
)
REGIONAL_CONDITION = (
    "يصف تقرير المديرية العامة للآثار والمتاحف لعام ٢٠٢٥، المقدّم إلى لجنة التراث العالمي في ٢٠٢٦، "
    "ضررًا في المدافن الهرمية ومجمّعات الكنائس في البارة، وتعديات البناء في الحديقة، وانهيارات وتضرر "
    "طبقات أثرية في سرجيلا. وتطلب الفقرة السادسة من قرار اللجنة 48 COM 7A.16 متابعة تقييم البناء "
    "المخالف في البارة. تحتاج حالة كل مبنى ونتائج التدخل إلى تقرير موضعي مؤرخ."
)
PERIOD_1308 = "١٣٠٨هـ / ١٨٩٠–١٨٩١م"
SUMMARY_PERIOD = "٩٤٣ و٩٥٩هـ / ١٥٣٦ و١٥٥٢م"
NFS_PERIOD = "١٢٦٥هـ / ١٨٤٩م"
BELL_DATE = "٢٢ آذار ١٩٠٥م"
BARA_DATE = "ذو الحجة في سياق خبر ٤٩١هـ / ١٠٩٨م"
TKGM_FOLIOS = "ص٤٨٢–٤٨٤ لقيد ريحا في الفهرس المنشور؛ ٢١٠ب لجبل السماق و٢٢٥ب لجبل بني عليم في فهرس الحافظ"
ABBREVIATED_LOCATORS = "TD 422 ص٨٩ و٩٤–٩٥؛ TD 279 ص٧٤؛ TD 280 ص٢٥٠"

SOURCES = [
    ("S262", "فهرس الطابو، النسخة الموازية لتحرير حلب ٩٤٣هـ", KKA3, KKA3, "catalog",
     "قيود قديمة، أنقرة ٢٠١٢، العارض ص٥٨، قيد ٧٥، الرقم القديم 568/3.",
     "قوبل رقم الدفتر ومواضع النواحي في الجدول المنشور. أوراق الدفتر الأصلية مطلوبة.",
     "C260 C261", "G02 G03 G08 G15", "L01 L15 L16", "T201 T202"),
    ("S263", "أوزغور قازجي، نقل نماذج من صفحات عينتاب في دفتر ٣٧٢٤", KAZCI, KAZCI, "study",
     "مجلة دراسات عينتاب، ٩(١)، ٢٠٢٦، ص٢٤٧–٢٤٩، حاشيتا ٣٨–٣٩؛ الملف ص٨–١٠.",
     "تعيّن الإحالتان ص١٠٧ و١٠٨ من الدفتر وتحصران هذه العينة في عينتاب.",
     "C262", "G04 G06", "L01 L02", "T19"),
    ("S264", "ابن العديم، زبدة الحلب، خبر صنجيل في البارة", IBN_ADIM, BARA_PAGE, "reference",
     "ج٢، تحقيق سامي الدهان، ص١٤١، المرقّمة أيضًا ٥٠٥ أسفل الصفحة؛ الملف ص١٥٧.",
     "قوبلت صورة الموضع وسياق السنة وعنوان رأس الصفحة.",
     "C263", "G10 G15", "L09", "T203"),
    ("S265", "جان باسكال فوردران، الأديرة قرب دللوزة وداخل البارة", FOURDRIN_CONVENTS,
     FOURDRIN_CONVENTS, "study", "Topoi، ملحق ١٢، ٢٠١٣، ص٢٤٧–٢٤٨، توزيع الأديرة بالنسبة للقرى.",
     "قُرئ وصف قرب المنشأة الرهبانية من العمران، واسم ديرَي البارة الشمالي والجنوبي.",
     "C264", "G15", "L09 L39 L40", "T204"),
    ("S266", "يوميات غيرترود بيل عن البارة ومجليا وسرجيلا", BELL, BELL, "reference",
     "جامعة نيوكاسل، GB/2/9/3/22، قيد ٢٢ آذار ١٩٠٥.",
     "قُرئ تفريغ قيد الزيارة لدى الحافظ؛ يصف التصوير والنقوش وحالة الفسيفساء.",
     "C265", "G15", "L09 L32", "T205"),
    ("S267", "سالنامة حلب ١٣٠٨هـ، مدير أريحا ومجلسا الناحية والبلدية", SAL1308, SAL1308_PAGE, "salname",
     "إسام D02458، العدد ١٩؛ ص١٣٨–١٤٠ المطبوعة، الملف ص١٥٠–١٥٢. سطور أريحا في ص١٤٠.",
     "قُرئت صورة قيد مختار أفندي والأعضاء وقيد رئاسة البلدية في ص١٤٠.",
     "C266", "G04 G06 G15", "L01 L02", "T206"),
    ("S268", "المعهد الفرنسي للشرق الأدنى، صورة Tur’an في جبل الزاوية", TURAN, TURAN_FILE, "reference",
     "فهرس HAL، hal-03206650، معرّف الصورة ifpo_27632، سنة ١٩٤٠.",
     "قوبل الاسم والسنة ومعرّف الصورة مع الحافظ. الموضع التقريبي وفق وصف الفهرسة.",
     "C267", "G15", "L41", "T207"),
    ("S269", "حماية التراث، بطاقة دللوزة في تقييم زلزال ٢٠٢٣", EARTHQUAKE, EARTHQUAKE, "reference",
     "Heritage for Peace وANSCH، تقرير القرى القديمة، ص١٠، المدخل ٦.",
     "قوبل الجدول الوصفي للأضرار السابقة وتقويم أثر الزلزال في موضع دللوزة.",
     "C268", "G15", "L39 L40", "T208"),
    ("S270", "المديرية العامة للآثار والمتاحف، حالة البارة وسرجيلا في تقرير ٢٠٢٦", DGAM, DGAM, "reference",
     "تقرير الدولة الطرف عن أعمال ٢٠٢٥، موعد الإيداع ١ شباط ٢٠٢٦، ص١٧–٢٠، البارة وسرجيلا.",
     "قوبلت مقاطع الضرر العمراني والأثري في الموقعين مع نطاق قرار لجنة التراث العالمي.",
     "C269", "G10 G15", "L09 L32", "T209"),
]


def add_parallel_registers_and_heritage(data, date):
    for key, title, url, direct, kind, locator, check, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=check,
            accessCode="partial" if kind == "catalog" else "read", statusDate=date,
            checkScope=check, workKey="S124" if key == "S264" else key, sharedAccess=None,
            relatedClaims=claims.split(), relatedGaps=gaps.split(), relatedPlaces=places.split(),
            relatedEvents=events.split(),
        ))
    data["claims"].extend([
        ("C260", "التحريرات وفهرسة السجلات", "٩٤٣هـ / ١٥٣٦م", "رقم النسخة الموازية لتحرير حلب ٣٩٧",
         COPY_397, "verified", "S262 S08 S04"),
        ("C261", "الإجمال والجباية", SUMMARY_PERIOD, "مواضع ريحا في الإجمالات ٤٢٢ و٢٧٩ و٢٨٠",
         SUMMARY_REGISTERS, "verified", "S04 S262"),
        ("C262", "دفاتر النفوس", NFS_PERIOD, "صفحتا عينتاب ١٠٧ و١٠٨ في دفتر النفوس ٣٧٢٤",
         CENSUS_WITNESS, "indirect", "S263 S37"),
        ("C263", "تاريخ البارة", BARA_DATE, "خبر استيلاء صنجيل على البارة عند ابن العديم",
         BARA_CHRONICLE, "verified", "S264 S256 S167"),
        ("C264", "الآثار والعمارة", "العصر المسيحي المبكر في تصنيف فوردران", "أديرة دللوزة والبارة بالنسبة للعمران",
         MONASTERY, "verified", "S265 S255 S248"),
        ("C265", "يوميات الرحلات", BELL_DATE, "زيارة غيرترود بيل للبارة ومجليا وسرجيلا",
         BELL_BARA, "verified", "S266 S216"),
        ("C266", "الإدارة العثمانية", PERIOD_1308, "مجلسا ناحية أريحا وبلديتها في سالنامة ١٣٠٨هـ",
         ADMIN_1308, "verified", "S267 S251"),
        ("C267", "الصور التاريخية", "١٩٤٠م، تاريخ الصورة في الفهرس", "صورة Tur’an في جبل الزاوية",
         TURAN_PHOTO, "verified", "S268"),
        ("C268", "حالة المعالم", "٢٠٢٣م، سنة التقييم", "ما سجله تقييم الزلزال عن دللوزة",
         DALLOZA_DAMAGE, "verified", "S269 S255"),
        ("C269", "صون المواقع الأثرية", "تقرير ٢٠٢٦ عن حالة ٢٠٢٥", "تقييم حالة البارة وسرجيلا في تقرير الدولة الطرف",
         REGIONAL_CONDITION, "verified", "S270 S77"),
    ])
    add_register_locators(data)
    add_site_witnesses(data)
    add_period_articles(data)
    apply_gap_reviews(data, Path("parallel-registers-and-heritage-reviews.json"))
    linked_claims = {"G02": "C260", "G03": "C260 C261", "G04": "C262 C266", "G06": "C262 C266",
                     "G08": "C261", "G10": "C263 C269", "G15": "C260 C263 C264 C265 C266 C267 C268 C269"}
    for gap in data["gaps"]:
        if gap["id"] in linked_claims:
            gap["claims"] += " " + linked_claims[gap["id"]]


def add_register_locators(data):
    sources = {item["id"]: item for item in data["sources"]}
    sources["S04"]["relatedClaims"] += ["C260", "C261"]
    sources["S04"]["relatedEvents"] += ["T201", "T202"]
    archives = {item["id"]: item for item in data["archives"]}
    archives["tk-kka3"].update(
        number=f"TK KKA 3 / {KKA3_CODE}", page=TKGM_FOLIOS, description=COPY_397,
        refs="S262 S08 S04",
    )
    archives["td280"]["description"] = "مجمل قسم خواص السلطان من دفتر ٤٥٤؛ ريحا ص٢٥٠ في الفهرس. صورة القيد مطلوبة."
    archives["nfs3724"]["refs"] += " S263"
    archives["nfs3724"]["description"] += " " + CENSUS_WITNESS
    for key, number, year, hijri, locator in [
        ("td422", "TD 422", "١٥٣٦", "٩٤٣", "ريحا ص٨٩؛ جبل بني عليم ص٩٤–٩٥"),
        ("td279", "TD 279", "١٥٥٢", "٩٥٩", "ريحا ص٧٤؛ جبل بني عليم ص٧٧–٧٩"),
    ]:
        data["archives"].append(dict(id=key, year=year, hijri=hijri, number=number, page=locator,
                                     description=SUMMARY_REGISTERS, level="missing", refs="S04 S262",
                                     gap="G08", originalReviewed=False))
    records = {item["id"]: item for item in data["lateRecords"]}
    records["R02"]["refs"] += " S263"
    records["R02"]["detail"] += " " + CENSUS_WITNESS
    record = dict(id="R42", period=PERIOD_1308, kind="salname",
                  title="إدارة ناحية أريحا وبلديتها في سالنامة ١٣٠٨هـ",
                  locator="ص١٤٠ المطبوعة، الملف ص١٥٢؛ ختام قسم إدلب",
                  detail=ADMIN_1308, limit="يقيد أسماء وأدوارًا في سنة النشرة. التولية والهوية تحتاجان وثائق موازية.",
                  url=SAL1308_PAGE, refs="S267", state="facsimile")
    data["lateRecords"].append(record)
    for key, name, latin, role in [
        ("P68", "مختار أفندي", "Muhtar Efendi", "مدير الناحية ورئيس مجلسها"),
        ("P69", "الحاج محمد آغا", "Hacı Mehmed Ağa", "عضو مجلس الناحية"),
        ("P70", "الحاج ديبو آغا", "Hacı Dibo Ağa", "عضو مجلس الناحية"),
        ("P71", "الحاج إسماعيل آغا", "Hacı İsmail Ağa", "عضو مجلس الناحية"),
        ("P72", "خواجه عبد الخالق", "Hoca Abdülhâlik", "عضو مجلس الناحية"),
        ("P73", "فؤاد أفندي", "Fuad Efendi", "رئيس مجلس البلدية"),
        ("P74", "الحاج محمد أبو هلال", "Hacı Mehmed Ebû Hilâl", "عضو مجلس البلدية"),
    ]:
        data["latePeople"].append(dict(
            id=key, record=record["id"], name=name, latin=latin, role=role, scope="ناحية أريحا",
            note="موضع ذكر في النشرة. لا يثبت تطابق الاسم مع اسم مماثل في نشرة أخرى.",
            period=record["period"], locator=record["locator"], refs=record["refs"],
            kind=record["kind"], state=record["state"],
        ))
    event = next(item for item in data["timeline"] if item["id"] == "T19")
    event["refs"] += " S263"
    event["claims"] += " C262"
    event["description"] += " " + CENSUS_WITNESS


def add_site_witnesses(data):
    data["evidenceCategories"]["historical-photo"] = "صورة تاريخية أرضية"
    data["evidenceStates"]["catalog-only"] = "فهرس منشور"
    data["places"].append(dict(
        id="L41", name="موضع Tur’an في جبل الزاوية", lat=None, lon=None, kind="context",
        coordSource="", coordURL="", period="١٩٤٠م، تاريخ الصورة في الفهرس",
        description=TURAN_PHOTO, refs="S268", claims="C267", gaps="G15",
        aliases="Tur'an Tur’an Turan توران طوران 27632", state="inferred",
        coordState="موضع تقريبي في فهرس الصورة؛ إحداثيات المبنى قيد التحقق",
    ))
    places = {item["id"]: item for item in data["places"]}
    for key, refs, claims in [
        ("L09", "S264 S265 S266 S270", "C263 C264 C265 C269"),
        ("L32", "S266 S270", "C265 C269"),
        ("L40", "S265 S269", "C264 C268"),
        ("L01", "S262 S267", "C260 C261 C266"),
    ]:
        places[key]["refs"] += " " + refs
        places[key]["claims"] += " " + claims
    for key, era, period, years, title, detail, refs, claims, places, gaps, archive, level, date_kind in [
        ("T201", "early", "٩٤٣هـ / ١٥٣٦م", (1536, 1536), "النسخة الموازية لتحرير حلب ومسار مقابلة الأسماء",
         COPY_397, "S262 S08 S04", "C260", "L01 L15 L16", "G02 G03 G15", "tk-kka3", "verified", "تاريخ الدفتر في الفهرس"),
        ("T202", "early", SUMMARY_PERIOD, (1536, 1552), "ريحا في إجمالات ٤٢٢ و٢٧٩ و٢٨٠",
         SUMMARY_REGISTERS, "S04 S262", "C261", "L01 L15 L16", "G03 G08", "td422", "verified", "سنوات الدفاتر في الفهرس"),
        ("T203", "medieval", BARA_DATE, (1098, 1098), "استيلاء صنجيل على البارة في رواية ابن العديم",
         BARA_CHRONICLE, "S264 S256 S167", "C263", "L09", "G10 G15", "", "verified", "سياق الرواية"),
        ("T204", "ancient", "العصر المسيحي المبكر في تصنيف فوردران", None, "علاقة أديرة دللوزة والبارة بالعمران",
         MONASTERY, "S265 S255 S248", "C264", "L09 L39 L40", "G15", "", "verified", "تصنيف أثري"),
        ("T205", "late", BELL_DATE, (1905, 1905), "توثيق البارة ومجليا وسرجيلا في يوميات بيل",
         BELL_BARA, "S266 S216", "C265", "L09 L32", "G15", "", "verified", "تاريخ الزيارة"),
        ("T206", "late", PERIOD_1308, (1890, 1891), "مجلسا أريحا في سالنامة حلب ١٣٠٨هـ",
         ADMIN_1308, "S267 S251", "C266", "L01 L02", "G04 G06 G15", "", "verified", "سنة النشرة"),
        ("T207", "modern", "١٩٤٠م", (1940, 1940), "لقطة Tur’an المحفوظة في فهرس المعهد الفرنسي",
         TURAN_PHOTO, "S268", "C267", "L41", "G15", "", "verified", "تاريخ الصورة في الفهرس"),
        ("T208", "modern", "٢٠٢٣م", (2023, 2023), "رصد حالة دللوزة بعد الزلزال",
         DALLOZA_DAMAGE, "S269 S255", "C268", "L39 L40", "G15", "", "verified", "سنة التقييم"),
        ("T209", "modern", "٢٠٢٥م، سنة الرصد؛ ٢٠٢٦م، سنة التقرير", (2025, 2026), "البارة وسرجيلا في تقرير صون المواقع",
         REGIONAL_CONDITION, "S270 S77", "C269", "L09 L32", "G10 G15", "", "verified", "مدة التقرير وإيداعه"),
    ]:
        data["timeline"].append(dict(
            id=key, era=era, period=period, title=title, description=detail, refs=refs, claims=claims,
            places=places, gaps=gaps, archive=archive, level=level, topic=title,
            dateKind=date_kind, gregorianRange=years,
        ))
    sort_timeline(data)
    data["evidence"].extend([
        dict(id="D42", category="printed-book", period="٩٤٣هـ / ١٥٣٦م", title="قيد مفصّل حلب الموازي في فهرس الطابو",
             detail=COPY_397, refs="S262 S04", locator="فهرس قيود قديمة، العارض ص٥٨، قيد ٧٥",
             url=KKA3, state="catalog-only", limit="تثبت البطاقة المواضع والفهرسة؛ الأصل مطلوب.",
             rights="رابط إلى الفهرس لدى المديرية العامة للطابو والمساحة."),
        dict(id="D43", category="printed-book", period=BARA_DATE, title="صفحة خبر البارة في زبدة الحلب",
             detail=BARA_CHRONICLE, refs="S264 S256", locator="ص١٤١ المطبوعة؛ الملف ص١٥٧",
             url=BARA_PAGE, state="linked-scan", limit="وردت السنة في سياق الخبر ويختلف عنها رأس الصفحة.",
             rights="رابط إلى صورة الطبعة لدى مكتبات جامعة نيويورك."),
        dict(id="D44", category="salname", period=PERIOD_1308, title="صورة قيد إدارة أريحا في سالنامة ١٣٠٨هـ",
             detail=ADMIN_1308, refs="S267", locator="ص١٤٠ المطبوعة، الملف ص١٥٢",
             url=SAL1308_PAGE, state="linked-scan", limit="سنة النشرة تحدد موضع ذكر الأسماء.",
             rights="رابط إلى النسخة الرقمية لدى مكتبة إسام."),
        dict(id="D45", category="historical-photo", period="١٩٤٠م", title="صورة Tur’an في جبل الزاوية",
             detail=TURAN_PHOTO, refs="S268", locator="المعهد الفرنسي للشرق الأدنى؛ ifpo_27632؛ hal-03206650",
             url=TURAN, state="linked-scan", limit="موضع تقريبي حسب وصف الفهرس.",
             rights="رابط إلى البطاقة والصورة مع حقوق إعادة الاستخدام لدى الحافظ."),
        dict(id="D46", category="condition-report", period="٢٠٢٥–٢٠٢٦م", title="صفحات البارة وسرجيلا في تقرير الدولة الطرف",
             detail=REGIONAL_CONDITION, refs="S270 S77", locator="تقرير المديرية للتراث العالمي، ص١٧–٢٠",
             url=DGAM, state="text-only", limit="وصف مؤسسي لحالة المواقع، ونتائج التدخل بحاجة إلى تقرير موضعي.",
             rights="رابط إلى تقرير الدولة الطرف عند مركز التراث العالمي."),
    ])


def add_period_articles(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    admin = comparisons["W47"]
    admin["finding"] += " " + ADMIN_1308
    admin["links"].append(("late-ottoman.html#R42", "قيد مجلسَي أريحا في سالنامة ١٣٠٨هـ"))
    admin["sides"].insert(1, (
        "S267", "ص١٤٠ المطبوعة", "صورة السالنامة",
        "مختار أفندي للناحية وفؤاد أفندي للبلدية.", "تاريخ التولية غير مذكور في القيد.",
    ))
    data["comparisons"].append(dict(
        id="W49", title="قيد ريحا بين المفصّلات والإجمالات",
        question="أين تُطلب النسخة الموازية وصفحات الإجمالات لمراجعة الأسماء والإيراد؟",
        finding=COPY_397 + " " + SUMMARY_REGISTERS,
        links=[("archive-access.html#A28", "الرقم الجاري للنسخة الموازية"),
               ("archive-access.html#A29", "صفحات الإجمالات")],
        sides=[
            ("S03", "ص٥٣٥–٥٣٧، الملف ص١٥١–١٥٠", "صورة مفصّل",
             "تظهر المحلتان وبنود الجباية.", "يلزم شاهد نصي موازٍ للقراءات الملتبسة."),
            ("S262", "العمود ٧٥ من فهرس الحافظ", "رمز حفظ ومواضع نواحٍ",
             "نسخة TK KKA 3، جبل السماق ٢١٠ب وجبل بني عليم ٢٢٥ب.", "صور القيود غير متاحة في الفهرس."),
            ("S04", "ص٦٢–٦٣ من مقدمة نشر تحرير ٣٩٧", "فهرس إجمالات",
             "ريحا ص٨٩ في ٤٢٢، وص٧٤ في ٢٧٩، وص٢٥٠ في ٢٨٠.", "لا يطبع الفهرس بنود القيود المذكورة."),
        ],
    ))
    articles = {item["id"]: item for item in data["articles"]}
    for key, detail, refs, href, label in [
        ("ancient", MONASTERY, "S265 S255 S248", "timeline.html#T204", "الأديرة وعمران دللوزة والبارة"),
        ("medieval", BARA_CHRONICLE, "S264 S256 S167", "evidence.html#D43", "خبر البارة في زبدة الحلب"),
        ("ottoman", COPY_397 + " " + SUMMARY_REGISTERS, "S262 S04 S08", "witnesses.html#W49", "مواضع دفاتر المقابلة"),
        ("ottoman", CENSUS_WITNESS, "S263 S37", "late-ottoman.html#R02", "صفحات عينتاب في دفتر النفوس"),
        ("ottoman", ADMIN_1308, "S267 S251", "late-ottoman.html#R42", "مجلسا أريحا في سالنامة ١٣٠٨هـ"),
        ("modern", BELL_BARA, "S266 S216", "timeline.html#T205", "دفتر زيارة البارة وسرجيلا سنة ١٩٠٥"),
        ("modern", TURAN_PHOTO, "S268", "evidence.html#D45", "صورة Tur’an المؤرخة سنة ١٩٤٠"),
        ("contemporary", DALLOZA_DAMAGE, "S269 S255", "timeline.html#T208", "تقييم حالة دللوزة سنة ٢٠٢٣"),
        ("contemporary", REGIONAL_CONDITION, "S270 S77", "evidence.html#D46", "حالة البارة وسرجيلا في التقرير"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
