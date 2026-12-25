"""Preliminary register readings, historical place names, and local institutions."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline

MAGARATARICHA = "https://www.persee.fr/doc/syria_0039-7946_1928_num_9_3_3305"
DUSSAUD_APAMEA = "https://www.ancientportsantiques.com/wp-content/uploads/Documents/PLACES/Levant/Levant-Dussaud1927.pdf#page=295"
BARRINGTON = "https://assets.press.princeton.edu/B_ATLAS/BATL068_.pdf#page=5"
RUWEIHA_HOUSES = "https://www.avasa.it/pubblicazioni/Valentini%20%26%20Guarducci%202019%20SANEM%203%20O%20.pdf#page=35"
BARA_YAQUT = "https://ar.wikisource.org/wiki/معجم_البلدان/الجزء_الثاني"
BARA_JUNDI = "https://ablibrary.net/book_content/b/9820/129"
MARKET_REPORT = "https://www.enabbaladi.net/546030/"
MARKET_CATALOG = "https://syrianmemory.org/archive/multimedia/6b0bfec05e52c7223bd9f17b"
APPOINTMENTS = "https://gov.nawafith.net/ar/decrees/2025-39-30-n"

REGISTER_NAMES = (
    "في صورة ص٥٣٧، الموضع التاسع من السطر الثالث في تتمة المحلة الثانية، تظهر قراءة أولية لاسم عبد الرحيم. "
    "وفي ص٥٣٥ يظهر رسم أبي بكر في موضعين متجاورين من السطر الثالث في محلة عليم، وتُقرأ داود أوليًا في حقل الأب "
    "في الموضع الرابع. تثبّت البطاقات مواضع المراجعة. مقابلة الأب والصفة وتعيين الصلة بمن يحمل اسمًا مماثلًا تحتاج قراءة مستقلة."
)
OLD_NAME = (
    "ينقل البحث عن شاهد جنائزي من كونكورديا في إيطاليا اسم قرية Magarataricha ضمن نطاق أفاميا. "
    "اقترح رينيه دوسو سنة ١٩٢٧ احتمال تعيينها في ريحا أو الرويحة. ويطابق دليل أطلس بارينغتون الاسم بمعر تاريخ "
    "في المربع C2 من لوحة سورية، بإحالة إلى دُني فيسل. تعيين القرية القديمة مسألة جغرافية مستقلة عن قراءة الاسم في النقش."
)
MAP_HISTORY = (
    "نشر بيكيه بيلورس ورينيه موتِرد سنة ١٩٢٨ مقالًا عن اسم Magarataricha، وافتتحاه بمناقشة نص دوسو. "
    "ويحمل الشكل الأول عنوان ريحا وجبل الزاوية. يثبت الشاهد حضور الاسمين في عمل جغرافي منشور في مطلع القرن العشرين."
)
HOUSES = (
    "يصف مأمون عبد الكريم وعفاف ليلا حالة حفظ ٢٣ بيتًا في الرويحة اعتمادًا على مسح ٢٠٠٩–٢٠١٠ ومخطط البعثة. "
    "يبيّنان تجمعًا في الجنوب والجنوب الغربي بجوار الكنيسة الجنوبية، وآخر إلى الشمال والشمال الشرقي مع كنيسة بيسوس. "
    "ويعرضان أمثلة لغرف تنتظم على محور واحد أو محورين أو ثلاثة جوانب، مع أفنية داخلية."
)
BARA = (
    "يذكر ياقوت الحموي البارة بوصفها بلدةً وكورة من نواحي حلب، ويشير إلى حصنها وبساتينها وتسمية زاوية البارة. "
    "وينقل محمد سليم الجندي الوصف في باب البارة من تاريخ معرة النعمان. يمكن مقابلة الوصف بالمخطط الأثري "
    "لدراسة علاقة الحصن بالبلدة، مع الحاجة إلى شواهد تحدد نطاق الكورة."
)
MARKET = (
    "في ٨ شباط ٢٠٢٢، نقلت عنب بلدي عن مديرية أوقاف أريحا بدء استثمار عقار وقفي في وسط المدينة وتحويله إلى سوق. "
    "وذكر الخبر أن تجهيز الطابق الأرضي يشمل ١٥ محلًا وصالة، وأن التأجير مخطط له عبر مزاد علني. "
    "وتحفظ الذاكرة السورية وصفًا لخبر المشروع. يحتاج اكتمال التنفيذ وتاريخ افتتاح السوق إلى توثيق لاحق."
)
COUNCILS = (
    "في عرض القرار ٣٠/ن لعام ٢٠٢٥ تظهر تحت بند أريحا أربعة تكليفات لرئاسة مجالس البارة وسرجة وكورين والكنيسة. "
    "يورد الفهرس ١٩ تشرين الأول تاريخًا للتوقيع، و٢٩ تشرين الأول للنشر في العدد ٣٩ من الجريدة الرسمية. "
    "تخص القائمة الوحدات الواردة في القرار، وتبقى خريطة حدود كل وحدة بحاجة إلى وثيقة مستقلة."
)

SOURCES = [
    ("S164", "بيكيه بيلورس ورينيه موتِرد، Magarataricha وريحا وجبل الزاوية", MAGARATARICHA, MAGARATARICHA, "study",
     "Syria، ج٩ ع٣، ١٩٢٨، ص٢٠٧–٢١٥. ص٢٠٧، الشكل ١ والحاشية ١. DOI 10.3406/syria.1928.3305.",
     "قُرئ عنوان الشكل ونقل فرضية دوسو ورقم النقش CIL V 8732 من ص٢٠٧.", "C161 C162", "G15", "L01 L14", "T122"),
    ("S165", "براون وغاتييه، مدخل Magarataricha في دليل أطلس بارينغتون", BARRINGTON, BARRINGTON, "study",
     "دليل لوحة ٦٨، سورية، ص١٠٤٦ (الملف ص٥). المربع C2، الإحالة إلى Feissel 1980، العمود ٣٣٠.",
     "يضع المدخل Magarataricha عند Ma’ar Tarikh. قُرئ المدخل ودليل مراجع اللوحة.", "C161", "G15", "L01 L14", "T121"),
    ("S166", "مأمون عبد الكريم وعفاف ليلا، عمارة البيوت في الرويحة", RUWEIHA_HOUSES, RUWEIHA_HOUSES, "study",
     "Studies in Honor of Giorgio Buccellati and Marilyn Kelly-Buccellati، SANEM 3، روما، ٢٠١٩، ص١–١٤. وصف البيوت وأنماطها ص٢، الملف ص٣٥.",
     "قُرئ عدد البيوت الموصوفة وتوزيع المجموعتين وأنماط ترتيب الغرف من ص٢.", "C163", "G15", "L14", "T123"),
    ("S167", "ياقوت الحموي، مادة البارة من معجم البلدان", BARA_YAQUT, BARA_YAQUT + "#:~:text=البارة%3A%20بليدة%20وكورة", "reference",
     "معجم البلدان، باب الباء والألف وما يليهما، مدخل البارة. يذكر الجندي إحالة ج١ ص٤٦٥ في تاريخ معرة النعمان، ج٢ ص١٢٧.",
     "قوبل وصف البارة الحلبية في النص الرقمي بنقل الجندي. يرد مدخل سياقي لبارة أندلسية في المادة نفسها.",
     "C164", "G10 G15", "L09", "T124"),
    ("S168", "عنب بلدي، مشروع تأهيل عقار وقفي لسوق في أريحا", MARKET_REPORT, MARKET_REPORT, "reference",
     "خبر ٨ شباط ٢٠٢٢، فقرتا تجهيز الطابق الأرضي وتأجير المحال. ينقل الخبر تصريح مدير أوقاف أريحا.",
     "قرئ وصف المشروع وعدد المحال المزمع تأجيرها. يدل الخبر على بدء الاستثمار والتجهيز.", "C165", "G15", "L01", "T125"),
    ("S169", "الذاكرة السورية، فهرسة خبر مشروع سوق الأوقاف بأريحا", MARKET_CATALOG, MARKET_CATALOG, "catalog",
     "بطاقة أرشيفية لخبر مديرية أوقاف أريحا عن استثمار عقار في وسط المدينة.",
     "قُرئ الوصف النصي في البطاقة. يورد ١٥ محلًا وصالة، وتحتاج مراحل التنفيذ إلى متابعة.", "C165", "G15", "L01", "T125"),
    ("S170", "نوافذ، فهرسة قرار تكليف مجالس في محافظة إدلب", APPOINTMENTS, APPOINTMENTS, "reference",
     "قرار ٣٠/ن في ١٩ تشرين الأول ٢٠٢٥. فهرسة الجريدة الرسمية، العدد ٣٩ المنشور في ٢٩ تشرين الأول، بند أريحا.",
     "قُرئ عرض القرار وأسماء أربع وحدات ترد تحت بند أريحا. صورة العدد الرسمي بحاجة إلى مقابلة.",
     "C166", "G15", "L01 L09", "T126"),
    ("S171", "محمد سليم الجندي، مدخل البارة في تاريخ معرة النعمان", BARA_JUNDI, BARA_JUNDI, "reference",
     "تاريخ معرة النعمان، ج٢ ص١٢٧، تحقيق عمر رضا كحالة، منشورات وزارة الثقافة، دمشق.",
     "ينقل وصف ياقوت ويحدد إحالة ج١ ص٤٦٥ في معجم البلدان. شاهد على تداول الوصف في تاريخ المعرة.",
     "C164", "G10 G15", "L09", "T124"),
]

CLAIMS = [
    ("C160", "الأسماء والدفاتر", "٩٤٣هـ / ١٥٣٦م", "قراءات أولية لعبد الرحيم وأبي بكر من مواضع معيّنة", REGISTER_NAMES, "pending", "S03 S01"),
    ("C161", "أسماء المواضع", "أواخر العصور القديمة، بحسب تصنيف الأطلس", "تعيين Magarataricha بين اقتراح دوسو ومدخل الأطلس", OLD_NAME, "inferred", "S81 S164 S165"),
    ("C162", "تاريخ البحث الجغرافي", "١٩٢٨م، سنة النشر", "ريحا وجبل الزاوية في دراسة Magarataricha", MAP_HISTORY, "verified", "S164"),
    ("C163", "الآثار والعمارة", "العصر البيزنطي بحسب الدراسة", "مسح ٢٣ بيتًا وتوزعها في الرويحة", HOUSES, "verified", "S166 S59"),
    ("C164", "الجغرافيا التاريخية", "القرن السابع الهجري، زمن ياقوت", "حصن البارة وبساتينها واسم زاوية البارة عند ياقوت", BARA, "verified", "S167 S171 S161"),
    ("C165", "الأوقاف والأسواق", "٨ شباط ٢٠٢٢م", "بدء مشروع سوق في عقار وقفي في أريحا", MARKET, "indirect", "S168 S169"),
    ("C166", "الإدارة المحلية", "١٩ و٢٩ تشرين الأول ٢٠٢٥م", "مجالس أربع وحدات تحت بند أريحا في قرار تكليف", COUNCILS, "indirect", "S170"),
]


def add_name_and_landscape_research(data, date):
    for key, title, url, direct, source_type, detail, scope, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=detail, type=source_type,
            kind="شاهد موثّق", access="المصدر لدى الجهة المرتبطة", available=scope,
            accessCode="read", statusDate=date, checkScope=scope, workKey=key, sharedAccess=None,
            relatedClaims=claims.split(), relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend(CLAIMS)
    sources = {item["id"]: item for item in data["sources"]}
    sources["S03"]["checkScope"] = (
        "قوبلت عناوين المحلتين والوقف والزيت في ص٥٣٥–٥٣٧ وصفحات ناحية جبل بني عليم. "
        "عُيّنت مناطق أسطر الأسماء وسجلت ١٣ قراءة أولية. التحقيق الاسمي يتطلب قراءتين مستقلتين."
    )
    for key, claim in [("S01", "C160"), ("S03", "C160"), ("S81", "C161"), ("S59", "C163"), ("S161", "C164")]:
        sources[key]["relatedClaims"].append(claim)
    update_atlas(data)
    update_witnesses(data)
    update_history(data)
    gaps = {item["id"]: item for item in data["gaps"]}
    for key, claim, known in [
        ("G01", "C160", "توجد قراءة أولية لاسم عبد الرحيم في تتمة المحلة الثانية في تحرير ١٥٣٦. المقابلة مع صاحب اسم ١٥٢٦ تحتاج إلى اسم الأب والصفة وصورة القيد الأقدم."),
        ("G02", "C160", "أضيفت أربع قراءات أولية محددة بالسطر والموضع، وصُحّح موضع إبراهيم في السطر الأول ص٥٣٥."),
        ("G10", "C164", "وصف ياقوت البارة وحصنها وبساتينها وسمّاها زاوية البارة."),
        ("G15", "C161 C162 C163 C164 C165 C166", "قوبلت فرضية اسم Magarataricha بمدخل الأطلس، وأضيفت شواهد عن بيوت الرويحة والبارة وسوق أريحا والوحدات الإدارية القريبة."),
    ]:
        gaps[key]["known"] += " " + known
        gaps[key]["claims"] += " " + claim
    apply_gap_reviews(data, Path("name-and-landscape-reviews.json"))


def update_atlas(data):
    places = {item["id"]: item for item in data["places"]}
    for key, detail, refs, claims in [
        ("L01", "أعلنت مديرية أوقاف أريحا بدء تجهيز سوق في عقار وقفي وسط المدينة عام ٢٠٢٢.", "S164 S165 S168 S169 S170", "C161 C162 C165 C166"),
        ("L09", "يصف ياقوت البارة بأنها بلدة وكورة ذات حصن وبساتين. وفي قرار ٢٠٢٥ يظهر مجلس بلدة البارة تحت بند أريحا.",
         "S167 S171 S170", "C164 C166"),
        ("L14", "يفصّل المسح المعماري لعامَي ٢٠٠٩–٢٠١٠ حالة ٢٣ بيتًا وتوزع المجموعات السكنية.", "S166 S164 S165", "C161 C163"),
    ]:
        place = places[key]
        place["description"] += " " + detail
        place["refs"] += " " + refs
        place["claims"] += " " + claims
    data["evidence"].append(dict(
        id="D22", category="survey-map", period="مسح ٢٠٠٩–٢٠١٠، نشر ٢٠١٩", title="بيوت الرويحة في مسح العمارة السكنية",
        detail=HOUSES, refs="S166 S59", locator="ص٢ المطبوعة (الملف ص٣٥)، وصف المجموعتين وإحالات الأشكال ٤ و٥",
        url=RUWEIHA_HOUSES, state="linked-scan", limit="يعرض البحث عينة موصوفة وحالة المباني وقت المسح، مع رسوم وصور للأمثلة.",
        rights="رابط إلى المقال المصوّر لدى الجهة الناشرة للنسخة الرقمية.",
    ))


def update_witnesses(data):
    case = next(item for item in data["comparisons"] if item["id"] == "W01")
    case["finding"] += (
        " وفي تحرير ١٥٣٦ تظهر قراءة أولية لاسم عبد الرحيم في المحلة الثانية. يحتاج ربط القيد بقيد ١٥٢٦ إلى "
        "مقابلة اسم الأب والصفة والسياق في الأصلين."
    )
    case["links"].append(("td397.html#AR10", "موضع القراءة الأولية في ١٥٣٦"))
    case["direct"] = {"S03": "https://www.devletarsivleri.gov.tr/cdn?fileId=136#page=150"}
    case["sides"].append(("S03", "ص٥٣٧، السطر ٣، الموضع ٩ من اليمين", "صورة تحرير ١٥٣٦",
                          "القراءة الأولية هي عبد الرحيم في تتمة المحلة الثانية.",
                          "ما زال رسم الأب والصفة بحاجة إلى القراءة المستقلة."))
    data["comparisons"].append(dict(
        id="W23", title="Magarataricha بين اقتراح ريحا ومدخل معر تاريخ",
        question="أين ورد اسم القرية، وكيف تغير تعيينها في المراجع؟", finding=OLD_NAME,
        direct={"S81": DUSSAUD_APAMEA},
        links=[("claims.html#C161", "بطاقة التعيين التاريخي"), ("map.html#L14", "موقع الرويحة"),
               ("timeline.html#T122", "دراسة ١٩٢٨")],
        sides=[("S81", "ص٢٠٤–٢٠٥، الحاشية ٢٤٦ وما يليها؛ الملف ص٢٩٥", "اقتراح جغرافي سنة ١٩٢٧",
                "يحلل دوسو اسم القرية في شاهد كونكورديا ويقترح ريحا أو الرويحة.", "يعرض النص احتمالين مبنيين على التقارب في الرسم."),
               ("S164", "ص٢٠٧، الحاشية ١ والشكل ١", "عرض للنقش ودراسة لجبل الزاوية",
                "يسند المقال قراءة اسم القرية إلى CIL V 8732 ويعرض خلفية المقارنة مع ريحا.", "اسم القرية في شاهد جنائزي محفوظ بإيطاليا."),
               ("S165", "اللوحة ٦٨، المربع C2، ص١٠٤٦", "دليل أطلس تاريخي",
                "يعيّن المدخل معر تاريخ ويذكر اعتمادَه على فيسل.", "تظل مطابقة الاسم نتيجة بحث جغرافي قابلة للمراجعة.")],
    ))


def update_history(data):
    timeline = data["timeline"]
    events = {item["id"]: item for item in timeline}
    for key, before in [("T118", "T02"), ("T112", "T02"), ("T119", "T03")]:
        timeline.remove(events[key])
        timeline.insert(timeline.index(events[before]), events[key])
    for key, era, before, period, years, title, detail, refs, claim, places, gaps, topic, date_kind, level in [
        ("T121", "ancient", "T02", "أواخر العصور القديمة وفق الأطلس", None,
         "اسم قرية Magarataricha في شاهد كونكورديا", OLD_NAME, "S81 S164 S165", "C161", "L01 L14",
         "G15", "النقوش وأسماء المواضع", "الفترة في دليل الأطلس", "inferred"),
        ("T122", "modern", None, "١٩٢٨م، سنة النشر", (1928, 1928), "ريحا وجبل الزاوية في دراسة جغرافية منشورة", MAP_HISTORY,
         "S164", "C162", "L01 L14", "G15", "البحث الجغرافي", "سنة نشر الدراسة", "verified"),
        ("T123", "ancient", "T02", "العصر البيزنطي وفق البحث", None, "البيوت السكنية القديمة في الرويحة", HOUSES,
         "S166 S59", "C163", "L14", "G15", "الآثار السكنية", "عصر الأبنية بحسب البحث", "verified"),
        ("T124", "medieval", "T99", "أوائل القرن السابع الهجري، زمن المؤلف", (1201, 1229), "زاوية البارة في معجم البلدان", BARA,
         "S167 S171 S161", "C164", "L09", "G10 G15", "الجغرافيا والعمران", "زمن مؤلف الشاهد", "verified"),
        ("T125", "modern", None, "٨ شباط ٢٠٢٢م", (2022, 2022), "بدء تجهيز سوق في عقار وقفي في أريحا", MARKET,
         "S168 S169", "C165", "L01", "G15", "الوقف والسوق", "تاريخ الخبر والتصريح", "indirect"),
        ("T126", "modern", None, "١٩ و٢٩ تشرين الأول ٢٠٢٥م", (2025, 2025), "تكليفات مجالس في منطقة أريحا", COUNCILS,
         "S170", "C166", "L01 L09", "G15", "الإدارة المحلية", "تاريخا التوقيع والنشر وفق الفهرس", "indirect"),
    ]:
        index = timeline.index(events[before]) if before else len(timeline)
        timeline.insert(index, dict(id=key, era=era, period=period, gregorianRange=years, title=title, description=detail,
                                    refs=refs, claims=claim, places=places, gaps=gaps, topic=topic,
                                    dateKind=date_kind, level=level, archive=""))
    sort_timeline(data)

    articles = {item["id"]: item for item in data["articles"]}
    for key, paragraphs, href, label in [
        ("ancient", [(HOUSES, "S166"), (OLD_NAME, "S81 S164 S165")], "evidence.html#D22", "مسح بيوت الرويحة"),
        ("medieval", [(BARA, "S167 S171 S161")], "map.html#L09", "زاوية البارة"),
        ("ottoman", [(REGISTER_NAMES, "S03 S01")], "td397.html#AR10", "موضع عبد الرحيم في صورة الدفتر"),
        ("modern", [(MAP_HISTORY, "S164")], "timeline.html#T122", "ريحا وجبل الزاوية سنة ١٩٢٨"),
        ("contemporary", [(MARKET, "S168 S169"), (COUNCILS, "S170")], "timeline.html#T126", "مجالس البلدات في قرار ٢٠٢٥"),
    ]:
        article = articles[key]
        article["text"].extend(paragraphs)
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + [ref for _, refs in paragraphs for ref in refs.split()]))
        article["related"].append((href, label))
