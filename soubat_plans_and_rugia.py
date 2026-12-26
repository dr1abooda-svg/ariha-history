"""Connect the Deir Soubat survey and the early route sources to the atlas."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from dalloze_and_register_readings import VOGUE
from editorial_reviews import apply_gap_reviews
from facsimile_research import TD397_IMAGE
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from yearbook_series_and_survey_records import REVIEW_DATE


VOGUE_TEXT = VOGUE + "#page=111"
VOGUE_PLAN = VOGUE + "#page=281"
GESTA = (
    "https://fr.wikisource.org/wiki/Histoire_anonyme_de_la_première_croisade/"
    "Histoire_des_Francs_et_des_autres_pèlerins_à_Jérusalem"
)
GESTA_ROUTE = GESTA + "#173"
FOURDRIN = "https://www.persee.fr/doc/syria_0039-7946_1995_num_72_3_7453"
FOURDRIN_CONCLUSION = FOURDRIN + "?pageId=T1_426"
RIHA_FOLIO = TD397_IMAGE + "#page=150"
HERITAGE_PHOTO = (
    "https://syrian-heritage.org/ar/"
    "البارة-في-جبل-الزاوية-أكبر-المستوطن/"
)
HPI = "https://hpi.tda-sy.org/public/uploads/posts/pdf/gepSkTHwTpGaA5lxCnoi0uuZhlB6geevtr7VHhpg.pdf"

DATE_FINDING = (
    "اقترح دو فوغويه تأريخ مبنى دير سوباط بأواخر القرن الرابع أو أوائل الخامس بالقياس إلى أبنية أخرى. "
    "وتنسبه دراسة هايتمن وقناوي إلى القرن السادس. تدل الإحالتان على اختلاف في التأريخ المنشور، "
    "ويحتاج ترجيح إحداهما إلى دراسة مراحل المبنى."
)
ROUTE = (
    "يفصل مؤلف الحملة الأولى بين موضعَي Rugia وAlbara في تسلسل طريق صنجيل من أنطاكية إلى المعرة "
    "في تشرين الثاني ١٠٩٨. ويذكر اجتماعًا لاحقًا في Rugia في مطلع ١٠٩٩ بحسب تأريخ المحقق. "
    "يعيّن لويس بريهييه Rugia بريحا في تعليق الطبعة، وتبقى المطابقة محل خلاف."
)
RUGIA = (
    "يقترح جان باسكال فوردران تل قسطون في سهل الروج موضعًا للحصن الوارد باسم Rugia. "
    "ويستند إلى مقارنة النصوص وإمكان المرور من وادي العاصي إلى المعرة عبر جبل الزاوية. "
    "ويصوغ استنتاجه في ص٤٢٦ بصيغة الاحتمال؛ لذلك تبقى مطابقة الموضع وتفاصيل الطريق قيد البحث."
)
READINGS = (
    "أُعيد عدّ مجموعات السطر الأول في ص٥٣٧ من اليمين، فضُبط موضع قراءة إبراهيم في المجموعة الثامنة. "
    "وفي المجموعة السابعة رسم اسم يُرجّح أنه داود. ويظهر رسم قريب من داود أسفل اسم صالح في المجموعة الثانية. "
    "تبقى قراءتا داود أوليتين، ويحتاج رسم الأب إلى مقابلة مستقلة."
)
PLAN = (
    "نشر دو فوغويه وصف دير سوباط مع مخطط ومقطع في اللوحة ٥١، ورسم لحالته وقت المعاينة في اللوحة ٥٢، "
    "وتصوّر إدمون دوتوا لهيئته المعمارية في اللوحة ٥٣. ويميز الوصف المدخل والحوش المنحدر والقاعة الرئيسية "
    "والحديقة المحاطة بجدار."
)
BEFORE = (
    "ينشر أرشيف التراث السوري صورة لمظهر رنّة التقطت من الجنوب سنة ٢٠٠٩، وتظهر فيها بقية مبنى الدير "
    "خارج الطرف الجنوبي الغربي للمستوطنة الأثرية. يصفها الفهرس بأنها كانت قد رُممت جزئيًا وقت التصوير."
)
SURVEY = (
    "صوّر فريق مبادرة حماية التراث الواجهتين الشرقية والشمالية لدير سوباط في تقرير أيلول ٢٠٢١، "
    "وأورد لقطات للأضرار الظاهرة على الجدران. وفي ص٥ اقترح رفعًا طبوغرافيًا وتوثيقًا ثلاثي الأبعاد "
    "قبل التدخل وبعده."
)


def add_soubat_plans_and_rugia(data):
    data["places"].append(dict(
        id="L50", name="دير سوباط", lat=None, lon=None, kind="context", state="verified",
        coordSource="", coordURL="", coordState="جنوب غربي خرائب البارة بحسب الوصف والصورة",
        period="العصر البيزنطي، وتأريخ البناء محل خلاف",
        description=DATE_FINDING + " " + PLAN,
        refs="S414 S418 S419 S420", claims="C399 C403 C404 C405", gaps="G15",
        aliases="دير سوبات دير إليزابيث Deir Soubat Deir Sobat Dayr Subat",
    ))
    add_cited_entries(data, REVIEW_DATE, [
        ("S422", "C407", "T347", "ancient", "تأريخ العمارة الرهبانية",
         "أواخر القرن ٤م إلى القرن ٦م، أقوال في التأريخ", (375, 599),
         "اختلاف التأريخ المنشور لدير سوباط", DATE_FINDING, VOGUE, VOGUE_TEXT, "book",
         "دو فوغويه، سورية الوسطى، المجلد الأول، ص٩٣، الملف ص١١١؛ وقارن هايتمن وقناوي، ص٩٤",
         "S245", "S414", "L09 L50", "G15", "", "نطاق مقترحات التأريخ",
         "verified", "قُرئت صيغة اقتراح التأريخ عند دو فوغويه وقوبلت بالتأريخ في تقرير ٢٠٢٠."),
        ("S423", "C408", "T348", "medieval", "الجغرافيا التاريخية",
         "تشرين الثاني ١٠٩٨م ومطلع ١٠٩٩م", (1098, 1099),
         "Rugia والبارة في رواية الطريق إلى المعرة", ROUTE, GESTA, GESTA_ROUTE, "edition",
         "أعمال الفرنجة، طبعة لويس بريهييه، باريس ١٩٢٤، الفصلان ٣٣ و٣٤، ص١٧٢–١٧٣ وحاشيتا تعيين Rugia",
         "S423", "S264 S424", "L01 L09", "G15", "", "زمن الطريق والاجتماع بحسب النص والتحقيق",
         "inferred", "قُرئت الرواية والتعليق الذي يقترح المطابقة مع ريحا، ثم قوبلا بدراسة فوردران."),
        ("S424", "C409", "T349", "medieval", "الجغرافيا التاريخية",
         "١٠٩٨–١٠٩٩م، زمن الرواية التي يناقشها الباحث", (1098, 1099),
         "اقتراح تل قسطون لموضع Rugia", RUGIA, FOURDRIN, FOURDRIN_CONCLUSION, "study",
         "جان باسكال فوردران، Qasṭūn et Chastel de Ruge، مجلة Syria، ١٩٩٥، ص٤٢٤–٤٢٦",
         "S424", "S423 S264", "L09 L12", "G15", "", "زمن الطريق في نصوص الحملة",
         "inferred", "قُرئت حجج الترجيح وصيغة الاحتمال في خاتمة ص٤٢٦."),
        ("S425", "C410", "T350", "early", "قراءات أسماء السكان",
         "٩٤٣هـ / ١٥٣٦م", (1536, 1536),
         "مواضع إبراهيم وداود في السطر الأول من ص٥٣٧", READINGS, TD397_IMAGE, RIHA_FOLIO, "edition",
         "تحرير حلب ٣٩٧، ص٥٣٧، النصف الأيسر من الملف ص١٥٠، السطر الاسمي الأول",
         "S03", "S01 S406 S410", "L01", "G02", "td397", "سنة التحرير",
         "inferred", "قوبلت المواضع بصورتين من الصفحة بدقتين مختلفتين. القراءات الاسمية أولية."),
        ("S426", "C411", "T351", "late", "المخططات التاريخية للمعالم",
         "١٨٦٥–١٨٧٧م، تاريخ نشر المجلد", (1865, 1877),
         "مخطط دير سوباط ورسماه في سورية الوسطى", PLAN, VOGUE, VOGUE_PLAN, "book",
         "دو فوغويه، سورية الوسطى، المجلد الأول، ص٩٣ واللوحات ٥١–٥٣، الملف ص٢٨١ و٢٨٣ و٢٨٥",
         "S245", "S422 S418", "L09 L50", "G15", "", "فترة صدور المجلد",
         "verified", "قوبل وصف ص٩٣ بمخطط اللوحة ٥١ ورسم المعاينة ورسم الاستعادة في اللوحتين التاليتين."),
        ("S427", "C412", "T352", "modern", "الصور التاريخية للمعالم",
         "٢٠٠٩م، تاريخ التقاط الصورة", (2009, 2009),
         "صورة دير سوباط من الجنوب سنة ٢٠٠٩", BEFORE, HERITAGE_PHOTO, HERITAGE_PHOTO, "reference",
         "أرشيف التراث السوري في برلين، مقال البارة في جبل الزاوية، الصورة ٥، مظهر رنّة",
         "S427", "S414 S418", "L09 L50", "G15", "", "تاريخ الالتقاط في تعليق الصورة",
         "verified", "قُرئ تعليق الصورة وتاريخها واتجاهها وموضع الدير النسبي في صفحة أرشيف التراث."),
        ("S428", "C413", "T353", "modern", "المعاينة الميدانية للأضرار",
         "أيلول ٢٠٢١م، تاريخ التقرير", (2021, 2021),
         "صور واجهات دير سوباط في تقرير أيلول ٢٠٢١", SURVEY, HPI, HPI + "#page=2", "reference",
         "مبادرة حماية التراث، تقرير عن دير سوباط، مشروع المراقبين، ص١–٥",
         "S428", "S419 S414 S420", "L09 L50", "G15", "", "تاريخ التقرير",
         "verified", "قوبل اتجاه الواجهتين في تعليق الصور بص٢ وقُرئت مقترحات المسح في ص٥."),
    ])
    add_comparisons(data)
    add_register_readings(data)
    add_article_entries(data, [
        ("ancient", DATE_FINDING, "S422", "map.html#L50", "تأريخ دير سوباط ومخططه"),
        ("medieval", ROUTE + " " + RUGIA, "S423 S424", "witnesses.html#W74", "تعيين Rugia على طريق البارة"),
        ("ottoman", READINGS, "S425", "td397.html#AR35", "قراءات السطر الأول من ص٥٣٧"),
        ("modern", PLAN + " " + BEFORE, "S426 S427", "witnesses.html#W73", "الرسم التاريخي وصورة الدير"),
        ("contemporary", SURVEY, "S428", "witnesses.html#W73", "معاينة الواجهتين سنة ٢٠٢١"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("soubat-plans-and-rugia-reviews.json"))


def add_comparisons(data):
    comparison = next(row for row in data["comparisons"] if row["id"] == "W73")
    comparison["finding"] = PLAN + " " + DATE_FINDING + " " + comparison["finding"] + " " + SURVEY
    comparison["links"].extend([
        ("map.html#L50", "بطاقة دير سوباط"), ("timeline.html#T351", "المخطط والرسمان"),
        ("timeline.html#T353", "تقرير سنة ٢٠٢١"),
    ])
    comparison["direct"].update({"S426": VOGUE_PLAN, "S427": HERITAGE_PHOTO, "S428": HPI + "#page=2"})
    comparison["sides"].insert(0, (
        "S426", "اللوحات ٥١–٥٣، الملف ص٢٨١ و٢٨٣ و٢٨٥", "مخطط ومقطع ورسمان",
        "المخطط والمقطع في ٥١، ورسم حالة المعاينة في ٥٢، ورسم الاستعادة المعمارية في ٥٣.",
        "يمثّل الرسم الأخير تصور دوتوا لهيئة المبنى.",
    ))
    comparison["sides"].insert(2, (
        "S427", "٢٠٠٩، الصورة ٥", "صورة مفهرسة",
        "لقطة من الجنوب لدير سوباط المرمم جزئيًا.", "يحدد التعليق جهة الالتقاط وموضع الدير بالنسبة إلى الخرائب.",
    ))
    comparison["sides"].insert(-1, (
        "S428", "أيلول ٢٠٢١، ص٢ و٥", "تقرير ميداني مصوّر",
        "تعيين الواجهتين الشرقية والشمالية وصور لتلف ظاهر في الجدران.",
        "الرفع الطبوغرافي والتوثيق الثلاثي الأبعاد واردان ضمن المقترحات.",
    ))
    data["comparisons"].append(dict(
        id="W74", title="Rugia بين تعيين ريحا واقتراح تل قسطون",
        question="ما الذي يثبته تسلسل الرواية، وما أساس اختلاف تعيين موضع Rugia؟",
        finding=ROUTE + " " + RUGIA,
        direct={"S423": GESTA_ROUTE, "S424": FOURDRIN_CONCLUSION},
        links=[("map.html#L01", "أريحا"), ("map.html#L09", "البارة"), ("research.html#G15", "بحث مواضع الطريق")],
        sides=[
            ("S423", "الفصلان ٣٣ و٣٤، تعليق بريهييه", "رواية معاصرة في طبعة ١٩٢٤",
             "يرد اسم Rugia قبل البارة في طريق المعرة، ويقترح المحقق مطابقته بريحا.",
             "صيغة ريحا من التعليق على النص."),
            ("S424", "ص٤٢٤–٤٢٦، دراسة ١٩٩٥", "مقابلة نصية وطبوغرافية",
             "يقترح الباحث أن تل قسطون قد يوافق الحصن المعروف باسم Rugia.",
             "تبقى المطابقة احتمالية في خاتمة الدراسة."),
        ],
    ))


def add_register_readings(data):
    samples = {sample["id"]: sample for sample in data["registerSamples"]}
    samples["AR09"]["column"] = "الموضع الثامن من اليمين"
    samples["AR22"]["note"] = "أسفل الاسم رسم يرجّح داود. يحتاج اسم الأب إلى مقابلة مستقلة."
    data["registerSamples"].append(dict(
        id="AR35", row="A537-L01", column="الموضع السابع من اليمين", reading="داود", candidate="",
        note="قراءة أولية للاسم الأول. رسم الاسم التابع تحته يحتاج إلى مقابلة مستقلة.",
    ))
    claim = next(claim for claim in data["claims"] if claim[0] == "C91")
    claim[4] = claim[4].replace("٢٧ قراءة أولية", "٢٨ قراءة أولية")
