"""Document inscription readings, manuscript access, and administrative witnesses."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


FEISSEL_BOOK = "https://www.persee.fr/doc/syria_0039-7946_1982_num_59_3_6775"
FEISSEL_COMO_PAGE = (
    "https://www.persee.fr/renderPage/syria_0039-7946_1982_num_59_3_6775/"
    "syria_0039-7946_1982_num_59_3_T1_0331_0000_710.jpg"
)
COMO_READING = "https://www.humot.it/archives/2449"
COMO_CONCORDANCE = "https://telota.bbaw.de/ig/konkordanz/18994"
COMO_MUNICIPAL = (
    "https://www.comune.como.it/export/sites/comune-di-como/.galleries/amministrazione-trasparente/"
    "old-pgt/pgt/piano-delle-regole/relazione-piano-delle-regole/x0.5.1xComo_Pgt_PianoRegole_Pagine_279_311.pdf#page=2"
)
HARAWI_CATALOGUE = (
    "https://iiif.biblissima.fr/collections/manifest/08dfeec2657127f8cee9bc68326b278cba82ac53"
)
HARAWI_DIGITAL = "https://gallica.bnf.fr/ark:/12148/btv1b10031268r"
HARAWI_1953 = "https://search.worldcat.org/title/Kitab-al-Isharat-ila-marifat-al-ziyarat/oclc/22784401"
MEKTUME_STUDY = "https://www.scribd.com/document/983934265/2-numaral%C4%B1-Muhimme-i-Mektume-Defteri-H-1208-1211-M-1793-1797-transkripsiyon-ve-de%C4%9Ferlendirilmesi-s-1-30"
MEKTUME_AUTHOR = "https://tracademia.info/en/hoca/hacer-yilmaz/ogrenim"
HANNA_BOOK = "https://www.zmo.de/fileadmin/Inhalte/Publikationen/PDFs/open_access/abdallah_hanna_7_11_2017.pdf"
HANNA_P293 = HANNA_BOOK + "#page=293"
TOUR_ROUTE = "https://sana.sy/tourism/2483559/"

FEISSEL_FINDING = (
    "يستشهد دِني فيسل في حاشية ص٣٣١ بنقش كومو رقم IG XIV 2300، ويقابله بالرقم ٥٤ في مجموعة فِسِل. "
    "ويذكر صاحب النقش بصفته من إقليم أفاميا في معرض مقارنة صيغ التأبين اليونانية. "
    "موضع الإحالة يفيد في مراجعة طبعات النقش، ويُقرأ تعيين اسم القرية في نشر اللوح ودراسات طبوغرافية أخرى."
)
COMO_FINDING = (
    "تنقل قاعدة I Romani oltre il Po e l’Oriente قراءة ماركو سانّاتسارو المنشورة سنة ٢٠٠١ "
    "للجزء الذي يذكر القرية بصيغة Ἀκεμενειοῦς ضمن حدود أفاميا. وتذكر أن القراءة استعانت بصور قديمة للوح المتآكل. "
    "يضع تقرير بلدية كومو اللوح اليوناني المؤرخ بسنة ٤٠١م في سان كاربوفورو. "
    "وتبقى مقابلة اسم القرية بقميناس ترجيحًا جغرافيًا."
)
HARAWI_FINDING = (
    "تسجّل المكتبة الوطنية الفرنسية نسخة من «الإشارات إلى معرفة الزيارات» برقم Arabe 5975، "
    "منسوخة سنة ٦٩٧هـ في ٩٥ ورقة. ويُقرأ ذكر بئر كفر نجد في ص١٧ من طبعة علي عمر عن النسخة الظاهرية. "
    "تُتيح بطاقة الحفظ تحديد نسخة أخرى لمقابلة رسم الاسم ووصف البئر في قسم زيارات حلب."
)
MEKTUME_FINDING = (
    "يورد تفريغ هاجر يلماز للحكم ٢٠ خبرًا منقولًا عن والي الرقة عن إنشاء قلعة في موضع يُسمّى ريحا من إيالة حلب، "
    "وينسب الخبر الإنشاء إلى قره حسين. يرد في خاتمة الحكم تأريخ أوائل جمادى الأولى ١٢٠٨هـ. "
    "تحديد موقع المنشأة ونطاقها يتطلّب صورة الأصل وشاهدًا محليًا."
)
HANNA_FINDING = (
    "تحيل ملاحظة خالد سلام في «المرويات» التي أعدّها عبد الله حنا إلى بلاغ رئاسة مجلس الوزراء "
    "رقم ١٢/ب/٣٤/١٥، المؤرخ في ٥ نيسان ١٩٦١، وتنسب إليه وضع إحداث محافظة إدلب موضع التنفيذ "
    "اعتبارًا من مطلع ١٩٦١ بميزانية خاصة. وتذكر الملاحظة أريحا ضمن سرد أقضية حلب الغربية. "
    "يحدّد نص قانون الإحداث ٤٦٨ لعام ١٩٥٧ أربعة أقضية، ويشترط تعديل الملاكات ورصد الاعتمادات للتنفيذ. "
    "تحتاج مقارنة القائمتين وتعيين الوضع الإداري لأريحا عند النفاذ إلى أصل البلاغ."
)
TOUR_FINDING = (
    "ذكر تقرير سانا المنشور في ٢٤ أيار ٢٠٢٦ أن وفدًا من حلب ومديرية السياحة زار معرة النعمان "
    "وسرجيلا والبارة وصولًا إلى أريحا وجبل الأربعين. وجرى تقييم المسار ميدانيًا لبحث إدراجه "
    "ضمن برامج السياحة الثقافية. يوثّق التقرير محطات الجولة وغرضها وقت النشر."
)


def add_inscription_and_district_witnesses(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S631", "C617", "T556", "ancient", "نقش كومو في الدراسات النقشية",
         "٤٠١م، تاريخ النقش", (401, 401),
         "إحالة فيسل إلى نقش كومو وصيغة التأبين", FEISSEL_FINDING,
         FEISSEL_BOOK, FEISSEL_COMO_PAGE, "study",
         "دِني فيسل، Syria، ج٥٩، ١٩٨٢، ص٣٣١، الحاشية ٨٣، IG XIV 2300 وWessel 54.",
         "S631", "S598 S592", "L64", "G15", "", "تاريخ النقش بحسب نشر كايبل",
         "verified", "قُرئت الحاشية ورقما نشر النقش من صورة الصفحة."),
        ("S632", "C618", "T557", "ancient", "قراءة اسم القرية في نقش كومو",
         "٤٠١م، تاريخ النقش؛ إعادة قراءة سنة ٢٠٠١", (401, 401),
         "القراءة المنقولة عن سانّاتسارو لنقش كومو", COMO_FINDING,
         COMO_READING, COMO_READING, "study",
         "I Romani oltre il Po e l’Oriente، بطاقة Annulei؛ إحالة إلى سانّاتسارو، ٢٠٠١، ص٦٩ وما يليها، وSEG 54.950.",
         "S632", "S598 S592 S631", "L64", "G15", "", "تاريخ النقش في القراءة المنشورة",
         "indirect", "قُرئت إعادة النشر ومكان الحفظ في تقرير البلدية. صورة اللوح ومقال سانّاتسارو قيد المقابلة."),
        ("S633", "C619", "T558", "medieval", "شواهد مخطوطة لزيارات حلب",
         "٦٩٧هـ / ١٢٩٧–١٢٩٨م، تاريخ النسخ بحسب الفهرس", (1297, 1298),
         "رقم مخطوط الهروي لمقابلة خبر بئر كفر نجد", HARAWI_FINDING,
         HARAWI_CATALOGUE, HARAWI_CATALOGUE, "reference",
         "المكتبة الوطنية الفرنسية، Arabe 5975؛ وصف Biblissima؛ طبعة علي عمر، ص١٧ لموضع البئر.",
         "S561", "S561 S185 S562", "L33", "G10 G15", "", "تاريخ النسخة الخطية بحسب الفهرس",
         "indirect", "عُيّنت نسخة باريس إلى جانب طبعة النسخة الظاهرية. ورقة خبر كفر نجد في مخطوط باريس قيد البحث."),
        ("S634", "C620", "T559", "late", "ريحا في أوامر أواخر القرن الثامن عشر",
         "أوائل جمادى الأولى ١٢٠٨هـ / كانون الأول ١٧٩٣م", (1793, 1793),
         "ذكر قلعة في ريحا في دفتر المهمة المكتومة", MEKTUME_FINDING,
         MEKTUME_AUTHOR, MEKTUME_STUDY, "study",
         "هاجر يلماز، رسالة جامعة الفرات، ٢٠١٦، دفتر المهمة المكتومة ٢، ص٩ من الأصل، الحكم ٢٠، ص٥٥–٥٦ من التفريغ.",
         "S634", "S627 S38", "L01", "G06 G15", "", "تاريخ الحكم بحسب التفريغ",
         "indirect", "قُرئ المقتطف ورقم الحكم والصفحتان في التفريغ العلني. صورة الأصل قيد الوصول."),
        ("S635", "C621", "T560", "modern", "إحداث محافظة إدلب وتاريخ تنفيذ القانون",
         "٥ نيسان ١٩٦١م، تاريخ البلاغ في ملاحظة خالد سلام", (1961, 1961),
         "إحالة بلاغ تنفيذ قانون إحداث محافظة إدلب", HANNA_FINDING,
         HANNA_BOOK, HANNA_P293, "study",
         "عبد الله حنا، المرويات التي جمعها الدارسون السوريون، ZMO، ٢٠١٧، ص٢٩٣، حاشية خالد سلام ٣١٠.",
         "S635", "S517 S601 S518", "L01", "G15", "", "تاريخ البلاغ كما ورد في الملاحظة",
         "indirect", "قوبل رقم البلاغ وتاريخه بصورة الحاشية، وقُرئت المادتان ١ و٣ من النص المنشور للقانون."),
        ("S636", "C622", "T561", "modern", "مسارات الزيارة الثقافية في محيط أريحا",
         "أيار ٢٠٢٦م، جولة دراسة المسار", (2026, 2026),
         "أريحا وجبل الأربعين في مسار معرة النعمان السياحي", TOUR_FINDING,
         TOUR_ROUTE, TOUR_ROUTE, "reference",
         "سانا، «وفد من حلب يزور أبرز مواقع إدلب الأثرية ضمن مسار معرة النعمان السياحي»، نشر ٢٤ أيار ٢٠٢٦.",
         "S636", "S577 S628", "L01", "G15", "", "تاريخ التغطية المنشورة",
         "verified", "قُرئت محطات الجولة وغرض تقييم المسار في التقرير المؤرخ."),
    ])
    next(source for source in data["sources"] if source["id"] == "S633")["accessCode"] = "partial"
    add_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", COMO_FINDING + " " + FEISSEL_FINDING, "S631 S632",
         "witnesses.html#W116", "إحالة فيسل وقراءة نقش كومو المنقولة عن سانّاتسارو"),
        ("medieval", HARAWI_FINDING, "S633", "archive-access.html#A52", "نسخة باريس من كتاب الهروي"),
        ("ottoman", MEKTUME_FINDING, "S634", "archive-access.html#A53", "ذكر ريحا في دفتر المهمة المكتومة"),
        ("modern", HANNA_FINDING, "S635", "witnesses.html#W126", "قانون إحداث إدلب وإحالة بلاغ ١٩٦١"),
        ("contemporary", TOUR_FINDING, "S636", "timeline.html#T561", "أريحا وجبل الأربعين في جولة دراسة المسار"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("inscription-and-district-reviews.json"))


def add_evidence(data):
    data["evidence"].extend([
        dict(id="D175", category="printed-book", title="إحالة فيسل إلى نقش كومو في الحاشية ٨٣",
             detail=FEISSEL_FINDING, refs="S631 S598", period="٤٠١م، تاريخ النقش",
             locator="Syria، ج٥٩، ص٣٣١، الحاشية ٨٣ أسفل العمود الأيسر.",
             url=FEISSEL_COMO_PAGE, state="linked-scan",
             limit="حاشية في مقارنة صيغة جنائزية؛ تعيين القرية الحديثة يبقى مسألة طبوغرافية.",
             rights="رابط إلى صورة الصفحة في أرشيف Persée."),
        dict(id="D176", category="transcription", title="ذكر قلعة في موضع ريحا في تفريغ الحكم ٢٠",
             detail=MEKTUME_FINDING, refs="S634 S627", period="أوائل جمادى الأولى ١٢٠٨هـ",
             locator="دفتر المهمة المكتومة ٢، الأصل ص٩؛ تفريغ يلماز ص٥٥–٥٦، الحكم ٢٠.",
             url=MEKTUME_STUDY, state="text-only",
             limit="خبر منقول داخل الحكم؛ تعيين موضع القلعة يحتاج إلى مقابلة الأصل والشواهد المحلية.",
             rights="رابط إلى التفريغ المعروض علنًا."),
        dict(id="D177", category="printed-book", title="حاشية خالد سلام التي تحيل إلى بلاغ نيسان ١٩٦١",
             detail=HANNA_FINDING, refs="S635 S517 S601", period="٥ نيسان ١٩٦١م، تاريخ البلاغ المنقول",
             locator="المرويات، ص٢٩٣، الحاشية ٣١٠ في أسفل الصفحة.",
             url=HANNA_P293, state="linked-scan",
             limit="الصورة للنص الناقل للإحالة؛ البحث عن أصل البلاغ مطلوب لفحص الأسماء والتاريخ الإداري.",
             rights="رابط إلى صورة المرويات في منشورات مركز لايبنتس للشرق الحديث."),
    ])


def add_comparisons(data):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    como = comparisons["W116"]
    como["finding"] += " " + FEISSEL_FINDING + " " + COMO_FINDING
    como["direct"].update({"S631": FEISSEL_COMO_PAGE, "S632": COMO_READING})
    como["links"].extend([
        ("evidence.html#D175", "صورة حاشية فيسل"),
        (COMO_CONCORDANCE, "فهرس مقابلات IG XIV 2300 وSEG"),
        (COMO_MUNICIPAL, "ذكر حفظ النقش في تقرير بلدية كومو"),
    ])
    como["sides"].extend([
        ("S631", "فيسل، ص٣٣١، حاشية ٨٣", "دراسة نقشية",
         "يستشهد بنقش كومو في مقارنة صيغة تأبينية ويذكر أفاميا.", "يحيل أيضًا إلى فِسِل، الرقم ٥٤."),
        ("S632", "بطاقة Annulei، نقلًا عن سانّاتسارو ٢٠٠١", "إعادة نشر قراءة نقشية",
         "تنقل رسم Ἀκεμενειοῦς من قراءة استعانت بصور قديمة.", "تعيين القرية الحديثة يبقى ترجيحًا."),
    ])
    comparisons["W27"]["links"].append(("archive-access.html#A52", "بطاقة نسخة باريس من الهروي"))
    comparisons["W118"]["links"].append(("witnesses.html#W126", "إحالة بلاغ تنفيذ إحداث محافظة إدلب"))
    comparisons["W87"]["links"].append(("witnesses.html#W126", "إحداث المحافظة وإحالة بلاغ التنفيذ"))
    data["comparisons"].append(dict(
        id="W126", title="إحداث محافظة إدلب بين قانون ١٩٥٧ وإحالة بلاغ ١٩٦١",
        question="ماذا يثبت نص الإحداث، وأي بلاغ تذكره الرواية الإدارية اللاحقة؟",
        finding=HANNA_FINDING,
        direct={"S635": HANNA_P293},
        links=[("evidence.html#D177", "صورة الحاشية ٣١٠"), ("archive-access.html#A54", "بيانات طلب أصل البلاغ"),
               ("sources.html#S517", "نص قانون الإحداث ٤٦٨")],
        sides=[
            ("S517", "قانون ٤٦٨، المادتان ١ و٣", "نص قانون منشور",
             "يحدد أقضية إدلب وجسر الشغور وحارم والمعرة، ويشترط الاعتمادات والملاكات.", "يؤرخ صدوره إلى ١٩٥٧."),
            ("S635", "المرويات، ص٢٩٣، حاشية ٣١٠", "إحالة في رواية مدونة",
             "ينقل خالد سلام رقم البلاغ وتاريخه ومطلع سنة التنفيذ بحسب ملاحظته.", "صورة البلاغ مطلوبة لفحص قائمة المواضع."),
        ],
    ))
