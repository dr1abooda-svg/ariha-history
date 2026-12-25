"""Connect new scans and finding aids to outstanding research questions."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from mufti_register_and_water_research import YILDIZ

TCHALENKO = "https://repo.library.stonybrook.edu/xmlui/handle/11401/88831"
TCHALENKO_SCAN = (
    "https://repo.library.stonybrook.edu/xmlui/bitstream/handle/11401/88831/75281.pdf?isAllowed=y&sequence=1"
)
TD544_INDEX = "https://www.devletarsivleri.gov.tr/cdn?fileId=135#page=71"
TD544_PERIOD = "عهد سليم الثاني / ١٥٦٦–١٥٧٤م، بحسب الفهرس"
HPI = "https://hpi.tda-sy.org/public/uploads/posts/pdf/Eab3q4uQMUeEsy0pRXWGGJQOM4qKltrlJRrStWBr.pdf"
MUFTI_CATALOG = "https://kutuphane.isam.org.tr/detayilhtezt.php?navdil=eng&tidno=22689"
SANA_SUSPENSION = "https://sana.sy/governorates/edlib/2183441/"
SANA_RESUMPTION = "https://sana.sy/photos/2187692/"
BOA = "https://katalog.devletarsivleri.gov.tr/"

TURAN = (
    "يضع تشالنكو طوران وخرائبها على السفح الشرقي لجبل ريحا، على نحو ستة كيلومترات جنوب شرقي أريحا. "
    "وتقابل إحالته إلى الشبكة D-X-15 العلامة ١٥ جنوب شرقي أريحا على لوحة جبل الزاوية. "
    "ويحيل أيضًا إلى اللوحتين ١٥٢ (رقم ٦٨) و١٥٣ من المجلد الثاني، ويطرح احتمال صلتها بدير مار قورقه الوارد في قوائم الأديرة السريانية. "
    "تؤكد الصفحة إحالة فهرس الصورة المؤرخة سنة ١٩٤٠، وتبقى مطابقة الخرائب بموضع حديث وتعيين الدير قيد التحقيق."
)
BARA_INSCRIPTION = (
    "تصف جانين سورديل-تومين نقش بناء من أربعة أسطر على الجدار الشرقي لمسجد صغير في خرابات عنكور بالبارة. "
    "وتُرجّح قراءة السنة ٤٩٧هـ بعد مناقشة احتمال التباس رسم السبعة والتسعة. "
    "تُسند قراءة التاريخ إلى هذا الحجر، وتبقى نسبة المصليات الأخرى في الموقع إلى الفترة نفسها فرضية معمارية."
)
TD544 = (
    "يعيّن الفهرس الرسمي ص٣٣ لقيد نفس ريحا وص٣٣–٣٤ لناحية جبل السماق في إجمال حلب ٥٤٤. "
    "وينسب الدفتر إلى عهد سليم الثاني ويذكر أن نهايته ناقصة. يضع الفهرس الموضع في نطاق خواص السلطان، ص٤–٧٢. "
    "تحتاج قراءة بنود زيت ريحا ومقارنتها بتحرير ٣٩٧ إلى صورة ص٣٣ وما يجاورها."
)
MUFTI = (
    "تحيل إسرا يلدز إلى DH.MKT. 830/27 بشأن استفسار عن محاكمة نائب إدلب محمد نوري، وإلى "
    "DH.MKT. 2642/71 بشأن برقية تطلب بقاء مفتي إدلب الشيخ نوري في منصبه. "
    "وتعيّن İ.ML. 81/1326 وBEO 3149/236107 لمراسلات إعادة الراتب. "
    "وتنقل من ملف المشيخة مكاتبة تحيل إلى كتاب رقم ٣٦ يفيد بإرسال منشور توليته الإفتاء، وإلى محضر ولاية حلب رقم ٤١٥. "
    "تبقى صور الوثائق لازمة لضبط تسلسل التولية والعزل والراتب."
)
MOSQUE = (
    "يقابل تقرير كانون الأول ٢٠٢١ صورة كتابة باب المئذنة الرئيس قبل ترميم ٢٠٠٨ بصورة أحدث، "
    "ويذكر صعوبة القراءة بعد تآكل السطح. ويعرض صورًا مستقلة لنقش المدخل الشمالي ولوحتَي المدخل الشرقي. "
    "تتيح الصفحات ربط كل كتابة بموضعها في البناء. وتبقى مقابلة الألقاب والتواريخ المتآكلة بحاجة إلى صور أقرب."
)
RENEWAL = (
    "ينشر التقرير صورة نقش مستقل فوق الباب الثاني في الطابق العلوي للمئذنة. "
    "ويظهر أسفل لوحتَي الكتابة رقم ١٣٤٥هـ، الذي يفسّره التقرير بتاريخ تجديد المئذنة ويورده مقابل ١٩٢٧م. "
    "يوثّق هذا الشاهد مرحلة تجديد في عهد الانتداب، ويخص الباب العلوي."
)
SUSPENSION = (
    "نقلت سانا في ١٩ كانون الثاني ٢٠٢٥ إعلان وزارة الداخلية إيقاف معاملات الأحوال المدنية في إدلب وريفها "
    "من ١٩ إلى ٢٣ كانون الثاني، للصيانة الإلكترونية وتحديث البيانات ومطابقتها. "
    "يتناول البيان دوائر المحافظة وريفها."
)
RESUMPTION = (
    "وثّق خبر مصوّر في سانا يوم ٤ شباط ٢٠٢٥ استئناف دائرة الأحوال المدنية في مدينة أريحا تقديم الثبوتيات والأوراق الرسمية. "
    "يعيّن الخبر جهة محلية لإصدار الوثائق في ذلك التاريخ. وتبقى سنوات أقدم السجلات المحفوظة وشروط الاطلاع عليها قيد التحقق."
)


def add_maps_and_administration_sources(data, date):
    records = [
        ("S279", "C278", "T218", "ancient", "قرى العصور القديمة المتأخرة في مسح تشالنكو", None,
         "طوران وخرائبها في فهرس تشالنكو", TURAN, TCHALENKO, TCHALENKO_SCAN + "#page=130", "study",
         "جورج تشالنكو، القرى الأثرية في شمال سورية، ج٣، ١٩٥٨، ص١٠٦؛ الملف ص١٣٠ للمدخل TUR’ÂN وص٢٢١ للخريطة ٣.",
         "قُرئت الصفحة وقوبلت العلامة ١٥ في الشبكة D-X على اللوحة ٣ ببطاقة الصورة.",
         "S279 S268", "L41 L01", "G15", "", "نطاق المسح الأثري", "S279", "verified"),
        ("S280", "C279", "T219", "medieval", "٤٩٧هـ / ١١٠٣–١١٠٤م بحسب قراءة الناشرة", (1103, 1104),
         "قراءة تاريخ نقش مسجد خرابات عنكور في البارة", BARA_INSCRIPTION,
         TCHALENKO, TCHALENKO_SCAN + "#page=133", "study",
         "جانين سورديل-تومين، نقوش البارة العربية، الملحق الرابع من تشالنكو ج٣، ص١٠٩–١١٠، الملف ص١٣٣–١٣٤؛ ج٢ اللوحة ١٥٠ رقم ٤١.",
         "قُرئ وصف الحجر وترجيح السنة. قراءة ٤٩٧هـ من نشر الباحثة.",
         "S280", "L09", "G10 G15", "", "ترجيح تاريخ في نشر النقش", "S279", "inferred"),
        ("S281", "C280", "T220", "early", TD544_PERIOD, (1566, 1574),
         "قيد ريحا في إجمال حلب ٥٤٤", TD544, TD544_INDEX, TD544_INDEX, "catalog",
         "مقدمة نشر تحرير حلب ٣٩٧، ص٦٣ المطبوعة، الملف ص٧١، فقرة BOA, TD 544.",
         "قوبل عنوان فهرس الإجمال وموضع نفس ريحا في النشر الرسمي. صورة القيد مطلوبة.",
         "S281 S04 S262", "L01 L16", "G03 G08 G15", "td544", "عهد السلطان في الفهرس", "S01", "verified"),
        ("S282", "C281", "T221", "late", "١٩٠٦–١٩١٠م، نطاق المكاتبة المنقولة", (1906, 1910),
         "ملفات ولاية مفتي إدلب محمد نوري ومراسلات راتبه", MUFTI,
         MUFTI_CATALOG, YILDIZ, "study",
         "إسرا يلدز، جامعة إسطنبول ٢٠١٧، الرسالة ٤٦٥٦٩٣، ص١٧٦–١٧٧، حاشية ٢٥٢؛ وملحق الأحوال عند برهان الدين، حاشية ٤٢.",
         "قُرئت المكاتبة المنقولة والهوامش ذات أرقام الحفظ. صور أصول الملفات مطلوبة.",
         "S282 S189 S191", "L01 L02", "G04 G05 G06", "", "التواريخ في المكاتبة المنقولة", "S189", "indirect"),
        ("S283", "C282", "T222", "modern", "٢٠٠٨م، سنة الترميم؛ ٢٠٢١م، سنة التقرير", (2008, 2021),
         "توثيق مصوّر لنقوش الجامع الكبير في أريحا", MOSQUE, HPI, HPI + "#page=10", "reference",
         "مبادرة حماية التراث، منظمة اليوم التالي، مشروع المراقبين، تقرير جامع أريحا الكبير، كانون الأول ٢٠٢١، ص٩–١٢.",
         "قُوبلت صور الباب الرئيس للمئذنة والمدخل الشمالي ووصف مواضع كتابات المدخل الشرقي.",
         "S283 S143", "L01 L31", "G10 G15", "", "زمن الترميم والتوثيق", "S283", "verified"),
        ("S284", "C283", "T223", "modern", "١٣٤٥هـ / ١٩٢٦–١٩٢٧م", (1926, 1927),
         "نقش تجديد مئذنة الجامع الكبير في ١٣٤٥هـ", RENEWAL, HPI, HPI + "#page=11", "reference",
         "تقرير جامع أريحا الكبير، ص١١، الصورة العلوية؛ نقش الباب الثاني للمئذنة.",
         "قُوبل رقم ١٣٤٥ في الصورة مع تعليق التقرير وموضع اللوحتين.",
         "S284 S283", "L01 L31", "G10 G15", "", "رقم السنة على النقش", "S283", "verified"),
        ("S285", "C284", "T224", "modern", "١٩–٢٣ كانون الثاني ٢٠٢٥م", (2025, 2025),
         "توقف معلن لمعاملات الأحوال المدنية في إدلب وريفها", SUSPENSION,
         SANA_SUSPENSION, SANA_SUSPENSION, "reference", "سانا، إعلان وزارة الداخلية، ١٩ كانون الثاني ٢٠٢٥.",
         "قُرئ نطاق البيان وتواريخ التوقف المعلنة وأسبابه.",
         "S285", "L02", "G04 G06", "", "المدة المعلنة", "S285", "verified"),
        ("S286", "C285", "T225", "modern", "٤ شباط ٢٠٢٥م، تاريخ التوثيق", (2025, 2025),
         "استئناف خدمات دائرة الأحوال المدنية في أريحا", RESUMPTION,
         SANA_RESUMPTION, SANA_RESUMPTION, "reference", "سانا، خبر مصوّر من مدينة أريحا، ٤ شباط ٢٠٢٥.",
         "قُوبل اسم الدائرة ومكانها مع عنوان الخبر ووقت النشر.",
         "S286 S285", "L01", "G04 G06", "", "تاريخ الخبر المصوّر", "S286", "verified"),
    ]
    topics = {"ancient": "الجغرافيا الأثرية", "medieval": "النقوش والعمارة", "early": "التحرير والجباية",
              "late": "القضاء والإفتاء", "modern": "المعالم والإدارة المحلية"}
    places = {item["id"]: item for item in data["places"]}
    gaps = {item["id"]: item for item in data["gaps"]}
    for (source, claim, event, era, period, years, title, finding, url, direct, kind,
         locator, check, refs, place_ids, gap_ids, archive, date_kind, work, level) in records:
        data["sources"].append(dict(
            id=source, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=check,
            accessCode="partial" if kind == "catalog" else "read",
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
    places["L41"]["description"] += " " + TURAN
    places["L41"]["coordState"] = "موضع على لوحة تاريخية؛ مطابقة الإحداثيات الحديثة قيد التحقق"
    add_archive_links(data)
    add_evidence_and_articles(data)
    apply_gap_reviews(data, Path("maps-and-administration-reviews.json"))


def add_archive_links(data):
    data["archives"].append(dict(
        id="td544", year="١٥٦٦–١٥٧٤م، عهد سليم الثاني", hijri="عهد سليم الثاني",
        number="BOA TD 544 / TT.d. 544", page="نفس ريحا ص٣٣؛ جبل السماق ص٣٣–٣٤",
        description=TD544, level="missing", refs="S281 S04", gap="G08", originalReviewed=False,
    ))
    data["lateRecords"].append(dict(
        id="R45", kind="orders", period="١٩٠٦–١٩١٠م، نطاق المكاتبة المنقولة",
        title="مراسلات ولاية مفتي إدلب محمد نوري أفندي",
        locator="DH.MKT. 830/27 و2642/71؛ İ.ML. 81/1326؛ BEO 3149/236107",
        detail=MUFTI, limit="إحالات منشورة إلى ملفات متعددة. تسلسل الإجراءات يحتاج إلى صورها الأصلية.",
        url=YILDIZ, refs="S282 S189", state="text",
    ))


def add_access_cards(records):
    for key, title, period, kind, holder, code, known, limit, request, links, refs, gaps, related in [
        ("A30", "إجمال حلب ٥٤٤ · قيد نفس ريحا", TD544_PERIOD, "tahrir", "الأرشيف العثماني، إسطنبول",
         "BOA TD 544 / TT.d. 544", TD544,
         "التعيين من الفهرس المنشور. صورة ص٣٣ وموضع الحاصل في أصل الإجمال مطلوبان.",
         "اطلب ص٣٢–٣٥ وعنوان قسم خواص السلطان. قارن وحدة الزيت وحاصل كل بند بص٥٣٧ من مفصّل حلب ٣٩٧.",
         [(TD544_INDEX, "الفهرس الرسمي، ص٦٣"), (BOA, "فهرس الحافظ")], "S281 S04 S03",
         ["G03", "G08", "G15"], [("archives.html#td544", "بطاقة الإجمال")]),
        ("A31", "مراسلات محمد نوري أفندي بشأن إفتاء إدلب", "مطلع القرن العشرين", "petition",
         "الأرشيف العثماني وأرشيف المشيخة في إسطنبول",
         "DH.MKT. 830/27 و2642/71؛ İ.ML. 81/1326؛ BEO 3149/236107", MUFTI,
         "ملفات الإحالات والنص المنقول من المشيخة بحاجة إلى مقابلة الأصول.",
         "اطلب الملفات المذكورة وكتاب المشيخة رقم ٣٦ ومنشور التولية ومحضر ولاية حلب رقم ٤١٥، وراجع ملف أحوال ١٢٨/٩.",
         [(YILDIZ, "النص المنشور والهوامش"), (BOA, "فهرس الأرشيف العثماني")],
         "S282 S189 S191", ["G04", "G05", "G06"],
         [("late-ottoman.html#R45", "بطاقة المراسلات"), ("archive-access.html#A21", "ملف الأحوال")]),
    ]:
        records.append(dict(
            id=key, title=title, period=period, kind=kind, state="catalog", priority="2", holder=holder,
            code=code, known=known, limit=limit, request=request, links=links, refs=refs, gaps=gaps,
            related=related,
        ))


def add_evidence_and_articles(data):
    for key, category, period, title, detail, refs, locator, url, state, limit, rights in [
        ("D53", "printed-book", "١٩٥٨م، سنة نشر المسح", "صفحة طوران عند جورج تشالنكو",
         TURAN, "S279 S268", "ج٣ ص١٠٦، الملف ص١٣٠", TCHALENKO_SCAN + "#page=130", "linked-scan",
         "الموضع التقريبي وإحالات المخططات من مسح تشالنكو.", "رابط إلى النسخة الرقمية لدى جامعة ستوني بروك."),
        ("D54", "printed-book", "٤٩٧هـ بحسب قراءة الناشرة", "وصف نقش مسجد خرابات عنكور في البارة",
         BARA_INSCRIPTION, "S280", "ج٣ ص١٠٩–١١٠، الملف ص١٣٣–١٣٤", TCHALENKO_SCAN + "#page=133", "linked-scan",
         "القراءة مرجّحة في التحقيق.", "رابط إلى الصفحات المنشورة لدى جامعة ستوني بروك."),
        ("D55", "printed-book", TD544_PERIOD, "صورة فهرس إجمال حلب ٥٤٤",
         TD544, "S281 S04", "تحرير حلب ٣٩٧، المقدمة ص٦٣، الملف ص٧١", TD544_INDEX, "catalog-only",
         "صورة الفهرس. صورة أصل ص٣٣ من الدفتر مطلوبة.", "رابط إلى النشر الرسمي للأرشيف."),
        ("D56", "inscription-photo", "صور قبل ترميم ٢٠٠٨ وبعده، نشر ٢٠٢١", "صور كتابة باب المئذنة ومداخل الجامع",
         MOSQUE, "S283", "تقرير جامع أريحا الكبير، ص١٠–١٢", HPI + "#page=10", "linked-scan",
         "تُقابل الصور مع مواضعها كما يعيّنها التقرير.", "رابط إلى التقرير والصور لدى الجهة الناشرة."),
        ("D57", "inscription-photo", "١٣٤٥هـ / ١٩٢٦–١٩٢٧م", "صورة تاريخ التجديد فوق الباب العلوي للمئذنة",
         RENEWAL, "S284", "تقرير جامع أريحا الكبير، ص١١، الصورة العلوية", HPI + "#page=11", "linked-scan",
         "يخص الرقم نقش الباب العلوي كما يظهر في التقرير.", "رابط إلى التقرير والصور لدى الجهة الناشرة."),
        ("D58", "original-map", "١٩٥٨م، سنة نشر اللوحة", "علامة طوران على خريطة جبل الزاوية",
         "تظهر العلامة ١٥ في مربع D-X جنوب شرقي رمز أريحا على خريطة جبل الزاوية، وفق إحالة مدخل طوران في ص١٠٦.",
         "S279 S268", "ج٣، الخريطة ٣، الملف ص٢٢١", TCHALENKO_SCAN + "#page=221", "linked-scan",
         "تعيين العلامة على شبكة اللوحة. مطابقتها بالإحداثيات الحديثة قيد التحقق.",
         "رابط إلى لوحة المسح المنشورة لدى جامعة ستوني بروك."),
    ]:
        data["evidence"].append(dict(id=key, category=category, period=period, title=title, detail=detail,
                                      refs=refs, locator=locator, url=url, state=state, limit=limit, rights=rights))

    mosque = next(item for item in data["comparisons"] if item["id"] == "W19")
    mosque["finding"] += " " + MOSQUE
    mosque["sides"].append((
        "S283", "ص١٠–١٢ من التقرير", "صور وفهرس مواضع", "يفصل كتابة باب المئذنة عن نقوش مداخل الجامع.",
        "تحتاج الأجزاء المتآكلة إلى قراءة من صور أدق أو من طبعة أقدم.",
    ))
    mosque["links"].append(("evidence.html#D56", "الصور ومواضع النقوش"))
    articles = {item["id"]: item for item in data["articles"]}
    for key, detail, refs, link, label in [
        ("ancient", TURAN, "S279 S268", "evidence.html#D53", "طوران في مسح تشالنكو"),
        ("medieval", BARA_INSCRIPTION, "S280", "evidence.html#D54", "قراءة نقش خرابات عنكور في البارة"),
        ("medieval", MOSQUE, "S283 S143", "witnesses.html#W19", "مواضع نقوش الجامع ومقارنة الصور"),
        ("ottoman", TD544, "S281 S04 S262", "archive-access.html#A30", "قيد ريحا في إجمال ٥٤٤"),
        ("ottoman", MUFTI, "S282 S189 S191", "archive-access.html#A31", "مراسلات ولاية محمد نوري أفندي"),
        ("modern", RENEWAL, "S284 S283", "evidence.html#D57", "نقش تجديد المئذنة سنة ١٣٤٥هـ"),
        ("contemporary", SUSPENSION + " " + RESUMPTION, "S285 S286", "timeline.html#T225", "استئناف الأحوال المدنية في أريحا"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((link, label))
    articles["ancient"]["related"].append(("evidence.html#D58", "علامة طوران على لوحة جبل الزاوية"))
