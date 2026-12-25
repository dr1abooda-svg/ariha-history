"""Locate the Dalloze witnesses and verify adjacent entries in the 1536 register."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from local_memory import DALLOZE_VIEW, add_photos, sort_timeline
from register_research import WADDINGTON, WADDINGTON_PDF


P578 = TD397_IMAGE + "#page=130"
P576 = TD397_IMAGE + "#page=131"
P738 = TD397_IMAGE + "#page=50"
WADD_NOTES = WADDINGTON_PDF + "#page=193"
WADD_TEXT = WADDINGTON_PDF + "#page=352"
VOGUE = "https://archive.org/download/syriecentralearc01vogu/syriecentralearc01vogu.pdf"
VOGUE_PLATE = VOGUE + "#page=257"
MASALIK = "https://ablibrary.net/book_content/b/10013/38"
DALLOZE_GUIDE = "https://syriaphotoguide.com/dellozeh-%D8%AF%D9%84%D9%84%D9%88%D8%B2%D8%A9/"

GREEK = (
    "نشر وادينغتون نصين يونانيين تحت الرقم ٢٦٦٦ أ وب باسم Dellouza. "
    "يضع دللوزة بين دير سنبل والبارة. وتقابل لوحة دو فوغويه ٣٩ رسمَي النصين ببابَي البيت الثاني "
    "في وصفه، الخارجي والداخلي. في الأول دعاء للبيت وساكنيه، وفي الثاني استعانة بالله وتمجيد. "
    "يبقى تعيين البيت والحجرين في الموقع وتأريخهما بحاجة إلى معاينة."
)
ENDOWMENT = (
    "في أسفل ص٥٧٨ من دفتر تحرير ٣٩٧، وفي ص٣٤٥ من النقل الرسمي، ترد مزرعة دير لوزة "
    "ضمن ناحية جبل بني عليم بصفة وقف كامل على زيني فرج بن علائي علي الكاشاني، وحاصلها ٨٠٠ آقجة. "
    "يأتي القيد بعد مزرعة الجرادة وقبل بداية ناحية مصياف. وتبقى حدود المزرعة بحاجة إلى حجة أو وصف حدود."
)
MATCH = (
    "يجعل وادينغتون Dellouza بين دير سنبل والبارة، وتضع بطاقة الصورة الجوية Dalloze في منطقة أريحا. "
    "ويصف دانيال ديمتر دللوزة في جبل الزاوية. يدعم تقارب الأسماء والمواضع ترجيح صلة الخرائب "
    "بمزرعة دير لوزة في تحرير ١٥٣٦. ويحتاج تعيين حدود المزرعة وربطها بالخرائب إلى شاهد جغرافي مباشر."
)
GOLD = (
    "في ص٥٧٦ من دفتر ٣٩٧، يلي حساب قرية كفرلاتا نص يجمع ثلاثة أرباعها وثلاثة أرباع قرية النيرب. "
    "يذكر النص أن الميري يضبط الحصتين، وأن صاحب الوقف يتلقى ٢٨٥ سكة سلطانية سنويًا "
    "ويضبط الميري الباقي بالآقجة. يرد مبلغ الذهب للحصتين في حكم واحد. "
    "وتحتاج معرفة سعر التحويل ومبلغ كل قرية إلى حساب مفصّل."
)
CONTROL = (
    "يستعمل نقل ص٧٣٨ من الدفتر «ولدِ او» و«برادرِ او» للإحالة إلى شخص في القيود السابقة، "
    "كما في قيدَي عوض وعلي بعد بير علي فقيه. وتشبه علامة «او» الرسم أسفل قيد أبي بكر "
    "في ص٥٣٥، السطر الثالث، الموضع الرابع من اليمين. لذلك روجعت قراءة داود الأولية "
    "ويحتاج تعيين الأب ومرجع الإحالة في قيد ريحا إلى قراءة مستقلة."
)
FORTS = (
    "يذكر ابن الأثير والنويري حصار كفرلاثا وبصرفوت في سياق ٥٤٢هـ. وفي الجزء ٢٧ من مسالك الأبصار "
    "يؤرّخ العمري خبر أسر جوسلين بسنة ٥٤٦هـ في ص٣٦، ثم يسمّي كفر لاثا ضمن ما تملّكه نور الدين بعد أسره "
    "في ص٣٧–٣٨. وتذكر حاشية ص٣٦ اختلاف تواريخ المؤرخين في خبر الأسر. "
    "تعيّن الصفحات نص تملّك كفرلاثا في رواية العمري، ويبقى تاريخ الواقعة وتملّك بصرفوت بحاجة إلى قرائن أخرى."
)
PHOTO = (
    "تُظهر لقطة جوية عمودية مفهرسة بسنة ١٩٣٠ خرائب وتجمع أبنية في حقول دللوزة. "
    "ترد على إطارها تسمية Kheurbèt Ellozé والرقم ٦٩٢/١٤. "
    "يبقى تحديد كل مبنى ومقابلة حدوده على الأرض بحاجة إلى مخطط مساحي."
)
FIELD = (
    "يصف دانيال ديمتر في معاينة مصوّرة نُشرت في ٣٠ كانون الأول ٢٠١٣ بيتين كبيرين "
    "عند الطرف الغربي من خرائب دللوزة وأبنية أصغر إلى الشرق. "
    "يصف التقرير حالة الموقع عند الزيارة. يحتاج تعيين البيت صاحب البابين المنقوشين إلى قرينة مستقلة."
)

SOURCES = [
    ("S241", "وادينغتون، نقشا دللوزة على بابين من بيت واحد", WADDINGTON, WADD_NOTES, "reference",
     "Inscriptions grecques et latines de la Syrie، ١٨٧٠، رقم ٢٦٦٦ أ وب. الشرح ص٦١٨ (الملف ص١٩٣)، والرسم ص٦٠٩ (الملف ص٣٥٢).",
     "قوبل رسم النصين ووصف البابين وتعريف الموضع بين دير سنبل والبارة.",
     "S92", "C237 C239", "G15", "L39", "T183"),
    ("S243", "دانيال ديمتر، دللوزة في معاينة مصوّرة", DALLOZE_GUIDE, DALLOZE_GUIDE, "reference",
     "Syria Photo Guide، ٣٠ كانون الأول ٢٠١٣، مادة Dellozeh.",
     "قُرئ وصف موضع البيتين واتجاههما بالنسبة إلى سائر الخرائب. التاريخ هو تاريخ نشر المادة.",
     "S243", "C239 C243", "G15", "L39", "T188"),
    ("S244", "العمري، كفر لاثا في قائمة المواضع بعد أسر جوسلين", MASALIK, MASALIK, "reference",
     "مسالك الأبصار في ممالك الأمصار، ج٢٧، ص٣٦–٣٨. اسم كفر لاثا في أول ص٣٨، وسنة الخبر في ص٣٦.",
     "قوبل امتداد الخبر عبر الصفحات الثلاث. تذكر حاشية ص٣٦ اختلاف المؤرخين في تأريخ الأسر.",
     "S237", "C234", "G15", "L03", "T184"),
    ("S245", "دو فوغويه، لوحة بيتي دللوزة والبابان المنقوشان", VOGUE + "#page=105", VOGUE_PLATE, "reference",
     "Syrie centrale، المجلد الأول، ص٨٧ (الملف ص١٠٥)، واللوحة ٣٩ (الملف ص٢٥٧).",
     "قوبل وصف البيتين ورسم الواجهة والمخطط، ونقل النصين فوق الباب الخارجي والباب الداخلي للبيت الثاني.",
     "S245", "C237 C239", "G15", "L39", "T183"),
]


def add_dalloze_and_register_readings(data, date):
    sources = {item["id"]: item for item in data["sources"]}
    for key, title, url, direct, kind, detail, check, work, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق", detail=detail,
            access="رابط لدى الحافظ أو الناشر", available=check, accessCode="read", statusDate=date,
            checkScope=check, workKey=work, sharedAccess=work if work != key else None,
            relatedClaims=claims.split(), relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["memory"].extend(add_photos(data, [DALLOZE_VIEW], date))
    photo = data["sources"][-1]
    photo.update(relatedClaims=["C239", "C242"], relatedGaps=["G15"], checkScope=PHOTO)
    data["timeline"][-1].update(description=PHOTO, claims="C242")
    for key in ("S01", "S03", "S27"):
        sources[key]["relatedClaims"].extend(["C238", "C240"])
    sources["S03"]["relatedClaims"].append("C241")
    sources["S01"]["relatedClaims"].append("C241")
    index = next(index for index, item in enumerate(data["claims"]) if item[0] == "C234")
    key, topic, period, title, _, level, refs = data["claims"][index]
    data["claims"][index] = (key, topic, period, title, FORTS, level, refs + " S244")
    data["claims"].extend([
        ("C237", "النقوش والعمارة", "نقشان بلا تاريخ صريح؛ النشر ١٨٧٠م", "كتابتان يونانيتان على بابين في دللوزة",
         GREEK, "verified", "S241 S245"),
        ("C238", "الأوقاف والجباية", "٩٤٣هـ / ١٥٣٦م", "مزرعة دير لوزة ووقف الكاشاني",
         ENDOWMENT, "verified", "S27 S03"),
        ("C239", "أسماء المواضع", "١٥٣٦م و١٨٧٠م و١٩٣٠م و٢٠١٣م", "ترجيح صلة مزرعة دير لوزة بخرائب دللوزة",
         MATCH, "inferred", "S27 S241 S242 S243"),
        ("C240", "الوقف والعملات", "٩٤٣هـ / ١٥٣٦م", "٢٨٥ سلطانيًا سنويًا في قيد حصتي كفرلاتا والنيرب",
         GOLD, "verified", "S27 S03"),
        ("C241", "قراءة القيود الاسمية", "٩٤٣هـ / ١٥٣٦م", "علامة الإحالة في عينة من تحرير ريحا",
         CONTROL, "inferred", "S03 S01"),
        ("C242", "التصوير الجوي", "١٩٣٠م بحسب الفهرس", "دللوزة في اللقطة الجوية ٢٢٦٧٢",
         PHOTO, "verified", "S242"),
        ("C243", "معاينة العمارة", "٣٠ كانون الأول ٢٠١٣م، تاريخ النشر", "بيتان كبيران في معاينة دللوزة",
         FIELD, "verified", "S243"),
    ])
    farm = next(item for item in data["farms"] if item["id"] == "F14")
    farm["note"] += "؛ ترجيح المطابقة بدللوزة في بطاقة الموضع L39"
    data["places"].append(dict(
        id="L39", name="دللوزة ومزرعة دير لوزة", lat=None, lon=None, kind="context", coordSource="",
        coordURL="", period="نقوش يونانية، ١٥٣٦ و١٩٣٠ و٢٠١٣م", description=MATCH,
        refs="S27 S241 S242 S243 S245", claims="C237 C238 C239 C242 C243", gaps="G15",
        aliases="دللوزة دير لوزة Dellouza Dellozeh Dalloze Kheurbèt Ellozé Deyr-Lûze",
        state="inferred", coordState="تعيين الخرائب في وصفين وصورة؛ حدود المزرعة التاريخية غير معيّنة",
    ))
    for key, era, period, title, text, refs, claim, places, gaps, years, kind in [
        ("T183", "ancient", "كتابتان بلا تاريخ صريح", "كتابتان على بابي بيت في دللوزة", GREEK, "S241 S245",
         "C237", "L39", "G15", None, "كتابة غير مؤرخة"),
        ("T184", "medieval", "٥٤٦هـ / ١١٥١–١١٥٢م عند العمري", "كفر لاثا في قائمة العمري بعد أسر جوسلين", FORTS,
         "S237 S244", "C234", "L03", "G15", (1151, 1152), "سنة الرواية عند العمري"),
        ("T185", "early", "٩٤٣هـ / ١٥٣٦م", "وقف مزرعة دير لوزة في جبل بني عليم", ENDOWMENT, "S03 S27",
         "C238", "L39 L15", "G15", (1536, 1536), "سنة قيد الدفتر"),
        ("T186", "early", "٩٤٣هـ / ١٥٣٦م", "قيد سلطانيات كفرلاتا والنيرب", GOLD, "S03 S27",
         "C240", "L03", "G08", (1536, 1536), "سنة قيد الدفتر"),
        ("T188", "modern", "٣٠ كانون الأول ٢٠١٣م", "معاينة مصوّرة لبيوت دللوزة", FIELD, "S243",
         "C243", "L39", "G15", (2013, 2013), "تاريخ نشر المعاينة"),
    ]:
        data["timeline"].append(dict(
            id=key, era=era, period=period, title=title, description=text, level="verified",
            refs=refs, claims=claim, places=places, gaps=gaps, archive="", topic=title, dateKind=kind,
            gregorianRange=years,
        ))
    sort_timeline(data)
    add_evidence_and_comparisons(data)
    update_articles(data)
    apply_gap_reviews(data, Path("dalloze-and-register-reviews.json"))
    for gap in data["gaps"]:
        extra = {"G02": "C241", "G08": "C240", "G15": "C234 C237 C238 C239 C242 C243"}.get(gap["id"])
        if extra:
            gap["claims"] = " ".join(dict.fromkeys(gap["claims"].split() + extra.split()))


def add_evidence_and_comparisons(data):
    data["evidence"].extend([
        dict(id="D32", category="aerial-photo", period="١٩٣٠م، بحسب الحافظ", title="دللوزة كما تظهر في الصورة الجوية",
             detail=PHOTO, refs="S242", locator="IFPO 22672؛ HAL 02521171؛ رقم الإطار ٦٩٢/١٤",
             url=DALLOZE_VIEW["link"], state="linked-scan", limit="موضع الالتقاط تقريبي في بطاقة الحافظ.",
             rights="Licence Ouverte 1.0، صورة جيش المشرق ضمن مجموعة المعهد الفرنسي للشرق الأدنى."),
        dict(id="D33", category="archival-copy", period="٩٤٣هـ / ١٥٣٦م", title="قيد ٢٨٥ سلطانيًا لكفرلاتا والنيرب",
             detail=GOLD, refs="S03 S27", locator="الأصل ص٥٧٦، أسفل اليمين؛ الملف ص١٣١",
             url=P576, state="linked-scan", limit="الحكم يجمع حصتين ويذكر دفعًا سنويًا إجماليًا.",
             rights="رابط إلى النسخة المصوّرة لدى الأرشيف العثماني."),
        dict(id="D34", category="archival-copy", period="٩٤٣هـ / ١٥٣٦م", title="علامة الإحالة في صورة ص٧٣٨ ونقلها",
             detail=CONTROL, refs="S03 S01", locator="ص٧٣٨ من الأصل، الملف ص٥٠؛ ص٤٠٣ من النقل، الملف ص٤١١",
             url=P738, state="linked-scan", limit="المثال الضابط من دفتر تركمان حلب. تعيين مرجع الإحالة في ريحا يحتاج إلى فحص.",
             rights="رابط إلى النسخة المصوّرة لدى الأرشيف العثماني."),
        dict(id="D35", category="printed-book", period="القرن التاسع عشر، تاريخ النشر",
             title="مخطط بيت دللوزة ورسم الكتابتين في اللوحة ٣٩", detail=GREEK, refs="S245 S241",
             locator="دو فوغويه، المجلد الأول، اللوحة ٣٩، الملف ص٢٥٧", url=VOGUE_PLATE, state="linked-scan",
             limit="يوثّق دو فوغويه البابين ورسم النصين في البيت الثاني. موضع البيت في الخرائب يحتاج إلى مقابلة.",
             rights="رابط إلى طبعة من القرن التاسع عشر رقمنها Internet Archive."),
        dict(id="D36", category="archival-copy", period="٩٤٣هـ / ١٥٣٦م", title="قيد الوقف على دير لوزة",
             detail=ENDOWMENT, refs="S03 S27", locator="الأصل ص٥٧٨، آخر خانة في العمود الأيسر، الملف ص١٣٠",
             url=P578, state="linked-scan", limit="اسم المزرعة ونوع الوقف والحاصل في السطر. حدود الأرض غير معيّنة.",
             rights="رابط إلى النسخة المصوّرة لدى الأرشيف العثماني."),
    ])
    comparisons = {item["id"]: item for item in data["comparisons"]}
    comparisons["W42"]["finding"] = FORTS
    comparisons["W42"]["links"].append(("timeline.html#T184", "خبر تملّك كفرلاثا عند العمري"))
    comparisons["W42"]["sides"].append((
        "S244", "مسالك الأبصار، ج٢٧ ص٣٦–٣٨", "ذكر التملّك في الرواية",
        "يظهر اسم كفر لاثا ص٣٨ بين المواضع التي ملكها نور الدين بعد أسر جوسلين.",
        "يوثّق تملّك كفر لاثا في سياق رواية العمري، ويختلف تاريخ الأسر عند مؤرخين آخرين.",
    ))
    comparisons["W13"]["links"].append(("evidence.html#D33", "سكة السلطاني في قيد كفرلاتا والنيرب"))
    data["comparisons"].extend([
        dict(id="W44", title="دللوزة بين النقوش وصورة الخرائب ودفتر الوقف",
             question="ما الذي يدعم مطابقة دير لوزة في الدفتر مع خرائب دللوزة؟", finding=MATCH,
             links=[("map.html#L39", "بطاقة الموضع"), ("evidence.html#D32", "الصورة الجوية"),
                    ("evidence.html#D35", "مخطط البيت والنقشان"), ("evidence.html#D36", "صورة قيد مزرعة دير لوزة")],
             sides=[
                 ("S241", "شرح ٢٦٦٦ أ وب، ص٦١٨ ورسمهما ص٦٠٩", "نقل نقشين",
                  "يسمّي Dellouza بين دير سنبل والبارة ويضع النقشين على بابين في بيت واحد.", "موضع البيت في الخرائب يحتاج إلى تعيين."),
                 ("S245", "ص٨٧ واللوحة ٣٩", "رسم واجهة ومخطط ونقشان",
                  "ينسب الكتابتين إلى البابين الخارجي والداخلي للبيت الثاني في الوصف.", "يحتاج موضع البيت إلى مقابلة مع المشهد الجوي."),
                 ("S27", "تحرير ٣٩٧، الأصل ص٥٧٨، النقل ص٣٤٥", "قيد مزرعة",
                  "يذكر دير لوزة في ناحية جبل بني عليم وقفًا وحاصلًا قدره ٨٠٠ آقجة.", "تحتاج حدود المزرعة إلى قرينة مستقلة."),
                 ("S242", "IFPO 22672، فهرسة ١٩٣٠", "صورة جوية عمودية",
                  "تظهر أبنية وقطع أرض تحمل صورتها اسم خرائب دللوزة.", "موضع تصويرها تقريبي في الفهرس."),
                 ("S243", "مادة دللوزة، منشورة في ٢٠١٣", "معاينة ميدانية منشورة",
                  "تصف بيتين عند طرف البلدة الأثرية الغربي.", "مواد المعاينة تحتاج مقابلة مع موضع تصوير الأبواب."),
             ]),
        dict(id="W45", title="مقابلة علامة الإحالة في قيود الأسماء",
             question="كيف يميز الدليل بين اسم أب مكتوب وعلامة إحالة؟", finding=CONTROL,
             links=[("td397.html#AR11", "موضع اسم أبي بكر"), ("evidence.html#D34", "الصفحة المقارنة")],
             sides=[
                 ("S03", "ص٥٣٥، السطر الثالث، المجموعة الرابعة من اليمين", "قراءة أولية",
                  "تظهر مجموعة رسم أسفل اسم أبي بكر شبيهة بعلامة الإحالة.", "مرجع الإحالة في السطر غير معيّن."),
                 ("S01", "ص٤٠٣، الملف ص٤١١، مقابل ص٧٣٨ المصوّرة", "نقل تحريري مفصّل",
                  "يورد في أول جماعة طاشباش عوضًا ولدِ او وعليًا برادرِ او.", "ترتبط القراءتان بجماعة تركمان حلب."),
             ]),
    ])


def update_articles(data):
    articles = {article["id"]: article for article in data["articles"]}
    medieval = articles["medieval"]
    medieval["text"] = [
        (FORTS, "S107 S236 S237 S244") if refs == "S107 S236 S237" else (text, refs)
        for text, refs in medieval["text"]
    ]
    medieval["refs"] += " S244"
    medieval["related"].append(("timeline.html#T184", "تملّك كفر لاثا في رواية العمري"))
    for key, paragraph, refs, href, label in [
        ("ancient", GREEK, "S241 S245", "evidence.html#D35", "مخطط البيت والنقشان اليونانيان في دللوزة"),
        ("ottoman", ENDOWMENT + " " + GOLD, "S03 S27", "evidence.html#D33", "وقف المزرعة وسلطانيات كفرلاتا"),
        ("modern", PHOTO, "S242", "memory.html#M09", "دللوزة في صورة سنة ١٩٣٠"),
        ("contemporary", FIELD, "S243", "timeline.html#T188", "البيوت في معاينة دللوزة"),
    ]:
        article = articles[key]
        article["text"].append((paragraph, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
