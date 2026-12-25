"""Add dated source comparisons and local place evidence."""

from pathlib import Path

from comparative_editions_and_local_records import (
    EDITION, IGLS, SAL1317, SAL1318, TD397, add_cited_entries,
)
from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from tomb_and_local_register_readings import IGLS_RAMADAN

IGLS_NEXT = IGLS_RAMADAN.replace("_0376_", "_0377_")
YAQUT = "https://lib.rafed.net/view.php?b_id=3110&page=226&type=c_fbook"
DESCHAMPS = "https://www.mgh-bibliothek.de/dokumente/a/a138216.pdf"
LAND_DIGITIZATION = "https://sana.sy/locals/2672407/"
SAL1318_PERIOD = "١٣١٨هـ / ١٩٠٠–١٩٠١م"

ADMIN_NEXT = (
    "يسمّي العدد الثامن والعشرون من سالنامة حلب عز الدين أفندي مديرًا لناحية أريحا في ١٣١٨هـ. "
    "ويتكرر في السطر التالي اسم مصطفى أفندي بصفة مأمور التلقيح كما في ١٣١٧هـ. "
    "وتكرر صفحة وصف القصبة ٦٥٠ خانة و٤٬٦٧٠ نسمة. "
    "يؤرخ القيد ظهور الاسم والرقمين في النشرة. يحتاج تاريخ مباشرة المدير وتاريخ الحصر إلى وثائق أخرى."
)
TOMBS_EAST = (
    "تضع طبعة النقوش IGLS المدخل ٦٩١ شرقي المدفن السابق، فوق الباب الغربي لمدفن مزدوج يتجه رواقه شمالًا. "
    "وتضع المدخل ٦٩٢ على باب مدفن منحوت في الصخر على بعد خطوات جنوب المدفن المزدوج. "
    "يقابل المدخلان نقلَي برنتس ٢٨٠ و٢٨١. الأوصاف نسبية إلى المدافن المجاورة، "
    "وسنة ٣٨٦م تخص كتابة مؤرخة في المدخل ٦٨٩."
)
SARJA_NAME = (
    "يذكر ياقوت الحموي سرجة بني عليم ضمن قرى حلب في مادة «سرجة». "
    "ويعدد في المادة ذاتها مواضع أخرى تشاركها الاسم، منها حصن في الجزيرة ومدينة في اليمن. "
    "يميز اسم بني عليم القرية المقصودة عند مقابلة ترجمة عبس السرجاوي ومستندات جبل بني عليم."
)
TAX_NOTES = (
    "يحيل ناشرو تحرير حلب ٣٩٧ في حاشية ١٠٤٧ لاسم مزرعة بسرفوث إلى تحرير ١٠٤٠، ص٨٧٥. "
    "وتحيل حاشية ١٠٤٨ لاسم القرية المجاورة، انتاف التي يقابلها المحررون بأشنان، "
    "إلى تحرير ٤٥٤ ص٤١١ وتحرير ٤٩٣ ص٤٧٧. "
    "تخص الصفحتان الأخيرتان إحالة اسم القرية. تثبت صيغة الاسم في الدفترين بمقابلة صورهما."
)
MAP_NAME = (
    "يذكر بول ديشان أن خريطة سنة ١٩٣٤ تكتب اسم عين لاروز بصيغة Ain al-Arous، "
    "ويقابلها بصيغة Allarouz في مناقشة اقتراح دوسو لتعيين Russa. "
    "تضيف الإحالة صيغة للبحث في الخرائط إلى ما تتيحه بطاقات التصوير الجوي لسنتي ١٩٣٥ و١٩٣٨. "
    "تحتاج ورقة الخريطة الأصلية وتعيين موقع Russa إلى فحص مستقل."
)
LAND_PLAN = (
    "أوردت سانا في ٢٢ كانون الأول ٢٠٢٦ أن مديرية المصالح العقارية تسعى إلى إنشاء محطة أرشفة في دائرة أريحا. "
    "خصّ الرقم المنشور، ٢٢٢٬٤٨٢ عقدًا، أرشفة عقود مدينة إدلب. "
    "يوثّق التصريح إدراج أريحا في خطة إنشاء المحطات وقت النشر."
)


def add_title_pages_and_historical_places(data, date):
    add_cited_entries(data, date, [
        ("S321", "C314", "T254", "late", "الإدارة والسكان", SAL1318_PERIOD, (1900, 1901),
         "عز الدين أفندي في قيد ناحية أريحا سنة ١٣١٨هـ", ADMIN_NEXT, SAL1318, SAL1318 + "#page=270",
         "salname", "إسام D02458، العدد ٢٨، ص٢٦٣ و٢٦٥ المطبوعة، الملف ص٢٧٠ و٢٧٢",
         "S321", "S314", "L01 L02", "G04 G06 G15", "", "سنة النشرة"),
        ("S322", "C315", "T255", "ancient", "الآثار والنقوش", "المدفنان غير مؤرخين في المدخلين", None,
         "مدفنا ريحا ٦٩١ و٦٩٢ شرقي مجموعة مغر رمضان", TOMBS_EAST, IGLS, IGLS_NEXT,
         "reference", "IGLS II، ص٣٧٦–٣٧٧، المدخلان ٦٩١ و٦٩٢",
         "S113", "S302 S84", "L01", "G10 G15", "", "وصف الموضع"),
        ("S323", "C316", "T256", "medieval", "الجغرافيا التاريخية", "أوائل القرن السابع الهجري، زمن التأليف", None,
         "سرجة بني عليم في معجم البلدان", SARJA_NAME, YAQUT, YAQUT,
         "book", "ياقوت الحموي، معجم البلدان، ج٣، مادة سرجة، نسخة مكتبة الرافد",
         "S323", "S303 S311", "L07 L15", "G15", "", "زمن التأليف"),
        ("S324", "C317", "T257", "early", "التحرير والمواضع", "١٥٣٦م، تاريخ التحرير", (1536, 1536),
         "إحالات بسرفوث وانتاف في تحرير حلب ٣٩٧", TAX_NOTES, TD397, TD397 + "#page=352",
         "study", "تحرير حلب ٣٩٧، الجزء الأول، ص٣٤٤، الأصل ص٥٧٨، حاشيتا المحققين ١٠٤٧–١٠٤٨",
         "S01", "S27 S312", "L15", "G03 G15", "", "تاريخ الدفتر المحقق",
         "indirect", "قُرئت إحالات المحققين. صور دفاتر الإحالة قيد البحث."),
        ("S325", "C318", "T258", "modern", "الخرائط والأسماء", "١٩٣٤م، تاريخ الخريطة المذكورة", (1934, 1934),
         "اسم عين لاروز على خريطة ١٩٣٤ بحسب ديشان", MAP_NAME, DESCHAMPS, DESCHAMPS + "#page=101",
         "study", "Paul Deschamps، Les Châteaux des Croisés en Terre Sainte، ج٣، ص٨٧، الملف ص١٠١",
         "S325", "S90 S299 S300", "L25", "G15", "", "تاريخ الخريطة في الدراسة",
         "indirect", "قُرئت إحالة ديشان إلى الخريطة في ص٨٧. ورقة الخريطة قيد البحث."),
        ("S326", "C319", "T259", "modern", "الخدمات العامة", "٢٢ كانون الأول ٢٠٢٦م", (2026, 2026),
         "أريحا في خطة إنشاء محطات أرشفة عقارية", LAND_PLAN, LAND_DIGITIZATION, LAND_DIGITIZATION,
         "reference", "سانا، ٢٢ كانون الأول ٢٠٢٦، تصريح مدير المصالح العقارية في إدلب",
         "S326", "S318", "L01 L02", "G15", "", "تاريخ النشر"),
    ])
    add_yearbook_followup(data)
    add_place_evidence(data)
    sort_timeline(data)
    apply_gap_reviews(data, Path("title-pages-and-historical-places-reviews.json"))


def add_yearbook_followup(data):
    locator = "ص٢٦٣ و٢٦٥ المطبوعة، الملف ص٢٧٠ و٢٧٢"
    record = dict(
        id="R54", kind="salname", title="مدير ناحية أريحا ومأمور التلقيح وسكان القصبة في ١٣١٨هـ",
        period=SAL1318_PERIOD, locator=locator, url=SAL1318 + "#page=270", detail=ADMIN_NEXT,
        limit="تكرار اسم مأمور التلقيح يحتاج إلى سجل وظيفي لتثبيت الهوية.",
        refs="S321 S314", state="facsimile",
    )
    data["lateRecords"].append(record)
    for key, name, latin, role, note in [
        ("P86", "عز الدين أفندي", "İzzeddin Efendi", "مدير الناحية", "الاسم في أول سطر لقيد ناحية أريحا."),
        ("P87", "مصطفى أفندي", "Mustafa Efendi", "مأمور التلقيح", "ورود الاسم والوظيفة في عدد ١٣١٨هـ."),
    ]:
        data["latePeople"].append(dict(
            id=key, record=record["id"], name=name, latin=latin, role=role, scope="ناحية أريحا", note=note,
            period=record["period"], locator="ص٢٦٣ المطبوعة، الملف ص٢٧٠", refs="S321",
            kind=record["kind"], state=record["state"],
        ))
    data["lateStats"].append(dict(
        period=SAL1318_PERIOD, scope="بلدة أريحا", value="650 خانة؛ 4,670 نسمة", record="R54",
        note="وصف القصبة في ص٢٦٥، الملف ص٢٧٢. الرقمان مكرران من العدد السابق.",
    ))
    comparisons = {row["id"]: row for row in data["comparisons"]}
    census = comparisons["W50"]
    census["question"] = "ما نطاق أعداد أريحا في سالنامات ١٣٠٥–١٣٠٧ و١٣٠٩ و١٣١٠ و١٣١٧ و١٣١٨هـ؟"
    census["direct"]["S321"] = SAL1318 + "#page=272"
    census["links"].append(("late-ottoman.html#R54", "وصف القصبة في ١٣١٨هـ"))
    census["sides"].append((
        "S321", "سالنامة ١٣١٨هـ، ص٢٦٥", "وصف القصبة",
        "٦٥٠ خانة و٤٬٦٧٠ نسمة.", "يتكرر الرقمان من العدد السابق. تاريخ الحصر غير مذكور في القيد.",
    ))
    tax = comparisons["W55"]
    tax["finding"] += " " + TAX_NOTES
    tax["direct"]["S324"] = TD397 + "#page=352"
    tax["sides"].append((
        "S324", "تحرير ٣٩٧، حاشيتا ١٠٤٧ و١٠٤٨", "إحالتان في هامش التحقيق",
        "ص٨٧٥ من ١٠٤٠ لبسرفوث، وص٤١١ من ٤٥٤ وص٤٧٧ من ٤٩٣ لانتاف.",
        "توجّه الصفحات البحث في مصدرَي الاسمين.",
    ))


def add_place_evidence(data):
    for key, category, title, period, detail, refs, locator, url, state, limit in [
        ("D81", "salname", "صفحة عنوان سالنامة حلب ١٣١٧هـ", "١٣١٧هـ، سنة النشرة",
         EDITION, "S314 S319 S320", "إسام D02458، العدد ٢٧، ص١ من الملف", SAL1317 + "#page=1",
         "linked-scan", "المقابلة تشمل صفحات قضاء إدلب ٢٤٠–٢٤٥."),
        ("D82", "printed-book", "مدفنا ريحا ٦٩١ و٦٩٢ في طبعة النقوش", "١٩٣٩م، سنة الطبع",
         TOMBS_EAST, "S322 S302 S84", "IGLS II، ص٣٧٦–٣٧٧", IGLS_NEXT,
         "linked-scan", "يبدأ وصف المدخل ٦٩١ في آخر ص٣٧٦."),
        ("D83", "secondary", "إحالة ديشان إلى اسم عين لاروز في خريطة ١٩٣٤", "١٩٣٤م، تاريخ الخريطة المذكورة",
         MAP_NAME, "S325 S299 S300", "ديشان، ج٣، ص٨٧، الملف ص١٠١", DESCHAMPS + "#page=101",
         "text-only", "الرابط إلى موضع الإحالة في الدراسة. ورقة الخريطة قيد التعيين."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, period=period, detail=detail, refs=refs,
            locator=locator, url=url, state=state, limit=limit, rights="رابط إلى المصدر المنشور.",
        ))
    articles = {row["id"]: row for row in data["articles"]}
    for key, detail, refs, target, label in [
        ("ancient", TOMBS_EAST, "S322 S302", "evidence.html#D82", "مدفنا ريحا ٦٩١ و٦٩٢"),
        ("medieval", SARJA_NAME, "S323 S303", "timeline.html#T256", "سرجة بني عليم عند ياقوت"),
        ("ottoman", TAX_NOTES, "S324 S27", "witnesses.html#W55", "إحالتا بسرفوث وانتاف"),
        ("ottoman", ADMIN_NEXT, "S321 S314", "late-ottoman.html#R54", "إدارة الناحية في ١٣١٨هـ"),
        ("modern", MAP_NAME, "S325 S299 S300", "evidence.html#D83", "اسم عين لاروز في خريطة ١٩٣٤"),
        ("contemporary", LAND_PLAN, "S326 S318", "timeline.html#T259", "خطة المحطة العقارية في أريحا"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))
