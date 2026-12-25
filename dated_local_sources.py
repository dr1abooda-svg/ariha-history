"""Collate dated readings from yearbooks, chronicles, surveys and photograph records."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from parallel_registers_and_heritage import SAL_BASE

E5 = "https://www.persee.fr/doc/syria_0039-7946_1992_num_69_1_7270"
WARDI = "https://mc.dlib.nyu.edu/files/books/columbia_aco001284/columbia_aco001284_lo.pdf"
LAW = (
    "https://www.devletarsivleri.gov.tr/varliklar/dosyalar/eskisiteden/yayinlar/"
    "osmanli-arsivi-yayinlar/129_osmanli_belgelerinde_suriye.pdf"
)
SAL1309 = SAL_BASE + "130900000020"
POPULATION = SAL1309 + "#page=149"
ADMINISTRATION = SAL1309 + "#page=121"
BELL = "https://gertrudebell.ncl.ac.uk/p/gb-3-1-2-1-200"
SERJILLA = "https://media.hal.science/hal-02519639v1"
UNESCO = "https://whc.unesco.org/en/soc/1950"

YEARBOOK_PERIOD = "١٣٠٩هـ / ١٨٩١–١٨٩٢م"
BELL_DATE = "٢٢ آذار ١٩٠٥م"
SERJILLA_DATE = "١٢ نيسان ١٩٣٨م"
WARDI_PERIOD = "٥٤٦هـ / ١١٥١–١١٥٢م، في ترتيب ابن الوردي"
LAW_PERIOD = "٩٤٣هـ / ١٥٣٦م"
E5_PERIOD = "منتصف القرن السادس الميلادي، في تأريخ فوردران"

CHURCH = (
    "يضع فوردران الكنيسة E.5 في وسط البارة القديمة على حافة الوادي الرئيس، ويؤرخ بناءها بمنتصف القرن السادس. "
    "وينشر رسم فسيفساء تمثّل كنيسة بأربعة أبراج، ويقرأ فيها إهداءً للقديس إسطفانوس. "
    "يرد الإهداء ضمن صورة الكنيسة في الفسيفساء، وتبقى نسبة الاسم إلى مبنى E.5 نفسه بحاجة إلى شاهد."
)
CHRONICLE = (
    "يعدّ ابن الوردي حصن البارة وكفر لاتا ضمن المواضع التي ملكها نور الدين بعد أسر جوسلين، في سياق أخبار ٥٤٦هـ. "
    "ويضع فوردران دخول البارة في حيازة نور الدين في أيلول ١١٤٨م. "
    "تحتاج المقابلة إلى ضبط مراحل انتقال السيطرة وتحديد نطاق الحصن والبلدة في الروايات وفي المسح الأثري."
)
HARVEST = (
    "يذكر قانون لواء حلب في النشر الرسمي أن الديموس النقدي للحبوب يؤدّى بعد الحصاد، وأن ديموس الزيتون والقطن "
    "يؤدّى بعد جمع المحصولين. تفيد هذه الفقرة في فصل موعد الأداء عن طريقة احتساب الحاصل. "
    "يبقى تعيين وحدة مبلغ ٣٠٠ في سطر زيت ريحا في تحرير ٣٩٧ مرتبطًا بمقابلة النص في المفصّل أو الإجمال الموازي."
)
TOWN_POPULATION = (
    "تصف السالنامة أريحا بأنها بلدة فيها ٦٥٣ خانة، وتورد ١٥٬٣٣١ نسمة بصيغة مع القرى. "
    "وتطبع في الصفحة التالية جدولًا مستقلًا لقضاء إدلب مجموعه ٤٧٬٣١٥ نسمة، منهم ٢٣٬٨٧٥ من الذكور "
    "و٢٣٬٤٤٠ من الإناث. ويبقى عدد سكان البلدة وحدها وأسماء القرى الداخلة في رقمها قيد التحقق."
)
TOWN_ADMINISTRATION = (
    "يقيد عدد ١٣٠٩هـ مختار أفندي مديرًا لناحية أريحا ورئيسًا لمجلسها، وفؤاد أفندي رئيسًا لمجلس بلديتها، "
    "والحاج محمد آغا أبو هلال بين أعضاء البلدية. ترد هذه الأدوار أيضًا في عدد ١٣٠٨هـ. "
    "ويَرِد ١١٧ قرية وناحية واحدة في ذيل قسم قضاء إدلب."
)
BELL_PHOTO = (
    "تفهرس جامعة نيوكاسل صورة غيرترود بيل المؤرخة في ٢٢ آذار ١٩٠٥ بوصفها لقطة لقطعة إفريز بيزنطي "
    "من كنيسة البارة البازليكية الشمالية، عليها زخرفة ملتفة تضم أشكالًا حية. "
    "تتوافق البطاقة مع ذكر تصوير الإفريز في يوميات اليوم نفسه. يحتاج تعيين موضع القطعة في المبنى إلى مقابلة المسح."
)
SERJILLA_PHOTO = (
    "يحفظ المعهد الفرنسي للشرق الأدنى لقطة جوية عمودية لسرجيلا بتاريخ ١٢ نيسان ١٩٣٨، "
    "بالرقم ٢٢٦٦٦، مصنّفة ضمن تصوير جيش المشرق. تتيح الصورة مراجعة امتداد الأطلال في تاريخ الالتقاط. "
    "يحتاج تعيين كل مبنى في الصورة إلى مقابلة مخطط أثري مؤرّخ."
)
CONDITION = (
    "ينقل مركز التراث العالمي عن الدولة الطرف في تقييم ٢٠١٣ رصد أضرار في البارة مع ذكر دير سنبل "
    "وقلعة أبي سفيان والمدافن الهرمية، وتخريب في سرجيلا شمل تابوتًا حجريًا عند المدخل. "
    "يؤرخ التقرير الرصد في ذلك الوقت، وتتيح تقارير ٢٠٢٣ و٢٠٢٦ مقارنة مواضع الرصد بحسب كل معاينة."
)


def add_dated_local_sources(data, date):
    witnesses = [
        ("S271", "C270", "T210", "ancient", E5_PERIOD, None,
         "مسح كنيسة البارة E.5 والفسيفساء", CHURCH, E5, E5 + "?pageId=T1_187", "study",
         "جان باسكال فوردران، Syria 69، ١٩٩٢، ص١٧١–٢١٠؛ ص١٧١ و١٨٦–١٨٧ والأشكال ١ و١٧ و١٨.",
         "قُرئ تحديد موضع الكنيسة ووصف صورة الفسيفساء وموضع الإهداء.",
         "S271 S265", "L09", "G15", "", "تأريخ أثري تقريبي", "S271"),
        ("S272", "C271", "T211", "medieval", WARDI_PERIOD, (1151, 1152),
         "حصن البارة وكفر لاتا في رواية ابن الوردي", CHRONICLE, WARDI, WARDI + "#page=78", "reference",
         "تاريخ ابن الوردي، ص٧١–٧٢، الملف ص٧٧–٧٨، من بدء أخبار ٥٤٦هـ حتى بدء ٥٤٧هـ.",
         "قوبلت صورتا مطلع السنة وصفحة أسماء المواضع في نسخة مكتبات جامعة نيويورك.",
         "S272 S257 S244", "L09 L28", "G10 G15", "", "سنة الخبر في ترتيب المؤرخ", "S272"),
        ("S273", "C272", "T212", "early", LAW_PERIOD, (1536, 1536),
         "موعد أداء ديموس المحاصيل في قانون لواء حلب", HARVEST, LAW, LAW + "#page=29", "reference",
         "سوريا في الوثائق العثمانية، الوثيقة ٢، ص٢٩ المطبوعة والرقمية؛ النص من TT.d. 1087، ص١–٤.",
         "قُرئت فقرة أداء الديموس في التفريغ الرسمي، وقوبلت بإحالة النص المنشور نفسه.",
         "S273 S126 S03", "L01", "G08", "td397", "تاريخ القانون في النشر", "S126"),
        ("S274", "C273", "T213", "late", YEARBOOK_PERIOD, (1891, 1892),
         "خانات أريحا وسكانها مع القرى في سالنامة ١٣٠٩هـ", TOWN_POPULATION,
         SAL1309, POPULATION, "salname",
         "إسام D02458، العدد ٢٠؛ ص١٣٠–١٣١ المطبوعة، الملف ص١٤٩–١٥٠.",
         "قوبلت عبارة مع القرى في المتن وصفّ المجموع في جدول قضاء إدلب.",
         "S274 S259 S251", "L01 L02", "G04 G06 G15", "", "سنة النشرة", "S274"),
        ("S275", "C274", "T214", "late", YEARBOOK_PERIOD, (1891, 1892),
         "إدارة ناحية أريحا وبلديتها في سالنامة ١٣٠٩هـ", TOWN_ADMINISTRATION,
         SAL1309, ADMINISTRATION, "salname", "إسام D02458، العدد ٢٠؛ ص١٠٢ المطبوعة، الملف ص١٢١.",
         "قوبلت أسماء المدير ورئاسة مجلس البلدية وعضوية الحاج محمد آغا أبو هلال في صورة الصفحة.",
         "S275 S267 S251", "L01 L02", "G04 G06 G15", "", "سنة النشرة", "S274"),
        ("S276", "C275", "T215", "late", BELL_DATE, (1905, 1905),
         "صورة إفريز الكنيسة الشمالية في البارة", BELL_PHOTO, BELL, BELL, "reference",
         "أرشيف غيرترود بيل، جامعة نيوكاسل، GB/3/1/2/1/200، رقم الألبوم B_200.",
         "قوبل وصف الصورة وتاريخها في فهرس الحافظ مع يوميات الزيارة.",
         "S276 S266", "L09", "G15", "", "تاريخ الصورة في فهرس الحافظ", "S276"),
        ("S277", "C276", "T216", "modern", SERJILLA_DATE, (1938, 1938),
         "لقطة جوية عمودية لسرجيلا من عهد الانتداب", SERJILLA_PHOTO, SERJILLA,
         "https://media.hal.science/hal-02519639/file/ifpo_22666.jpg", "reference",
         "المعهد الفرنسي للشرق الأدنى، Ifpo-22666، فهرس HAL رقم hal-02519639.",
         "قوبل تاريخ الالتقاط واسم الموضع ومعرّف الصورة في سجل الفهرس.",
         "S277", "L32", "G15", "", "تاريخ الصورة في فهرس الحافظ", "S277"),
        ("S278", "C277", "T217", "modern", "٢٠١٣م", (2013, 2013),
         "البارة وسرجيلا في تقرير حالة الصون لعام ٢٠١٣", CONDITION, UNESCO, UNESCO, "reference",
         "مركز التراث العالمي، حالة الصون ٢٠١٣، الملف ١٣٤٨، فقرة تقرير الدولة الطرف.",
         "قُرئت فقرتا البارة وسرجيلا في النص المنشور عن الدولة الطرف.",
         "S278 S270", "L09 L32", "G10 G15", "", "سنة تقرير حالة الصون", "S278"),
    ]
    places = {item["id"]: item for item in data["places"]}
    gaps = {item["id"]: item for item in data["gaps"]}
    topics = {"ancient": "الآثار والعمارة", "medieval": "تاريخ البارة", "early": "الجباية",
              "late": "أريحا ومحيطها في العهد العثماني المتأخر", "modern": "الصور التاريخية وصون المواقع"}
    for (source, claim, event, era, period, years, title, finding, url, direct, kind,
         locator, check, refs, place_ids, gap_ids, archive, date_kind, work) in witnesses:
        data["sources"].append(dict(
            id=source, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=check, accessCode="read",
            statusDate=date, checkScope=check, workKey=work, sharedAccess=None,
            relatedClaims=[claim], relatedGaps=gap_ids.split(), relatedPlaces=place_ids.split(),
            relatedEvents=[event],
        ))
        data["claims"].append((claim, topics[era], period, title, finding, "verified", refs))
        data["timeline"].append(dict(
            id=event, era=era, period=period, title=title, description=finding, refs=refs, claims=claim,
            places=place_ids, gaps=gap_ids, archive=archive, level="verified", topic=title,
            dateKind=date_kind, gregorianRange=years,
        ))
        for key in place_ids.split():
            places[key]["refs"] += " " + source
            places[key]["claims"] += " " + claim
        for key in gap_ids.split():
            gaps[key]["claims"] += " " + claim
    sort_timeline(data)
    add_yearbook_tables(data)
    add_evidence_and_articles(data)
    apply_gap_reviews(data, Path("dated-local-reviews.json"))


def add_yearbook_tables(data):
    for key, title, locator, url, detail, limit, refs in [
        ("R43", "سكان أريحا وقضاء إدلب في سالنامة ١٣٠٩هـ", "ص١٣٠–١٣١ المطبوعة، الملف ص١٤٩–١٥٠",
         POPULATION, TOWN_POPULATION, "تُقرأ أعداد البلدة ومجموع البلدة مع القرى ومجموع القضاء في نطاقاتها.", "S274"),
        ("R44", "مجلسا الناحية والبلدية في سالنامة ١٣٠٩هـ", "ص١٠٢ المطبوعة، الملف ص١٢١",
         ADMINISTRATION, TOWN_ADMINISTRATION, "قيد الوظيفة في سنة النشرة. تاريخ التولية ومدتها بحاجة إلى قرار.", "S275"),
    ]:
        data["lateRecords"].append(dict(id=key, kind="salname", period=YEARBOOK_PERIOD, title=title,
                                        locator=locator, url=url, detail=detail, limit=limit, refs=refs,
                                        state="facsimile"))
    for scope, value, note in [
        ("بلدة أريحا", "653 خانة", "عدد الخانات في البلدة."),
        ("أريحا مع القرى", "15,331 نسمة", "ورد الرقم مع عبارة مع القرى، دون جدول بأسماء القرى."),
        ("قضاء إدلب", "47,315 نسمة", "مجموع جدول القضاء في الصفحة التالية؛ 23,875 ذكورًا و23,440 إناثًا."),
    ]:
        data["lateStats"].append(dict(period=YEARBOOK_PERIOD, scope=scope, value=value, record="R43", note=note))
    for key, name, latin, role in [
        ("P75", "مختار أفندي", "Muhtar Efendi", "مدير الناحية ورئيس مجلسها"),
        ("P76", "فؤاد أفندي", "Fuad Efendi", "رئيس مجلس البلدية"),
        ("P77", "الحاج محمد آغا أبو هلال", "Hacı Mehmed Ağa Ebû Hilâl", "عضو مجلس البلدية"),
    ]:
        data["latePeople"].append(dict(
            id=key, record="R44", name=name, latin=latin, role=role, scope="ناحية أريحا",
            note="موضع ذكر في نشرة ١٣٠٩هـ. توثيق الهوية ومدّة المنصب يحتاج إلى وثيقة أخرى.",
            period=YEARBOOK_PERIOD, locator="ص١٠٢ المطبوعة، الملف ص١٢١", refs="S275",
            kind="salname", state="facsimile",
        ))


def add_evidence_and_articles(data):
    data["evidenceCategories"]["archaeological-report"] = "دراسة مسح أثري"
    for key, category, period, title, detail, refs, locator, url, state, limit, rights in [
        ("D47", "archaeological-report", E5_PERIOD, "كنيسة E.5 في دراسة البارة", CHURCH,
         "S271", "Syria 69، ص١٧١ و١٨٦–١٨٧، الشكلان ١٧ و١٨", E5, "text-only",
         "وصف التأريخ والمخطط والإهداء كما في المسح.", "رابط بحث منشور لدى بيرسيه."),
        ("D48", "printed-book", WARDI_PERIOD, "صفحة حصن البارة وكفر لاتا", CHRONICLE,
         "S272 S257", "ص٧١–٧٢ المطبوعة، الملف ص٧٧–٧٨", WARDI + "#page=78", "linked-scan",
         "تاريخ الخبر بحسب ترتيب ابن الوردي.", "رابط إلى الصورة المطبوعة لدى مكتبات جامعة نيويورك."),
        ("D49", "salname", YEARBOOK_PERIOD, "صورة فقرة خانات أريحا وسكانها مع القرى", TOWN_POPULATION,
         "S274", "ص١٣٠–١٣١ المطبوعة (الملف ص١٤٩–١٥٠)", POPULATION, "linked-scan",
         "الرقم الأول خانات البلدة، والثاني تعدادها مع القرى بحسب المتن.", "رابط إلى النسخة الرقمية لدى مكتبة إسام."),
        ("D50", "historical-photo", BELL_DATE, "قطعة الإفريز البيزنطي في صورة بيل", BELL_PHOTO,
         "S276 S266", "جامعة نيوكاسل، GB/3/1/2/1/200، B_200", BELL, "linked-scan",
         "اسم الكنيسة بحسب الفهرس، وموضع القطعة بحاجة إلى مقابلة المخطط.",
         "رابط الحافظ؛ الفهرس يبيّن رخصة المشاع الإبداعي CC BY-SA 4.0."),
        ("D51", "aerial-photo", SERJILLA_DATE, "صورة سرجيلا الجوية، ١٩٣٨", SERJILLA_PHOTO,
         "S277", "المعهد الفرنسي للشرق الأدنى، Ifpo-22666؛ hal-02519639", SERJILLA, "linked-scan",
         "اللقطة مرجع لحالة الأطلال في تاريخ الالتقاط.", "رابط إلى سجل المعهد وصورته."),
        ("D52", "condition-report", "٢٠١٣م", "البارة وسرجيلا في رصد حالة الصون", CONDITION,
         "S278", "مركز التراث العالمي، الملف ١٣٤٨، تقرير حالة الصون ٢٠١٣", UNESCO, "text-only",
         "تقييم مؤسسي منسوب إلى الدولة الطرف.", "رابط إلى النص الرسمي لدى مركز التراث العالمي."),
    ]:
        data["evidence"].append(dict(id=key, category=category, period=period, title=title, detail=detail,
                                      refs=refs, locator=locator, url=url, state=state, limit=limit, rights=rights))

    data["comparisons"].extend([
        dict(id="W50", title="خانات أريحا ومن يشملهم رقم السكان",
             question="ما نطاق الأعداد الواردة لأريحا في سالنامات ١٣٠٥ و١٣٠٩ و١٣١٠هـ؟",
             finding=TOWN_POPULATION,
             links=[("late-ottoman.html#R43", "جدول الأعداد في ١٣٠٩هـ"), ("evidence.html#D49", "موضع الفقرة في السالنامة")],
             sides=[
                 ("S259", "سالنامة ١٣٠٥هـ", "وصف البلدة", "٦٥٣ خانة و٤٬١٥٠ نسمة.", "نطاق الرقم هو البلدة."),
                 ("S274", "سالنامة ١٣٠٩هـ، ص١٣٠–١٣١", "متن وجدول", "٦٥٣ خانة في البلدة، و١٥٬٣٣١ نسمة مع القرى.",
                  "للقضاء جدول مستقل مجموعه ٤٧٬٣١٥ نسمة."),
                 ("S251", "سالنامة ١٣١٠هـ", "وصف البلدة والناحية", "٦٥٣ خانة و٤٬١٠٦ نسمة في البلدة.",
                  "عدد القرى في قيد الناحية منفصل عن سكان البلدة."),
             ]),
        dict(id="W51", title="زمن انتقال السيطرة على البارة إلى نور الدين",
             question="كيف ترد البارة في تسلسل الرواية وفي التأريخ الأثري؟", finding=CHRONICLE,
             links=[("evidence.html#D48", "صفحة ابن الوردي"), ("timeline.html#T211", "موضع الخبر في الخط الزمني")],
             sides=[
                 ("S272", "تاريخ ابن الوردي، ص٧١–٧٢", "رواية حولية", "يورد حصن البارة وكفر لاتا بعد أسر جوسلين في أخبار ٥٤٦هـ.",
                  "ترتيب الخبر في باب السنة هو موضع التأريخ."),
                 ("S257", "فوردران، دراسة تحصينات البارة", "مسح وتأريخ", "يؤرّخ دخول البارة في حيازة نور الدين بأيلول ١١٤٨م.",
                  "تمييز البلدة والحصن ومراحل السيطرة يحتاج إلى نصوص موازية."),
             ]),
    ])
    articles = {item["id"]: item for item in data["articles"]}
    for key, detail, refs, link, label in [
        ("ancient", CHURCH, "S271 S265", "evidence.html#D47", "دراسة الكنيسة E.5 وفسيفسائها"),
        ("medieval", CHRONICLE, "S272 S257 S244", "witnesses.html#W51", "تأريخ انتقال السيطرة على البارة"),
        ("ottoman", HARVEST, "S273 S126 S03", "timeline.html#T212", "موعد أداء ديموس المحاصيل"),
        ("ottoman", TOWN_POPULATION, "S274 S259 S251", "witnesses.html#W50", "مقارنة نطاقات أعداد أريحا"),
        ("ottoman", TOWN_ADMINISTRATION, "S275 S267 S251", "late-ottoman.html#R44", "مجلسا أريحا في عدد ١٣٠٩هـ"),
        ("modern", BELL_PHOTO, "S276 S266", "evidence.html#D50", "إفريز كنيسة البارة في صورة بيل"),
        ("modern", SERJILLA_PHOTO, "S277", "evidence.html#D51", "صورة سرجيلا الجوية في ١٩٣٨"),
        ("contemporary", CONDITION, "S278 S270", "evidence.html#D52", "رصد البارة وسرجيلا في ٢٠١٣"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((link, label))
