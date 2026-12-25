"""Source comparisons for objects, local maps and appointments."""

from pathlib import Path

from comparative_editions_and_local_records import IGLS, TD397, add_cited_entries
from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from map_and_inscription_research import HAMA_CATALOG, HAMA_MAP
from title_pages_and_historical_places import DESCHAMPS, IGLS_NEXT

IGLS_OBJECTS = IGLS_NEXT.replace("_0377_", "_0378_")
PATEN = "https://museum.doaks.org/objects-1/info/23428"
CHALICE = "https://museum.doaks.org/objects-1/info/27035"
MAP_IDLIB = "https://ci.nii.ac.jp/ncid/BB05317796"
MAP_MAARRET = "https://ci.nii.ac.jp/ncid/BB05294045"
MAP_INDEX = "https://d-arch.ide.go.jp/map/mokuroku/mokuroku-5-011-AM-1&category-28.html"
ADIM = "https://archive.org/details/recueildeshistor03acad"
ADIM_PAGE = ADIM + "/page/622/mode/1up"
EFE = (
    "https://arastirmax.com/en/system/files/dergiler/260436/makaleler/4/1/"
    "arastirmax-islevsel-bir-toplumsal-gecis-formu-reyhanli-asireti-ornegi.pdf"
)
HEALTH = "https://sana.sy/health/2555388/"

SILVER = (
    "ينشر جالابير وموترد وصف كأس وصحن فضيَّين منسوبين إلى ريحا ورقمَي نقشيهما ٦٩٤ و٦٩٥. "
    "وتقابل النقشين بطاقتا كأس BZ.1955.18 وصحن BZ.1924.5 في متحف دمبارتون أوكس. "
    "تورد طبعة النقوش رواية العثور في مدفن سنة ١٩١١، ويعرض المتحف نسبة العثور إلى ريحا بصيغة منقولة. "
    "موضع المدفن وظروف الكشف يحتاجان إلى توثيق أثري."
)
USNAN = (
    "يرد اسم أشنان في رأس قيد قرية من خاص السلطان في تحرير ٣٩٧، ص٥٧٣ من الأصل، "
    "وتحيل حاشية ١٠٤٠ لاسمها إلى تحرير حلب ٩٣، ص٥٧٨. "
    "وفي ص٥٧٨ من تحرير ٣٩٧ ترد انتاف بين القرى التي بيد أهلها مزرعة بسرفوث، ويقابل المحققون هذا الرسم بأشنان. "
    "تتيح الإحالتان متابعة الاسم في دفاتر ٩٣ و٤٥٤ و٤٩٣. تبقى صور الدفاتر لازمة لتدقيق الرسم واستمرار التعيين."
)
MAP_READING = (
    "تكتب لوحة اللاذقية–حماة المطبوعة سنة ١٩٤٣ اسم الموضع Aïn el Aarouss، غرب البارة وجنوب جوزف. "
    "يقارب هذا الرسم صيغة Ain al-Arous التي نقلها ديشان عن خريطة ١٩٣٤، ويتيح مقابلة الموضع بالصور الجوية. "
    "وعُيّنت أوراق أدق مقياسًا في الفهارس، منها إدلب 35-D-8 ومعرة النعمان 35-C-8. "
    "تخص القراءة لوحة ١٩٤٣، وتبقى ورقة ١٩٣٤ المذكورة عند ديشان قيد التعيين."
)
TRANSFER = (
    "ينقل أيدن إفه عن ملف DH.MKT 1297/31 أن مدير ناحية الريحانية إبراهيم أدهم أفندي تبادل الوظيفة "
    "مع مدير ناحية أريحا الذي يحمل الاسم نفسه في ١٨ أيلول ١٩٠٨. "
    "ويذكر تخصيص راتب شهري قدره ٤٨٦ قرشًا لكل منهما. "
    "يحتاج تفصيل المباشرة وبيانات الرجلين إلى صورة ملف التعيين."
)
NAFI = (
    "يحيل أيدن إفه إلى İ.DUİT 45/108 عند ذكر تعيين نافع أفندي، مدير ناحية أريحا وخريج المدرسة الملكية، "
    "في الريحانية إثر استقالة رفعت بك في ٧ آب ١٩١٧. "
    "يؤرخ النص انتقاله إلى الريحانية. ويبقى تاريخ تعيينه مديرًا لناحية أريحا قيد البحث."
)
RUSSA = (
    "تسمي الترجمة الفرنسية لخبر ابن العديم في طبعة ١٨٨٤ القلعة Zour وتضعها غرب البارة في خبر ١١١٩م. "
    "ينقل بول ديشان تصحيح ديرنبورغ للرسم إلى Allarouz، وهو الاسم الذي اقترح دوسو أن يطابق Russa. "
    "ويميز ديشان Russa من Rugia في قراءته للمصادر. "
    "توضح الإحالة أصل اختلاف القراءة، وتبقى مطابقة القلعة بموضع عين لاروز اجتهادًا جغرافيًا."
)
HEALTH_OPENING = (
    "أوردت سانا في ١٧ آب ٢٠٢٦ افتتاح مركز لغسيل الكلى في أريحا ضمن دفعة من خمسة مراكز صحية بريف إدلب. "
    "وذكر معاون وزير الصحة أن مركز أريحا يضم عشرة أجهزة، وأن سبعة أجهزة في مركز خان شيخون. "
    "يسجل الرقم ما أُعلن يوم الافتتاح."
)


def add_objects_maps_and_appointments(data, date):
    start = len(data["sources"])
    add_cited_entries(data, date, [
        ("S327", "C320", "T260", "ancient", "الآثار والنقوش", "القرن السادس الميلادي، تاريخ القطعتين",
         (500, 599), "الكأس والصحن الفضيّان المنسوبان إلى ريحا", SILVER, IGLS, IGLS_OBJECTS,
         "reference", "IGLS II، ص٣٧٧–٣٧٨، المدخلان ٦٩٤ و٦٩٥",
         "S113", "S328 S329", "L01", "G10 G15", "", "تأريخ المتحف للقطعتين",
         "indirect", "قوبلت النقوش والفهرسة الحديثة. خبر الاكتشاف منقول عن ناشري القطعتين."),
        ("S330", "C321", "T261", "early", "التحرير والمواضع", "١٥١٨ و١٥٣٦م مع إحالات لاحقة",
         (1518, 1536), "رسم أشنان وانتاف وموضع قيد القرية في تحرير حلب ٩٣", USNAN, TD397,
         TD397 + "#page=351", "study", "تحرير حلب ٣٩٧، ص٣٤٣–٣٤٤؛ الأصل ص٥٧٣ و٥٧٨؛ الحاشيتان ١٠٤٠ و١٠٤٨",
         "S01", "S27 S324 S04", "L15", "G03 G15", "td93", "تاريخا الدفترين",
         "indirect", "قُرئت حواشي التحقيق. صورة تحرير ٩٣ ص٥٧٨ قيد البحث."),
        ("S331", "C322", "T262", "modern", "الخرائط والأسماء", "نيسان ١٩٤٣م، تاريخ اللوحة",
         (1943, 1943), "عين لاروز على لوحة اللاذقية–حماة", MAP_READING, HAMA_CATALOG, HAMA_MAP,
         "historicmap", "Levant 1:200,000، اللوحة NI 36-XXIV وNI 37-XIX، غرب البارة وجنوب جوزف",
         "S109", "S325 S332 S299 S300", "L25 L09", "G15", "", "تاريخ طبع اللوحة"),
        ("S333", "C323", "T263", "late", "الإدارة والتعيينات", "١٨ أيلول ١٩٠٨م",
         (1908, 1908), "تبادل إدارة ناحيتي أريحا والريحانية بين موظفَين متشابهَي الاسم", TRANSFER,
         EFE, EFE + "#page=19", "study", "أيدن إفه، ٢٠١٧، الملف ص١٩، الحاشيتان ١٣٣–١٣٤؛ BOA DH.MKT 1297/31",
         "S333", "S321", "L01 L02", "G06", "dh-mkt-1297-31", "تاريخ القرار في الدراسة",
         "indirect", "قُرئ عرض الدراسة وموضع وثيقة التعيين في الحاشية."),
        ("S334", "C324", "T264", "late", "الإدارة والتعيينات", "٧ آب ١٩١٧م",
         (1917, 1917), "انتقال نافع أفندي من إدارة ناحية أريحا إلى الريحانية", NAFI,
         EFE, EFE + "#page=19", "study", "أيدن إفه، ٢٠١٧، الملف ص١٩، الحاشيتان ١٣٧–١٣٨؛ BOA İ.DUİT 45/108",
         "S333", "S333", "L01 L02", "G06", "i-duit-45-108", "تاريخ القرار في الدراسة",
         "indirect", "قُرئ عرض الدراسة وموضع وثيقة التعيين في الحاشية."),
        ("S335", "C325", "T265", "medieval", "القراءات والجغرافيا التاريخية", "١١١٩م، تاريخ الخبر",
         (1119, 1119), "رسم القلعة في خبر ١١١٩ بين «زور» وقراءة عين لاروز", RUSSA,
         DESCHAMPS, DESCHAMPS + "#page=117", "study", "بول ديشان، الجزء الثالث، ص١٠٣، حاشية ٤؛ الملف ص١١٧",
         "S325", "S337 S325 S81 S331", "L25 L09", "G15", "", "تاريخ الخبر بحسب الدراسة",
         "indirect", "قُرئت الحاشية التي تتتبع اختلاف الرسم. التعيين الجغرافي يحتاج إلى شواهد مباشرة."),
        ("S336", "C326", "T266", "modern", "الخدمات العامة", "١٧ آب ٢٠٢٦م",
         (2026, 2026), "افتتاح مركز غسيل الكلى في أريحا", HEALTH_OPENING, HEALTH, HEALTH,
         "reference", "سانا، ١٧ آب ٢٠٢٦، تصريح معاون وزير الصحة عن أجهزة المركز",
         "S336", "", "L01", "G15", "", "تاريخ النشر والافتتاح"),
    ])
    for key, title, url, detail, place, claim, event, status in [
        ("S328", "دمبارتون أوكس، صحن ريحا BZ.1924.5", PATEN,
         "بطاقة المتحف، صحن فضي من القرن السادس، صور القطعة ونقش الحافة.", "L01", "C320", "T260", "partial"),
        ("S329", "دمبارتون أوكس، كأس ريحا BZ.1955.18", CHALICE,
         "بطاقة المتحف، كأس فضية ونقش الحافة، نحو ٥٢٧–٥٦٥م بحسب الفهرس.", "L01", "C320", "T260", "partial"),
        ("S332", "معهد الاقتصادات النامية في اليابان، فهرس أوراق خرائط المشرق",
         MAP_INDEX, "5-011-AM-1، ورقتا إدلب 35-D-8 ومعرة النعمان 35-C-8، مقياس ١:٥٠٬٠٠٠.",
         "L25", "C322", "T262", "partial"),
    ]:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=url, type="catalog", kind="بطاقة الحافظ",
            detail=detail, access="فهرس الحافظ", available="قُرئت بيانات البطاقة.",
            accessCode=status, statusDate=date, checkScope=detail, workKey=key, sharedAccess=None,
            relatedClaims=[claim], relatedGaps=["G15"], relatedPlaces=[place], relatedEvents=[event],
        ))
    data["sources"].append(dict(
        id="S337", title="ابن العديم، قلعة Zour في ترجمة طبعة أخبار حلب",
        url=ADIM, direct=ADIM_PAGE, type="book", kind="طبعة وترجمة",
        detail="Recueil des historiens des croisades، Historiens orientaux، ج٣، ١٨٨٤، ص٦٢٢، الورقة الرقمية ٦٣٨.",
        access="الطبعة الرقمية والتفريغ لدى الحافظ", available="قُرئت فقرة الترجمة الفرنسية في ص٦٢٢.",
        accessCode="read", statusDate=date, checkScope="الرسم Zour في الترجمة. مقابلة الرسم العربي بالمخطوط قيد البحث.",
        workKey="S337", sharedAccess=None, relatedClaims=["C325"], relatedGaps=["G15"],
        relatedPlaces=["L25", "L09"], relatedEvents=["T265"],
    ))
    data["sources"][start:] = sorted(data["sources"][start:], key=lambda source: source["id"])
    add_appointments(data)
    add_evidence_and_comparisons(data)
    sort_timeline(data)
    apply_gap_reviews(data, Path("objects-maps-and-appointments-reviews.json"))


def add_appointments(data):
    for key, archive_id, name, code, period, hijri, detail, ref in [
        ("R55", "dh-mkt-1297-31", "تبادل إدارة أريحا والريحانية", "BOA DH.MKT 1297/31",
         "١٨ أيلول ١٩٠٨م", "٢١ شعبان ١٣٢٦هـ", TRANSFER, "S333"),
        ("R56", "i-duit-45-108", "انتقال نافع أفندي من أريحا إلى الريحانية", "BOA İ.DUİT 45/108",
         "٧ آب ١٩١٧م", "١٨ شوال ١٣٣٥هـ", NAFI, "S334"),
    ]:
        data["archives"].append(dict(
            id=archive_id, number=code, year=period, hijri=hijri, page="إحالة أيدن إفه، الملف ص١٩",
            description=detail, level="indirect", refs=ref, gap="G06", originalReviewed=False,
        ))
        data["lateRecords"].append(dict(
            id=key, kind="appointment", title=name, period=period, locator=code, url=EFE + "#page=19",
            detail=detail, limit="نُقل مضمون التعيين من الدراسة. صورة الوثيقة قيد البحث.",
            refs=ref, state="text",
        ))
    records = {record["id"]: record for record in data["lateRecords"]}
    for key, parent, name, latin, role, note in [
        ("P88", "R55", "إبراهيم أدهم أفندي", "İbrahim Edhem Efendi", "مدير أريحا الوارد من الريحانية",
         "تعيّن دخوله في مبادلة مع موظف يحمل الاسم نفسه."),
        ("P89", "R55", "إبراهيم أدهم أفندي", "İbrahim Edhem Efendi", "مدير أريحا المنتقل إلى الريحانية",
         "تعيّن خروجه في مبادلة مع موظف يحمل الاسم نفسه."),
        ("P90", "R56", "نافع أفندي", "Nâfi Efendi", "مدير أريحا المنتقل إلى الريحانية",
         "تصفه الدراسة بأنه من خريجي المدرسة الملكية."),
    ]:
        record = records[parent]
        data["latePeople"].append(dict(
            id=key, record=parent, name=name, latin=latin, role=role, scope="ناحية أريحا",
            note=note, period=record["period"], locator=record["locator"], refs=record["refs"],
            kind=record["kind"], state=record["state"],
        ))


def add_evidence_and_comparisons(data):
    data["comparisons"].extend([
        dict(id="W56", title="عين لاروز بين الرسم التاريخي وتعيين Russa",
             question="ما الرسم المقروء في الخريطة، وما مستند المقابلة مع اسم القلعة؟",
             finding=MAP_READING + " " + RUSSA,
             direct={"S331": HAMA_MAP, "S325": DESCHAMPS + "#page=101", "S335": DESCHAMPS + "#page=117",
                     "S337": ADIM_PAGE},
             links=[("evidence.html#D85", "موضع الاسم في لوحة ١٩٤٣"),
                    ("archive-access.html#A34", "أرقام الأوراق وأماكن حفظها")],
             sides=[
                 ("S331", "لوحة اللاذقية–حماة، غرب البارة", "قراءة الخريطة",
                  "Aïn el Aarouss جنوب جوزف.", "المقياس ١:٢٠٠٬٠٠٠."),
                 ("S325", "ديشان، ص٨٧", "إحالة إلى خريطة ١٩٣٤",
                  "Ain al-Arous بحسب ديشان.", "ورقة سنة ١٩٣٤ قيد التعيين."),
                 ("S335", "ديشان، ص١٠٣، حاشية ٤", "مقابلة صيغ في الأدبيات",
                  "أوردت الطبعة «زور»، واقترح ديرنبورغ Allarouz.", "مطابقة اسم القلعة بموضعها اقتراح بحثي."),
                 ("S337", "خبر ابن العديم في طبعة ١٨٨٤، ص٦٢٢", "ترجمة فرنسية منشورة",
                  "تضع الترجمة قلعة Zour غرب البارة.", "القراءة العربية تحتاج إلى شاهد مخطوط."),
             ]),
        dict(id="W57", title="رسم أشنان وإحالاته في دفاتر حلب",
             question="كيف يُتتبّع الاسم بين قيد القرية وقيد المزرعة؟", finding=USNAN,
             direct={"S330": TD397 + "#page=351", "S324": TD397 + "#page=352"},
             links=[("archive-access.html#A14", "أرقام الدفاتر وصفحاتها"),
                    ("witnesses.html#W55", "قيد مزرعة بسرفوث")],
             sides=[
                 ("S330", "تحرير ٣٩٧، ص٣٤٣، حاشية ١٠٤٠", "رأس قيد القرية",
                  "أشنان في خاص السلطان. الإحالة إلى تحرير ٩٣ ص٥٧٨.", "الصورة الأصلية لتحرير ٩٣ قيد البحث."),
                 ("S324", "تحرير ٣٩٧، ص٣٤٤، حاشية ١٠٤٨", "قرية في قيد المزرعة",
                  "انتاف بين القرى التي بيد أهلها مزرعة بسرفوث.", "يحيل الناشرون إلى ٤٥٤ ص٤١١ و٤٩٣ ص٤٧٧."),
             ]),
    ])
    for key, category, title, period, detail, refs, locator, url, state, limit in [
        ("D84", "printed-book", "نقشا كأس وصحن ريحا في طبعة النقوش",
         "القرن السادس الميلادي، تاريخ القطعتين", SILVER, "S327 S328 S329",
         "IGLS II، ص٣٧٧–٣٧٨، ٦٩٤ و٦٩٥", IGLS_OBJECTS, "linked-scan",
         "ترد رواية العثور في نهاية ص٣٧٧. صور القطعتين في بطاقتَي المتحف."),
        ("D85", "original-map", "عين لاروز على لوحة اللاذقية–حماة",
         "نيسان ١٩٤٣م", MAP_READING, "S331 S325 S332",
         "لوحة ١:٢٠٠٬٠٠٠، جنوب جوزف وغرب البارة", HAMA_MAP, "linked-scan",
         "يحدد الرسم موضع الاسم على اللوحة. تطابق الموقع الأثري يحتاج إلى قرائن أخرى."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, period=period, detail=detail, refs=refs, locator=locator,
            url=url, state=state, limit=limit, rights="رابط إلى الصورة المنشورة لدى الحافظ.",
        ))
    articles = {entry["id"]: entry for entry in data["articles"]}
    for key, detail, refs, target, label in [
        ("ancient", SILVER, "S327 S328 S329", "evidence.html#D84", "الكأس والصحن في طبعة النقوش"),
        ("medieval", RUSSA, "S335 S337 S325 S81", "witnesses.html#W56", "قراءة اسم القلعة عند ديشان"),
        ("ottoman", USNAN, "S330 S324 S27", "witnesses.html#W57", "أشنان وانتاف في دفاتر حلب"),
        ("ottoman", TRANSFER, "S333", "late-ottoman.html#R55", "تبادل إدارة الناحيتين سنة ١٩٠٨"),
        ("ottoman", NAFI, "S334", "late-ottoman.html#R56", "انتقال نافع أفندي سنة ١٩١٧"),
        ("modern", MAP_READING, "S331 S325 S332", "evidence.html#D85", "عين لاروز في لوحة ١٩٤٣"),
        ("contemporary", HEALTH_OPENING, "S336", "timeline.html#T266", "افتتاح مركز غسيل الكلى"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))
