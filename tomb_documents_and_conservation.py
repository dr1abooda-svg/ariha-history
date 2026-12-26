"""Add direct readings for the tomb, historical geography, and conservation."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from deir_sunbul_bzabour_and_community_records import GAZETTEER, VOGUE, WADDINGTON
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from late_ottoman import TDBB
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


VOGUE_TEXT = "https://archive.org/download/syriecentralearc01vogu/syriecentralearc01vogu.pdf"
RHC = "https://archive.org/download/recueildeshistor03acad/recueildeshistor03acad.pdf"
HALEP_TABLE = TDBB + "#page=107"
HALEP_SCAN = TDBB + "#page=108"
GAZETTEER_DEIR = GAZETTEER.split("#", 1)[0] + "#page=28"
WHC = "https://whc.unesco.org/document/226088"
WHC_ANALYSIS = WHC + "#page=40"

TOMB = (
    "يؤرخ شرح دو فوغويه مسقط اللوحة ٨١ ومقطعها بتموز ٤٢٠م، استنادًا إلى نقش سنة ٧٣١ السلوقية "
    "فوق الباب الداخلي. ويضع كتابة المزمور على قوس مدخل الدهليز. ويصف في الصفحة التالية مدفنًا آخر "
    "نُسب إلى هيليادس وأُرّخ في ٢٤ آب ٣٩٩م. تفيد هذه المقابلة في تصحيح إحالة وادينغتون إلى اللوحة ٨١ "
    "تحت الرقم ٢٦٦٣؛ وموضعا الكتابتين في الرسم يوافقان قيده ٢٦٦٥."
)
BASARFOUT = (
    "يذكر ابن العديم نزول الفرنج على حصن بسرفوت وأخذه بالأمان، ثم وصولهم إلى كفرلاثا "
    "ورجوعهم إلى بسرفوت بعد مواجهة بني عليم. يوضح النص ترتيب الموضعين في الخبر السابق لوقعة حرّان. "
    "وتحتاج مطابقة الحصن مع بزابور إلى شاهد مكاني مستقل."
)
GEOFFROY = (
    "تذكر زبدة الحلب في أخبار سنة ٥٢٠هـ أن «جفري بلنك» كان صاحب بسرفوت من جبل بني عليم، "
    "وتسميه ترجمة الطبعة الفرنسية Geoffroy Blanc. يربط الخبر الحصن بجبل بني عليم مرة أخرى "
    "ويضيف اسم صاحبه في هذه الرواية، قبل ظهور الرسم اللاتيني Berssaphut في وثيقة ١١٦٨."
)
HOUSEHOLDS = (
    "تضع وثيقة BOA A.VKN. 2/18 ناحية أريحا في صف قصبة إدلب مع ناحيتي سرمين ومعرة مصرين. "
    "يسجل الصف ٣٬٥٨٠ خانة في عمود المسلمين و١٢٣ في عمود غير المسلمين، بإجمالي ٣٬٧٠٣ خانات "
    "للنطاق المجمع. تجمع الوثيقة هذه المواضع في صف واحد ولا تفرد لأريحا أو لقراها صفًا فيه."
)
TWO_VILLAGES = (
    "يورد دليل ١٩٤٥ قيدين متتاليين باسم Deïr Sounbol في ص٥١. يضع القيد الأول ١٢٠ في عمود السكان "
    "ويحيل إلى مربع لامبرت ٢١٨–٣٩٥، ويضع الثاني ١١٠ ويحيل إلى ٢٣٢–٤١٦. كلاهما تحت M.N.2 وعلى لوحة "
    "اللاذقية–حماة. ويقع عند المربع الثاني اسم Deïr Sounbol على اللوحة بجوار خربة كوكب وخربة اللوز. "
    "يقابل هذا القيد قرية دير سنبل المسجلة في ناحية إحسم في تعداد ٢٠٠٤. وتحتاج مطابقة مدافنها إلى مخطط موضعي."
)
CONSERVATION = (
    "يورد تحليل مركز التراث العالمي والهيئات الاستشارية في ٢٠٢٦ أن تقييم الحالة تناول ٣٠ من أصل ٣٦ موقعًا "
    "في القرى الأثرية بشمال سورية. وفي البارة يذكر تشكيل لجنة لدراسة ٧٠ بناءً مخالفًا، "
    "ثم يورد في إيضاح ٩ شباط إزالة عدة منشآت خرسانية بالتنسيق مع البلدية. "
    "نطاق العدد ٧٠ هو المباني قيد الدراسة. ويطلب قرار 48 COM 7A.16 متابعة تقييم المباني القائمة وأثرها على قيمة الموقع."
)


def add_tomb_documents_and_conservation(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S543", "C529", "T468", "ancient", "تصحيح تأريخ رسم مدفن دير سنبل",
         "تموز ٤٢٠م، تاريخ نقش الباب الداخلي", (420, 420),
         "شرح اللوحة ٨١ عند دو فوغويه وتأريخ مدفنها", TOMB, VOGUE_TEXT, VOGUE_TEXT + "#page=126", "edition",
         "دو فوغويه، Syrie centrale، مجلد النص، ص١٠٨–١٠٩؛ الملف ص١٢٦–١٢٧. اللوحة ٨١ في مجلد اللوحات.",
         "S426", "S536 S535 S512", "L38", "G15", "", "تاريخ نقش المدفن في شرح اللوحة",
         "verified", "قوبلت صفحتا الشرح، واللوحة، وموضعا النقشين في قيد وادينغتون ٢٦٦٥."),
        ("S544", "C530", "T469", "medieval", "بسرفوت وكفرلاثا في رواية ابن العديم",
         "نحو ١١٠٤م، في سياق الأحداث السابقة لوقعة حرّان", (1104, 1104),
         "ترتيب بسرفوت وكفرلاثا في زبدة الحلب", BASARFOUT, RHC, RHC + "#page=602", "edition",
         "Recueil des historiens des croisades، Historiens orientaux، ج٣، باريس ١٨٨٤، ص٥٩٠–٥٩٢؛ الملف ص٦٠٠–٦٠٢.",
         "S93", "S93 S101 S523 S531", "L03 L20", "G10 G15", "", "التأريخ من سياق الرواية",
         "verified", "قوبلت بداية ص٥٩٢ في النص العربي والترجمة الفرنسية، وميّزت عن إحالة كاهن المختصرة."),
        ("S545", "C531", "T470", "medieval", "صاحب بسرفوت في خبر سنة ٥٢٠هـ",
         "٥٢٠هـ / ١١٢٦م، سياق الخبر", (1126, 1126),
         "جفري بلنك صاحب بسرفوت بجبل بني عليم", GEOFFROY, RHC, RHC + "#page=662", "edition",
         "Recueil des historiens des croisades، Historiens orientaux، ج٣، ١٨٨٤، ص٦٥٢؛ الملف ص٦٦٢.",
         "S93", "S544 S101 S522", "L20", "G10 G15", "", "سنة الخبر كما وردت في سياق الرواية",
         "verified", "قوبلت تسمية الحصن والجبل وصاحبه في النص العربي وترجمته."),
        ("S546", "C532", "T471", "late", "أريحا في جدول خانات قضاء إدلب",
         "١٢٩٨هـ / ١٨٨١م، تاريخ الوثيقة في النشر", (1881, 1881),
         "أريحا ضمن صف إدلب في جدول الخانات سنة ١٨٨١", HOUSEHOLDS, TDBB, HALEP_SCAN, "edition",
         "Osmanlı Belgelerinde Halep، BOA A.VKN. 2/18، تفريغ ص١٠٦ وصورة ص١٠٧؛ الملف ص١٠٧–١٠٨.",
         "S39", "S39 S40 S62", "L01 L02", "G04 G06 G15", "", "تاريخ الوثيقة، والحصر قد يكون أسبق",
         "verified", "قُرئ عنوان السطر في الصورة وقوبلت أعداد أعمدته بالنقل. التاريخ المثبت هنا سنة الوثيقة."),
        ("S547", "C533", "T472", "modern", "تمييز قيدَي دير سنبل في دليل ١٩٤٥",
         "١٩٤٥م، سنة نشر دليل المواضع", (1945, 1945),
         "قيدا دير سنبل في دليل المواضع لسنة ١٩٤٥", TWO_VILLAGES, GAZETTEER, GAZETTEER_DEIR, "edition",
         "Répertoire alphabétique des noms des lieux habités de la Syrie، ١٩٤٥، ص٥١، الملف ص٢٨؛ سطرا Deïr Sounbol.",
         "S402", "S109 S55 S508 S540", "L38", "G15", "", "سنة نشر الدليل",
         "verified", "قوبل سطرا الاسم ورقما الشبكة. يعيّن المربع الثاني القرية الواقعة في محيط إحسم."),
        ("S548", "C534", "T473", "modern", "تقييم الصون العمراني والأثري في البارة",
         "٢٠٢٦م، سنة التقرير التحليلي", (2026, 2026),
         "البارة في تحليل مركز التراث العالمي لعام ٢٠٢٦", CONSERVATION, WHC, WHC_ANALYSIS, "reference",
         "لجنة التراث العالمي، WHC/26/48.COM/7A، ص٣٩ المطبوعة، الملف ص٤٠؛ والقرار 48 COM 7A.16، الفقرة ٦.",
         "S548", "S270 S77 S405", "L09 L32", "G15", "", "سنة التقرير التحليلي",
         "verified", "قوبلت نتائج التقييم وإيضاح شباط بطلب المتابعة في القرار المعتمد."),
    ])
    add_evidence(data)
    add_comparisons(data)
    data["lateRecords"].append(dict(
        id="R71", kind="population", title="خانات صف إدلب والنواحي الثلاث سنة ١٨٨١",
        period="١٢٩٨هـ / ١٨٨١م", locator="BOA A.VKN. 2/18؛ الملف ص١٠٧–١٠٨",
        url=HALEP_SCAN, detail=HOUSEHOLDS, limit="رقم خانات لصف مجمّع؛ حصة أريحا تحتاج إلى دفتر مفصل.",
        refs="S546 S39", state="facsimile",
    ))
    add_article_entries(data, [
        ("ancient", TOMB, "S543", "witnesses.html#W95", "تصحيح تاريخ مدفن اللوحة ٨١"),
        ("medieval", BASARFOUT + " " + GEOFFROY, "S544 S545", "witnesses.html#W90", "بسرفوت في نص ابن العديم"),
        ("ottoman", HOUSEHOLDS, "S546", "late-ottoman.html#R71", "أريحا في جدول سنة ١٨٨١"),
        ("modern", TWO_VILLAGES, "S547", "witnesses.html#W99", "قيدا دير سنبل سنة ١٩٤٥"),
        ("contemporary", CONSERVATION, "S548", "timeline.html#T473", "تقييم صون البارة في ٢٠٢٦"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("tomb-documents-and-conservation-reviews.json"))


def add_evidence(data):
    data["evidence"].extend([
        dict(id="D121", category="printed-book", title="شرح دو فوغويه لمخطط مدفن دير سنبل",
             period="تموز ٤٢٠م، تاريخ نقش المدفن المرسوم", detail=TOMB, refs="S543 S536 S535",
             locator="مجلد النص ص١٠٨–١٠٩؛ الملف ص١٢٦–١٢٧", url=VOGUE_TEXT + "#page=126",
             state="linked-scan", limit="يعين النص تاريخ المدفن المرسوم؛ يحتاج تعيين المدخل الباقي إلى مقابلة ميدانية.",
             rights="رابط إلى النسخة المصوّرة من الطبعة التاريخية."),
        dict(id="D122", category="printed-book", title="بسرفوت وكفرلاثا في صفحة ابن العديم",
             period="نحو ١١٠٤م، تاريخ الخبر", detail=BASARFOUT, refs="S544 S531 S523",
             locator="Historiens orientaux، ج٣ ص٥٩٢، الملف ص٦٠٢", url=RHC + "#page=602",
             state="linked-scan", limit="يعيّن النص ترتيب الأسماء في الرواية؛ موقع الحصن الدقيق قيد البحث.",
             rights="رابط إلى النسخة المصوّرة من طبعة ١٨٨٤."),
        dict(id="D123", category="archival-copy", title="صورة جدول خانات إدلب ونواحيها",
             period="١٨٨١م، سنة الوثيقة", detail=HOUSEHOLDS, refs="S546",
             locator="BOA A.VKN. 2/18؛ ص١٠٧ في المطبوع، الملف ص١٠٨", url=HALEP_SCAN,
             state="linked-scan", limit="الرقم إجمالي صف إدلب ونواحيه الثلاث.", rights="رابط إلى الصورة في طبعة الناشر."),
        dict(id="D124", category="reference-map", title="صفحة قيدَي دير سنبل في دليل ١٩٤٥",
             period="١٩٤٥م، سنة طبعة الدليل", detail=TWO_VILLAGES, refs="S547 S109",
             locator="دليل المواضع ص٥١، الملف ص٢٨؛ مربعا ٢١٨–٣٩٥ و٢٣٢–٤١٦", url=GAZETTEER_DEIR,
             state="linked-scan", limit="موضعان مسميان في شبكة لامبرت.", rights="رابط إلى صورة الصفحة لدى مكتبة MOM."),
    ])


def add_comparisons(data):
    records = {record["id"]: record for record in data["comparisons"]}
    tomb = records["W95"]
    tomb["finding"] = TOMB
    tomb["direct"]["S543"] = VOGUE_TEXT + "#page=126"
    tomb["links"].append(("evidence.html#D121", "شرح اللوحة وتصحيح تاريخها"))
    tomb["sides"].insert(0, (
        "S543", "الشرح ص١٠٨–١٠٩؛ الملف ص١٢٦–١٢٧", "شرح المؤلف",
        "يؤرّخ المدفن المرسوم إلى تموز ٤٢٠، ويذكر مدفن هيليادس لسنة ٣٩٩ على حدة.",
        "تعيين تاريخ اللوحة بالوصف والكتابة المؤرِّخة.",
    ))
    fort = records["W90"]
    fort["finding"] += " " + BASARFOUT + " " + GEOFFROY
    fort["direct"].update(S544=RHC + "#page=602", S545=RHC + "#page=662")
    fort["links"].append(("evidence.html#D122", "صفحة ترتيب الموضعين في زبدة الحلب"))
    fort["sides"].extend([
        ("S544", "ص٥٩٢، الملف ص٦٠٢", "نص عربي وترجمة",
         "يذكر بسرفوت ثم كفرلاثا ثم الرجوع إلى بسرفوت.", "ترتيب الموضعين كما ورد في الرواية."),
        ("S545", "ص٦٥٢، الملف ص٦٦٢", "نص عربي وترجمة",
         "جفري بلنك صاحب بسرفوت من جبل بني عليم.", "قرينة ثانية من الزبدة على انتساب الحصن إلى الجبل."),
    ])
    data["comparisons"].extend([
        dict(id="W98", title="أريحا ضمن صف إدلب في وثيقة ١٨٨١",
             question="ما النطاق الذي يشمله عدد الخانات في الصف؟", finding=HOUSEHOLDS,
             direct={"S546": HALEP_SCAN}, links=[("evidence.html#D123", "صورة الجدول"), ("late-ottoman.html#R71", "بطاقة القيد")],
             sides=[
                 ("S546", "ص١٠٦–١٠٧، الملف ص١٠٧–١٠٨", "جدول خانات مجمّع",
                  "يضم قصبة إدلب مع أريحا وسرمين ومعرة مصرين.", "مجموع خانات للصف كله."),
                 ("S39", "ملفا MVL 1060/8 و1060/9، وثيقتا ١٨٦٧", "عريضة ومراسلتان",
                  "يشكو الأهالي أثر إلحاق أريحا بإدلب.", "يوضح سياق التبعية قبل الجدول."),
             ]),
        dict(id="W99", title="تمييز الموضعين باسم دير سنبل في دليل ١٩٤٥",
             question="أي قيد يطابق موضع القرية في محيط إحسم؟", finding=TWO_VILLAGES,
             direct={"S547": GAZETTEER_DEIR}, links=[("evidence.html#D124", "صورة القيدين"), ("map.html#ariha-1952-2004", "مقابلة النواحي")],
             sides=[
                 ("S547", "ص٥١، الملف ص٢٨", "دليل مواضع",
                  "قيدان متتاليان باسم واحد، لكل منهما عدد ومربع مستقل.", "مفتاح التمييز هو مربع لامبرت."),
                 ("S109", "لوحة اللاذقية–حماة، ١:٢٠٠٬٠٠٠", "لوحة تاريخية",
                  "يظهر اسم دير سنبل بجوار خربة كوكب وخربة اللوز عند المربع ٢٣٢–٤١٦.", "مرجع شبكة الدليل."),
                 ("S55", "جدول تجمعات ناحية إحسم لعام ٢٠٠٤", "جدول تعداد",
                  "يسجل دير سنبل ضمن إحسم.", "مرجع التبعية في تاريخ التعداد."),
             ]),
    ])
