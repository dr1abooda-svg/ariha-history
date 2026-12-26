"""Collate the original register pages and identify Dayr Sunbul's damaged house."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from dating_research import TD397_TEXT
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from photographs_and_historical_locators import HOUSE_EAST, HOUSE_ONE, TELMARWAN_INDEX
from register_names_and_conservation import GAZETTEER
from waqf_and_site_layers import SUNBUL_REPORT
from yearbook_series_and_survey_records import REVIEW_DATE


BUTLER_BOOK = "https://archive.org/details/in.gov.ignca.11945"
BUTLER_PLAN = "https://archive.org/download/in.gov.ignca.11945/11945.pdf#page=289"
ASOR = (
    "https://web.archive.org/web/20180219181847id_/"
    "https://www.asor-syrianheritage.org/incident-report-feature-deir-sunbul-der-sambil-village/"
)
ASOR_VILLA_PHOTO = (
    "https://web.archive.org/web/20180219220439im_/"
    "http://www.asor-syrianheritage.org/wp-content/uploads/2018/01/315.2.jpg"
)
YASIN_FIGURES = "https://assets.cambridge.org/97810095/64700/frontmatter/9781009564700_frontmatter.pdf#page=14"
QAZWINI_NAJD = (
    "https://qurangallery.com/maktabah/book/9631/p/125#:~:text="
    "%D9%83%D9%81%D8%B1%D9%86%D8%AC%D8%AF"
)
MATAH_PHOTO = TD397_IMAGE + "#page=348"
MATAH_TEXT = TD397_TEXT + "#page=191"
TELMARWAN_PHOTO = TD397_IMAGE + "#page=116"
TELMARWAN_TEXT = TD397_TEXT + "#page=363"
NAJD_ROW = GAZETTEER + "#page=50"
NAJD_KEY = GAZETTEER + "#page=3"

PLAN_FINDING = (
    "يرسم هوارد كروسبي بتلر في الشكل ١٠٢ منزلًا بطابقين في دير سنبل، فيه حجرتان كبيرتان وقسم ضيق للسلم، "
    "ويقدّم صورة واجهة الفناء في الصفحة نفسها. يوافق ترتيب فتحات الطابق العلوي وشريط عتباتها في الصورة "
    "واجهةَ المبنى الغربي من المنزل ١ في لقطة كيدنر 7126. يتيح المخطط قراءة تنظيم المبنى قبل أضرار القرن الحادي والعشرين."
)
WATER_FINDING = (
    "يصف زكريا القزويني كفرنجد في جبل السماق من أعمال حلب ويذكر فيها عينًا يصف ماؤها بالحرارة. "
    "وهو وصف زائد على وصف ياقوت للعين بالجريان. ويسمّي ابن العديم موردًا مائيًا غرب القرية بئرًا. "
    "تسجّل المقابلة الألفاظ التي استعملها المؤلفون وتترك مطابقة مورد الماء في الموقع للتحقق الميداني."
)
MATAH_FINDING = (
    "ترد مزرعة كفرلاتا في ناحية مطَخ في ص١٣٥ من أصل تحرير حلب ٣٩٧. "
    "وفي آخر عمود الصفحة الأيمن وُصف القيد بإقطاع عرب، وسُجّل حاصل قدره ١٬٠٠٠ آقجة. "
    "تتفق صورة القيد والتفريغ الرسمي وفهرس الناحية على موضعه، وترد كفرلاتا جبل بني عليم في صفحتين أخريين، "
    "ص٥٧٦ للقرية وص٥٧٨ للمزرعة."
)
TELMARWAN_FINDING = (
    "يورد تحرير حلب ٣٩٧ في ص٦٠٦ مزرعة تل مروان في الروج، ويذكر أن أهل مزرعة السفلى يزرعونها. "
    "ويقيّدها تيمارًا لإسكندر بحاصل ١٬٣٢٣ آقجة. يقابل التفريغ قيدًا في العمود الأيسر من صورة الأصل. "
    "ويحيل فهرس المواضع إلى رسم مماثل تحت سرمين في TD 1040 ص٩٧٠. تحتاج صلة القيدين إلى صورة الصفحة الثانية وسياقها."
)
NAJD_FINDING = (
    "يُدرج دليل المواضع لسنة ١٩٤٥ كفر نجد تحت الرسم اللاتيني Kafer Najed. "
    "ويعطي لسطرها ٢٨٠ في خانة السكان، ورمز قضاء إدلب I.2، وإحالة إلى ورقة اللاذقية–حماة L.H. "
    "مع مرجع لامبرت 231-430. وتظهر على ورقة اللاذقية–حماة المنشورة سابقًا صيغة Kafer Nadjd. "
    "يصف الدليل التجمع وموضعه الشبكي، وتحتاج سنة العدد وطريقة الحصر إلى سند إحصائي."
)
DAMAGE_FINDING = (
    "تطابق صورة بتلر المنشورة في تقرير SHI 17-0177 واللقطة الجنوبية الغربية الأحدث الواردة فيه، "
    "صورة كيدنر للمبنى الغربي من المنزل ١ في الجملون الجنوبي والنافذتين المقوّستين والفتحة السفلية قرب طرف الجدار. "
    "وتؤيد مطابقة الواجهة الشرقية بمخطط بتلر وحدة المبنى. يوثّق التقرير مراحل الضرر، ويذكر أن تسجيل انهيار معظم الجدار "
    "الجنوبي نُشر في ٤ تشرين الأول ٢٠١٧. وتصف المبادرة الميدانية المعاينة التالية في ٥ تشرين الأول."
)


def add_register_originals_and_villa(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S567", "C553", "T492", "ancient", "مخطط عمارة دير سنبل السكنية",
         "القرن السادس الميلادي بحسب تصنيف بتلر", (500, 599), "مخطط بتلر للمبنى الغربي من المنزل ١",
         PLAN_FINDING, BUTLER_BOOK, BUTLER_PLAN, "edition",
         "هوارد كروسبي بتلر، Architecture and Other Arts، ١٩٠٣، ص٢٥٨–٢٥٩، الشكل ١٠٢ وصورة واجهة الفناء، الملف ص٢٨٨–٢٨٩.",
         "S567", "S558 S228", "L38", "G15", "", "التأريخ المعماري المقترح",
         "verified", "قوبل توزيع الفتحات في صورة ص٢٥٩ بصورة كيدنر 7126. التأريخ أسلوبي عند المؤلف."),
        ("S568", "C554", "T493", "medieval", "أوصاف المياه في كفر نجد",
         "القرن الثالث عشر الميلادي، عصر القزويني", (1200, 1299), "وصف عين كفر نجد عند القزويني",
         WATER_FINDING, QAZWINI_NAJD, QAZWINI_NAJD, "edition",
         "زكريا القزويني، آثار البلاد وأخبار العباد، ص٢٤٩، مدخل كفرنجد.",
         "S568", "S562 S561 S185", "L33 L35", "G10 G15", "", "عصر المؤلف",
         "verified", "قُرئ وصف الماء في مدخل كفرنجد وقوبل بوصف ياقوت وابن العديم."),
        ("S569", "C555", "T494", "early", "تمييز قرى ومزارع التحرير",
         "٩٤٣هـ / ١٥٣٦م، تاريخ التحرير", (1536, 1536), "مزرعة كفرلاتا في مطَخ في أصل تحرير حلب",
         MATAH_FINDING, TD397_IMAGE, MATAH_PHOTO, "edition",
         "TD 397 ص١٣٥، آخر العمود الأيمن، الملف المصوّر ص٣٤٨؛ التفريغ الرسمي الملف ص١٩١، وفهرس الناحية الملف ص١١٨.",
         "S03", "S563 S359 S360", "L03", "G02 G03 G15", "td397", "سنة التحرير",
         "verified", "قوبل اسم المزرعة ووصف الإقطاع والحاصل بالتفريغ الرسمي. ربط البطاقة بكفرلاتا لتوضيح تشابه الرسم."),
        ("S570", "C556", "T495", "early", "تبعية المزارع والتيمار في الروج",
         "٩٤٣هـ / ١٥٣٦م، تاريخ التحرير", (1536, 1536), "قيد تل مروان في الروج في أصل تحرير حلب",
         TELMARWAN_FINDING, TD397_IMAGE, TELMARWAN_PHOTO, "edition",
         "TD 397 ص٦٠٦، ثاني قيد في العمود الأيسر، الملف المصوّر ص١١٦؛ التفريغ الرسمي الملف ص٣٦٣.",
         "S03", "S563", "L01", "G03 G15", "td397", "سنة التحرير",
         "verified", "قوبلت صورة القيد والحاصل بتفريغ الصفحة. تبعية قيد سرمين تحتاج إلى مراجعة TD 1040."),
        ("S571", "C557", "T496", "modern", "السكان والتبعية وشبكة المواضع",
         "١٩٤٥م، سنة نشر الدليل", (1945, 1945), "كفر نجد في دليل المواضع لسنة ١٩٤٥",
         NAJD_FINDING, GAZETTEER, NAJD_ROW, "book",
         "Répertoire des localités du Levant، ص٩٤ المطبوعة، الملف ص٥٠؛ مفتاح الرموز، الملف ص٣.",
         "S397", "S109 S203", "L35", "G15", "", "سنة نشر الدليل",
         "verified", "قوبل سطر كفر نجد وصفّ السكان وشبكة الموضع بمفتاح الرموز وصفحة خريطة اللاذقية–حماة."),
        ("S572", "C558", "T497", "modern", "تعيين المبنى المتضرر في دير سنبل",
         "٤–٥ تشرين الأول ٢٠١٧م، النشر والمعاينة", (2017, 2017), "تعيين المنزل ١ في تسلسل أضرار دير سنبل",
         DAMAGE_FINDING, ASOR, ASOR, "reference",
         "ASOR CHI، ملف الحادثة SHI 17-0177، التحقيق المنشور في ٢٤ كانون الثاني ٢٠١٨؛ ومقابلة ص٢–٤ من تقرير المبادرة.",
         "S572", "S567 S558 S228", "L38", "G15", "", "تاريخ نشر التسجيل وتاريخ المعاينة",
         "verified", "قوبل الجملون وترتيب الفتحات في صور بتلر وكيدنر والصور التي جمعها تحقيق ASOR."),
    ])
    add_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", PLAN_FINDING, "S567", "evidence.html#D130", "مخطط المنزل ١ عند بتلر"),
        ("medieval", WATER_FINDING, "S568", "witnesses.html#W27", "وصف القزويني لعين كفر نجد"),
        ("ottoman", MATAH_FINDING + " " + TELMARWAN_FINDING, "S569 S570",
         "witnesses.html#W102", "قيدا مطَخ والروج في أصل تحرير ٣٩٧"),
        ("modern", NAJD_FINDING, "S571", "witnesses.html#W31", "قيد كفر نجد في دليل ١٩٤٥"),
        ("contemporary", DAMAGE_FINDING, "S572", "witnesses.html#W104", "تعيين المنزل ١ في تقرير أضرار دير سنبل"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("register-originals-and-villa-reviews.json"))


def add_evidence(data):
    for key, category, title, detail, refs, period, locator, url, limit, rights in [
        ("D130", "printed-book", "مخطط المنزل ١ وصورة واجهته الشرقية", PLAN_FINDING,
         "S567 S558", "القرن السادس بحسب تصنيف بتلر", "الشكل ١٠٢ والصورة، ص٢٥٩، الملف ص٢٨٩.",
         BUTLER_PLAN, "المخطط يصف حالة المبنى عند المسح المبكر.", "رابط إلى نسخة طبعة ١٩٠٣ المصوّرة."),
        ("D131", "manuscript", "صورة قيد مزرعة كفرلاتا في مطَخ", MATAH_FINDING,
         "S569 S563", "٩٤٣هـ / ١٥٣٦م", "TD 397 ص١٣٥، آخر العمود الأيمن، الملف ص٣٤٨.",
         MATAH_PHOTO, "الصورة تخص قيد مطَخ. قيدا جبل بني عليم في ص٥٧٦ وص٥٧٨.", "رابط إلى نسخة الأرشيف العثماني المصوّرة."),
        ("D132", "manuscript", "صورة قيد تل مروان في الروج", TELMARWAN_FINDING,
         "S570 S563", "٩٤٣هـ / ١٥٣٦م", "TD 397 ص٦٠٦، ثاني قيد في العمود الأيسر، الملف ص١١٦.",
         TELMARWAN_PHOTO, "صورة TD 1040 ص٩٧٠ لازمة للتحقق من القيد المنسوب إلى سرمين.",
         "رابط إلى نسخة الأرشيف العثماني المصوّرة."),
        ("D133", "reference-map", "اسم كفر نجد والسكان في دليل المواضع", NAJD_FINDING,
         "S571 S109", "١٩٤٥م، سنة نشر الدليل", "ص٩٤ المطبوعة، الملف ص٥٠؛ Kafer Najed.",
         NAJD_ROW, "عدد السكان كما في الدليل. سنة الحصر تحتاج إلى وثيقة إحصائية.",
         "رابط إلى صفحة الدليل المصوّرة لدى الحافظ."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, detail=detail, refs=refs, period=period,
            locator=locator, url=url, state="linked-scan", limit=limit, rights=rights,
        ))
    record = next(item for item in data["evidence"] if item["id"] == "D127")
    record["refs"] += " S567 S572"
    record["limit"] = "يُستدل على تعيين المبنى من مقابلة الصور والمخطط في الشاهد W104."


def add_comparisons(data):
    cases = {item["id"]: item for item in data["comparisons"]}
    water = cases["W27"]
    water["direct"]["S568"] = QAZWINI_NAJD
    water["finding"] += " " + WATER_FINDING
    water["sides"].append((
        "S568", "آثار البلاد، ص٢٤٩", "وصف في المعجم الجغرافي",
        "يضيف القزويني صفة حرارة الماء في كفرنجد.", "توصف الحرارة هنا بحسب النص التاريخي.",
    ))
    maps = cases["W31"]
    maps.setdefault("direct", {})["S571"] = NAJD_ROW
    maps["finding"] += " " + NAJD_FINDING
    maps["links"].append(("evidence.html#D133", "سطر كفر نجد في دليل ١٩٤٥"))
    maps["sides"].append((
        "S571", "دليل ١٩٤٥ ص٩٤، الملف ص٥٠", "صف دليل وشبكة مكانية",
        "يعطي قضاء إدلب وورقة اللاذقية–حماة ومرجع 231-430.",
        "عدد ٢٨٠ في عمود السكان. تاريخ الحصر يحتاج إلى سند مستقل.",
    ))
    register = cases["W102"]
    register["finding"] += " " + MATAH_FINDING + " " + TELMARWAN_FINDING
    register["direct"].update(S569=MATAH_PHOTO, S570=TELMARWAN_PHOTO)
    register["links"].extend([
        ("evidence.html#D131", "صورة أصل قيد مطَخ"), ("evidence.html#D132", "صورة أصل قيد الروج"),
        (MATAH_TEXT, "التفريغ الرسمي لصفحة ١٣٥"), (TELMARWAN_TEXT, "التفريغ الرسمي لصفحة ٦٠٦"),
        (TELMARWAN_INDEX, "إحالة فهرس قيد سرمين"),
    ])
    register["sides"].extend([
        ("S569", "TD 397 ص١٣٥؛ الملف ص٣٤٨", "صفحة أصل وتفريغ",
         "يقيد مزرعة مطَخ إقطاع عرب بحاصل ١٬٠٠٠.", "قيدا جبل بني عليم ثابتان في صفحتين مستقلتين."),
        ("S570", "TD 397 ص٦٠٦؛ الملف ص١١٦", "صفحة أصل وتفريغ",
         "يقيد تل مروان في الروج تيمارًا لإسكندر بحاصل ١٬٣٢٣.", "مطابقة قيد سرمين تحتاج صورة TD 1040 ص٩٧٠."),
    ])
    for key in ("W36", "W101"):
        cases[key]["links"].append(("witnesses.html#W104", "مطابقة صور المنزل ١ وتقرير أضراره"))
    data["comparisons"].append(dict(
        id="W104", title="مطابقة المنزل ١ بصور الفيلا المتضررة في دير سنبل",
        question="ما السمات المعمارية التي تربط المخطط والصور بتقرير أضرار سنة ٢٠١٧؟",
        finding=PLAN_FINDING + " " + DAMAGE_FINDING,
        direct={"S567": BUTLER_PLAN, "S558": HOUSE_ONE, "S572": ASOR, "S228": SUNBUL_REPORT + "#page=3"},
        links=[("evidence.html#D130", "مخطط بتلر، الشكل ١٠٢"),
               (HOUSE_EAST, "صورة الجدار الشرقي عند كيدنر"), (ASOR_VILLA_PHOTO, "صورة بتلر الجنوبية الغربية"),
               (YASIN_FIGURES, "فهرس الشكلين ٨٫٢ و٨٫٣ في كتاب ياسين ٢٠٢٦"),
               ("witnesses.html#W36", "صور المعاينة الميدانية")],
        sides=[
            ("S567", "ص٢٥٨–٢٥٩، الشكل ١٠٢", "مخطط وصورة واجهة",
             "ترتيب فتحات الطابق العلوي وشريط العتبات يقابلان لقطة الجدار الشرقي.",
             "يعطي المخطط تقسيم المبنى في زمن المسح."),
            ("S558", "PHBZ024 2016 7108 و7126", "صور بواجهات معيّنة",
             "تعين بطاقتا كيدنر المبنى الغربي من المنزل ١.", "موضوع التعيين هو المبنى الغربي."),
            ("S572", "SHI 17-0177، صور الغرب والجنوب الغربي", "تحقيق ووثائق مصوّرة",
             "الجملون والفتحات في صور الفيلا تطابق الواجهة الجنوبية في مجموعة كيدنر.",
             "٤ تشرين الأول تاريخ نشر تسجيل الضرر بحسب التحقيق."),
            ("S228", "ص٢–٤", "معاينة ميدانية",
             "يتابع التقرير حالة المبنى بين صورة نيسان ٢٠١٥ ومعاينة تشرين الأول ٢٠١٧.",
             "٥ تشرين الأول تاريخ المعاينة التالية."),
        ],
    ))
