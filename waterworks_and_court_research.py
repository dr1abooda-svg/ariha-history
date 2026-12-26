"""Dated waterworks, archival provenance, and road works in the Ariha area."""

from pathlib import Path
from urllib.parse import quote

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline

BUTLER = "https://archive.org/download/in.ernet.dli.2015.529277/2015.529277.architecture-and_text.pdf"
SIBT = "https://thahabi.org/book/1054/read/588"
FOUNTAINS = "https://almsbah.0wn0.com/t2176-" + quote("مدينة-أريحا-السورية")
KABACIK = "https://makale.isam.org.tr/items/8ac128a2-9ff4-4680-8b43-ea4e10421e75"
KABACIK_PDF = "https://makale.isam.org.tr/bitstreams/6f4fa2ac-d7ad-456e-853c-5f65788ee7e1/download"
DAGTEKIN = "https://tezara.org/theses/313395"
ENAB = "https://www.enabbaladi.net/191800/"
BATH_PRINT = "https://cdn.syrianprints.org/uploads/issue/pdf/8457/enab_baladi-issue_304_2017-12-17.pdf#page=6"
SANA = "https://sana.sy/governorates/edlib/2500487/"
JAMAHIR = "https://jamahir.alwehda.gov.sy/?p=158833"

SERGILLA_BATH = (
    "أفاد هوارد كروسبي بتلر بالعثور على كتابة يونانية في فسيفساء القاعة الكبرى لحمّام سرجيلا. "
    "قرأ منها أن يوليانوس وزوجته دومنا أنشآ الحمّام لأهل البلدة سنة ٤٧٣م. "
    "نشر مخطط المبنى في الشكل ٧٠، وصورةً للفسيفساء ورسمًا يبيّن موضع الكتابة في وسطها. "
    "توثّق الصفحات حمّام سرجيلا في المحيط التاريخي لأريحا."
)
MASTUMA = (
    "يصف ابن العديم منشأة ماء قائمة على قناطر في قرية إصطمك في فصل جبل السماق. وورد وصف قريب جدًا في «كنوز الذهب» "
    "لسبط ابن العجمي، بصيغة «اصطمك» في النسخة الرقمية. تشابه العبارتين قرينة على تداول الوصف، ويظل أصل "
    "النقل بحاجة إلى تحقيق. يربط محقق «بغية الطلب» الاسم بالمسطومة الحالية. ويبقى موضع المنشأة داخل القرية مفتوحًا."
)
GHADIRI = (
    "يضع وصف محلي منشور سنة ٢٠١٠ قسطل آل الغادري في زقاق الغادري. يورد في نقله لكتابة الواجهة اسم إسماعيل "
    "وسنة ١١٢٢هـ. تعيين الواجهة وتثبيت قراءة النقش يحتاجان إلى صورة مؤرّخة ومقابلة ميدانية."
)
UPPER_FOUNTAIN = (
    "يضع الوصف المحلي القسطل الفوقاني جنوب الحمّام الصغير، ويورد اسم إسماعيل في الكتابة المنقولة. "
    "يستخرج ناقل الكتابة تاريخ ١١٩٤هـ من عبارتها الأخيرة. ويذكر أن الناس يسمّونه أيضًا القسطل الروماني. "
    "يلزم تصوير الكتابة لفحص التاريخ وتعيين الواجهة والتحقق من صلة الاسمين الواردين في القسطلين."
)
COURT_ORIGIN = (
    "تضع طوبى داغتكين دفتر أوامر ولاية حلب الذي فرّغت منه الحكم ١٩١ ضمن وثائق مشروع سجلات حلب "
    "الذي عمل في مركز الأبحاث التاريخية بدمشق. وتفيد دراسة منسّق المشروع محمد قباجق بأن بعض مجلدات "
    "سجلات محكمة حلب جُمعت من دفاتر متفرقة العصور. يلزم البحث بعنوان دفتر الأوامر ورقم صفحة الحكم، "
    "مع طلب رقم الحفظ الحالي وصورة الصفحة. تؤرّخ الرسالة لموضع الاطلاع خلال المشروع."
)
SMALL_BATH = (
    "وثّق تقرير عنب بلدي إعادة تشغيل الحمّام الصغير في أريحا مطلع كانون الأول ٢٠١٧ بعد ترميمه. "
    "يسجّل التقرير اسم «حمّام الجمعة» أيضًا. ويُظهر المسح المنشور سنة ٢٠٢٢ موقع «الحمّام الصغير» "
    "بالرقم ٤ في الشكل ٥ ويصفه بأنه كان يعمل عند المعاينة."
)
ROAD_WORKS = (
    "وثّقت سانا أعمال تأهيل طريق إدلب–أريحا عبر المسطومة في ١٣ حزيران ٢٠٢٦. وكان عرض ٢٤ مترًا "
    "جزءًا من تصميم التوسعة المعلن في الخبر. ثم نُشر في تشرين الأول قياس تقدّم الأشغال على مستوى المشروع."
)
ROAD_OPEN = (
    "وثّقت صحيفة الجماهير في ٢٥ تشرين الثاني ٢٠٢٦ إعلان محافظة إدلب فتح مقطع إدلب–المسطومة "
    "أمام المركبات بصورة مؤقتة، مع استمرار الأعمال على أجزاء منه. يخص البيان ذلك المقطع من الطريق."
)

SOURCES = [
    ("S216", "بتلر، مخطط حمّام سرجيلا وفسيفساء القاعة الكبرى", BUTLER + "#page=195", BUTLER + "#page=320",
     "تقرير البعثة الأميركية، ١٩٠٣. ص١٦٥ الشكل ٧٠ (الملف ص١٩٥)، وص٢٨٩–٢٩٠ (الملف ص٣١٩–٣٢٠).",
     "قوبل المخطط وصورة الفسيفساء ورسمها في الصفحات المصوّرة. التاريخ وأسماء المنشئين من قراءة بتلر.",
     "S80", "C211", "G10 G15", "L32", "T163"),
    ("S217", "سبط ابن العجمي، ذكر منشأة ماء اصطمك في كنوز الذهب", SIBT, SIBT,
     "كنوز الذهب في تاريخ حلب، قسم جبل السماق وجبل بني عليم، ص٥٨٨ على عارض ذهبي.",
     "قُرئت مادة اصطمك وقورنت بصيغة إصطمك ووصف القناطر عند ابن العديم. جهة النقل تحتاج إلى تحقيق.",
     "S217", "C212", "G10 G15", "L30", "T164"),
    ("S218", "وصف محلي لأريحا، قسطل آل الغادري والقسطل الفوقاني", FOUNTAINS, FOUNTAINS,
     "منشور «مدينة أريحا السورية»، ١٧ تموز ٢٠١٠، القسم الخاص بالقساطل، الفقرتان أ وب.",
     "قوبلت الصيغتان في النص الرقمي. التاريخ الثاني من تفسير الناقل للكتابة. يلزم تصوير الكتابتين للتحقق منهما.",
     "S218", "C213 C214", "G10 G15", "L01 L36 L37", "T165 T166"),
    ("S219", "محمد قباجق، محاكم حلب الشرعية وسجلاتها", KABACIK, KABACIK_PDF + "#page=11",
     "SOBİDER، السنة الثانية، العدد ٣، ٢٠١٥، ص١٣٨–١٥٢. انظر ص١٣٩ عن المشروع وص١٤٨ عن تركيب المجلدات.",
     "قُرئ وصف حفظ مجموعة السجلات زمن المشروع، ومثال تعدد دفاتر المجلد الواحد. رقم حفظ دفتر الأوامر يحتاج إلى فهرس.",
     "S219", "C215", "G06 G17", "L01", "T32"),
    ("S220", "عنب بلدي، إعادة تشغيل الحمّام الصغير في أريحا", ENAB, BATH_PRINT,
     "طارق أبو زياد، عنب بلدي، العدد ٣٠٤، ١٧ كانون الأول ٢٠١٧، ص٦، قسم تقارير المراسلين.",
     "قوبل تقرير افتتاح الحمّام في نسخة العدد المصوّرة وفي صفحة الجريدة. تاريخ الافتتاح في حدود مطلع الشهر.",
     "S220", "C216", "G10 G15", "L01", "T167"),
    ("S221", "سانا، أعمال التوسعة على طريق إدلب–المسطومة–أريحا", SANA, SANA,
     "سانا، ١٣ حزيران ٢٠٢٦، تقرير ميداني عن المشروع وأعماله الأولية.",
     "قُرئت مواصفات التوسعة المعلنة ومرحلة الأشغال وقت التقرير.",
     "S221", "C217", "G15", "L01 L30", "T168"),
    ("S222", "الجماهير، فتح مؤقت لمقطع طريق إدلب–المسطومة", JAMAHIR, JAMAHIR,
     "الجماهير، ٢٥ تشرين الثاني ٢٠٢٦، نقل إعلان محافظة إدلب عن فتح الطريق بشكل إسعافي.",
     "قوبل نطاق الإعلان وذكر استمرار الأشغال. يخص الخبر المقطع بين إدلب والمسطومة.",
     "S222", "C218", "G15", "L30", "T169"),
    ("S223", "بطاقة أطروحة طوبى داغتكين عن دفتر أوامر ولاية حلب", DAGTEKIN, DAGTEKIN,
     "جامعة حرّان، معهد العلوم الاجتماعية، ٢٠١٢. رقم الرسالة ٣١٣٣٩٥؛ عنوان الدفتر ١١٣٣–١١٣٨هـ.",
     "قوبلت بيانات الرسالة، وهي تفريغ الدفتر نفسه الذي نُقل عنه الحكم ١٩١.",
     "S38", "C215", "G06 G17", "L01", "T32"),
]

CLAIMS = [
    ("C211", "نقوش ومبانٍ", "٤٧٣م، بقراءة بتلر", "كتابة فسيفساء حمّام سرجيلا", SERGILLA_BATH, "verified", "S216 S144"),
    ("C212", "جغرافيا المياه", "القرنان السابع والتاسع الهجريان", "منشأة مياه إصطمك في وصفين حلبيين", MASTUMA, "indirect", "S137 S217"),
    ("C213", "قساطل أريحا", "١١٢٢هـ / ١٧١٠–١٧١١م في النقل", "كتابة قسطل آل الغادري", GHADIRI, "indirect", "S218"),
    ("C214", "قساطل أريحا", "١١٩٤هـ / ١٧٨٠م تقريبًا في قراءة الناقل", "كتابة القسطل الفوقاني", UPPER_FOUNTAIN, "indirect", "S218"),
    ("C215", "مسار حفظ الوثائق", "١٧٢٤م، تاريخ الحكم؛ ٢٠١٢م، تاريخ الرسالة", "مسار طلب أصل الحكم السلطاني ١٩١", COURT_ORIGIN, "indirect", "S38 S219 S223"),
    ("C216", "عمران واستخدام", "مطلع كانون الأول ٢٠١٧م", "إعادة تشغيل الحمّام الصغير", SMALL_BATH, "verified", "S220 S142"),
    ("C217", "الطرق", "١٣ حزيران ٢٠٢٦م", "أعمال التوسعة بين إدلب وأريحا", ROAD_WORKS, "verified", "S221 S91"),
    ("C218", "الطرق", "٢٥ تشرين الثاني ٢٠٢٦م", "فتح مؤقت لمقطع إدلب–المسطومة", ROAD_OPEN, "verified", "S222"),
]

EVENTS = [
    ("T163", "ancient", "C211", (473, 473), "L32", "السنة في قراءة كتابة الفسيفساء", "G10 G15"),
    ("T164", "medieval", "C212", None, "L30", "العصران بحسب المؤلفين", "G10 G15"),
    ("T165", "late", "C213", (1710, 1711), "L01 L36", "السنة في نقل كتابة القسطل", "G10 G15"),
    ("T166", "late", "C214", (1780, 1780), "L01 L37", "السنة في تفسير ناقل الكتابة", "G10 G15"),
    ("T167", "modern", "C216", (2017, 2017), "L01", "الشهر بحسب تقرير المراسل", "G10 G15"),
    ("T168", "modern", "C217", (2026, 2026), "L01 L30", "تاريخ نشر التقرير", "G15"),
    ("T169", "modern", "C218", (2026, 2026), "L30", "تاريخ إعلان الفتح المؤقت", "G15"),
]


def add_waterworks_and_court_research(data, date):
    for key, title, url, direct, detail, scope, work, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=detail, type="reference",
            kind="شاهد موثّق", access="نص أو نسخة مصوّرة منشورة", available=scope,
            accessCode="read", statusDate=date, checkScope=scope, workKey=work, sharedAccess=None,
            relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend(CLAIMS)
    claims = {claim[0]: claim for claim in CLAIMS}
    for key, era, claim, years, places, date_kind, gaps in EVENTS:
        _, topic, period, title, description, level, refs = claims[claim]
        data["timeline"].append(dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=description,
            refs=refs, claims=claim, places=places, gaps=gaps, topic=topic, dateKind=date_kind, level=level, archive="",
        ))
    event = next(event for event in data["timeline"] if event["id"] == "T32")
    event["refs"] += " S219 S223"
    event["claims"] += " C215"
    sort_timeline(data)
    add_places(data)
    update_court_and_comparisons(data)
    update_articles(data)
    apply_gap_reviews(data, Path("waterworks-and-court-reviews.json"))
    gaps = {gap["id"]: gap for gap in data["gaps"]}
    for key, refs in [
        ("G06", "C215"), ("G10", "C211 C212 C213 C214 C216"),
        ("G15", "C211 C212 C213 C214 C216 C217 C218"), ("G17", "C215"),
    ]:
        gaps[key]["claims"] += " " + refs


def add_places(data):
    for key, name, period, description, claim, aliases, location in [
        ("L36", "قسطل آل الغادري", "١١٢٢هـ، بحسب نقل الكتابة", GHADIRI, "C213",
         "قسطل الغادري سبيل الغادري Ismail al-Ghadiri", "زقاق الغادري، وفق الوصف المحلي"),
        ("L37", "القسطل الفوقاني", "١١٩٤هـ، بحسب تفسير ناقل الكتابة", UPPER_FOUNTAIN, "C214",
         "القسطل الروماني سبيل الفوقاني", "جنوب الحمّام الصغير، وفق الوصف المحلي"),
    ]:
        data["places"].append(dict(
            id=key, name=name, lat=None, lon=None, kind="context", coordSource="", coordURL="",
            period=period, description=description, refs="S218", claims=claim, gaps="G10 G15",
            aliases=aliases, state="indirect", coordState=location,
        ))
    places = {place["id"]: place for place in data["places"]}
    for key, refs, claims in [
        ("L01", "S218 S220 S221", "C213 C214 C216 C217"),
        ("L30", "S217 S221 S222", "C212 C217 C218"),
        ("L32", "S216", "C211"),
    ]:
        places[key]["refs"] += " " + refs
        places[key]["claims"] += " " + claims
    places["L32"]["description"] += " قُوبل أيضًا مخطط الحمّام وصورة فسيفسائه ورسمها في تقرير بتلر."


def update_court_and_comparisons(data):
    source = next(source for source in data["sources"] if source["id"] == "S38")
    source["detail"] += " ص١١، قسم التعريف بالدفتر، يعيّن مشروع سجلات حلب في دمشق."
    source["relatedClaims"].append("C215")
    record = next(record for record in data["lateRecords"] if record["id"] == "R01")
    record["refs"] += " S219 S223"
    record["detail"] += " " + COURT_ORIGIN
    record["limit"] += " صورة الحكم ورقم حفظ دفتر الأوامر الحالي قيد البحث."
    archive = next(archive for archive in data["archives"] if archive["id"] == "hesd191")
    archive["refs"] += " S219 S223"
    archive["description"] += " تضع الرسالة الدفتر ضمن وثائق مشروع سجلات حلب الذي عمل في دمشق."
    comparison = next(comparison for comparison in data["comparisons"] if comparison["id"] == "W20")
    comparison["links"].append(("archive-access.html#A12", "مسار طلب الحكم ١٩١"))
    data["comparisons"].extend([
        dict(id="W33", title="القسطل الفوقاني والحمّام الصغير في أريحا",
             question="أين وضع كل مصدر المعلم الذي وصفه، وما تاريخ المعاينة أو الاستخدام؟",
             finding=UPPER_FOUNTAIN + " " + SMALL_BATH,
             links=[("map.html#L36", "قسطل آل الغادري"), ("map.html#L37", "القسطل الفوقاني"),
                    ("evidence.html#urban-04", "الحمّام على رسم المسح"), ("timeline.html#T167", "إعادة تشغيل الحمّام")],
             sides=[
                 ("S218", "النشر سنة ٢٠١٠، فقرتا القسطلين", "وصف محلي ونقل كتابة",
                  "يضع القسطل الفوقاني جنوب الحمّام الصغير ويصف قسطل آل الغادري في زقاق الغادري.",
                  "تحتاج الكتابتان إلى صورتين واضحتي الموضع والتاريخ."),
                 ("S220", "العدد ٣٠٤، ص٦", "تقرير مراسل",
                  "يوثّق استئناف عمل الحمّام الصغير في كانون الأول ٢٠١٧ ويذكر اسم حمّام الجمعة.",
                  "يتعلق التوثيق بإعادة التشغيل في التاريخ المذكور."),
                 ("S142", "الشكل ٥، رقم ٤؛ والجدول في ص٦١", "مسح معماري",
                  "يُظهر موضع الحمّام الصغير على رسم البلدة القديمة.",
                  "يلزم تحقق ميداني لتعيين القسطل المجاور على الرسم."),
             ]),
        dict(id="W34", title="منشأة إصطمك المائية عند ابن العديم وسبط ابن العجمي",
             question="ما الذي يرد في الوصفين وما الذي يحتاج إلى معاينة؟", finding=MASTUMA,
             links=[("map.html#L30", "المسطومة وتلّها"), ("research.html#G15", "تحقيق المواقع")],
             sides=[
                 ("S137", "بغية الطلب، ج١ ص٥٥٣", "وصف جغرافي",
                  "يصف منشأة ماء حجرية في إصطمك قائمة على قناطر.", "التعيين بالمسطومة من المحقق."),
                 ("S217", "كنوز الذهب، ص٥٨٨ على العارض", "خبر في وصف الجبل",
                  "يكرر وصف الحجر والقناطر بصيغة قريبة جدًا.", "لا يُعامل النصان كشاهدين ميدانيين مستقلين."),
             ]),
    ])


def update_articles(data):
    articles = {article["id"]: article for article in data["articles"]}
    for key, paragraph, refs, href, label in [
        ("ancient", SERGILLA_BATH, "S216 S144", "timeline.html#T163", "كتابة حمّام سرجيلا"),
        ("medieval", MASTUMA, "S137 S217", "witnesses.html#W34", "مقابلة وصف منشأة إصطمك"),
        ("ottoman", GHADIRI + " " + UPPER_FOUNTAIN, "S218", "witnesses.html#W33", "القسطلان وموضع الحمّام"),
        ("ottoman", COURT_ORIGIN, "S38 S219 S223", "archive-access.html#A12", "مسار طلب أصل الحكم ١٩١"),
        ("modern", "يعطي وصف القساطل المنشور سنة ٢٠١٠ موضعًا نسبيًا للقسطل الفوقاني جنوب الحمّام الصغير. "
         "وتعين خريطة المسح اللاحق موقع الحمّام في البلدة القديمة، مما يتيح فحص علاقة المعلمين ميدانيًا.",
         "S218 S142", "witnesses.html#W33", "مواضع القسطل والحمّام في الوصف والمسح"),
        ("contemporary", SMALL_BATH, "S220 S142", "timeline.html#T167", "إعادة تشغيل الحمّام"),
        ("contemporary", ROAD_WORKS + " " + ROAD_OPEN, "S221 S91 S222", "timeline.html#T169", "مراحل العمل وفتح المقطع"),
    ]:
        article = articles[key]
        article["text"].append((paragraph, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
