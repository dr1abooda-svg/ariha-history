"""Collate two fiscal entries and document the location of other Ariha sources."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from local_memory import sort_timeline
from title_pages_and_historical_places import IGLS_NEXT

REVIEW_DATE = "2026-12-26"
IGLS_BIZZOS = IGLS_NEXT.replace("_0377_", "_0368_")
IGLS_VILLA = IGLS_NEXT.replace("_0377_", "_0369_")
MARASID_BOOK = "https://mc.dlib.nyu.edu/files/books/columbia_aco001999/columbia_aco001999_lo.pdf"
MARASID = MARASID_BOOK + "#page=154"
KAFR_VILLAGE = TD397_IMAGE + "#page=131"
KAFR_FARM = TD397_IMAGE + "#page=130"
YEARBOOK_29 = "https://dijital-kutuphane.mkutup.gov.tr/tr/periodicals/catalog/issue/3713"
YEARBOOK_29_NOTE = "https://orsam.org.tr/dosya/a_yayinlar_kitap_3tr.pdf#page=19"
CNRS_MAP = "https://archives.mshmondes.cnrs.fr/downloads/cartographie-et-cartoth-que.pdf#page=155"
BELL_DIARY = "https://gertrudebell.ncl.ac.uk/d/gb-2-9-3-23"
BELL_PIER = "https://gertrudebell.ncl.ac.uk/p/gb-3-1-2-1-214"
UN_SCHOOLS = "https://documents.un.org/api/symbol/access?l=en&s=S%2F2019%2F508&t=pdf#page=4"
TAX_PERIOD = "٩٤٣هـ / ١٥٣٦م"

BIZZOS = (
    "تنشر طبعة النقوش اليونانية في ص٣٦٨ نصين باسم بيزوس بن باردوس في الرويحة. "
    "تعيّن رقم ٦٧٣ على عتب الباب الغربي للكنيسة الشمالية، ورقم ٦٧٤ على جدار المدفن المربع المقبب بجوار بابه. "
    "يطلب نقش المدفن الدعاء لصاحبه. وتأريخ البازيليكا إلى القرن السادس مستفاد من دراسة المبنى."
)
VILLA = (
    "تضع طبعة النقوش IGLS الرقم ٦٧٧ على الوجه الخارجي لعتب باب في دار كبيرة بالقطاع الشرقي من الرويحة. "
    "تقرأ فيه اليوم الثالث من شهر بانيموس من سنة ٤٤٤ بالتقويم الأنطاكي، وتقابله بسنة ٣٩٦م. "
    "التاريخ للنقش على المدخل."
)
RIHA = (
    "أورد صفي الدين ابن عبد الحق في مختصر معجم البلدان «مراصد الاطلاع» مادّة ريحاء، وميّز فيها ريحا "
    "التي من نواحي حلب من أريحا الغور. يختصر النص وصف ياقوت ويُسقط تحديد طرف جبل لبنان. "
    "تفيد المقابلة في تعيين المدينة المقصودة عند ورود الاسم مجردًا."
)
VILLAGE = (
    "يورد قيد قرية كفرلاتا في جبل بني عليم ٥٠ خانة و٩ مجردين وإمامًا واحدًا، وحاصل مال الديموس ٢٧٬٠٠٠. "
    "وتظهر تحته ثلاث حصص وقف، هي ٤٬٥٠٠ للحرمين و٢٬٢٥٠ للقدس و٢٠٬٢٥٠ لجامع آق سنقر في مصر. "
    "وتظهر الرسوم العرفية والبادهواء في مجموعة منفصلة في هامش القيد."
)
FARM = (
    "يقيد الدفتر مزرعة باسم كفرلاتا في يد أهالي قرية معربليت. ويورد حاصلًا مقطوعًا في السنة قدره ١٠٬٠٠٠ "
    "وتحته حصص بقيم ٣٬٣٣٣ و١٬٦٦٧ و٥٬٠٠٠. يسمي في القيد وقف ناصر بن سنجر بن صالح الكردي وفرهاد باشا، "
    "ويذكر الميري. إيراد المزرعة وقيد القرية في صفحتين مستقلتين."
)
YEARBOOK_LOCATOR = (
    "تفهرس المكتبة الوطنية التركية العدد ٢٩ من سالنامة حلب تحت رقم الحفظ 1960 SA 135، "
    "ويعين فهرس ندوة سالنامات حلب هذه الطبعة بسنة ١٣١٩هـ. تعرض بطاقة المكتبة تسلسل لقطات المجلد، "
    "وتطلب نافذة الصور تسجيل الدخول. تقع الطبعة بين العددين ٢٨ و٣٠ اللذين قوبلت صفحاتهما في إسام."
)
MAP = (
    "يفهرس أرشيف Maison des Sciences de l’Homme Mondes ورقة معرة النعمان CA281 لسنة ١٩٤٥م، "
    "بمقياس ١:٥٠٬٠٠٠ ولغة عربية. يعيّن الوصف رقم الحفظ والمقياس، وتبقى حدود الورقة وما إذا كانت "
    "تغطي عين لاروز بحاجة إلى معاينة الخريطة."
)
DIARY = (
    "تصف غيرترود بيل في يوميات ٢٣ آذار ١٩٠٥ مرورها ببنين ثم سغارة في طريق الرويحة. "
    "وتسجل في بازيليكا بيزوس قوسًا قائمًا في الصحن وتصف المداخل والمدافن المجاورة. "
    "ترجع هذه الملاحظات إلى يوم الزيارة، وإلى اليوم نفسه يؤرّخ الأرشيف صورتَي الدعامة الداخلية والعتب الغربي."
)
PIER = (
    "تفهرس جامعة نيوكاسل الصورة B_214 لدعامة داخل بازيليكا بيزوس في الرويحة يوم ٢٣ آذار ١٩٠٥م. "
    "تتيح مقارنتها بصورة العتب B_215 ووصف الدعامات في يوميات بيل."
)
SCHOOLS = (
    "يسجل تقرير الأمم المتحدة S/2019/508 أضرارًا في مدرستَي اللج ودير سنبل الابتدائيتين في ٤ أيار ٢٠١٩م، "
    "وفي مدرستَي كنسفرة الابتدائية والزراعية في ٧ أيار. ترد المدارس الأربع تحت مواضعها ضمن منطقة أريحا بمحافظة إدلب."
)


def add_core_entries(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S356", "C344", "T284", "ancient", "الكنائس والنقوش", "القرن السادس الميلادي، تأريخ البازيليكا",
         (501, 600), "نقشا بيزوس في الكنيسة الشمالية والمدفن", BIZZOS, IGLS_BIZZOS, IGLS_BIZZOS,
         "book", "IGLS II، ص٣٦٨، ٦٧٣ و٦٧٤؛ وصف الرويحة في ملف الترشيح ص٨٩ من الملف",
         "S113", "S59 S354", "L14", "G10 G15", "", "تأريخ المبنى في ملف الترشيح"),
        ("S357", "C345", "T285", "ancient", "العمارة والنقوش", "٣٩٦م بحسب قراءة تاريخ النقش", (396, 396),
         "تاريخ عتب دار في الرويحة", VILLA, IGLS_VILLA, IGLS_VILLA, "book",
         "IGLS II، ص٣٦٩، رقم ٦٧٧؛ برنتس ص٢٢٣، رقم ٢٦٤", "S113", "S84 S166",
         "L14", "G10 G15", "", "سنة النقش المحولة في الطبعة"),
        ("S358", "C346", "T286", "medieval", "أسماء المواضع والجغرافيا", "القرن الثامن الهجري", (1301, 1399),
         "ريحا الحلبية في مراصد الاطلاع", RIHA, MARASID, MARASID, "book",
         "صفي الدين ابن عبد الحق البغدادي، مراصد الاطلاع، تحقيق علي محمد البجاوي، ج٢، ص٦٤٧–٦٤٨، الملف ص١٥٣–١٥٤",
         "S358", "S43 S60", "L01", "G10 G15", "", "عصر المصنف"),
        ("S359", "C347", "T287", "early", "التحرير والإيرادات", TAX_PERIOD, (1536, 1536),
         "حصص مال الديموس في قرية كفرلاتا", VILLAGE, TD397_IMAGE, KAFR_VILLAGE, "edition",
         "تحرير حلب ٣٩٧، الأصل ص٥٧٦، الملف ص١٣١؛ التفريغ ص٣٤٤", "S03", "S27 S202",
         "L03", "G03 G08", "", "تاريخ التحرير"),
        ("S360", "C348", "T288", "early", "التحرير والإيرادات", TAX_PERIOD, (1536, 1536),
         "مزرعة كفرلاتا وحصص حاصلها", FARM, TD397_IMAGE, KAFR_FARM, "edition",
         "تحرير حلب ٣٩٧، الأصل ص٥٧٨، الملف ص١٣٠؛ التفريغ ص٣٤٥", "S03", "S27 S359",
         "L03 L04", "G03 G08 G15", "", "تاريخ التحرير"),
        ("S361", "C349", "T289", "late", "النسخ وفهارس السالنامات", "١٣١٩هـ / ١٩٠١–١٩٠٢م",
         (1901, 1902), "العدد ٢٩ من سالنامة حلب في المكتبة الوطنية التركية", YEARBOOK_LOCATOR,
         YEARBOOK_29, YEARBOOK_29, "catalog", "المكتبة الوطنية التركية، 1960 SA 135، العدد ٢٩؛ أعمال ندوة سالنامات حلب، ص١٩ من الملف",
         "S361", "S321 S338", "L01 L02", "G04 G05 G06 G15", "", "السنة الهجرية للنشرة",
         "indirect", "قُرئت بطاقة المجلد وقوبلت بفهرس الأعداد. عرض الصور يتطلب تسجيل الدخول."),
        ("S362", "C350", "T290", "modern", "الخرائط وأسماء المواضع", "١٩٤٥م بحسب فهرس الخرائط",
         (1945, 1945), "ورقة معرة النعمان CA281 في فهرس الخرائط", MAP, CNRS_MAP, CNRS_MAP,
         "catalog", "Maison des Sciences de l’Homme Mondes، Cartothèque، CA281، ص١٥٥",
         "S362", "S331 S332", "L42", "G15", "", "تاريخ الخريطة بحسب بطاقة الحفظ",
         "indirect", "قُرئ الوصف الأرشيفي للورقة الورقية."),
        ("S363", "C351", "T291", "modern", "اليوميات ومسالك الزيارة", "٢٣ آذار ١٩٠٥م", (1905, 1905),
         "بنين وسغارة والرويحة في يوميات غيرترود بيل", DIARY, BELL_DIARY, BELL_DIARY,
         "reference", "جامعة نيوكاسل، GB/2/9/3/23، تفريغ يومية ٢٣ آذار ١٩٠٥م",
         "S363", "S354 S59", "L14", "G10 G15", "", "تاريخ اليومية",
         "verified", "قُرئ التفريغ المتاح في أرشيف نيوكاسل."),
        ("S364", "C352", "T292", "modern", "الصور التاريخية", "٢٣ آذار ١٩٠٥م", (1905, 1905),
         "دعامة بازيليكا بيزوس في صورة غيرترود بيل", PIER, BELL_PIER, BELL_PIER,
         "catalog", "جامعة نيوكاسل، B_214، GB/3/1/2/1/214", "S364",
         "S354 S363", "L14", "G10", "", "تاريخ الصورة بحسب البطاقة"),
        ("S365", "C353", "T293", "modern", "التعليم وتوثيق الأضرار", "٤ و٧ أيار ٢٠١٩م", (2019, 2019),
         "أربع مدارس وردت في تقرير الأمم المتحدة عن ريف أريحا", SCHOOLS, UN_SCHOOLS, UN_SCHOOLS,
         "reference", "وثيقة الأمم المتحدة S/2019/508، ص٤، الفقرة ٥، البنود n وo وp وr", "S365",
         "S45", "L26", "G15", "", "تواريخ الوقائع في التقرير"),
    ])
    for source in data["sources"]:
        if source["id"] in {"S361", "S362"}:
            source.update(accessCode="partial", kind="بطاقة الحافظ")


def add_fiscal_comparison(data):
    data["comparisons"].append(dict(
        id="W60", title="قرية كفرلاتا ومزرعتها في تحرير حلب ٣٩٧",
        question="ما الذي يميز بند الإيراد وحصصه في كل قيد؟",
        finding=VILLAGE + " " + FARM,
        direct={"S359": KAFR_VILLAGE, "S360": KAFR_FARM},
        links=[("witnesses.html#W57", "أشنان وصيغ القيود"), ("evidence.html#D95", "صور القيدين")],
        sides=[
            ("S359", "تحرير ٣٩٧، ص٥٧٦", "قيد قرية", "حاصل مال الديموس ٢٧٬٠٠٠.",
             "الحصص الثلاث تساوي حاصل الديموس. للبادهواء والرسوم صيغة مستقلة."),
            ("S360", "تحرير ٣٩٧، ص٥٧٨", "قيد مزرعة", "حاصل مقطوع ١٠٬٠٠٠.",
             "تساوي الحصص الثلاث الحاصل السنوي. المزرعة في يد أهالي معربليت."),
        ],
    ))


def add_geography_comparisons(data):
    comparisons = {record["id"]: record for record in data["comparisons"]}
    map_record = comparisons["W56"]
    map_record["direct"]["S362"] = CNRS_MAP
    map_record["sides"].append((
        "S362", "Cartothèque، CA281، ص١٥٥", "وصف أرشيفي لخريطة ورقية",
        "معرة النعمان، ١٩٤٥م، ١:٥٠٬٠٠٠، لغة عربية.", "تغطية عين لاروز قيد الفحص.",
    ))
    map_record["links"].append(("archive-access.html#A34", "رقم حفظ خريطة معرة النعمان"))
    data["comparisons"].append(dict(
        id="W61", title="ريحاء وريحا في معجم البلدان ومراصد الاطلاع",
        question="كيف يميّز النصان ريحا الحلبية من أريحا الغور؟",
        finding=RIHA,
        direct={"S43": "https://www.masaha.org/book/view/2944/page/54", "S358": MARASID},
        links=[("timeline.html#T286", "موضع النص المختصر")],
        sides=[
            ("S43", "معجم البلدان، ج٣، مادة ريحاء", "نص ياقوت", "بليدة من نواحي حلب ذات بساتين ومياه.",
             "يذكر ياقوت طرف جبل لبنان في تعيين الموضع."),
            ("S358", "مراصد الاطلاع، ج٢، ص٦٤٧–٦٤٨", "اختصار معجم البلدان",
             "ريحا بغير ألف في أولها في نواحي حلب.", "حفظ نسبة الموضع إلى حلب واختصر تفاصيل الوصف."),
        ],
    ))


def add_evidence(data):
    for key, category, title, period, detail, refs, locator, url, rights in [
        ("D94", "printed-book", "صفحتا نقوش الرويحة في طبعة IGLS",
         "القرنان الرابع والسادس الميلاديان", BIZZOS + " " + VILLA, "S356 S357 S59",
         "IGLS II، ص٣٦٨–٣٦٩، ٦٧٣ و٦٧٤ و٦٧٧", IGLS_BIZZOS, ""),
        ("D95", "manuscript", "قيدا القرية والمزرعة باسم كفرلاتا", TAX_PERIOD, VILLAGE + " " + FARM,
         "S359 S360", "الأصل ص٥٧٦ و٥٧٨؛ الملف ص١٣١ و١٣٠", KAFR_VILLAGE, ""),
        ("D96", "historical-photo", "دعامة بازيليكا بيزوس في أرشيف غيرترود بيل", "٢٣ آذار ١٩٠٥م",
         PIER, "S364 S363 S354", "جامعة نيوكاسل، B_214", BELL_PIER, "جامعة نيوكاسل · CC BY-SA 4.0."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, period=period, detail=detail, refs=refs, locator=locator,
            url=url, state="linked-scan", limit="الإحالات المرتبطة تعيّن مواضع المقابلة.",
            rights=rights or "رابط إلى المادة المنشورة لدى الحافظ.",
        ))


def add_article_entries(data, entries):
    articles = {article["id"]: article for article in data["articles"]}
    for key, detail, refs, target, label in entries:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))


def add_kafr_lata_and_riha_sources(data):
    add_core_entries(data)
    add_fiscal_comparison(data)
    add_geography_comparisons(data)
    add_evidence(data)
    add_article_entries(data, [
        ("ancient", BIZZOS + " " + VILLA, "S356 S357", "evidence.html#D94", "نقوش الرويحة على أبوابها"),
        ("medieval", RIHA, "S358", "witnesses.html#W61", "ريحا في معجم البلدان ومختصره"),
        ("ottoman", VILLAGE + " " + FARM, "S359 S360", "witnesses.html#W60", "قيدا قرية كفرلاتا ومزرعتها"),
        ("ottoman", YEARBOOK_LOCATOR, "S361", "archive-access.html#A36", "العدد ٢٩ من سالنامة حلب"),
        ("modern", DIARY + " " + PIER, "S363 S364", "evidence.html#D96", "يومية الرويحة وصورة الدعامة"),
        ("modern", MAP, "S362", "witnesses.html#W56", "ورقة معرة النعمان في فهرس الخرائط"),
        ("contemporary", SCHOOLS, "S365", "timeline.html#T293", "مدارس من ريف أريحا في تقرير ٢٠١٩"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("kafr-lata-and-riha-reviews.json"))
