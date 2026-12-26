"""Publish cited readings and approximate locations from a registered survey."""

import json
from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


REGISTRATION_FILE = "ariha-survey-registration.json"
WORLD_IMAGERY = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer"
MUBARAK_CATALOG = "https://ricasdb.ioc.u-tokyo.ac.jp/ShinPenChiShi_TOC.html"
MUBARAK_SCAN = "https://ricasdb.ioc.u-tokyo.ac.jp/ShowImg.php?page=125-128&size=S&vol=5"
EPITAPH = "https://epigraphy.packhum.org/text/286457"
KORYKOS = "https://www.persee.fr/doc/ista_0000-0000_2013_act_1277_2_3758?pageId=T19_304"
ANTAKYA = "https://dergipark.org.tr/tr/download/article-file/183114"
SAL1299 = SAL_BASE + "129900000012"
SAL1299_IDLIB = SAL1299 + "#page=83"
SAL1299_PERIOD = "١٢٩٩هـ / ١٨٨١–١٨٨٢م"
SAL1299_LOCATOR = "إسام D02458، العدد ١٢، ص٨١ المطبوعة، الملف ص٨٣، رأس جدول قضاء إدلب"
MOSAIC = ("https://hpi.tda-sy.org/ar/content/715/720/educational-workshops-reports/"
          "mosaic-workshop-report-february-2019")

KHAN_IDS = {13: "L43", 14: "L44", 15: "L45"}
KHANS = (
    "يسمّي جدول المسح المعماري لأريحا الأرقام ١٣ و١٤ و١٥ في شكله الخامس خانات السوق والقيصرية والبازار. "
    "وتنسب الدراسة إزالة الخانات الثلاثة إلى المخطط التنظيمي لسنة ١٩٨٠. "
    "طابقت هيئة التحرير الرسم المنشور مع صورة Esri World Imagery باستخدام ٢٣ نقطة مطابقة، "
    "ثم نقلت مراكز العلامات إلى شبكة الإحداثيات. المواضع تقريبية، وتحتاج حدود الأبنية إلى المخطط الأصلي."
)
WAQF = (
    "يعرض علي مبارك ملخّص حجة المؤيد في الجزء الخامس من الخطط التوفيقية. "
    "ويذكر حدود مواضع في القاهرة ويُجمل أملاكًا في بلاد الشام تشمل حلب وأعمالها. "
    "اسم ريحا غير مصرّح به في الصفحات ١٢٥–١٢٨ من الملخّص. "
    "تظل صورة البند ١١، الأسطر ٤٣٠–٤٣٥ من الحجة، مطلوبة للتحقق من رسم الاسم وحدود الملك."
)
INSCRIPTION = (
    "ينشر فهرس النقوش اليونانية نقشًا جنائزيًا من كوريكوس يتضمن صيغة Κα̣περλατίνου. "
    "وتعرض الدراسة المقارنة أربعة شواهد من كوريكوس، وترجّح، متابعةً لهونيغمان وفيسيل، "
    "أن الصيغة في حالة الإضافة لاسم القرية. تساعد القراءة على مقارنة اسم كفرلاتا، "
    "مع بقاء ضبط بعض الحروف وتعيين الموضع ضمن حدود الشواهد المتاحة."
)
FISCAL = (
    "في عمود سنة ١٥٣٦ من جدول غوندوز وغولجو تبلغ مقاطعة باشخانة أنطاكية ٨٠٠ آقجة، "
    "ويبلغ إيراد قبّان السمن والعسل والدبس والتين وسائر الحبوب ٥٠٠ آقجة. "
    "وفي قيد ريحا من التحرير نفسه يبلغ إيراد باشخانة ٣٬٠٠٠ آقجة، ويبلغ بند القبّان مع العرصة ٣٬٠٠٠ آقجة. "
    "يختلف نطاق قيد القبّان بين البلدتين، وتخص قائمة السلع قيد أنطاكية."
)
WORKSHOP = (
    "وثّقت مبادرة حماية التراث التابعة لمنظمة اليوم التالي ورشةً للأطفال في مركز حماية التراث الثقافي السوري بالبارة، "
    "أقيمت من ١ إلى ٤ شباط ٢٠١٩ برعاية معهد الآثار الرقمية. "
    "تناولت الورشة صناعة الموزاييك وترميم لوحات الفسيفساء."
)
DEPUTY = (
    "تورد سالنامة حلب لسنة ١٢٩٩هـ اسم مصطفى أفندي في خانة النائب عند رأس قيد قضاء إدلب. "
    "تؤرخ الصفحة لورود الاسم في النشرة، ويحتاج تاريخ المباشرة وتعيين الشخص إلى وثيقة التولية."
)
KHAN_LIMIT = "مطابقة تقريبية لمراكز علامات المسح. خطأ المطابقة بين الصورتين لا يقيس دقة تعيين حدود الخانات."


def add_heritage_survey_and_waqf(data):
    registration = json.loads(Path(REGISTRATION_FILE).read_text(encoding="utf-8"))
    survey = registration["figure"]["url"]
    for site in registration["sites"]:
        label = site["figureLabel"]
        if label not in KHAN_IDS:
            continue
        data["places"].append(dict(
            id=KHAN_IDS[label], name=site["name"], **site["location"], kind="candidate", state="inferred",
            coordSource="S377", coordURL=survey, coordPrecision=4, focusZoom=135,
            coordState="مركز علامة المسح بعد مطابقة الصورة، موضع تقريبي",
            period="قبل مخطط ١٩٨٠ بحسب مسح منشور سنة ٢٠٢٢",
            description=f"العلامة رقم {label} في الشكل ٥ من المسح المعماري. تذكر الدراسة أن الخان أزيل ضمن المخطط التنظيمي لسنة ١٩٨٠.",
            refs="S142", claims="C133 C142", gaps="G10 G15", aliases=site["name"] + " الخانات القديمة",
        ))
    aggregate = next(place for place in data["places"] if place["id"] == "L21")
    aggregate["description"] += " تظهر مواضع الخانات الثلاثة في بطاقات منفردة مستندة إلى مطابقة رسم المسح."
    aggregate["coordState"] = "ثلاث نقاط تقريبية في بطاقات الخانات المنفردة"

    add_cited_entries(data, REVIEW_DATE, [
        ("S377", "C364", "T304", "modern", "العمران والخرائط", "٢٠٢٢م، سنة نشر المسح", (2022, 2022),
         "مواضع ثلاثة خانات على رسم مسح أريحا", KHANS, WORLD_IMAGERY, survey, "geography",
         "الطح وحاج إسماعيل، ص٥٩–٦١، الشكل ٥، العلامات ١٣–١٥؛ مطابقة الأرشيف مع Esri World Imagery",
         "S377", "S142 S21", "L01 L21 L43 L44 L45", "G10 G15", "", "سنة نشر الرسم", "inferred", KHAN_LIMIT),
        ("S378", "C365", "T305", "medieval", "الأوقاف والوثائق", "٨٢٣هـ / ١٤٢٠م، تاريخ الحجة", (1420, 1420),
         "نطاق ملخّص وقفية المؤيد في الخطط التوفيقية", WAQF, MUBARAK_CATALOG, MUBARAK_SCAN, "book",
         "علي مبارك، الخطط التوفيقية، طبعة بولاق، ج٥، ص١٢٥–١٢٨، ذكر وقفية المؤيد",
         "S378", "S224 S230 S112 S03", "L01", "G07", "", "تاريخ الحجة بحسب الإحالة المنشورة",
         "verified", "قُرئ ملخّص الوقفية في صور طبعة بولاق."),
        ("S379", "C366", "T306", "ancient", "الكنائس والنقوش", "نقش مسيحي، بلا سنة في الفهرس", None,
         "صيغة اسم كفرلاتا في نقش كوريكوس", INSCRIPTION, EPITAPH, EPITAPH, "reference",
         "PHI Greek Inscriptions، MAMA III 563، السطر ٢، PH286457",
         "S379", "S366 S380", "L03", "G15", "", "تصنيف النقش في الفهرس", "inferred",
         "قُرئت الصيغة اليونانية المنشورة. تعيين الاسم الجغرافي قراءة مقارنة."),
        ("S381", "C367", "T307", "early", "التحرير والإيرادات", "١٥٣٦م، سنة التحرير", (1536, 1536),
         "باشخانة وقبّان ريحا وأنطاكية في تحرير ١٥٣٦", FISCAL, ANTAKYA, ANTAKYA + "#page=12", "study",
         "أحمد غوندوز وإردينتش غولجو، ص٣٠٠، الجدول ٤، عمود ١٥٣٦، السطران ١١ و١٤",
         "S381", "S03 S370 S371", "L01", "G08 G10", "td397", "سنة التحرير"),
        ("S382", "C368", "T308", "modern", "التعليم وصون التراث", "١–٤ شباط ٢٠١٩م", (2019, 2019),
         "ورشة صناعة الموزاييك للأطفال في البارة", WORKSHOP, MOSAIC, MOSAIC, "reference",
         "مبادرة حماية التراث، تقرير ورشة صناعة الموزاييك للأطفال، بيانات الورشة",
         "S382", "S249", "L09", "G15", "", "موعد الورشة في تقرير الجهة المنفذة"),
        ("S383", "C369", "T309", "late", "القضاء والإدارة", SAL1299_PERIOD, (1881, 1882),
         "مصطفى أفندي نائب قضاء إدلب في سالنامة ١٢٩٩هـ", DEPUTY, SAL1299, SAL1299_IDLIB,
         "salname", SAL1299_LOCATOR, "S383", "S250 S316", "L02", "G06", "", "سنة النشرة",
         "verified", "قوبل الاسم في رأس قيد القضاء، وتحقّقت سنة النشرة من صفحة التقويم في الملف."),
    ])
    fiscal_source = next(i for i, item in enumerate(data["sources"]) if item["id"] == "S381")
    data["sources"].insert(fiscal_source, dict(
        id="S380", title="أسماء المواضع والنسب في نقوش قيليقية الوعرة", url=KORYKOS, direct=KORYKOS,
        type="study", kind="دراسة نقوش", detail="Toponymes et ethniques micrasiatiques، فقرة ٣٨، الحواشي ٨٦–٨٨",
        access="نسخة منشورة في Persée", available="قُرئت فقرة نقوش كوريكوس.",
        accessCode="read", statusDate=REVIEW_DATE, checkScope="تخص المناقشة ضبط الاسم وصيغته ومقارنة شواهد كوريكوس.",
        workKey="S380", sharedAccess=None, relatedClaims=["C366"], relatedPlaces=["L03"],
        relatedGaps=["G15"], relatedEvents=["T306"],
    ))
    add_comparisons(data, survey)
    data["lateRecords"].append(dict(
        id="R62", kind="salname", title="نائب قضاء إدلب في سالنامة ١٢٩٩هـ", period=SAL1299_PERIOD,
        locator=SAL1299_LOCATOR, url=SAL1299_IDLIB, detail=DEPUTY,
        limit="يؤرخ القيد لورود الاسم في النشرة.", refs="S383", state="facsimile",
    ))
    data["latePeople"].append(dict(
        id="P102", record="R62", name="مصطفى أفندي", latin="Mustafa Efendi", role="نائب القضاء",
        scope="قضاء إدلب", note="في خانة النائب عند رأس الجدول.", period=SAL1299_PERIOD,
        locator="ص٨١", refs="S383", kind="salname", state="facsimile",
    ))
    data["evidence"].append(dict(
        id="D99", category="survey-map", title="علامات خانات أريحا الثلاثة في رسم المسح", period="٢٠٢٢م، سنة نشر الرسم",
        detail=KHANS, refs="S377 S142", locator="الشكل ٥، العلامات ١٣–١٥؛ بيانات التحويل في المقابلة W65",
        url=survey, state="linked-scan", limit=KHAN_LIMIT,
        rights="بيانات المطابقة من إعداد الأرشيف. يتيح الناشر صورة المسح في الدراسة.",
    ))
    add_article_entries(data, [
        ("ancient", INSCRIPTION, "S379 S380", "witnesses.html#W66", "قراءات اسم كفرلاتا في كوريكوس"),
        ("medieval", WAQF, "S378", "witnesses.html#W16", "ملخّص وقفية المؤيد في طبعة بولاق"),
        ("ottoman", FISCAL, "S381", "witnesses.html#W62", "مقارنة إيرادات ريحا وأنطاكية في ١٥٣٦"),
        ("ottoman", DEPUTY, "S383", "late-ottoman.html#R62", "نائب إدلب في سالنامة ١٢٩٩هـ"),
        ("modern", KHANS, "S377", "witnesses.html#W65", "مواضع الخانات الثلاثة على الأطلس"),
        ("contemporary", WORKSHOP, "S382", "timeline.html#T308", "ورشة الموزاييك في البارة"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("heritage-survey-and-waqf-reviews.json"))


def add_comparisons(data, survey):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    waqf = comparisons["W16"]
    waqf["finding"] += " " + WAQF
    waqf["direct"]["S378"] = MUBARAK_SCAN
    waqf["sides"].append(("S378", "الخطط التوفيقية، طبعة بولاق، ج٥ ص١٢٥–١٢٨", "ملخّص الحجة",
                          "يذكر أملاكًا في حلب وأعمالها ضمن أملاك الشام.", "الملخّص لا يسمّي ريحا."))
    comparisons["W18"]["links"].append(("witnesses.html#W65", "مطابقة مواقع الخانات الثلاثة"))
    fiscal = comparisons["W62"]
    fiscal["finding"] += " " + FISCAL
    fiscal["direct"]["S381"] = ANTAKYA + "#page=12"
    fiscal["sides"].append(("S381", "غوندوز وغولجو، الجدول ٤ ص٣٠٠", "جدول عن قيد أنطاكية في ١٥٣٦",
                            "باشخانة ٨٠٠، وقبّان أصناف منها السمن والعسل ٥٠٠ آقجة.", "مبالغ أنطاكية للسنة نفسها."))
    data["comparisons"].extend([
        dict(id="W65", title="مطابقة مواضع خانات السوق والقيصرية والبازار",
             question="أين تقع مراكز علامات الخانات الثلاثة الواردة في الشكل الخامس؟", finding=KHANS,
             direct={"S142": survey, "S377": WORLD_IMAGERY},
             links=[("map.html#L43", "خان السوق"), ("map.html#L44", "خان القيصرية"),
                    ("map.html#L45", "خان البازار"), (REGISTRATION_FILE, "بيانات مطابقة الرسم JSON")],
             sides=[
                 ("S142", "ص٥٩–٦١، الشكل ٥ والجدول ١", "دراسة المسح المعماري",
                  "١٣ خان السوق، ١٤ خان القيصرية، ١٥ خان البازار.", "العلامات على الرسم تمتد على مساحة تقريبية."),
                 ("S377", "٢٣ نقطة مطابقة، التحويل إلى WGS84 في البيانات المرفقة", "مطابقة الصورة المرجعية",
                  "نُقلت مراكز العلامات إلى الأطلس.", KHAN_LIMIT),
             ]),
        dict(id="W66", title="قراءة اسم كفرلاتا في شواهد كوريكوس",
             question="ما صيغة الاسم في النص وما التفسير اللغوي المقترح؟", finding=INSCRIPTION,
             direct={"S379": EPITAPH, "S380": KORYKOS}, links=[("map.html#L03", "بطاقة كفرلاتا")],
             sides=[
                 ("S379", "MAMA III 563، السطر ٢", "تفريغ يوناني", "Κα̣περλατίνου.", "النقش الجنائزي من كوريكوس."),
                 ("S366", "IGLS II ص٣٧٢، مدخل كفرلاتا", "إحالة مجموعة النقوش", "تقارن الشواهد باسم كفرلاتا.",
                  "ترد الصيغة المختصرة ضمن الإحالة إلى قيليقية."),
                 ("S380", "فقرة ٣٨، الحواشي ٨٦–٨٨", "دراسة مقارنة", "ترجّح تفسير الكتابة بوصفها اسم قرية في حالة الإضافة.",
                  "تتصل صعوبة الضبط باختصار الكتابة في بعض النقوش."),
             ]),
    ])
