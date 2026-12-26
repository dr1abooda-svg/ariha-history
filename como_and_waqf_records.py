"""Collate the Como epitaph, a Mamluk waqf lead, and local records."""

from pathlib import Path

from ariha_admin_1952 import DIRECTORY_PDF
from comparative_editions_and_local_records import add_cited_entries
from dating_research import TD397_TEXT
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from qminas_and_istamak_witnesses import DUSSAUD_QMINAS, QMINAS_GAZETTEER, QMINAS_REGISTER
from yearbook_series_and_survey_records import REVIEW_DATE


KAIBEL_BOOK = "https://archive.org/details/bub_gb_WNFOCQoUpq4C"
KAIBEL_PAGE = "https://archive.org/download/bub_gb_WNFOCQoUpq4C/bub_gb_WNFOCQoUpq4C.pdf#page=595"
KAIBEL_COLUMBIA = (
    "https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/"
    "ldpd_6873760_000/pages/ldpd_6873760_000_00000599.html"
)
WAQF_STUDY = "https://bonndoc.ulb.uni-bonn.de/xmlui/bitstream/handle/20.500.11811/13099/bup_ms_29.pdf?isAllowed=y&sequence=1"
WAQF_DEED_REF = WAQF_STUDY + "#page=179"
WAQF_SYRIA = WAQF_STUDY + "#page=181"
WAQF_PLAN = "https://digitalcollections.aucegypt.edu/digital/collection/p15795coll35/id/113/"
WAQF_CAIRO = "https://www.archnet.org/sites/2233"
FAKRU_ORIGINAL = TD397_IMAGE + "#page=99"
FAKRU_TEXT = TD397_TEXT + "#page=373"
QINAS_DIRECTORY = DIRECTORY_PDF + "#page=165"
MASTUMA_DIRECTORY = DIRECTORY_PDF + "#page=162"
MISSING_SANA = "https://sana.sy/locals/2558253/"
MISSING_ARCHIVE = "https://syrianmemory.org/daily-events/event/6aaceec552662e5606267668"


EPITAPH = (
    "نشر غيورغ كايبل نقشًا جنائزيًا يونانيًا مؤرخًا بسنة ٤٠١م في مجموعة النقوش اليونانية، ج١٤، رقم ٢٣٠٠. "
    "ويذكر العثور على اللوح الرخامي بكنيسة سان كاربوفورو في كومو الإيطالية سنة ١٨٦٤. "
    "تورد حواشيه قراءة بيراغي لاسم قرية في إقليم أفاميا بصيغة Ἀκεμενείους، "
    "ويشير كايبل إلى صعوبة القراءة بسبب تآكل الحجر ويضع علامة استفهام عند الاسم في قراءته. "
    "مقابلة القرية بقميناس ترجيح جغرافي عند دوسو."
)
WAQF = (
    "يُحيل دايسوكي إيغاراشي إلى حجة وقف الأمير قانباي قرا الرماح، «قديم ١٠١٩» لدى وزارة الأوقاف في القاهرة. "
    "ويذكر تخصيص أعيان لصيانة مدرسته قرب القلعة في وقف ٩٢٠هـ / ١٥١٤م، كما يذكر حصة قرية سورية خُصصت "
    "لذرية ابنته. ويُثبت تحرير ٣٩٧ حصة لأوقاف المدرسة في أقميناس. "
    "تعيين اسم القرية المذكورة في الحجة ومقارنة مصرف الحصتين يحتاجان إلى صور الأعيان والشروط فيها."
)
FAKRU = (
    "يصف تحرير حلب ٣٩٧ قرية فقرو التابعة لشيزر بأنها وقف قانبك الرماح بتمامها في رأس القيد. "
    "ويسجّل حاصل مال الديموس ٣٬٠٠٠ آقجة، ويقيّد في بند مستقل رسومًا عرفية سنوية مقطوعة قدرها ١٬٠٠٠ آقجة "
    "للخاص الشاهي. يفيد فصل البندين عند مقارنة القيد بحصة الوقف الجزئية في أقميناس وبقيد كفر أنجد."
)
DIRECTORY = (
    "يورد دليل التقسيمات الإدارية لعام ١٩٥٢ «قيناس» في السطر ٣٠ من ناحية سراقب، قضاء إدلب، محافظة حلب. "
    "وفي الدليل نفسه تظهر المسطومة في السطر ٣٩ من ناحية أريحا. "
    "يرجّح تقارب الاسم والمواضع المجاورة أن «قيناس» هي قميناس؛ ويحتاج تثبيت الرسم الإداري وتاريخ تغيّر التبعية "
    "إلى قرار أو دليل موازٍ."
)
MISSING = (
    "أعلنت الهيئة الوطنية للمفقودين في ٢٠ آب ٢٠٢٦ استجابتها لبلاغ عن رفات بشرية عُثر عليها أثناء توسعة طريق "
    "أريحا–إدلب. وذكرت الهيئة أن فرقها وثّقت الرفات وانتشلتها بالتنسيق مع الجهات المعنية. "
    "يؤرّخ البيان للاستجابة الميدانية، وتظل هويات أصحاب الرفات وتاريخ الوفاة خارج نطاق المعلومات الواردة فيه."
)


def add_como_and_waqf_records(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S598", "C584", "T523", "ancient", "النقوش اليونانية وأسماء قرى أفاميا",
         "٤٠١م، تأريخ النقش في الطبعة", (401, 401), "نقش كومو اليوناني وإحالة Akemeneia",
         EPITAPH, KAIBEL_BOOK, KAIBEL_PAGE, "edition",
         "غيورغ كايبل، Inscriptiones Graecae XIV، ١٨٩٠، ص٥٤٦، رقم ٢٣٠٠، الملف ص٥٩٥.",
         "S598", "S592 S591", "L64", "G15", "", "تأريخ النقش في الطبعة",
         "verified", "قوبل رقم النقش ومنشؤه وتاريخه وقراءة بيراغي في حاشية الأسطر ٤–٥ بصورة الطبعة."),
        ("S599", "C585", "T524", "medieval", "الأوقاف في أواخر العصر المملوكي",
         "٩٢٠هـ / ١٥١٤م، تاريخ الوقف بحسب الدراسة", (1514, 1514), "حجة مدرسة قانباي الرماح في القاهرة",
         WAQF, WAQF_STUDY, WAQF_DEED_REF, "study",
         "دايسوكي إيغاراشي في Mamluk Descendants، ٢٠٢٢، ص١٧٨–١٨٠، الحاشية ١٩، الملف ص١٧٩–١٨١.",
         "S599", "S594 S580", "L64", "G07", "", "تاريخ الحجة في الدراسة",
         "verified", "قُرئت إحالة قديم ١٠١٩ ووصف الوقف والقرية السورية في الدراسة. صورة الحجة قيد الوصول."),
        ("S600", "C586", "T525", "early", "وقف الرماح في تحرير لواء حلب",
         "٩٤٣هـ / ١٥٣٦م، تاريخ التحرير", (1536, 1536), "وقف فقرو ورسومها للخاص الشاهي",
         FAKRU, TD397_IMAGE, FAKRU_ORIGINAL, "edition",
         "TD 397 ص٦٤٠ من الأصل، الملف المصوّر ص٩٩؛ التفريغ ص٣٦٥، الملف ص٣٧٣.",
         "S03", "S594 S580 S599", "", "G07 G08", "td397", "سنة التحرير",
         "verified", "قوبل رأس قيد فقرو والبندان الماليان بالصورة والتفريغ الرسمي."),
        ("S601", "C587", "T526", "modern", "تقسيمات قضاء إدلب",
         "١٩٥٢م، سنة نشر الدليل", (1952, 1952), "قيناس في ناحية سراقب والمسطومة في ناحية أريحا",
         DIRECTORY, DIRECTORY_PDF, QINAS_DIRECTORY, "edition",
         "التقسيمات الإدارية في الجمهورية السورية، ص١٥٩ القيد ٣٠، وص١٥٦ القيد ٣٩، الملف ص١٦٥ وص١٦٢.",
         "S508", "S595 S516", "L64 L30", "G15", "", "سنة نشر الدليل",
         "verified", "قوبل رسم الاسمين وترويستا الناحيتين في الدليل. مقابلة رسم قيناس بقميناس مرجحة."),
        ("S602", "C588", "T527", "modern", "توثيق المفقودين في محيط أريحا",
         "٢٠ آب ٢٠٢٦م، تاريخ الإعلان", (2026, 2026), "بلاغ الرفات على طريق أريحا–إدلب",
         MISSING, MISSING_SANA, MISSING_SANA, "reference",
         "سانا، ٢٠ آب ٢٠٢٦، نقلًا عن الهيئة الوطنية للمفقودين؛ الذاكرة السورية، SMI/D/225325.",
         "S602", "", "L01 L30", "G15", "", "تاريخ الإعلان",
         "verified", "قوبل تاريخ الإعلان ونطاق الاستجابة مع وصف بيان الهيئة في فهرس الذاكرة السورية."),
    ])
    add_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", EPITAPH, "S598", "evidence.html#D150", "طبعة نقش كومو اليوناني"),
        ("medieval", WAQF, "S599 S594", "archive-access.html#A48", "مرجع حجة مدرسة قانباي الرماح"),
        ("ottoman", FAKRU, "S600", "witnesses.html#W117", "مقابلة قيد فقرو بقيد أقميناس"),
        ("modern", DIRECTORY, "S601", "evidence.html#D152", "ناحيتا قيناس والمسطومة في دليل ١٩٥٢"),
        ("contemporary", MISSING, "S602", "evidence.html#D153", "إعلان الهيئة الوطنية للمفقودين في آب ٢٠٢٦"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("como-and-waqf-reviews.json"))


def add_evidence(data):
    entries = [
        ("D150", "printed-book", "نشر نقش كومو رقم ٢٣٠٠ في مجموعة كايبل", EPITAPH,
         "S598 S592", "٤٠١م، تاريخ النقش في الطبعة", "IG XIV ص٥٤٦، رقم ٢٣٠٠؛ الملف ص٥٩٥.",
         KAIBEL_PAGE, "الصورة لطبعة النقش. مقابلة اسم القرية بقميناس ترجيح عند دوسو."),
        ("D151", "manuscript", "قيد وقف فقرو في تحرير ٣٩٧", FAKRU,
         "S600 S594 S580", "٩٤٣هـ / ١٥٣٦م", "ص٦٤٠، الملف المصوّر ص٩٩، القيد الثالث على الصفحة اليمنى.",
         FAKRU_ORIGINAL, "وصف الوقف في رأس القيد يقرأ إلى جانب البند المستقل للرسوم العرفية."),
        ("D152", "printed-book", "سطر قيناس في ناحية سراقب بدليل ١٩٥٢", DIRECTORY,
         "S601 S508 S595", "١٩٥٢م، سنة النشر", "ص١٥٩، السطر ٣٠ في العمود الأيمن، الملف ص١٦٥.",
         QINAS_DIRECTORY, "قراءة الرسم «قيناس». تعيينها بقميناس مرجّح من سياق الأسماء."),
    ]
    for key, category, title, detail, refs, period, locator, url, limit in entries:
        data["evidence"].append(dict(
            id=key, category=category, title=title, detail=detail, refs=refs, period=period,
            locator=locator, url=url, state="linked-scan", limit=limit,
            rights="رابط إلى النسخة المصوّرة لدى الحافظ.",
        ))
    data["evidence"].append(dict(
        id="D153", category="printed-book", title="فهرسة بيان الهيئة الوطنية للمفقودين عن طريق أريحا–إدلب",
        detail=MISSING, refs="S602", period="٢٠ آب ٢٠٢٦م", locator="الذاكرة السورية، SMI/D/225325.",
        url=MISSING_ARCHIVE, state="text-only", limit="يصف بيان الهيئة الاستجابة الميدانية وقت صدوره.",
        rights="رابط إلى سجل البيان لدى الحافظ.",
    ))


def add_comparisons(data):
    existing = {row["id"]: row for row in data["comparisons"]}
    existing["W113"]["links"].append(("evidence.html#D150", "نشر نقش كومو عند كايبل"))
    existing["W114"]["links"].extend([
        ("witnesses.html#W117", "حجة مدرسة الرماح وقيد فقرو"),
        ("witnesses.html#W118", "قيناس في جدول ناحية سراقب سنة ١٩٥٢"),
    ])
    data["comparisons"].extend([
        dict(id="W116", title="قراءة اسم القرية في نقش كومو وعند دوسو",
             question="ما الذي يسنده نشر النقش، وأين يبدأ تعيين الموضع؟",
             finding=EPITAPH,
             direct={"S598": KAIBEL_PAGE, "S592": DUSSAUD_QMINAS},
             links=[(KAIBEL_COLUMBIA, "فهرسة الصفحة لدى مكتبات كولومبيا"),
                    ("witnesses.html#W113", "تعيينات الأديرة في المراسلات السريانية")],
             sides=[
                 ("S598", "IG XIV ص٥٤٦ رقم ٢٣٠٠", "نشر نقش",
                  "ذكر كايبل العثور على الرخام في كومو وتأريخه إلى ٤٠١م.",
                  "رسم اسم القرية في حاشية قراءة بيراغي، وكايبل يصرّح بصعوبة القراءة."),
                 ("S592", "الفصل الرابع، الفقرة ١٠٠ والحاشية ٢٢٩", "جغرافية تاريخية",
                  "رجّح دوسو قميناس للقرية الواردة في النقش.", "المطابقة مبنية على مقابلة الأسماء والموقع."),
                 ("S591", "تشالنكو، ج٣ ص٦٨–٦٩", "جدول النصوص السريانية",
                  "يورد كاكو QWMYS MNSʾ في جدول الأديرة.", "تعيين الدير بقميناس موضع اختلاف."),
             ]),
        dict(id="W117", title="وقف قانباي الرماح بين الحجة وتحرير حلب",
             question="أين ذُكرت المدرسة، وكيف فرّق الدفتر بين أوجه الإيراد؟",
             finding=WAQF + " " + FAKRU,
             direct={"S599": WAQF_DEED_REF, "S600": FAKRU_ORIGINAL, "S594": QMINAS_REGISTER},
             links=[("archive-access.html#A48", "مرجع الحجة وموضع البحث فيها"),
                    (FAKRU_TEXT, "التفريغ الرسمي لقيد فقرو"), (WAQF_CAIRO, "وصف مباني المدرسة عند القلعة")],
             sides=[
                 ("S599", "إيغاراشي، ص١٧٨–١٨٠، الحاشية ١٩", "دراسة حجة الوقف",
                  "يُعيّن مرجع الحجة ويذكر مدرسة في القاهرة وحصة من قرية سورية في شروط الانتفاع.",
                  "تحتاج تسمية الحصة السورية في الحجة إلى صورة أصلها."),
                 ("S600", "TD 397 ص٦٤٠، الملف ص٩٩", "قيد فقرو",
                  "يصف الوقف بتمامه ويقيّد للخاص الشاهي رسومًا عرفية في بند مستقل.",
                  "القيد يخص فقرو التابعة لشيزر ويصلح للمقارنة المالية."),
                 ("S594", "TD 397 ص٧١٨–٧١٩، الملف ص٦٠", "قيد أقميناس",
                  "يحدد حصة لوقف مدرسة قانباي الرماح بمصر وحصة للميري.",
                  "الحصص من قيد ١٥٣٦م وتفاصيلها في صورة الدفتر."),
             ]),
        dict(id="W118", title="قميناس وقيناس في دليلَي المواضع والتقسيمات",
             question="كيف تغيّر رسم الاسم والعنوان الإداري بين الأدلة؟",
             finding=DIRECTORY,
             direct={"S595": QMINAS_GAZETTEER, "S601": QINAS_DIRECTORY},
             links=[(MASTUMA_DIRECTORY, "سطر المسطومة في ناحية أريحا"),
                    ("witnesses.html#W114", "أقميناس في معجم البلدان والتحرير")],
             sides=[
                 ("S595", "دليل ١٩٤٥، ص١٥٣", "دليل مواضع",
                  "وردت Qminâs في قضاء إدلب I.2.", "الدليل يورد مرجعًا شبكيًا وعددًا في خانة السكان."),
                 ("S601", "دليل ١٩٥٢، ص١٥٩ رقم ٣٠", "دليل إداري",
                  "وردت قيناس في قائمة ناحية سراقب.", "مطابقة الاسم بقميناس مرجحة."),
                 ("S516", "جدول تعداد ٢٠٠٤، مركز إدلب", "جدول تعداد",
                  "أدرج الجدول قميناس تحت مركز إدلب.", "يصف الجدول التقسيم المعتمد في سنة التعداد."),
             ]),
    ])
