"""Collate the Qminas plan, travel landmarks, and dated administrative records."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from historical_names_and_road_records import JUNDI_BOOK
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from qminas_and_road_witnesses import HAMA_SHEET, QAZWINI_BOOK, QAZWINI_PAGE
from yearbook_series_and_survey_records import REVIEW_DATE


MAEDA_BOOK = "https://www.jstage.jst.go.jp/article/orient/57/0/57_79/_article/-char/en"
MAEDA_PLAN = "https://www.jstage.jst.go.jp/article/orient/57/0/57_79/_pdf/-char/en#page=3"
MAEDA_SECTIONS = MAEDA_PLAN.replace("#page=3", "#page=4")
OROUM_PAGE = QAZWINI_PAGE.replace("#page=268", "#page=331")
EFE_THESIS = "https://eski.atauni.edu.tr/yuklemeler/ebf93751a5bb2536049d9e37c2ccd63a.pdf"
EFE_RIHA = EFE_THESIS + "#page=141"
EFE_REFERENCE = EFE_THESIS + "#page=143"
JUNDI_SPRING = "https://mc.dlib.nyu.edu/files/books/columbia_aco001565/columbia_aco001565_lo.pdf#page=437"
JUNDI_HERMAS = JUNDI_SPRING.replace("#page=437", "#page=439")
ROAD_OCTOBER = "https://sana.sy/reports/2614437/"
OROUM_ANNOUNCEMENT = "https://t.me/MOPWAH/2014"

PLAN_FINDING = (
    "يضع الشكل ٢ عند أوسامو مايدا مربعات حفر ١٩٨١ عند الحافة الشمالية لقرية قميناس، "
    "على منحدر إلى وادي ريحا، وتلّ دينيت على الضفة المقابلة بحسب النص. "
    "يصف التقرير موضع الحفر بأرض زراعية غير مرتفعة عن محيطها على هيئة تلّ. "
    "وتُظهر قطاعات الشكل ٤ مستوىً أدنى بلا فخار ومستوىً أعلى يحويه."
)
PLAN_COMPARISON = (
    "تقع مربعات حفر ١٩٨١ عند الحافة الشمالية من القرية في مخطط مايدا. "
    "ويقع رسم Tell Qmînâs إلى الجنوب الغربي من علامة القرية في لوحة ١٩٤٣. "
    "الاختلاف في الاتجاه قرينة على اختلاف الموضعين؛ ويحتاج تثبيت موضع اسم التل القديم إلى مقابلة حدود القرية وقت المسح."
)
OROUM_FINDING = (
    "يحمل المدخل في طبعة وُستنفلد «أورم الجوز»، وفيه وصف مبنى وثلاثة ألواح حجرية. "
    "وتقرأ الطبعة في خبر اللوح القبلي «ثلاثمائة وعشرين» من ظهور المسيح، "
    "بينما يورد ياقوت ٣٢٨. تثبت المقابلة اختلاف الرقم في روايتَي النص."
)
HAT_FINDING = (
    "ينقل أيدن أفه رسالةً مؤرخة في ٨ تشرين الأول ١٨٢٩، يذكر فيها متسلّم حلب علي بك أقضية الشغور "
    "وإدلب وريحا، وقلعة المضيق. يرد اسم ريحا ضمن أسماء الأقضية في المقتطف، "
    "وتعيّن الحاشية ٤٦٧ رقم الوثيقة HAT 1232/48006-G."
)
SPRING_FINDING = (
    "يسمّي الجندي عين آسية أيضًا «عين الآسي» في كلام الأهالي ويصفها شمال غربي معرة النعمان قرب المحيا. "
    "وفي وصف الهرماس يضع عندها موضع التقاء السيل بمياه وادي المحيا. "
    "وتُقرأ مع وصفه لطريق المعرة–أريحا الذي يمرّ من شمال العين. هذه أوصاف نسبية في رواية الجندي."
)
OCTOBER_FINDING = (
    "نقلت سانا في ٢٢ تشرين الأول ٢٠٢٦ عن مدير المؤسسة العامة للمواصلات الطرقية أن مشروع إدلب–أريحا "
    "يتضمن مسارًا جديدًا بطول ١٠٫٣ كم وبعرض ٢٥٫٥ مترًا، وتوسعة إلى ٢٢ مترًا داخل المسطومة. "
    "وذكر في التقرير نفسه إنجاز ٩٤٪ لطريق أورم الجوز–كفرنبل بطول مدوّن قدره ٢٢ كم."
)
OROUM_ROAD_FINDING = (
    "أعلنت وزارة الأشغال العامة والإسكان في ٢٦ تشرين الأول ٢٠٢٦ إنجاز تأهيل طريق كفرنبل–أورم الجوز "
    "بطول ٢٣ كم بحسب إعلانها. وقبل ذلك بأربعة أيام نقلت سانا عن مؤسسة المواصلات الطرقية "
    "نسبة إنجاز بلغت ٩٤٪ وطولًا مدوّنًا قدره ٢٢ كم. تُنسب الأرقام إلى مصدريها وتاريخَي نشرهما."
)


def add_excavation_and_route_witnesses(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S625", "C611", "T550", "ancient", "تعيين موقع حفريات قميناس وطبقاتها",
         "العصر الحجري الحديث؛ موسم الحفر ١٩٨١م", (None, None),
         "مخطط مربعات حفر قميناس وقطاعاتها", PLAN_FINDING,
         MAEDA_BOOK, MAEDA_PLAN, "study",
         "أوسامو مايدا، Orient، ج٥٧، ٢٠٢٢، ص٨١–٨٢، الشكلان ٢ و٤، الملف ص٣–٤.",
         "S472", "S472 S617 S621", "L64 L63", "G15", "", "الفترة الأثرية بحسب التقرير",
         "verified", "قوبل اتجاه المنحدر ومربعات الحفر بالشكل ٢، والمستويان الأثريان بالشكل ٤."),
        ("S626", "C612", "T551", "medieval", "روايات ألواح أورم الجوز في كتب البلدان",
         "القرن الثالث عشر، عصر المؤلف", (1203, 1283),
         "اللوح القبلي في مادة أورم الجوز في طبعة آثار البلاد", OROUM_FINDING,
         QAZWINI_BOOK, OROUM_PAGE, "edition",
         "القزويني، آثار البلاد وأخبار العباد، طبعة وُستنفلد، غوتنغن ١٨٤٨، ص١٠٢، الملف ص٣٣١.",
         "S394", "S394 S177", "L34", "G10 G15", "", "عصر المؤلف",
         "verified", "قُرئ اسم أورم الجوز والعدد مكتوبًا بالحروف في صورة طبعة ١٨٤٨."),
        ("S627", "C613", "T552", "late", "أقضية ولاية حلب في المراسلات العثمانية",
         "٨ تشرين الأول ١٨٢٩م، تاريخ الرسالة", (1829, 1829),
         "قضاء ريحا في رسالة متسلّم حلب علي بك", HAT_FINDING,
         EFE_THESIS, EFE_RIHA, "study",
         "أيدن أفه، Antakya ve Çevresi Türkmenleri، جامعة أتاتورك، ٢٠١٢، ص١٢٥–١٢٧، الملف ص١٤١–١٤٣، حاشية ٤٦٧.",
         "S627", "S491 S546", "L01", "G04 G06 G15", "", "تاريخ المراسلة بحسب التفريغ",
         "indirect", "قوبل مقتطف الرسالة بالحاشية المثبتة لرقم الحفظ في الدراسة. صورة الوثيقة قيد الوصول."),
        ("S628", "C614", "T553", "modern", "معالم طريق المعرة–أريحا في التاريخ المحلي",
         "١٩٦٣م، نشر طبعة تاريخ معرة النعمان", (1963, 1963),
         "عين آسية ووادي المحيا في وصف طريق أريحا", SPRING_FINDING,
         JUNDI_BOOK, JUNDI_SPRING, "edition",
         "محمد سليم الجندي، تاريخ معرة النعمان، ج١ ص٣٣ و٣١٣ و٤٢٣–٤٢٥، الملف ص٤٧ و٣٢٧ و٤٣٧–٤٣٩.",
         "S171", "S614 S622", "L01", "G15", "", "تاريخ نشر الكتاب",
         "verified", "قُرئت تسمية العين ووصف المحيا والهرماس من صور ص٤٢٣ و٤٢٥ وقوبلا بخبر الطريق."),
        ("S629", "C615", "T554", "modern", "تعريف المقاطع التي تناولتها مشاريع تأهيل الطرق",
         "٢٢ تشرين الأول ٢٠٢٦م، نشر التصريح", (2026, 2026),
         "عرض طريق إدلب–أريحا عند المسطومة وحصيلة تأهيل طريق أورم الجوز", OCTOBER_FINDING,
         ROAD_OCTOBER, ROAD_OCTOBER, "reference",
         "سانا، «من دمشق للمحافظات»، ٢٢ تشرين الأول ٢٠٢٦، فقرة إدلب والطرق المركزية.",
         "S629", "S624 S623", "L01 L30 L34", "G15", "", "تاريخ التصريح المنشور",
         "verified", "قُرئت حدود الوصف في التقرير المؤرخ ونُسبت الأبعاد ونسبة الإنجاز إلى الإفادة."),
        ("S630", "C616", "T555", "modern", "الربط الخدمي بين أورم الجوز وقرى جبل الزاوية",
         "٢٦ تشرين الأول ٢٠٢٦م، تاريخ الإعلان", (2026, 2026),
         "إعلان إنجاز تأهيل طريق كفرنبل–أورم الجوز", OROUM_ROAD_FINDING,
         OROUM_ANNOUNCEMENT, OROUM_ANNOUNCEMENT, "reference",
         "وزارة الأشغال العامة والإسكان، منشور ٢٠١٤ في القناة العامة، ٢٦ تشرين الأول ٢٠٢٦.",
         "S630", "S629", "L34", "G15", "", "تاريخ إعلان الإنجاز",
         "verified", "قُرئت تسمية الطريق وطوله وتوقيت المنشور من الإعلان الوزاري العام."),
    ])
    add_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", PLAN_FINDING + " " + PLAN_COMPARISON, "S625",
         "witnesses.html#W122", "مخطط قميناس ومقابلته بلوحة ١٩٤٣"),
        ("medieval", OROUM_FINDING, "S626", "evidence.html#D172", "صورة رواية اللوح القبلي في أورم الجوز"),
        ("ottoman", HAT_FINDING, "S627", "archive-access.html#A51", "رسالة متسلّم حلب عن قضاء ريحا"),
        ("modern", SPRING_FINDING, "S628", "evidence.html#D174", "عين آسية والهرماس على طريق أريحا"),
        ("contemporary", OCTOBER_FINDING + " " + OROUM_ROAD_FINDING, "S629 S630",
         "witnesses.html#W125", "تصريح تشرين الأول وإعلان أورم الجوز"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("excavation-and-route-reviews.json"))


def add_evidence(data):
    data["evidence"].extend([
        dict(id="D171", category="printed-book", title="المخطط الطبوغرافي لحفريات قميناس سنة ١٩٨١",
             detail=PLAN_FINDING + " " + PLAN_COMPARISON, refs="S625 S472 S621 S617",
             period="موسم ١٩٨١م؛ مواد العصر الحجري الحديث",
             locator="Orient، ج٥٧، ص٨١ الشكل ٢ للطبوغرافيا؛ ص٨٢ الشكل ٤ للقطاعات.",
             url=MAEDA_PLAN, state="linked-scan",
             limit="المخطط يحدد النطاق النسبي لموسم الحفر؛ تثبيت اسم التل في لوحة ١٩٤٣ يحتاج إلى معايرة حدود القرية القديمة.",
             rights="رابط إلى أشكال الدراسة في نشر مجلة Orient."),
        dict(id="D172", category="printed-book", title="صورة مدخل أورم الجوز في طبعة آثار البلاد",
             detail=OROUM_FINDING, refs="S626 S394 S177", period="القرن الثالث عشر، عصر المؤلف",
             locator="طبعة غوتنغن ١٨٤٨، ص١٠٢، الملف ص٣٣١؛ مدخل أورم الجوز بعد أنطرطوس.",
             url=OROUM_PAGE, state="linked-scan",
             limit="الأرقام من روايتَي مؤلفين؛ تؤخذ قراءة النقش وتأريخه من الحجر أو من نشر أثري له عند العثور عليه.",
             rights="رابط إلى الطبعة المصوّرة لدى أرشيف الإنترنت."),
        dict(id="D173", category="transcription", title="ذكر قضاء ريحا في تفريغ رسالة علي بك",
             detail=HAT_FINDING, refs="S627 S491 S546", period="٨ تشرين الأول ١٨٢٩م",
             locator="أيدن أفه، ص١٢٥، آخر فقرة؛ رقم HAT 1232/48006-G في حاشية ص١٢٧.",
             url=EFE_RIHA, state="text-only",
             limit="الاسم الإداري من المقتطف المنشور؛ نطاق القضاء التفصيلي وأسماء القرى يحتاجان إلى سجلات تكميلية.",
             rights="رابط إلى الدراسة الجامعية المنشورة."),
        dict(id="D174", category="printed-book", title="عين آسية في فصل مياه معرة النعمان",
             detail=SPRING_FINDING, refs="S628 S614 S622", period="١٩٦٣م، سنة نشر الطبعة",
             locator="ج١ ص٤٢٣، الملف ص٤٣٧؛ وصف مجرى الهرماس في ص٤٢٥، الملف ص٤٣٩.",
             url=JUNDI_SPRING, state="linked-scan",
             limit="أوصاف موضعية في الكتاب؛ تعيين النقطة على الخرائط التاريخية يحتاج إلى مقابلة مستقلة.",
             rights="رابط إلى نسخة جامعة كولومبيا في المجموعات العربية على الإنترنت."),
    ])


def add_comparisons(data):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    comparisons["W122"]["finding"] += " " + PLAN_COMPARISON
    comparisons["W122"]["direct"]["S625"] = MAEDA_PLAN
    comparisons["W122"]["links"].extend([
        ("evidence.html#D171", "مخطط حفر قميناس"),
        (MAEDA_SECTIONS, "قطاعات المربعات في الشكل ٤"),
    ])
    comparisons["W122"]["sides"].append((
        "S625", "تقرير مايدا، ص٨١–٨٢، الشكلان ٢ و٤", "مخطط تنقيب وقطاعات أثرية",
        "يعيّن الحافة الشمالية من قميناس لموسم ١٩٨١.", "يقابل اتجاه موضع الحفر برسم التل في لوحة ١٩٤٣.",
    ))
    comparisons["W78"]["links"].append(("witnesses.html#W122", "مقابلة مخطط الحفر بلوحة ١٩٤٣"))
    comparisons["W24"]["links"].append(("evidence.html#D172", "صورة نص أورم الجوز في طبعة ١٨٤٨"))
    comparisons["W123"]["finding"] += " " + SPRING_FINDING
    comparisons["W123"]["direct"]["S628"] = JUNDI_SPRING
    comparisons["W123"]["links"].extend([
        ("evidence.html#D174", "وصف عين آسية"),
        (JUNDI_HERMAS, "اجتماع الهرماس ووادي المحيا"),
    ])
    comparisons["W123"]["sides"].append((
        "S628", "تاريخ معرة النعمان، ج١ ص٤٢٣ و٤٢٥", "وصف جغرافي محلي",
        "يسمّي العين بصيغتين ويضعها مقابل المحيا.", "يصف اتصال الواديين عندها.",
    ))
    comparisons["W124"]["links"].append(("witnesses.html#W125", "تقارير تشرين الأول عن محورَي أريحا"))
    data["comparisons"].append(dict(
        id="W125", title="تأهيل طريق كفرنبل–أورم الجوز في تقرير تشرين الأول وإعلان الإنجاز",
        question="ما حالة المشروع وطول الطريق كما وردا في كل إعلان؟",
        finding=OROUM_ROAD_FINDING,
        direct={"S629": ROAD_OCTOBER, "S630": OROUM_ANNOUNCEMENT},
        links=[("timeline.html#T554", "تصريح مؤسسة المواصلات"), ("timeline.html#T555", "إعلان وزارة الأشغال"),
               ("witnesses.html#W124", "مقارنة مراحل تأهيل طريق إدلب–أريحا")],
        sides=[
            ("S629", "سانا، ٢٢ تشرين الأول ٢٠٢٦، فقرة طرق إدلب", "تصريح منشور",
             "ورد طول ٢٢ كم ونسبة ٩٤٪.", "حصيلة مؤرخة في سياق متابعة عدة محاور."),
            ("S630", "وزارة الأشغال، ٢٦ تشرين الأول ٢٠٢٦", "إعلان الجهة الرسمية",
             "ورد إنجاز التأهيل بطول ٢٣ كم.", "الطول بحسب وصف الإعلان."),
        ],
    ))
