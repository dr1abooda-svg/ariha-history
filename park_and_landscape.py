"""Connect the park map, historical landscape, and regional documentary evidence."""

from pathlib import Path
from urllib.parse import quote, urlencode

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


NAVIGATOR = "https://whc.unesco.org/en/wh-gis"
PARK_MAP = "https://www.arcgis.com/apps/mapviewer/index.html?" + urlencode({
    "webmap": "07232f2dce9e4b40a06eba8998122c88", "center": "36.7045,35.7315", "level": 14,
})
LAYER_ITEM = "https://www.arcgis.com/home/item.html?id=0eb76eed88bf40a3bb76018fbd5f1fce"
PARK_RECORD = (
    "https://services6.arcgis.com/eMd5K6XXEvJETxfQ/arcgis/rest/services/"
    "prd_whc_sites_dossiers_elements_v2_view/FeatureServer/1/query?"
) + urlencode({
    "where": "element_serial_number='1348-005'",
    "outFields": "OBJECTID,element_serial_number,element_name_en,element_CoreArea,element_BufferArea",
    "returnGeometry": "false",
    "f": "pjson",
})
LIST_MAPS = "https://whc.unesco.org/en/list/1348/maps/"
FIELDS = (
    "https://www.researchgate.net/publication/371656613_The_Preservation_of_the_Agricultural_Land_Divisions"
    "_in_the_Limestone_Massif_of_Northern_Syria_during_the_Roman_and_Byzantine_Eras"
)
QALANISI = "https://upload.wikimedia.org/wikisource/ar/a/ac/" + quote("تاريخ_ابن_القلانسي.pdf")
SIBT = "https://s2.ketabonline.com/uploads/2020/04/2689361849082254640.pdf#page=143"
VENZKE = "https://dergipark.org.tr/tr/download/article-file/112516#page=17"
DECISION = "https://whc.unesco.org/en/decisions/?id_decision=9007"
ASSESSMENT = "https://whc.unesco.org/document/226088#page=40"
PARK_SECTION = "ruweiha-park-boundary"

GEOMETRY = (
    "تعرض طبقة حدود المكوّنات في منصة اليونسكو رسمًا رقميًا للمتنزه الخامس، رقم 1348-005، "
    "في السجل 14039 من طبقة المضلّعات. يثبت حقل مساحة المكوّن ٥٣٠ هكتارًا، كما في جدول الإدراج. "
    "بلغ قياس مساحة الرسم المنشور نحو ٤٨٢ هكتارًا بإسقاط UTM 37N، ووافقه تقريبًا الحساب الكروي "
    "بإحداثيات WGS84. يخص القياس الرسم المتاح للعرض. يحتاج فرق المساحة إلى مقابلة خريطة الإدراج "
    "والقرار ٥٥/أ وملحقاته لتفسيره وتعيين حدود كل موقع داخل المتنزه."
)
AGRICULTURE = (
    "يقدّر مأمون عبد الكريم رقعة آثار تقسيمات الحقول القديمة بأكثر من ٢٥ كم² من الدانا جنوبًا إلى الرويحة شمالًا "
    "مرورًا بمحيط جرادة، بعد أن قدّر نطاق الآثار الظاهرة في قراءة الصور الجوية الأولى بأكثر من ٢٠ كم². "
    "اعتمد على جدران الحقول الحجرية والصور الجوية والرفع الطبوغرافي. يخص الرقمان آثار المشهد الزراعي "
    "عبر نطاق المسح. وتقيس مساحة ٥٣٠ هكتارًا (٥٫٣٠ كم²) كامل المكوّن المدرج بحسب السجل."
)
FIELD_MAPS = (
    "ينشر البحث مخطط المتنزه عن المديرية العامة للآثار والمتاحف في الشكل ٨، وصورة جوية مؤرخة بسنة ١٩٤٥ "
    "في الشكل ١١، ومخطط منطقة الرفع للبعثة السورية الفرنسية في الشكل ١٢. ويوثّق الشكل ١٧ ما رصده المؤلف "
    "من تضرر جدران الحقول في جرادة. تساعد هذه اللوحات في مقارنة امتداد الحقول بتغيّرات المشهد حول القريتين."
)
FLOOD = (
    "يذكر ابن القلانسي في حوادث سنة ٤٦٠هـ سماع رعد شديد في أيار، ثم سقوط برد وحدوث سيل حمل أشجارًا وصخورًا "
    "في وادي بني عليم. ويورد المؤرخ تقدير علو الماء بصيغة الرواية. يظهر خبر السيل بعد خبر زلزلة فلسطين "
    "في الباب السنوي نفسه. لكل منهما سياقه ووصفه في النص."
)
SHNAN = (
    "يعيّن سبط ابن العجمي موضع الرعدة في المعرة ويذكر وادي شنان وعينه وجبل بني عليم في خبر السيل. "
    "ويرد الوادي والعين أيضًا في تاريخ ابن الوردي. تقابل هذه الرواية خبر وادي بني عليم عند ابن القلانسي "
    "وتضيف أسماء محلية. تبقى مطابقة مجرى الوادي والعين على الأرض قيد البحث."
)
MEASURE = (
    "تنقل مارغريت فنزكه عن تحرير حلب ١٠٤٠، ص٩٧٢–٩٧٣، تقدير المقطوع في قرية جدرايا الجرز من ناحية "
    "سرمين، وفيه وحدة المكوك للقمح والشعير والمنّ لزيت الزيتون ومقدار صيفي بالآقجة. "
    "وفي ص٥٣٧ من تحرير ريحا يرد القنطار لكمية الزيت ويتلوه مقدار ٣٠٠ ثم حاصل ٣٦٬٠٠٠. "
    "تؤكد المقابلة ضرورة قراءة وحدة القياس وخانة القيمة حسب كل سطر. وتظل البارة تفسيرًا حسابيًا "
    "لمقدار ٣٠٠ في سطر ريحا، في انتظار قرينة على اسم الوحدة."
)
CONSERVATION = (
    "يورد تحليل الصون لسنة ٢٠٢٦ الرويحة وجرادة ضمن المواقع المتأثرة في متنزهات جبل الزاوية، "
    "ويصف مشروعًا للتوثيق وتثبيت البقايا بالتعاون مع المجتمعات المحلية. أخذ القرار 48 COM 7A.16 "
    "علمًا بالمشروع وطلب تقرير متابعة بحلول ١ شباط ٢٠٢٧، وأبقى القرى القديمة في شمال سورية "
    "على قائمة التراث العالمي المعرّض للخطر. تتعلق نتيجة القرار بالموقع التسلسلي كله، "
    "ويبقى إنجاز التدخلات في كل قرية مرتبطًا بتقارير المتابعة."
)


def add_park_and_landscape(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S714", "C697", "T636", "modern", "حدود متنزه الرويحة وجرادة",
         "٢٠٢٦م، سنة معاينة الطبقة", (2026, 2026), "رسم المتنزه الخامس وفرق المساحة في منصة اليونسكو",
         GEOMETRY, NAVIGATOR, PARK_RECORD, "catalog",
         "UNESCO Sites Navigator، طبقة حدود المكوّنات 1، المكوّن 1348-005، السجل 14039.",
         "S714", "S26 S660 S661", "L14 L66", "G15", "", "معاينة الطبقة العامة، الإدراج سنة ٢٠١١",
         "verified", "قوبل حقل المساحة في السجل بجدول الإدراج، وقيس الرسم الرقمي في UTM 37N وWGS84."),
        ("S715", "C698", "T637", "modern", "مسح الحقول القديمة وصورها",
         "٢٠٢٠م، سنة نشر البحث", (2020, 2020), "المتنزه والحقول القديمة في مسح مأمون عبد الكريم",
         AGRICULTURE + " " + FIELD_MAPS, FIELDS, FIELDS, "study",
         "مأمون عبد الكريم، Studia Eblaitica 6 (2020)، ص١١٥–١١٧ و١٢٩ و١٣٢–١٣٧، DOI 10.13173/STEBLA/2020/1/111.",
         "S715", "S154 S26 S714", "L14 L66", "G15", "", "سنة البحث، الصورة الجوية سنة ١٩٤٥",
         "verified", "قوبلت نتيجتا المسح بتعليقات مخطط المتنزه والصورة الجوية ومخطط الرفع."),
        ("S716", "C699", "T638", "medieval", "سيل وادي بني عليم",
         "أيار ٤٦٠هـ / ١٠٦٨م بحسب الحولية", (1068, 1068),
         "سيل وادي بني عليم في ذيل تاريخ دمشق", FLOOD,
         "https://dhadproject.org/books/ibn-qalanisi-tarikh-dimashq/12", QALANISI + "#page=95", "book",
         "ابن القلانسي، ذيل تاريخ دمشق، تحقيق هـ. ف. أمدروز، ١٩٠٨، ص٩٤–٩٥ (الملف ص٩٥–٩٦).",
         "S716", "S09 S114 S520", "L15", "G10 G15", "", "سنة الحادث في النص",
         "verified", "قوبل مطبوع ١٩٠٨ المصوّر بنص طبعة زكار المتاح، مع متابعة الفقرة إلى الصفحة التالية."),
        ("S717", "C700", "T639", "medieval", "وادي شنان وعينه في المصادر",
         "أيار ٤٦٠هـ / ١٠٦٨م بحسب الحولية", (1068, 1068),
         "سيل وادي شنان في كنوز الذهب ومقابلته بتاريخ ابن الوردي", SHNAN,
         "https://thahabi.org/book/1054/read/136", SIBT, "book",
         "سبط ابن العجمي، كنوز الذهب، ج١ ص١٣٦ (الملف ص١٤٣)، وابن الوردي، تاريخ ابن الوردي، ج١ ص٥٣.",
         "S114", "S716 S518 S520", "L15", "G10 G15", "", "سنة الحادث في النص",
         "verified", "قوبلت تسمية الوادي والعين في النصين بعبارة وادي بني عليم عند ابن القلانسي."),
        ("S718", "C701", "T640", "early", "مقاييس الزيت في تحرير حلب",
         "القرن السادس عشر، نطاق الشاهد", (1501, 1600), "المنّ والمكوك والقنطار في قيود متجاورة من لواء حلب",
         MEASURE, "https://dergipark.org.tr/tr/pub/oa/issue/10961", VENZKE, "study",
         "Margaret L. Venzke، The Ottoman Tahrir Defterleri and Agricultural Productivity، ١٩٩٧، ع١٧، ص١٦ ح٢٥ (الملف ص١٧).",
         "S718", "S01 S03 S04 S126", "L01", "G08", "", "تاريخ قيدي التحرير، نشر الدراسة ١٩٩٧",
         "indirect", "قُرئت الحاشية المنقولة عن تحرير ١٠٤٠ وقوبلت بصف ريحا في التفريغ الرسمي والأصل المصور."),
        ("S719", "C702", "T641", "modern", "حماية القرى القديمة في شمال سورية",
         "٢٠٢٦م، الدورة الثامنة والأربعون", (2026, 2026), "متابعة صون منتزهات جبل الزاوية في قرار 48 COM 7A.16",
         CONSERVATION, DECISION, DECISION, "reference",
         "لجنة التراث العالمي، القرار 48 COM 7A.16، البنود ٣–٥ و١٠–١١. تحليل المركز WHC/26/48.COM/7A ص٣٩–٤٠.",
         "S719", "S398 S548 S26 S715", "L14 L66", "G15", "", "سنة اعتماد القرار",
         "verified", "قُرئ نص القرار المعتمد وقوبل بموضع المشروع وذكر القريتين في تقرير الصون."),
    ])
    add_park_witnesses(data)
    add_article_entries(data, [
        ("ancient", AGRICULTURE + " " + FIELD_MAPS, "S715 S714", "map.html#" + PARK_SECTION, "المتنزه ومسح الحقول القديمة"),
        ("medieval", FLOOD + " " + SHNAN, "S716 S717", "witnesses.html#W153", "سيل وادي بني عليم وشاهد شنان"),
        ("ottoman", MEASURE, "S718", "witnesses.html#W154", "مقاييس الزيت في ريحا وسرمين"),
        ("modern", FIELD_MAPS, "S715", "evidence.html#D218", "صورة ١٩٤٥ ومخطط المسح"),
        ("contemporary", CONSERVATION, "S719", "map.html#" + PARK_SECTION, "متابعة صون الرويحة وجرادة في ٢٠٢٦"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path(__file__).with_name("park-and-landscape-reviews.json"))


def add_park_witnesses(data):
    data["evidence"].extend([
        dict(id="D217", category="original-map", title="منصة اليونسكو ورسم المتنزه الخامس",
             detail=GEOMETRY, refs="S714 S26 S660", period="٢٠٢٦م، المعاينة",
             locator="طبقة حدود المكوّنات 1، السجل 14039، رقم المكوّن 1348-005.",
             url=PARK_MAP, state="linked-scan",
             limit="رسم مرجعي للاستعراض. مطابقة حدوده الإدارية والقانونية تحتاج إلى وثائق الإدراج الأصلية.",
             rights="رابط إلى خريطة اليونسكو العامة وفق شروط الاستعمال لدى الحافظ."),
        dict(id="D218", category="original-map", title="المتنزه الخامس في مخطط الآثار وصورة جوية لسنة ١٩٤٥",
             detail=FIELD_MAPS, refs="S715 S154 S714", period="١٩٤٥م، تاريخ الصورة الجوية، ونشر ٢٠٢٠م",
             locator="Studia Eblaitica 6، ص١٢٩ و١٣٢ و١٣٣، الأشكال ٨ و١١ و١٢.",
             url=FIELDS, state="linked-scan",
             limit="تُقرأ حدود المتنزه في المخطط ونطاق المسح في لوحة البعثة بحسب عنوان كل شكل.",
             rights="رابط إلى الأشكال في دراسة المؤلف."),
        dict(id="D219", category="printed-book", title="خبر سيل وادي بني عليم في مطبوع أمدروز",
             detail=FLOOD, refs="S716 S717", period="٤٦٠هـ / ١٠٦٨م، الحولية",
             locator="ذيل تاريخ دمشق، ص٩٤–٩٥ (الملف ص٩٥–٩٦)، أسفل ص٩٤ وأول السطر من ص٩٥.",
             url=QALANISI + "#page=95", state="linked-scan",
             limit="تُروى أبعاد السيل بصيغة النقل. تعيين المجرى المعاصر يحتاج إلى قرائن جغرافية.",
             rights="رابط إلى صورة الطبعة المنشورة في ويكي مصدر."),
    ])
    boundaries = next(c for c in data["comparisons"] if c["id"] == "W133")
    boundaries["finding"] += " " + GEOMETRY
    boundaries["links"].append(("map.html#" + PARK_SECTION, "الرسم الرقمي ومقارنة مساحة المكوّن"))
    data["comparisons"].extend([
        dict(id="W152", title="مساحة إدراج الرويحة وجرادة ورسم الحد ونطاق الحقول",
             question="أي مساحة يصفها كل شاهد لحدود المتنزه أو للأراضي المحيطة؟",
             finding=GEOMETRY + " " + AGRICULTURE,
             direct={"S714": PARK_RECORD, "S26": LIST_MAPS, "S715": FIELDS},
             links=[("map.html#" + PARK_SECTION, "روابط الأطلس وخريطة اليونسكو"),
                    ("witnesses.html#W133", "مساحات القرار العربي والترجمة الفرنسية")],
             sides=[
                 ("S26", "جدول الإدراج، المكوّن 1348-005", "مساحة منشورة",
                  "٥٣٠ هكتارًا لكامل المكوّن المدرج.", "يتضمن الجدول نقطة مرجعية للمتنزه."),
                 ("S714", "منصة اليونسكو، السجل 14039", "رسم رقمي وحقل مساحة",
                  "حقل المساحة ٥٣٠ هكتارًا، وقياس الرسم نحو ٤٨٢ هكتارًا.", "فرق المساحة يحتاج إلى خريطة الإدراج."),
                 ("S715", "مأمون عبد الكريم، ص١١٥–١١٧ والأشكال ٨ و١١ و١٢", "مسح ميداني وصور",
                  "يتجاوز تقدير امتداد آثار تقسيمات الحقول ٢٥ كم² من الدانا إلى الرويحة.", "المساحة تقدير لآثار الحقول في إقليم المسح."),
             ]),
        dict(id="W153", title="وادي بني عليم ووادي شنان في خبر سيل ٤٦٠هـ",
             question="أي أسماء للموضع تذكرها روايات السيل وما طبيعة التقدير الوارد فيها؟",
             finding=FLOOD + " " + SHNAN, direct={"S716": QALANISI + "#page=95", "S717": SIBT},
             links=[("map.html#L15", "جبل بني عليم في الأطلس"),
                    ("https://khzanah.com/books/6624/text/ar/53", "الخبر في تاريخ ابن الوردي")],
             sides=[
                 ("S716", "ابن القلانسي، ص٩٤–٩٥", "مطبوع مصور",
                  "يذكر السيل في وادي بني عليم بعد رعد وبرد في أيار.", "وصف علو الماء من رواية نقلها المؤرخ."),
                 ("S717", "سبط ابن العجمي، ج١ ص١٣٦", "تاريخ محلي",
                  "يعيّن المعرة وجبل بني عليم ووادي شنان والعين.", "يحتاج تحديد مجرى السيل على الأرض إلى دليل جغرافي."),
             ]),
        dict(id="W154", title="وحدات الزيت في ريحا وسرمين في القرن السادس عشر",
             question="ماذا تفيد مقارنة سطر ريحا بقيد سرمين في تفسير مقدار الوحدة؟",
             finding=MEASURE, direct={"S718": VENZKE},
             links=[("claims.html#C67", "سطر زيت ريحا وحاصله"),
                    ("archive-access.html#A03", "موضع طلب صفحات تحرير ١٠٤٠")],
             sides=[
                 ("S03", "تحرير ٣٩٧، ص٥٣٧", "أصل مصوّر",
                  "٦٠ قنطارًا ثم ٣٠٠ في سطر الوحدة وحاصل ٣٦٬٠٠٠.", "اسم وحدة التسعير غير متعين."),
                 ("S718", "فنزكه، ص١٦ ح٢٥، نقلًا عن تحرير ١٠٤٠ ص٩٧٢–٩٧٣", "تحرير مجاور منقول",
                  "المنّ لزيت الزيتون، والمكوك للحبوب، والآقجة للمقدار الصيفي.", "وحدات أشير إليها صراحة في قيد سرمين."),
             ]),
    ])


def render_park_summary(escape, external, link, refs, section):
    body = "".join(f"<p>{escape(text)}</p>" for text in (GEOMETRY, AGRICULTURE, CONSERVATION))
    body += '<div class="action-row">' + "".join([
        external(PARK_MAP, "افتح خريطة اليونسكو للمتنزه"),
        external(PARK_RECORD, "بيانات المكوّن 1348-005"),
        link("witnesses.html#W152", "قارن المساحات", "button"),
        external(DECISION, "قرار الصون لعام ٢٠٢٦"),
    ]) + "</div>" + refs("S714 S715 S719")
    return section("متنزّه الرويحة وجرادة", body, PARK_SECTION)
