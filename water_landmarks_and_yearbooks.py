"""Collate new location, place-name, fiscal and administrative witnesses."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from dating_research import TD397_TEXT
from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from urban_heritage import CITY, MOSQUE, RIFAI
from yearbook_series_and_survey_records import REVIEW_DATE


PHI_445 = "https://epigraphy.packhum.org/text/286324?hs=39-43"
SAHIN = "https://dergipark.org.tr/tr/download/article-file/1715368#page=9"
YAQUT_EDITION = "https://www.digitale-sammlungen.de/en/details/bsb10249440"
YAQUT_IMAGE = ("https://api.digitale-sammlungen.de/iiif/image/v2/"
               "bsb10249440_00092/full/!1400,1800/0/default.jpg")
YAQUT_PREVIOUS = YAQUT_IMAGE.replace("_00092/", "_00093/")
ANTAKYA_TEXT = TD397_TEXT + "#page=264"
SAL1302 = SAL_BASE + "130200000014"
SAL1305 = SAL_BASE + "130500000016"
SAL1302_IDLIB = SAL1302 + "#page=146"
SAL1305_IDLIB = SAL1305 + "#page=155"
SAL1305_ARIHA = SAL1305 + "#page=156"
LOCAL_WATER = ("https://almsbah.0wn0.com/t2176-"
               "%D9%85%D8%AF%D9%8A%D9%86%D8%A9-%D8%A3%D8%B1%D9%8A%D8%AD%D8%A7-"
               "%D8%A7%D9%84%D8%B3%D9%88%D8%B1%D9%8A%D8%A9")
GHAZZI_GUESTHOUSE = "https://lib.rafed.net/view.php?b_id=3012&page=393&type=c_fbook"
CALLIGRAPHY = ("https://hpi.tda-sy.org/ar/content/715/719/educational-workshops-reports/"
               "arabic-calligraphy-workshop-report-february-2019")
CALLIGRAPHY_REPORT = "https://hpi.tda-sy.org/uploads/posts/pdf/yyfhcFyZ9LkDg1NJ5mWP4nyd1pCrZ5VsOvwHydL2.pdf#page=1"

KORYKOS = (
    "يحفظ نقش كوريكوس ٤٤٥ صيغة مختصرة Καπερλατ(ίνου)، وفي النقش ٥٦٣ صيغة أطول. "
    "ويجمع حمدي شاهين أربعة شواهد، منها ٥٠٧ الذي ترد فيه كلمة κώμης أي «قرية». "
    "يناقش احتمال تعيينها في سورية، ويترك الموضع محلّ بحث. تعضد صيغة القرية المقارنة مع كفرلاتا في جبل ريحا."
)
YAQUT = (
    "تقع مادة «ريحاء» في طبعة فستنفلد المصوّرة بين ص٨٨٤ وص٨٨٥. يبدأ المدخل بريحاء الغور. "
    "ويبدأ وصف البلدة السورية بعبارة «وأما ريحاء بغير ألف فهي بليدة من نواحي حلب». "
    "هكذا رُسم الاسم في الطبعة. ويذكر النص البساتين والأشجار والأنهار وطرف جبل لبنان. "
    "ويصرّح مختصر مراصد الاطلاع بأن الألف المقصودة في أول الكلمة."
)
FISCAL = (
    "يثبت التفريغ المنشور لدفتر ٣٩٧ حاصل باشخانة أنطاكية بـ٨٠٠ آقجة في ص٣٢٠، "
    "وحاصل القبّان بـ٥٠٠ آقجة في ص٣٢١. ويسجّل البند الثاني السمن والعسل والدبس والتين والكرم وسائر الحبوب. "
    "ورد الكرم بلفظ rez في التفريغ، ويغيب من صف الجدول المختصر المنشور لاحقًا. "
    "البندان من الخاص السلطاني في قيد أنطاكية، وترد عرصة ريحا في بند قبّانها."
)
DIRECTOR_1302 = (
    "تسمي سالنامة حلب لسنة ١٣٠٢هـ نجيب أفندي مديرًا لأريحا، وتورد «رابعة» بجانب اسمه في ذيل قيد قضاء إدلب. "
    "وتسمّي في صدر الجدول محمد شفيق أفندي نائبًا وطاهر أفندي مفتيًا للقضاء. تؤرخ الصفحة لورود الأسماء في النشرة."
)
MUFTI_1305 = (
    "تسمّي سالنامة حلب ١٣٠٥هـ محمد طاهر أفندي مفتيًا ومحمد صالح أفندي نائبًا لقضاء إدلب. "
    "وفي الصفحة التالية يستمر قيد القضاء وتظهر خانة مدير أريحا. "
    "يدعم قيد الإفتاء مقارنة الصيغة الأطول للاسم بعد ورود «طاهر أفندي» في ١٣٠٢ و١٣٠٣هـ."
)
URBAN = (
    "يضع جمال كبريت خان المنزل قرب الجامع الكبير، ويضع الرفاعي خان الشعارين شمال خان البازار. "
    "ويضع وصف محلي منشور في منتدى قسطل السوق في الجهة الغربية للسوق القديم وقسطل البازار في ساحته القديمة. "
    "تتيح هذه المواضع النسبية متابعة البحث، وتتطلب حدود المنشآت وإحداثياتها شاهدًا ميدانيًا أو مخططًا مؤرخًا."
)
GUESTHOUSE = (
    "يذكر كامل الغزي أن آل عبد الكريم في ريحا كانوا يُعرفون بآل المعتوقي، ويصف لهم منزلًا موقوفًا للضيوف والمسافرين. "
    "ويسمّي فؤاد أفندي في سياق وصف الأسرة. يمكن البحث عن حجة الوقف باسمَي الأسرة. "
    "مطابقة المنزل الموقوف بخان المنزل تحتاج إلى نص يعيّن عنوان العقار."
)
WORKSHOP = (
    "وثّق مركز حماية التراث الثقافي السوري ورشة تعليم الخط العربي في البارة من ١٤ إلى ١٧ شباط ٢٠١٩. "
    "ويذكر التقرير رعاية معهد الآثار الرقمية. تأتي في الشهر نفسه بعد ورشة الموزاييك التي وثقها المركز."
)


def add_water_landmarks_and_yearbooks(data):
    add_landmarks(data)
    add_cited_entries(data, REVIEW_DATE, [
        ("S384", "C370", "T310", "ancient", "النقوش وأسماء المواضع", "نقش مسيحي، بلا سنة في الفهرس", None,
         "شاهد ثانٍ لاسم كفرلاتا في نقوش كوريكوس", KORYKOS, PHI_445, PHI_445, "reference",
         "PHI Greek Inscriptions، MAMA III 445، السطر ٤، PH286324",
         "S384", "S379 S380 S385", "L03", "G15", "", "تصنيف النقش في الفهرس", "inferred",
         "قُرئ اختصار الاسم في النص اليوناني. تعيين القرية قراءة مقارنة."),
        ("S386", "C371", "T311", "medieval", "كتب البلدان", "القرن ٧هـ، زمن المصنف", (1200, 1229),
         "صيغة ريحاء الحلبية في طبعة معجم البلدان سنة ١٨٦٧", YAQUT, YAQUT_EDITION, YAQUT_IMAGE, "book",
         "ياقوت، معجم البلدان، طبعة فستنفلد، لايبزيغ ١٨٦٧، ج٢، ص٨٨٤–٨٨٥؛ مكتبة بافاريا bsb10249440",
         "S386", "S43 S358", "L01", "G10 G15", "", "زمن المصنف",
         "verified", "قوبلت صورة آخر ص٨٨٤ وأول ص٨٨٥ في طبعة لايبزيغ."),
        ("S387", "C372", "T312", "early", "التحرير والإيرادات", "١٥٣٦م، سنة التحرير", (1536, 1536),
         "نص بندَي باشخانة وقبّان أنطاكية في تفريغ تحرير ٣٩٧", FISCAL, TD397_TEXT, ANTAKYA_TEXT, "edition",
         "الأرشيف العثماني، تفريغ تحرير ٣٩٧، ج١، ص٢٥٦ المطبوعة، الملف ص٢٦٤؛ الأصل ص٣٢٠–٣٢١",
         "S04", "S03 S381", "L01", "G08", "td397", "سنة التحرير", "verified",
         "قُرئ التفريغ الرسمي، وقوبلت عباراته بالأرقام في الجدول المنشور."),
        ("S388", "C373", "T313", "late", "إدارة الناحية والقضاء", "١٣٠٢هـ / ١٨٨٤–١٨٨٥م", (1884, 1885),
         "نجيب أفندي مدير أريحا في سالنامة حلب ١٣٠٢هـ", DIRECTOR_1302, SAL1302, SAL1302_IDLIB, "salname",
         "إسام D02458، العدد ١٤، ص١٤٦ المطبوعة والرقمية؛ الغلاف ص١ من الملف",
         "S388", "S383 S316", "L01 L02", "G05 G06", "", "سنة النشرة",
         "verified", "قوبلت صورة صفحة العنوان وصدر قيد قضاء إدلب وآخره."),
        ("S389", "C374", "T314", "late", "الإفتاء والقضاء", "١٣٠٥هـ / ١٨٨٧–١٨٨٨م", (1887, 1888),
         "محمد طاهر أفندي في إفتاء إدلب بسالنامة ١٣٠٥هـ", MUFTI_1305, SAL1305, SAL1305_IDLIB, "salname",
         "إسام D02458، العدد ١٦، ص١٤٧–١٤٨ المطبوعة، الملف ص١٥٥–١٥٦",
         "S389", "S316 S306", "L01 L02", "G05 G06", "", "سنة النشرة",
         "verified", "قوبلت صورتا صفحتَي قضاء إدلب في الملف."),
        ("S390", "C375", "T315", "modern", "جغرافيا المعالم العمرانية", "أوصاف حديثة لمعالم البلدة القديمة", None,
         "مواضع نسبية لخانين وقسطلين في أريحا", URBAN, LOCAL_WATER, LOCAL_WATER, "reference",
         "موضوع «مدينة أريحا السورية»، منتدى المصباح، فقرة القساطل المائية",
         "S390", "S21 S143 S150 S377", "L01 L21 L46 L47 L48 L49", "G10 G15", "", "أوصاف موضعية بلا تاريخ إنشاء",
         "indirect", "قُرئ وصف القسطلين في نص محلي منقول. تحتاج نسبته ومواضعه إلى مصدر مستقل."),
        ("S391", "C376", "T316", "modern", "الأسر والأوقاف", "مطلع القرن ٢٠م، وصف الغزي", None,
         "منزل الضيوف الموقوف لآل عبد الكريم في وصف الغزي", GUESTHOUSE, GHAZZI_GUESTHOUSE, GHAZZI_GUESTHOUSE, "book",
         "كامل الغزي، نهر الذهب في تاريخ حلب، ج١، وصف الأسر في ريحا، النص قبل رقم ص٤٠٩ وبعده",
         "S20", "S143 S150", "L01 L21", "G04 G10", "", "زمن وصف المؤلف",
         "verified", "قوبل خبر المنزل في الفقرة التي تسمّي آل عبد الكريم وآل المعتوقي."),
        ("S392", "C377", "T317", "modern", "التعليم وصون التراث", "١٤–١٧ شباط ٢٠١٩م", (2019, 2019),
         "ورشة تعليم الخط العربي في البارة", WORKSHOP, CALLIGRAPHY, CALLIGRAPHY_REPORT, "reference",
         "مبادرة حماية التراث، تقرير ورشة تعليم الخط العربي، ص١",
         "S392", "S382", "L09", "G15", "", "موعد الورشة في تقرير الجهة المنفذة"),
    ])
    idx = next(i for i, source in enumerate(data["sources"]) if source["id"] == "S386")
    data["sources"].insert(idx, dict(
        id="S385", title="حمدي شاهين، شواهد قرية Kaperlatinos في نقوش كوريكوس",
        url=SAHIN, direct=SAHIN, type="study", kind="دراسة نقوش",
        detail="Colloquium Anatolicum VIII، ٢٠٠٩، ص٢٦٤–٢٦٥، الحاشية ٣٥",
        access="نسخة منشورة في DergiPark", available="قُرئت الحاشية ومناقشة تعيين الموضع.",
        checkScope="ترد مقابلات Kry 124 و319 و574 و29 مع MAMA III 507 و642 و445 و563.",
        accessCode="read", statusDate=REVIEW_DATE, workKey="S385", sharedAccess=None,
        relatedClaims=["C370"], relatedPlaces=["L03"], relatedGaps=["G15"], relatedEvents=["T310"],
    ))
    add_comparisons(data)
    add_administration(data)
    data["evidence"].append(dict(
        id="D100", category="printed-book", title="مادة ريحاء في طبعة لايبزيغ المصوّرة",
        period="١٨٦٧م، سنة الطبعة", detail=YAQUT, refs="S386 S43 S358",
        locator="مكتبة بافاريا bsb10249440، ج٢ ص٨٨٤–٨٨٥، الصورتان ٩٣ و٩٢",
        url=YAQUT_IMAGE, state="linked-scan", limit="رسم الاسم من الطبعة. يظل تعيين الجبل الوارد في النص بحاجة إلى مقابلة.",
        rights="رابط لصورة طبعة ١٨٦٧ لدى مكتبة بافاريا.",
    ))
    add_article_entries(data, [
        ("ancient", KORYKOS, "S384 S385", "witnesses.html#W66", "أربعة شواهد لاسم القرية في كوريكوس"),
        ("medieval", YAQUT, "S386", "witnesses.html#W61", "ريحا في صور طبعة لايبزيغ"),
        ("ottoman", FISCAL, "S387", "witnesses.html#W62", "نص باشخانة وقبّان أنطاكية في التفريغ"),
        ("ottoman", DIRECTOR_1302 + " " + MUFTI_1305, "S388 S389", "witnesses.html#W68", "أسماء الإدارة والإفتاء في ١٣٠٢ و١٣٠٥هـ"),
        ("modern", URBAN + " " + GUESTHOUSE, "S390 S391", "witnesses.html#W67", "مواضع الخانات والقساطل في الأوصاف"),
        ("contemporary", WORKSHOP, "S392", "timeline.html#T317", "ورشة الخط العربي في البارة"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("water-landmarks-and-yearbooks-reviews.json"))


def add_landmarks(data):
    for key, name, description, refs in [
        ("L46", "خان المنزل", "يضعه جمال كبريت في محيط الجامع الكبير، ويذكره محمد بشار الرفاعي ضمن خانات أريحا.",
         "S143 S150"),
        ("L47", "خان الشعارين", "يصفه محمد بشار الرفاعي بأنه شمال خان البازار. يحتاج الموضع إلى شاهد مستقل.",
         "S150 S377"),
        ("L48", "قسطل السوق", "يسميه خالد نجوم. ويضعه وصف محلي منقول على الجهة الغربية للسوق القديم.",
         "S21 S142"),
        ("L49", "قسطل البازار", "يضعه وصف محلي منقول في ساحة البازار القديمة. يحتاج الموضع إلى شاهد مستقل.",
         "S21"),
    ]:
        data["places"].append(dict(
            id=key, name=name, lat=None, lon=None, kind="unknown", state="indirect",
            coordSource="", coordURL="", coordState="موضع نسبي في الأوصاف المنشورة",
            period="البلدة القديمة، تاريخ الإنشاء قيد البحث", description=description,
            refs=refs, claims="", gaps="G10 G15", aliases="معالم أريحا القديمة",
        ))


def add_comparisons(data):
    comparisons = {entry["id"]: entry for entry in data["comparisons"]}
    for key, finding, sides, direct in [
        ("W61", YAQUT, [
            ("S386", "طبعة فستنفلد، ج٢ ص٨٨٤–٨٨٥", "صورة الطبعة", "تورد «ريحاء بغير ألف» في وصف البلدة الحلبية.",
             "تسبقها مادة بلدة الغور في المدخل نفسه."),
        ], {"S386": YAQUT_IMAGE}),
        ("W62", FISCAL, [
            ("S387", "التفريغ ج١ ص٢٥٦، الأصل ص٣٢٠–٣٢١", "تفريغ رسمي",
             "باشخانة ٨٠٠ آقجة، وقبّان ٥٠٠ آقجة، ويذكر البند الكرم مع الأصناف.",
             "يخص المبلغان أنطاكية في تحرير ١٥٣٦."),
        ], {"S387": ANTAKYA_TEXT}),
        ("W66", KORYKOS, [
            ("S384", "MAMA III 445، السطر ٤", "تفريغ يوناني", "Καπερλατ(ίνου).", "الاسم مختصر في النص المنشور."),
            ("S385", "شاهين، ص٢٦٤–٢٦٥، الحاشية ٣٥", "جمع الشواهد الأربعة",
             "في الشاهد ٥٠٧ لفظة κώμης قبل اسم القرية.", "المطابقة الجغرافية تظل قيد البحث."),
        ], {"S384": PHI_445, "S385": SAHIN}),
    ]:
        comparisons[key]["finding"] += " " + finding
        comparisons[key]["sides"].extend(sides)
        comparisons[key]["direct"].update(direct)
    comparisons["W61"]["links"].append((YAQUT_PREVIOUS, "صورة ص٨٨٤ وبداية المادة"))
    comparisons["W18"]["links"].append(("witnesses.html#W67", "أوصاف الخانات والقساطل"))
    data["comparisons"].extend([
        dict(id="W67", title="خان المنزل وخان الشعارين وقسطلان في أوصاف أريحا",
             question="بأي المعالم يربط كل وصف موضع الخان أو القسطل؟", finding=URBAN + " " + GUESTHOUSE,
             direct={"S21": CITY, "S143": MOSQUE, "S150": RIFAI, "S390": LOCAL_WATER, "S391": GHAZZI_GUESTHOUSE},
             links=[("map.html#L46", "خان المنزل"), ("map.html#L47", "خان الشعارين"),
                    ("map.html#L48", "قسطل السوق"), ("map.html#L49", "قسطل البازار"),
                    ("witnesses.html#W65", "علامات الخانات الثلاثة")],
             sides=[
                 ("S143", "وصف موضع الجامع الكبير", "موسوعة الآثار", "خان المنزل قرب الجامع.", "الموضع عام حول الجامع."),
                 ("S150", "فقرة أريحا، ص١٣٥", "كتاب عن خانات الطرق", "خان الشعارين شمال خان البازار.",
                  "الوصف يحدد اتجاهًا نسبيًا."),
                 ("S21", "ج١ ص٩٨١، مخطط المدينة", "الموسوعة العربية", "يسمي قسطل السوق ويعد سبعة قساطل.",
                  "يبقى تعيين منشآت الشبكة ومساراتها قيد البحث."),
                 ("S390", "فقرة القساطل المائية", "وصف محلي منقول", "قسطل السوق غربي السوق القديم وقسطل البازار في ساحته.",
                  "تحتاج نسبة الوصف ومواضعه إلى مقابلة."),
                 ("S391", "فقرة الأسر في ريحا", "نهر الذهب في تاريخ حلب", "يذكر منزل ضيوف موقوفًا لآل عبد الكريم.",
                  "صلة هذا المنزل بالخان تحتاج إلى نص الوقف أو سجل الملكية."),
             ]),
        dict(id="W68", title="مدير أريحا وقيدا الإفتاء في سالنامات ١٣٠٢–١٣٠٦هـ",
             question="أي الأسماء ترد في خانة إدارة أريحا وأيها يرد في إفتاء إدلب؟",
             finding=DIRECTOR_1302 + " " + MUFTI_1305,
             direct={"S388": SAL1302_IDLIB, "S389": SAL1305_IDLIB},
             links=[("late-ottoman.html#R63", "قيد ١٣٠٢هـ"), ("late-ottoman.html#R64", "قيد ١٣٠٥هـ")],
             sides=[
                 ("S388", "١٣٠٢هـ، ص١٤٦", "صورة النشرة", "نجيب أفندي مدير أريحا وطاهر أفندي مفتي إدلب.",
                  "خانتان مستقلتان في قيد قضاء إدلب."),
                 ("S316", "١٣٠٣هـ، ص١٤٧", "صورة النشرة", "طاهر أفندي في الإفتاء.", "الاسم مختصر في هذا القيد."),
                 ("S389", "١٣٠٥هـ، ص١٤٧", "صورة النشرة", "محمد طاهر أفندي في الإفتاء.",
                  "تخص الوظيفة قضاء إدلب."),
                 ("S306", "١٣٠٦هـ، ص١٤٩", "صورة النشرة", "محمد طاهر أفندي في الإفتاء.", "مدة التولية تحتاج إلى قرار تعيين."),
             ]),
    ])


def add_administration(data):
    for record, source, year, page, url, detail, rows in [
        ("R63", "S388", "١٣٠٢", "١٤٦", SAL1302_IDLIB, DIRECTOR_1302, [
            ("P103", "نجيب أفندي", "Necip Efendi", "مدير أريحا", "أريحا", "في آخر قيد القضاء، وبجواره «رابعة»."),
            ("P104", "محمد شفيق أفندي", "Mehmed Şefik Efendi", "نائب القضاء", "قضاء إدلب", "في صدر قيد القضاء."),
            ("P105", "طاهر أفندي", "Tahir Efendi", "مفتي القضاء", "قضاء إدلب", "في صدر قيد القضاء."),
        ]),
        ("R64", "S389", "١٣٠٥", "١٤٧", SAL1305_IDLIB, MUFTI_1305, [
            ("P106", "محمد طاهر أفندي", "Mehmed Tahir Efendi", "مفتي القضاء", "قضاء إدلب", "في صدر قيد القضاء."),
            ("P107", "محمد صالح أفندي", "Mehmed Salih Efendi", "نائب القضاء", "قضاء إدلب", "في صدر قيد القضاء."),
        ]),
    ]:
        period = f"{year}هـ، سنة النشرة"
        data["lateRecords"].append(dict(
            id=record, kind="salname", title=f"أريحا وقضاء إدلب في سالنامة {year}هـ", period=period,
            locator=f"إسام D02458، ص{page} المطبوعة", url=url, detail=detail, refs=source,
            limit="تؤرّخ السالنامة لورود الأسماء، وتحتاج مدد التولية إلى قرارات التعيين.", state="facsimile",
        ))
        for key, name, latin, role, scope, note in rows:
            data["latePeople"].append(dict(
                id=key, record=record, name=name, latin=latin, role=role, scope=scope, note=note,
                period=period, locator=f"ص{page}", refs=source, kind="salname", state="facsimile",
            ))
