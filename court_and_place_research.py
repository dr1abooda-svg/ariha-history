"""Archival orders, the 1867 petition, and historical landscape evidence."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from late_ottoman import HESD, TDBB
from local_memory import sort_timeline

AHKAM = "https://hdl.handle.net/11508/25274"
AHKAM_TEXT = "https://www.academia.edu/130136069/1168_1171_TAR%C4%B0HL%C4%B0_2_NUMARALI_HALEP_AHK%C3%82M_DEFTER%C4%B0_101_200"
GUIDE = "https://www.devletarsivleri.gov.tr/yayinlar/45318a6a-b112-4d50-ac54-e820c07cde79.pdf#page=72"
GUIDE_CODES = "https://www.devletarsivleri.gov.tr/varliklar/dosyalar/eskisiteden/yayinlar/osmanli-arsivi-yayinlar/BA%C5%9EBAKANLIK%20OSMANLI%20AR%C5%9E%C4%B0V%20REHBER%C4%B0.pdf#page=520"
RUWEIHA = "https://journals.openedition.org/syria/1597"
AERIAL = "https://journals.openedition.org/syria/docannexe/image/1597/img-6.jpg"
KAFR_NAJD = "https://ablibrary.net/book_content/b/9980/91?lang=ar"
MOSQUE_REPORT = "https://news.snhr.org/2020/10/28/damages-mosque-ariha-city-idlib-suburbs-due-syrian-regime-bombing-october-27/"

LEVIES = (
    "في أواخر محرّم ١١٦٩هـ، وُجّه حكم إلى قاضيَي حلب وأريحا بعد شكوى من أهالي ثلاث قرى ترد في النقل بصيغ "
    "Gözin وNesnikon وYetudem. قال الشاكون إنهم دفعوا الأعشار والعوارض وسائر المستحقات، وطُولبوا فوقها "
    "بمؤن وحبوب ورسوم أخرى. ذكروا أمرًا سابقًا من عهد السلطان محمود الأول وطلبوا تجديده. يوجّه القيد إلى العمل بموجب القانون."
)
LOAN = (
    "يسمّي الحكم قرية Katra تابعة لقضاء أريحا. ذكر هاشم، متولي وقف قلعة Marlık، أن الأهالي طلبوا ١٬٨٠٠ قرش "
    "لإعمار القرية وشراء أبقار وبذور، وأنه دبّر القرض بلا مرابحة. أمر القيد بالنظر محليًا وتحصيل ما يثبت من الدين. "
    "وفي أعلى النقل حاشية مستقلة تؤرّخ إحالة إلى النظر المحلي في أواخر شوال ١١٧٥هـ."
)
REGISTER = (
    "ينقل الحكم ١٩١ إحالةً من هامشه إلى دفاتر الموقوفات في الخزانة وإلى تحرير حسن أفندي سنة ١٠٨٩هـ. "
    "ويورد ٣٦١ نفرًا في فئة مرتبطة بخدمة المنزل، و٢٠ وحدة عوارض، وفي القصبة سباهيين وأربعة إنكشاريين "
    "منهم الحاج حسن باشه بن أبي بكر. بقي تعيين تحرير حسن أفندي ومقابلته بدفتر MAD 678 ص٣٠٤–٣١١ مطلوبًا."
)
PETITION = (
    "في عريضة ٣ ذي القعدة ١٢٨٣هـ، وصف الأهالي صعوبة مراجعة إدلب بعد إلغاء المدير والنائب المحليين، "
    "وذكروا شؤون الديون والبيع وقساطل الوقف. تظهر في صورة العريضة خمسة صفوف من الأختام. "
    "أحال محمد رفيق الطلب في ٢ حزيران ١٨٦٧ إلى الصدارة، وطلبت مراسلة ٤ حزيران التحقيق ورفع النتيجة. "
    "تذكر سالنامة ١٢٨٥هـ مديرًا لناحية أريحا، وتبقى وثيقة القرار وتاريخ استئناف القضاء المحلي بحاجة إلى تعيين."
)
FIELDS = (
    "تتبّع مأمون عبد الكريم والبعثة السورية الفرنسية بقايا جدران مستقيمة تحدّ قطعًا زراعية حول الرويحة وجرادة. "
    "يمتد أحد مسارات الشبكة المرسومة نحو خمسة كيلومترات من شرقي جرادة إلى الرويحة. يقابل المقال الصور الجوية "
    "بالمعاينة والرفع الطبوغرافي، ويبحث تأريخ شبكة الحقول القديمة."
)
AERIAL_FINDING = (
    "ينشر مأمون عبد الكريم صورة جوية للرويحة وجرادة التقطتها المصلحة الجغرافية للجيش الفرنسي سنة ١٩٤٥. "
    "استخدمتها البعثة مع الخرائط السورية ومسح ميداني وصور ٢٠٠٢–٢٠٠٣ لتتبّع بقايا حدود الحقول وتغيّر المشهد."
)
WELL = (
    "يذكر سبط ابن العجمي كفر نجد في جبل السماق، ويضع بئرها غربي القرية، ويذكر سيلان مائها على السطح في بعض السنين. "
    "وتظهر كفر نجد في خريطة ناحية مركز أريحا الحديثة. بقي موضع البئر وتعيين صلتها بالمنشآت القائمة مطلوبين."
)
DAMAGE = (
    "ذكرت الشبكة السورية لحقوق الإنسان في خبر عن ٢٧ تشرين الأول ٢٠٢٠ تضرر جزء من سقف الجامع الكبير "
    "في أريحا وأثاثه. ويذكر مسح معماري منشور سنة ٢٠٢٢ ضررًا في الواجهة الشمالية. تتعلق الإفادتان بعناصر مختلفة من المبنى."
)

SOURCES = [
    ("S152", "Ü. Özdemir، تحقيق الصفحات ١٠١–٢٠٠ من دفتر أحكام حلب الثاني", AHKAM, AHKAM_TEXT, "study",
     "رسالة ماجستير، جامعة فرات، ٢٠٢٤، رقم 903027. الحكم ١ من ص١٣٠، والحكم ٣ من ص١٦٠. الأخير في ص١٠٩ من التفريغ.",
     "قُرئ نص الحكمين والحاشية في التفريغ المتاح. صفحة الجامعة للفهرس، وموقع Academia لقراءة النص.",
     "C144 C145", "G06 G15", "L01", "T108 T109 T110"),
    ("S153", "الأرشيف العثماني، دليل سلسلة دفاتر أحكام حلب", GUIDE, GUIDE_CODES, "catalog",
     "Osmanlı Arşivi Rehberi، ١٩٩٢، ص٤٨، الملف ص٧٢. ورمز السلسلة في جدول الرموز بدليل الأرشيف اللاحق، الملف ص٥٢٠.",
     "تضع قائمة أحكام حلب الدفتر ٢ في فترة ١٧٥١–١٧٦٢. يثبت جدول الرموز A.DVNS.AHK.HL.d. موضعا الحكمين من التحقيق الأكاديمي.",
     "C144 C145", "G06 G15", "L01", "T108 T109"),
    ("S154", "مأمون عبد الكريم، الحقول القديمة حول الرويحة وجرادة", RUWEIHA, RUWEIHA + "#tocto2n1", "study",
     "Syria، المجلد ٨٩، ٢٠١٢، ص١٩٥–٢١١، الفقرات ٥ و٢٧–٣١، والأشكال ٦–١١. DOI 10.4000/syria.1597.",
     "قُرئ وصف الرفع الطبوغرافي والصور الجوية. الشكل ٦ صورة تعود إلى ١٩٤٥ للرويحة وجرادة.",
     "C148 C149", "G15", "L14", "T112 T113"),
    ("S155", "سبط ابن العجمي، ذكر بئر كفر نجد", KAFR_NAJD, KAFR_NAJD, "reference",
     "كنوز الذهب في تاريخ حلب، ج١ ص٩١، تحقيق شوقي شعث وفالح البكور، دار القلم العربي.",
     "قُرئ الموضع من النص المنشور. يحدد المؤلف موقع البئر بالاتجاه النسبي إلى القرية.",
     "C150", "G10 G15", "L33", "T114"),
    ("S156", "الشبكة السورية لحقوق الإنسان، أضرار الجامع الكبير بأريحا", MOSQUE_REPORT, MOSQUE_REPORT, "reference",
     "خبر منشور في ٢٨ تشرين الأول ٢٠٢٠ عن أضرار ٢٧ تشرين الأول في وسط أريحا بإدلب.",
     "يذكر الخبر ضررًا في السقف والأثاث. يخص الوصف حادثة ذلك اليوم بحسب الجهة الناشرة.",
     "C151", "G10 G15", "L31", "T115"),
]

CLAIMS = [
    ("C144", "القضاء والجباية", "أواخر محرّم ١١٦٩هـ / خريف ١٧٥٥م", "شكوى جباية موجهة إلى قاضيَي حلب وأريحا", LEVIES, "S152 S153"),
    ("C145", "القضاء والوقف", "أواخر ذي القعدة ١١٦٩هـ، وحاشية أواخر شوال ١١٧٥هـ", "مطالبة بدين قرية Katra في قضاء أريحا", LOAN, "S152 S153"),
    ("C146", "الجباية وفئات القيد", "١٠٨٩هـ / ١٦٧٨–١٦٧٩م، بإحالة في حكم سنة ١٧٢٤", "تحرير حسن أفندي في هامش الحكم ١٩١", REGISTER, "S38 S07"),
    ("C147", "القضاء والإدارة", "١٢٨٣–١٢٨٥هـ / ١٨٦٧–١٨٦٩م", "عريضة أريحا ومسار إحالتها", PETITION, "S39 S88"),
    ("C148", "الآثار والزراعة", "العصور القديمة بحسب الدراسة", "بقايا منظومة الحقول حول الرويحة وجرادة", FIELDS, "S154 S26"),
    ("C149", "التصوير الجوي", "١٩٤٥م", "صورة جوية للرويحة وجرادة", AERIAL_FINDING, "S154"),
    ("C150", "المياه والجغرافيا", "القرن التاسع الهجري، زمن المؤلف", "بئر كفر نجد في كنوز الذهب", WELL, "S155 S131"),
    ("C151", "توثيق المباني", "٢٧ تشرين الأول ٢٠٢٠م", "أضرار الجامع الكبير في أريحا في خبر معاصر", DAMAGE, "S156 S142"),
]


def add_court_and_place_research(data, date):
    for key, title, url, direct, source_type, detail, scope, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=detail, type=source_type,
            kind="شاهد موثّق", access="نص أو فهرس منشور لدى الجهة المرتبطة", available=scope,
            accessCode="read", statusDate=date, checkScope=scope, workKey=key, sharedAccess=None,
            relatedClaims=claims.split(), relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    data["claims"].extend((key, topic, period, title, finding, "verified", refs)
                          for key, topic, period, title, finding, refs in CLAIMS)
    sources = {item["id"]: item for item in data["sources"]}
    sources["S38"]["relatedClaims"].append("C146")
    sources["S38"]["relatedEvents"].append("T111")
    sources["S07"]["relatedClaims"].append("C146")
    sources["S39"].update(
        available="تتيح طبعة الناشر نقل الوثيقتين وصور المراسلات والعريضة مع الأختام.",
        checkScope="فُحصت صور الصفحات ٤٧٠ و٤٧٢ و٤٧٤ من الملف مع النقل المطبوع. الأسماء السبعة من نقل الطبعة وتبقى الأختام بحاجة إلى قراءة مستقلة.",
    )
    sources["S39"]["relatedClaims"].append("C147")
    sources["S39"]["relatedEvents"].append("T34")
    sources["S88"]["relatedClaims"].append("C147")
    sources["S131"]["relatedPlaces"].append("L33")
    update_archival_records(data)
    add_place_evidence_and_events(data)
    add_comparisons(data)
    update_articles_and_gaps(data)


def update_archival_records(data):
    data["lateRecords"].extend([
        dict(id="R18", kind="orders", period="أواخر محرّم ١١٦٩هـ / خريف ١٧٥٥م", title="شكوى جباية إلى قاضيَي حلب وأريحا",
             locator="A.DVNS.AHK.HL.d 2، ص١٣٠، الحكم ١", refs="S152 S153", state="text", detail=LEVIES,
             limit="ترد خانات الأسماء فارغة في التفريغ. تحتاج كتابة القرى وتعيين مواقعها ونتيجة التنفيذ إلى الأصل وشواهد إضافية.", url=AHKAM_TEXT),
        dict(id="R19", kind="orders", period="١١٦٩هـ / ١٧٥٦م، وحاشية ١١٧٥هـ / ١٧٦٢م", title="مطالبة بقرض إعمار في قضاء أريحا",
             locator="A.DVNS.AHK.HL.d 2، ص١٦٠، الحكم ٣، التفريغ ص١٠٩", refs="S152 S153", state="text", detail=LOAN,
             limit="سنة القرض ناقصة في التفريغ. القبض والموقع الحديث للقرية ونطاق الوقف تحتاج كلّها إلى شواهد إضافية.", url=AHKAM_TEXT),
    ])
    records = {item["id"]: item for item in data["lateRecords"]}
    records["R01"]["detail"] += " " + REGISTER
    records["R04"].update(detail="تطلب مراسلة ١ صفر ١٢٨٤هـ من جهة حلب التحقيق في وضع أريحا ورفع النتيجة.",
                          limit="قوبل النقل بالصورة في طبعة الناشر. يلزم تعيين جواب التحقيق والقرار اللاحق.", url=TDBB + "#page=470")
    records["R05"].update(detail=PETITION, url=TDBB + "#page=472",
                          limit="الصور في الطبعة تؤكد تعدد الأختام. الأسماء السبعة استخرجها محررو الطبعة. تُطلب صورة أوضح لقراءة الأختام ومقابلة الأسماء.")
    data["latePeople"].append(dict(id="P28", name="هاشم", latin="Haşim", period="١١٦٩هـ / ١٧٥٦م", record="R19",
                                  role="متولي وقف قلعة Marlık بحسب الحكم", scope="ورد في مطالبة تخص قرية Katra بقضاء أريحا",
                                  note="ذكر وظيفي في التفريغ المنشور. موضع إقامته ونسبه يحتاجان إلى شواهد أخرى.",
                                  refs="S152", locator=records["R19"]["locator"], state="text", kind="orders"))
    data["archives"].append(dict(
        id="halep-ahkam-2", year="١٧٥٥–١٧٥٦م، وحاشية ١٧٦٢م", hijri="١١٦٩هـ و١١٧٥هـ", number="A.DVNS.AHK.HL.d 2",
        page="ص١٣٠ حكم ١، وص١٦٠ حكم ٣", description="حكمان من سلسلة أحكام حلب يذكران أريحا. أتيح نصهما في تفريغ أكاديمي.",
        level="verified", refs="S152 S153", gap="G06", originalReviewed=False,
    ))
    archives = {item["id"]: item for item in data["archives"]}
    for key, page in (("mvl1060-8", "٤٧٠"), ("mvl1060-9", "٤٧٢ و٤٧٤")):
        archives[key]["page"] += "؛ الصور في الملف ص" + page
        archives[key]["originalReviewed"] = True
    archives["mad678"]["description"] += " ص٣٠٤–٣١١ موضع للمقابلة مع إحالة تحرير حسن أفندي، سنة ١٠٨٩هـ، في الحكم ١٩١."


def add_place_evidence_and_events(data):
    data["places"].append(dict(
        id="L33", name="كفر نجد وبئرها في النص الوسيط", lat=None, lon=None, kind="context", coordSource="", coordURL="",
        period="القرن التاسع الهجري وموضع القرية على الخريطة الحديثة", description=WELL,
        refs="S155 S131", claims="C150", gaps="G10 G15", aliases="كفرنجد Kafr Najd Kafr Najed",
        state="verified", coordState="غربي القرية في وصف سبط ابن العجمي",
    ))
    for key, description, refs, claims in [
        ("L14", FIELDS, "S154", "C148 C149"), ("L31", DAMAGE, "S156", "C151"),
        ("L01", "تذكر أحكام حلب قاضي أريحا في ١٧٥٥ وقضاءها في ١٧٥٦.", "S152 S153", "C144 C145 C147"),
    ]:
        place = next(item for item in data["places"] if item["id"] == key)
        place["description"] += " " + description
        place["refs"] += " " + refs
        place["claims"] += " " + claims
    data["evidenceCategories"]["aerial-photo"] = "صورة جوية تاريخية"
    data["evidence"].extend([
        dict(id="D17", category="aerial-photo", period="١٩٤٥م", title="الرويحة وجرادة في صورة جوية سنة ١٩٤٥",
             detail=AERIAL_FINDING, refs="S154", locator="الشكل ٦، الفقرة ٢٧ في مقال Syria", url=AERIAL, state="linked-scan",
             limit="تاريخ الصورة من بيان الشكل. تعيين حدود الحقول يستند أيضًا إلى الخرائط والرفع الميداني.",
             rights="رابط لعرض صورة قوات المشرق الفرنسية ضمن مقال الدورية لدى الناشر."),
        dict(id="D18", category="manuscript", period="٣ ذو القعدة ١٢٨٣هـ، تاريخ العريضة", title="صورة عريضة أهالي أريحا وأختامها",
             detail=PETITION, refs="S39 S88", locator="MVL 1060/9، ص٤٧١ من الطبعة، ص٤٧٢ من ملف الناشر",
             url=TDBB + "#page=472", state="linked-scan",
             limit="صورة مطبوعة للعريضة. تُطلب نسخة عالية الدقة لقراءة الأختام. يحمل التعليق أسفل الصورة تاريخ المراسلة.",
             rights="رابط إلى صورة الوثيقة في طبعة TDBB لدى الناشر."),
    ])
    events = data["timeline"]
    petition_event = next(event for event in events if event["id"] == "T34")
    petition_event.update(description=PETITION, refs="S39 S88", claims="C53 C147")
    for key, era, before, period, years, title, description, refs, claims, places, gaps, topic, date_kind, archive in [
        ("T108", "late", "T102", "أواخر محرّم ١١٦٩هـ / ١٧٥٥م", (1755, 1755), "أمر بشأن جباية ثلاث قرى", LEVIES,
         "S152 S153", "C144", "L01", "G06 G15", "القضاء والجباية", "تاريخ الحكم في التفريغ", "halep-ahkam-2"),
        ("T109", "late", "T102", "أواخر ذي القعدة ١١٦٩هـ / ١٧٥٦م", (1756, 1756), "قرض لإعمار قرية تتبع قضاء أريحا", LOAN,
         "S152 S153", "C145", "L01", "G06 G15", "القضاء والوقف", "تاريخ الحكم في التفريغ", "halep-ahkam-2"),
        ("T110", "late", "T102", "أواخر شوال ١١٧٥هـ / ١٧٦٢م", (1762, 1762), "حاشية إحالة في ملف قرض Katra",
         "تؤرّخ الحاشية إحالة للنظر في المطالبة محليًا وفق الملاحظة الهامشية.",
         "S152", "C145", "L01", "G06", "القضاء", "تاريخ الحاشية في التفريغ", "halep-ahkam-2"),
        ("T111", "late", "T32", "١٠٨٩هـ / ١٦٧٨–١٦٧٩م", (1678, 1679), "إحالة الحكم ١٩١ إلى تحرير حسن أفندي", REGISTER,
         "S38 S07", "C146", "L01", "G14 G17", "الجباية", "سنة التحرير في الإحالة الرجعية", "hesd191"),
        ("T112", "ancient", "T04", "العصور القديمة بحسب الدراسة", None, "آثار تقسيم الحقول بين الرويحة وجرادة", FIELDS,
         "S154", "C148", "L14", "G15", "الآثار والزراعة", "تأريخ عام للشواهد حسب الدراسة", ""),
        ("T113", "modern", None, "١٩٤٥م", (1945, 1945), "صورة جوية للرويحة وجرادة", AERIAL_FINDING,
         "S154", "C149", "L14", "G15", "الصور الجوية", "سنة الصورة بحسب بيانها", ""),
        ("T114", "medieval", "T06", "القرن التاسع الهجري / القرن الخامس عشر الميلادي", (1401, 1500), "ذكر بئر كفر نجد", WELL,
         "S155 S131", "C150", "L33", "G10 G15", "المياه", "زمن المؤلف، والواقعة بلا يوم محدد", ""),
        ("T115", "modern", None, "٢٧ تشرين الأول ٢٠٢٠م", (2020, 2020), "خبر عن أضرار الجامع الكبير في أريحا", DAMAGE,
         "S156 S142", "C151", "L31", "G10 G15", "التراث العمراني", "تاريخ الحادثة بحسب الرصد المنشور", ""),
    ]:
        index = next((i for i, item in enumerate(events) if item["id"] == before), len(events))
        events.insert(index, dict(id=key, era=era, period=period, gregorianRange=years, title=title, description=description,
                                  refs=refs, claims=claims, places=places, gaps=gaps, topic=topic,
                                  dateKind=date_kind, level="verified", archive=archive))
    sort_timeline(data)


def add_comparisons(data):
    data["comparisons"].extend([
        dict(id="W20", title="تحرير ١٠٨٩هـ في الحكم ١٩١ وفهرس دفتر العوارض",
             question="ماذا تعيّن من تحرير حسن أفندي، وأين يبدأ طلب الأصل؟", finding=REGISTER,
             links=[("late-ottoman.html#R01", "الأمر السلطاني"), ("archives.html#mad678", "دفتر العوارض"),
                    ("research.html#G14", "مقابلة الفئات في الأصل")],
             sides=[("S38", "الأصل ص١١١، الحكم ١٩١؛ النقل ص٦٨–٦٩", "تفريغ الأمر وحاشيته",
                     "تعين الحاشية التحرير وسنته وذكر الحاج حسن بين أربعة إنكشاريين.", "الأعداد مقيدة بالفئات التي تسميها الحاشية."),
                    ("S07", "فهرس MAD 678، قيد البلدة ص٣٠٤–٣١١", "فهرس نشر رسمي",
                     "يعين موضع قيد أريحا في دفتر تبدأ فترته من ١٠٨٩هـ.", "تحتاج مطابقة الدفتر مع التحرير المشار إليه إلى الصور.")]),
        dict(id="W21", title="من عريضة أريحا سنة ١٨٦٧ إلى السالنامة التالية",
             question="ما الذي طلبه الأهالي، وما الخطوات المثبتة في المراسلات؟", finding=PETITION,
             direct={"S39": TDBB + "#page=472"},
             links=[("evidence.html#D18", "صورة العريضة"), ("late-ottoman.html#R04", "مراسلة التحقيق"),
                    ("archive-access.html#A08", "صفحات الصور الثلاث")],
             sides=[("S39", "MVL 1060/9 وMVL 1060/8؛ الملف ص٤٦٩–٤٧٤", "صور عريضة ومراسلتين",
                     "يذكر الأهالي إلغاء المدير والنائب، ثم تسجل المراسلات إحالة الطلب وطلب التحقيق.", "يبقى جواب التحقيق والقرار النهائي مطلوبين."),
                    ("S88", "سالنامة ١٢٨٥هـ ص٤٧؛ الملف ص٤٨", "نشرة رسمية مصورة",
                     "يوثق الجدول مديرًا لناحية أريحا ضمن قضاء إدلب.", "يخص النص الإدارة في سنة النشرة؛ تعيين مسار القضاء يحتاج وثيقة أخرى.")]),
    ])


def update_articles_and_gaps(data):
    articles = {item["id"]: item for item in data["articles"]}
    for key, paragraphs, href, label in [
        ("ancient", [(FIELDS, "S154 S26")], "map.html#L14", "حقول الرويحة وجرادة"),
        ("medieval", [(WELL, "S155 S131")], "map.html#L33", "بئر كفر نجد"),
        ("ottoman", [(LEVIES, "S152"), (LOAN, "S152"), (PETITION, "S39 S88")], "archive-access.html#A16", "دفتر أحكام حلب الثاني"),
        ("modern", [(AERIAL_FINDING, "S154")], "evidence.html#D17", "الصورة الجوية لسنة ١٩٤٥"),
        ("contemporary", [(DAMAGE, "S156 S142")], "timeline.html#T115", "أضرار الجامع الكبير"),
    ]:
        article = articles[key]
        article["text"].extend(paragraphs)
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + [ref for _, refs in paragraphs for ref in refs.split()]))
        article["related"].append((href, label))

    gaps = {item["id"]: item for item in data["gaps"]}
    for key, refs, claims, known in [
        ("G04", "S39", "C147", "أُتيح موضع صورة عريضة ١٨٦٧ ذات الأختام."),
        ("G06", "S152 S153 S39 S88", "C144 C145 C147", "عُيّن حكمان في دفتر أحكام حلب ٢ وقوبلت صور ملف عريضة ١٨٦٧."),
        ("G10", "S155 S156", "C150 C151", "وصف سبط ابن العجمي بئرًا غربي كفر نجد، وتوجد إفادتان عن أجزاء متضررة في الجامع الكبير."),
        ("G14", "S38 S07", "C146", "يعيّن هامش الحكم ١٩١ تحرير حسن أفندي وفئات القيد سنة ١٠٨٩هـ."),
        ("G15", "S152 S154 S155 S156", "C144 C145 C148 C149 C150 C151", "أضيفت صورة جوية من ١٩٤٥ وشواهد عن آثار الحقول والمياه والقضاء والجامع."),
        ("G17", "S38 S07", "C146", "يسمّي الهامش الحاج حسن ضمن قيد إنكشارية القصبة ويحدد سنة التحرير."),
    ]:
        gap = gaps[key]
        gap["known"] += " " + known
        gap["refs"] = " ".join(dict.fromkeys((gap["refs"] + " " + refs).split()))
        gap["claims"] += " " + claims
    gaps["G06"]["reason"] = "الأوامر والمراسلات تخص وقائع معينة. بقي تعيين سجل محلي متسلسل وجواب التحقيق في ملف ١٨٦٧."
    gaps["G06"]["next"] = "اطلب صور ص١٣٠ و١٦٠ من دفتر أحكام حلب ٢ وتابع جواب تحقيق ١٨٦٧. وافحص فهارس سجلات قضاء إدلب وحلب بحثًا عن قيود أريحا."
    gaps["G10"]["next"] += " عيّن بئر كفر نجد من وثائق المياه والمسح الميداني."
    gaps["G14"]["next"] = "اطلب MAD 678 ص٣٠٤–٣١١ وطابق رأس القيد واسم الكاتب والفئات مع هامش الحكم ١٩١، ثم قابل MAD 3400 ص١٠٢–١٠٣."
    gaps["G17"]["next"] += " قابل تحرير ١٠٨٩هـ باسم الحاج حسن ولقبه في هامش الحكم ١٩١."
    apply_gap_reviews(data, Path("court-and-place-reviews.json"))
