"""Printed biographical witnesses, an inscription plate, and local records."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline

BITAR_SCAN = "https://files.turath.io/pdf/%D8%A7%D9%84%D8%AA%D8%B1%D8%A7%D8%AC%D9%85%20%D9%88%D8%A7%D9%84%D8%B7%D8%A8%D9%82%D8%A7%D8%AA/%D8%AD%D9%84%D9%8A%D8%A9%20%D8%A7%D9%84%D8%A8%D8%B4%D8%B1%20%D9%81%D9%8A%20%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%20%D8%A7%D9%84%D9%82%D8%B1%D9%86%20%D8%A7%D9%84%D8%AB%D8%A7%D9%84%D8%AB%20%D8%B9%D8%B4%D8%B1%20-%20%D8%A7%D9%84%D8%A8%D9%8A%D8%B7%D8%A7%D8%B1%2001-03/85437.pdf"
IBN_HAJAR = "https://www.islamicbook.ws/tarekh/inba-algmr-005.html#:~:text=فتوجه%20إلى%20أريحا"
SAKHAWI = "https://ablibrary.net/book_content/b/2240/190?lang=ar"
TADIELLO = "https://unitesi.unive.it/handle/20.500.14247/1867"
CONCORDIA_PLATE = "https://unitesi.unive.it/bitstream/20.500.14247/1867/1/815300-1167304.pdf#page=158"
KAFR_NAJD = "https://www.islamarchive.cc/ketab_content/563/p-438"
GHAZZI_WATER = "https://books.rafed.net/view/3012/page/403"
COUNCIL_RESPONSE = "https://stj-sy.org/ar/466/#:~:text=وكرد%20على%20ذلك%20أصدر%20المجلس%20المحلي"
FEISSEL_BIB = "https://www.ae-info.org/attach/User/Feissel_Denis/Publications/denis_feissel.pdf#page=3"

ARI_DATE = (
    "تطبع الطبعة الأولى من حلية البشر في ج٣ ص١٢٨٨ سنة ١٢٠٨هـ لمولد محمد بن إبراهيم العاري، "
    "ويُقرأ ١١٠٨هـ في نقل الطباخ. وتذكر ترجمة إسماعيل العاري في ج١ ص٣٢٤ أن إسماعيل بن محمد وُلد سنة ١١٣٤هـ "
    "وأخذ العلم عن أبيه وجده إبراهيم. ويذكر البيطار أن ذيبًا، المولود في ١١٦٤هـ، تفقّه على عمه محمد ثم تولى الإفتاء بعد وفاته. "
    "تجعل هذه القرائن ١١٠٨هـ القراءة الأرجح للميلاد، وتبقى بحاجة إلى شاهد مؤرخ مستقل."
)
ISMAIL_ARI = (
    "يترجم البيطار لإسماعيل بن محمد بن إبراهيم العاري الشافعي، ويذكر ولادته بأريحا في ٢٧ ربيع الآخر ١١٣٤هـ. "
    "قرأ على أبيه محمد وجده إبراهيم، الذي يصفه النص بالمفتي ويلقبه بالبرهان، وأخذ الخط عن جده. "
    "وتذكر الترجمة أنه حضر دروسًا في حلب وأكثر من نسخ الكتب. يعيّن النص ثلاثة أجيال في بيت العاري."
)
MUHAMMAD_ALEPPO = (
    "يقدم البيطار ترجمة لمحمد بن محمد الأريحاوي الحلبي الشافعي، المولود بأريحا سنة ١١٣٩هـ. "
    "ارتحل للدرس في مصر وأذن له شيوخه بالإفتاء والتدريس، وعاد إلى حلب حيث أقام ودرّس. "
    "تضع الترجمة وفاته في صفر ١٢٠٤هـ ودفنه خارج باب قنسرين. وتحتاج صلته ببيت العاري إلى سند مستقل."
)
DIB_CHECKED = (
    "تذكر صورة ترجمة ذيب بن محمد بن ذيب بن قاسم الأريحاوي الشافعي أنه وُلد في ربيع الأول ١١٦٤هـ "
    "وتلقى العلم عن عمه محمد بن إبراهيم العاري، زوج والدته بحسب الترجمة. "
    "وبعد وفاة العاري تولى الإفتاء بأريحا وإمامة جامعها الكبير. وتضع الترجمة وفاته في أريحا بعد ١٢٢٠هـ ببضع سنين. "
    "تحتاج صلته بالمكتبة المسماة شيخ ديب في السالنامات إلى حجة وقف أو قيد تأسيس."
)
MUSA = (
    "يذكر ابن حجر في وفيات ٨٠٣هـ أن شرف الدين موسى الأنصاري، قاضي حلب، توجه إلى أريحا مريضًا فتوفي فيها. "
    "ينقل السخاوي هذا الموضع عن ابن حجر، ويذكر أن موسى دُفن بحلب. ويختلف ترتيب جمعة وأبي بكر في النسب بين النقلين. "
    "تثبت الترجمة ذكر أريحا في خبر الوفاة، وتحتاج مدة إقامته فيها ونطاق عمله المحلي إلى شواهد أخرى."
)
WELL = (
    "يصف ابن العديم بئرًا غربي قرية كفر نجد في جبل السماق، ويذكر خروج مائها إلى سطح الأرض في بعض السنين وزيارته للقرية. "
    "ويتبع سبط ابن العجمي وصف الجهة والماء. ويذكر الغزي مورد ماء بجوار كفر نجد في قائمة معالم قضاء إدلب "
    "من غير تعيين اتجاهه. ويبقى تطابق الموردين وموضع البئر قياسًا إلى القرية الحديثة بحاجة إلى قرينة ميدانية."
)
GHAZZI = (
    "يذكر كامل الغزي مورد ماء بجوار كفر نجد في جبل السماق ضمن وصف معالم قضاء إدلب. "
    "وتسمي الصفحة نفسها ريحا مركز مديرية وتذكر جوامعها ومدارسها وسوقها. "
    "لا تحدد الصفحة تاريخًا لمعاينة موضع الماء أو اتجاهه، وتسجل الرواية الإدارية انتقال مركز القضاء إلى إدلب."
)
CONCORDIA = (
    "يربط جدول ستيفانيا تادييلّو نقش كونكورديا CIL V 8732 باسمي أوريليوس ساموس وفيرمينوس "
    "وبقرية Magarataricha ضمن نطاق أفاميا. وتعيّن لوحة XVIII في دراستها صورة النقش المنقولة عن فورلاتي تامارو "
    "في Iulia Concordia، ص١٥٥، الشكل ١٠٠. يتيح هذا الموضع متابعة قراءة الحجر ومقارنة تحديد القرية بمعر تاريخ وريحا والرويحة."
)
COUNCIL = (
    "يؤرّخ فهرس الذاكرة السورية أمر المجالس المحلية في أريحا في ٢ كانون الأول ٢٠١٧، "
    "وفي التفريغ المنشور للوثيقة تاريخ ٣ كانون الأول بخط اليد إلى جانب ١٥ ربيع الأول ١٤٣٩هـ. "
    "يطلب الأمر تسليم سجلات المجالس وأموالها إلى المجلس المعتمد بموجب القرار ١٧. "
    "ويذكر تقرير سوريون من أجل الحقيقة والعدالة بيانًا من المجلس المحلي في ٦ كانون الأول يرفض قرار الحل. "
    "يحتاج تأريخ النسخة ومصير السجلات إلى مقابلة صورة مقروءة والعثور على محضر التسليم."
)
RESPONSE = (
    "ينقل تقرير سوريون من أجل الحقيقة والعدالة بيان المجلس المحلي لأريحا في ٦ كانون الأول ٢٠١٧، "
    "ويذكر أنه رفض حلّه وطالب بأن يبقى القرار لأهالي المدينة. يضع التقرير البيان بعد الأمر الإداري المطالب بتسليم السجلات. "
    "تحتاج نتيجة الخلاف وما آل إليه تسليم السجلات إلى وثائق تنفيذ."
)

SOURCES = [
    ("S181", "صورة الطبعة الأولى من حلية البشر، تراجم العاري وذيب والأريحاوي",
     "https://turath.io/book/31371", BITAR_SCAN + "#page=1288", "edition", "S175",
     "المجمع العلمي العربي بدمشق. ج١ (١٩٦١) ص٣٢٤–٣٢٥ وص٦١٣، وج٣ (١٩٦٣) ص١٢٧٨–١٢٧٩ وص١٢٨٨–١٢٨٩. أرقام الملف توافق المطبوع.",
     "قوبلت صور الصفحات، ومنها ميلاد محمد العاري كما في المطبوع وميلاد إسماعيل وذيب ورحلة محمد بن محمد إلى مصر.",
     "C171 C176 C177 C178 C179", "G05 G10", "L01 L02 L31", "T133 T136 T137 T138"),
    ("S182", "ابن حجر العسقلاني، وفاة قاضي حلب موسى الأنصاري",
     IBN_HAJAR, IBN_HAJAR, "reference", None,
     "إنباء الغمر بأبناء العمر، وفيات سنة ٨٠٣هـ، ترجمة موسى الأنصاري.",
     "قُرئ خبر توجهه إلى أريحا ووفاته فيها. النسب في هذا النص يرتب أبا بكر قبل جمعة.",
     "C180", "G15", "L01", "T139"),
    ("S183", "السخاوي، ترجمة موسى الأنصاري وذكر أريحا وحلب",
     SAKHAWI, SAKHAWI, "reference", None,
     "الضوء اللامع لأهل القرن التاسع، ج١٠ ص١٩٠، ترجمة موسى شرف الدين الأنصاري.",
     "قُرئ ذكر الدفن بحلب ونقل خبر الوفاة في أريحا عن ابن حجر. يرد جمعة قبل أبي بكر في نسب السخاوي.",
     "C180", "G15", "L01", "T139"),
    ("S184", "ستيفانيا تادييلّو، نقش كونكورديا وشاهد قرية Magarataricha",
     TADIELLO, CONCORDIA_PLATE, "study", None,
     "جامعة كا فوسكاري، ٢٠١٢–٢٠١٣، ص١٢، السطر ٩ من الجدول، وص١٥ و١٥٨، اللوحة XVIII.",
     "قُرئ فهرس النقش وتعليق اللوحة الذي يحيل إلى صورة فورلاتي تامارو. قراءة تفاصيل الحجر تحتاج إلى صورة بمقياس مناسب.",
     "C161 C181", "G15", "L01 L14", "T121"),
    ("S185", "ابن العديم، وصف بئر كفر نجد وزيارة القرية",
     KAFR_NAJD, KAFR_NAJD, "reference", None,
     "بغية الطلب في تاريخ حلب، تحقيق سهيل زكار، ص٤٣٨، بداية الفصل في بئر كفر نجد.",
     "قُرئ ذكر الجهة الغربية وزيارة المؤلف. الوصف التاريخي يحدد اتجاهًا تقريبيًا عن القرية.",
     "C150 C182", "G10 G15", "L33", "T140"),
    ("S186", "كامل الغزي، كفر نجد ومورد مائها في وصف قضاء إدلب",
     GHAZZI_WATER, GHAZZI_WATER, "reference", "S17",
     "نهر الذهب في تاريخ حلب، ج١ ص٤٠٣، فقرتا معالم قضاء إدلب وريحا.",
     "قُرئ ذكر مورد الماء المجاور لكفر نجد، ووصف جوامع ريحا ومدارسها وسوقها وموقعها الإداري.",
     "C182 C183", "G10 G15", "L01 L33", "T141"),
    ("S187", "سوريون من أجل الحقيقة والعدالة، قرار مجالس أريحا وبيان الرد",
     "https://stj-sy.org/ar/466/", COUNCIL_RESPONSE, "reference", None,
     "التقرير الميداني عن إدلب وأريحا، قسم أريحا، فقرة حل المجلس وردّه والصورتان التاليتان.",
     "قُرئ وصف القرار والبيان وبيانات الصورتين. يذكر التقرير ٢ كانون الأول للقرار و٦ كانون الأول للرد.",
     "C175 C184", "G15", "L01", "T135 T142"),
    ("S188", "دُني فيسل، فهرس بحث أسماء المواضع في نقوش كونكورديا",
     FEISSEL_BIB, FEISSEL_BIB, "catalog", None,
     "فهرس مؤلفات الباحث، الملف ص٣. المقال Toponymes orientaux dans les épitaphes grecques de Concordia، Aquileia Nostra 51 (1980)، الأعمدة ٣٢٩–٣٤٤.",
     "يثبت الفهرس عنوان مقال فيسل. يعين أطلس بارينغتون عموده ٣٣٠. نص العمود مطلوب للمقابلة.",
     "C161", "G15", "L01 L14", "T121"),
]


def add_biography_and_documents(data, date):
    for key, title, url, direct, kind, work, locator, scope, claims, gaps, places, events in SOURCES:
        access = "partial" if key == "S188" else "read"
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=locator, type=kind,
            kind="شاهد موثّق", access="نص أو صورة طبعة أو فهرس منشور",
            available=scope, accessCode=access, statusDate=date, checkScope=scope, workKey=work or key,
            sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    correct_existing_findings(data)
    add_biography_records(data)
    add_events_and_articles(data)
    add_comparisons_and_evidence(data)
    apply_gap_reviews(data, Path("biography-and-documents-reviews.json"))
    gaps = {gap["id"]: gap for gap in data["gaps"]}
    gaps["G05"]["claims"] += " C177 C178 C179"
    gaps["G10"]["claims"] += " C182 C183"
    gaps["G15"]["claims"] += " C180 C181 C182 C183 C184"


def correct_existing_findings(data):
    changes = {
        "C161": (next(claim[4] for claim in data["claims"] if claim[0] == "C161") +
                 " تعيّن دراسة تادييلّو موضع صورة الشاهد، ويثبت فهرس فيسل عنوان بحثه الذي يحيل إليه الأطلس.",
                 "S81 S164 S165 S184 S188", "inferred"),
        "C171": (ARI_DATE, "S174 S175 S181", "indirect"),
        "C175": (COUNCIL, "S179 S187", "indirect"),
        "C176": (DIB_CHECKED, "S180 S181", "indirect"),
    }
    for index, claim in enumerate(data["claims"]):
        if claim[0] in changes:
            detail, refs, level = changes[claim[0]]
            data["claims"][index] = (*claim[:4], detail, level, refs)
    events = {event["id"]: event for event in data["timeline"]}
    events["T133"].update(description=ARI_DATE, refs="S174 S175 S181", dateKind="التاريخ التفصيلي قيد التحقيق")
    events["T135"].update(description=COUNCIL, refs="S179 S187", period="٢ كانون الأول ٢٠١٧م في الفهرس، و٣ منه في تفريغ التأشير",
                          dateKind="تاريخ الفهرس وتأشير منقول في متن البطاقة")
    events["T136"].update(description=DIB_CHECKED, refs="S180 S181")
    events["T121"]["refs"] += " S184 S188"
    events["T121"]["claims"] += " C181"
    places = {place["id"]: place for place in data["places"]}
    places["L33"].update(description=WELL, refs="S185 S155 S186 S131", claims="C150 C182 C183",
                         coordState="غربي القرية في رواية ابن العديم وسبط ابن العجمي")
    places["L01"]["claims"] += " C178 C179 C180 C183 C184"
    places["L01"]["refs"] += " S181 S182 S183 S186 S187"
    places["L14"]["refs"] += " S184"


def add_biography_records(data):
    records = {record["id"]: record for record in data["lateRecords"]}
    records["R24"].update(detail=ARI_DATE, refs="S174 S175 S181", state="facsimile",
                          locator="حلية البشر، ط١ ج٣ ص١٢٨٨–١٢٨٩؛ إعلام النبلاء ج٧، الترجمة ١١٤٤",
                          url=BITAR_SCAN + "#page=1288",
                          limit="قوبلت صورة الطبعة الأولى. تبقى سنة الميلاد المرجحة بحاجة إلى شاهد مستقل معاصر.")
    records["R25"].update(detail=DIB_CHECKED, refs="S180 S181", state="facsimile",
                          locator="حلية البشر، ط١ ج١ ص٦١٣", url=BITAR_SCAN + "#page=613",
                          limit="قوبلت صورة الطبعة الأولى. تحتاج تولية ذيب وتاريخ تأسيس المكتبة إلى أصول وثائقية.")
    for person in data["latePeople"]:
        if person["record"] in ("R24", "R25"):
            record = records[person["record"]]
            person.update(locator=record["locator"], refs=record["refs"], state=record["state"])
        if person["id"] == "P33":
            person["note"] = "قراءة ١١٠٨هـ من الطباخ تتسق مع مولد الابن إسماعيل في ١١٣٤هـ. صورة البيطار تطبع ١٢٠٨هـ."
        if person["id"] == "P34":
            person["name"] = "إبراهيم العاري البرهان"
            person["note"] = "تلقبه ترجمة الحفيد إسماعيل بالبرهان وتصفه بالمفتي. قُرئت الترجمة في صورة الجزء الأول ص٣٢٤."
    for key, person_id, period, title, name, role, detail, page, limit in [
        ("R26", "P36", "٢٧ ربيع الآخر ١١٣٤هـ، الميلاد في الترجمة", "ترجمة إسماعيل العاري ونسخه الكتب",
         "إسماعيل بن محمد بن إبراهيم العاري", "فقيه وكاتب وناسخ", ISMAIL_ARI, "٣٢٤–٣٢٥",
         "يذكر البيطار تعلّمه ونسخه الكتب. تعيين الكتب الباقية بخطّه بحاجة إلى فهرس مخطوط أو صورة توقيعه."),
        ("R27", "P37", "١١٣٩–١٢٠٤هـ بحسب الترجمة", "ترجمة محمد بن محمد الأريحاوي الحلبي",
         "محمد بن محمد الأريحاوي الحلبي", "أجيز بالإفتاء والتدريس في مصر بحسب الترجمة", MUHAMMAD_ALEPPO, "١٢٧٨–١٢٧٩",
         "الإذن بالإفتاء غير التعيين في منصب محلي. الصلة ببيت العاري غير مثبتة في الترجمة."),
    ]:
        first_page = int(page.split("–")[0])
        locator = "حلية البشر، ط١ ص" + page
        data["lateRecords"].append(dict(id=key, kind="biography", period=period, title=title, locator=locator,
                                        refs="S181", state="facsimile", detail=detail, limit=limit,
                                        url=BITAR_SCAN + f"#page={first_page}"))
        data["latePeople"].append(dict(id=person_id, name=name, latin="", record=key, period=period, role=role,
                                       scope="يذكر البيطار مولده في أريحا.", note=limit, refs="S181",
                                       locator=locator, state="facsimile", kind="biography"))
    data["relationships"].append(dict(
        id="K07", era="late", places=["L01"], level="indirect", title="إبراهيم ومحمد وإسماعيل العاري",
        kind="أبوة وجدّ في ترجمة", description=ISMAIL_ARI,
        caveat="تتوافق أسماء الأجيال الثلاثة بين التراجم. صلتها بآل المفتي المذكورين عند الغزي تحتاج إلى وثيقة مستقلة.",
        refs="S181 S174", links=[("late-ottoman.html#P34", "إبراهيم"), ("late-ottoman.html#P33", "محمد"),
                                ("late-ottoman.html#P36", "إسماعيل"), ("witnesses.html#W26", "مقابلة سنة الميلاد")],
    ))


def add_events_and_articles(data):
    for key, title, period, era, years, refs, claim, level, detail, places, gaps, topic, dating, before in [
        ("T137", "ولادة إسماعيل العاري ورواية تعلّمه ونسخه الكتب", "٢٧ ربيع الآخر ١١٣٤هـ", "late", (1722, 1722),
         "S181", "C178", "indirect", ISMAIL_ARI, "L01", "G05", "التراجم وخطوط المخطوطات", "الميلاد في الترجمة", "T32"),
        ("T138", "محمد بن محمد الأريحاوي بين أريحا ومصر وحلب", "١١٣٩–١٢٠٤هـ", "late", None,
         "S181", "C179", "indirect", MUHAMMAD_ALEPPO, "L01", "G05", "التعليم والإجازات", "تاريخان في الترجمة", "T26"),
        ("T139", "ذكر أريحا في خبر وفاة موسى الأنصاري قاضي حلب", "٨٠٣هـ / ١٤٠٠–١٤٠١م", "medieval", (1400, 1401),
         "S182 S183", "C180", "verified", MUSA, "L01", "G15", "التراجم والقضاء", "سنة الوفاة في الحوليات", "T83"),
        ("T140", "وصف بئر كفر نجد في بغية الطلب", "القرن السابع الهجري، زمن ابن العديم", "medieval", (1201, 1262),
         "S185 S155 S186", "C182", "verified", WELL, "L33", "G10 G15", "جغرافيا المياه", "زمن المؤلف", "T99"),
        ("T141", "كفر نجد وريحا في وصف كامل الغزي لقضاء إدلب", "مطلع القرن العشرين، تاريخ النشر", "modern", (1922, 1926),
         "S186", "C183", "verified", GHAZZI, "L33 L01", "G10 G15", "المياه والإدارة", "تاريخ نشر الكتاب", ""),
        ("T142", "رد المجلس المحلي لأريحا على قرار الحل", "٦ كانون الأول ٢٠١٧م وفق التقرير", "modern", (2017, 2017),
         "S187 S179", "C184", "indirect", RESPONSE, "L01", "G15", "الإدارة المحلية", "تاريخ البيان بحسب التقرير", ""),
    ]:
        event = dict(id=key, era=era, period=period, gregorianRange=years, title=title, description=detail,
                     refs=refs, claims=claim, places=places, gaps=gaps, topic=topic, dateKind=dating, level=level, archive="")
        index = next((index for index, item in enumerate(data["timeline"]) if item["id"] == before), len(data["timeline"]))
        data["timeline"].insert(index, event)
        data["claims"].append((claim, topic, period, title, detail, level, refs))
    sort_timeline(data)
    data["claims"].extend([
        ("C177", "تحقيق التراجم", "سنة مولد محمد العاري", "مقابلة سنة ميلاد محمد العاري في المطبوع والتراجم",
         ARI_DATE, "inferred", "S181 S174"),
        ("C181", "النقوش وأسماء المواضع", "أواخر العصور القديمة، تصنيف الدراسة",
         "موضع صورة نقش Magarataricha وهويات المنسوبين إليه", CONCORDIA, "verified", "S184"),
    ])
    data["claims"].sort(key=lambda claim: claim[0])
    articles = {article["id"]: article for article in data["articles"]}
    for key, paragraphs, href, label in [
        ("ancient", [(CONCORDIA, "S184")], "evidence.html#D23", "موضع صورة نقش كونكورديا"),
        ("medieval", [(WELL, "S185 S155"), (MUSA, "S182 S183")], "timeline.html#T139", "خبر قاضي حلب في أريحا"),
        ("ottoman", [(ISMAIL_ARI, "S181"), (MUHAMMAD_ALEPPO, "S181")], "witnesses.html#W26", "مقابلة سنة مولد العاري"),
        ("modern", [(GHAZZI, "S186")], "witnesses.html#W27", "كفر نجد ومورد الماء"),
        ("contemporary", [(RESPONSE, "S187")], "witnesses.html#W28", "مقابلة قرار المجالس والرد"),
    ]:
        article = articles[key]
        replacements = {"S174 S175": (ARI_DATE, "S174 S175 S181")} if key == "ottoman" else {}
        if key == "contemporary":
            replacements["S179"] = (COUNCIL, "S179 S187")
        article["text"] = [replacements.get(refs, (paragraph, refs)) for paragraph, refs in article["text"]]
        article["text"].extend(paragraphs)
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + [ref for _, refs in paragraphs for ref in refs.split()]))
        article["related"].append((href, label))


def add_comparisons_and_evidence(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    comparisons["W23"]["links"].append(("evidence.html#D23", "موضع صورة النقش"))
    comparisons["W23"]["sides"].append(("S184", "ص١٢ وص١٥ واللوحة XVIII، ص١٥٨", "دراسة تتضمن صورة للشاهد",
                                      "يعين الجدول اسمي صاحبي الشاهد، وتعزو اللوحة الصورة إلى فورلاتي تامارو.",
                                      "تعيين القرية يحتاج مقابلة عمود فيسل والتثبت من قراءة الحجر."))
    comparisons["W25"]["links"].append(("relationships.html#K07", "الأجيال الثلاثة في بيت العاري"))
    comparisons["W25"]["sides"][2] = (
        "S181", "حلية البشر، ط١ ج١ ص٦١٣", "صورة ترجمة ذيب",
        "يذكر تلمذة ذيب على عمه محمد العاري ثم توليه الإفتاء وإمامة الجامع الكبير.",
        "تاريخ التولية غير محدد في الترجمة.",
    )
    data["comparisons"].extend([
        dict(id="W26", title="سنة مولد محمد العاري في صورة الكتاب ونقل الطباخ", question="ما القراءة التي تتسق مع بقية التراجم؟",
             finding=ARI_DATE, direct={"S181": BITAR_SCAN + "#page=1288"},
             links=[("late-ottoman.html#R24", "ترجمة محمد"), ("late-ottoman.html#R26", "ترجمة إسماعيل"),
                    ("relationships.html#K07", "الأجيال الثلاثة")],
             sides=[("S181", "ج٣ ص١٢٨٨، وج١ ص٣٢٤ وص٦١٣", "صور مطبوعة من ثلاث تراجم",
                     "تطبع صورة ترجمة محمد ١٢٠٨هـ، وتطبع ترجمتا الابن إسماعيل والتلميذ ذيب ١١٣٤هـ و١١٦٤هـ لميلاديهما.",
                     "السنة المطبوعة لمولد محمد لا تتسق مع ترتيب الأجيال داخل الكتاب."),
                    ("S174", "إعلام النبلاء، الترجمة ١١٤٤", "نقل الطباخ عن البيطار",
                     "ينقل مولد محمد العاري سنة ١١٠٨هـ، وهي القراءة الموافقة للأجيال في التراجم.",
                     "الترجيح مبني على المقابلة، وتثبيت تاريخ الميلاد يتطلب شاهدًا مستقلًا.")]),
        dict(id="W27", title="بئر كفر نجد بين ابن العديم وسبط ابن العجمي والغزي", question="ما أقرب وصف يمكن الانطلاق منه لتعيين البئر؟",
             finding=WELL, links=[("map.html#L33", "بطاقة كفر نجد"), ("research.html#G10", "فجوة مواقع المياه")],
             sides=[("S185", "بغية الطلب، ص٤٣٨", "وصف وزيارة من المؤلف",
                     "يضع البئر غربي القرية ويصف سيلان الماء في بعض السنين.", "وصف نسبي، من دون مسافة أو خريطة."),
                    ("S155", "كنوز الذهب، ج١ ص٩١", "جغرافيا متأخرة",
                     "يكرر تحديد الجهة الغربية للبئر.", "تقارب النصين يقتضي فحص اعتماد النص المتأخر على ابن العديم."),
                    ("S186", "نهر الذهب، ج١ ص٤٠٣", "وصف قضاء إدلب",
                     "يذكر مورد ماء قرب كفر نجد.", "الموضع النسبي للمورد وتطابقه مع البئر غير معيّنين.")]),
        dict(id="W28", title="قرار المجالس في أريحا وردّ المجلس المحلي سنة ٢٠١٧",
             question="ماذا قالت الوثيقتان، وأين يتوقف أثرهما المثبت؟", finding=COUNCIL,
             links=[("timeline.html#T135", "القرار الإداري"), ("timeline.html#T142", "بيان الرد"),
                    ("research.html#G15", "مسار تعيين سجلات المجلس")],
             sides=[("S179", "الأمر ١٠٨/ق، ١١١/ص، البندان ١ و٢", "وثيقة إدارية مفهرسة",
                     "يطلب الأمر تسلّم المجلس المعتمد سجلات المجالس الأخرى وأموالها.",
                     "يختلف تاريخ الفهرس عن التاريخ الميلادي بخط اليد كما في التفريغ."),
                    ("S187", "فقرة أريحا، خبر ٦ كانون الأول ٢٠١٧", "نقل بيان المجلس",
                     "يذكر رفض المجلس المحلي قرار الحل.", "التقرير يورد الرد، وتسليم السجلات يحتاج إلى وثيقة تنفيذ.")]),
    ])
    data["evidenceCategories"]["inscription-photo"] = "صورة نقش في منشور"
    data["evidenceCategories"]["printed-book"] = "صورة طبعة"
    data["evidence"].extend([
        dict(id="D23", category="inscription-photo", period="أواخر العصور القديمة بحسب الدراسة",
             title="موضع صورة نقش ساموس وفيرمينوس في لوحة كونكورديا", detail=CONCORDIA, refs="S184",
             locator="CIL V 8732، تادييلّو ص١٥٨، اللوحة XVIII؛ عن Iulia Concordia، ١٩٧٨، ص١٥٥ الشكل ١٠٠",
             url=CONCORDIA_PLATE, state="linked-scan",
             limit="قُرئ تعليق الصورة وفهرس النقش. تحتاج حروف الحجر وتعيين القرية إلى مقابلة مستقلة.",
             rights="رابط للمستودع الجامعي. تحتفظ الدراسة والصورة بحقوقهما لدى أصحابها."),
        dict(id="D24", category="printed-book", period="طبعة المجمع العلمي بدمشق، ١٩٦١–١٩٦٣",
             title="صور تراجم بيت العاري وذيب في طبعة حلية البشر", detail=ARI_DATE, refs="S181 S174",
             locator="ط١ ج٣ ص١٢٨٨–١٢٨٩، وج١ ص٣٢٤–٣٢٥ وص٦١٣",
             url=BITAR_SCAN + "#page=1288", state="linked-scan",
             limit="الصورة المقابلة تثبت ما طُبع. سنة الميلاد ١١٠٨هـ قراءة مرجحة بالمقارنة.",
             rights="رابط إلى صورة الطبعة في مكتبة تراث."),
    ])
