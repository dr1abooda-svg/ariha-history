"""Collate the 1936 administrative bulletin and related local evidence."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from ledger_and_administrative_witnesses import HALEP_LEDGER, MANDATE_ORDER
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


MAEDA_ARTICLE = "https://www.jstage.jst.go.jp/article/orient/57/0/57_79/_article/-char/en"
MAEDA_PDF = "https://www.jstage.jst.go.jp/article/orient/57/0/57_79/_pdf/-char/en"
VIENNA_INDEX = "https://bilder.manuscripta-mediaevalia.de/hs/kataloge/HSK0786.htm"
VIENNA_P198 = "https://bilder.manuscripta-mediaevalia.de/hs/katalogseiten/HSK0786_b0198_jpg.htm"
VIENNA_P273 = "https://bilder.manuscripta-mediaevalia.de/hs/katalogseiten/HSK0786_b0273_jpg.htm"
BULLETIN = "https://bibliotheque-numerique.diplomatie.gouv.fr/ark:/12148/bpt6k6471001t"
BULLETIN_ORDER = BULLETIN + "/f17.item"
BULLETIN_TABLE = BULLETIN + "/f36.item"
HERITAGE_INTERVIEW = "https://sana.sy/culture-and-arts/2604451/"

CACHE_FINDING = (
    "يسجّل تقرير أوسامو مايدا في المربع B من الطبقة السفلى بقميناس مجموعةً من ٥٨ نصلًا عُثر عليها مجتمعة، "
    "منها ٤٦ من الصوّان و١٢ من السبج. ويُظهر الشكل ٥ مجموعة الأنصال في موضع العثور. "
    "يذكر التقرير أنه ظهر خارج سياق أرضية أو بقايا بناء مثبتة."
)
VIENNA_FINDING = (
    "يضع فهرس هيلينه لوبنشتاين نسخة الإشارات للهروي في المكتبة الوطنية النمساوية ضمن مجموع "
    "Cod. Mixt. 946، القسم الثاني، بالبند ٢٤٠٥ من الفهرس. يبدأ الكتاب عند الورقة ٢٩ظ "
    "وينتهي نصه عند ٦٢ظ، وتصل ملحقاته إلى ٦٤و. ويصف الفهرس المجموع بأنه بلا تاريخ نسخ "
    "ويقدّر خطه بالقرن التاسع عشر. يوفّر هذا ترقيم الأوراق لطلب خبر بئر كفر نجد ومقابلته بنسختَي باريس والظاهرية."
)
COTTON_FINDING = (
    "يذكر تفريغ الوثيقة ١٠٦ من دفتر أوامر حلب ٢٣ سكان أريحا مع سكان دركوش وموضع كُتب Hazim "
    "ضمن مراسلة عن جباية رسوم القطن وغزله. ويورد الحكم نقلًا عن مراسلة سابقة ذكر إعفاء "
    "مرتبط بأهل هذه المواضع. وتحتاج قراءة صيغة الإعفاء وحدوده وتعيين الرسم Hazim إلى مقابلة الأصل."
)
BULLETIN_FINDING = (
    "في ص٣٢ من النشرة الرسمية للمفوضية العليا، عدد ١٥ كانون الثاني ١٩٣٦، ظهرت Eriha "
    "في عمود النواحي مقابل قضاء Idlib في جدول محافظة حلب، تليها Sarakeb وMaarat-Misrine وDjisr-Choghour. "
    "يثبت الملحق تبعية الناحية في هذا التاريخ. وفي صف آخر يضع الأصل الفرنسي دركوش في قضاء حارم، "
    "بينما يضعها التفريغ العربي المتاح في صف جبل الأكراد."
)
HERITAGE_FINDING = (
    "في حديث نشرته سانا في ١٢ تشرين الأول ٢٠٢٦، وصفت أمينة متحف إدلب أمل الحسين تفاوت أضرار "
    "القرى الأثرية كما تُظهره مسوحات دائرة الآثار، وخصّت البارة بخطر التوسع العمراني. "
    "وطرحت توثيق حالة الأبنية وتثبيت العناصر المهدّدة قبل الترميم. "
    "يُقرأ التصريح مع قرار لجنة التراث العالمي الذي طلب تقييم المخالفات في البارة ومتابعة معالجتها."
)


def add_bulletin_and_manuscript_witnesses(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S642", "C628", "T567", "ancient", "إيداع أدوات حجرية في الطبقة السفلى بقميناس",
         "العصر الحجري الحديث قبل الفخار، الطبقة السفلى", (-7320, -6820),
         "إيداع الأنصال في المربع B بقميناس", CACHE_FINDING,
         MAEDA_ARTICLE, MAEDA_PDF + "#page=5", "study",
         "أوسامو مايدا، Orient، ج٥٧، ٢٠٢٢، ص٨٣ الشكل ٥ رقم ٢؛ ص٨٦ لتركيب المجموعة.",
         "S472", "S472 S625 S637 S479", "L64", "G15", "", "نطاق تقريبي للطبقة في الدراسة",
         "verified", "قُرئ وصف موضع المجموعة ومواد الأنصال وأعدادها في المقال؛ تأريخ الإيداع تابع لتأريخ طبقته."),
        ("S643", "C629", "T568", "medieval", "شواهد مخطوطة لكتاب الزيارات الوسيط",
         "القرن التاسع عشر، تقدير خط نسخة من النص الوسيط", (1801, 1900),
         "أوراق الإشارات للهروي في مجموع فيينا", VIENNA_FINDING,
         VIENNA_INDEX, VIENNA_P198, "reference",
         "هيلينه لوبنشتاين، فهرس المخطوطات العربية في المكتبة الوطنية النمساوية، ١٩٧٠، ص١٩٨ البند ٢٤٠٥ وص٢٧٣ لوصف المجموع.",
         "S643", "S633 S638 S561 S185", "L33", "G10", "", "تأريخ خط المجموع تقديري بحسب الفهرس",
         "indirect", "قُرئت صورتا وصف الكتاب والمجموع. ورقة كفر نجد في نسخة فيينا قيد البحث."),
        ("S644", "C630", "T569", "late", "أريحا في مراسلات جباية حلب",
         "٢٦ ذي الحجة ١٢٠٧هـ، تحرير الحكم بحسب التفريغ", (1793, 1793),
         "ذكر سكان أريحا في حكم رسوم القطن وغزله", COTTON_FINDING,
         HALEP_LEDGER, HALEP_LEDGER, "study",
         "رقية تكين، تفريغ دفتر أوامر حلب ٢٣، الوثيقة ١٠٦، ص١٧٦–١٧٩؛ ذكر أريحا ص١٧٧ قبيل بدء ص١٧٨.",
         "S639", "S639 S634", "L01", "G06 G15", "halep-es-23", "تحرير الحكم؛ قُيّد في ٢٨ محرّم ١٢٠٨هـ",
         "indirect", "قُرئ سياق الذكر وتاريخ تحرير الحكم وقيده في التفريغ. صورة الأصل مطلوبة."),
        ("S645", "C631", "T570", "modern", "التقسيم الإداري لناحية أريحا في عهد الانتداب",
         "١٥ كانون الثاني ١٩٣٦م، تاريخ نشر القرار", (1936, 1936),
         "أريحا في أصل الملحق الإداري لسنة ١٩٣٦", BULLETIN_FINDING,
         BULLETIN, BULLETIN_TABLE, "reference",
         "النشرة الرسمية للمفوضية العليا، ١٥ كانون الثاني ١٩٣٦، القرار ٥ ص١٣، الملحق الأول ص٣٢، عرض f17 وf36.",
         "S645", "S640 S44 S517 S635", "L01", "G15", "", "تاريخ نشر القرار الصادر في ١٠ كانون الثاني ١٩٣٦",
         "verified", "قوبلت صورة ص١٣ وص٣٢ بالتفريغ العربي. يثبت الملحق ترتيب الأقضية والنواحي في تاريخ القرار."),
        ("S646", "C632", "T571", "modern", "حالة قرى جبل الزاوية الأثرية",
         "١٢ تشرين الأول ٢٠٢٦م، تاريخ النشر", (2026, 2026),
         "أمينة متحف إدلب توثّق مخاطر التوسع العمراني في البارة", HERITAGE_FINDING,
         HERITAGE_INTERVIEW, HERITAGE_INTERVIEW, "reference",
         "سانا الثقافية، «حجارة تحفظ الذاكرة»، حديث أمينة متحف إدلب، فقرتا الأضرار والتوثيق، ١٢ تشرين الأول ٢٠٢٦.",
         "S646", "S77 S548 S556", "L09", "G15", "", "تاريخ نشر الحديث",
         "verified", "قُرئ تصريح أمينة المتحف وفُصل وصف المخاطر ودعوتها إلى التدعيم عن قرارات الأعمال المنفذة."),
    ])
    sources = {row["id"]: row for row in data["sources"]}
    sources["S643"]["accessCode"] = "partial"
    sources["S640"]["available"] = "قُرئ النص العربي وقوبل بأصل الجدول الفرنسي في S645."
    sources["S640"]["checkScope"] = "قُرئ النص العربي وقوبل بأصل الجدول الفرنسي في S645."
    data["lateRecords"].append(dict(
        id="R74", kind="petition", title="سكان أريحا في حكم تنظيم رسوم القطن",
        period="٢٦ ذي الحجة ١٢٠٧هـ؛ القيد ٢٨ محرم ١٢٠٨هـ",
        locator="دفتر أوامر حلب ٢٣، الوثيقة ١٠٦؛ ص١٧٦–١٧٩ من تفريغ تكين",
        url=HALEP_LEDGER, detail=COTTON_FINDING, refs="S644 S639", state="text",
        limit="تُطلب صورة الوثيقة لقراءة عبارة الإعفاء وتعيين الموضع الثالث.",
    ))
    add_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", CACHE_FINDING, "S642", "evidence.html#D182", "موضع إيداع الأنصال في قميناس"),
        ("medieval", VIENNA_FINDING, "S643", "archive-access.html#A56", "أوراق الهروي في مجموع فيينا"),
        ("ottoman", COTTON_FINDING, "S644", "evidence.html#D184", "حكم رسوم القطن وذكر أريحا"),
        ("modern", BULLETIN_FINDING, "S645", "witnesses.html#W128", "أصل جدول نواحي إدلب سنة ١٩٣٦"),
        ("contemporary", HERITAGE_FINDING, "S646", "timeline.html#T571", "مسوحات حالة القرى الأثرية والبارة"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("bulletin-and-manuscript-reviews.json"))


def add_evidence(data):
    evidence = {row["id"]: row for row in data["evidence"]}
    evidence["D181"]["limit"] = "هذا تفريغ عربي؛ تقابله صورة الملحق الفرنسي في D185."
    data["evidence"].extend([
        dict(id="D182", category="archaeological-report", title="صورة إيداع الأنصال في قميناس",
             detail=CACHE_FINDING, refs="S642 S472 S637", period="الطبقة السفلى من المربع B",
             locator="مايدا، ص٨٣، الشكل ٥ رقم ٢؛ ص٨٦ لعدد الأنصال حسب المادة.",
             url=MAEDA_PDF + "#page=5", state="linked-scan",
             limit="تحدد الدراسة سياق العثور، ويأتي توصيف الاستعمال من تحليل الأدوات.",
             rights="إحالة إلى صفحة المقال المنشور في J-STAGE."),
        dict(id="D183", category="printed-book", title="وصف أوراق الإشارات في فهرس مكتبة فيينا",
             detail=VIENNA_FINDING, refs="S643 S633 S638", period="القرن التاسع عشر، تقدير خط النسخة",
             locator="لوبنشتاين، ص١٩٨، البند ٢٤٠٥؛ ص٢٧٣ لوصف مجموع 946.",
             url=VIENNA_P198, state="linked-scan",
             limit="الصورة لصفحة الفهرس. يلزم الوصول إلى الأوراق المتقدمة من المجموع لقراءة خبر البئر.",
             rights="رابط إلى الفهرس ورقمنته في Handschriftenkataloge ONLINE."),
        dict(id="D184", category="transcription", title="أريحا في الوثيقة ١٠٦ من دفتر حلب ٢٣",
             detail=COTTON_FINDING, refs="S644 S639", period="٢٦ ذي الحجة ١٢٠٧هـ، تاريخ التحرير",
             locator="التفريغ ص١٧٦–١٧٩؛ ذكر أريحا قبل ص١٧٨؛ تاريخ التحرير والقيد في الخاتمة.",
             url=HALEP_LEDGER, state="text-only",
             limit="القراءة من التفريغ المنشور؛ تُقابل صيغة الإعفاء عند الوصول إلى الأصل.",
             rights="رابط إلى التفريغ المعروض علنًا."),
        dict(id="D185", category="printed-book", title="صورة الملحق الرسمي لجدول نواحي إدلب سنة ١٩٣٦",
             detail=BULLETIN_FINDING, refs="S645 S640 S44", period="عدد ١٥ كانون الثاني ١٩٣٦م",
             locator="ص٣٢ المطبوعة، العرض f36؛ الجدول الأيسر، عمود Nahiés، مقابل Idlib.",
             url=BULLETIN_TABLE, state="linked-scan",
             limit="صورة الملحق توثق التبعية الإدارية؛ يتطلب رسم حدود الناحية وقراها وثائق أخرى.",
             rights="رابط إلى النسخة المصورة في المكتبة الرقمية الدبلوماسية الفرنسية."),
    ])


def add_comparisons(data):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    comparisons["W27"]["links"].append(("archive-access.html#A56", "أوراق كتاب الهروي في مجموع فيينا"))
    comparisons["W122"]["links"].append(("evidence.html#D182", "إيداع الأنصال في المربع B"))
    comparisons["W127"]["links"].append(("evidence.html#D184", "ذكر السكان في حكم رسوم القطن من الدفتر نفسه"))
    mandate = comparisons["W128"]
    mandate["finding"] = BULLETIN_FINDING + " وتتيح مقارنة قانون ١٩٥٧ تتبع صيغة إحداث محافظة إدلب لاحقًا."
    mandate["direct"]["S645"] = BULLETIN_TABLE
    mandate["links"].extend([
        ("evidence.html#D185", "صورة صف إدلب وعمود النواحي في أصل الملحق"),
        ("archive-access.html#A57", "بيانات العدد وصورتا القرار والجدول"),
    ])
    mandate["sides"].insert(0, (
        "S645", "النشرة الرسمية للمفوضية العليا، ص٣٢، الملحق الأول", "صورة النص الرسمي",
        "تظهر Eriha في عمود النواحي أمام قضاء Idlib. ويظهر اسم دركوش مقابل قضاء حارم.",
        "العدد مؤرخ في ١٥ كانون الثاني ١٩٣٦.",
    ))
