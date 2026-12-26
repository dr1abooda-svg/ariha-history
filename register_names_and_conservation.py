"""Collate nominal readings, geographical witnesses and a conservation report."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from dating_research import TD397_TEXT
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from tomb_and_local_register_readings import SAL1306, SAL1306_PERIOD
from yearbook_series_and_survey_records import REVIEW_DATE


OTTOMAN_INDEX = "https://www.devletarsivleri.gov.tr/cdn?fileId=231#page=1069"
TD397_TITLE = TD397_IMAGE + "#page=150"
TD397_NAMES = TD397_TEXT + "#page=342"
TD397_INDEX = TD397_TEXT + "#page=126"
QAZWINI = "https://turkistanilibrary.com/sites/default/files/asar-elbilad-we-ehbar-elibad.pdf"
QAZWINI_URUM = QAZWINI + "#page=159"
TIB_KAFR = "https://tib.oeaw.ac.at/tib-register/tib15#:~:text=Kafr%20L%C4%81t%C4%81"
SAL1306_ARIHA = SAL1306 + "#page=152"
GAZETTEER = "https://tpsalomonreinach.mom.fr/files/original/7fe0d2f82ee6a43ce8fff0d629c7b7b731203242.pdf"
GAZETTEER_KAFR = GAZETTEER + "#page=50"
CONSERVATION = "https://whc.unesco.org/document/224513"

QUARTER = (
    "تظهر في يمين صورة ص٥٣٦ تسمية واحدة للمحلة، ويجمع تفريغها الرسمي محمد بن شيف ومحمد بن قاويل في عنوان واحد. "
    "يفهرس كلٌّ من فهرس طبعة ٣٩٧ وفهرس أسماء المواضع العثمانية الاسمين تحت مدخلين يحيلان إلى الصفحة نفسها. "
    "تتابع ص٥٣٧ الأسماء وتختم بحصيلة المحلة. وأُضيفت إلى دليل الأسطر سبع قراءات أولية لأسماء من ص٥٣٥–٥٣٧."
)
URUM = (
    "يصف القزويني مبنى في أورم الجوز وينقل ما فسّره الرواة من ثلاثة ألواح حجرية. "
    "في النص الرقميّ الذي قوبل، يرد في خبر اللوح القبلي الرقم ٣٢٠ من ظهور المسيح، ويورد نص ياقوت ٣٢٨ في خبر اللوح نفسه. "
    "يوثق الفرق روايتَي النص. ويبقى تأريخ المبنى واللوح مرهونًا بتعيين الحجر أو العثور على نشر أثري يصفه."
)
KAFR_INDEX = (
    "يجمع فهرس المجلد ١٥ من جغرافية بيزنطة التاريخية بين Kafr Lātā وTall Lātā واسم القرية في نقوش كوريكوس. "
    "ويحيل إلى ص٨٤٣ و١٣٤٨، وتظهر الصيغة الفرنسية Kafer Lâta في ص١٣٤٩. "
    "يضيف الفهرس مرجعًا جغرافيًا منشورًا إلى المقابلة، وتبقى حجة التعيين في متن المجلد قيد القراءة."
)
DIRECTOR_1306 = (
    "تورد سالنامة حلب ١٣٠٦هـ في ذيل قيد قضاء إدلب مختار أفندي في خانة مدير أريحا. "
    "يظهر الاسم والوظيفة كذلك في نشرات لاحقة. يقدّم هذا القيد شاهدًا أقدم في سلسلة النشرات المقروءة، "
    "وتحتاج بداية التولية ومدتها إلى قرار تعيين أو مباشرة."
)
KAFR_1945 = (
    "يقيد دليل المواضع السورية لسنة ١٩٤٥ كفرلاتا وتل لاتة في سطر واحد، ويورد ٣٢٨ في عمود السكان. "
    "ويحيل إلى لوحة اللاذقية–حماة بمقياس ١:٢٠٠٬٠٠٠ وإلى المربع ٢٣٥–٤٢٧ من شبكة لامبرت. "
    "يعيد الفهرس في آخر الدليل الرقم والإحالة. سنة الطبع معلومة، وتبقى سنة حصر السكان بحاجة إلى تعيين."
)
HERITAGE = (
    "يغطي تقرير المديرية العامة للآثار والمتاحف المنشور مطلع ٢٠٢٦ حالة المواقع في ٢٠٢٥. "
    "يسجل انهيار أجزاء من المدافن والكنائس في البارة، وفقدان طبقات أثرية جراء تسوية الأرض في سرجيلا، "
    "وأضرارًا واسعة وتغيرًا في تضاريس موقع الرويحة. ويذكر طلب تشكيل لجنة محلية لدراسة وضع نحو ٧٠ منزلًا في متنزه البارة الأثري."
)


def add_register_names_and_conservation(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S393", "C378", "T318", "early", "الأسماء والدفاتر", "٩٤٣هـ / ١٥٣٦م، سنة التحرير", (1536, 1536),
         "اسمَا محلة أريحا الثانية في صورة الدفتر وفهرسَي النشر", QUARTER, OTTOMAN_INDEX, OTTOMAN_INDEX, "catalog",
         "الأرشيف العثماني، Osmanlı Yer Adları II، الملف ص١٠٦٩، مدخلا Muhammed bin Kavil وMuhammed bin Şif",
         "S393", "S03 S01 S04", "L01 L18", "G02 G15", "td397", "سنة القيد المفهرس",
         "verified", "قوبل مدخلا الفهرس بصورة ص٥٣٦ والتفريغ الرسمي وفهرسه."),
        ("S394", "C379", "T319", "medieval", "كتب البلدان والنقوش", "القرن ٧هـ، زمن المصنّفين", (1200, 1299),
         "ألواح أورم الجوز بين روايتَي ياقوت والقزويني", URUM, QAZWINI, QAZWINI_URUM, "book",
         "زكريا القزويني، آثار البلاد وأخبار العباد، نسخة مكتبة مشكاة، مادة أورم الجوز، ص١٥٩–١٦٠",
         "S394", "S177", "L34", "G15", "", "زمن روايتَي الوصف",
         "verified", "قوبل الرقم المنقول في نص القزويني الرقمي مع رقم رواية ياقوت."),
        ("S395", "C380", "T320", "ancient", "النقوش وأسماء المواضع", "العصور القديمة المتأخرة، فترة الشواهد", None,
         "كفرلاتا واسم قرية النقوش في فهرس جغرافية بيزنطة", KAFR_INDEX, TIB_KAFR, TIB_KAFR, "catalog",
         "أكاديمية العلوم النمساوية، DigTIB، فهرس المواضع، TIB 15، إحالات ص٨٤٣ و١٣٤٨–١٣٤٩",
         "S395", "S379 S380 S384 S385", "L03", "G15", "", "فترة النقوش المقارنة",
         "inferred", "قُرئت الإحالات في الفهرس الرقمي، ومتن مدخل القرية مطلوب للمقابلة."),
        ("S396", "C381", "T321", "late", "إدارة الناحية", SAL1306_PERIOD, (1888, 1889),
         "مختار أفندي مدير أريحا في سالنامة حلب ١٣٠٦هـ", DIRECTOR_1306, SAL1306, SAL1306_ARIHA, "salname",
         "إسام D02458، العدد ١٧، ص١٥٠ المطبوعة، الملف ص١٥٢، ذيل قيد قضاء إدلب",
         "S306", "S306 S291", "L01 L02", "G06", "", "سنة النشرة",
         "verified", "قُرئت خانة المدير في صورة الصفحة رقم ١٥٠ من النشرة."),
        ("S397", "C382", "T322", "modern", "السكان وجغرافيا المواضع", "آب ١٩٤٥م، تاريخ الطبعة", (1945, 1945),
         "كفرلاتا وتل لاتة في دليل المواضع السورية سنة ١٩٤٥", KAFR_1945, GAZETTEER, GAZETTEER_KAFR, "book",
         "المصلحة الجغرافية للقوات الفرنسية في المشرق، Répertoire alphabétique des noms des lieux habités، الطبعة الأولى، ص٩٤ و١٩١",
         "S397", "", "L03", "G15", "", "سنة طبعة الدليل",
         "verified", "قوبل تاريخ الغلاف وعمود السكان وإحالة اللوحة في ص٩٤ مع فهرس آخر الدليل."),
        ("S398", "C383", "T323", "modern", "صون التراث", "٢٠٢٥م، فترة التقرير المنشور مطلع ٢٠٢٦م", (2025, 2025),
         "حالة البارة وسرجيلا والرويحة في تقرير صون سنة ٢٠٢٥", HERITAGE, CONSERVATION, CONSERVATION + "#page=19", "reference",
         "المديرية العامة للآثار والمتاحف، تقرير إلى مركز التراث العالمي، ص٤ و١٨–٢٠ و٢٥",
         "S398", "S77", "L09 L14 L32", "G15", "", "فترة الرصد",
         "verified", "قُرئت فقرات المواقع في التقرير. وُصف طلب اللجنة وقت إعداد التقرير."),
    ])
    add_comparisons(data)
    add_administration(data)
    add_article_entries(data, [
        ("ancient", KAFR_INDEX, "S395", "witnesses.html#W66", "إحالات كفرلاتا في فهرس جغرافية بيزنطة"),
        ("medieval", URUM, "S394", "witnesses.html#W24", "مقابلة ألواح أورم الجوز"),
        ("ottoman", QUARTER, "S393", "witnesses.html#W69", "اسمَا المحلة الثانية في الصورة والفهارس"),
        ("ottoman", DIRECTOR_1306, "S396", "late-ottoman.html#R65", "مدير أريحا في سالنامة ١٣٠٦هـ"),
        ("modern", KAFR_1945, "S397", "timeline.html#T322", "قيد كفرلاتا في دليل سنة ١٩٤٥"),
        ("contemporary", HERITAGE, "S398", "timeline.html#T323", "تقرير صون البارة وسرجيلا والرويحة"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("register-names-and-conservation-reviews.json"))


def add_comparisons(data):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    for key, finding, side, direct in [
        ("W24", URUM, ("S394", "مادة أورم الجوز، ص١٥٩–١٦٠", "جغرافيا وسيطة",
                      "ينقل كتابة ثلاثة ألواح، ويورد ٣٢٠ في خبر اللوح القبلي.",
                      "قراءة من نص رقمي للكتاب. تأريخ الحجر يتطلب شاهدًا أثريًا."), QAZWINI_URUM),
        ("W66", KAFR_INDEX, ("S395", "TIB 15، ص٨٤٣ و١٣٤٨–١٣٤٩", "فهرس جغرافي",
                            "يجمع كفرلاتا وتل لاتة واسم القرية اليوناني في إحالاته.",
                            "قُرئ الفهرس، وقراءة متن المدخل مطلوبة."), TIB_KAFR),
        ("W68", DIRECTOR_1306, ("S396", "١٣٠٦هـ، ص١٥٠", "صورة النشرة",
                               "مختار أفندي مدير أريحا.", "تؤرخ الصفحة لورود الاسم في النشرة."), SAL1306_ARIHA),
    ]:
        comparison = comparisons[key]
        comparison["finding"] += " " + finding
        comparison["sides"].append(side)
        comparison.setdefault("direct", {})[side[0]] = direct
    comparisons["W24"]["title"] = "أورم الجوز بين كتب البلدان والدفتر المالي وقائمة الغزي"
    comparisons["W68"]["links"].append(("late-ottoman.html#R65", "قيد إدارة أريحا في ١٣٠٦هـ"))
    data["comparisons"].append(dict(
        id="W69", title="تسمية محلة أريحا الثانية في صورة التحرير وفهرسَين",
        question="كيف كُتب اسم المحلة في الدفتر وكيف فهرس النشر الاسمَين؟", finding=QUARTER,
        direct={"S03": TD397_TITLE, "S01": TD397_NAMES, "S04": TD397_INDEX, "S393": OTTOMAN_INDEX},
        links=[("td397.html#register-rows", "صور الأسطر والقراءات الأولية"), ("map.html#L18", "بطاقة المحلة الثانية"),
               ("research.html#G02", "فجوة تحقيق الأسماء")],
        sides=[
            ("S03", "الأصل ص٥٣٦، يمين الملف ص١٥٠", "صورة الدفتر", "يضم عنوان المحلة الاسمين في سطر واحد.",
             "تُقرأ حصيلة المحلة في تتمة القيد ص٥٣٧."),
            ("S01", "ج١ ص٣٣٤، الملف ص٣٤٢", "التفريغ الرسمي",
             "يربط بين Muhammed bin Şīf وMuhammed bin Kāvīl بحرف العطف.",
             "يحيل إلى ص٥٣٦، وتورد حاشية ٩٩٧ مرجعًا إلى تحرير ١٠٤٠ ص٨٨٩."),
            ("S04", "ج١ ص١١٨، الملف ص١٢٦", "فهرس الطبعة",
             "مدخل لكل اسم.", "الصفحة واحدة في الإحالتين."),
            ("S393", "OSMANLI YER ADLARI II، الملف ص١٠٦٩", "فهرس المواضع",
             "يورد Muhammed bin Kavil وMuhammed bin Şif في ناحية ريحا.",
             "يحيل كلا المدخلين إلى تحرير ٣٩٧ ص٥٣٦."),
        ],
    ))
    quarter = next(row for row in data["places"] if row["id"] == "L18")
    quarter["description"] += " قوبل العنوان بصورة ص٥٣٦ ومدخلَي الاسم في الفهارس الرسمية."
    idx = next(i for i, row in enumerate(data["claims"]) if row[0] == "C08")
    claim = list(data["claims"][idx])
    claim[4] += " قوبل العنوان بصورة ص٥٣٦ وبفهرسَي النشر. الاسمان في رأس محلة واحدة."
    claim[6] += " S393"
    data["claims"][idx] = claim


def add_administration(data):
    data["lateRecords"].append(dict(
        id="R65", kind="salname", title="إدارة أريحا في سالنامة حلب ١٣٠٦هـ", period=SAL1306_PERIOD,
        locator="إسام D02458، العدد ١٧، ص١٥٠ المطبوعة، الملف ص١٥٢", url=SAL1306_ARIHA,
        detail=DIRECTOR_1306, refs="S396", limit="تؤرّخ السالنامة لورود الاسم. قرار التعيين مطلوب لتأريخ مباشرته.",
        state="facsimile",
    ))
    data["latePeople"].append(dict(
        id="P108", record="R65", name="مختار أفندي", latin="Muhtar Efendi", role="مدير أريحا", scope="أريحا",
        note="في خانة مدير أريحا تحت عنوان بعض المأمورين في قيد قضاء إدلب.",
        period=SAL1306_PERIOD, locator="ص١٥٠", refs="S396", kind="salname", state="facsimile",
    ))
