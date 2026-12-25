"""Add directly located plates and distinguish the scope of administrative figures."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from local_memory import sort_timeline

PLATES = "https://commons.library.stonybrook.edu/amar/228/"
PLATE_SCAN = (
    "https://repo.library.stonybrook.edu/xmlui/bitstream/handle/11401/88832/75552.pdf?isAllowed=y&sequence=1"
)
TD397 = "https://www.devletarsivleri.gov.tr/cdn?fileId=135"
TD397_SCAN = "https://www.devletarsivleri.gov.tr/cdn?fileId=136#page=146"
SAL1307 = SAL_BASE + "130700000018"
ADMINISTRATION = SAL1307 + "#page=122"
POPULATION = SAL1307 + "#page=146"
YEARBOOK_PERIOD = "١٣٠٧هـ / ١٨٨٩–١٨٩٠م"
SUYUTI = (
    "https://www.islamweb.net/amp/ar/library/content/130/190/"
    "%D8%A7%D9%84%D9%82%D9%88%D9%84-%D8%A7%D9%84%D9%85%D8%B4%D9%8A%D8%AF-"
    "%D9%81%D9%8A-%D9%88%D9%82%D9%81-%D8%A7%D9%84%D9%85%D8%A4%D9%8A%D8%AF"
)
ACU = "https://acu-sy.org/wp-content/uploads/2022/01/ACU-Situation_Report_IDLEB.pdf"

MONASTERY = (
    "تضع لوحة ١٥٢ اسم طوران تحت الرقم ٦٨ في فئة الأديرة المذكورة في الرسائل السريانية التي بقي مبناها مجهولًا "
    "في المسح. وتضع لوحة ١٥٣ رمزها في خريطة الأديرة. يوضح تصنيف اللوحتين سبب التحفظ في نسبة دير مار قورقه "
    "إلى خرائب طوران رغم تعيين العلامة في خريطة جبل الزاوية."
)
BARA = (
    "تنشر لوحة تشالنكو ١٥٠ رسم نقش خرابات عنكور تحت الرقم ٤١، وتعرض تحت الرقم ٤٤ مخططات ستة مساجد في البارة. "
    "يُقرأ تاريخ الحجر مع تحقيق سورديل-تومين الذي يرجّح ٤٩٧هـ. تساعد الرسوم في مقارنة تخطيط المباني، "
    "وتبقى تواريخ المصليات الأخرى بحاجة إلى شواهد خاصة بكل مبنى."
)
WAQF = (
    "ينقل سؤال السيوطي في «القول المشيد في وقف المؤيد» شرط توزيع فائض الوقف بعد المصارف على أولاد المؤيد شيخ "
    "ثم ذريتهم، ويعرض خلافًا حول ترتيب المستحقين بعد وفاة إحدى بناته. يتعلق النص بشروط الاستحقاق. "
    "وتبقى حدود وقف ريحا وحصته من الريع ورقم الحجة المشار إليها في السؤال بحاجة إلى مقابلة أصل الحجة."
)
OLIVE = (
    "يورد تحرير ٣٩٧ في قيد نصيبين من جبل السماق حاصل ديموس يجمع الزيت معه في مبلغ ٤٠٬٠٠٠، "
    "وينقل التحقيق مجموعًا قدره ٤٢٬٧٦٢ ثم يذكر البادهوا ٨٨٠. ويعطي جمع الديموس ورسوم الجفت والبنّاك "
    "والمجرّد في النقل ٤٢٬٧٢٢، بفارق ٤٠ عن المجموع المطبوع. يبقى تعيين سبب الفرق قيد المقابلة. "
    "يقابل هذا ترتيب قيد ريحا، حيث يظهر حاصل الزيت في سطر مستقل. "
    "وفي الصفحة المجاورة تحيل حاشية قرية كفر زبدا، بالرسم المنشور Kefr-Zibv[a]، إلى ص٩٠١ من تحرير ١٠٤٠."
)
ADMIN = (
    "يقيد عدد ١٣٠٧هـ مختار أفندي مديرًا لناحية ريحا في ختام قسم قضاء إدلب. "
    "وتظهر بلدية إدلب في أعلى الصفحة. وتظهر ناحية الريحانية باسم مستقل في الصفحة التالية ضمن قسم قضاء حارم. "
    "يقابل قيد مختار أفندي موضع ذكره في عددي ١٣٠٨ و١٣٠٩هـ، وتحتاج مدّة ولايته إلى وثيقة تعيين."
)
CENSUS = (
    "تورد سالنامة ١٣٠٧هـ لقصبة أريحا ٦٥٣ خانة و٤٬١٥٠ نسمة، وتصف السكان بالمسلمين. "
    "يتطابق العددان مع وصف البلدة في عدد ١٣٠٥هـ. "
    "ويخص رقم ١٥٬٣٣١ في عدد ١٣٠٩هـ البلدة مع القرى بحسب عبارة النشرة."
)
FOUNTAIN = (
    "تظهر منشأة عين كفرلاتا بقبتها وأعمدتها قرب الأشجار في الصورة الثانية من لوحة الآبار والصهاريج عند تشالنكو. "
    "وتضع اللوحة سنة ٤٤٩م للمعلم، ويؤيدها تأريخ النقش اليوناني ٦٨٤ في الدراسات. "
    "نشرت الصورة سنة ١٩٥٣، ويبقى تاريخ التقاطها غير معيّن في التعليق."
)
DISPLACEMENT = (
    "يعرض تقرير وحدة تنسيق الدعم عن نيسان ٢٠١٥ تقديرات وقتية لسكان أريحا والنازحين إليها. "
    "يورد في فقرة ٩٠٬٠٠٠ لعدد السكان، وفي فقرة لاحقة ٤٠٬٠٠٠ مقيم و٢٥٬٠٠٠ نازح من حلب و١٥٬٠٠٠ من إدلب. "
    "تحتاج العلاقة بين الرقم الأول والفئات اللاحقة إلى تفسير، وتفيد الأرقام في توثيق تقديرات النزوح المنشورة وقتها."
)


def add_comparative_plates_and_registers(data, date):
    records = [
        ("S287", "C286", "T226", "ancient", "تصنيف الأديرة في نشر ١٩٥٣م", None,
         "مرتبة دير طوران في لوحتَي الأديرة", MONASTERY, PLATES, PLATE_SCAN + "#page=192", "study",
         "جورج تشالنكو، القرى الأثرية في شمال سورية، ج٢، ١٩٥٣، اللوحتان ١٥٢–١٥٣ (الملف ص١٩٢–١٩٣)، الرقم ٦٨.",
         "قوبل اسم طوران وفئته في مفتاح اللوحة وموقع اسمه في الخريطة.",
         "S287 S279", "L41", "G15", "", "تصنيف مصدر أثري", "S279", "verified"),
        ("S288", "C287", "T227", "medieval", "٤٩٧هـ بحسب قراءة النقش؛ نشر اللوحة ١٩٥٣م", (1103, 1104),
         "رسم نقش خرابات عنكور ومخططات مساجد البارة", BARA, PLATES, PLATE_SCAN + "#page=188", "study",
         "تشالنكو، ج٢، اللوحة ١٥٠ (الملف ص١٨٨)، الشكل ٤١ للنقش والشكل ٤٤ للمخططات.",
         "قوبل ترقيم الرسم والمخططات مع وصف الحجر وتحقيقه في المجلد الثالث.",
         "S288 S280", "L09", "G10 G15", "", "تأريخ من تحقيق النقش", "S279", "verified"),
        ("S289", "C288", "T228", "medieval", "العصر المملوكي المتأخر، فتوى السيوطي", None,
         "شروط استحقاق فائض وقف المؤيد عند السيوطي", WAQF, SUYUTI, SUYUTI, "reference",
         "جلال الدين السيوطي، الحاوي للفتاوي، ج١، باب الوقف، مقدمة القول المشيد في وقف المؤيد.",
         "قُرئ السؤال ونص الشرط الذي ينقله. موضع ريحا وحدودها يحتاجان أصل الحجة.",
         "S289 S224", "L01", "G07", "", "عصر المؤلف؛ تاريخ الفتوى غير مذكور", "S289", "verified"),
        ("S290", "C289", "T229", "early", "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "مقابلة حاصل الزيت بين ريحا ونصيبين في تحرير ٣٩٧", OLIVE, TD397, TD397 + "#page=344", "edition",
         "تحرير حلب ٣٩٧، النقل ص٣٣٦، الملف ص٣٤٤؛ الأصل ص٥٤٤–٥٤٥، الجزء المصور ص١٤٦؛ الحاشية ١٠٠٣.",
         "قُرئ سطر الديموس في النقل الرسمي وقوبل موقعه بصورة الأصل، وكذلك إحالة تحرير ١٠٤٠.",
         "S290 S01 S03", "L01 L16", "G03 G08 G15", "td397", "سنة التحرير", "S01", "verified"),
        ("S291", "C290", "T230", "late", YEARBOOK_PERIOD, (1889, 1890),
         "مختار أفندي في إدارة أريحا في سالنامة ١٣٠٧هـ", ADMIN, SAL1307, ADMINISTRATION, "salname",
         "إسام D02458، العدد ١٨، ص١٢١–١٢٣ المطبوعة؛ الملف ص١٢١–١٢٣؛ سطر أريحا في ص١٢٢.",
         "قُرئ قيد مدير الناحية وقوبل بحدّي قسمي إدلب وحارم.",
         "S291 S267 S275", "L01 L02", "G04 G06 G15", "", "سنة النشرة", "S291", "verified"),
        ("S292", "C291", "T231", "late", YEARBOOK_PERIOD, (1889, 1890),
         "خانات أريحا وسكان قصبتها في سالنامة ١٣٠٧هـ", CENSUS, SAL1307, POPULATION, "salname",
         "إسام D02458، العدد ١٨، ص١٤٦ المطبوعة والرقمية، فقرة أريحا في وصف قضاء إدلب.",
         "قوبل رقما الخانات والسكان وصيغة قيد البلدة مع عددَي ١٣٠٥ و١٣٠٩هـ.",
         "S292 S259 S274", "L01 L02", "G04 G06 G15", "", "سنة النشرة", "S291", "verified"),
        ("S293", "C292", "T232", "modern", "١٩٥٣م، سنة نشر الصورة", (1953, 1953),
         "منشأة عين كفرلاتا في لوحة الآبار والصهاريج", FOUNTAIN, PLATES, PLATE_SCAN + "#page=205", "reference",
         "تشالنكو، ج٢، اللوحة ١٦٤ (الملف ص٢٠٥)، الصورة ٢ لعين كفرلاتا.",
         "قُرئت تسمية العين وظهر شكل القبة والدعائم في الصورة المنشورة.",
         "S293 S113 S232", "L03", "G10 G15", "", "تاريخ النشر", "S279", "verified"),
        ("S294", "C293", "T233", "modern", "١–٢٩ نيسان ٢٠١٥م", (2015, 2015),
         "أريحا وتقديرات النزوح في تقرير نيسان ٢٠١٥", DISPLACEMENT, ACU, ACU + "#page=15", "reference",
         "وحدة تنسيق الدعم، التقرير الأول عن إدلب، الملف ص١٥، قسم Ariha City.",
         "قُرئت الفقرتان وتعيّن اختلاف نطاق الأعداد كما يعرضه التقرير.",
         "S294", "L01", "G15", "", "الفترة التي يغطيها التقرير", "S294", "verified"),
    ]
    topics = {"ancient": "الجغرافيا الأثرية", "medieval": "الأوقاف والنقوش", "early": "الجباية والتحرير",
              "late": "الإدارة العثمانية والسكان", "modern": "المعالم والسكان"}
    places = {item["id"]: item for item in data["places"]}
    gaps = {item["id"]: item for item in data["gaps"]}
    for (source, claim, event, era, period, years, title, finding, url, direct, kind,
         locator, check, refs, place_ids, gap_ids, archive, date_kind, work, level) in records:
        data["sources"].append(dict(
            id=source, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=check, accessCode="read",
            statusDate=date, checkScope=check, workKey=work, sharedAccess=None,
            relatedClaims=[claim], relatedGaps=gap_ids.split(), relatedPlaces=place_ids.split(),
            relatedEvents=[event],
        ))
        data["claims"].append((claim, topics[era], period, title, finding, level, refs))
        data["timeline"].append(dict(
            id=event, era=era, period=period, title=title, description=finding, refs=refs, claims=claim,
            places=place_ids, gaps=gap_ids, archive=archive, level=level, topic=title,
            dateKind=date_kind, gregorianRange=years,
        ))
        for key in place_ids.split():
            places[key]["refs"] += " " + source
            places[key]["claims"] += " " + claim
        for key in gap_ids.split():
            gaps[key]["claims"] += " " + claim
    sort_timeline(data)
    places["L41"]["description"] += " " + MONASTERY
    add_yearbook(data)
    add_evidence_and_articles(data)
    apply_gap_reviews(data, Path("comparative-plates-and-registers-reviews.json"))


def add_yearbook(data):
    for key, title, locator, url, finding, limit, refs in [
        ("R46", "مختار أفندي في قيد ريحا سنة ١٣٠٧هـ", "ص١٢٢ المطبوعة والرقمية؛ ذيل قسم إدلب",
         ADMINISTRATION, ADMIN, "قيد الوظيفة في سنة النشرة. مدة التولية تحتاج إلى قرار.", "S291"),
        ("R47", "سكان قصبة أريحا في سالنامة ١٣٠٧هـ", "ص١٤٦ المطبوعة والرقمية",
         POPULATION, CENSUS, "قيد السكان الإجمالي للقصبة. أسماء الأفراد والقرى تُطلب من دفاترها.", "S292"),
    ]:
        data["lateRecords"].append(dict(
            id=key, kind="salname", period=YEARBOOK_PERIOD, title=title, locator=locator, url=url,
            detail=finding, limit=limit, refs=refs, state="facsimile",
        ))
    data["latePeople"].append(dict(
        id="P78", record="R46", name="مختار أفندي", latin="Muhtar Efendi", role="مدير الناحية",
        scope="ناحية أريحا", note="موضع ذكر مستقل في نشرة ١٣٠٧هـ.",
        period=YEARBOOK_PERIOD, locator="ص١٢٢ المطبوعة والرقمية", refs="S291", kind="salname", state="facsimile",
    ))
    data["lateStats"].append(dict(
        period=YEARBOOK_PERIOD, scope="بلدة أريحا", value="653 خانة؛ 4,150 نسمة", record="R47",
        note="الخانات والسكان في فقرة البلدة ضمن وصف قضاء إدلب.",
    ))
    comparisons = {item["id"]: item for item in data["comparisons"]}
    comparisons["W47"]["sides"].insert(1, (
        "S291", "سالنامة ١٣٠٧هـ، ص١٢٢", "صورة السالنامة", "مختار أفندي مدير ناحية ريحا.",
        "البلدية أعلى الصفحة تتبع قضاء إدلب.",
    ))
    comparisons["W47"]["links"].append(("late-ottoman.html#R46", "ذكر مختار أفندي في ١٣٠٧هـ"))
    comparisons["W50"]["sides"].insert(1, (
        "S292", "سالنامة ١٣٠٧هـ، ص١٤٦", "وصف البلدة", "٦٥٣ خانة و٤٬١٥٠ نسمة.",
        "ينص القيد على قصبة أريحا.",
    ))
    comparisons["W50"]["finding"] += " " + CENSUS
    comparisons["W50"]["question"] = "ما نطاق الأعداد الواردة لأريحا في سالنامات ١٣٠٥ و١٣٠٧ و١٣٠٩ و١٣١٠هـ؟"
    comparisons["W50"]["links"].append(("late-ottoman.html#R47", "وصف القصبة في ١٣٠٧هـ"))


def add_evidence_and_articles(data):
    for key, category, period, title, detail, refs, locator, url, state, limit, rights in [
        ("D59", "original-map", "١٩٥٣م، سنة نشر اللوحة", "طوران في مفتاح خريطة الأديرة",
         MONASTERY, "S287 S279", "ج٢، اللوحة ١٥٢، الملف ص١٩٢", PLATE_SCAN + "#page=192", "linked-scan",
         "رقم ٦٨ يخص الدير المذكور في الرسائل؛ رقم ١٥ في لوحة جبل الزاوية يعيّن موضع طوران.",
         "رابط إلى لوحة المسح لدى جامعة ستوني بروك."),
        ("D60", "printed-book", "٤٩٧هـ بحسب التحقيق؛ ١٩٥٣م، نشر اللوحة", "رسم نقش عنكور ومساجد البارة",
         BARA, "S288 S280", "ج٢، اللوحة ١٥٠، الملف ص١٨٨", PLATE_SCAN + "#page=188", "linked-scan",
         "الرسم وثيقة نسخ للنقش. القراءة التاريخية من التحقيق المنشور.", "رابط إلى اللوحة لدى جامعة ستوني بروك."),
        ("D61", "manuscript", "٩٤٣هـ / ١٥٣٦م", "صفحتا نصيبين وكفر زبدا في تحرير ٣٩٧",
         OLIVE, "S290 S03", "الأصل ص٥٤٤–٥٤٥، المصوّر ص١٤٦", TD397_SCAN, "linked-scan",
         "قيد نصيبين يجمع الزيت والديموس في سطر حاصل واحد بحسب النقل الرسمي.", "رابط إلى نشر الأرشيف العثماني."),
        ("D62", "salname", YEARBOOK_PERIOD, "صورة فقرة سكان قصبة أريحا في سالنامة ١٣٠٧هـ",
         CENSUS, "S292", "ص١٤٦ المطبوعة والرقمية", POPULATION, "linked-scan",
         "العددان في فقرة قصبة أريحا.", "رابط إلى نسخة إسام الرقمية."),
        ("D63", "historical-photo", "١٩٥٣م، سنة نشر الصورة", "صورة عين كفرلاتا في أطلس تشالنكو",
         FOUNTAIN, "S293 S113", "ج٢، اللوحة ١٦٤، الصورة ٢، الملف ص٢٠٥", PLATE_SCAN + "#page=205",
         "linked-scan", "تاريخ الالتقاط غير مبيّن في التعليق.", "رابط إلى الصورة في نسخة جامعة ستوني بروك."),
    ]:
        data["evidence"].append(dict(id=key, category=category, period=period, title=title, detail=detail,
                                      refs=refs, locator=locator, url=url, state=state, limit=limit, rights=rights))

    comparisons = {item["id"]: item for item in data["comparisons"]}
    comparisons["W39"]["sides"].append((
        "S293", "لوحة ١٦٤، الصورة ٢", "صورة منشورة عام ١٩٥٣", "تظهر القبة والدعائم في منظر أرضي.",
        "تاريخ الالتقاط غير مبيّن في التعليق.",
    ))
    comparisons["W39"]["links"].append(("evidence.html#D63", "عين كفرلاتا في لوحة تشالنكو"))
    articles = {item["id"]: item for item in data["articles"]}
    for key, detail, refs, link, label in [
        ("ancient", MONASTERY, "S287 S279", "evidence.html#D59", "مرتبة دير طوران في خريطة الأديرة"),
        ("medieval", BARA, "S288 S280", "evidence.html#D60", "رسم نقش عنكور ومساجد البارة"),
        ("medieval", WAQF, "S289 S224", "timeline.html#T228", "شرط الاستحقاق في وقف المؤيد"),
        ("ottoman", OLIVE, "S290 S01 S03", "evidence.html#D61", "قيد حاصل نصيبين في تحرير ٣٩٧"),
        ("ottoman", ADMIN, "S291 S267 S275", "late-ottoman.html#R46", "مختار أفندي في عدد ١٣٠٧هـ"),
        ("ottoman", CENSUS, "S292 S259 S274", "late-ottoman.html#R47", "سكان القصبة في عدد ١٣٠٧هـ"),
        ("modern", FOUNTAIN, "S293 S113 S232", "evidence.html#D63", "صورة عين كفرلاتا المنشورة ١٩٥٣"),
        ("contemporary", DISPLACEMENT, "S294", "timeline.html#T233", "تقديرات سكان أريحا ونزوح ٢٠١٥"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((link, label))
