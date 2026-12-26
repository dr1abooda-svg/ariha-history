"""The 1420 waqf locator and dated evidence for Ariha and Jabal al-Zawiya."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from waterworks_and_court_research import BUTLER

LOISEAU = "https://doi.org/10.4000/beo.896"
LOISEAU_WAQF = "https://journals.openedition.org/beo/pdf/896#page=9"
KUNUZ = "https://s2.ketabonline.com/uploads/2020/04/2689361849082254640.pdf"
MAP_1926 = "https://commons.wikimedia.org/wiki/File:Carte_de_Syrie_et_du_Liban_1926_-_B.T_Bureau_Topographique_de_l%27A.F.L._Arm%C3%A9e_fran%C3%A7aise_du_Levant_-_btv1b530794129.jpg"
SUNBUL_REPORT = "https://hpi.tda-sy.org/uploads/reports/pdf/U3zeJg6wibVMxnBYCAoCFMsaMLG52hmK2M6Sx3T3.pdf"

WAQF_LOCATOR = (
    "في تعداد أوقاف الشام بحجة المؤيد شيخ سنة ٨٢٣هـ / ١٤٢٠م، يورد جوليان لوازو قرية يكتب اسمها "
    "بحروف لاتينية Arbiḥā في أعمال حلب، ويعيّن موضعها في البند ١١، الأسطر ٤٣٠–٤٣٥ من الحجة ٩٣٨ قديم. "
    "يرجّح القيد العثماني لوقف نفس ريحا على جامع المؤيد سنة ١٥٣٦ أن الموضع هو أريحا السورية. "
    "وتبقى مقابلة الرسم العربي وحدود الأملاك في صورة الحجة، وتعيين حصة ريحا من الإيراد، قيد البحث."
)
KARSANI = (
    "في «جبل أريحا» من كنوز الذهب يذكر سبط ابن العجمي جامع البلدة ومساجدها وخانقاه للصوفية، "
    "ويصف نزول ماء عين الكرساني وتوزّعه في الجامع والآبار. ويذكر ابن العديم استعمال الماء للشرب والحمّام "
    "في وصفه الأسبق. ويُرجع محقق بغية الطلب خبر سبط ابن العجمي عن العين إلى ابن العديم. "
    "تظل مطابقة العين والقنوات واستعمالاتها بمواضع اليوم قيد التحقيق."
)
SUNBUL_CHURCH = (
    "نشر بتلر سنة ١٩٠٣ صورة الواجهة الغربية لكنيسة دير سنبل ومخططها في الشكل ٣٢، "
    "ووصف ثلاثة مداخل غربية، على اثنين منها نحت نباتي. وأدرجها ضمن عمارة القرن الرابع في تصنيفه. "
    "يوثق التقرير هيئة الكنيسة كما رآها، وتحتاج سنة البناء إلى شاهد مؤرّخ مستقل."
)
IDLIB_MAP = (
    "تُظهر لوحة مكتب طبوغرافيا جيش المشرق الفرنسي لسنة ١٩٢٦ قضاء إدلب داخل ولاية حلب، وتضع قضاء "
    "معرة النعمان جنوبه وقضاء جسر الشغور غربه. والمقياس نحو ١:١٬٣٣٣٬٠٠٠، وحدود الرسم على مستوى الأقضية. "
    "يسمّي جدول ١٩٣٣ أريحا ناحية في قضاء إدلب، وتظهر باسم Rîha على لوحة اللاذقية–حماة المفصّلة سنة ١٩٤٣."
)
SUNBUL_DAMAGE = (
    "قارن تقرير مبادرة حماية التراث عن دير سنبل بين صور جولة ١٦ نيسان ٢٠١٥ وصور معاينة ٥ تشرين الأول ٢٠١٧، "
    "وسجّل فقدان بناء حجري من الموقع مقارنةً بصور الجولة الأولى. يربط التقرير الصور بالبناء المصوّر من "
    "الجهة الجنوبية الشرقية. وتعيّنه مقابلة المخطط والصور في الشاهد W104 بالمبنى الغربي من المنزل ١."
)

SOURCES = [
    ("S224", "جوليان لوازو، موضع قرية Arbiḥā في حجة المؤيد شيخ", LOISEAU, LOISEAU_WAQF, "study",
     "Bulletin d’études orientales، المجلد ٦١، ٢٠١٢، ص١٦٣–١٨٩. ص١٧٠، بند ١١؛ وص١٦٩، الحاشيتان ٣٤ و٣٥.",
     "قوبلت قائمة أملاك الشام المنشورة. تسمّي البند ١١ وتقيده بالأسطر ٤٣٠–٤٣٥؛ صورة هذه الأسطر مطلوبة.",
     "S224", "C84 C107 C219", "G07 G15", "L01", "T09 T170"),
    ("S225", "سبط ابن العجمي، جبل أريحا وعين الكرساني", KUNUZ + "#page=601", KUNUZ + "#page=601", "reference",
     "كنوز الذهب في تاريخ حلب، ج١ ص٦٠١ المطبوعة (الملف ص٦٠١)، فقرة جبل أريحا.",
     "قوبلت صورة الصفحة وفيها رسم الكرساني وتوزع الماء والجامع والآبار والخانقاه.",
     "S217", "C220", "G10 G15", "L01 L31", "T171"),
    ("S226", "بتلر، مخطط كنيسة دير سنبل وصورة واجهتها", BUTLER + "#page=124", BUTLER + "#page=125", "reference",
     "Architecture and Other Arts، ١٩٠٣، ص٩٤–٩٥ المطبوعة (الملف ص١٢٤–١٢٥)، الشكل ٣٢.",
     "قوبلت صورة الواجهة والمخطط ووصف المداخل. إسناد المبنى إلى القرن الرابع بحسب تصنيف المؤلف.",
     "S80", "C221 C223", "G15", "L38", "T172"),
    ("S227", "خريطة سورية ولبنان لسنة ١٩٢٦، قطاع قضاء إدلب", MAP_1926, MAP_1926, "historicmap",
     "مكتب طبوغرافيا جيش المشرق الفرنسي، Carte de Syrie et du Liban، ١٩٢٦، نسخة المكتبة الوطنية الفرنسية btv1b530794129.",
     "قوبل اللوح ومفتاحه ورسم القطاع بين حلب وإدلب ومعرة النعمان. المقياس نحو ١:١٬٣٣٣٬٠٠٠.",
     "S227", "C222", "G15", "L01 L02", "T173"),
    ("S228", "مبادرة حماية التراث، تقرير معاينة دير سنبل سنة ٢٠١٧", SUNBUL_REPORT, SUNBUL_REPORT + "#page=4", "reference",
     "منظمة اليوم التالي، مشروع المراقبين، تقرير دير سنبل ٥ تشرين الأول ٢٠١٧، ص١–٤، وص١٠ لبيانات الإعداد.",
     "قوبلت تواريخ المعاينتين وصور البناء قبل الضرر وبعده كما ينسبها التقرير.",
     "S228", "C223", "G15", "L38", "T174"),
]

CLAIMS = [
    ("C219", "الأوقاف", "٨٢٣هـ / ١٤٢٠م", "موضع أريحا المرجّح في حجة المؤيد شيخ ٩٣٨", WAQF_LOCATOR,
     "indirect", "S224 S83 S112 S03"),
    ("C220", "جغرافيا المياه", "القرن التاسع الهجري، زمن المؤلف", "الكرساني وخانقاه أريحا في كنوز الذهب", KARSANI,
     "verified", "S225 S09"),
    ("C221", "آثار المباني", "القرن الرابع في تصنيف بتلر", "كنيسة دير سنبل في مخطط البعثة الأميركية", SUNBUL_CHURCH,
     "verified", "S226"),
    ("C222", "حدود إدارية وخرائط", "١٩٢٦ و١٩٣٣ و١٩٤٣م", "قضاء إدلب بين لوحة ١٩٢٦ وذكر ناحية أريحا", IDLIB_MAP,
     "verified", "S227 S44 S64 S109"),
    ("C223", "حالة المعالم", "١٦ نيسان ٢٠١٥ و٥ تشرين الأول ٢٠١٧م", "معاينتان للبناء الحجري في دير سنبل", SUNBUL_DAMAGE,
     "verified", "S228 S226"),
]


def add_waqf_and_site_layers(data, date):
    for key, title, url, direct, kind, detail, check, work, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق", detail=detail,
            access="نص أو صفحات مصوّرة منشورة", available=check, accessCode="read", statusDate=date, checkScope=check,
            workKey=work, sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend(CLAIMS)
    add_events_and_places(data)
    update_waqf(data)
    add_comparisons_and_documents(data)
    update_articles(data)
    apply_gap_reviews(data, Path("waqf-and-site-reviews.json"))
    gaps = {gap["id"]: gap for gap in data["gaps"]}
    for key, linked in [("G07", "C219"), ("G10", "C220"), ("G15", "C219 C220 C221 C222 C223")]:
        gaps[key]["claims"] += " " + linked


def update_waqf(data):
    claims = {claim[0]: claim for claim in data["claims"]}
    claims["C84"][4] = (
        "تورد الببليوغرافيا الحجة ٩٣٨ في أرشيف وزارة الأوقاف بالقاهرة. وفي دراسة لوازو يحيل إليها بالرقم "
        "٩٣٨ قديم، ويُعيّن الأسطر ٤٣٠–٤٣٥ لقرية Arbiḥā في أعمال حلب."
    )
    claims["C84"][6] += " S224"
    claims["C107"][4] = (
        "يصف ملحق فهمي عبد العليم وثيقة تقع في ١٬١٤٢ سطرًا وتضم أملاكًا في مصر والشام. ويتجاوز في نشره "
        "السطور ٦٣–٤٨٢. وتضع إحالة لوازو البند المرجح لأريحا في الأسطر ٤٣٠–٤٣٥، ضمن الجزء المتجاوز في هذا النشر."
    )
    claims["C107"][6] += " S224"
    gap = next(gap for gap in data["gaps"] if gap["id"] == "G07")
    gap["known"] = (
        "يعيّن جوليان لوازو البند ١١ والأسطر ٤٣٠–٤٣٥ من الحجة ٩٣٨ قديم لقرية Arbiḥā في أعمال حلب. "
        "ويرجّح قيد وقف نفس ريحا على جامع المؤيد في ص٥٣٥ من تحرير ٣٩٧ صلة الموضع بأريحا السورية. "
        "في جدول KKA 556 رقم لإيراد الجامع، ويرشد الفهرس إلى أوراق لمقابلة بنود ريحا."
    )
    gap["missing"] = (
        "صورة الأسطر ٤٣٠–٤٣٥ وما يجاورها من الحجة ٩٣٨ قديم، ومواضع الحدود والحقوق إن ذكرت، "
        "وأوراق KKA 556 التي تتيح تعيين حصة ريحا من إيراد الجامع."
    )
    waqf = next(comparison for comparison in data["comparisons"] if comparison["id"] == "W16")
    waqf["title"] = "وقف المؤيد بين حجة ١٤٢٠ وقيد ريحا وجدول الأوقاف"
    waqf["question"] = "ما موضع أريحا في الحجة وكيف يقرأ إلى جانب التحرير وجدول الإيراد؟"
    waqf["finding"] = WAQF_LOCATOR + " ويخص رقم ٦٤٬٤٦١ جامع المؤيد في جدول الأوقاف المنشور."
    waqf["links"].append(("archive-access.html#A15", "طلب صورة الأسطر ٤٣٠–٤٣٥"))
    waqf["sides"][3] = (
        "S112", "مقدمة ملحق حجة الوقف، ص١١٤", "وصف ملحق منشور",
        "نشر المؤلف مقتطفًا مما يتصل بالجامع.", "تقع الأسطر ٤٣٠–٤٣٥ في القسم الذي تجاوزه الملحق.",
    )
    waqf["sides"].insert(0, (
        "S224", "ص١٧٠، من الحجة ٩٣٨ قديم الأسطر ٤٣٠–٤٣٥", "قائمة أملاك مأخوذة من الحجة",
        "تسمّي البند ١١ قرية Arbiḥā في أعمال حلب.", "تبقى صورة الأسطر لضبط الرسم العربي والحدود والحقوق.",
    ))


def add_events_and_places(data):
    claims = {claim[0]: claim for claim in CLAIMS}
    for key, era, claim, years, places, date_kind, gaps in [
        ("T170", "medieval", "C219", (1420, 1420), "L01", "سنة حجة الوقف", "G07 G15"),
        ("T171", "medieval", "C220", None, "L01 L31", "عصر المؤلف", "G10 G15"),
        ("T172", "ancient", "C221", (301, 400), "L38", "ترجيح معماري في التقرير", "G15"),
        ("T173", "modern", "C222", (1926, 1926), "L01 L02", "سنة لوحة الأقضية", "G15"),
        ("T174", "modern", "C223", (2015, 2017), "L38", "تاريخا جولتي توثيق في التقرير", "G15"),
    ]:
        _, topic, period, title, description, level, refs = claims[claim]
        data["timeline"].append(dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=description,
            refs=refs, claims=claim, places=places, dateKind=date_kind, topic=topic, level=level, gaps=gaps, archive="",
        ))
    ottoman_entry = next(event for event in data["timeline"] if event["id"] == "T09")
    ottoman_entry["description"] += " ويُقابل هذا القيد مع بند سنة ١٤٢٠ الذي عيّن موضعه لوازو."
    ottoman_entry["refs"] += " S224"
    ottoman_entry["claims"] += " C219"
    sort_timeline(data)
    data["places"].append(dict(
        id="L38", name="دير سنبل، الكنيسة والبناء الموثّق", lat=None, lon=None,
        kind="context", coordSource="", coordURL="", period="القرن الرابع في تصنيف بتلر، و١٩٠٣، و٢٠١٥–٢٠١٧م",
        description=SUNBUL_CHURCH + " " + SUNBUL_DAMAGE, refs="S226 S228", claims="C221 C223",
        gaps="G15", aliases="Der Sambil Deir Sunbul Dêr Sambil دير سنبل جبل الزاوية بازيليكا",
        state="verified", coordState="الموضع في جبل الزاوية، وتعيين البنيتين على مخطط حديث مطلوب",
    ))
    places = {place["id"]: place for place in data["places"]}
    places["L01"]["refs"] += " S224 S225 S227"
    places["L01"]["claims"] += " C219 C220 C222"
    places["L01"]["aliases"] += " Arbiḥā Arbiha"
    places["L02"]["refs"] += " S227"
    places["L02"]["claims"] += " C222"
    places["L31"]["refs"] += " S225"
    places["L31"]["claims"] += " C220"


def add_comparisons_and_documents(data):
    sources = {source["id"]: source for source in data["sources"]}
    sources["S217"]["direct"] = KUNUZ + "#page=600"
    sources["S217"]["detail"] += " وقوبلت ص٦٠٠ المطبوعة (الملف ص٦٠٠)."
    comparisons = {comparison["id"]: comparison for comparison in data["comparisons"]}
    sides = comparisons["W34"]["sides"]
    source, _, kind, observation, limit = sides[1]
    sides[1] = (source, "كنوز الذهب، ج١ ص٦٠٠ في الطبعة المصوّرة", kind, observation, limit)
    data["comparisons"].extend([
        dict(id="W35", title="الكرساني والجامع والحمّام في أوصاف أريحا",
             question="ما المواضع التي يربطها كل نص بماء الجبل؟", finding=KARSANI,
             links=[("map.html#L31", "الجامع الكبير"), ("research.html#G10", "التحقق من مجرى العين")],
             sides=[
                 ("S09", "بغية الطلب، ج١ في خبر جبل بني عليم", "وصف جغرافي",
                  "يصف عين الكرساني في الجبل وماء الشرب والحمّام.", "تحتاج مطابقة المجرى إلى خريطة أو أثر ميداني."),
                 ("S225", "كنوز الذهب، ج١ ص٦٠١", "وصف البلدة",
                  "يسمّي الكرساني ويذكر الجامع والآبار والخانقاه في البلدة.", "يربط محقق بغية الطلب خبر العين برواية ابن العديم."),
                 ("S218", "الوصف المحلي المنشور سنة ٢٠١٠", "وصف موضع القسطل",
                  "يذكر عين الديوانية موردًا للقسطل الفوقاني.", "يبقى الربط بين الاسمين أو المجرَيَيْن بحاجة إلى تحقيق."),
             ]),
        dict(id="W36", title="دير سنبل بين مخطط الكنيسة والتصوير الميداني",
             question="ما المبنى الذي وثّقه كل تقرير؟", finding=SUNBUL_CHURCH + " " + SUNBUL_DAMAGE,
             links=[("map.html#L38", "بطاقة دير سنبل"), ("evidence.html#D28", "تقرير الصور المؤرّخة")],
             sides=[
                 ("S226", "ص٩٤–٩٥، الشكل ٣٢", "وصف ومخطط للكنيسة",
                  "يوثق بتلر الواجهة الغربية والمداخل وتصميم الكنيسة.", "التأريخ من التصنيف المعماري."),
                 ("S228", "ص٢–٤، صور قبل الضرر وبعده", "تقرير معاينة موقع",
                  "يوثّق فقدان بناء حجري في دير سنبل.", "تعيّن المبنى الغربي من المنزل ١ في مقابلة الشواهد W104."),
             ]),
        dict(id="W37", title="قضاء إدلب وناحية أريحا في لوحة ومرسوم وخريطة",
             question="ما مستوى التفصيل الإداري والطبوغرافي في كل شاهد؟", finding=IDLIB_MAP,
             links=[("evidence.html#D27", "لوحة سنة ١٩٢٦"), ("timeline.html#T173", "قضاء إدلب في اللوحة")],
             sides=[
                 ("S227", "قطاع حلب وإدلب ومعرة النعمان، ١٩٢٦", "خريطة أقضية",
                  "ترسم حدود قضاء إدلب وموقعه بالنسبة إلى قضاء معرة النعمان.", "اللوحة إقليمية وتكتفي بمستوى الأقضية."),
                 ("S64", "جدول المرسوم ٩٣٢، ١٩٣٣", "نص تقسيم إداري",
                  "يسمّي أريحا ناحية ضمن قضاء إدلب.", "تحتاج حدود الناحية إلى خريطة أو ملحق تفصيلي."),
                 ("S109", "لوحة اللاذقية–حماة، ١٩٤٣", "خريطة طبوغرافية",
                  "تسمّي أريحا بصيغة Rîha.", "يؤخذ منها اسم البلدة وموضعها على اللوحة."),
             ]),
    ])
    data["evidenceCategories"]["condition-report"] = "تقرير معاينة مصوّر"
    data["evidence"].extend([
        dict(id="D26", category="printed-book", period="٨٢٣هـ / ١٤٢٠م؛ نشر الدراسة سنة ٢٠١٢",
             title="بند أريحا المرجّح في قائمة أوقاف المؤيد", detail=WAQF_LOCATOR, refs="S224 S03",
             locator="لوازو ص١٧٠، البند ١١؛ الحجة ٩٣٨ قديم، الأسطر ٤٣٠–٤٣٥", url=LOISEAU_WAQF,
             state="linked-scan", limit="الصفحة المصوّرة من الدراسة التي تحيل إلى الحجة. صورة الحجة قيد الطلب.",
             rights="رابط إلى النسخة المنشورة لدى الدورية."),
        dict(id="D27", category="original-map", period="١٩٢٦م", title="قضاء إدلب على خريطة سورية ولبنان",
             detail=IDLIB_MAP, refs="S227 S64 S109", locator="btv1b530794129، قطاع ولاية حلب", url=MAP_1926,
             state="linked-scan", limit="تُستخدم الخريطة في نطاق مقياسها وعلى مستوى الأقضية.",
             rights="صورة اللوحة لدى ويكيميديا، مع إحالة إلى فهرس المكتبة الوطنية الفرنسية."),
        dict(id="D28", category="condition-report", period="٢٠١٥–٢٠١٧م", title="صور البناء في دير سنبل قبل الضرر وبعده",
             detail=SUNBUL_DAMAGE, refs="S228", locator="مشروع المراقبين، ص٢–٤", url=SUNBUL_REPORT + "#page=2",
             state="linked-scan", limit="تؤرّخ الصور حالة البناء الذي رصده الفريق. تعيين المعلم بالاسم قيد التحقق.",
             rights="رابط إلى نسخة التقرير لدى الجهة المعدّة."),
    ])


def update_articles(data):
    articles = {article["id"]: article for article in data["articles"]}
    for key, paragraph, refs, href, label in [
        ("ancient", SUNBUL_CHURCH, "S226", "timeline.html#T172", "مخطط كنيسة دير سنبل"),
        ("medieval", KARSANI, "S225 S09", "witnesses.html#W35", "مياه الكرساني في وصفين"),
        ("medieval", WAQF_LOCATOR, "S224 S03", "timeline.html#T170", "أريحا في حجة ١٤٢٠"),
        ("ottoman", WAQF_LOCATOR, "S224 S03", "witnesses.html#W16", "مقابلة الحجة مع قيد ١٥٣٦"),
        ("modern", IDLIB_MAP, "S227 S44 S64 S109", "witnesses.html#W37", "قضاء إدلب وناحية أريحا"),
        ("contemporary", SUNBUL_DAMAGE, "S228 S226", "witnesses.html#W36", "توثيق دير سنبل بين ٢٠١٥ و٢٠١٧"),
    ]:
        article = articles[key]
        article["text"].append((paragraph, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
