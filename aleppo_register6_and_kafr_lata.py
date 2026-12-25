"""Two Aleppo court entries and dated views of Kafr Lata's monuments."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline

TABAN = "https://tezara.org/theses/405490"
REGISTER_TEXT = "https://www.scribd.com/document/1054644940/405490"
IGARASHI = "https://www.jstage.jst.go.jp/article/orient/54/0/54_23/_pdf#page=8"
AMIN_CATALOG = "https://catalogue.bnf.fr/ark:/12148/cb36600704j"
KAFR_REPORT = "https://hpi.tda-sy.org/public/uploads/reports/pdf/tx8xHZta66GNqNMquDCExbTLcZpiEZD97blLCdLD.pdf"
KAFR_PANORAMA = "https://commons.wikimedia.org/wiki/File:Syrie,_Jebel_Zawiye,_Kafr_Lata_(M%C3%A9diHAL_1858132).jpg"
KAFR_MINARET = "https://commons.wikimedia.org/wiki/File:Syrie,_Jebel_Zawiye,_Kafr_Lata_(M%C3%A9diHAL_1857822).jpg"

SURETY = (
    "في ترجمة تابان محمد سعيد للوثيقة ٤٧٨ من سجل محكمة حلب ٦، يسمّي القيد أحمد بن أبي بكر من قرية "
    "Kefer Late التابعة لأريحا. يذكر الشيخ إبراهيم في الكفالة، ويذكر كفالة السيد يحيى بن الشيخ أحمد "
    "له في الموضوع نفسه. تاريخ القيد ذو الحجة ٩٩٥هـ في الترجمة. يرجّح الرسم وذكر أريحا أن القرية "
    "هي كفرلاتا، وتلزم صورة الصفحة لمقابلة رسم الأسماء وتفاصيل التزامات الأطراف."
)
ORCHARD = (
    "تذكر ترجمة الوثيقة ٥٠٢ قيّمًا على وقف الحرمين في حلب باسم السيد حسيب الله بن السيد محمود، وخوجة "
    "منصور بن شاه قدري البغدادي، في خلاف على إيراد بستان قرأ المترجم اسمه Umra وتَبِع قضاء أريحا. "
    "يرد ٣٩٠ دينارًا للإيراد و٩٠ دينارًا محل الخلاف. يلزم الأصل لضبط رسم اسم البستان وتاريخ القيد "
    "وطبيعة حق الوقف وما انتهى إليه الخلاف."
)
AMIN_LOCATOR = (
    "يقابل ديسوكي إيغاراشي حجة المؤيد شيخ ٩٣٨ قديم بمدخل ٣٥٢ من «فهرست وثائق القاهرة» لمحمد محمد أمين "
    "الصادر سنة ١٩٨١. ويعيّن جوليان لوازو الأسطر ٤٣٠–٤٣٥ من الحجة لقرية Arbiḥā في أعمال حلب. "
    "يُستخدم ٣٥٢ للعثور على مدخل الحجة في الفهرس المطبوع، وتبقى صورة المدخل والأسطر الأصلية قيد الطلب."
)
FOUNTAIN = (
    "تنشر مبادرة حماية التراث في تقرير كفرلاتا المؤرخ في ١٩ حزيران ٢٠١٨ صورتين لعين القرية، تظهر فيهما "
    "الدعائم الدائرية والقبو المقوّس. وتقرأ دراسة النقش اليوناني ٦٨٤ تاريخ بناء منشأة العين في أيلول ٤٤٩م "
    "من النقل المنشور. تسمح الصور بمقابلة عناصر المبنى، وتحتاج الكتابة اليونانية وموضعها إلى تصوير قريب."
)
MOSQUE = (
    "تظهر في ص٥ من تقرير كفرلاتا كتابة مصوّرة فوق باب الجامع العمري تأمر بعمارة الجامع، ويظهر في آخرها "
    "تاريخ يفيد سنة ٦٩٤هـ. ويورد تفريغ التقرير اسم جمال الدين عمر بن حسين العجمي. "
    "ورد في متن التقرير أيضًا تأريخ مختلف. تعتمد البطاقة التاريخ المقروء في صورة اللوحة، وتبقى أصالة "
    "اللوحة في موضعها، ومراحل بناء الجامع والمئذنة، بحاجة إلى دراسة مستقلة."
)
OLD_PHOTOS = (
    "تظهر المئذنة المربعة وتجمع البيوت في منظر كفرلاتا المفهرس بسنة ١٩٤٠ لدى المعهد الفرنسي للشرق "
    "الأدنى. وتُظهر لقطة مفهرسة بسنة ١٩٦٣ المئذنة من الممر الحجري مع شواهد قبور قريبة. "
    "تتيح اللقطتان مقابلة هيئة المئذنة وموقعها في النسيج العمراني بزوايا التصوير المختلفة."
)
SURVEY = (
    "وثّق تقرير كفرلاتا المؤرخ في ١٩ حزيران ٢٠١٨ هيئة العين والجامع العمري في صور منفصلة، وخصّص صورًا "
    "لبقايا البناء في موقع يسمّيه خراب كفرلاتا. تفيد اللقطات في تحديد المعالم المراد مقابلتها وإعادة تصويرها."
)

SOURCES = [
    ("S229", "ترجمة سجل محكمة حلب ٦، وثيقتا الكفالة وبستان أريحا", TABAN, REGISTER_TEXT, "study",
     "تابان محمد سعيد، جامعة غازي عنتاب، شباط ٢٠١٥، الرسالة ٤٠٥٤٩٠. سجل ٦، ص١٠١ الوثيقة ٤٧٨، وص١٠٦ الوثيقة ٥٠٢.",
     "قوبلت ترجمة القيدين وعنوانا صفحتي السجل في النص المتاح. تُطلب الصفحتان للتحقق من الرسم الأصلي.",
     "S229", "C224 C225", "G03 G04 G06 G14 G15", "L01 L03", "T175 T176"),
    ("S230", "ديسوكي إيغاراشي، مطابقة حجة المؤيد ٩٣٨ بمدخل الفهرس ٣٥٢", IGARASHI, IGARASHI, "study",
     "ORIENT، المجلد ٥٤، ٢٠١٩، ص٢٣–٣٩، الحاشية ٤. ويكرر المطابقة في الحاشية ١١.",
     "قُرئت إحالة ٩٣٨ قديم لدى وزارة الأوقاف إلى مدخل أمين رقم ٣٥٢. يُطلب المدخل من الفهرس المصوّر.",
     "S230", "C226", "G07", "L01", "T170"),
    ("S231", "فهرست وثائق القاهرة لمحمد محمد أمين، بطاقة المكتبة الوطنية الفرنسية", AMIN_CATALOG, AMIN_CATALOG, "catalog",
     "المعهد الفرنسي للآثار الشرقية، القاهرة، ١٩٨١، فهرست وثائق القاهرة حتى نهاية عصر سلاطين المماليك.",
     "قوبلت بيانات الطبعة وعنوانها. رقم ٣٥٢ من إحالة إيغاراشي إلى الفهرس.",
     "S231", "C226", "G07", "L01", "T170"),
    ("S232", "مبادرة حماية التراث، صور عين كفرلاتا والجامع العمري", KAFR_REPORT, KAFR_REPORT + "#page=5", "reference",
     "تقرير قرية كفرلاتا، ١٩ حزيران ٢٠١٨. العين ص٣، الجامع وكتابته ص٤–٥، وموقع الخراب ص٦–٩.",
     "قوبلت صور العين والجامع وصورة اللوحة فوق الباب. يظهر تاريخ ٦٩٤هـ في الكتابة المنقولة والمصوّرة.",
     "S232", "C227 C228 C230", "G10 G15", "L03", "T177 T179"),
    ("S233", "المعهد الفرنسي للشرق الأدنى، منظر كفرلاتا العام", KAFR_PANORAMA, KAFR_PANORAMA, "reference",
     "MédiHAL 00487562، صورة IFPO 15448، مفهرسة بسنة ١٩٤٠.",
     "قوبلت تفاصيل الصورة، وفيها البيوت والمئذنة ضمن مشهد البلدة.",
     "S233", "C229", "G10 G15", "L03", "T178"),
    ("S234", "المعهد الفرنسي للشرق الأدنى، مئذنة كفرلاتا من الممر الحجري", KAFR_MINARET, KAFR_MINARET, "reference",
     "MédiHAL 01857822، صورة IFPO 15841، مفهرسة بسنة ١٩٦٣.",
     "قوبلت الصورة وفيها المئذنة وشواهد قبور من زاوية الممر.",
     "S234", "C229", "G10 G15", "L03", "T178"),
]

CLAIMS = [
    ("C224", "الكفالات والأسماء", "ذو الحجة ٩٩٥هـ / ١٥٨٧م", "كفرلاتا في قيد كفالة بمحكمة حلب", SURETY,
     "indirect", "S229 S27 S67"),
    ("C225", "الأوقاف وإيراد البساتين", "القيد ٥٠٢ في سجل حلب ٦", "نزاع على محصول بستان يتبع قضاء أريحا", ORCHARD,
     "indirect", "S229"),
    ("C226", "فهرسة الأوقاف", "٨٢٣هـ / ١٤٢٠م، سنة الحجة", "رقم حجة المؤيد شيخ في فهرست وثائق القاهرة", AMIN_LOCATOR,
     "indirect", "S230 S231 S224"),
    ("C227", "منشآت المياه", "٤٤٩م بحسب قراءة النقش؛ تقرير ٢٠١٨", "مقابلة وصف منشأة عين كفرلاتا بصورتين", FOUNTAIN,
     "verified", "S232 S113 S84"),
    ("C228", "نقوش العمارة", "٦٩٤هـ / ١٢٩٤–١٢٩٥م في الكتابة المصوّرة", "كتابة العمارة في جامع كفرلاتا العمري", MOSQUE,
     "verified", "S232"),
    ("C229", "صور عمرانية", "١٩٤٠ و١٩٦٣م بحسب فهرسة الصورتين", "كفرلاتا والمئذنة في صورتين من الأرشيف", OLD_PHOTOS,
     "verified", "S233 S234 S133"),
    ("C230", "رصد حالة المعالم", "١٩ حزيران ٢٠١٨م، تاريخ التقرير", "توثيق عين كفرلاتا وجامعها وموقع الخراب", SURVEY,
     "verified", "S232"),
]


def add_aleppo_register6_and_kafr_lata(data, date):
    for key, title, url, direct, kind, detail, check, work, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق", detail=detail,
            access="نص أو صفحات مصوّرة منشورة", available=check, accessCode="read", statusDate=date, checkScope=check,
            workKey=work, sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend(CLAIMS)
    add_register_records(data)
    add_events_and_location_references(data)
    update_waqf_and_source_relations(data)
    add_comparisons_and_documents(data)
    update_articles(data)
    apply_gap_reviews(data, Path("aleppo-register6-and-kafr-lata-reviews.json"))
    gaps = {gap["id"]: gap for gap in data["gaps"]}
    for key, linked in [
        ("G03", "C224"), ("G04", "C224 C225"), ("G06", "C224 C225"), ("G07", "C226"),
        ("G10", "C227 C228 C229 C230"), ("G14", "C224 C225"), ("G15", "C224 C225 C227 C228 C229 C230"),
    ]:
        gaps[key]["claims"] += " " + linked
    gaps["G06"]["period"] = "١٥٨٤–١٩٠٨م"


def add_register_records(data):
    for key, period, title, locator, detail, limit in [
        ("R35", "ذو الحجة ٩٩٥هـ / ١٥٨٧م", "قيد كفالة يذكر قرية كفرلاتا التابعة لأريحا",
         "سجل حلب ٦، ص١٠١، الوثيقة ٤٧٨", SURETY,
         "يلزم الأصل لتعيين صلات كل طرف في الكفالة والتحقق من رسم اسم القرية. أبو بكر هنا اسم أب في هذا القيد."),
        ("R36", "أواخر القرن العاشر الهجري، نطاق هذا القسم من السجل", "خلاف على إيراد بستان في قضاء أريحا",
         "سجل حلب ٦، ص١٠٦، الوثيقة ٥٠٢", ORCHARD,
         "يبقى تاريخ الوثيقة نفسه في الأصل قيد التحقيق. الإيراد المذكور في الخلاف يخص البستان."),
    ]:
        data["lateRecords"].append(dict(
            id=key, period=period, kind="judicial", title=title, locator=locator, detail=detail,
            limit=limit, state="text", url=REGISTER_TEXT, refs="S229",
        ))
    for key, record, name, latin, role, scope, note in [
        ("P54", "R35", "أحمد بن أبي بكر", "Ahmed ibn-i Ebu Bekr", "مذكور في قيد كفالة",
         "Kefer Late التابعة لأريحا في الترجمة", "اسم الأب في القيد. يحتاج وصل أي اسم مماثل إلى قرائن أخرى."),
        ("P55", "R35", "الشيخ إبراهيم", "Şeyh İbrahim", "طرف في الكفالة",
         "سجل محكمة حلب", "اسم الأب والموطن يحتاجان إلى مقابلة الصفحة عند توافرها."),
        ("P56", "R35", "السيد يحيى بن الشيخ أحمد", "Seyyid Yahya ibn-i Şeyh Ahmed", "كفل الشيخ إبراهيم",
         "سجل محكمة حلب", "تنص الترجمة على اسم الأب والكفالة. الموطن بحاجة إلى شاهد."),
        ("P57", "R36", "السيد حسيب الله بن السيد محمود", "Seyyid Hasibullah ibn-i Seyyid Mahmud",
         "مسؤول عن وقف الحرمين في حلب بحسب الترجمة", "القيد يتعلق ببستان تابع لأريحا",
         "تحتاج الصيغة الوظيفية ورسم الاسم العربي إلى صورة الأصل."),
        ("P58", "R36", "خوجة منصور بن شاه قدري البغدادي", "Hoca Mansur ibn-i Şah Kadri Bağdadi",
         "طرف في نزاع على محصول", "القيد يتعلق ببستان تابع لأريحا",
         "النسبة كما نقلها المترجم. يحتاج الموطن إلى وثيقة مستقلة."),
    ]:
        entry = next(entry for entry in data["lateRecords"] if entry["id"] == record)
        data["latePeople"].append(dict(
            id=key, record=record, name=name, latin=latin, role=role, scope=scope, note=note,
            period=entry["period"], locator=entry["locator"], refs="S229", state="text", kind=entry["kind"],
        ))
    data["archives"].append(dict(
        id="halep-sicil6", year="أواخر القرن السادس عشر", hijri="٩٩٥هـ وما حولها في القسم المقروء",
        number="سجل محكمة حلب ٦", page="ص١٠١، وثيقة ٤٧٨؛ ص١٠٦، وثيقة ٥٠٢", description=SURETY + " " + ORCHARD,
        level="indirect", refs="S229", gap="G06", originalReviewed=False,
    ))


def add_events_and_location_references(data):
    claims = {claim[0]: claim for claim in CLAIMS}
    for key, era, claim, years, places, date_kind, gaps, archive in [
        ("T175", "early", "C224", (1587, 1587), "L01 L03", "الشهر المذكور في ترجمة القيد", "G03 G04 G06 G14 G15", "halep-sicil6"),
        ("T176", "early", "C225", None, "L01", "قسم السجل بحسب الترجمة، تاريخ القيد بحاجة إلى صورة", "G06 G14 G15", "halep-sicil6"),
        ("T177", "medieval", "C228", (1294, 1295), "L03", "سنة كتابة العمارة المصوّرة", "G10 G15", ""),
        ("T178", "modern", "C229", (1940, 1963), "L03", "سنتا الصورتين في الأرشيف", "G10 G15", ""),
        ("T179", "modern", "C230", (2018, 2018), "L03", "تاريخ التقرير", "G10 G15", ""),
    ]:
        _, topic, period, title, description, level, refs = claims[claim]
        data["timeline"].append(dict(
            id=key, era=era, topic=topic, period=period, title=title, description=description, level=level,
            refs=refs, claims=claim, gregorianRange=years, places=places, dateKind=date_kind, gaps=gaps, archive=archive,
        ))
    events = {item["id"]: item for item in data["timeline"]}
    events["T170"]["refs"] += " S230 S231"
    events["T170"]["claims"] += " C226"
    sort_timeline(data)
    places = {place["id"]: place for place in data["places"]}
    places["L01"]["refs"] += " S229 S230"
    places["L01"]["claims"] += " C224 C225 C226"
    places["L03"]["refs"] += " S229 S232 S233 S234"
    places["L03"]["claims"] += " C224 C227 C228 C229 C230"
    places["L03"]["aliases"] += " Kefer Late الجامع العمري عين كفرلاتا"


def update_waqf_and_source_relations(data):
    # Later pages and mirrors within the same edition are not independent witnesses.
    sources = {source["id"]: source for source in data["sources"]}
    sources["S114"]["workKey"] = "S217"
    sources["S155"]["workKey"] = "S217"
    sources["S114"]["direct"] = sources["S225"]["direct"]
    sources["S114"]["detail"] += " تقابلها ص٦٠١ من الجزء الأول في الطبعة المصوّرة."
    gap = next(gap for gap in data["gaps"] if gap["id"] == "G07")
    gap["known"] += " ويعيّن إيغاراشي المدخل ٣٥٢ لهذه الحجة في فهرست محمد محمد أمين."
    comparisons = {comparison["id"]: comparison for comparison in data["comparisons"]}
    comparisons["W16"]["sides"].insert(1, (
        "S230", "الحاشية ٤، فهرست أمين رقم ٣٥٢", "مطابقة رقم وثيقة بفهرس",
        "يطابق حجة المؤيد ٩٣٨ قديم مع مدخل ٣٥٢ في الفهرس المطبوع.",
        "يُطلب مدخل الفهرس وصورة الأسطر الأصلية وفق إحالة لوازو.",
    ))


def add_comparisons_and_documents(data):
    data["comparisons"].extend([
        dict(id="W38", title="أريحا في قيدَي كفالة وبستان من سجل محكمة حلب ٦",
             question="كيف تظهر القرية والبستان في قيدين قضائيين من السجل نفسه؟", finding=SURETY + " " + ORCHARD,
             links=[("late-ottoman.html#R35", "الكفالة وأسماء الأطراف"), ("late-ottoman.html#R36", "خلاف البستان"),
                    ("archive-access.html#A24", "طريقة طلب الصفحتين")],
             sides=[
                 ("S229", "سجل حلب ٦، ص١٠١، الوثيقة ٤٧٨", "ترجمة قيد كفالة",
                  "تسمي Kefer Late بين توابع أريحا، وتسمّي أحمد بن أبي بكر.", "تفاصيل الكفالة والضبط تحتاج إلى الأصل."),
                 ("S229", "سجل حلب ٦، ص١٠٦، الوثيقة ٥٠٢", "ترجمة قيد إيراد بستان",
                  "تسمي بستان Umra تابعًا لأريحا وفيه خلاف على الإيراد.", "تاريخ القيد ورسم البستان يحتاجان إلى الأصل."),
             ]),
        dict(id="W39", title="عين كفرلاتا بين قراءة النقش والتصوير الميداني", question="ما الذي توثّقه الصور وما الذي يُقرأ من النقش؟",
             finding=FOUNTAIN,
             links=[("map.html#L03", "موضع كفرلاتا"), ("evidence.html#D30", "صور العين")],
             sides=[
                 ("S113", "IGLS II، رقم ٦٨٤", "قراءة كتابة منشأة العين",
                  "يورد المدخل كتابة المنشأة، ومنها ما استُعمل في تأريخها إلى سنة ٤٤٩م.", "الصورة الحقلية للكتابة مطلوبة."),
                 ("S232", "التقرير، ص٣", "صور معمارية",
                  "تظهر الدعائم الدائرية والقبو في صورتين للعين.", "تحتاج قراءة الكتابة اليونانية إلى تصوير قريب."),
             ]),
        dict(id="W40", title="جامع كفرلاتا بين كتابة العمارة والصور المؤرخة",
             question="ما الذي يظهر في اللوحة وما الذي تضيفه مشاهد المئذنة؟", finding=MOSQUE + " " + OLD_PHOTOS,
             links=[("evidence.html#D29", "صورة لوحة العمارة"), ("timeline.html#T178", "تاريخ الصورتين")],
             sides=[
                 ("S232", "التقرير، ص٤–٥", "نقل كتابة وصورة للوحة",
                  "يظهر تاريخ ٦٩٤هـ في لوحة العمارة.", "اللوحة فوق الباب الحالي، وتأريخ مراحل البناء يحتاج إلى مقابلة."),
                 ("S233", "IFPO 15448، مفهرسة بسنة ١٩٤٠", "صورة عامة",
                  "تظهر المئذنة فوق نسيج البيوت.", "تاريخ الصورة من بطاقة الفهرس."),
                 ("S234", "IFPO 15841، مفهرسة بسنة ١٩٦٣", "صورة من الممر",
                  "تظهر المئذنة والقباب وشواهد قبور.", "تاريخ الصورة من بطاقة الفهرس."),
             ]),
    ])
    data["evidence"].extend([
        dict(id="D29", category="inscription-photo", period="٦٩٤هـ، تاريخ الكتابة",
             title="لوحة عمارة جامع كفرلاتا العمري", detail=MOSQUE, refs="S232",
             locator="تقرير كفرلاتا، ص٥، الصورة السفلى", url=KAFR_REPORT + "#page=5", state="linked-scan",
             limit="تحتاج مادة اللوحة وموضعها الأقدم إلى فحص ميداني.", rights="رابط تقرير الجهة المعدّة."),
        dict(id="D30", category="condition-report", period="١٩ حزيران ٢٠١٨م، تاريخ التقرير",
             title="صورتا منشأة عين كفرلاتا", detail=FOUNTAIN, refs="S232 S113 S84",
             locator="تقرير كفرلاتا، ص٣", url=KAFR_REPORT + "#page=3", state="linked-scan",
             limit="تظهر عمارة العين، وتبقى صورة الكتابة اليونانية القريبة مطلوبة.", rights="رابط تقرير الجهة المعدّة."),
    ])


def update_articles(data):
    articles = {article["id"]: article for article in data["articles"]}
    for key, paragraph, refs, href, label in [
        ("ancient", FOUNTAIN, "S232 S113 S84", "witnesses.html#W39", "عين كفرلاتا بين النقش والصورة"),
        ("medieval", MOSQUE, "S232", "timeline.html#T177", "كتابة عمارة جامع كفرلاتا"),
        ("medieval", AMIN_LOCATOR, "S230 S231 S224", "archive-access.html#A15", "مدخل حجة المؤيد في الفهرس"),
        ("ottoman", SURETY + " " + ORCHARD, "S229", "witnesses.html#W38", "قيدان من سجل محكمة حلب ٦"),
        ("modern", OLD_PHOTOS, "S233 S234 S133", "timeline.html#T178", "كفرلاتا في صور ١٩٤٠ و١٩٦٣"),
        ("contemporary", SURVEY, "S232", "timeline.html#T179", "تقرير معاينة كفرلاتا"),
    ]:
        article = articles[key]
        article["text"].append((paragraph, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((href, label))
