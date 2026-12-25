"""Published witnesses and the limits of their readings."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from inscription_research import PRENTICE_PDF
from local_memory import sort_timeline
from register_research import WADDINGTON, WADDINGTON_PDF


YAQUT = (
    "https://najafdesertlibrary.com/book/"
    "%D9%85%D8%B9%D8%AC%D9%85-%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D8%A7%D9%86/v/1/p/420"
)
MURRAY_FIRST = "https://books.google.com/books?id=3kNTAAAAcAAJ"
MURRAY_TEXT = MURRAY_FIRST + "&jscmd=SearchWithinVolume2&q=R%C3%AEha"
UNICEF = (
    "https://www.unicef.org/syria/media/12351/file/"
    "Syria-UNICEF-earthquake-response-humnitarian-situation-report-2-25-02-23.pdf"
)
HALEP = "https://www.tdbb.org.tr/tdbb/wp-content/uploads/2018/03/Halep-PDF.pdf"


def add_edition_research(data, publication_date):
    for key, title, url, direct, detail, scope, claims, gaps, places, events, shared in [
        ("S100", "وادينغتون، زيارة ريحا ونقل نقش المدفن عن بوكوك",
         WADDINGTON, WADDINGTON_PDF + "#page=11",
         "Inscriptions grecques et latines de la Syrie، ١٨٧٠، ص٤٣٦، الملف ص١١، رقم ١٨٣٣.",
         "وثّق المؤلف مشاهدته مدافن على السفح سنة ١٨٦١. ونشر عن بوكوك نص نقش تعذّر عليه استكماله بثقة.",
         "C86 C97", "G10 G15", "L01", "T65 T76", "S92"),
        ("S101", "ياقوت الحموي، معجم البلدان، مادة بسرفوث",
         YAQUT, None, "الجزء الأول، ص٤٢٠ في النسخة النصية.",
         "يضع ياقوت الحصن في جبال بني عليم من أعمال حلب، ويذكر خرابه وبقاء قرية.",
         "C92 C98", "G09 G15", "L15 L20", "", None),
        ("S102", "جوزياس ليزلي بورتر، دليل موراي، ريحا في الطبعة الأولى",
         MURRAY_FIRST + "&pg=PA616", MURRAY_TEXT,
         "لندن، جون موراي، ١٨٥٨، الجزء الثاني، ص٦١٥–٦١٦ بحسب فهرسة النسخة الرقمية.",
         "قوبلت مقتطفات البحث النصي من ص٦١٦ مع صورة ص٥٨٢ من طبعة ١٨٦٨. تظهر عبارتا تقدير السكان والمدافن في نتائج البحث النصي، وتبقى مقابلة صورة الصفحة كاملة مطلوبة.",
         "C25 C94 C99", "G10 G11 G15", "L01 L12", "T77", None),
        ("S103", "اليونيسف، تقرير الاستجابة للزلزال في سورية رقم ٢",
         UNICEF, UNICEF + "#page=3",
         "فترة التقرير ١٥–٢٢ شباط ٢٠٢٣، ص٣، قسم المياه والإصحاح والنظافة.",
         "يذكر التقرير أريحا ضمن نطاق استجابة متعدد المناطق في إدلب وحلب، ويعرض إجمالي التغطية مشترَكًا.",
         "C100", "G15", "L02", "T78", None),
        ("S104", "مقدمة وثائق حلب العثمانية، تفسير نتيجة مراسلات أريحا",
         HALEP, HALEP + "#page=71",
         "Osmanlı Belgelerinde Halep، ٢٠١٨، ص٧٠، الملف ص٧١، الحاشيتان ٢٢١–٢٢٢.",
         "يصف المحرران استئناف الإدارة بصورة مستقلة، ويحيلان لذلك إلى MVL 1060/9 المؤرخة في ٢ حزيران ١٨٦٧. قوبلت الإحالة مع فهرس الوثيقتين المنشورتين.",
         "C53 C101", "G06", "L01 L02", "T34", "S39"),
    ]:
        source = dict(
            id=key, title=title, type="reference", kind="شاهد موثّق", detail=detail, url=url,
            access="المصدر لدى الحافظ أو الناشر", available="الموضع المبيّن في البطاقة متاح.",
            accessCode="read", statusDate=publication_date, checkScope=scope,
            workKey=shared or key, sharedAccess=shared, relatedClaims=claims.split(),
            relatedGaps=gaps.split(), relatedPlaces=places.split(), relatedEvents=events.split(),
        )
        if direct:
            source["direct"] = direct
        data["sources"].append(source)

    data["claims"].extend([
        ["C97", "الآثار والنقوش", "زيارة ١٨٦١م؛ نشر ١٨٧٠م",
         "وادينغتون يسجل مدافن أريحا ويناقش نقشًا نقله بوكوك",
         "يذكر وادينغتون أنه رأى مدافن وبقايا قديمة على السفح سنة ١٨٦١. وفي البطاقة ١٨٣٣ ينشر نقشًا من نقل بوكوك عن مدفن صخري قرب ريحا. ويصرّح بصعوبة استعادة نصه من النسخ المتاح. الزيارة تثبت وصف المدافن، ويبقى تأريخ النقش ترجيحيًا عند برنتس.",
         "verified", "S100 S84"],
        ["C98", "الجغرافيا والحصون", "في معجم ياقوت، القرن السابع الهجري",
         "ياقوت يضع حصن بسرفوث في جبال بني عليم",
         "يضع ياقوت بسرفوث في جبال بني عليم من أعمال حلب، ويذكر الحصن في صلة بفتوح نور الدين محمود بن زنكي، ويصف الموضع في زمن خبره بقرية بعد خراب الحصن. يحتاج تاريخ الخراب وتعيين موقع الحصن إلى شاهد آخر.",
         "verified", "S101 S93"],
        ["C99", "السكان والرحلات", "١٨٥٨م",
         "تقدير سكان ريحا في طبعة موراي الأولى",
         "يورد النص المفهرس في ص٦١٦ من طبعة ١٨٥٨ نحو ٣٬٠٠٠ نسمة، ويصف بساتين الزيتون ومدافن محفورة فوق البلدة. يظهر التقدير نفسه في طبعة ١٨٦٨ ثم في بيدكر ١٨٧٦. يبقى تاريخ الحصر وسند الرقم بحاجة إلى توثيق.",
         "verified", "S102 S97 S61"],
        ["C100", "الخدمات والاستجابة للزلزال", "١٥–٢٢ شباط ٢٠٢٣",
         "أريحا ضمن نطاق استجابة اليونيسف للمياه والإصحاح",
         "يعدّد تقرير الاستجابة أريحا ضمن ثماني مناطق من إدلب وحلب، ويذكر وصول خدمات المياه والإصحاح إلى ٣٠٢٬٣٢١ شخصًا عبر ٨٩ مركز استقبال و١٥ تجمعًا في النطاق المبلّغ عنه كله. حصة أريحا من إجمالي التغطية غير مفصّلة.",
         "verified", "S103"],
        ["C101", "الإدارة", "مراسلات حزيران ١٨٦٧م؛ تحرير ٢٠١٨م",
         "استئناف إدارة أريحا بحسب قراءة محرري وثائق حلب",
         "تصف مقدمة طبعة وثائق حلب نتيجة المراسلات باستئناف إدارة البلدة بصورة مستقلة، وتحيل إلى MVL 1060/9. هذه إحالة تفسيرية داخل الطبعة. موعد النفاذ وحدود الصلاحيات وعودة نائب القضاء تحتاج إلى شاهد مستقل.",
         "indirect", "S104 S39 S88"],
    ])
    update_edition_records(data)
    add_edition_events(data)
    add_edition_comparisons(data)
    apply_gap_reviews(data, Path("edition-reviews.json"))


def update_edition_records(data):
    claims = {item[0]: item for item in data["claims"]}
    claims["C25"][4] += " ويظهر التقدير أيضًا في صورة ص٦١٦ من الطبعة الأولى لدليل موراي سنة ١٨٥٨."
    claims["C25"][6] += " S102"
    claims["C86"][4] += " ويناقش وادينغتون نقل بوكوك للنقش في ص٤٣٦، تحت الرقم ١٨٣٣."
    claims["C86"][6] += " S100"
    claims["C92"][6] += " S101"
    claims["C94"][6] += " S102"
    claims["C53"][6] += " S104"
    claims["C53"][4] += " تورد مقدمة الطبعة استئناف الإدارة بناءً على قراءة المحررين للملف."

    places = {item["id"]: item for item in data["places"]}
    places["L20"]["description"] += " ويصفه ياقوت حصنًا في جبال بني عليم خرب وبقي موضعه قرية."
    for key, source, claim in [("L01", "S100", "C97"), ("L02", "S103", "C100"),
                               ("L15", "S101", "C98"), ("L20", "S101", "C98")]:
        places[key]["refs"] += " " + source
        places[key]["claims"] += " " + claim

    original_note = next(item for item in data["sources"] if item["id"] == "S03")
    original_note["checkScope"] += " نُشرت تسع قراءات أولية مع مواضعها."

    articles = {item["id"]: item for item in data["articles"]}
    for key, copy, refs, href, label in [
        ("ancient", "سجّل وادينغتون مشاهدته مدافن على سفح ريحا سنة ١٨٦١. وفي نشره لنقش مدفن من نقل بوكوك نبّه إلى صعوبة استعادة النص، مما يفسر أهمية التحفظ في قراءة تاريخ النقش.",
         "S100", "witnesses.html#W10", "سلسلة نشر نقش المدفن"),
        ("medieval", "وصف ياقوت بسرفوث بأنه حصن في جبال بني عليم من أعمال حلب، وذكر خرابه وبقاء قرية. يضيف وصفه قرينة جغرافية إلى خبر ابن العديم عن الحصن وكفرلاثا.",
         "S101", "map.html#L20", "بسرفوث عند ياقوت"),
        ("ottoman", "تضم صور تحرير أريحا تسع قراءات أولية مرتبطة بأسطر ومواضع محددة. وفي ملف ١٨٦٧ تصف مقدمة الطبعة استئناف إدارة أريحا، وتبقى صيغة القرار ونطاق الصلاحيات بحاجة إلى توثيق من الوثيقة الأصلية.",
         "S03 S104", "td397.html#register-rows", "مواضع القراءات الأولية"),
        ("modern", "قُرئت ص٦١٦ كاملة من طبعة موراي الأولى لسنة ١٨٥٨. فيها أقدم ظهور عُثر عليه لتقدير نحو ٣٬٠٠٠ نسمة في الأدلة المقابلة. وتكرر التقدير في طبعة ١٨٦٨ وبيدكر ١٨٧٦.",
         "S102", "witnesses.html#W09", "مقابلة تقديرات السكان"),
        ("contemporary", "في تقرير ١٥–٢٢ شباط ٢٠٢٣، ذكرت اليونيسف أريحا ضمن نطاق استجابة المياه والإصحاح للزلزال مع مناطق أخرى من إدلب وحلب. الأرقام المنشورة إجمالية للنطاق المبلّغ عنه.",
         "S103", "timeline.html#T78", "أريحا في تقرير الاستجابة"),
    ]:
        article = articles[key]
        article["text"].append((copy, refs))
        article["refs"] = " ".join(dict.fromkeys((article["refs"] + " " + refs).split()))
        article["related"].append((href, label))

    for key, additions in [
        ("G06", "C101"), ("G09", "C98"), ("G10", "C97"), ("G11", "C99"),
        ("G15", "C97 C98 C99 C100"),
    ]:
        gap = next(item for item in data["gaps"] if item["id"] == key)
        gap["claims"] = " ".join(dict.fromkeys((gap["claims"] + " " + additions).split()))


def add_edition_events(data):
    for key, source, summary in [
        ("T34", "S104", "وتورد مقدمة الطبعة استئناف الإدارة في تفسيرها للمراسلتين."),
        ("T65", "S100", "وناقش وادينغتون النص المنقول عن بوكوك قبل طبعة برنتس."),
        ("T71", "S101", "ويحدد ياقوت الإطار الجغرافي للحصن ضمن جبال بني عليم."),
        ("T73", "S102", "ويقابله شاهد أسبق في طبعة موراي سنة ١٨٥٨."),
    ]:
        event = next(item for item in data["timeline"] if item["id"] == key)
        event["refs"] += " " + source
        event["description"] += " " + summary
    for before, key, era, period, year, title, description, refs, claims, places, topic, kind, gaps in [
        ("T73", "T76", "late", "١٨٦١م", 1861, "زيارة وادينغتون إلى مدافن ريحا",
         "وصف بقايا قديمة ومدافن على سفح الجبل في زيارته. وناقش في كتابه اللاحق نقش مدفن سبق أن نقله بوكوك.",
         "S100", "C97", "L01", "الآثار والنقوش", "سنة الزيارة", "G10 G15"),
        ("T76", "T77", "late", "١٨٥٨م", 1858, "سكان ريحا في الطبعة الأولى من دليل موراي",
         "يورد النص المفهرس من ص٦١٦ تقدير نحو ٣٬٠٠٠ نسمة، ويصف بساتين البلدة والمدافن فوقها.",
         "S102", "C99", "L01 L12", "الرحلات والسكان", "سنة طبع الدليل", "G11 G15"),
        ("T63", "T78", "modern", "١٥–٢٢ شباط ٢٠٢٣", 2023, "أريحا ضمن استجابة المياه والإصحاح بعد الزلزال",
         "يذكر تقرير اليونيسف أريحا ضمن نطاق عمله في إدلب وحلب. يعرض التقرير بيانات التغطية على مستوى النطاق كله.",
         "S103", "C100", "L02", "المياه والاستجابة", "الفترة التي يغطيها التقرير", "G15"),
    ]:
        index = next(i for i, item in enumerate(data["timeline"]) if item["id"] == before)
        data["timeline"].insert(index, dict(
            id=key, era=era, period=period, gregorianRange=(year, year), title=title, description=description,
            refs=refs, claims=claims, places=places, topic=topic, dateKind=kind, gaps=gaps,
            level="verified", archive="",
        ))
    sort_timeline(data)


def add_edition_comparisons(data):
    comparison = next(item for item in data["comparisons"] if item["id"] == "W09")
    comparison["question"] = "متى ظهر تقدير ٣٬٠٠٠ نسمة في الأدلة السياحية وكيف تكرر؟"
    comparison["finding"] = (
        "يظهر التقدير في النص المفهرس لطبعة موراي الأولى سنة ١٨٥٨، ثم في صورة طبعة ١٨٦٨، "
        "ويتكرر في بيدكر ١٨٧٦. وتسبقها شهادة طومسون في ١٨٤٦ عن السكان المسلمين. "
        "يبقى تاريخ الحصر وسند النقل بين الأدلة مفتوحين."
    )
    comparison["sides"].insert(0, (
        "S102", "ص٦١٦، الطبعة الأولى، ١٨٥٨", "مقتطف الفهرس النصي للنسخة الرقمية",
        "نحو ٣٬٠٠٠ نسمة لريحا، مع بساتين الزيتون والمدافن فوق البلدة.",
        "قوبل النص المفهرس. تبقى قراءة صورة الصفحة كاملة وتاريخ التقدير مطلوبين.",
    ))
    comparison["links"].insert(0, ("timeline.html#T77", "الطبعة الأولى لدليل موراي"))

    data["comparisons"].append(dict(
        id="W10", title="نقش مدفن جنوب ريحا بين وادينغتون وبرنتس",
        direct={"S84": PRENTICE_PDF + "#page=254"},
        question="ما الذي تشهد به الزيارة الميدانية، وما مصدر القراءة المقترحة لتاريخ النقش؟",
        finding="يفصل وادينغتون بين ما رآه على السفح سنة ١٨٦١ وبين النقش المنقول عن بوكوك. ونشر برنتس قراءة ترجّح آب ٤٢٢م مع التحفظ لصعوبة قراءة الأثر.",
        links=[("timeline.html#T76", "زيارة وادينغتون"), ("timeline.html#T65", "قراءة برنتس"),
               ("research.html#G10", "متابعة تحقيق النقوش")],
        sides=[
            ("S100", "ص٤٣٦، الملف ص١١، رقم ١٨٣٣", "نقل قديم وتعليق من زيارة ١٨٦١",
             "يؤكد وادينغتون وجود مدافن وبقايا على السفح. ينشر النقش اعتمادًا على نقل بوكوك.",
             "يصرّح وادينغتون بأن النقل لا يسمح باستعادة النص بثقة."),
            ("S84", "ص٢٣٤–٢٣٥، الملف ص٢٥٤–٢٥٥، رقم ٢٨٢", "قراءة من المسح المنشور سنة ١٩٠٨",
             "يقترح برنتس قراءة تتوافق مع آب ٤٢٢م.", "تآكل الحروف يجعل التاريخ ترجيحيًا."),
        ],
    ))
