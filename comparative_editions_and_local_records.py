"""Collate newly located registers, inscriptions and dated local records."""

from pathlib import Path

from comparative_plates_and_registers import TD397
from court_and_place_research import GUIDE
from editorial_reviews import apply_gap_reviews
from inscription_research import SAL_BASE
from local_memory import sort_timeline
from source_collations_and_scans import IGLS, IGLS_RIHA

IGLS_KAFR = IGLS_RIHA.replace("_0374_", "_0373_")
DURAR = (
    "https://alsmadi.net/wp-content/uploads/2023/07/"
    "%D8%A7%D9%84%D8%AF%D8%B1%D8%B1-%D8%A7%D9%84%D9%83%D8%A7%D9%85%D9%86%D8%A9-"
    "%D9%81%D9%8A-%D8%A3%D8%B9%D9%8A%D8%A7%D9%86-%D8%A7%D9%84%D9%85%D8%A7%D8%A6%D8%A9-"
    "%D8%A7%D9%84%D8%AB%D8%A7%D9%85%D9%86%D8%A9-003.pdf"
)
TD125 = "https://acikerisim.firat.edu.tr/xmlui/bitstream/handle/11508/16071/22128.pdf?isAllowed=y&sequence=1"
COURT = "https://dergipark.org.tr/tr/download/article-file/1752525"
COURT_CODE = "BOA A.DVNS.AHK.HL.d 1"
COURT_PERIOD = "١٧٤٢–١٧٥١م، نطاق الدفتر"
SAL1316 = SAL_BASE + "131600000026"
SAL1312_COPY = SAL_BASE + "131200000022"
SAL1303 = SAL_BASE + "130300000015"
SAL1316_PERIOD = "١٣١٦هـ / ١٨٩٨–١٨٩٩م"
SAL1303_PERIOD = "١٣٠٣هـ / ١٨٨٥–١٨٨٦م"
AIR = "https://hal.science/hal-03197850v1"
LAND = "https://sana.sy/locals/2400883/"

TOMBS = (
    "تضع مجموعة IGLS المدفن ٦٨٥ شمال شرقي كفرلاتا على مسافة مشي تُقدّر بخمس دقائق. "
    "وتذكر فيه كتابة مطلية على أجزاء من إطار الباب تحت رواق يتجه شمالًا. "
    "أما رقم ٦٨٦ فهو كتابة على عتب مدفن آخر شمال القرية، يوافق نقل برنتس رقم ٢٧٥. "
    "يعيّن الوصف اتجاهين نسبيين للبحث الميداني، وتبقى الإحداثيات والتأريخ الدقيق قيد البحث."
)
SARJA = (
    "يضبط ابن حجر اسم عبس بن عيسى في الدرر الكامنة، وينسبه إلى بني عليم ويذكر أنه أقام وتوفي في سرجة قرب المعرة سنة ٧٠٧هـ. "
    "ويصفه ابن خطيب الناصرية بالحلبي ويضع سرجة في ختام الترجمة ضمن عمل ريحا. "
    "يستند الكاتبان إلى ابن حبيب في خبر الشيخ، وتحتاج عبارتا التبعية إلى تأريخ مستقل."
)
TIMARS = (
    "يضم إجمال حلب ١٢٥ قيدَي تيمار في ناحية جبل بني عليم من الغربيان، مؤرخين في ٩٣٢ و٩٣٤هـ في تفريغ إنور تشاكار. "
    "وفي القيد الأحدث مزرعة يقرأ اسمها Beserhun وحاصلها ٢٬٢٥٠ آقجة. "
    "ترد مزرعة بسرفوث في الناحية نفسها بحاصل ٢٬٢٥٠ في قيد ١٥٣٦. يتيح المبلغ والناحية المقابلة، "
    "ويحتاج اختلاف رسم الاسمين إلى فحص صور القيود قبل تقرير المطابقة."
)
PETITION = (
    "ينقل نظيف جيقاي فقرة من دفتر أحكام حلب الأول عن عريضة لأهالي قضاء أريحا. "
    "تذكر العريضة محمد زيتون أوغلو بين سكان القضاء، وتنسب إليه التدخل في الجباية وتطلب منع التجاوزات. "
    "المقتطف يثبت ورود الاسم ومضمون الشكوى. تاريخ الحكم ونتيجة النظر فيه يحتاجان إلى أصل ص١٨٠."
)
ADMINISTRATION = (
    "تسمّي سالنامة حلب ١٣١٦هـ موسى فهمي أفندي مديرًا لناحية أريحا، ومصطفى أفندي مأمورًا للتلقيح في قيد الناحية. "
    "ويصف متن القضاء قصبة أريحا في صفحة مستقلة بـ٦٥٠ خانة و٤٬٦٧٠ نسمة، وهو العدد المذكور أيضًا في سالنامة ١٣١٥هـ."
)
EDITION = (
    "تتطابق صفحات قضاء إدلب ص٢٤٠–٢٤٥ في رابط إسام المفهرس على ١٣١٢هـ مع رابطها المفهرس على ١٣١٦هـ. "
    "وتتضمن النسخة تواريخ ١٣١٦هـ في جدول أركان الولاية ص١١٧. تُحال الصفحات هنا إلى سنة ١٣١٦هـ، "
    "ويُعامل الرابطان كنسختين من العدد نفسه عند المقارنة."
)
RANK = (
    "تضع سالنامة ١٣١٦هـ محمد نوري أفندي مفتي زاده المنسوب إلى أريحا ضمن أصحاب الرتب غير المستخدمين في قضاء إدلب، "
    "وتسجّل له رتبة أدرنة. وفي صدر قيد القضاء تسمّي محمد طاهر أفندي في وظيفة الإفتاء. "
    "يساعد اختلاف عنوانَي القيد على الفصل بين الرتبة والوظيفة في هذه النشرة."
)
TAHIR = (
    "يرد طاهر أفندي بصفة مفتي قضاء إدلب في سالنامة ١٣٠٣هـ. "
    "وتورد سالنامتا ١٣٠٦ و١٣١٦هـ الصيغة الأطول محمد طاهر أفندي في القيد الوظيفي للقضاء. "
    "تدعم النشرات مقارنة الاسم والصفة، وتحتاج مدة التولية ومطابقة صاحب الاسم المختصر إلى دفتر التعيينات."
)
PHOTO = (
    "يفهرس المعهد الفرنسي للشرق الأدنى صورة IFPO 25333 كلقطة جوية مائلة لمحيط الرويحة في منطقة أريحا سنة ١٩٤٠. "
    "ويحدّد الحافظ موضع الالتقاط بصفة تقريبية. يمكن مقابلتها باللقطة ٢٥٣٣٧ من السنة نفسها وبصورة الرويحة وجرادة سنة ١٩٤٥."
)
PROPERTY = (
    "ذكر بيان المصالح العقارية الذي نشرته سانا في ١٢ شباط ٢٠٢٦ دائرة أريحا بين دوائر السجل العقاري العاملة في محافظة إدلب. "
    "وعرض البيان خدمات المديرية، ومنها القيود وسندات التمليك والمخططات المساحية. "
    "كان التراسل الإلكتروني في مرحلة الإعداد عند نشر الخبر."
)


def add_comparative_editions_and_local_records(data, date):
    entries = [
        ("S310", "C305", "T245", "ancient", "الآثار والنقوش", "المدفنان غير مؤرخين في المدخلين", None,
         "مدفنا كفرلاتا شمال القرية وشمال شرقها", TOMBS, IGLS, IGLS_KAFR, "reference",
         "IGLS II ص٣٧٣، المدخلان ٦٨٥ و٦٨٦", "S113", "S123 S84", "L03", "G10 G15", "", "وصف الموضع"),
        ("S311", "C306", "T246", "medieval", "التراجم والجغرافيا", "٧٠٧هـ / ١٣٠٧–١٣٠٨م", (1307, 1308),
         "عبس بن عيسى في الدرر الكامنة ومقابلة موضع سرجة", SARJA, DURAR, DURAR + "#page=85", "book",
         "ابن حجر، الدرر الكامنة، ج٣، الترجمة ٢٥٥٧، الملف ص٨٥", "S311", "S303", "L07", "G15", "", "سنة الوفاة"),
        ("S312", "C307", "T247", "early", "التحرير والإيرادات", "٩٣٢ و٩٣٤هـ، تاريخا التعيين", (1526, 1528),
         "قيدا تيمار جبل بني عليم في إجمال حلب ١٢٥", TIMARS, TD125, TD125 + "#page=126", "study",
         "إنور تشاكار، جامعة فرات، الرسالة ٢٢١٢٨، التفريغ ص١١٦، الملف ص١٢٦؛ الأصل ص١٠٢–١٠٣",
         "S312", "S04 S27", "L15", "G03 G08 G15", "td125", "تاريخا التعيين في التفريغ"),
        ("S313", "C308", "T248", "late", "القضاء والجباية", COURT_PERIOD, (1742, 1751),
         "عريضة أهالي قضاء أريحا واسم محمد زيتون أوغلو", PETITION, COURT, COURT + "#page=13", "study",
         f"نظيف جيقاي، Mecmua، العدد ١٢، ص٢٨٤، الملف ص١٣؛ {COURT_CODE}، ص١٨٠",
         "S313", "S153", "L01", "G04 G06", "halep-ahkam-1", "نطاق الدفتر"),
        ("S314", "C309", "T249", "late", "الإدارة والسكان", SAL1316_PERIOD, (1898, 1899),
         "إدارة أريحا وسكان قصبتها في سالنامة ١٣١٦هـ", ADMINISTRATION, SAL1316, SAL1316 + "#page=213", "salname",
         "إسام D02458، العدد ٢٦، ص٢٤٢ و٢٤٤ المطبوعة، الملف ص٢١٣ و٢١٥",
         "S314", "S63", "L01 L02", "G04 G06 G15", "", "سنة النشرة"),
        ("S315", "C310", "T250", "late", "الإفتاء والرتب", SAL1316_PERIOD, (1898, 1899),
         "رتبة محمد نوري ومفتي قضاء إدلب في سالنامة ١٣١٦هـ", RANK, SAL1316, SAL1316 + "#page=214", "salname",
         "إسام D02458، العدد ٢٦، ص٢٤٠ و٢٤٣ المطبوعة، الملف ص٢١١ و٢١٤",
         "S314", "S314 S190 S306", "L01 L02", "G05 G06", "", "سنة النشرة"),
        ("S316", "C311", "T251", "late", "الإفتاء", SAL1303_PERIOD, (1885, 1886),
         "طاهر أفندي في قيد إفتاء إدلب سنة ١٣٠٣هـ", TAHIR, SAL1303, SAL1303 + "#page=147", "salname",
         "إسام D02458، العدد ١٥، ص١٤٧ المطبوعة والرقمية، آخر الصفحة",
         "S316", "S306 S315", "L02", "G05 G06", "", "سنة النشرة"),
        ("S317", "C312", "T252", "modern", "التراث المصوّر", "١٩٤٠م", (1940, 1940),
         "الصورة الجوية ٢٥٣٣٣ لمحيط الرويحة", PHOTO, AIR, AIR, "reference",
         "المعهد الفرنسي، IFPO 25333، بطاقة HAL hal-03197850",
         "S317", "S238 S154", "L14", "G15", "", "سنة الالتقاط في البطاقة"),
        ("S318", "C313", "T253", "modern", "الخدمات العامة", "١٢ شباط ٢٠٢٦م", (2026, 2026),
         "دائرة أريحا في بيان خدمات السجل العقاري", PROPERTY, LAND, LAND, "reference",
         "سانا، ١٢ شباط ٢٠٢٦، نقلًا عن المديرية العامة للمصالح العقارية",
         "S318", "", "L01 L02", "G15", "", "تاريخ النشر"),
    ]
    places = {row["id"]: row for row in data["places"]}
    gaps = {row["id"]: row for row in data["gaps"]}
    for (source, claim, event, era, topic, period, years, title, finding, url, direct, kind, locator,
         work, earlier_refs, place_ids, gap_ids, archive, date_kind) in entries:
        refs = " ".join(filter(None, (source, earlier_refs)))
        scope = "قُرئ الموضع المشار إليه في المرجع."
        if source == "S312":
            scope = "قُرئ الموضع في التفريغ الأكاديمي. صور صفحات الأصل قيد البحث."
        data["sources"].append(dict(
            id=source, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=scope,
            accessCode="partial" if source == "S317" else "read", statusDate=date,
            checkScope=scope, workKey=work, sharedAccess=None, relatedClaims=[claim],
            relatedGaps=gap_ids.split(), relatedPlaces=place_ids.split(), relatedEvents=[event],
        ))
        level = "indirect" if source in ("S312", "S313") else "verified"
        data["claims"].append((claim, topic, period, title, finding, level, refs))
        data["timeline"].append(dict(
            id=event, era=era, topic=topic, title=title, description=finding, period=period,
            refs=refs, claims=claim, places=place_ids, gaps=gap_ids, archive=archive,
            level=level, dateKind=date_kind, gregorianRange=years,
        ))
        for key in place_ids.split():
            places[key]["refs"] += " " + source
            places[key]["claims"] += " " + claim
        for key in gap_ids.split():
            gaps[key]["claims"] += " " + claim
    data["sources"].append(dict(
        id="S319", title="إسام، نسخة سالنامة تحمل إحالة ١٣١٢هـ وتطابق عدد ١٣١٦هـ",
        url=SAL1312_COPY, direct=SAL1312_COPY + "#page=213", type="salname", kind="نسخة رقمية موازية",
        detail="إسام D02458، الرابط المفهرس للعدد ٢٢؛ المقابلة ص٢٤٠–٢٤٥، الملف ص٢١١–٢١٦",
        access="نسخة رقمية في فهرس إسام", available=EDITION, accessCode="read", statusDate=date,
        checkScope="قوبل النص وترقيم الصفحات مع ملف ١٣١٦هـ.", workKey="S314", sharedAccess=None,
        relatedClaims=["C309", "C310"], relatedPlaces=["L01", "L02"], relatedGaps=["G05", "G06"],
        relatedEvents=["T249", "T250"],
    ))
    sort_timeline(data)
    add_ottoman_records(data)
    add_comparisons_and_documents(data)
    apply_gap_reviews(data, Path("comparative-editions-and-local-records-reviews.json"))


def add_ottoman_records(data):
    data["archives"].extend([
        dict(id="td125", number="BOA TD 125", year="١٥٢٤–١٥٢٥م، مع قيود لاحقة", hijri="٩٣١هـ",
             page="ص١٠٢–١٠٣ لموضع جبل بني عليم", description=TIMARS, level="indirect",
             refs="S312 S04", gap="G03", originalReviewed=False),
        dict(id="halep-ahkam-1", number=COURT_CODE, year=COURT_PERIOD, hijri="١١٥٥–١١٦٤هـ",
             page="ص١٨٠", description=PETITION, level="indirect", refs="S313 S153",
             gap="G06", originalReviewed=False),
    ])
    for key, kind, title, period, locator, url, finding, limit, refs, state in [
        ("R50", "petition", "عريضة أهالي أريحا في دفتر أحكام حلب الأول", COURT_PERIOD,
         "الأصل ص١٨٠؛ نقل جيقاي ص٢٨٤، الملف ص١٣", COURT + "#page=13", PETITION,
         "الاسم وتهمة الشاكين من مقتطف منشور. نتيجة النظر في الشكوى تحتاج إلى نص الحكم.", "S313 S153", "text"),
        ("R51", "salname", "موظفا ناحية أريحا وسكان القصبة في ١٣١٦هـ", SAL1316_PERIOD,
         "ص٢٤٢ و٢٤٤ المطبوعة، الملف ص٢١٣ و٢١٥", SAL1316 + "#page=213", ADMINISTRATION,
         "قيدا الوظائف والسكان في صفحتين مستقلتين؛ لا تاريخ للتعيين أو الحصر.", "S314", "facsimile"),
        ("R52", "salname", "رتبة محمد نوري وإفتاء محمد طاهر في ١٣١٦هـ", SAL1316_PERIOD,
         "ص٢٤٠ و٢٤٣ المطبوعة، الملف ص٢١١ و٢١٤", SAL1316 + "#page=214", RANK,
         "قائمة الرتب منفصلة عن قيد وظيفة مفتي القضاء.", "S315 S314", "facsimile"),
        ("R53", "salname", "طاهر أفندي، مفتي إدلب في ١٣٠٣هـ", SAL1303_PERIOD,
         "ص١٤٧، ذيل الصفحة", SAL1303 + "#page=147", TAHIR,
         "ترد صيغة الاسم المختصرة؛ تحتاج المطابقة إلى دفتر التعيينات.", "S316", "facsimile"),
    ]:
        data["lateRecords"].append(dict(id=key, kind=kind, title=title, period=period, locator=locator,
                                        url=url, detail=finding, limit=limit, refs=refs, state=state))
    records = {row["id"]: row for row in data["lateRecords"]}
    for key, record, name, latin, role, scope, note in [
        ("P80", "R50", "محمد زيتون أوغلو", "Zeytunoğlu Muhammed", "اسم في عريضة جباية",
         "قضاء أريحا", "يرد بين سكان القضاء بحسب المقتطف المنشور."),
        ("P81", "R51", "موسى فهمي أفندي", "Musa Fehmi Efendi", "مدير الناحية",
         "ناحية أريحا", "موضع مستقل لذكر الوظيفة في سالنامة ١٣١٦هـ."),
        ("P82", "R51", "مصطفى أفندي", "Mustafa Efendi", "مأمور التلقيح",
         "ناحية أريحا", "تحت عنوان الناحية في السطر التالي لاسم المدير."),
        ("P83", "R52", "محمد نوري أفندي (مفتي زاده)", "Erihalı Müftizade Mehmed Nuri Efendi",
         "صاحب رتبة أدرنة", "أصحاب الرتب في قضاء إدلب", "موضع الذكر ص٢٤٣ المطبوعة؛ النسبة أريحالي."),
        ("P84", "R52", "محمد طاهر أفندي", "Mehmed Tahir Efendi", "مفتي القضاء",
         "قضاء إدلب", "موضع الذكر ص٢٤٠ المطبوعة في مجلس القضاء الإداري."),
        ("P85", "R53", "طاهر أفندي", "Tahir Efendi", "مفتي القضاء",
         "قضاء إدلب", "الصيغة المطبوعة مختصرة في هذا العدد."),
    ]:
        parent = records[record]
        data["latePeople"].append(dict(
            id=key, record=record, name=name, latin=latin, role=role, scope=scope, note=note,
            period=parent["period"], locator=parent["locator"], refs=parent["refs"],
            kind=parent["kind"], state=parent["state"],
        ))
    data["lateStats"].append(dict(
        period=SAL1316_PERIOD, scope="بلدة أريحا", value="650 خانة؛ 4,670 نسمة", record="R51",
        note="وصف قصبة أريحا في ص٢٤٤، الملف ص٢١٥.",
    ))


def add_comparisons_and_documents(data):
    compare = {row["id"]: row for row in data["comparisons"]}
    census = compare["W50"]
    census["question"] = "ما نطاق أعداد أريحا في سالنامات ١٣٠٥–١٣٠٧ و١٣٠٩ و١٣١٠ و١٣١٦هـ؟"
    census["sides"].append((
        "S314", "سالنامة ١٣١٦هـ، ص٢٤٤", "وصف القصبة",
        "٦٥٠ خانة و٤٬٦٧٠ نسمة.", "يتكرر الرقمان في وصف القصبة من سالنامة ١٣١٥هـ.",
    ))
    census["links"].append(("late-ottoman.html#R51", "وصف القصبة في ١٣١٦هـ"))
    data["comparisons"].extend([
        dict(id="W54", title="تاريخ طبعة السالنامة التي تذكر موسى فهمي أفندي",
             question="كيف تعيّنت سنة النشرة رغم اختلاف رابطَي الفهرس؟", finding=EDITION,
             direct={"S314": SAL1316 + "#page=213", "S319": SAL1312_COPY + "#page=213"},
             links=[("late-ottoman.html#R51", "قيد مدير أريحا"), ("evidence.html#D79", "صورة قائمة الرتب")],
             sides=[
                 ("S314", "إسام، رابط ١٣١٦هـ، ص٢٤٢", "العدد المفهرس في ١٣١٦هـ",
                  "موسى فهمي أفندي مدير أريحا. ترد تواريخ ١٣١٦هـ في جدول أركان الولاية ص١١٧.",
                  "يُعتمد هذا الرابط في فهرسة القيد."),
                 ("S319", "إسام، رابط ١٣١٢هـ، الملف ص٢١٣", "نسخة أخرى من الصفحات نفسها",
                  "تتطابق الصفحة وترقيمها ونصها مع ص٢٤٢ في رابط ١٣١٦هـ.",
                  "السنة في رابط الفهرس تحتاج إلى مراجعة الحافظ."),
             ]),
        dict(id="W55", title="قيود جبل بني عليم في إجمال ١٢٥ وتحرير ٣٩٧",
             question="ما وجه المقابلة بين رسمَي المزرعة والحاصل في القيدين؟", finding=TIMARS,
             direct={"S312": TD125 + "#page=126", "S27": TD397 + "#page=352"},
             links=[("archives.html#td125", "بطاقة الإجمال"), ("research.html#G03", "سؤال المقابلة بين التحريرات")],
             sides=[
                 ("S312", "إجمال ١٢٥، الأصل ص١٠٢؛ التفريغ ص١١٦", "تفريغ تيمار",
                  "مزرعة Beserhun تابعة لجبل بني عليم من الغربيان، حاصلها ٢٬٢٥٠.",
                  "تدقيق الرسم يحتاج إلى صورة الأصل."),
                 ("S27", "تحرير ٣٩٧، ص٣٤٤ المطبوعة، الملف ص٣٥٢", "نقل التحرير",
                  "مزرعة بسرفوث في جبل بني عليم، حاصلها ٢٬٢٥٠.",
                  "اختلاف الرسم يبقي تعيين الموضع في الدفترين قيد البحث."),
             ]),
    ])
    for key, category, title, period, finding, refs, locator, url, state, limit in [
        ("D74", "printed-book", "صفحة مدفني كفرلاتا في طبعة النقوش", "١٩٣٩م، سنة النشر",
         TOMBS, "S310 S123", "IGLS II ص٣٧٣، ٦٨٥ و٦٨٦", IGLS_KAFR, "linked-scan", "الاتجاهات نسبية إلى القرية."),
        ("D75", "printed-book", "عبس بن عيسى في الدرر الكامنة", "٧٠٧هـ، سنة الوفاة",
         SARJA, "S311 S303", "ج٣، الترجمة ٢٥٥٧، الملف ص٨٥", DURAR + "#page=85", "text-only",
         "يحيل ابن حجر في الخبر إلى ابن حبيب."),
        ("D76", "transcription", "تفريغ قيدَي تيمار جبل بني عليم", "٩٣٢ و٩٣٤هـ، تاريخا التعيين",
         TIMARS, "S312 S27", "الأصل ص١٠٢–١٠٣، التفريغ ص١١٦، الملف ص١٢٦", TD125 + "#page=126", "text-only",
         "الرابط إلى التفريغ الأكاديمي."),
        ("D77", "transcription", "مقتطف عريضة في دفتر أحكام حلب الأول", COURT_PERIOD,
         PETITION, "S313 S153", "الأصل ص١٨٠؛ النقل ص٢٨٤، الملف ص١٣", COURT + "#page=13", "text-only",
         "المقتطف لا يورد تاريخ الحكم أو منطوقه الكامل."),
        ("D78", "salname", "موظفا ناحية أريحا في سالنامة ١٣١٦هـ", SAL1316_PERIOD,
         ADMINISTRATION, "S314", "ص٢٤٢، الملف ص٢١٣", SAL1316 + "#page=213", "linked-scan",
         "يُقرأ قيد السكان في ص٢٤٤، الملف ص٢١٥."),
        ("D79", "salname", "قائمة الرتب في قضاء إدلب سنة ١٣١٦هـ", SAL1316_PERIOD,
         RANK + " " + EDITION, "S315 S314 S319", "ص٢٤٣، الملف ص٢١٤", SAL1316 + "#page=214", "linked-scan",
         "يُقرأ قيد مفتي القضاء في ص٢٤٠، الملف ص٢١١."),
        ("D80", "aerial-photo", "بطاقة لقطة الرويحة الجوية IFPO 25333", "١٩٤٠م",
         PHOTO, "S317", "IFPO 25333، HAL hal-03197850", AIR, "catalog-only",
         "الموضع في بطاقة الحافظ تقريبي."),
    ]:
        data["evidence"].append(dict(id=key, category=category, title=title, period=period, detail=finding,
                                     refs=refs, locator=locator, url=url, state=state, limit=limit,
                                     rights="رابط إلى المصدر المنشور أو بطاقة الحافظ."))
    articles = {row["id"]: row for row in data["articles"]}
    for key, detail, refs, target, label in [
        ("ancient", TOMBS, "S310 S123 S84", "evidence.html#D74", "مدفنا كفرلاتا في طبعة النقوش"),
        ("medieval", SARJA, "S311 S303", "evidence.html#D75", "سرجة في الدرر الكامنة"),
        ("ottoman", TIMARS, "S312 S27", "witnesses.html#W55", "جبل بني عليم في إجمال ١٢٥"),
        ("ottoman", PETITION, "S313 S153", "late-ottoman.html#R50", "عريضة قضاء أريحا في دفتر الأحكام"),
        ("ottoman", ADMINISTRATION + " " + RANK, "S314 S315 S319 S63", "witnesses.html#W54", "تحقيق سالنامة ١٣١٦هـ"),
        ("ottoman", TAHIR, "S316 S306 S315", "late-ottoman.html#R53", "شواهد مفتي إدلب"),
        ("modern", PHOTO, "S317 S154", "evidence.html#D80", "اللقطة الجوية ٢٥٣٣٣"),
        ("contemporary", PROPERTY, "S318", "timeline.html#T253", "دائرة السجل العقاري في أريحا"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))
