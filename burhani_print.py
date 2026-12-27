"""Document the inspected Burhani printing and its two dated exchanges."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from serjilla_archives_and_qawl import QAWL_FAMILY
from serjilla_yaqubi_and_mufti_books import BURHANI_FILE, SARKIS_AUTHOR


BURHANI_REVIEW_DATE = "2026-12-27"
PRINT_PERIOD = "١٣١٣هـ / ١٨٩٥–١٨٩٦م، سنة الطبع"
PRINT_LOCATOR = (
    "مكتبة السليمانية، Tekkeler–Hasip Ef.، الرقم القديم ٣٨٧. "
    "العنوان والبطاقة في صورة PDF رقم ١، تعريف المؤلف ص٢ في الصورة ٢، الخاتمة ص٣٩ في الصورة ٢٠."
)
PRINT = (
    "تسمّي صفحة عنوان «الحكم البرهاني في أحوال العلامة الطويراني» مؤلّفه محمد مظهر آل المفتي، "
    "وتذكر المطبعة العمومية بمصر سنة ١٣١٣هـ. ويعرّف المؤلف نفسه بالاسم عينه في ص٢. "
    "تظهر على الجهة المقابلة للعنوان بطاقة مكتبة السليمانية، قسم تكايا–حسيب أفندي، برقم القيد القديم ٣٨٧. "
    "يوافق المطبوع رسم «مظهر» في مدخل سركيس ص١٦٩٧. وتبقى مطابقة المؤلف بالقاضي المذكور في السالنامات قيد التحقيق."
)
LETTERS = (
    "أورد محمد مظهر آل المفتي في ص١٨–١٩ من «الحكم البرهاني» رسالته الأولى إلى حسن حسني الطويراني "
    "المؤرخة في ٢٢ ذي القعدة ١٣٠٣هـ، ثم جواب الطويراني في ٩ صفر ١٣٠٤هـ. "
    "وفي ص٢٤ أورد الرسالة الثانية المؤرخة في ١٧ جمادى الأولى ١٣٠٤هـ والجواب المؤرخ في ٥ رجب ١٣٠٤هـ. "
    "يسمّي المؤلف أبا الهدى الصيادي شيخه في رسالته الأولى. وهذه تواريخ الرسائل كما طبعها المؤلف سنة ١٣١٣هـ."
)


def add_burhani_print(data):
    add_cited_entries(data, BURHANI_REVIEW_DATE, [
        ("S991", "C974", "T913", "late", "مطبوعات آل المفتي", PRINT_PERIOD, (1895, 1896),
         "الحكم البرهاني في طبعة المطبعة العمومية", PRINT, BURHANI_FILE, BURHANI_FILE,
         "edition", PRINT_LOCATOR, "S991", "S960 S961 S720 S20", "", "G05", "", "سنة الطبع",
         "verified", "قُرئت صورة صفحة العنوان وبطاقة المكتبة والتصدير والخاتمة من الملف المرفق."),
        ("S992", "C975", "T914", "late", "مراسلات آل المفتي", "١٣٠٣–١٣٠٤هـ، تواريخ المراسلات",
         (1886, 1887), "رسالتا محمد مظهر آل المفتي إلى الطويراني وجواباهما", LETTERS,
         BURHANI_FILE, BURHANI_FILE, "edition",
         "الحكم البرهاني، ص١٨–١٩ وص٢٤ (صور PDF رقم ١٠ و١٣)، ضمن طبعة ١٣١٣هـ.",
         "S991", "S991 S974", "", "G05", "", "تواريخ الرسائل في الطبعة",
         "verified", "قورنت التواريخ الأربعة في الصفحات المطبوعة. يلزم العثور على أصول الرسائل للتحقيق في أماكن إرسالها وتداولها."),
    ])
    next(source for source in data["sources"] if source["id"] == "S992")["sharedAccess"] = "S991"
    data["evidence"].extend([
        dict(id="D381", category="printed-book", title="صفحة عنوان الحكم البرهاني وبطاقة مكتبة السليمانية",
             detail=PRINT, refs="S991 S960 S961", period=PRINT_PERIOD, locator=PRINT_LOCATOR,
             url=BURHANI_FILE, state="linked-scan", limit="الرقم ٣٨٧ في خانة القيد القديم. خانة القيد الجديد فارغة.",
             rights="رابط إلى منشور المصوّرة."),
        dict(id="D382", category="printed-book", title="تواريخ الرسالتين والجوابين في الحكم البرهاني",
             detail=LETTERS, refs="S992 S991", period="١٣٠٣–١٣٠٤هـ، تواريخ المراسلات",
             locator="ص١٨–١٩ في صورة PDF رقم ١٠، وص٢٤ في النصف الأيمن من الصورة ١٣.",
             url=BURHANI_FILE, state="linked-scan", limit="النصوص في طبعة ١٣١٣هـ. أصول الرسائل قيد البحث.",
             rights="رابط إلى منشور المصوّرة."),
    ])
    data["muftiResearch"].insert(0, (
        "mufti-burhani-print", "مراسلات محمد مظهر آل المفتي في الحكم البرهاني",
        [PRINT, LETTERS], "S991 S992 S960 S974",
        [(BURHANI_FILE, "ملف الطبعة على تيليغرام"),
         ("evidence.html#D381", "صفحة العنوان وبطاقة المكتبة"),
         ("evidence.html#D382", "الرسالتان والجوابان"),
         ("witnesses.html#W305", "مقابلة المراسلات بذكر الأسرة في القول الفصل")],
    ))
    comparisons = {entry["id"]: entry for entry in data["comparisons"]}
    for key in ("W155", "W285", "W291", "W293"):
        comparisons[key]["links"].append(("witnesses.html#W305", "صورة طبعة الحكم البرهاني ومراسلات مظهر"))
    data["comparisons"].append(dict(
        id="W305", title="محمد مظهر في أصل الحكم البرهاني وذكر الأسرة عند الطويراني",
        question="ما الذي تعيّنه صيغ الاسم وتواريخ المراسلات في طبعتَي سنة ١٣١٣هـ؟",
        finding=PRINT + " " + LETTERS + " ويذكر الطويراني آل المفتي بأريحا جماعةً في ص٢٦ من «القول الفصل» دون تسمية أصحاب الخطوط.",
        level="verified", places="L01", gaps="G05",
        direct={"S991": BURHANI_FILE, "S992": BURHANI_FILE, "S974": QAWL_FAMILY, "S960": SARKIS_AUTHOR},
        links=[("archive-access.html#A102", "بطاقة السليمانية ومواضع الصفحات"),
               ("family-mufti.html#mufti-burhani-print", "قراءة المطبوع والمراسلات")],
        sides=[
            ("S991", "العنوان وص٢", "صورة الطبعة", "محمد مظهر آل المفتي، المطبعة العمومية بمصر سنة ١٣١٣هـ.",
             "بيان المطبعة يحدد موضع الطبع. البلد والوظيفة الشخصية يحتاجان إلى شاهد آخر."),
            ("S992", "ص١٨–١٩ و٢٤", "مراسلات مطبوعة", "رسالتان من مظهر إلى الطويراني وجوابان مؤرخان.",
             "رسائل أوردها مظهر في كتابه. تتطلب مطابقتها بخطوط أريحا المذكورة في القول الفصل العثور على تلك الخطوط."),
            ("S974", "القول الفصل، ص٢٦", "صورة الطبعة", "ذكر جماعي لآل المفتي في أريحا في سياق مراسلات.",
             "أسماء أصحاب الخطوط وتواريخها مطلوبة."),
            ("S960", "معجم سركيس، ص١٦٩٧ وص١٢٥٣", "فهرسة لاحقة", "ورد مظهر في المدخل ومظفّر في الحاشية.",
             "تُعتمد صيغة العنوان وتعريف المؤلف لنسبة الكتاب."),
        ],
    ))
    add_article_entries(data, [
        ("ottoman", PRINT + " " + LETTERS, "S991 S992", "family-mufti.html#mufti-burhani-print",
         "طبعة الحكم البرهاني ومراسلات محمد مظهر"),
    ])
    apply_gap_reviews(data, Path(__file__).with_name("burhani-print-reviews.json"))
    sort_timeline(data)
