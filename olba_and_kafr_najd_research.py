"""Inscription comparisons, Aleppo oil entries, and Kafr Najd geography."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from place_name_and_waqf_research import LEVANT_HISTORY

PHI = "https://inscriptions.packhum.org/text/141558"
OLBA = "https://dergipark.org.tr/en/download/article-file/5541239"
ZOVATTO = "https://www.epigraphica.it/wp-content/uploads/2025/01/1946-epigraphicaanno-viii-fasc1-4.pdf#page=54"
SHADDAD = "https://qurangallery.com/maktabah/book/758/p/1#:~:text=يقال%20لها%20كفر%20نجد"
TD397 = "https://www.devletarsivleri.gov.tr/cdn?fileId=135"
OCHA_POINTS = "https://data.humdata.org/dataset/syrian-arab-republic-populated-places"
OCHA_KMZ = (
    "https://data.humdata.org/dataset/0d8e197b-e8bc-4cd5-aa3d-741cec540698/"
    "resource/50dc897e-330b-4f5f-b196-cb2c9f4bacfe/download/syr_pplp_adm4_unocha_20180226.kmz"
)
GEONAMES = "https://www.geonames.org/168657/kafr-najd.html"
RADIO_2016 = "https://www.radioalkul.com/p70997/"

CONCORDIA = (
    "يعرض فهرس النقوش اليونانية نص شاهد كونكورديا برقم IG XIV 2334. "
    "يَرِد اسم القرية في السطر الثالث، ويتصل به اسم أعمال أفاميا في السطر الرابع. "
    "وفي دراسة زوفاتّو المطبوعة يظهر رقم CIL V 8732، وفي ترجمتها شرط فتح المدفن وغرامة قدرها رطلان رومانيان من الذهب. "
    "وينسب زوفاتّو وصف المعمّد حديثًا إلى فيرمينوس استنادًا إلى صيغة المفرد."
)
OLBA_FINDING = (
    "نشر فيليب بيلهوفر وياووز يَيين سنة ٢٠٢٥ نقشًا من أولبا في قيليقية عُثر عليه أثناء حفريات ٢٠٢٤. "
    "تظهر فيه صيغة Maratarichon في سياق مناجاة ورد فيها الاسمان سرجيوس وإليوثيريوس. "
    "يقارن الباحثان الاسم بصيغة Magaratarichon في نقش كونكورديا ويرجّحان معر تاريخ شمال أفاميا، "
    "بالاستناد إلى فيسل ١٩٨٢، ص٣٣٣، الحاشية ١٠٣. القراءة المقارنة مرجّحة وبعض حروف اسم أولبا مستكمَلة."
)
SHADDAD_FINDING = (
    "يذكر عز الدين ابن شداد بئرًا في كفر نجد من قرى جبل السماق، وينسب إلى مشاهدته عادةً محلية ارتبطت بالبئر. "
    "وينقل سبط ابن العجمي خبره بصياغة قريبة. يضيف ابن العديم أن البئر غربي القرية، وهي الجهة المتاحة للبحث الميداني."
)
OIL_FINDING = (
    "في نقل دفتر حلب ٣٩٧، يرد في كفر خطا من حارم ٥ قناطير وحاصل ٣٬٠٠٠، "
    "وفي بشندلايا من جبل الأعلى ٤ قناطير وحاصل ٢٬٤٠٠، وفي معر بنية من سرمين ٥ قناطير وحاصل ٣٬٠٠٠، "
    "وفي معر دبسا من سرمين ٣٠ قنطارًا وحاصل ١٨٬٠٠٠، وإلى جانبها قيد مستقل فيه ٤ قناطير وحاصل ٢٬٤٠٠. "
    "النسبة الحسابية في هذه الأسطر وفي قيد ريحا هي ٦٠٠ لكل قنطار. تظهر نسبة مختلفة في باريشا وتل أعدى. "
    "زيادة الأمثلة تعزز المقارنة العددية، وتظل تسمية وحدة «٣٠٠» في سطر ريحا بحاجة إلى عبارة صريحة."
)
KAFR_POINT = (
    "تسجّل مجموعة أوتشا للتجمعات السكانية كفر نجد برمز C6608 في ناحية مركز أريحا، SY070500. "
    "طابقت نقطة ملف KML الاسم ورمز التجمع والناحية في الصف ١٠٣٧ من جدول الأسماء. "
    "تتقارب نقطة أوتشا مع مدخل GeoNames رقم 168657. الإحداثيات مرجع للقرية الحديثة، ويظل موضع البئر التاريخي غربي القرية بحاجة إلى تعيين."
)
KAFR_1921 = (
    "في خريطة حديثة تُعيد رسم سياق آذار ١٩٢١، يظهر الاسم Kenerdjid شمال غربي Eriha وجنوب Nahliya. "
    "يتوافق موضع الرسم تقريبًا مع Kafer Nadjd على لوحة ١٩٤٣ ومع كفر نجد في طبقة أوتشا. "
    "تدعم المقابلة قراءة الاسم على أنه كفر نجد، ويظل رسمه في وثيقة أصلية مؤرخة بعام ١٩٢١ بحاجة إلى مقابلة."
)
WATER_2016 = (
    "في ٢٤ آب ٢٠١٦، نقل راديو الكل عن مدير إدارة مياه أريحا مصطفى صناع توقف خط سيجر إلى محطة المسطومة، "
    "ونقص قدرة الآبار العاملة على خدمة المدينة والقرى المحيطة. "
    "يوثّق التصريح حال الخدمة وقت نشره. وتذكر مقابلة مدير المجلس المحلي سنة ٢٠١٩ دعم الوقود لبدء الضخ."
)

SOURCES = [
    ("S198", "فهرس PHI للنقوش اليونانية، IG XIV 2334", PHI, PHI, "reference",
     "Iulia Concordia، IG XIV 2334، السطران ٣–٤ لاسم القرية وأفاميا، والأسطر ٥–٨ للشرط.",
     "قُرئت صيغة اسم القرية في النص المحقق. قوبلت مع موضع الاسم في نسخة زوفاتّو.", "C194 C195", "G15", "L01 L14", "T121 T150"),
    ("S199", "بيلهوفر ويَيين، نقش أولبا ومقارنته بكونكورديا", OLBA, OLBA + "#page=12", "study",
     "Adalya 28، ٢٠٢٥، ص٣٠٣–٣٠٥، وبخاصة ص٣٠٤ (الملف ص١٢)، الفقرة عن المنشأ والحواشي ٧ و٩–١١.",
     "قُرئت المقارنة وتعيين معر تاريخ في الحاشية ١١، مع استكمال أجزاء من نص أولبا.", "C161 C195", "G15", "L01 L14", "T121 T150"),
    ("S200", "زوفاتّو، نص شاهد ساموس وفيرمينوس وترجمته", ZOVATTO, ZOVATTO, "study",
     "Epigraphica VIII، ١٩٤٦، ص٨٩ (الملف ص٥٤)، نقش ٢٠ وحاشيتا ٢٠–٢١.",
     "قوبلت صورة الصفحة. تُحيل إلى CIL V 8732 وIG XIV 2334 وتذكر غرامة مقدارها رطلان من الذهب.", "C194", "G15", "L01 L14", "T121"),
    ("S201", "ابن شداد، بئر كفر نجد في الأعلاق الخطيرة", SHADDAD, SHADDAD, "reference",
     "قسم حلب، ص٤٥ المطبوعة في النسخة الرقمية، فقرة كفر نجد قبل خبر عمود المعرّة وذكر نحلة.",
     "قُرئت تسمية البئر ووصفها بقرية من جبل السماق وإسناد الخبر إلى المشاهدة.", "C196", "G10 G15", "L33", "T151"),
    ("S202", "الأرشيف العثماني، خمسة أسطر لزيت القرى بالقنطار في تحرير حلب ٣٩٧", TD397, TD397 + "#page=340", "reference",
     "تحرير ٣٩٧، الجزء الأول، ص٣٢٢ و٣٣٢ و٣٨٤ و٣٩٥ المطبوعة؛ الملف ص٣٣٠ و٣٤٠ و٣٩٢ و٤٠٣.",
     "قُرئت كميات الزيت والحواصل في النقل الرسمي. قيد معر دبسا يورد سطرين مستقلين ويُذكر موضع كل منهما.", "C67 C197", "G08", "L01", "T152"),
    ("S203", "أوتشا، كفر نجد C6608 في مجموعة التجمعات السكانية", OCHA_POINTS, OCHA_KMZ, "reference",
     "إصدار صالح من ٢٦ شباط ٢٠١٨، نقطة Kafr Najd في KML، ورمز C6608 في الصف ١٠٣٧ من الجدول.",
     "قوبلت تسمية الموضع والناحية والرمز في KML وExcel، وقرئت إحداثيات موضع القرية في KML.", "C198 C199", "G10 G15", "L33 L35", ""),
    ("S204", "GeoNames، القيد الجغرافي 168657 لكفر نجد", GEONAMES, GEONAMES, "catalog",
     "168657، التجمع السكاني Kafr Najd في محافظة إدلب.",
     "قُرئ اسم الموضع وتصنيفه وإحداثياته في البطاقة وقُورنت بنقطة أوتشا القريبة.", "C198", "G15", "L35", ""),
    ("S205", "راديو الكل، تصريح إدارة مياه أريحا عن خط سيجر", RADIO_2016, RADIO_2016, "reference",
     "٢٤ آب ٢٠١٦، فؤاد بصبوص ونيفين عبد الرؤوف الدالاتي، فقرتا توقف الضخ وتصريح مدير إدارة المياه.",
     "قُرئ وصف مسار الخط إلى محطة المسطومة وحال الآبار وقت التصريح.", "C200", "G10 G15", "L01", "T153"),
]


def add_olba_and_kafr_najd_research(data, date):
    for key, title, url, direct, kind, detail, scope, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=detail, type=kind, kind="شاهد موثّق",
            access="نص أو فهرس أو ملف بيانات متاح", available=scope, accessCode="read",
            statusDate=date, checkScope=scope, workKey={"S201": "S128", "S202": "S01"}.get(key, key),
            sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend([
        ("C194", "النقوش", "أواخر العصور القديمة", "نص شاهد كونكورديا وغرامة المدفن",
         CONCORDIA, "verified", "S198 S200 S193"),
        ("C195", "أسماء المواضع", "أواخر العصور القديمة، نُشر شاهد أولبا سنة ٢٠٢٥",
         "مقارنة نقش أولبا باسم قرية منشأ ساموس وفيرمينوس", OLBA_FINDING, "inferred", "S199 S198 S165"),
        ("C196", "جغرافيا المياه", "القرن السابع الهجري، عصر ابن شداد", "بئر كفر نجد في كتاب ابن شداد",
         SHADDAD_FINDING, "verified", "S201 S155 S185"),
        ("C197", "الزيت والمكاييل", "٩٤٣هـ / ١٥٣٦م", "خمسة أسطر إضافية لزيت القرى بالقنطار",
         OIL_FINDING, "verified", "S202 S01 S03"),
        ("C198", "الخرائط والمواضع", "طبقة أوتشا ٢٠١٨", "الرقم الجغرافي لكفر نجد ونقطة القرية",
         KAFR_POINT, "verified", "S203 S204 S131"),
        ("C199", "أسماء المواضع", "آذار ١٩٢١ في رسم منشور لاحقًا",
         "رسم Kenerdjid في سياق أريحا", KAFR_1921, "inferred", "S139 S109 S203"),
        ("C200", "خدمات المياه", "٢٤ آب ٢٠١٦م", "ذكر توقف خط سيجر إلى محطة المسطومة",
         WATER_2016, "indirect", "S205 S196"),
    ])
    update_places_and_events(data)
    update_comparisons(data)
    apply_gap_reviews(data, Path("olba-and-kafr-najd-reviews.json"))
    gaps = {g["id"]: g for g in data["gaps"]}
    gaps["G08"]["claims"] += " C197"
    gaps["G10"]["claims"] += " C196 C198 C200"
    gaps["G15"]["claims"] += " C194 C195 C196 C198 C199 C200"
    update_articles(data)


def update_places_and_events(data):
    data["places"].append(dict(
        id="L35", name="كفر نجد، نقطة التجمع السكاني", kind="context", lat=35.823417416, lon=36.58876415,
        coordSource="S203", coordURL=OCHA_POINTS, period="توثيق خرائطي في ١٩٤٣ و٢٠١٧ و٢٠١٨م",
        description=KAFR_POINT + " " + KAFR_1921, refs="S203 S204 S131 S109 S139", claims="C198 C199",
        gaps="G10 G15", aliases="C6608 كفرنجد Kafr Najd Kenerdjid Kafer Nadjd", state="verified",
        coordState="نقطة أوتشا المرجعية للقرية الحديثة C6608",
    ))
    places = {p["id"]: p for p in data["places"]}
    places["L33"]["description"] += " يذكر ابن شداد البئر أيضًا. أُدرجت نقطة القرية الحديثة في بطاقة مستقلة، بالرمز C6608."
    places["L33"]["refs"] += " S201 S203"
    places["L33"]["claims"] += " C196 C198"
    places["L01"]["claims"] += " C195 C197 C200"
    for key, era, period, years, title, desc, refs, claim, linked, datekind, level, archive, gaps in [
        ("T150", "ancient", "أواخر العصور القديمة بحسب الدراسة", None, "اسم القرية في نقش أولبا وكونكورديا",
         OLBA_FINDING, "S199 S198 S165", "C195", "L01 L14", "زمن النقش بحسب الدراسة", "inferred", "", "G15"),
        ("T151", "medieval", "القرن السابع الهجري", None, "كفر نجد وبئرها عند ابن شداد",
         SHADDAD_FINDING, "S201 S155 S185", "C196", "L33 L35", "عصر المؤلف", "verified", "", "G10 G15"),
        ("T152", "early", "٩٤٣هـ / ١٥٣٦م", (1536, 1536), "مقارنة حواصل الزيت في ريحا وقرى أخرى",
         OIL_FINDING, "S202 S01", "C197", "L01", "سنة التحرير", "verified", "td397", "G08"),
        ("T153", "modern", "٢٤ آب ٢٠١٦م", (2016, 2016), "تصريح عن انقطاع خط سيجر عن محطة المسطومة",
         WATER_2016, "S205 S196", "C200", "L01", "تاريخ نشر التصريح", "indirect", "", "G10 G15"),
    ]:
        data["timeline"].append(dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=desc, refs=refs,
            claims=claim, places=linked, gaps=gaps, topic="تاريخ أريحا ومحيطها", dateKind=datekind, level=level, archive=archive,
        ))
    events = {t["id"]: t for t in data["timeline"]}
    events["T80"]["places"] += " L35"
    events["T80"]["claims"] += " C198"
    events["T80"]["refs"] += " S203"
    events["T95"]["description"] += " " + KAFR_1921
    events["T95"]["places"] += " L35"
    events["T95"]["claims"] += " C199"
    events["T95"]["refs"] += " S109 S203"
    events["T121"]["refs"] += " S198 S199 S200"
    events["T121"]["claims"] += " C194 C195"
    sort_timeline(data)


def update_comparisons(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    comparisons["W13"]["links"].append(("claims.html#C197", "خمسة أسطر من قرى اللواء"))
    comparisons["W13"]["sides"].append((
        "S202", "ص٣٢٢ و٣٣٢ و٣٨٤ و٣٩٥ المطبوعة، الجزء الأول",
        "خمسة أسطر في تحرير ٣٩٧", "تتكرر نسبة الحاصل إلى القنطار ٦٠٠ في الأسطر الخمسة.",
        "النسبة الحسابية تقارن الحواصل. ويتطلب تفسير سطر ٣٠٠ نصًا يعيّن الوحدة.",
    ))
    comparisons["W23"]["finding"] += " " + OLBA_FINDING
    comparisons["W23"]["links"].append(("timeline.html#T150", "نقش أولبا وموضع القراءة"))
    comparisons["W23"]["sides"].extend([
        ("S198", "IG XIV 2334، السطران ٣–٤", "تفريغ النقش اليوناني",
         "يقرأ النص اسم قرية Magaratarichon ويضعها في أعمال أفاميا.", "تعيين اسمها الحديث من المقارنة الجغرافية."),
        ("S199", "ص٣٠٤، الحواشي ٧ و٩–١١", "شاهد مقارن من أولبا",
         "يرجّح البحث منشأ صاحبي الدعاء من معر تاريخ باشتراك اسم قريتهما المحتمل مع قرية نقش كونكورديا.",
         "يُستكمل قسم من الاسم في أولبا؛ يظل هذا تعيينًا مقارنًا."),
    ])
    comparisons["W27"]["links"].append(("map.html#L35", "نقطة القرية الحديثة"))
    comparisons["W27"]["sides"].append((
        "S201", "الأعلاق الخطيرة، قسم حلب، ص٤٥", "نص جغرافي وشهادة مشاهدة",
        "يضع ابن شداد البئر في كفر نجد بجبل السماق، ونقل سبط ابن العجمي خبره.",
        "يبقى الوصف الغربي للبئر من نص ابن العديم، وموضعها الميداني قيد التحقيق.",
    ))
    comparisons["W27"]["finding"] += " " + SHADDAD_FINDING
    data["comparisons"].append(dict(
        id="W31", title="كفر نجد بين الرسم التاريخي ونقطة القرية الحديثة",
        question="أي نقطة يمكن تحديدها من الخرائط، وما نطاق قراءتها؟",
        finding=KAFR_POINT + " " + KAFR_1921,
        links=[("map.html#L35", "النقطة الحديثة"), ("map.html#L33", "سجل البئر"), ("timeline.html#T80", "لوحة ١٩٤٣")],
        sides=[
            ("S139", "ص١٥ المطبوعة، ملف ص١٦", "رسم منشور حديثًا لمواضع سنة ١٩٢١",
             "يُقرأ Kenerdjid شمال غربي أريحا.", "الرسم تجميعي وتعيين هذا الاسم ترجيحي."),
            ("S109", "لوحة اللاذقية–حماة، قرب خط الشبكة ٤٣", "خريطة تاريخية",
             "تظهر كتابة Kafer Nadjd شمال غربي أريحا.", "الرسم يعيّن موضع التجمع على مقياس اللوحة."),
            ("S203", "صف ١٠٣٧ ونقطة KML، C6608", "جدول وطبقة نقطية من أوتشا",
             "يحدد الرمز القرية في ناحية مركز أريحا.", "إحداثيات التجمع في طبقة ٢٠١٨."),
            ("S204", "GeoNames 168657", "فهرس نقطي",
             "يورد الاسم عند نقطة قريبة من نقطة أوتشا.", "اعتمدت الخريطة نقطة أوتشا للقرية الحديثة."),
        ],
    ))


def update_articles(data):
    articles = {a["id"]: a for a in data["articles"]}
    for key, paragraph, refs, href, label in [
        ("ancient", OLBA_FINDING, "S199 S198", "timeline.html#T150", "شاهد أولبا المقارن"),
        ("medieval", SHADDAD_FINDING, "S201", "timeline.html#T151", "وصف كفر نجد عند ابن شداد"),
        ("ottoman", OIL_FINDING, "S202", "claims.html#C197", "مقارنة حواصل الزيت في تحرير ٣٩٧"),
        ("modern", KAFR_1921, "S139 S109 S203", "witnesses.html#W31", "رسم كفر نجد في الخرائط"),
        ("contemporary", WATER_2016, "S205 S196", "timeline.html#T153", "تصريح إدارة المياه سنة ٢٠١٦"),
    ]:
        article = articles[key]
        article["text"].append((paragraph, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
