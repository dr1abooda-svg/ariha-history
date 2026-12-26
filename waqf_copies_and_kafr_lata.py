"""Document parallel waqf registers and distinguish the springs of Kafr Lata."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


CAKAR_ARTICLE = "https://doi.org/10.21021/osmed.1443943"
CAKAR_PAGE = "https://dergipark.org.tr/tr/download/article-file/3758725#page=3"
REGISTER_INDEX = "https://zazapedia.com/belge/dab-45900645"
COPY_CODES = "BOA TK.GM.d 389؛ TT.d 1121؛ AE.SSLM.I 1-15"
COPIES = (
    "يعيّن إنور تشاكار النظير الرقمي لدفتر أوقاف حلب ٥٥٦ في الأرشيف العثماني برقم TK.GM.d 389، "
    "ويحيل إلى نسختين أخريين تحت رقمي TT.d 1121 وAE.SSLM.I 1-15. ويرجّح تأريخ مادة الدفتر "
    "إلى سنة ١٥٥٠ بمقارنة الإيرادات بتحرير حلب ٤٥٤. وتختلف أرقام أوراق وقف البيمارستان بين "
    "إحالاته إلى النسخ. يلزم تعيين ورقة أريحا في كل نسخة والتحقق من نطاقها."
)
REGISTER_CARD = (
    "تعرض نسخة منشورة من قيد الفهرس العثماني رقم TK.GM.d 389، وتربطه برقم الطابو "
    "TKG. KK.TTd. 389-564/556. وتحدّد أوائل أقسام حلب وأنطاكية والمعرّة، وتسجّل سنة ٩٩٢هـ في التأريخ الفهرسي. "
    "تعيين أوراق أريحا في هذه النسخة يحتاج إلى صور الدفتر."
)
ZERBINI = "https://pure.royalholloway.ac.uk/en/publications/society-and-economy-in-marginal-zones-a-study-of-the-levantine-ag/"
ZERBINI_PAGE = "https://pure.royalholloway.ac.uk/files/17115383/2013ZerbiniAPhD.pdf#page=155"
SPRING_OFFICIALS = (
    "يذكر أندريا زربيني أن نقش كفرلاتا يشهد على إشراف أعضاء هيئة محلية تُسمّى pentaprôtoi "
    "على بناء سقف فوق عين القرية. ويحيل إلى النقش ٦٨٤ وإلى مراجعة دُني فِيسِل "
    "رقم ٩٧٢ لسنة ١٩٨٩. تبقى قراءة الأسماء ووظائف أصحابها في السطر بحاجة إلى مقابلة صورة أصلية."
)
LE_STRANGE = "https://archive.org/details/palestineundermo00lestuoft"
LE_STRANGE_TEXT = "https://archive.org/stream/palestineundermo00lestuoft/palestineundermo00lestuoft_djvu.txt"
VILLAGE_DESCRIPTION = (
    "أورد غي لسترينج في ص٤٧٠ ترجمة مادة كفرلاثا، وأحال إلى معجم ياقوت ومراصد الاطلاع. "
    "تصف المادة بلدةً فيها جامع للجمعة وبساتين وماء جارٍ في أعمال حلب. يشهد الوصف على وجود الجامع "
    "في زمن النص، وتحتاج صلته بالمبنى الحالي وبكتابة ٦٩٤هـ إلى شاهد معماري يؤرّخ مراحل البناء."
)
TWO_SPRINGS = (
    "يميّز دليل بيدكر سنة ١٩٠٦ عينًا تحت قبّة تحملها أربعة أعمدة في وادٍ ضيق شمال قرية كفرلاتا "
    "من عين أخرى أبعد إلى الشرق بجوار حجرات دفن. ويصف تقرير ٢٠١٨ العين ذات الدعائم والقبو ضمن عمران القرية. "
    "يوفّر الوصفان قرائن للبحث في صور القرية القديمة والحديثة، ويحتاج تعيين نقطة العين إلى صورة مطابقة أو قياس ميداني."
)
RESILIENCE = "https://doi.org/10.65635/2.2024.1.7"
RESILIENCE_PDF = (
    "https://www.alrowadjournal.com/dergi/"
    "architectural-heritage-management-and-resilience-of-small-and-medium-cities-in-north-west-syria"
    "20240915075623.pdf"
)
HOUSING = (
    "نشر حسين التاه وصلاح حاج إسماعيل سنة ٢٠٢٤ صورًا لعمارة أريحا السكنية. "
    "يضم الشكل ٤ صورًا لبيوت حجرية تقليدية بطابقين، ومبانٍ سكنية بخمسة طوابق، ومبانٍ تهدمت بفعل القصف "
    "وفق تعليق الناشر. تُقرأ الصور إلى جانب المسح الميداني للبلدة القديمة المنشور سنة ٢٠٢٢. "
    "تاريخ التقاط الصور وعناوين المباني تحتاج إلى توثيق منفصل."
)


def add_waqf_copies_and_kafr_lata(data):
    guide = next(source for source in data["sources"] if source["id"] == "S24")
    data["places"].append(dict(
        id="L62", name="عين كفرلاتا ذات القبّة", lat=None, lon=None, kind="context", state="verified",
        coordSource="", coordURL="", coordState="موضع وصفي في كفرلاتا، الإحداثيات قيد التحقق",
        period="أيلول ٤٤٩م بحسب النقش، ووصف مصوّر من ٢٠١٨",
        description=TWO_SPRINGS, refs="S113 S232 S293", claims="C227", gaps="G10 G15",
        aliases="منشأة عين كفرلاتا نبع كفرلاثا عين كفرلاتا Kafr Lata spring",
    ))
    add_cited_entries(data, REVIEW_DATE, [
        ("S465", "C451", "T390", "early", "نسخ دفاتر الوقف",
         "نحو ١٥٥٠م، تأريخ مادة الدفتر في الدراسة", (1550, 1550), "ثلاث إحالات أرشيفية موازية لدفتر أوقاف حلب ٥٥٦",
         COPIES, CAKAR_ARTICLE, CAKAR_PAGE, "study",
         "إنور تشاكار، مجلة دراسات الحضارة العثمانية، ع٢١، ٢٠٢٤، ص٢١٨، الحاشيتان ٧–٨؛ الملف ص٣.",
         "S465", "S258 S135 S08", "L01", "G07", "tk-kka556", "تأريخ مادة الدفتر بالمقارنة",
         "indirect", "قُرئت أرقام الحفظ في متن ص٢١٨. صور أوراق أريحا قيد البحث."),
        ("S466", "C452", "T391", "early", "فهارس دفاتر الوقف",
         "٩٩٢هـ، تاريخ الدفتر في الفهرس", (1584, 1585), "مطابقة رقم دفتر الطابو بقيد الأرشيف العثماني",
         REGISTER_CARD, REGISTER_INDEX, REGISTER_INDEX, "catalog",
         "نسخة منشورة من الوصف الفهرسي DAB 45900645 لدفتر BOA TK.GM.d 389.",
         "S466", "S465 S258 S135", "L01", "G07", "tk-kka556", "تاريخ الدفتر في الفهرس",
         "indirect", "قُرئ الوصف الفهرسي المنقول، مع بدايات الأقسام والرقمين. لم تُعاين أوراق أريحا."),
        ("S467", "C453", "T392", "ancient", "العيون وإدارة القرى",
         "أيلول ٤٤٩م، تاريخ النقش ٦٨٤ بحسب القراءة", (449, 449), "هيئة محلية أشرفت على بناء سقف عين كفرلاتا",
         SPRING_OFFICIALS, ZERBINI, ZERBINI_PAGE, "study",
         "أندريا زربيني، رويال هولواي، ٢٠١٣، ص١٥٥، الحاشية ٥٦٤؛ IGLS II، رقم ٦٨٤.",
         "S467", "S113 S79 S232", "L03 L62", "G10 G15", "", "تأريخ المنشأة بالنقش",
         "indirect", "قُرئت الفقرة والحاشية في الرسالة. صورة الكتابة لازمة لمقابلة الأسماء والصفة."),
        ("S468", "C454", "T393", "medieval", "الجامع ووصف الموضع",
         "القرن السابع الهجري، عصر ياقوت", (1201, 1299), "جامع كفرلاثا وماؤها في ترجمة لسترينج",
         VILLAGE_DESCRIPTION, LE_STRANGE, LE_STRANGE_TEXT, "edition",
         "غي لسترينج، فلسطين في عهد المسلمين، ١٨٩٠، ص٤٧٠، مادة Kafar Latha؛ ياقوت ج٤ ص٢٩١ ومراصد الاطلاع ج٢ ص٥٠٤ في إحالاته.",
         "S468", "S85 S232", "L03", "G10 G15", "", "عصر المصدر الذي تُرجم",
         "verified", "قُرئت مادة Kafar Latha وإحالتاها في نص الطبعة وقوبل الوصف ببطاقة نص ياقوت ولوحة الجامع."),
        ("S469", "C455", "T394", "late", "المياه والأوصاف المكانية",
         "١٩٠٦م، سنة نشر الدليل", (1906, 1906), "عينان في وصف الطريق بين منطف وكفرلاتا وريحا",
         TWO_SPRINGS, guide["url"], guide["direct"], "edition",
         "دليل بيدكر، الطبعة الإنجليزية الرابعة، ١٩٠٦، ص٣٧٢، الطريق ٤٥؛ تقرير كفرلاتا، ٢٠١٨، ص٣.",
         "S24", "S61 S232 S293", "L03 L62", "G10 G15", "", "سنة نشر الدليل",
         "verified", "قُرئ الوصفان المتجاوران لصفتَي العينين، وقوبلت دعائم المنشأة وقبوها بتقرير ٢٠١٨."),
        ("S470", "C456", "T395", "modern", "العمران السكني والتوثيق المصوّر",
         "١٥ أيلول ٢٠٢٤م، نشر الدراسة", (2024, 2024), "السكن التقليدي والحديث في صور دراسة أريحا",
         HOUSING, RESILIENCE, RESILIENCE_PDF + "#page=16", "study",
         "حسين التاه وصلاح حاج إسماعيل، مجلة الرواد للعلوم والتكنولوجيا، ج٢ ع١، ٢٠٢٤، ص٤٨–٥٠، الشكل ٤؛ الملف ص١٦.",
         "S470", "S142 S429 S433", "L01", "G15", "", "تاريخ نشر الصور",
         "verified", "قُرئ الشكل ٤ والتعليقات المرتبطة. لا تظهر عناوين المباني أو تواريخ التقاط الصور في الشكل."),
    ])
    next(source for source in data["sources"] if source["id"] == "S466")["accessCode"] = "partial"
    update_waqf_register(data)
    update_kafr_lata_witnesses(data, guide)
    add_article_entries(data, [
        ("ancient", SPRING_OFFICIALS, "S467", "witnesses.html#W39", "الإشراف المحلي على منشأة العين"),
        ("medieval", VILLAGE_DESCRIPTION, "S468", "witnesses.html#W40", "جامع كفرلاثا في نصوص الجغرافيا"),
        ("ottoman", COPIES, "S465 S466", "archive-access.html#A26", "أرقام النسخ الموازية لدفتر الأوقاف"),
        ("modern", TWO_SPRINGS, "S469", "map.html#L62", "عين كفرلاتا في وصف ١٩٠٦ وصور ٢٠١٨"),
        ("contemporary", HOUSING, "S470", "timeline.html#T395", "السكن التقليدي والحديث في دراسة ٢٠٢٤"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("waqf-copies-and-kafr-lata-reviews.json"))


def update_waqf_register(data):
    archive = next(item for item in data["archives"] if item["id"] == "tk-kka556")
    archive["description"] += " " + COPIES
    archive["refs"] += " S465 S466"
    gap = next(item for item in data["gaps"] if item["id"] == "G07")
    gap["known"] += " وتعيّنت ثلاثة أرقام حفظ موازية لدفتر وقف حلب في الأرشيف العثماني."
    gap["next"] += " قابل أوراق أريحا في نظائر الدفتر الثلاثة بعد تعيين ترقيم كل نسخة."
    comparisons = {item["id"]: item for item in data["comparisons"]}
    deed = comparisons["W16"]
    deed["links"].append(("witnesses.html#W48", "مقابلة نسخ دفتر الأوقاف"))
    register = comparisons["W48"]
    register["finding"] += " " + COPIES
    register.setdefault("direct", {}).update({"S465": CAKAR_PAGE, "S466": REGISTER_INDEX})
    register["sides"].extend([
        ("S465", "ص٢١٨، المتن والحاشيتان ٧–٨", "دراسة تستخدم نسخ الدفتر",
         "تعيّن الدراسة ثلاثة أرقام حفظ في الأرشيف العثماني.", "يُتحقق من ترقيم أوراق أريحا لكل نسخة."),
        ("S466", "DAB 45900645", "نقل منشور عن فهرس الأرشيف",
         "يجمع القيد رقمَي الأرشيف العثماني والطابو ويحيل إلى أوائل ثلاثة أقسام.", "تحتاج أوراق أريحا إلى معاينة."),
    ])


def update_kafr_lata_witnesses(data, guide):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    spring = comparisons["W39"]
    spring["finding"] += " " + SPRING_OFFICIALS + " " + TWO_SPRINGS
    spring.setdefault("direct", {}).update({"S467": ZERBINI_PAGE, "S469": guide["direct"]})
    spring["links"].append(("map.html#L62", "بطاقة العين ذات القبّة"))
    spring["sides"].extend([
        ("S467", "ص١٥٥، الحاشية ٥٦٤", "دراسة في إدارة القرى",
         "تستشهد بالنقش على دور هيئة محلية في بناء سقف العين.", "تُقابل القراءة بصورة الكتابة."),
        ("S469", "دليل بيدكر ١٩٠٦، ص٣٧٢", "وصف مكاني مؤرخ",
         "عين ذات قبّة وأعمدة في الوادي، وعين شرقية قرب المدافن.", "تحديد موضع كل عين بدقة يحتاج إلى قرينة مكانية."),
    ])
    mosque = comparisons["W40"]
    mosque["finding"] += " " + VILLAGE_DESCRIPTION
    mosque.setdefault("direct", {})["S468"] = LE_STRANGE_TEXT
    mosque["sides"].append((
        "S468", "ص٤٧٠، مادة Kafar Latha", "ترجمة جغرافية",
        "تصف المادة جامعًا للجمعة في كفرلاثا في عصر ياقوت.", "تحتاج صلتها بالكتابة المؤرخة إلى دراسة مراحل البناء.",
    ))
