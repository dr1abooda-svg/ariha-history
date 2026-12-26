"""Register the old-town survey marks and publish the supporting research."""

import json
from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from heritage_survey_and_waqf import KHAN_IDS, REGISTRATION_FILE, WORLD_IMAGERY
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


COHEN_CATALOG = "https://www.ucpress.edu/books/the-hellenistic-settlements-in-syria-the-red-sea-basin-and-north-africa/hardcover"
COHEN = "https://www.ancientportsantiques.com/wp-content/uploads/Documents/PLACES/RedSea/RedSea-Cohen2006.pdf#page=134"
WILLIAM = "https://thelatinlibrary.com/williamtyre/7.html"
TALAT_POST = "https://t.me/Al_Rawas/4233"
TALAT_PUBLIC = "https://t.me/s/Al_Rawas?before=4238"
TALAT_HOLDER = "https://www.darelkotob.gov.eg/ar-eg/Pages/OrgStruct-Details.aspx?oId=98"
TALAT_TITLE = "تعطير النادي في ترجمة العلامة محمد أبي الهدى أفندي الرفاعي الصيادي"
TALAT_CODE = "تاريخ – طلعت 2083"
ALLEYS = "https://sham.fm/article/تأهيل_أزقة_أريحا_القديمة_1288148896"
MARKETS = "https://pdf.alqudsalarabi.co.uk/wp-content/uploads/2024/03/Alquds-2024-03-03.pdf#page=19"
MOSQUE_DIRECTORY = "https://sy-on.com/public/entity/jama-aryha-alkbyr-help-charity-2iio"
SURVEY_PLACE_IDS = {
    1: "L31", 2: "L51", 3: "L52", 4: "L53", 5: "L54", 6: "L55",
    7: "L56", 8: "L57", 9: "L58", 10: "L59", 11: "L60", 12: "L61",
    **KHAN_IDS,
}
SURVEY = (
    "طُبّق تحويل الشكل ٥ إلى شبكة WGS84 على مراكز اثنتي عشرة علامة للمساجد والحمامات والزوايا والساحات. "
    "أصبح الأطلس يعرض مواضع العلامات ١–١٥ مع الخانات الثلاثة المنشورة سابقًا. "
    "تصف النقاط مراكز العلامات في رسم الباحثين، وتحتاج حدود المباني وحالتها الحالية إلى تحقق مستقل."
)
BATHS = (
    "يسجل تحرير ١٥٣٦ حمامين باسمَي الفوقاني والتحتاني. ويعرض مسح ٢٠٢٢ ثلاث علامات للصغير والوسطاني والفوقاني. "
    "تبقى مقابلة الاسمين الواردين في الدفتر بمواضع العلامات الثلاث قيد التحقيق."
)
DIRECTORY = (
    "يورد دليل محلي للجامع الكبير الرمز المكاني RJ76+5F2 في أريحا. يبعد مركز خلية الرمز نحو أربعة أمتار "
    "عن مركز العلامة ١ قبل تقريب إحداثياتها. استُخدم الرمز قرينة مكانية محدودة بسبب تصنيف الدليل للمكان ضمن الجمعيات."
)
MEGARA = (
    "يعرض غتسل كوهين احتمال بقاء اسم Megara في Magarataricha، واحتمال أن يكون Megara صياغة يونانية "
    "لاسم Ma’ara المحلي. وينقل في الحاشية احتمال ريحا أو الرويحة عند دوسو في تفسير الجزء الثاني من الاسم. "
    "يترك كوهين موضع Megara السورية الدقيق مفتوحًا."
)
RUGIA = (
    "يصف وليم الصوري Rugia في الكتاب السابع، الفصل ١١، بأنها تقع تقريبًا في منتصف الطريق بين أنطاكية والمعرة. "
    "ترد هذه الصيغة في سياق روايته اللاحقة لاجتماع القادة. ويقارن فوردران وصفه بما نقله رايموند داغيلير."
)
TALAT = (
    f"تنسب حاشية تحقيق نور الإنصاف كتاب «{TALAT_TITLE}» إلى محمد نوري الأريحاوي. "
    f"وتحيل إفادة منشورة إلى الورقة ٧/ب برقم «{TALAT_CODE}» في دار الكتب المصرية. "
    "تذكر الدار مجموعة أحمد طلعت ضمن مجموعاتها. تبقى مطابقة رقم الحفظ بعنوان المخطوط وقراءة الورقة من الأصل قيد التحقق."
)
RESTORATION = (
    "وصف تقرير ٢٧ تشرين الأول ٢٠١٠ أعمال تأهيل الأزقة المجاورة للجامع الكبير ورصفها بالحجر البازلتي. "
    "وأورد عن البلدية إصلاح مرافق وتوصيلات ضمن العمل. جاء ذكر الساباطات في سياق المقترحات."
)
TRADES = (
    "ذكر صالح تريسي في مقابلة منشورة في آذار ٢٠٢٤ أسواق الحدّادين والنجّارين والصبّاغين، "
    "واستمرار صناعة أدوات زراعية يدوية مثل المناجل والفؤوس. تسجل المقابلة إفادته عن الحرف عند النشر."
)


def add_urban_survey_and_talat(data):
    registration = json.loads(Path(REGISTRATION_FILE).read_text(encoding="utf-8"))
    survey_url = registration["figure"]["url"]
    add_urban_places(data, registration, survey_url)
    add_cited_entries(data, REVIEW_DATE, [
        ("S429", "C414", "T354", "modern", "مواضع معالم البلدة القديمة",
         "٢٠٢٢م، سنة نشر المسح", (2022, 2022), "اثنتا عشرة علامة إضافية من مسح أريحا على الأطلس",
         SURVEY, WORLD_IMAGERY, survey_url, "geography",
         "الشكل ٥، العلامات ١–١٢، الجدول ١؛ نقاط التحويل في بيانات المطابقة",
         "S377", "S142 S377", "L31 L51 L52 L53 L54 L55 L56 L57 L58 L59 L60 L61", "G10 G15",
         "", "سنة نشر الرسم", "inferred", "قوبلت العلامات بالجدول وطُبّق التحويل المنشور على مراكزها."),
        ("S430", "C415", "T355", "ancient", "أسماء مواضع العصر القديم",
         "العصر الهلنستي والروماني، زمن الشواهد المدروسة", None, "قراءة كوهين لاحتمال بقاء اسم Megara",
         MEGARA, COHEN_CATALOG, COHEN, "book",
         "غتسل م. كوهين، المستوطنات الهلنستية في سورية وحوض البحر الأحمر وشمالي أفريقيا، ٢٠٠٦، ص١١٩–١٢٠",
         "S430", "S164 S198 S199", "L01 L14", "G15", "", "الزمن التقريبي للشواهد",
         "inferred", "قُرئ مدخل Megara وحاشيته الثالثة وقوبل بالنص المنشور للنقش."),
        ("S431", "C416", "T356", "medieval", "الجغرافيا التاريخية",
         "مطلع ١٠٩٩م، زمن الاجتماع في الروايات", (1099, 1099), "موضع Rugia النسبي عند وليم الصوري",
         RUGIA, WILLIAM, WILLIAM, "edition", "وليم الصوري، الكتاب السابع، الفصل ١١",
         "S431", "S423 S424", "L01 L09", "G15", "", "زمن الاجتماع المروي",
         "indirect", "قُرئ الوصف اللاتيني وقوبل بمناقشة فوردران للروايات في ص٤٢٤."),
        ("S432", "C417", "T357", "late", "آثار محمد نوري الأريحاوي",
         "تاريخ النسخة قيد التحقيق", None, "إحالة إلى مخطوط تعطير النادي في مجموعة طلعت",
         TALAT, TALAT_PUBLIC, TALAT_POST, "reference",
         "إحالة عامة منشورة إلى الورقة ٧/ب؛ تحقيق نور الإنصاف، ص٩، الحاشية ٢",
         "S432", "S130", "L01", "G05", "", "تاريخ النسخة يحتاج إلى مقابلة",
         "indirect", "قُرئت إحالة الناقل وعنوان المخطوط في تحقيق نور الإنصاف. صورة الورقة وبطاقة المخطوط قيد الوصول."),
        ("S433", "C418", "T358", "modern", "تأهيل عمران البلدة القديمة",
         "٢٧ تشرين الأول ٢٠١٠م، تاريخ الخبر", (2010, 2010), "أعمال تأهيل الأزقة حول الجامع الكبير سنة ٢٠١٠",
         RESTORATION, ALLEYS, ALLEYS, "reference",
         "شام إف إم، تأهيل أزقة أريحا القديمة، شهادة مكتب التوثيق والبلدية",
         "S433", "S142 S143", "L01 L31", "G10 G15", "", "تاريخ النشر",
         "verified", "قُرئ وصف أعمال الرصف والتوصيلات ومقترح الساباطات في الخبر المعاصر للأعمال."),
        ("S434", "C419", "T359", "modern", "الحرف والذاكرة المحلية",
         "٣ آذار ٢٠٢٤م، تاريخ النشر", (2024, 2024), "شهادة عن أسواق الحرف في أريحا سنة ٢٠٢٤",
         TRADES, MARKETS, MARKETS, "reference",
         "حسام محمد، القدس العربي، مدينة أريحا السورية عروس المصايف والمدافن المحفورة في الصخور، الملف ص١٩",
         "S434", "S142 S143", "L01", "G15", "", "تاريخ نشر المقابلة",
         "indirect", "قُرئ قسم المهن التاريخية ونُسب الوصف إلى صاحبه في المقابلة."),
        ("S435", "C420", "T360", "modern", "قرائن تعيين موضع الجامع الكبير",
         "عنوان معاصر، تاريخ الإدراج غير مبيّن", None, "رمز العنوان المعاصر للجامع الكبير في أريحا",
         DIRECTORY, MOSQUE_DIRECTORY, MOSQUE_DIRECTORY, "geography",
         "دليل سيريا أون، قسم الموقع الجغرافي، الرمز المكاني RJ76+5F2",
         "S435", "S142 S429", "L31", "G10 G15", "", "تاريخ الإدراج غير مبيّن",
         "indirect", "قُرئ الرمز وقوبلت خليته بمركز علامة المسح. الاستناد إلى العنوان المكاني وحده."),
    ])
    next(source for source in data["sources"] if source["id"] == "S432")["accessCode"] = "partial"
    add_comparisons(data, survey_url)
    add_article_entries(data, [
        ("ancient", MEGARA, "S430", "witnesses.html#W23", "موضع Megara في قراءة كوهين"),
        ("medieval", RUGIA, "S431", "witnesses.html#W74", "وصف Rugia عند وليم الصوري"),
        ("ottoman", BATHS + " " + TALAT, "S429 S432", "archive-access.html#A37", "رقم حفظ مخطوط تعطير النادي"),
        ("modern", RESTORATION + " " + SURVEY, "S433 S429", "witnesses.html#W65", "أزقة الجامع ومعالم مسح البلدة"),
        ("contemporary", TRADES, "S434", "timeline.html#T359", "شهادة مطبوعة عن أسواق الحرف"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("urban-survey-and-talat-reviews.json"))


def add_urban_places(data, registration, survey_url):
    places = {row["id"]: row for row in data["places"]}
    survey_rows = {row["number"]: row for row in data["urbanSurvey"]}
    for site in registration["sites"]:
        label = site["figureLabel"]
        place_id = SURVEY_PLACE_IDS[label]
        row = survey_rows[label]
        row["placeId"] = place_id
        if label in KHAN_IDS:
            continue
        coordinates = dict(
            **site["location"], coordSource="S429", coordURL=survey_url, coordPrecision=4, focusZoom=135,
            coordState="مركز تقريبي للعلامة في الشكل ٥ بعد مطابقة الرسم",
        )
        if place_id in places:
            places[place_id].update(coordinates)
            continue
        data["places"].append(dict(
            id=place_id, name=site["name"], **coordinates, kind="candidate", state="inferred",
            period="موضع في مسح البلدة القديمة المنشور سنة ٢٠٢٢",
            description=f"العلامة رقم {label} في الشكل ٥. {row['note']}",
            refs="S142", claims="C142", gaps="G10 G15", aliases=site["name"] + " أريحا القديمة",
        ))
    places["L22"]["description"] = BATHS
    places["L22"]["refs"] += " S429"
    places["L22"]["claims"] += " C414"
    places["L37"]["description"] += " تظهر نقطة الحمام الصغير في بطاقة L53."
    places["L37"]["refs"] += " S429"
    places["L37"]["claims"] += " C414"


def add_comparisons(data, survey_url):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    survey = comparisons["W65"]
    survey.update(title="مطابقة معالم البلدة القديمة على رسم المسح المعماري",
                  question="أين تقع مراكز العلامات ١–١٥ على رسم المسح بعد مطابقته بالصورة المرجعية؟")
    survey["finding"] += " " + SURVEY + " " + DIRECTORY + " " + BATHS
    survey["direct"].update({"S429": survey_url, "S435": MOSQUE_DIRECTORY})
    survey["links"].extend([
        ("map.html#L31", "الجامع الكبير"), ("map.html#L53", "الحمام الصغير"),
        ("map.html#L56", "الزاوية البيانية"), ("map.html#L61", "ساحة السوق القديمة"),
        ("evidence.html#urban-survey", "جدول المعالم ومصادرها"),
    ])
    survey["sides"].extend([
        ("S429", "الشكل ٥ والجدول ١، العلامات ١–١٢", "مراكز علامات مستخرجة من المسح",
         "ثلاثة مساجد وثلاثة حمامات وثلاث زوايا وثلاث ساحات.", "حدود المباني تحتاج إلى مسح مستقل."),
        ("S435", "خانة العنوان المكاني، RJ76+5F2", "قرينة عنوان معاصر",
         "يبعد مركز الخلية نحو أربعة أمتار عن مركز علامة المسح قبل التقريب.", "استُخدم العنوان الجغرافي وحده."),
    ])
    comparisons["W19"]["links"].append(("map.html#L31", "موضع الجامع في الأطلس"))
    for key, finding, source, url, side in [
        ("W23", MEGARA, "S430", COHEN, ("ص١١٩–١٢٠، الحاشية ٣", "قراءة في دراسة حديثة",
         "يقترح صلة محتملة بـMagarataricha أو صياغة يونانية لاسم Ma’ara.", "موضع Megara السورية قيد التحقيق.")),
        ("W30", TALAT, "S432", TALAT_POST, ("إحالة إلى ٧/ب، تاريخ – طلعت 2083", "رقم حفظ منقول",
         "تسمّي الإحالة محمد نوري مؤلفًا وتعيّن رقمًا لطلب النسخة.", "تحتاج المطابقة إلى بطاقة الدار وصورة الورقة.")),
        ("W74", RUGIA, "S431", WILLIAM, ("الكتاب السابع، الفصل ١١", "رواية لاتينية لاحقة",
         "يصف Rugia في سياق الاجتماع بأنها بين أنطاكية والمعرة تقريبًا.", "يُقرأ الوصف في ضوء مصادره الأقدم.")),
    ]:
        comparison = comparisons[key]
        comparison["finding"] += " " + finding
        comparison.setdefault("direct", {})[source] = url
        comparison["sides"].append((source, *side))
    comparisons["W30"]["links"].append(("archive-access.html#A37", "طلب مخطوط تعطير النادي"))
