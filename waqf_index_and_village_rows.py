"""Connect the Cairo catalogue and village rows to the remaining archive gaps."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from inscription_research import SAL_BASE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


GATIER = "https://www.persee.fr/doc/topoi_1764-0733_2013_mel_12_1_2701"
GATIER_PAGE = (
    "https://www.academia.edu/30352268/La_christianisation_de_la_Syrie_lexemple_de_lAntioch%C3%A8ne"
    "#:~:text=Une%20exception%20est%20fournie"
)
AMIN_COPY = "https://archive.org/details/fah-qah"
AMIN_ENTRY = "https://archive.org/download/fah-qah/fahrist_text.pdf#page=112"
TD397_MAARBELLIT = TD397_IMAGE + "#page=132"
TD397_KAFR = TD397_IMAGE + "#page=131"
SAL1300 = SAL_BASE + "130000000013"
SAL1300_IDLIB = SAL1300 + "#page=36"
SAL1300_PERIOD = "١٣٠٠هـ / ١٨٨٢–١٨٨٣م، سنة النشرة"
MAP_SHEET = ("https://maps.lib.utexas.edu/maps/ams/syria_200k/"
             "txu-pclmaps-oclc-6634114-lattaquie-hama-ni-36-24-ni.jpg")
FOREST = "https://sana.sy/locals/2638798/"

SERGILLA = (
    "ينقل بيير لوي غاتييه نتيجة تنقيبات الكنيسة في سرجيلا، حيث ميّز الباحثون بازيليكا أولى "
    "من أواخر القرن الرابع أو أوائل الخامس، ثم مرحلة توسعة وإعادة بناء غيّرت المبنى. "
    "يوضح الشاهد سبب التمييز بين تأريخ البازيليكا الأولى وتأريخ البقايا الظاهرة التي نُسبت إلى القرن السادس."
)
WAQF_CATALOGUE = (
    "يورد محمد محمد أمين في مدخل ٣٥٢ من فهرسته رقم «٩٣٨ ق» لوقف السلطان المؤيد شيخ. "
    "وفي خانة التاريخ ٤ جمادى الآخرة و١٢ رجب ٨٢٣هـ. ويذكر الهامش أن أول النسخة المفهرسة مفقود "
    "وأن هناك نسخة خطية مؤرخة في ٨ تموز ١٩٠٩. يُطلب شاهدَا الحفظ عند متابعة البند ١١ "
    "الذي أحال إليه لوازو لتدقيق اسم قرية ريحا وحدود ما دخل في الوقف."
)
MAARBELLIT = (
    "يبدأ قيد معربليت في النصف الأيسر من صورة ص٥٧٥. عُيّنت عشرة أسطر اسمية حتى سطر الخلاصة، "
    "وأُضيفت قراءات أولية ليوسف وعلي وإبراهيم برقم السطر والموضع. يأتي حاصل القرية في أسفل القيد."
)
KAFR = (
    "يبدأ عنوان كفرلاتا في النصف الأيمن من ص٥٧٦ تحت تتمة القيد السابق. "
    "عُيّنت سبعة أسطر اسمية بعد عنوان القرية وقبل سطر الحاصل. "
    "وأضيفت قراءات أولية لمحمد وداود وخالد ويوسف. يبقى تحقيق الآباء ومقابلة الأسماء بالتحريرات الموازية مفتوحًا."
)
ADMINISTRATION = (
    "يبدأ قيد قضاء إدلب في أسفل ص٦٨ من سالنامة حلب لسنة ١٣٠٠هـ، ويسمي مصطفى أفندي نائبًا وأحمد أفندي مفتيًا. "
    "وفي آخر ص٦٩ يرد يحيى أفندي في خانة مدير ريحا قبل بداية قيد جسر الشغور. "
    "تؤرّخ الصفحة لورود الأسماء في النشرة، وتحتاج مدة كل تعيين إلى وثيقة التولية أو المباشرة."
)
GRID = (
    "قوبلت إحالتا دليل ١٩٤٥ إلى أريحا (٢٣٣–٤٢٩) وكفرلاتا (٢٣٥–٤٢٧) بالشبكة الحمراء على لوحة اللاذقية–حماة. "
    "توافق المربعان نطاق الرمزين المطبوعين ERÎHA وKafer Lâta. ويحدد مفتاح اللوحة أن المرجع المكوّن من ست خانات يُقرأ "
    "شرقًا ثم شمالًا إلى أقرب ١٬٠٠٠ متر. تتعلق المطابقة بموضع البلدة على اللوحة."
)
FOREST_DETAIL = (
    "أعلنت مديرية زراعة إدلب في ١٨ تشرين الثاني ٢٠٢٦ انطلاق حملة تشجير من حرش مصيبين شرق أريحا. "
    "وذكرت سانا هدفًا يقارب ٥٥٠ ألف غرسة موزعًا على مواقع عدة خلال ثلاثة أشهر. "
    "تورد لوحة اللاذقية–حماة اسم مصيبين (Msibîne) شرق أريحا، وتبقى حدود الحرش الحديث بحاجة إلى خريطة موضعية."
)


def add_waqf_index_and_village_rows(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S407", "C392", "T332", "ancient", "العمارة الكنسية", "أواخر القرن ٤م إلى القرن ٦م، مراحل البناء", (375, 599),
         "مرحلتان في بناء كنيسة سرجيلا", SERGILLA, GATIER, GATIER_PAGE, "study",
         "بيير لوي غاتييه، La christianisation de la Syrie، Topoi، الملحق ١٢، ٢٠١٣، ص٨٢، الحاشية ٦٨",
         "S407", "S68", "L32", "G15", "", "تأريخ أثري للمرحلتين",
         "verified", "قُرئ تفسير مرحلتَي التنقيب في ص٨٢، وتأريخ كل مرحلة من الدراسة."),
        ("S408", "C393", "T333", "medieval", "الأوقاف ووصف الوثائق", "٨٢٣هـ / ١٤٢٠م، التاريخان في الفهرس", (1420, 1420),
         "المدخل ٣٥٢ لوقف المؤيد شيخ والنسخة الخطية المؤرخة ١٩٠٩", WAQF_CATALOGUE,
         AMIN_COPY, AMIN_ENTRY, "catalog",
         "محمد محمد أمين، فهرست وثائق القاهرة، المعهد الفرنسي للآثار الشرقية، ١٩٨١، ص٩٦ المطبوعة، الملف ص١١٢، المدخل ٣٥٢ وهامشه",
         "S231", "S224 S230 S231 S112", "L01", "G07", "", "التاريخان كما في الفهرس",
         "verified", "قوبلت صورة رأس الجدول وسطر الباب والهامش. موضوع القرية يرد في إحالة لوازو إلى الحجة."),
        ("S409", "C394", "T334", "early", "أسماء قرى جبل بني عليم", "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "أسطر معربليت في تحرير حلب ٣٩٧", MAARBELLIT, TD397_IMAGE, TD397_MAARBELLIT, "edition",
         "تحرير حلب ٣٩٧، ص٥٧٥ المطبوعة، النصف الأيسر من ص١٣٢ في الجزء المصوّر",
         "S03", "S03 S27", "L04 L15", "G03", "td397", "سنة القيد",
         "inferred", "قُرئ عنوان القرية وفُهرست الأسطر. القراءات الاسمية أولية."),
        ("S410", "C395", "T335", "early", "أسماء قرى جبل بني عليم", "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "أسطر كفرلاتا في تحرير حلب ٣٩٧", KAFR, TD397_IMAGE, TD397_KAFR, "edition",
         "تحرير حلب ٣٩٧، ص٥٧٦ المطبوعة، النصف الأيمن من ص١٣١ في الجزء المصوّر",
         "S03", "S03 S27 S359", "L03 L15", "G03", "td397", "سنة القيد",
         "inferred", "عُيّن ابتداء القيد في وسط الصفحة وفُهرست الأسطر السبعة التابعة له."),
        ("S411", "C396", "T336", "late", "الإدارة والإفتاء", SAL1300_PERIOD, (1882, 1883),
         "يحيى أفندي مدير ريحا في سالنامة حلب ١٣٠٠هـ", ADMINISTRATION, SAL1300, SAL1300_IDLIB, "salname",
         "إسام D02458، العدد ١٣، ص٦٨–٦٩ المطبوعة، الملف ص٣٦",
         "S411", "S383 S388", "L01 L02", "G05 G06", "", "سنة النشرة",
         "verified", "قوبلت صفحة المقدمة ورأس قيد إدلب وذيله في صورة الصفحتين."),
        ("S412", "C397", "T337", "modern", "مطابقة خرائط المواضع", "١٩٤٣ و١٩٤٥م، تاريخا الطبعتين", (1943, 1945),
         "مطابقة مرجعَي أريحا وكفرلاتا مع شبكة اللوحة التاريخية", GRID, MAP_SHEET, MAP_SHEET, "reference",
         "لوحة Lattaquie–Hama، نيسان ١٩٤٣، القطاع الشمالي قرب خط ٤٣، ومفتاح Levant Grid أسفل اللوحة",
         "S109", "S109 S397 S402", "L01 L03", "G15", "", "تاريخا النشر",
         "verified", "قُرئ مفتاح اللوحة وأرقام الخطوط وقوبل موضعا الرمزَين بمربعي الدليل."),
        ("S413", "C398", "T338", "modern", "الحراج والبيئة المحلية", "١٨ تشرين الثاني ٢٠٢٦م", (2026, 2026),
         "انطلاق حملة تشجير إدلب من حرش مصيبين", FOREST_DETAIL, FOREST, FOREST, "reference",
         "سانا، ١٨ تشرين الثاني ٢٠٢٦، تصريح مديرية الزراعة ونقطة إطلاق الحملة",
         "S413", "S109", "L01", "G15", "", "تاريخ إطلاق الحملة بحسب التقرير",
         "verified", "قُرئ الخبر المؤرخ ووصف موقع الإطلاق والهدف على مستوى الحملة."),
    ])
    add_comparisons(data)
    add_administration(data)
    add_article_entries(data, [
        ("ancient", SERGILLA, "S407", "timeline.html#T332", "مراحل بناء كنيسة سرجيلا"),
        ("medieval", WAQF_CATALOGUE, "S408", "witnesses.html#W16", "مدخل حجة المؤيد وصفحة الفهرس"),
        ("ottoman", MAARBELLIT + " " + KAFR, "S409 S410", "witnesses.html#W72", "أسطر معربليت وكفرلاتا"),
        ("ottoman", ADMINISTRATION, "S411", "late-ottoman.html#R67", "مدير ريحا في سالنامة ١٣٠٠هـ"),
        ("modern", GRID, "S412", "witnesses.html#W70", "مربعا أريحا وكفرلاتا في شبكة اللوحة"),
        ("contemporary", FOREST_DETAIL, "S413", "timeline.html#T338", "بدء حملة التشجير من مصيبين"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("waqf-index-and-village-rows-reviews.json"))


def add_comparisons(data):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    for key, finding, side, direct in [
        ("W16", WAQF_CATALOGUE, ("S408", "ص٩٦، المدخل ٣٥٢ وهامشه", "صورة الفهرس",
                                "٩٣٨ قديم وتاريخان في ٨٢٣هـ، ونسخة خطية في ٨ تموز ١٩٠٩.",
                                "يتطلب قيد أملاك الشام صورة الأسطر ٤٣٠–٤٣٥ من الحجة أو النسخة."), AMIN_ENTRY),
        ("W68", ADMINISTRATION, ("S411", "١٣٠٠هـ، ص٦٨–٦٩", "صورة النشرة",
                                 "يحيى أفندي مدير ريحا، ومصطفى أفندي نائب إدلب، وأحمد أفندي مفتيها.",
                                 "ولاية القضاء وإدارة الناحية في موضعين من الصفحتين."), SAL1300_IDLIB),
        ("W70", GRID, ("S412", "شبكة اللوحة ومفتاحها", "خريطة مطبوعة سنة ١٩٤٣",
                       "يوافق مرجعا الدليل موضعي أريحا وكفرلاتا إلى أقرب كيلومتر.",
                       "درجة الدقة من مفتاح اللوحة. تتطلب حدود القرى مصادر أخرى."), MAP_SHEET),
    ]:
        comparison = comparisons[key]
        comparison["finding"] += " " + finding
        comparison["sides"].append(side)
        comparison.setdefault("direct", {})[side[0]] = direct
    comparisons["W68"]["title"] = "إدارة أريحا والإفتاء في سالنامات ١٣٠٠–١٣٠٦هـ"
    comparisons["W68"]["links"].append(("late-ottoman.html#R67", "قيد مدير ريحا في ١٣٠٠هـ"))
    data["comparisons"].append(dict(
        id="W72", title="أسطر قريتَي معربليت وكفرلاتا في تحرير حلب ٣٩٧",
        question="أين تبدأ أسماء كل قرية في الصورتين وكيف تُستشهد الأسطر؟", finding=MAARBELLIT + " " + KAFR,
        direct={"S409": TD397_MAARBELLIT, "S410": TD397_KAFR},
        links=[("td397.html#AR28", "قراءات معربليت"), ("td397.html#AR31", "قراءات كفرلاتا"),
               ("research.html#G03", "مقابلة أسماء القرى عبر التحريرات")],
        sides=[
            ("S409", "ص٥٧٥ المطبوعة، يسار الملف ص١٣٢", "صورة الدفتر", "عشرة أسطر بعد عنوان معربليت.",
             "القراءات الاسمية في ثلاثة أسطر أولية."),
            ("S410", "ص٥٧٦ المطبوعة، يمين الملف ص١٣١", "صورة الدفتر", "سبعة أسطر في القسم الأوسط بعد عنوان كفرلاتا.",
             "ينتهي القيد قبل رأس القرية التالية في أسفل الصفحة."),
        ],
    ))


def add_administration(data):
    data["lateRecords"].append(dict(
        id="R67", kind="salname", title="إدارة ريحا وقضاء إدلب في سالنامة ١٣٠٠هـ", period=SAL1300_PERIOD,
        locator="إسام D02458، العدد ١٣، ص٦٨–٦٩ المطبوعة، الملف ص٣٦", url=SAL1300_IDLIB,
        refs="S411", detail=ADMINISTRATION, limit="التولية ومدتها تحتاجان إلى وثيقة مباشرة.", state="facsimile",
    ))
    for key, name, latin, role, place, page in [
        ("P110", "يحيى أفندي", "Yahya Efendi", "مدير ريحا", "أريحا", "٦٩"),
        ("P111", "مصطفى أفندي", "Mustafa Efendi", "نائب القضاء", "قضاء إدلب", "٦٨"),
        ("P112", "أحمد أفندي", "Ahmed Efendi", "مفتي القضاء", "قضاء إدلب", "٦٨"),
    ]:
        data["latePeople"].append(dict(
            id=key, record="R67", name=name, latin=latin, role=role, scope=place, period=SAL1300_PERIOD,
            locator=f"ص{page}", refs="S411", kind="salname", state="facsimile",
            note="قيد في سالنامة الولاية لسنة ١٣٠٠هـ.",
        ))
