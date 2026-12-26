"""Connect a register variant, survey context, and mapped places around Ariha."""

from pathlib import Path

from ariha_and_kafr_ziba_witnesses import ZIBA_ORIGINAL, ZIBA_TEXT
from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from map_and_inscription_research import HAMA_CATALOG, HAMA_MAP
from photographs_and_historical_locators import INDEX
from yearbook_series_and_survey_records import REVIEW_DATE


WEBER = "https://escholarship.org/uc/item/2542n1ng"
WEBER_TEXT = (
    "https://www.academia.edu/41536612/Changing_Environments_Social_Adaptations_Divergent_Trajectories"
    "_The_Application_of_Socio_Natural_Systems_Thinking_and_Geospatial_Modeling_to_the_Late_Bronze_Iron"
    "_Age_Transition_in_West_Central_Syria_ca_1350_750_BCE"
)
MASTUMA_BOOK = "https://ge.nii.ac.jp/ncid/BB01359455"
SUMMAQ_TEXT = "https://turath.io/book/1160?page=541"
SUMMAQ_VARIANT = "https://www.masaha.org/book/view/4415/page/495"
ASTAMEK_ORIGINAL = TD397_IMAGE + "#page=145"
ASTAMEK_INDEX = INDEX + "#page=150"
ENCED_INDEX = INDEX + "#page=845"
WORKSHOP = "https://pdfcoffee.com/wave-2017-syria-the-making-of-the-future-4-pdf-free.html"
IUAV_SERIES = (
    "https://air.iuav.it/retrieve/de164c2a-80ab-60ee-e053-3a05fe0a7787/ALEPPO_%202017_low.pdf#page=68"
)

SURVEY_FINDING = (
    "ينقل مارتن فيبر عن تقرير أكيرا تسونيكي نتائج مسح البعثة اليابانية حول تل المسطومة سنة ١٩٩٣. "
    "شمل المسح التلال السكنية ضمن نحو ١٥ كم من المسطومة وسجّل ٢٢ موقعًا، ويصف فيبر التقرير بأنه يضم "
    "قياسات وخرائط طبوغرافية للمواقع. تساعد هذه الإحالة في طلب خريطة تل كفر نجد وتفاصيل لُقاه "
    "ومقارنتها برمز التل في خريطة نيشياما."
)
SUMMAQ_FINDING = (
    "تسمّي طبعة الفرقان من بغية الطلب قرية إصطمك في جبل السماق، وينسب ابن العديم فيها بناء منشأة كبيرة للماء على قناطر إلى الروم. "
    "وتقابل حاشية المحقق إصطمك بالمسطومة الحديثة اعتمادًا على المعجم الجغرافي. ويعمّم النص المتاح عبر موقع مساحة "
    "وصف المنشأة على بعض القرى. يساند قيد Astamek العثماني وجود الاسم في جبل السماق. "
    "تحتاج نسبة القناطر إلى معلم باقٍ إلى مسح موضعي، ووصف بئر كفر نجد يرد في فصل مستقل."
)
ENCED_FINDING = (
    "يرد قيد Kefr-Enced بعد قيد Kefr-Zibv[a] على ص٥٤٤ من تحرير حلب ٣٩٧، في ناحية جبل السماق. "
    "يصفه التفريغ بوقف قانبك الرماح، ويورد ٢٢ خانة وثلاثة مجردين وإمامًا. ويسجل ١٦٬٠٠٠ آقجة تحت مال الديموس، "
    "و١٬٢٠٠ في مجموع رسوم الخاص الشاهي، و١٣٠ في بند بادِهوا مستقل. وتحيل الحاشية ١٠٠٤ إلى TD 93 ص٥٦٥ "
    "وإلى صيغة Kefr-Neced في TD 1040 ص٩٠٢. ترجّح هذه الصيغة والناحية صلة القيد بكفر نجد، وصورتا القيدين المحال إليهما قيد التحقق."
)
ASTAMEK_FINDING = (
    "يسجل تحرير حلب ٣٩٧ في القيد الثاني من ص٥٤٦ قرية Astamek، وتعود إحالة تبعيتها إلى ناحية جبل السماق المذكورة في القيد السابق. "
    "وفي التفريغ ٤١ خانة و١٠ مجردين وإمام واحد. ويظهر في تفصيل الحصص بند عشر زيتون القرية "
    "الموقوف على الحرمين بمقدار ٢٥٠ آقجة سنويًا. يساند رسم الاسم والتبعية تعيين إصطمك التي وصفها ابن العديم. "
    "وتحيل طبعة الفرقان إلى المسطومة الحديثة، بينما يحتاج موقع القناطر ووحدة تقدير زيت أريحا إلى شواهد خاصة بكل منهما."
)
MAP_FINDING = (
    "تُظهر لوحة اللاذقية–حماة لسنة ١٩٤٣ Kafer Ziba جنوب غربي أريحا، شرق خط لامبرت ٢٣ وجنوب خط ٤٣. "
    "وتضع Kafer Najd شمال خط ٤٣، شمال غربي أريحا. وتتوافق قراءة موضعي الرمزين مع مرجعي دليل ١٩٤٥ "
    "231-427 لكفر زيبا و231-430 لكفر نجد. وهما مرجعان على شبكة اللوحة، ويحتاج تحويلهما إلى إحداثيات حديثة إلى معايرة."
)
WORKSHOP_FINDING = (
    "نشر فريق Plan Collectif وجامعة إيوآف في البندقية سنة ٢٠١٧ كتيّب In Between عن أريحا. وتسمّي إحدى خرائطه "
    "أريحا وكفر نجد. وتعرض صفحات المشروع فيلم الورشة ومقترحات الطلبة للحدائق ومواقع اللقاء، مستندة إلى مقابلات "
    "مع طلبة ومهنيين سوريين وغيرهم. توثّق النشرة عمل الورشة في تلك السنة، ويحتاج إثبات تنفيذ المقترحات إلى وثيقة مستقلة."
)


def add_mastuma_and_summaq_witnesses(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S578", "C564", "T503", "ancient", "تغطية مسح تلال المسطومة",
         "١٩٩٣م، تاريخ المسح الأثري", (1993, 1993), "نطاق مسح البعثة اليابانية حول تل المسطومة",
         SURVEY_FINDING, WEBER, WEBER_TEXT, "study",
         "مارتن كريستوف فيبر، أطروحة جامعة كاليفورنيا في بيركلي، ٢٠١٧، ص٨٣؛ إحالة إلى تسونيكي ٢٠٠٩.",
         "S578", "S573 S136", "L30 L35", "G15", "", "سنة المسح الأثري",
         "verified", "قُرئ وصف المسح في الأطروحة. سجل المواقع المفصّل في نشر تسونيكي قيد الوصول."),
        ("S579", "C565", "T504", "medieval", "منشآت الماء في قرى جبل السماق",
         "القرن الثالث عشر الميلادي، عصر المؤلف", (1200, 1299), "قناطر الماء في وصف ابن العديم لجبل السماق",
         SUMMAQ_FINDING, SUMMAQ_TEXT, SUMMAQ_TEXT, "edition",
         "ابن العديم، بغية الطلب في تاريخ حلب، طبعة الفرقان، «ذكر جبل السماق»، صفحة العرض ٥٤١، الحاشية ٦.",
         "S09", "S185 S574", "L16 L30", "G10 G15", "", "عصر المؤلف",
         "verified", "قُرئ اسم إصطمك وحاشية تعيينها، وقوبل الموضع بالنص المتاح في موقع مساحة."),
        ("S580", "C566", "T505", "early", "قيد كفر أنجد وإحالات كفر نجد",
         "٩٤٣هـ / ١٥٣٦م، تاريخ التحرير", (1536, 1536), "كفر أنجد في أصل تحرير حلب ٣٩٧",
         ENCED_FINDING, ZIBA_ORIGINAL, ZIBA_ORIGINAL, "edition",
         "TD 397 ص٥٤٤، ثاني قيد في الصفحة اليمنى، الملف المصوّر ص١٤٦؛ التفريغ ص٣٣٦، الملف ص٣٤٤، حاشية ١٠٠٤.",
         "S03", "S563 S575 S185 S571", "L16 L35", "G03 G15", "td397", "سنة التحرير",
         "verified", "قوبل القيد الثاني بالتفريغ. صيغة ١٥٢٦ من نقل المحقّق، ومطابقة كفر نجد ترجيح."),
        ("S581", "C567", "T506", "modern", "موضعا كفر زيبا وكفر نجد بشبكة لامبرت",
         "نيسان ١٩٤٣م، تاريخ اللوحة", (1943, 1943), "كفر زيبا وكفر نجد على لوحة اللاذقية–حماة",
         MAP_FINDING, HAMA_CATALOG, HAMA_MAP, "historicmap",
         "Lattaquie–Hama، نيسان ١٩٤٣، مقياس ١:٢٠٠٬٠٠٠؛ قطاع أريحا حول تقاطع خطي لامبرت ٢٣ و٤٣.",
         "S109", "S109 S576 S571", "L01 L35", "G15", "", "تاريخ طبع اللوحة",
         "verified", "قوبل موضعا الاسمين والرمزان في اللوحة بمرجعي لامبرت في دليل ١٩٤٥."),
        ("S582", "C568", "T507", "modern", "دراسات إعادة تأهيل أريحا",
         "تشرين الثاني ٢٠١٧م، تاريخ نشر الكتيّب", (2017, 2017), "ورشة التصميم لأريحا في البندقية",
         WORKSHOP_FINDING, IUAV_SERIES, WORKSHOP, "book",
         "Plan Collectif، In Between، W.A.Ve. 2017، Incipit Editore وجامعة Iuav، ص١١–١٦ و١٩–٣٠؛ ISBN 9788899243395.",
         "S582", "S142 S203", "L01 L35", "G15", "", "تاريخ نشر أعمال الورشة",
         "verified", "قُرئت صفحات الكتيّب في النسخة النصية وظهر اسم الفريق في مجلد موازٍ بمستودع الجامعة."),
        ("S583", "C569", "T508", "early", "إصطمك في تحرير جبل السماق",
         "٩٤٣هـ / ١٥٣٦م، تاريخ التحرير", (1536, 1536), "قرية Astamek وعشر الزيتون في تحرير ٣٩٧",
         ASTAMEK_FINDING, ASTAMEK_ORIGINAL, ASTAMEK_ORIGINAL, "edition",
         "TD 397 ص٥٤٦، القيد الثاني، الملف المصوّر ص١٤٥؛ التفريغ الرسمي ص٣٣٦–٣٣٧، الملف ص٣٤٤–٣٤٥.",
         "S03", "S579 S563", "L16 L30", "G03 G08 G10 G15", "td397", "سنة التحرير",
         "verified", "قوبل رأس القيد وموضع بند الزيتون بالتفريغ. تعيين منشأة الماء يحتاج إلى مسح خاص."),
    ])
    add_evidence(data)
    add_comparisons(data)
    update_early_register_locator(data)
    add_article_entries(data, [
        ("ancient", SURVEY_FINDING, "S578", "archive-access.html#A47", "سجل مسح التلال حول المسطومة"),
        ("medieval", SUMMAQ_FINDING, "S579", "evidence.html#D138", "قناطر الماء في وصف جبل السماق"),
        ("ottoman", ENCED_FINDING, "S580", "witnesses.html#W107", "كفر أنجد وإحالتا كفر نجد"),
        ("ottoman", ASTAMEK_FINDING, "S583", "witnesses.html#W108", "قيد إصطمك وعشر الزيتون"),
        ("modern", MAP_FINDING, "S581", "evidence.html#D140", "موضعا كفر زيبا وكفر نجد على لوحة ١٩٤٣"),
        ("contemporary", WORKSHOP_FINDING, "S582", "timeline.html#T507", "مشروع ورشة أريحا لسنة ٢٠١٧"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("mastuma-and-summaq-reviews.json"))


def add_evidence(data):
    for key, category, title, detail, refs, period, locator, url, state, limit, rights in [
        ("D138", "printed-book", "إصطمك وقناطر الماء في وصف جبل السماق", SUMMAQ_FINDING,
         "S579 S185 S583", "القرن الثالث عشر", "بغية الطلب، طبعة الفرقان، «ذكر جبل السماق»، الحاشية ٦.",
         SUMMAQ_TEXT, "text-only", "تربط حاشية المحقق إصطمك بالمسطومة. تحتاج القناطر إلى شاهد ميداني.",
         "رابط إلى النص الرقمي المحقّق."),
        ("D139", "manuscript", "ثاني قيود ص٥٤٤ من تحرير حلب ٣٩٧", ENCED_FINDING,
         "S580 S575 S563", "٩٤٣هـ / ١٥٣٦م", "آخر ص٥٤٤، الملف المصوّر ص١٤٦؛ التفريغ ص٣٣٦، الحاشية ١٠٠٤.",
         ZIBA_ORIGINAL, "linked-scan", "قوبل أصل ٣٩٧ بتفريغه. موضعا TD 93 وTD 1040 معروفان بإحالة المحققين.",
         "رابط إلى النسخة المصوّرة لدى الأرشيف العثماني."),
        ("D140", "original-map", "كفر زيبا وكفر نجد في قطاع أريحا من لوحة ١٩٤٣", MAP_FINDING,
         "S581 S109 S576 S571", "نيسان ١٩٤٣م", "قطاع تقاطع خطي لامبرت ٢٣ و٤٣ ومفتاح قراءة الشبكة.",
         HAMA_MAP, "linked-scan", "مرجعا الدليل على شبكة لامبرت، ويحتاج إسقاطهما على خريطة حديثة إلى معايرة.",
         "رابط إلى صورة اللوحة لدى مكتبات جامعة تكساس."),
        ("D141", "manuscript", "صورة قيد Astamek في أصل تحرير حلب ٣٩٧", ASTAMEK_FINDING,
         "S583 S579", "٩٤٣هـ / ١٥٣٦م", "TD 397 ص٥٤٦، القيد الثاني، الملف المصوّر ص١٤٥.",
         ASTAMEK_ORIGINAL, "linked-scan", "بند عشر الزيتون خاص بالقرية. موقع القناطر يحتاج إلى شاهد مستقل.",
         "رابط إلى النسخة المصوّرة لدى الأرشيف العثماني."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, detail=detail, refs=refs, period=period,
            locator=locator, url=url, state=state, limit=limit, rights=rights,
        ))


def add_comparisons(data):
    cases = {entry["id"]: entry for entry in data["comparisons"]}
    ziba = cases["W105"]
    ziba["finding"] += " " + MAP_FINDING
    ziba["direct"]["S581"] = HAMA_MAP
    ziba["links"].append(("evidence.html#D140", "الرمزان على لوحة ١٩٤٣"))
    ziba["sides"].append((
        "S581", "لوحة ١٩٤٣، قطاع أريحا، خطا ٢٣ و٤٣", "خريطة تاريخية",
        "تظهر كفر زيبا إلى الجنوب من خط ٤٣ ويوافق موضعها مرجع 231-427.",
        "المرجع الشبكي منشور في الدليل اللاحق.",
    ))
    survey = cases["W106"]
    survey["direct"]["S578"] = WEBER_TEXT
    survey["links"].append(("archive-access.html#A47", "موضع سجل المسح الميداني"))
    survey["sides"].append((
        "S578", "أطروحة فيبر، ص٨٣", "وصف سجل المسح",
        "يعيّن سنة المسح ونطاقه ويحدد طبيعة الخرائط المنشورة في تقريره.",
        "تحتاج صفحة تل كفر نجد إلى مقابلة تقرير تسونيكي.",
    ))
    data["comparisons"].append(dict(
        id="W107", title="كفر نجد وكفر أنجد في جغرافية جبل السماق",
        question="ما القرائن التي تصل كفر أنجد في التحرير بكفر نجد التي تصفها المصادر الأخرى؟",
        finding=ENCED_FINDING + " " + MAP_FINDING,
        direct={"S580": ZIBA_ORIGINAL, "S581": HAMA_MAP},
        links=[("evidence.html#D139", "صورة القيد الثاني في ص٥٤٤"),
               (ZIBA_TEXT, "التفريغ الرسمي والحاشية ١٠٠٤"), (ENCED_INDEX, "دليل المواضع العثمانية، ص٨٣٧"),
               ("archive-access.html#A46", "مواضع الصفحات في الأصول"),
               ("witnesses.html#W27", "أوصاف مياه كفر نجد")],
        sides=[
            ("S185", "بغية الطلب، وصف كفر نجد", "نص جغرافي",
             "يسمّي كفر نجد قريةً من قرى جبل السماق ويصف بئرها غرب التجمع.",
             "تعيين البئر في الميدان قيد البحث."),
            ("S580", "TD 397 ص٥٤٤؛ الحاشية ١٠٠٤ من التفريغ", "قيد أصل وإحالتان",
             "يقرأ المحققون Kefr-Enced ويحيلون إلى Kefr-Neced في TD 1040 ص٩٠٢ وإلى TD 93 ص٥٦٥.",
             "يلزم فحص ص٩٠٢ وص٥٦٥ من الدفترين على حدة."),
            ("S581", "لوحة ١٩٤٣، قطاع أريحا", "خريطة تاريخية",
             "تسمي كفر نجد وكفر زيبا في موضعين على جانبي خط ٤٣.",
             "التوافق الجغرافي يدعم الترجيح، وتحديد استمرار التجمع يحتاج إلى وثائق وسيطة."),
        ],
    ))


    data["comparisons"].append(dict(
        id="W108", title="إصطمك بين وصف قناطر الماء وتحرير جبل السماق",
        question="ما الذي يسند تعيين إصطمك بالمسطومة، وأين تبقى فجوة التحقق الميداني؟",
        finding=SUMMAQ_FINDING + " " + ASTAMEK_FINDING,
        direct={"S579": SUMMAQ_TEXT, "S583": ASTAMEK_ORIGINAL},
        links=[("evidence.html#D138", "وصف القناطر وحاشية تعيين المسطومة"),
               (SUMMAQ_VARIANT, "الرسم الآخر في موقع مساحة"), (ASTAMEK_INDEX, "القرية في فهرس المواضع العثمانية"),
               (ZIBA_TEXT, "التفريغ الرسمي، ص٣٣٦–٣٣٧"), ("evidence.html#D141", "صورة أصل قيد القرية")],
        sides=[
            ("S579", "ذكر جبل السماق، طبعة الفرقان، الحاشية ٦", "وصف جغرافي وتحقيق",
             "يسمّي النص إصطمك ويصف منشأة الماء. تعيّن الحاشية القرية بالمسطومة الحديثة.",
             "الحاشية تعيّن القرية، وموضع القناطر يحتاج إلى معاينة."),
            ("S583", "TD 397 ص٥٤٦، ثاني قيد، الملف ص١٤٥", "قيد عثماني",
             "يثبت رسم Astamek في جبل السماق ويصف عشر زيتون القرية.",
             "القيد يخص الجباية، وتحديد منشأة الماء يحتاج إلى دليل موضعي."),
        ],
    ))


def update_early_register_locator(data):
    event = next(item for item in data["timeline"] if item["id"] == "T06")
    event.update(description=(
        "تعيّن ص٥٦٥ لإحالة كفر أنجد من الحاشية ١٠٠٤ في تفريغ تحرير ٣٩٧. "
        "تحتاج الإحالة إلى صورة ص٥٦٥، ويظل موضع قيد بلدة أريحا قيد البحث."
    ), refs="S04 S580", level="indirect")
