"""Collate bath records, the Ariha order, and the population register locators."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


CHARPENTIER = "https://www.persee.fr/doc/syria_0039-7946_1994_num_71_1_7369"
CHARPENTIER_PAGE = CHARPENTIER + "?pageId=T1_114"
RAYMOND_1866 = "https://archive.org/details/RecueilDesHistoriensDesCroisadesOccidentaux3/page/271/mode/1up"
RAYMOND_SCAN = (
    "https://archive.org/download/RecueilDesHistoriensDesCroisadesOccidentaux3/"
    "Recueil_des_historiens_des_croisades_occidentaux_3.pdf#page=345"
)
KURT_CATALOG = "https://makale.isam.org.tr/items/7c42e76c-2238-4914-a39c-2f289c794d49"
KURT_PAGE = (
    "https://makale.isam.org.tr/server/api/core/bitstreams/"
    "b29bbaab-f88a-4099-97b4-24dd0fe29398/content#page=9"
)
MATTERN = "https://www.persee.fr/doc/mefao_0253-164x_1933_num_17_1_1021"
TSUKUBA = "https://rcwasia.hass.tsukuba.ac.jp/conservation/pub_serjilla_en.pdf"
EQTSAD = "https://www.eqtsad.net/news/article/18639/"
ENAB_2017 = "https://cdn.syrianprints.org/uploads/issue/pdf/8457/enab_baladi-issue_304_2017-12-17.pdf#page=6"
ENAB_2026 = "https://www.enabbaladi.net/829713/"

BATH_STUDY = (
    "يضع جيرار شاربانتييه حمّام سرجيلا ضمن مجموعة حمامات قروية صغيرة في شمال سورية، "
    "ويتعامل مع الحمّام ضمن الأبنية العامة للقرية. ويستند تأريخه إلى نقش الفسيفساء الذي نشره بتلر. "
    "ويميز الحمّام من المبنى المجاور الذي اقترحت الحفريات تفسيره دارًا للضيافة بإسطبلات في طابقه الأرضي."
)
RAYMOND_VARIANTS = (
    "تثبت طبعة ١٨٦٦ من رايموند داغيلير صيغة Roiam في ص٢٧١، وهي صيغة تحقيق جون فرانس أيضًا. "
    "ويحيل الهامش ب إلى روايات موازية متصلة بتوديبودو فيها Rusiam وRugiam وRussam. "
    "تخص الإحالات ألفاظ روايات الاجتماع، وتحتاج صلتها باسم Russa في خبر ١١١١م إلى مقابلة مستقلة."
)
REGISTER_SUMMARY = (
    "يفصل يلماز قورت بين دفتر النفوس ٣٧٢٤، الذي يذكر تسجيل نزلاء الخانات وأصولهم فيه، "
    "ومجمل نفوس ولاية حلب ٣٧٢٧ لسنة ١٨٤٩. ويعيّن الورقتين ٣٨ب–٣٩أ لقيد عينتاب في المجمل، "
    "بينما يحيل يلدرم إلى ص٤٠–٤٤ لعينتاب ونواحيها. تُراجع طريقتا الترقيم ونطاق القيد في الأصل قبل تعيين أي صفحات لأريحا."
)
MATTERN_BATH = (
    "يصف جوزف ماترن في نشر رحلاته سنة ١٩٣٣ صهريجًا أمام حمّام سرجيلا بقياس نحو ١٦ × ١٢ مترًا، "
    "وسقفه من بلاطات تحملها عقود. ويضع الكنيسة شرقي الحمّام في وصف الموقع، "
    "ويعيد نشر مخطط الحمّام عن بتلر في الشكل ٦."
)
SERJILLA_SURVEY = (
    "يعيّن تقرير جامعة تسوكوبا سرجيلا عند ٣٥°٤٠′١٥″ شمالًا و٣٦°٣٥′٠١″ شرقًا، "
    "ويعرض خريطة القرية ونموذجًا مصورًا ثلاثي الأبعاد لكنيستها. "
    "استُخدم الإحداثي في الأطلس نقطةً تقريبية للقرية، وتحتاج حدود الحمّام والكنيسة إلى تعيين منفصل."
)
BATH_NAMES = (
    "سمّى تقرير «اقتصاد» في ١٦ كانون الأول ٢٠١٧ الحمّام المعاد افتتاحه في أريحا «الريحاوي»، "
    "ونقل عن عاصم القربي أعمال ترميمه. وفي اليوم التالي، وثّق «عنب بلدي» عودة «الصغير» أو «الجمعة» "
    "مع وصف بحرة القاعة والتسخين بالفحم. يرجّح تقارب التاريخ وتفاصيل التشغيل أن الاسمين يشيران إلى الحمّام نفسه. "
    "وتحتاج مطابقة الاسمين إلى عنوان صريح أو صورة لواجهة المبنى."
)
SERJILLA_2026 = (
    "نشر «عنب بلدي» في ١٨ تشرين الأول ٢٠٢٦ صورة لحمّام سرجيلا يحمل تعليقها تاريخ ١٠ حزيران ٢٠٢٥. "
    "ونقل التقرير وصف الصالة الشمالية والحجرات الجنوبية والصهريج المجاور، "
    "وحدد في إفادة مديرة مواقع التراث العالمي أولوية تدعيم واجهات الفيلا السكنية والمجمع الكنسي."
)
ORDER_DATES = (
    "في تفريغ طوبى داغتكين، تذكر صيغة تحرير خاتمة الحكم ١٩١ يوم ٢٠ رجب ١١٣٦هـ، "
    "ويليها قيد مؤرخ في ١٢ شوال من السنة نفسها، وهو التاريخ الذي اعتمدته الباحثة في الملخص. "
    "يطلب متن الأمر من قاضي أريحا التحقق من القيد الإنكشاري ووضع الأملاك قبل منع المطالبة المخالفة للدفتر. "
    "يبقى تعيين وظيفة التاريخ الثاني ونتيجة التحقق متوقفًا على صورة صفحة السجل وشاهد التنفيذ."
)


def add_baths_and_ottoman_registers(data):
    serjilla = next(place for place in data["places"] if place["id"] == "L32")
    serjilla.update(lat=35.6708, lon=36.5836, coordPrecision=4, coordSource="S449",
                    coordURL=TSUKUBA + "#page=6",
                    coordState="نقطة تقريبية للقرية الأثرية بحسب تقرير جامعة تسوكوبا")
    serjilla["description"] += " " + SERJILLA_SURVEY
    summary = next(archive for archive in data["archives"] if archive["id"] == "nfs3727")
    summary.update(year="١٨٤٩م", hijri="١٢٦٥هـ", description=REGISTER_SUMMARY)
    summary["page"] += "؛ و٣٨ب–٣٩أ لقيد عينتاب عند قورت"
    summary["refs"] += " S447"
    late_summary = next(record for record in data["lateRecords"] if record["id"] == "R03")
    late_summary["detail"] += " " + REGISTER_SUMMARY
    late_summary["refs"] += " S447"
    add_cited_entries(data, REVIEW_DATE, [
        ("S445", "C430", "T370", "ancient", "العمارة العامة في سرجيلا",
         "القرن الخامس الميلادي، زمن الحمّام المدروس", (400, 499), "حمّام سرجيلا ضمن الأبنية القروية العامة",
         BATH_STUDY, CHARPENTIER, CHARPENTIER_PAGE, "study",
         "جيرار شاربانتييه، حمّامات سرجيلا، مجلة Syria، ٧١، ١٩٩٤، ص١١٣–١١٤ والحاشية ٤",
         "S445", "S216 S144", "L32", "G10 G15", "", "زمن البناء بحسب قراءة النقش",
         "verified", "قُرئ وصف الحمام وحاشية تفسير وظيفة المبنى المجاور، وقوبلا بمخطط بتلر."),
        ("S446", "C431", "T371", "medieval", "صيغ أسماء المواضع في الروايات",
         "١٠٩٨–١٠٩٩م، زمن الأحداث في صفحة الطبعة", (1098, 1099), "صيغة Roiam وإحالات الهامش في طبعة ١٨٦٦",
         RAYMOND_VARIANTS, RAYMOND_1866, RAYMOND_SCAN, "edition",
         "رايموند داغيلير، مؤرخو الحملات الصليبية الغربيون، ج٣، ١٨٦٦، ص٢٧١، الحاشية ب؛ ملف ص٣٤٥",
         "S437", "S437 S431 S346", "L01 L42", "G15", "", "زمن الرواية في هوامش الطبعة",
         "verified", "قُرئ متن ص٢٧١ والحاشية ب في صورة الطبعة، وقوبل رسم الاسم بتحقيق جون فرانس."),
        ("S447", "C432", "T372", "late", "فهارس نفوس حلب",
         "١٢٦٥هـ / ١٨٤٩م، سنة الدفتر", (1849, 1849), "مجمل النفوس ٣٧٢٧ ومقارنته بدفتر ٣٧٢٤",
         REGISTER_SUMMARY, KURT_CATALOG, KURT_PAGE, "study",
         "يلماز قورت، مجمل نفوس عينتاب سنة ١٨٤٩، تاريخ عينتاب–غازي عينتاب، ٢٠١٨، ص٢٢١؛ الملف ص٩",
         "S447", "S37 S263 S372", "L01", "G04 G06", "nfs3727", "زمن الدفترين في الإحالات",
         "indirect", "قُرئت إحالة قورت إلى الورقتين وتفريقه بين الدفتر والمجمل. موضع أريحا في المجمل قيد البحث."),
        ("S448", "C433", "T373", "modern", "مسح حمّام سرجيلا ومياهه",
         "١٩٣٣م، سنة نشر الرحلات", (1933, 1933), "صهريج حمّام سرجيلا في وصف جوزف ماترن",
         MATTERN_BATH, MATTERN, MATTERN, "book", "جوزف ماترن، عبر مدن سورية العليا الميتة، ١٩٣٣، الفصل الثاني، شكل ٦ ووصف الصهريج",
         "S448", "S216 S144 S445", "L32", "G10 G15", "", "سنة نشر الرحلات",
         "verified", "قُرئ وصف أبعاد الصهريج وسقفه والموضع النسبي للكنيسة، وتعيّن أصل المخطط المنشور."),
        ("S449", "C434", "T374", "modern", "تثبيت موضع سرجيلا ومسح الكنيسة",
         "٢٠١٩م، سنة نشر التوثيق", (2019, 2019), "إحداثي سرجيلا وتوثيق كنيستها بالتصوير المساحي",
         SERJILLA_SURVEY, TSUKUBA, TSUKUBA + "#page=6", "geography",
         "أكيرا تسونيكي ونوبويا واتانابي وساري جمّو، سرجيلا، جامعة تسوكوبا، ٢٠١٩، الملف ص٦–٧ و٢١",
         "S449", "S68 S403 S407", "L32", "G15", "", "سنة نشر التقرير",
         "verified", "قُرئ الإحداثي وحُوّل من الدرجات والدقائق والثواني، وقوبل بوصف الموقع وخريطة القرية."),
        ("S450", "C435", "T375", "modern", "أسماء حمّامات أريحا",
         "١٦–١٧ كانون الأول ٢٠١٧م، تاريخا النشر", (2017, 2017), "الريحاوي والصغير في تقريرين من كانون الأول ٢٠١٧",
         BATH_NAMES, EQTSAD, EQTSAD, "reference",
         "شمس الدين مطعون، اقتصاد، ١٦ كانون الأول ٢٠١٧؛ وقارن طارق أبو زياد، عنب بلدي، ١٧ كانون الأول ٢٠١٧",
         "S450", "S220 S142 S429 S443", "L01 L53", "G10 G15", "", "تاريخا نشر التقريرين",
         "inferred", "قوبل الاسم وتاريخ إعادة التشغيل وتفاصيل وصف الحمّام في التقريرين."),
        ("S451", "C436", "T376", "modern", "توثيق حالة سرجيلا",
         "٢٠٢٥–٢٠٢٦م، تاريخ الصورة والخبر", (2025, 2026), "صورة حمّام سرجيلا وإفادة عن أولويات الصون",
         SERJILLA_2026, ENAB_2026, ENAB_2026, "reference",
         "شعبان شاميه، عنب بلدي، ١٨ تشرين الأول ٢٠٢٦؛ تعليق صورة المديرية العامة، ١٠ حزيران ٢٠٢٥",
         "S451", "S216 S448 S270", "L32", "G10 G15", "", "تاريخ الصورة وتاريخ نشر الإفادة",
         "verified", "قُرئ تعليق الصورة ووصف الحمّام وأولويات تدعيم الأبنية المجاورة في إفادة مديرة المواقع."),
    ])
    add_order_dates(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", BATH_STUDY, "S445", "witnesses.html#W76", "حمّام سرجيلا والأبنية المجاورة"),
        ("medieval", RAYMOND_VARIANTS, "S446", "witnesses.html#W74", "Roiam وصيغ الروايات الموازية"),
        ("ottoman", ORDER_DATES + " " + REGISTER_SUMMARY, "S38 S447",
         "late-ottoman.html#R01", "تأريخ الحكم ١٩١ وسجلّا النفوس"),
        ("modern", MATTERN_BATH, "S448", "witnesses.html#W76", "صهريج سرجيلا في وصف ١٩٣٣"),
        ("contemporary", BATH_NAMES, "S450", "witnesses.html#W33", "مقابلة اسمَي الريحاوي والصغير"),
        ("contemporary", SERJILLA_SURVEY + " " + SERJILLA_2026, "S449 S451", "map.html#L32", "موضع سرجيلا وشواهد الصون"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("baths-and-register-reviews.json"))


def add_order_dates(data):
    data["claims"].append(("C437", "تأريخ الأوامر السلطانية", "١١٣٦هـ / ١٧٢٤م",
                           "تاريخا متن الحكم ١٩١ وتذييله", ORDER_DATES, "indirect", "S38 S223 S298"))
    for gap in data["gaps"]:
        if gap["id"] in ("G06", "G14", "G17"):
            gap["claims"] += " C437"
    source = next(row for row in data["sources"] if row["id"] == "S38")
    source["relatedClaims"] = [*source.get("relatedClaims", []), "C437"]
    source["detail"] += " خاتمة التفريغ ص٦٩، صيغة التحرير وقيد التاريخ التالي."
    event = next(row for row in data["timeline"] if row["id"] == "T32")
    event.update(period="١١٣٦هـ / ١٧٢٤م، ٢٠ رجب في صيغة التحرير و١٢ شوال في التذييل",
                 description=event["description"] + " " + ORDER_DATES,
                 dateKind="تاريخ صيغة التحرير والتاريخ التالي بحسب التفريغ", level="indirect",
                 claims=event["claims"] + " C437")
    record = next(row for row in data["lateRecords"] if row["id"] == "R01")
    record["detail"] += " " + ORDER_DATES
    record["period"] = event["period"]
    place = next(row for row in data["places"] if row["id"] == "L01")
    place["claims"] += " C437"


def add_comparisons(data):
    comparisons = {row["id"]: row for row in data["comparisons"]}
    ray = comparisons["W74"]
    ray["finding"] += " " + RAYMOND_VARIANTS
    ray["direct"]["S446"] = RAYMOND_SCAN
    ray["sides"].append(("S446", "طبعة ١٨٦٦، ص٢٧١ والحاشية ب", "صورة طبعة للنص اللاتيني",
                         "Roiam في المتن، وصيغ موازية في إحالات الحاشية.", "مواضع الأسماء المختلف عليها قيد التحقيق."))
    population = comparisons["W50"]
    population["finding"] += " " + REGISTER_SUMMARY
    population.setdefault("direct", {})["S447"] = KURT_PAGE
    population["links"].append(("archive-access.html#A02", "طلب فهرس مجمل نفوس حلب ٣٧٢٧"))
    population["sides"].append(("S447", "ص٢٢١، الملف ص٩", "مقابلة دفتر نفوس ومجمل",
                                "٣٧٢٤ لقيد تفصيلي و٣٧٢٧ للمجمل بحسب الدراسة.", "قسم أريحا في المجمل قيد التعيين."))
    order = comparisons["W20"]
    order["finding"] += " " + ORDER_DATES
    order["links"].append(("timeline.html#T32", "صيغة تحرير الحكم ١٩١ وتذييله"))
    baths = comparisons["W33"]
    baths["finding"] += " " + BATH_NAMES
    baths.setdefault("direct", {}).update({"S450": EQTSAD, "S220": ENAB_2017})
    baths["sides"].append(("S450", "١٦ كانون الأول ٢٠١٧", "تقرير ميداني مصوّر",
                           "يسمّيه الريحاوي ويصف ترميمه قبل استئناف العمل.", "تعيين الاسمين في صورة للواجهة قيد التحقيق."))
    small_bath = next(place for place in data["places"] if place["id"] == "L53")
    small_bath["description"] += " يرجّح تقارب إفادتَي ٢٠١٧ صلته باسم الحمام الريحاوي."
    small_bath["aliases"] += " الحمام الريحاوي"
    data["comparisons"].append(dict(
        id="W76", title="حمّام سرجيلا وصهريجه في المشاهدات المؤرخة",
        question="ما الذي تؤرخه الفسيفساء، وأين يوضع الصهريج في وصف الرحلات والدراسة الميدانية؟",
        finding=BATH_STUDY + " " + MATTERN_BATH + " " + SERJILLA_2026,
        direct={"S445": CHARPENTIER_PAGE, "S448": MATTERN, "S451": ENAB_2026},
        links=[("map.html#L32", "سرجيلا في الأطلس"), ("timeline.html#T373", "وصف ماترن سنة ١٩٣٣"),
               ("timeline.html#T376", "الصورة وإفادة الصون")],
        sides=[
            ("S216", "الشكل ٧٠ وصورتا الفسيفساء", "مخطط ونقش منقول",
             "قرأ بتلر تاريخ ٤٧٣م وأسماء منشئي الحمّام.", "تؤرّخ قراءة النقش المبنى، وتبقى صورة اللوحة شاهدًا مستقلًا."),
            ("S448", "الفصل الثاني، الشكل ٦ ووصف الصهريج", "رحلات منشورة سنة ١٩٣٣",
             "يضع الصهريج أمام الحمّام ويصف البلاطات والأقواس.", "المخطط المنشور منقول عن بتلر."),
            ("S445", "ص١١٣–١١٤ والحاشية ٤", "دراسة أثرية مقارنة",
             "تضع الحمّام في مجموعة الأبنية العامة وتناقش وظيفة المبنى المجاور.", "تفسّر الحفريات المبنى المجاور على أنه دار للضيافة."),
            ("S451", "الصورة ١٠ حزيران ٢٠٢٥، التقرير ١٨ تشرين الأول ٢٠٢٦", "صورة وتقرير حديث",
             "يوصف الحمّام مع صهريجه وترد أولويات تدعيم في مجمع الكنيسة والفيلا.", "تخص الإفادة حالة المعالم وقت التقرير."),
        ],
    ))
