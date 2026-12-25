"""Collate Ariha yearbooks and geographic evidence for Ain Laruz."""

from pathlib import Path

from comparative_editions_and_local_records import TD397, add_cited_entries
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from inscription_research import SAL_BASE
from local_memory import sort_timeline
from population_evidence import _tab

SAL1320 = SAL_BASE + "132000000030"
SAL1321 = SAL_BASE + "132100000031"
SAL1320_PERIOD = "١٣٢٠هـ / ١٩٠٢–١٩٠٣م"
SAL1321_PERIOD = "١٣٢١هـ / ١٩٠٣–١٩٠٤م"
FAN = "https://museum.doaks.org/objects-1/info/27007"
OCHA_PLACES = "https://data.humdata.org/dataset/syrian-arab-republic-populated-places"
OCHA_KMZ = (
    "https://data.humdata.org/dataset/0d8e197b-e8bc-4cd5-aa3d-741cec540698/"
    "resource/50dc897e-330b-4f5f-b196-cb2c9f4bacfe/download/syr_pplp_adm4_unocha_20180226.kmz"
)
IHSIM_CENSUS = _tab("20130206104045", 25)
COUNCIL_2018 = "https://syrianmemory.org/archive/documents/60d4530fcbf91a000161b6b3"
COUNCIL_2019 = "https://syrianmemory.org/archive/documents/621f0df3ee575f0001bc1642"
FULCHER = "https://archive.org/details/RecueilDesHistoriensDesCroisadesOccidentaux3"
FULCHER_PAGE = FULCHER + "/page/423/mode/1up"

YEAR_1320 = (
    "يذكر العدد الثلاثون من سالنامة حلب عز الدين أفندي مديرًا لناحية أريحا في ١٣٢٠هـ، "
    "وهو الاسم المكتوب في المنصب نفسه في عدد ١٣١٨هـ. "
    "ويعيد وصف قصبة أريحا رقمي ٦٥٠ خانة و٤٬٦٧٠ نسمة. يبقى تاريخ المباشرة والحصر قيد البحث."
)
QUARTERS = "البازار، والبيانية، والجامع الكبير، والشيخ دويك، والشيخ عبس، والشيباني"
YEAR_1321 = (
    "تسمّي سالنامة حلب ١٣٢١هـ حسن حسني أفندي مديرًا لناحية أريحا. "
    "ويصف العدد قصبتها بسبع محلات و٧١٥ خانة و٤٬٧٠٠ نسمة. "
    f"ويسمّي فهرس المحلات ستًّا تحت «نفس أريحا»، وهي {QUARTERS}. "
    "وترد في الصفحة التالية قائمة قرى الناحية، ومنها كفر نجد ومعرزاف وسرجة وجوزف ومعربليت والبارة وكفرلاتا. "
    "يظهر اختلاف العدد بين الوصف والفهرس أيضًا في سالنامة ١٣٢٦هـ، وتبقى حدود المحلات وتفسير الفرق قيد البحث."
)
FISCAL = (
    "تظهر في صورة قيد أشنان من تحرير حلب ٣٩٧ قيمة ٦٬٠٠٠ أسفل بند الحاصل المقطوع "
    "وقيمة ١٢٥ في سطر البادهوا المنفصل. وتظهر في قيد مزرعة إستالة في ص٥٧٨ قيمة ١٬٠٠٠، "
    "وتحتها حصة الوقف ٧٥٠ وحصة الميري ٢٥٠. "
    "يُقرأ توزيع حصة المزرعة من موضع الأرقام وصيغ البنود، وتبقى قاعدة جمع الرسوم في كل قيد مسألة مستقلة."
)
FAN_NOTE = (
    "يفهرس متحف دمبارتون أوكس مروحة فضية مذهبة باسم BZ.1936.23 مؤرخة بين ٥٦٥ و٥٧٨م، "
    "وينقل رواية العثور عليها في ريحا مع الكأس والصحن المفهرسين على نحو مستقل. "
    "وتظهر في البطاقة صور الأختام. يخص التأريخ القطعة، ويظل سياق العثور منقولًا."
)
PLACE = (
    "تثبت بيانات أوتشا عين لاروز باسم Ein Laruz ورمز C4299 في ناحية إحسم من منطقة أريحا. "
    "وتتيح إحداثيات التجمع نقطة مرجعية حديثة للمقارنة مع لوحة ١٩٤٣ والصور الجوية. "
    "موضع التقاط الصور وموضع القلعة المقترحة لكل منهما سؤال مستقل."
)
CENSUS = (
    "يورد جدول المكتب المركزي للإحصاء لناحية إحسم سنة ٢٠٠٤ قرية عين لاروز بـ٢٬٦٨٧ نسمة في ٤١٦ أسرة، "
    "منهم ١٬٣٦٣ ذكرًا و١٬٣٢٤ أنثى. يخص القيد التجمع السكاني بحسب الجدول."
)
COUNCIL = (
    "تفهرس الذاكرة السورية قرارًا لوزارة الإدارة المحلية والخدمات مؤرخًا في ٢٥ كانون الأول ٢٠١٨ "
    "بشأن إعادة هيكلة مجلس عين لاروز. كما تفهرس قرار مديرية الخدمات رقم ١٢ في ٥ كانون الثاني ٢٠١٩ "
    "في الموضوع نفسه. حالة التحقق من صحة الوثيقتين في الفهرس قيد الاستكمال."
)
CRUSADE = (
    "يضع فوشيه الشارتري في الفصل الخامس والأربعين من تاريخه Rugea قرب Russa في خبر سنة ١١١١م. "
    "ويورد جهاز تحقيق طبعة ١٨٦٦ رواية في بعض النسخ تجعل المسافة أربع أميال وتسمي الموضع الثاني Rossa. "
    "يؤيد النص التمييز بين الاسمين في الخبر. تبقى مطابقة Russa بعين لاروز ومواقع القلاع قيد التحقيق."
)


def add_quarters_and_ain_laruz(data, date):
    data["places"].append(dict(
        id="L42", name="عين لاروز، نقطة التجمع السكاني", lat=35.688444674, lon=36.445633517,
        kind="context", state="verified", coordSource="S342", coordURL=OCHA_PLACES,
        coordState="نقطة أوتشا المرجعية للقرية C4299",
        period="إحداثيات مرجعية حديثة",
        description=PLACE, refs="S331 S299 S300", claims="C322", gaps="G15",
        aliases="عين العروس Ein Laruz Ain Laruz Aïn el Aarouss إحسم C4299 SY070501",
    ))
    photo = next(place for place in data["places"] if place["id"] == "L25")
    photo["description"] += " تظهر نقطة التجمع السكاني الحديثة ببطاقة مستقلة في الأطلس برقم L42."
    add_cited_entries(data, date, [
        ("S338", "C327", "T267", "late", "الإدارة والسكان", SAL1320_PERIOD, (1902, 1903),
         "عز الدين أفندي وسكان قصبة أريحا في سالنامة ١٣٢٠هـ", YEAR_1320, SAL1320,
         SAL1320 + "#page=289", "salname", "إسام D02458، العدد ٣٠، ص٢٧٩–٢٨٠، الملف ص٢٨٩–٢٩٠",
         "S338", "S321", "L01 L02", "G04 G06 G15", "", "سنة النشرة"),
        ("S339", "C328", "T268", "late", "الإدارة والمحلات", SAL1321_PERIOD, (1903, 1904),
         "حسن حسني أفندي ومحلات قصبة أريحا في سالنامة ١٣٢١هـ", YEAR_1321, SAL1321,
         SAL1321 + "#page=311", "salname", "إسام D02458، العدد ٣١، ص٢٩٣–٢٩٤ و٢٩٧–٢٩٨، الملف ص٣٠٧–٣٠٨ و٣١١–٣١٢",
         "S339", "S338 S67", "L01 L02 L03 L04 L05 L07 L09 L21 L35", "G06 G10 G15", "", "سنة النشرة"),
        ("S340", "C329", "T269", "early", "التحرير والإيرادات", "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "صيغة الحاصل وحصص الإيراد في أشنان وإستالة", FISCAL, TD397_IMAGE,
         TD397_IMAGE + "#page=133", "edition", "تحرير حلب ٣٩٧، الأصل ص٥٧٣ و٥٧٨؛ الملف ص١٣٣ و١٣٠",
         "S03", "S27 S330", "L15", "G08 G03", "", "تاريخ التحرير"),
        ("S341", "C330", "T270", "ancient", "الآثار والأختام", "٥٦٥–٥٧٨م بحسب بطاقة المتحف",
         (565, 578), "المروحة الفضية المنسوبة إلى ريحا", FAN_NOTE, FAN, FAN, "catalog",
         "دمبارتون أوكس، BZ.1936.23، بطاقة المتحف وصور الأختام",
         "S341", "S327 S328 S329", "L01", "G10 G15", "", "تأريخ القطعة في المتحف"),
        ("S342", "C331", "T271", "modern", "الخرائط والأسماء", "٢٦ شباط ٢٠١٨م، تاريخ طبقة أوتشا",
         (2018, 2018), "عين لاروز في بيانات نقاط التجمعات السكانية", PLACE, OCHA_PLACES, OCHA_KMZ, "geography",
         "أوتشا، ملف syr_pplp_adm4_unocha_20180226.kmz، سجل ID_01544، الرمز C4299",
         "S342", "S331 S325 S299 S300", "L42", "G15", "", "تاريخ صلاحية الطبقة"),
        ("S343", "C332", "T272", "modern", "السكان", "٢٠٠٤م، تاريخ التعداد", (2004, 2004),
         "عين لاروز في تعداد سكان ناحية إحسم سنة ٢٠٠٤", CENSUS, IHSIM_CENSUS, IHSIM_CENSUS,
         "reference", "المكتب المركزي للإحصاء، جدول TAB07-25-2004، سطر عين لاروز",
         "S55", "S55 S342", "L42 L11", "G15", "", "تاريخ التعداد"),
        ("S345", "C333", "T273", "modern", "الإدارة المحلية", "٢٥ كانون الأول ٢٠١٨ و٥ كانون الثاني ٢٠١٩م",
         (2018, 2019), "فهرسة قرارَين بشأن مجلس عين لاروز المحلي", COUNCIL, COUNCIL_2019, COUNCIL_2019,
         "reference", "الذاكرة السورية، SMI/A200/563166، قرار رقم ١٢، وSMI/A200/546374",
         "S345", "S344 S342", "L42", "G15", "", "تاريخا الإصدار بحسب الفهرس",
         "indirect", "قُرئت بيانات البطاقتين. صحة الوثيقتين قيد التحقق بحسب الفهرس."),
        ("S346", "C334", "T274", "medieval", "القراءات والجغرافيا التاريخية", "١١١١م، تاريخ الخبر",
         (1111, 1111), "خبر فوشيه عن Rugea وRussa في ١١١١م", CRUSADE, FULCHER, FULCHER_PAGE,
         "book", "فوشيه الشارتري، الفصل XLV، Recueil des historiens des croisades، الغرب ج٣، ١٨٦٦، ص٤٢٣ وحاشية ١٢",
         "S346", "S335 S337 S325", "L25 L42", "G15", "", "تاريخ الخبر بحسب المتن المطبوع"),
    ])
    data["sources"].insert(-2, dict(
        id="S344", title="الذاكرة السورية، بطاقة قرار بشأن مجلس عين لاروز في ٢٠١٨",
        url=COUNCIL_2018, direct=COUNCIL_2018, type="catalog", kind="وصف أرشيفي",
        detail="SMI/A200/546374، ٢٥ كانون الأول ٢٠١٨، قرار إداري تفهرسه الذاكرة السورية.",
        access="بطاقة الفهرس العام", available="قُرئت بطاقة الفهرس. حالة صحة الوثيقة قيد التحقق.",
        accessCode="partial", statusDate=date, checkScope="قُرئت بيانات العنوان وتاريخ الصدور والجهة المصدرة.",
        workKey="S344", sharedAccess=None, relatedClaims=["C333"], relatedGaps=["G15"],
        relatedPlaces=["L42"], relatedEvents=["T273"],
    ))
    council = next(source for source in data["sources"] if source["id"] == "S345")
    council.update(accessCode="partial", kind="وصف أرشيفي")
    add_yearbook_details(data)
    add_evidence_and_articles(data)
    sort_timeline(data)
    apply_gap_reviews(data, Path("quarters-and-ain-laruz-reviews.json"))


def add_yearbook_details(data):
    for record, person, period, officer, latin, houses, population, url, locator, page, ref, detail in [
        ("R57", "P91", SAL1320_PERIOD, "عز الدين أفندي", "İzzeddin Efendi",
         "650", "4,670", SAL1320, "ص٢٧٩–٢٨٠، الملف ص٢٨٩–٢٩٠", "#page=289", "S338", YEAR_1320),
        ("R58", "P92", SAL1321_PERIOD, "حسن حسني أفندي", "Hasan Hüsnü Efendi",
         "715", "4,700", SAL1321, "ص٢٩٣–٢٩٤ و٢٩٧–٢٩٨، الملف ص٣٠٧–٣٠٨ و٣١١–٣١٢", "#page=307", "S339", YEAR_1321),
    ]:
        data["lateRecords"].append(dict(
            id=record, kind="salname", title=f"إدارة ناحية أريحا وبيانات القصبة · {period}",
            period=period, locator=locator, url=url + page, detail=detail,
            limit="سنة النشرة مثبتة. تاريخ الحصر والمباشرة يحتاج إلى وثيقة مستقلة.",
            refs=ref, state="facsimile",
        ))
        data["latePeople"].append(dict(
            id=person, record=record, name=officer, latin=latin, role="مدير الناحية", scope="ناحية أريحا",
            note="الاسم في القيد تحت عنوان ناحية أريحا.", period=period, locator=locator,
            refs=ref, kind="salname", state="facsimile",
        ))
        data["lateStats"].append(dict(
            period=period, scope="بلدة أريحا", value=f"{houses} خانة؛ {population} نسمة", record=record,
            note="وصف قصبة أريحا تحت قسم معلومات قضاء إدلب.",
        ))
    comparisons = {record["id"]: record for record in data["comparisons"]}
    census = comparisons["W50"]
    census["question"] = "ما نطاق أعداد أريحا في سالنامات ١٣٠٥–١٣٠٧ و١٣٠٩ و١٣١٠ و١٣١٧–١٣١٨ و١٣٢٠–١٣٢١هـ؟"
    census["direct"].update(S338=SAL1320 + "#page=290", S339=SAL1321 + "#page=308")
    census["sides"].extend([
        ("S338", "سالنامة ١٣٢٠هـ، ص٢٨٠", "وصف القصبة", "٦٥٠ خانة و٤٬٦٧٠ نسمة.",
         "يتكرر الرقمان من عدد ١٣١٨هـ."),
        ("S339", "سالنامة ١٣٢١هـ، ص٢٩٤", "وصف القصبة", "٧١٥ خانة و٤٬٧٠٠ نسمة.",
         "يتغير الرقمان في وصف القصبة. تاريخ الحصر قيد البحث."),
    ])
    census["links"].extend([("late-ottoman.html#R57", "قيد ١٣٢٠هـ"), ("late-ottoman.html#R58", "قيد ١٣٢١هـ")])
    quarters = comparisons["W05"]
    quarters["title"] = "محلات أريحا وقراها في سالنامتي ١٣٢١ و١٣٢٦هـ"
    quarters["finding"] += " " + YEAR_1321
    quarters.setdefault("direct", {})["S339"] = SAL1321 + "#page=311"
    quarters["links"].append(("evidence.html#D87", "أسماء المحلات في ١٣٢١هـ"))
    quarters["sides"].append((
        "S339", "سالنامة ١٣٢١هـ، ص٢٩٤ و٢٩٧–٢٩٨", "وصف وفهرسان لقصبة أريحا وناحيتها",
        f"سبع محلات في الوصف وستّ في الفهرس، وهي {QUARTERS}.",
        "تساعد قائمة قرى الناحية على دراسة تبعيتها في سنة النشرة.",
    ))
    readings = comparisons["W56"]
    readings["direct"]["S346"] = FULCHER_PAGE
    readings["finding"] += " " + CRUSADE
    readings["sides"].append((
        "S346", "فوشيه الشارتري، الفصل XLV، ص٤٢٣", "متن لاتيني وروايات نسخ",
        "Rugea قرب Russa، وفي رواية بالهامش أربع أميال بين Rugea وRossa.",
        "يتيح النص تعيين العلاقة الوصفية بين الموضعين في خبر ١١١١.",
    ))


def add_evidence_and_articles(data):
    for key, category, title, period, detail, refs, locator, url, state, limit in [
        ("D86", "manuscript", "صفحتا أشنان وإستالة في تحرير ٣٩٧",
         "٩٤٣هـ / ١٥٣٦م", FISCAL, "S340 S27 S330",
         "الأصل ص٥٧٣ و٥٧٨، الملف ص١٣٣ و١٣٠", TD397_IMAGE + "#page=133", "linked-scan",
         "قوبلت قيمة الحاصل ورقم البادهوا في أشنان، وحصتا المزرعة في إستالة."),
        ("D87", "salname", "فهرس محلات قصبة أريحا سنة ١٣٢١هـ",
         SAL1321_PERIOD, YEAR_1321, "S339 S67",
         "إسام D02458، العدد ٣١، ص٢٩٧، الملف ص٣١١", SAL1321 + "#page=311", "linked-scan",
         "قائمة قرى الناحية في ص٢٩٨، وقوام القصبة في ص٢٩٤."),
        ("D88", "artifact-record", "بطاقة مروحة ريحا وصور الأختام",
         "٥٦٥–٥٧٨م", FAN_NOTE, "S341 S327 S328 S329",
         "دمبارتون أوكس، BZ.1936.23", FAN, "catalog-only",
         "تسند البطاقة تأريخ القطعة ورواية نسبتها إلى ريحا."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, period=period, detail=detail, refs=refs, locator=locator,
            url=url, state=state, limit=limit, rights="رابط إلى المادة المنشورة لدى الحافظ.",
        ))
    data["evidenceCategories"]["artifact-record"] = "بطاقة قطعة أثرية"
    articles = {article["id"]: article for article in data["articles"]}
    for key, detail, refs, target, label in [
        ("ancient", FAN_NOTE, "S341 S327", "evidence.html#D88", "مروحة ريحا في فهرس المتحف"),
        ("medieval", CRUSADE, "S346 S335", "witnesses.html#W56", "رواية فوشيه عن الموضعين"),
        ("ottoman", FISCAL, "S340 S27", "evidence.html#D86", "قيم الإيراد في أشنان وإستالة"),
        ("ottoman", YEAR_1320 + " " + YEAR_1321, "S338 S339 S67", "evidence.html#D87", "قائمة محلات ١٣٢١هـ"),
        ("modern", PLACE, "S342 S331", "map.html#L42", "نقطة عين لاروز في بيانات أوتشا"),
        ("contemporary", CENSUS, "S343 S55", "timeline.html#T272", "عين لاروز في تعداد ٢٠٠٤"),
        ("contemporary", COUNCIL, "S344 S345", "timeline.html#T273", "وثيقتا مجلس عين لاروز المحلي"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))
