"""Collate monastery names, fiscal records, maps, and cultural bibliography."""

from pathlib import Path
from urllib.parse import quote

from comparative_editions_and_local_records import add_cited_entries
from como_and_waqf_records import QINAS_DIRECTORY, WAQF_DEED_REF
from dating_research import TD397_TEXT
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from qminas_and_istamak_witnesses import CAQUOT_DATES, CAQUOT_TABLE, QMINAS_REGISTER
from yearbook_series_and_survey_records import REVIEW_DATE


SYRIAC_CATALOGUE = "https://bl.syriac.uk/ms/338.html"
BRITISH_LIBRARY = "https://searcharchives.bl.uk/catalog/040-002086268"
CHABOT_INDEX = (
    "https://dapytains.biblindex.org/en/work-editions/"
    "syndocticum-primum-factum-in-oriente-ab-archimandritis/corpus-scriptorum-christianorum-orientalium-17"
)
BOOTH_BOOK = "https://ora.ox.ac.uk/objects/uuid:1eeb11f4-9a12-4671-9c73-96f5a6788519"
BOOTH_PAGE = BOOTH_BOOK + "/files/r5q47rr42m#page=25"
IYAS_BOOK = "https://archive.org/details/WAQ17749"
IYAS_PAGES = "https://archive.org/download/WAQ17749/04_17752.pdf#page=450"
IYAS_EPITHET = IYAS_PAGES.replace("#page=450", "#page=451")
MAARZAF_IMAGE = TD397_IMAGE + "#page=132"
MAARZAF_TEXT = TD397_TEXT + "#page=352"
BLANCKENHORN = "https://gallica.bnf.fr/ark:/12148/btv1b53027868b"
BLANCKENHORN_MIRROR = "https://commons.wikimedia.org/wiki/File:" + quote(
    "Karte_von_Nord_Syrien_auf_Grund_des_vorhandenen_Kartenmaterials_und_nach_eigenen_"
    "Aufnahmen_-_gezeichnet_von_Dr_Max_Blanckenhorn_-_btv1b53027868b.jpg"
)
SHAAMI_PROFILE = "https://sana.sy/culture-and-arts/2442181/"
SHAAMI_BOOK = "https://elnokhbapublish.com/" + quote("موسوعة-تضم-1000-من-شعراء-العرب-المعاصرين") + "/"

SYRIAC_NAMES = (
    "يضم مخطوط المكتبة البريطانية Add MS 14602 نسختين من اتفاق رؤساء الأديرة في الشرق. "
    "يبدأ الأول في الورقة ٦٤ظ (البند ٣٠ في فهرس رايت الرقمي)، والثاني في الورقة ٦٦و (البند ٣٢). "
    "يُسمّي تفريغ الفهرس سرجيس المنسوب إلى ܐܝܣܬܡܟ في القائمتين، ويورد اسم دير أندريا "
    "بصيغتي ܩܘܡܝܣ ܡܢܣܐ وܩܘܡܣ ܡܢܣܐ. وتظهر الصيغتان أيضًا في البندين ٢٦ و٣٦. "
    "موضعا الديرين في الجغرافيا الحديثة قيد التحقيق."
)
SYRIAC_DATES = (
    "يؤرّخ كاكو وفيل بوث الاتفاق الأول إلى ١٧ أيار ٥٦٧م والثاني إلى ٣ كانون الثاني ٥٦٨م. "
    "ويضع فهرس رايت الاتفاق الثاني في ٦١٩ من تقويم أنطاكية، ويقابله بسنة ٥٧١م. "
    "يُسجّل الأرشيف اختلاف التأريخ ويستند في رسم اسمَي الديرين إلى تفريغ قوائم الموقّعين."
)
IYAS = (
    "يسمّي ابن إياس الأمير «قاني باي قرا» في خبر وفاته في ٢٦ ربيع الأول ٩٢١هـ، "
    "ويذكر وظيفته أمير آخور كبير ولقبه «الرماح». وينسب إليه إنشاء جامعين في القاهرة، أحدهما تجاه سوق الخيل. "
    "تساعد الترجمة على تعيين صاحب الاسم الوارد في حجة «قديم ١٠١٩» وقيد أقميناس. "
    "وتبقى أسماء القرى ومصارف الوقف بحاجة إلى مقابلة نص الحجة بقيود التحرير."
)
MAARZAF = (
    "تحت حاصل ١٨٬٠٠٠ آقجة في قيد معرزاف بجبل بني عليم، يسجل تحرير ٣٩٧ حصة «نصف» لوقف قانبك الرماح، "
    "قدرها ٩٬٠٠٠، وحصة ٥٬٢٥٠ لوقف زيني عمر، وحصة ميرية ٣٬٢٥٠، وحصة ٢٬٢٥٠ لوقف علي بن يوسف. "
    "ويثبت بندًا مستقلًا للرسوم العرفية المقطوعة قدره ١٬٠٠٠ آقجة. "
    "تُحفظ مبالغ البنود كما وردت؛ يحتاج بيان نطاق الحصص واختلاف حاصل جمعها عن الحاصل المدوّن إلى قيد موازٍ."
)
MAP_READING = (
    "تُظهر خريطة ماكس بلانكنهورن لشمال سورية اسم Menâz بين Riḥâ وSermîn، وتضع Stumak على الطريق "
    "بين إدلب وريحا. وقد نقل دوسو اسم الموضع الأول بصيغة Minaz ورجّح تعيينه بقميناس. "
    "تضيف الخريطة رسمًا أقدم للاسم إلى سلسلة دليلَي ١٩٤٥ و١٩٥٢، وتوثّق موضعه النسبي عند رسامها."
)
SHAAMI_EDITION = (
    "أعلنت دار النخبة في ٨ نيسان ٢٠٢٠ صدور «صدى المنابر من شعراء تونس وليبيا والجزائر»، "
    "في ١٢٠ صفحة، ضمن سلسلة «الشعراء الألف» التي أعدّها براء الشامي. "
    "تثبت بطاقة الناشر صدور هذا الجزء وتاريخ الإعلان عنه."
)
SHAAMI = (
    "تذكر مقابلة سانا في ٤ نيسان ٢٠٢٦ أن الشاعر براء الشامي من مواليد أريحا في إدلب، "
    "وتؤرخ تأسيسه مجموعة «نخبة شعراء العرب» إلى ٢٠١٥. "
    "وتُقابل المقابلة ببطاقة الناشر التي تثبت صدور أحد أجزاء مشروعه «الشعراء الألف» سنة ٢٠٢٠."
)


def add_manuscript_and_map_witnesses(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S603", "C589", "T528", "ancient", "رؤساء الأديرة في مخطوط سرياني",
         "٥٦٧م للاتفاق الأول؛ ٥٦٨ أو ٥٧١م للثاني", (567, 571),
         "إصطمك واسم دير أندريا في فهرس مخطوط المكتبة البريطانية", SYRIAC_NAMES,
         BRITISH_LIBRARY, SYRIAC_CATALOGUE, "reference",
         "Add MS 14602؛ رايت، ج٢، رقم DCCLIV، ص٧٠٤–٧٠٨؛ الفهرس الرقمي، البنود ٢٦ و٣٠ و٣٢ و٣٦.",
         "S603", "S591 S604", "L30 L64", "G10 G15", "", "تأريخ الاتفاقين بحسب الفهرس والدراسات",
         "verified", "قوبلت بدايات البنود ورسم الاسمين في تفريغ فهرس رايت. صورة الورقات قيد البحث."),
        ("S604", "C590", "T529", "ancient", "تأريخ اتفاقَي الأديرة",
         "١٧ أيار ٥٦٧ و٣ كانون الثاني ٥٦٨م بحسب بوث وكاكو", (567, 568),
         "اختلاف تأريخ اتفاق رؤساء الأديرة الثاني", SYRIAC_DATES, BOOTH_BOOK, BOOTH_PAGE, "study",
         "فيل بوث، John of Ephesus: Historian on the Edge، ص٢٢٦–٢٢٧، الملف ص٢٤–٢٥؛ رايت، ج٢ ص٧٠٦.",
         "S604", "S591 S603", "L30 L64", "G10 G15", "", "تأريخ الوثيقتين في الدراستين",
         "verified", "قوبلت ص٢٢٧ من دراسة بوث بجدول وثائق كاكو وبتأريخ البند ٣٢ في فهرس رايت."),
        ("S605", "C591", "T530", "medieval", "صاحب الوقف في التراجم المملوكية",
         "٢٦ ربيع الأول ٩٢١هـ / ١٥١٥م، تاريخ الوفاة في الترجمة", (1515, 1515),
         "قانباي قرا الرماح في بدائع الزهور", IYAS, IYAS_BOOK, IYAS_PAGES, "edition",
         "ابن إياس، بدائع الزهور، تحقيق محمد مصطفى، ج٤ ص٤٥٠–٤٥٢، والملف ص٤٥٠–٤٥٢.",
         "S605", "S599 S594", "L64", "G07", "", "تاريخ الوفاة في رواية ابن إياس",
         "verified", "قوبل رسم الاسم واللقب والمنصب وخبر البناء بصورة الصفحات المطبوعة."),
        ("S606", "C592", "T531", "early", "حصص الوقف والميري في جبل بني عليم",
         "٩٤٣هـ / ١٥٣٦م، سنة التحرير", (1536, 1536),
         "حصة قانبك الرماح وأوجه الإيراد في قيد معرزاف", MAARZAF,
         TD397_IMAGE, MAARZAF_IMAGE, "edition",
         "TD 397 ص٥٧٤، الملف المصوّر ص١٣٢؛ التفريغ الرسمي ص٣٤٣–٣٤٤، الملف ص٣٥١–٣٥٢.",
         "S03", "S515 S594 S600 S599", "L05 L15", "G07 G08 G15", "td397", "سنة التحرير",
         "verified", "قوبل رأس القيد وأرقام الحاصل والحصص والرسوم بالصورة والتفريغ."),
        ("S607", "C593", "T532", "modern", "أسماء المواضع في خرائط القرن التاسع عشر",
         "١٨٩٠م، تأريخ الخريطة في فهرس الحافظ", (1890, 1890),
         "Menâz وStumak في خريطة بلانكنهورن", MAP_READING,
         BLANCKENHORN, BLANCKENHORN_MIRROR, "historicmap",
         "ماكس بلانكنهورن، Karte von Nord Syrien، ١:٥٠٠٬٠٠٠؛ المكتبة الوطنية الفرنسية GE C-1457؛ قطاع إدلب وريحا وسرمين.",
         "S607", "S592 S595 S601", "L01 L30 L64", "G10 G15", "", "تاريخ النشر بحسب الفهرس",
         "verified", "قُرئ Menâz وStumak في صورة اللوحة، وقوبل الرسم الأول بنقل دوسو."),
        ("S608", "C594", "T533", "modern", "فهرسة النتاج الأدبي لأبناء أريحا",
         "٨ نيسان ٢٠٢٠م، إعلان الناشر", (2020, 2020),
         "صدور صدى المنابر من إعداد براء الشامي", SHAAMI_EDITION,
         SHAAMI_BOOK, SHAAMI_BOOK, "reference",
         "دار النخبة للنشر، إعلان «موسوعة تضم 1000 من شعراء العرب المعاصرين»، ٨ نيسان ٢٠٢٠.",
         "S608", "S609", "L01", "", "", "تاريخ إعلان الناشر",
         "verified", "قُرئ اسم المجلد ومعدّه وعدد صفحاته في إعلان الناشر."),
        ("S609", "C595", "T534", "modern", "الذاكرة الثقافية المعاصرة لأريحا",
         "٤ نيسان ٢٠٢٦م، نشر المقابلة", (2026, 2026),
         "براء الشامي وأرشفة الشعر العربي المعاصر", SHAAMI,
         SHAAMI_PROFILE, SHAAMI_PROFILE, "reference",
         "سانا، «دواوين ومشاريع توثق الذاكرة العربية»، ٤ نيسان ٢٠٢٦، فقرة البدايات.",
         "S609", "S608", "L01", "", "", "تاريخ نشر المقابلة",
         "verified", "قُرئت النسبة إلى أريحا وتاريخ تأسيس المجموعة، وقوبلت الإحالة إلى السلسلة بإعلان الناشر."),
    ])
    add_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", SYRIAC_NAMES + " " + SYRIAC_DATES, "S603 S604",
         "witnesses.html#W119", "فهرس مخطوط الأديرة واختلاف تاريخ الاتفاق الثاني"),
        ("medieval", IYAS, "S605", "evidence.html#D155", "ترجمة قانباي الرماح"),
        ("ottoman", MAARZAF, "S606", "evidence.html#D156", "مبالغ قيد معرزاف وحصصه"),
        ("modern", MAP_READING, "S607", "evidence.html#D157", "قميناس والمسطومة في خريطة ١٨٩٠"),
        ("contemporary", SHAAMI, "S608 S609", "timeline.html#T534", "براء الشامي وسلسلة الشعراء الألف"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("manuscript-and-map-reviews.json"))


def add_evidence(data):
    data["evidence"].extend([
        dict(id="D154", category="transcription", title="أسماء الأديرة في تفريغ فهرس رايت",
             detail=SYRIAC_NAMES, refs="S603 S604 S591", period="القرن السادس، زمن المراسلات",
             locator="Add MS 14602؛ بدايتا البندين ٣٠ و٣٢ في الورقتين ٦٤ظ و٦٦و، بحسب الفهرس.",
             url=SYRIAC_CATALOGUE, state="text-only",
             limit="بطاقة رقمية تنقل فهرس المخطوط وتفريغًا للتوقيعات. تعيين المواضع يحتاج أدلة مستقلة.",
             rights="رابط إلى الفهرس الرقمي المنشور."),
        dict(id="D155", category="printed-book", title="ترجمة قانباي الرماح عند ابن إياس",
             detail=IYAS, refs="S605 S599 S594", period="٩٢١هـ / ١٥١٥م", locator="ج٤ ص٤٥٠–٤٥٢، الملف ص٤٥٠–٤٥٢.",
             url=IYAS_PAGES, state="linked-scan", limit="ترجمة للأمير في خبر وفاته، وتُراجع الحجة في تفاصيل الوقف.",
             rights="رابط إلى نسخة طبعة محمد مصطفى."),
        dict(id="D156", category="manuscript", title="أسطر الحاصل والوقف في قيد معرزاف",
             detail=MAARZAF, refs="S606 S515 S594", period="٩٤٣هـ / ١٥٣٦م",
             locator="TD 397 ص٥٧٤، الملف المصور ص١٣٢، أسفل الصفحة اليمنى.",
             url=MAARZAF_IMAGE, state="linked-scan",
             limit="مبالغ الحصص تُقرأ ضمن فئات الدفتر. توزيع الفرق الحسابي قيد التحقيق.",
             rights="رابط إلى الطبعة المصوّرة لدى الأرشيف العثماني."),
        dict(id="D157", category="original-map", title="لوحة بلانكنهورن لشمال سورية",
             detail=MAP_READING, refs="S607 S592 S595 S601", period="١٨٩٠م بحسب الحافظ",
             locator="GE C-1457؛ قطاع إدلب وريحا وسرمين، بمقياس ١:٥٠٠٬٠٠٠.",
             url=BLANCKENHORN_MIRROR, state="linked-scan",
             limit="مواضع نسبية كما رسمتها اللوحة. تعيين Menâz بقميناس مرجّح عند دوسو.",
             rights="خريطة في الملك العام لدى المكتبة الوطنية الفرنسية."),
    ])


def add_comparisons(data):
    existing = {row["id"]: row for row in data["comparisons"]}
    existing["W113"]["links"].append(("witnesses.html#W119", "تفريغ قوائم الأديرة وتأريخ الاتفاقين"))
    existing["W117"]["links"].extend([
        ("evidence.html#D155", "ترجمة قانباي الرماح عند ابن إياس"),
        ("evidence.html#D156", "حصة الوقف في قيد معرزاف"),
    ])
    existing["W118"]["links"].append(("witnesses.html#W120", "الرسم الأسبق في خريطة بلانكنهورن"))
    existing["W89"]["links"].append(("evidence.html#D156", "صورة الحاصل والحصص في قيد معرزاف"))
    data["comparisons"].extend([
        dict(id="W119", title="إصطمك ودير أندريا في فهرس المخطوط والدراسات",
             question="أي صيغ للأسماء تظهر في التفريغ، وأين اختلف تاريخ الاتفاق الثاني؟",
             finding=SYRIAC_NAMES + " " + SYRIAC_DATES,
             direct={"S603": SYRIAC_CATALOGUE, "S604": BOOTH_PAGE, "S591": CAQUOT_TABLE},
             links=[(CAQUOT_DATES, "تأريخ كاكو للمراسلات"), (CHABOT_INDEX, "فهرسة نص الاتفاق الأول"),
                    ("archive-access.html#A49", "رقم الحفظ والورقات"), ("evidence.html#D154", "بطاقة التفريغ")],
             sides=[
                 ("S603", "الفهرس الرقمي، البندان ٣٠ و٣٢", "تفريغ فهرس مخطوط",
                  "يورد سرجيس من إصطمك وأندريا من الدير ذي الرسمين.", "يؤرخ الاتفاق الثاني بسنة ٥٧١م."),
                 ("S591", "كاكو، ص٦٤–٦٥ وص٦٨–٦٩", "فهرسة ودراسة",
                  "يقابل أسماء الأديرة في أربع مراسلات.", "يؤرخ الاتفاق الثاني إلى ٣ كانون الثاني ٥٦٨م."),
                 ("S604", "بوث، ص٢٢٦–٢٢٧", "دراسة حديثة",
                  "يؤرخ اتفاقَي دير مار باس إلى ٥٦٧ و٥٦٨م.", "يربط التأريخ بتسلسل مراسلات الخلاف الكنسي."),
             ]),
        dict(id="W120", title="قميناس والمسطومة في خريطة بلانكنهورن",
             question="كيف رُسم الاسم على الخريطة، وكيف قرأه دوسو والأدلة اللاحقة؟",
             finding=MAP_READING,
             direct={"S607": BLANCKENHORN_MIRROR, "S601": QINAS_DIRECTORY},
             links=[(BLANCKENHORN, "الخريطة عند المكتبة الوطنية الفرنسية"),
                    ("witnesses.html#W118", "مقابلة دليلَي ١٩٤٥ و١٩٥٢")],
             sides=[
                 ("S607", "خريطة بلانكنهورن، قطاع ريحا وسرمين", "خريطة تاريخية",
                  "يميز الرسم Menâz عن Stumak ويضع لكل منهما موضعًا مستقلًا.", "يؤرخ الفهرس الخريطة إلى ١٨٩٠."),
                 ("S592", "دوسو، الفصل الرابع، الفقرة ١٠٠", "جغرافية تاريخية",
                  "نقل صيغة Minaz عن الخريطة، وسجل Qeminas من السماع.", "رجّح مقابلة الموضع بقميناس."),
                 ("S601", "دليل ١٩٥٢، ص١٥٩، القيد ٣٠", "دليل إداري",
                  "يورد قيناس في ناحية سراقب.", "الرسم الإداري يؤرخ إلى ١٩٥٢."),
             ]),
    ])
