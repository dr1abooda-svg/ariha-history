"""Document printed witnesses, village revenues, and local memory."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from dating_research import TD397_TEXT
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from manuscript_and_map_witnesses import BLANCKENHORN_MIRROR
from qminas_and_istamak_witnesses import DUSSAUD_NOTE, YAQUT_QMINAS
from yearbook_series_and_survey_records import REVIEW_DATE


WRIGHT_BOOK = "https://archive.org/details/catalogueofsyria02brituoft"
WRIGHT_PAGE = WRIGHT_BOOK + "/page/705/mode/1up"
MARASID_BOOK = "https://sites.dlib.nyu.edu/viewer/books/columbia_aco001998/1?embed=1&lang=ar"
MARASID_PAGE = "https://mc.dlib.nyu.edu/files/books/columbia_aco001998/columbia_aco001998_lo.pdf#page=120"
SARAQIB_PAGE = TD397_IMAGE + "#page=68"
JUBAS_PAGE = TD397_IMAGE + "#page=57"
BONGARS_BOOK = "https://archive.org/details/GestaDeiPerFrancosSiueOrientaliumE"
BONGARS_PAGE = BONGARS_BOOK + "/page/n533/mode/1up"
REY_BOOK = "https://archive.org/details/lescoloniesfranq00reyeuoft"
REY_PAGE = "https://archive.org/download/lescoloniesfranq00reyeuoft/lescoloniesfranq00reyeuoft.pdf#page=368"
JUNDI_BOOK = "https://hdl.handle.net/2333.1/0zpc8b94"
JUNDI_PAGE = "https://mc.dlib.nyu.edu/files/books/columbia_aco001565/columbia_aco001565_lo.pdf#page=326"
SULAYMAN_INTERVIEW = "https://sana.sy/governorates/edlib/2584602/"

WRIGHT_FINDING = (
    "اتفاقا رؤساء الأديرة في Add MS 14602 هما البندان ٢٩ و٣١ في الجزء الثاني من فهرس رايت المطبوع، "
    "ويقابلهما البندان ٣٠ و٣٢ في الفهرس الرقمي. يبدأ الأول في الورقة ٦٤ظ والثاني في ٦٦و. "
    "يؤرّخ رايت خط النسخة الرقّية إلى القرن السادس أو السابع، ويقابل ٦١٩ من تقويم أنطاكية بسنة ٥٧١م للاتفاق الثاني. "
    "يؤرّخ كاكو وبوث الاتفاق الثاني إلى ٥٦٨م."
)
MARASID_FINDING = (
    "يرد رسم «إقميناس» في طبعة القاهرة من مراصد الاطلاع لابن عبد الحق البغدادي. "
    "يصف المدخل القرية ضمن أعمال حلب في جبل السماق، ويختصر مادة «أقميناس» في معجم البلدان. "
    "تُقرأ الصيغتان ضمن نقل مادة ياقوت في المختصر."
)
SARAQIB_FINDING = (
    "يسجّل تحرير ٣٩٧ لسراقب التابعة لسرمين حاصلًا مقطوعًا قدره ٣٠٬٠٠٠ آقجة. "
    "ترد تحته حصة ٦٬٩٤٧٫٥ لوقف شيخون، و٨٬٢٢٨ لوقف قانبك الرماح، و٤٬٨٢٤٫٥ لوقف أوزتمور، و١٠٬٠٠٠ للميري. "
    "يسجّل التفريغ ملاحظة تفيد بأن صاحب حصة وقف أوزتمور لم يحضر لإثباتها."
)
JUBAS_FINDING = (
    "يسجّل القيد لجوباس التابعة لسرمين حاصلًا مقطوعًا قدره ٣٠٬٠٠٠ آقجة. "
    "ربع الحاصل لوقف قانبك الرماح بمبلغ ٧٬٥٠٠، وثلاثة أرباعه للميري بمبلغ ٢٢٬٥٠٠. "
    "يرد عُشر مال الوقف البالغ ١٬٠٠٠ آقجة في بند مستقل."
)
BONGARS_FINDING = (
    "يَرِد اسم Emine بعد Arthesi في أواخر ص٤٥٨ من طبعة بونغارس لنص غوتييه المستشار. "
    "هذه الصفحة هي التي أحال إليها رَيّ حين عيّن الموضع بأرمناز. "
    "يسجّل النص اللاتيني اقتران الاسمين في الخبر؛ أما المقابلة بقرية حديثة فهي قراءة رَيّ."
)
REY_FINDING = (
    "وضع إيمانويل غيوم رَيّ Emine أو Eminas غرب الأتارب وعيّنها بأرمناز (Armenas أو Ermenas). "
    "وفي الصفحة اللاتينية التي أحال إليها رَيّ يظهر الرسم Emine إلى جانب Arthesi. "
    "يستشهد رينيه دوسو بصفحة رَيّ في سياق مناقشة قميناس وينقل Minaz عن بلانكنهورن. "
    "تُظهر خريطة بلانكنهورن اسمَي Armenas وMenâz في موضعين منفصلين، "
    "فتبقى نسبة Emine إلى القرية الحديثة تعيينًا تاريخيًا يحتاج إلى مقابلة شواهد أخرى."
)
JUNDI_FINDING = (
    "يؤرّخ محمد سليم الجندي بدء تعبيد الطريق الواصل بين معرة النعمان وأريحا إلى نحو ١٩٤٧م. "
    "يصف خروجه من غربي المعرة ومروره شرقي مقبرة بني الجندي والقلعة ثم باتجاه المحيا ومن شمال عين آسية. "
    "وتفيد حاشية الطبعة باكتمال التعبيد والتزفيت."
)
SULAYMAN_FINDING = (
    "وثّقت مقابلة في أيلول ٢٠٢٦ تقديم الشاعر محمد أيهم سليمان، من مدينة أريحا في إدلب، "
    "ديوانه الأول «قلب على جبهتين» في معرض إدلب الرابع للكتاب. "
    "يربط الشاعر نصوصه بذكريات النزوح من أريحا وسراقب ومعرة النعمان وتجارب الأهالي. "
    "تسجّل البطاقة مضمون المقابلة بوصفها شهادة المؤلف عن ديوانه."
)


def add_historical_names_and_road_records(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S610", "C596", "T535", "ancient", "فهرسة مراسلات رؤساء الأديرة",
         "٥٦٧م للاتفاق الأول؛ ٥٦٨ أو ٥٧١م للثاني", (567, 571),
         "ترقيم اتفاقَي الأديرة في فهرس رايت المطبوع", WRIGHT_FINDING,
         WRIGHT_BOOK, WRIGHT_PAGE, "edition",
         "وليام رايت، فهرس المخطوطات السريانية، ١٨٧١، ج٢، رقم DCCLIV، ص٧٠١ وص٧٠٥–٧٠٧.",
         "S603", "S603 S604 S591", "L30 L64", "G10 G15", "", "تأريخ المراسلات في الفهرس والدراسات",
         "verified", "قوبلت بدايتا البندين في صورة الفهرس المطبوع. صور الورقات قيد البحث."),
        ("S611", "C597", "T536", "medieval", "قميناس في المختصرات الجغرافية",
         "أواخر القرن الثالث عشر وأوائل الرابع عشر، عصر المؤلف", (1260, 1338),
         "إقميناس في مراصد الاطلاع لابن عبد الحق", MARASID_FINDING,
         MARASID_BOOK, MARASID_PAGE, "edition",
         "مراصد الاطلاع على أسماء الأمكنة والبقاع، تحقيق علي محمد البجاوي، القاهرة، ١٩٥٤، ج١ ص١٠٦، الملف ص١٢٠.",
         "S358", "S593", "L64", "G15", "", "عصر المؤلف",
         "verified", "قوبل المدخل في صورة طبعة القاهرة بمادة معجم البلدان المختصرة فيه."),
        ("S612", "C598", "T537", "early", "وقف قانبك الرماح في ناحية سرمين",
         "٩٤٣هـ / ١٥٣٦م، سنة التحرير", (1536, 1536),
         "الحاصل وحصص الوقف في سراقب وجوباس", SARAQIB_FINDING + " " + JUBAS_FINDING,
         TD397_IMAGE, SARAQIB_PAGE, "edition",
         "TD 397 ص٧٠٢–٧٠٣ وص٧٢٤، الملف المصوّر ص٦٨ وص٥٧؛ التفريغ الرسمي ص٣٨٨–٣٨٩ وص٣٩٥.",
         "S03", "S606 S594 S599", "", "G07 G08 G15", "td397", "سنة التحرير",
         "verified", "قوبلت مبالغ القيدين بالصورة وبالتفريغ، وقرئت ملاحظة الإثبات في التفريغ."),
        ("S613", "C599", "T538", "modern", "قراءة الأسماء في الجغرافيا التاريخية",
         "١٨٨٣م، تاريخ نشر كتاب رَيّ", (1883, 1883),
         "أرمناز عند رَيّ وإحالة دوسو في مادة قميناس", REY_FINDING,
         REY_BOOK, REY_PAGE, "study",
         "رَيّ، Les colonies franques de Syrie، ص٣٣٨ وحاشية ٥، الملف ص٣٦٨؛ دوسو، الفصل الرابع، حاشية ٢٣٠.",
         "S613", "S592 S607 S616", "L64", "G15", "", "تاريخ نشر الدراسة",
         "verified", "قُرئ تعيين رَيّ في صورته المطبوعة وقوبل بإحالة دوسو وتسميتي الخريطة."),
        ("S614", "C600", "T539", "modern", "الطرق بين أريحا ومدن محيطها",
         "نحو ١٩٤٧م، تاريخ الشروع عند الجندي", (1947, 1947),
         "تعبيد الطريق بين معرة النعمان وأريحا", JUNDI_FINDING,
         JUNDI_BOOK, JUNDI_PAGE, "edition",
         "محمد سليم الجندي، تاريخ معرة النعمان، تحقيق عمر رضا كحالة، ١٩٦٣، ج١ ص٣١٢–٣١٣، الملف ص٣٢٦–٣٢٧.",
         "S171", "", "L01", "G15", "", "تاريخ تقريبي في رواية المؤلف",
         "verified", "قوبلت بداية الخبر ووصف المسار وحاشية إنجاز التعبيد بصورة الطبعة."),
        ("S615", "C601", "T540", "modern", "أريحا في شهادات مؤلفيها المعاصرين",
         "١٩ أيلول ٢٠٢٦م، تاريخ المقابلة", (2026, 2026),
         "أريحا وذاكرة النزوح في ديوان محمد أيهم سليمان", SULAYMAN_FINDING,
         SULAYMAN_INTERVIEW, SULAYMAN_INTERVIEW, "reference",
         "سانا، مقابلة محمد أيهم سليمان في تغطية معرض إدلب الرابع للكتاب، ١٩ أيلول ٢٠٢٦.",
         "S615", "", "L01", "", "", "تاريخ نشر المقابلة",
         "verified", "قُرئت نسبة الشاعر إلى أريحا وعنوان الديوان وإفادته عن الذاكرة المحلية في المقابلة."),
        ("S616", "C602", "T541", "medieval", "أسماء مواضع في نصوص لاتينية",
         "القرن الثاني عشر، عصر النص؛ طبعة ١٦١١م", (1101, 1200),
         "Emine وArthesi عند غوتييه المستشار", BONGARS_FINDING,
         BONGARS_BOOK, BONGARS_PAGE, "edition",
         "غوتييه المستشار، Bella Antiochena، ضمن Gesta Dei per Francos، بونغارس، ١٦١١، ج١ ص٤٥٨، آخر سطرين.",
         "S616", "S613 S592", "", "G15", "", "عصر النص",
         "verified", "قُرئ الرسم Emine في صورة طبعة بونغارس وقوبل برقم الصفحة في حاشية رَيّ."),
    ])
    add_evidence(data)
    add_name_comparison(data)
    add_article_entries(data, [
        ("ancient", WRIGHT_FINDING, "S610", "evidence.html#D158", "ترقيم اتفاقَي الأديرة في فهرس رايت المطبوع"),
        ("medieval", MARASID_FINDING, "S611", "evidence.html#D159", "إقميناس في مختصر معجم البلدان"),
        ("medieval", BONGARS_FINDING, "S616", "evidence.html#D164", "Emine في طبعة النص اللاتيني"),
        ("ottoman", SARAQIB_FINDING + " " + JUBAS_FINDING, "S612", "evidence.html#D160",
         "صورا قيدَي سراقب وجوباس"),
        ("modern", REY_FINDING, "S613", "witnesses.html#W121", "مقابلة تعيين رَيّ بإحالة دوسو"),
        ("modern", JUNDI_FINDING, "S614", "evidence.html#D163", "طريق معرة النعمان وأريحا عند الجندي"),
        ("contemporary", SULAYMAN_FINDING, "S615", "timeline.html#T540", "أريحا في شهادة محمد أيهم سليمان"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("historical-names-and-road-reviews.json"))


def add_evidence(data):
    data["evidence"].extend([
        dict(id="D158", category="printed-book", title="صورة فهرس رايت المطبوع لاتفاقَي الأديرة",
             detail=WRIGHT_FINDING, refs="S610 S603 S604 S591", period="القرن السادس، زمن المراسلات",
             locator="Add MS 14602؛ رقم DCCLIV؛ بدء البند ٢٩ في ص٧٠٥ والبند ٣١ في ص٧٠٦.",
             url=WRIGHT_PAGE, state="linked-scan",
             limit="الصورة لفهرس رايت المنشور سنة ١٨٧١. تعيين موضع كل توقيع يتطلّب مقابلة الورقات.",
             rights="رابط إلى صورة الطبعة لدى أرشيف الإنترنت."),
        dict(id="D159", category="printed-book", title="صورة مدخل إقميناس في مراصد الاطلاع",
             detail=MARASID_FINDING, refs="S611 S593", period="العصر الوسيط، عصر المؤلف",
             locator="ج١ ص١٠٦، الملف ص١٢٠، المدخل الثالث في الصفحة.",
             url=MARASID_PAGE, state="linked-scan",
             limit="يختصر المدخل مادة ياقوت. تعيين الموقع الحديث يستند إلى مقارنة الشواهد المكانية الأخرى.",
             rights="رابط إلى نسخة كولومبيا في المجموعات العربية على الإنترنت."),
        dict(id="D160", category="manuscript", title="حاصل سراقب وحصصه في تحرير حلب",
             detail=SARAQIB_FINDING, refs="S612 S03 S594", period="٩٤٣هـ / ١٥٣٦م",
             locator="TD 397 ص٧٠٢ يمين وص٧٠٣ يسار، الملف المصوّر ص٦٨.",
             url=SARAQIB_PAGE, state="linked-scan",
             limit="المبالغ مثبتة على مستوى القيد، وملاحظة أوزتمور مرتبطة بإثبات حصته.",
             rights="رابط إلى الطبعة المصوّرة لدى الأرشيف العثماني."),
        dict(id="D161", category="manuscript", title="ربع وقف الرماح في قيد جوباس",
             detail=JUBAS_FINDING, refs="S612 S03 S594", period="٩٤٣هـ / ١٥٣٦م",
             locator="TD 397 ص٧٢٤، الملف المصوّر ص٥٧؛ التفريغ الرسمي ص٣٩٥، الملف ص٤٠٣.",
             url=JUBAS_PAGE, state="linked-scan",
             limit="الحصتان لوعاء الحاصل المقطوع؛ عُشر مال الوقف في سطر مستقل.",
             rights="رابط إلى الطبعة المصوّرة لدى الأرشيف العثماني."),
        dict(id="D162", category="printed-book", title="تعريف Emine أو Eminas في كتاب رَيّ",
             detail=REY_FINDING, refs="S613 S592 S607 S616", period="١٨٨٣م، سنة النشر",
             locator="ص٣٣٨، الملف ص٣٦٨، مدخل EMINE ou EMINAS وحاشية ٥.",
             url=REY_PAGE, state="linked-scan",
             limit="تُثبت الصفحة تعيين رَيّ بأرمناز؛ وتُقرأ إحالة دوسو ضمن مادته عن قميناس.",
             rights="رابط إلى صورة الطبعة لدى أرشيف الإنترنت."),
        dict(id="D163", category="printed-book", title="خبر طريق أريحا في تاريخ معرة النعمان",
             detail=JUNDI_FINDING, refs="S614", period="نحو ١٩٤٧م، بدء التعبيد كما أرّخه المؤلف",
             locator="ج١ ص٣١٢–٣١٣، الملف ص٣٢٦–٣٢٧؛ آخر ص٣١٢ وأول ص٣١٣ وحاشيتها الأولى.",
             url=JUNDI_PAGE, state="linked-scan",
             limit="التأريخ تقريبي عند المؤلف. تفيد الحاشية بالاكتمال من دون تحديد سنة الافتتاح.",
             rights="رابط إلى نسخة كولومبيا في المجموعات العربية على الإنترنت."),
        dict(id="D164", category="printed-book", title="Emine في طبعة بونغارس لنص غوتييه",
             detail=BONGARS_FINDING, refs="S616 S613", period="القرن الثاني عشر، عصر النص",
             locator="Gesta Dei per Francos، ج١ ص٤٥٨، آخر سطرين؛ الصورة الرقمية n533.",
             url=BONGARS_PAGE, state="linked-scan",
             limit="ورد الاسم في سياق الخبر بلا تعيين جغرافي مفصل. حدّد رَيّ مقابلَه الحديث في دراسته.",
             rights="رابط إلى صورة طبعة ١٦١١م لدى أرشيف الإنترنت."),
    ])


def add_name_comparison(data):
    existing = {row["id"]: row for row in data["comparisons"]}
    existing["W119"]["links"].append(("evidence.html#D158", "صورة فهرس رايت المطبوع"))
    existing["W120"]["links"].append(("witnesses.html#W121", "أرمناز في قراءة رَيّ ودوسو"))
    existing["W117"]["links"].extend([
        ("evidence.html#D160", "حصص الأوقاف في قيد سراقب"),
        ("evidence.html#D161", "حصة وقف الرماح في قيد جوباس"),
        (TD397_TEXT + "#page=396", "تفريغ قيد سراقب"),
        (TD397_TEXT + "#page=403", "تفريغ قيد جوباس"),
    ])
    data["comparisons"].append(dict(
        id="W121", title="أرمناز وقميناس في إحالة دوسو إلى رَيّ",
        question="أين وضع رَيّ Emine أو Eminas؟ وأي رسم نقله دوسو عن الخريطة في مادة قميناس؟",
        finding=REY_FINDING,
        direct={"S616": BONGARS_PAGE, "S613": REY_PAGE, "S592": DUSSAUD_NOTE, "S607": BLANCKENHORN_MIRROR},
        links=[("evidence.html#D162", "صورة صفحة رَيّ"), ("evidence.html#D164", "صورة الرسم اللاتيني"), (YAQUT_QMINAS, "أقميناس عند ياقوت"),
               ("evidence.html#D159", "إقميناس عند ابن عبد الحق")],
        sides=[
            ("S616", "غوتييه المستشار، طبعة بونغارس، ص٤٥٨", "نص لاتيني مطبوع",
             "يرد Emine بعد Arthesi في أواخر الصفحة.", "يتعلق الشاهد بالاسم كما كُتب في النص."),
            ("S613", "رَيّ، ص٣٣٨، مدخل EMINE ou EMINAS", "جغرافية تاريخية",
             "عيّن الموضع بأرمناز ووصفه غرب الأتارب.", "أحال إلى ص٤٥٨ في طبعة بونغارس في حاشية المدخل."),
            ("S592", "دوسو، الفصل الرابع، الفقرة ١٠٠ وحاشية ٢٣٠", "جغرافية تاريخية",
             "استشهد بصفحة رَيّ ضمن مناقشة قميناس، ونقل Minaz عن بلانكنهورن.",
             "رجّح تعيين رسم الخريطة بقميناس."),
            ("S607", "بلانكنهورن، قطاع أريحا وإدلب وحارم", "خريطة تاريخية",
             "تضع Armenas وMenâz في موضعين منفصلين.", "تؤرّخ بطاقة الحافظ الخريطة إلى ١٨٩٠."),
        ],
    ))
