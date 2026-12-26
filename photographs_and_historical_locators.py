"""Link archival photographs, regional gazetteers, and register locators."""

from pathlib import Path

from comparative_editions_and_local_records import add_cited_entries
from editorial_reviews import apply_gap_reviews
from kafr_lata_and_riha_sources import add_article_entries
from local_memory import sort_timeline
from wadi_ariha_and_feissel import IDLIB_MAP
from waqf_and_site_layers import SUNBUL_REPORT
from yearbook_series_and_survey_records import REVIEW_DATE


KIDNER = "https://library.harvard.edu/collections/byzantine-fieldwork-photography"
HOUSE_ONE = "https://commons.wikimedia.org/wiki/File:House_1,_Deir_Sunbul_(%D8%AF%D9%8A%D8%B1_%D8%B3%D9%86%D8%A8%D9%84),_Syria_-_South_fa%C3%A7ade_of_west_building_-_PHBZ024_2016_7108_-_Dumbarton_Oaks.jpg"
HOUSE_EAST = "https://commons.wikimedia.org/wiki/File:House_1,_Deir_Sunbul_(%D8%AF%D9%8A%D8%B1_%D8%B3%D9%86%D8%A8%D9%84),_Syria_-_East_fa%C3%A7ade_of_west_building_-_PHBZ024_2016_7126_-_Dumbarton_Oaks.jpg"
HOUSE_LAMB = "https://commons.wikimedia.org/wiki/File:House_18A,_Deir_Sunbul_(%D8%AF%D9%8A%D8%B1_%D8%B3%D9%86%D8%A8%D9%84),_Syria_-_Agnus_Dei_image_in_south_fa%C3%A7ade_of_north_building_-_PHBZ024_2016_7076_-_Dumbarton_Oaks.jpg"
CHURCH = "https://commons.wikimedia.org/wiki/File:Church,_Deir_Sunbul_(%D8%AF%D9%8A%D8%B1_%D8%B3%D9%86%D8%A8%D9%84),_Syria_-_Lintel_of_central_doorway_of_west_fa%C3%A7ade_-_PHBZ024_2016_7105_-_Dumbarton_Oaks.jpg"
HOUSES_STUDY = (
    "https://www.academia.edu/figures/35347642/figure-1-this-vmhul-piujoull-scuuyitil-lu-cavocuns-ahu"
)
HARAWI = "https://najafdesertlibrary.com/book/%D8%A7%D9%84%D8%A5%D8%B4%D8%A7%D8%B1%D8%A7%D8%AA-%D8%A5%D9%84%D9%89-%D9%85%D8%B9%D8%B1%D9%81%D8%A9-%D8%A7%D9%84%D8%B2%D9%8A%D8%A7%D8%B1%D8%A7%D8%AA/v/1/p/17"
YAQUT = "https://najafdesertlibrary.com/book/%D9%85%D8%B9%D8%AC%D9%85-%D8%A7%D9%84%D8%A8%D9%84%D8%AF%D8%A7%D9%86/v/4/p/471"
INDEX = "https://www.devletarsivleri.gov.tr/cdn?fileId=231"
KAFR_LATA_INDEX = INDEX + "#page=847"
TELMARWAN_INDEX = INDEX + "#page=1352"
INDEX_1040 = [
    (INDEX + "#page=849", "Kefr Zibva · TD 1040 ص٩٠١"),
    (INDEX + "#page=1056", "Mezraatüzziyare · TD 1040 ص٨٦٢"),
    (INDEX + "#page=1261", "Sugra · TD 1040 ص٨٤٥"),
    (TELMARWAN_INDEX, "Telmervan · TD 1040 ص٩٧٠ وTD 397 ص٦٠٦"),
    (INDEX + "#page=1431", "Yahlul · TD 1040 ص٨٦٦"),
]
SARAQEB = "https://ci.nii.ac.jp/ncid/BB05320892"
MONTIS = (
    "https://www.academia.edu/15365800/"
    "I_Montis_Analisi_di_Immagini_telerilevate_dell_area_archeologica_di_Tell_Afis_"
    "Siria_tesi_di_Specializzazione_in_Archeologia_Pisa_2007"
)
SANA = "https://sana.sy/education/2674233/"

HOUSE_FINDING = (
    "تعيّن مجموعة فرانك كيدنر المنزل ١ في دير سنبل وتفهرس صور المبنى الغربي بحسب اتجاهها. "
    "تظهر نافذتان مقوّستان وجملون في الواجهة الجنوبية، وتظهر فتحات مستطيلة وآثار طابقين في الواجهة الشرقية. "
    "ويؤكد شرح الشكل ١ في دراسة كارترولي وباتساكي تعيين الواجهة الجنوبية. "
    "يبقى ربط المنزل ١ بالبناء المصوّر في تقرير الأضرار سنة ٢٠١٧ بحاجة إلى شاهد ميداني يعيّنه."
)
LAMB_FINDING = (
    "تضع بطاقة الصورة نحت الحمل على الواجهة الجنوبية للمبنى الشمالي من المنزل ١٨أ. "
    "ويظهر في الصورة رسم الحمل المحفور على مدماك حجري. يساعد رقم المنزل واتجاه الواجهة في تتبّع القطعة "
    "في سجل الموقع، ويحتاج وضعها الحالي إلى معاينة."
)
CHURCH_FINDING = (
    "تعيّن البطاقة عتبة الباب الأوسط في الواجهة الغربية لكنيسة دير سنبل. "
    "وتبيّن اللقطة شريطًا من زخارف نباتية فوق الفتحة. تستكمل الصورة مسح بتلر للكنيسة بتعيين عنصر محدد من الواجهة."
)
HARAWI_FINDING = (
    "يورد الهروي كفر نجد في سياق زيارات حلب وأعمالها ويسمّي الموضع المائي بئرًا. "
    "وينقل رواية محلية مرتبطة بزيارة البئر. وصف ابن العديم موقع البئر غرب القرية، "
    "ثم ذكر ابن شداد أنه عاينها. تتفق هذه النصوص في ذكر البئر، ويبقى موضعها الحالي قيد البحث."
)
YAQUT_FINDING = (
    "يضع ياقوت كفرنَجَد في جبل السماق من أعمال حلب ويصف فيها عينًا جارية. "
    "ويحفظ في نقلٍ عن النجيرمي صيغة بتسكين الجيم. ويفرد لكفرنَغْد مدخلًا تاليًا يضعه في قرى حمص. "
    "يُسجّل وصف العين مع أوصاف البئر في الشواهد الأخرى، وتحتاج المطابقة بينهما إلى قرينة موضعية."
)
REGISTER_FINDING = (
    "يفهرس دليل الأسماء قرية Kefr Lata ومزرعتها في جبل بني عليم بصفحتين من TD 397، "
    "ومزرعة تحمل الرسم نفسه في ناحية مطَخ بصفحة ١٣٥. ويضع رسم Telmervan في الروج في TD 397 ص٦٠٦ "
    "وفي سرمين في TD 1040 ص٩٧٠. وفي TD 1040 يحيل الدليل إلى قرية Kefr Zibva في جبل السماق ص٩٠١، "
    "وإلى ثلاثة قيود في الروج في ص٨٤٥ و٨٦٢ و٨٦٦. تُستخدم الصفحات لطلب القيود ومقابلة رسمها وتبعيتها."
)
SARAQEB_FINDING = (
    "تعيّن بطاقة مكتبة جامعة طوكيو ورقة سراقب الفرنسية لسنة ١٩٤٣ بمقياس ١:٥٠٬٠٠٠ "
    "ورقم سلسلة 35-D-9 ورمز N.I. 37 XIX.4d. وتدوّن البطاقة تعليمة شبكة لامبرت الخاصة بالجزء الجنوبي من الورقة. "
    "يتيح رقم الورقة طلبها إلى جانب إدلب 35-D-8 عند تعقّب مواضع المنطقة في الخرائط."
)
MAPS_FINDING = (
    "استخدمت دراسة تل آفس ورقتَي سراقب وإدلب الفرنسيتين من السلسلة ذاتها، "
    "وتحدّد أن الجزء الغربي من نطاق الدراسة يقع في ورقة إدلب. وتصف الورقتين بإسقاط لامبرت ومرجع دير الزور، "
    "ثم تشرح تصحيح المطابقة بعد التحويل إلى UTM. يفيد وصف الشبكة في معايرة الورقتين عند الحصول على صورهما."
)
VISIT_FINDING = (
    "وثّقت سانا يوم ٢٤ كانون الأول ٢٠٢٦ جولة ميدانية لطلاب التعليم والتدريب السياحي والفندقي في حلب شملت "
    "متحف معرة النعمان وسرجيلا والبارة. وذكر ممثل أحد مراكز التدريب مشاركة أكثر من ثلاثمئة طالب وطالبة، "
    "وأكد طالب مشارك زيارة سرجيلا في شهادته للوكالة."
)


def add_photographs_and_historical_locators(data):
    add_cited_entries(data, REVIEW_DATE, [
        ("S558", "C544", "T483", "ancient", "العمارة السكنية في دير سنبل",
         "العصر البيزنطي المبكر، سياق المبنى", None, "واجهتا المبنى الغربي من المنزل ١ في دير سنبل",
         HOUSE_FINDING, KIDNER, HOUSE_ONE, "reference",
         "فرانك كيدنر، دمبارتون أوكس، PHBZ024 2016 7108 و7126؛ كارترولي وباتساكي، EVA 2021، الشكل ١.",
         "S558", "S228", "L38", "G15", "", "سياق العمارة الأثرية",
         "verified", "قوبلت صورتا الواجهتين ببطاقتيهما ووصف الشكل المنشور."),
        ("S559", "C545", "T484", "ancient", "زخارف العمارة السكنية",
         "العصر البيزنطي المبكر، سياق الموقع", None, "نحت الحمل في المنزل ١٨أ بدير سنبل",
         LAMB_FINDING, KIDNER, HOUSE_LAMB, "reference",
         "فرانك كيدنر، دمبارتون أوكس، PHBZ024 2016 7076، الوجه الجنوبي للمبنى الشمالي.",
         "S558", "", "L38", "G15", "", "سياق العمارة الأثرية",
         "verified", "قُرئ رقم المنزل والواجهة وطوبقا مع لقطة النحت."),
        ("S560", "C546", "T485", "ancient", "عمارة الكنائس في دير سنبل",
         "العصر البيزنطي المبكر، سياق الكنيسة", None, "عتبة الباب الغربي الأوسط لكنيسة دير سنبل",
         CHURCH_FINDING, KIDNER, CHURCH, "reference",
         "فرانك كيدنر، دمبارتون أوكس، PHBZ024 2016 7105، عتبة الباب الغربي الأوسط.",
         "S558", "S226", "L38", "G15", "", "سياق عمارة الكنيسة",
         "verified", "قوبلت الزخرفة في الصورة بتعيين الباب في البطاقة."),
        ("S561", "C547", "T486", "medieval", "المياه والزيارات في كفر نجد",
         "أواخر القرن السادس وأوائل السابع الهجري، عصر الهروي", None, "بئر كفر نجد في كتاب الهروي",
         HARAWI_FINDING, HARAWI, HARAWI, "edition",
         "أبو الحسن الهروي، الإشارات إلى معرفة الزيارات، تحقيق علي عمر، ٢٠٠٢، ص١٧، عنوان كفر نجد.",
         "S561", "S185 S201 S155", "L33 L35", "G10 G15", "", "عصر المؤلف",
         "verified", "قُرئ المدخل في طبعة علي عمر. وصف الموقع الغربي من ابن العديم."),
        ("S562", "C548", "T487", "medieval", "ضبط كفر نجد وتبعيتها في معجم البلدان",
         "القرن الثالث عشر الميلادي، عصر تدوين معجم البلدان", (1200, 1299), "كفر نجد والعين الجارية عند ياقوت",
         YAQUT_FINDING, YAQUT, YAQUT, "edition",
         "ياقوت الحموي، معجم البلدان، دار صادر، ج٤ ص٤٧١، مدخلا كفرنجد وكفرنغد.",
         "S101", "S561 S185 S201", "L33 L35", "G10 G15", "", "عصر تدوين المعجم",
         "verified", "قُرئ ضبط الاسمين وتبعية كل موضع ووصف الماء. موضع العين قيد التحقيق."),
        ("S563", "C549", "T488", "early", "تمييز أسماء القرى والمزارع في فهارس التحرير",
         "١٥٣٠–١٥٥٦م، نطاق الفهرس المنشور", (1530, 1556), "كفرلاتا وتل مروان وإحالات قرى الروج في الفهرس العثماني",
         REGISTER_FINDING, INDEX, KAFR_LATA_INDEX, "reference",
         "Osmanlı Yer Adları II، الأرشيف العثماني، ٢٠١٣، ص٨٣٩ و٨٤١ و١٠٤٨ و١٢٥٣ و١٣٤٤ و١٤٢٣؛ "
         "الملف ص٨٤٧ و٨٤٩ و١٠٥٦ و١٢٦١ و١٣٥٢ و١٤٣١.",
         "S563", "S359 S360 S04", "L01 L03", "G02 G03 G15", "td1040", "مدى الفهرس المنشور",
         "indirect", "قُرئت الأسماء والصفحات في الفهرس الرسمي. صور صفحات التحرير المشار إليها قيد الطلب."),
        ("S564", "C550", "T489", "modern", "فهارس الخرائط التاريخية",
         "١٩٤٣م، سنة طبع الورقة في الفهرس", (1943, 1943), "ورقة سراقب 35-D-9 لدى مكتبة جامعة طوكيو",
         SARAQEB_FINDING, SARAQEB, SARAQEB, "catalog",
         "CiNii BB05320892؛ Levant 1:50,000، N.I. 37 XIX.4d، الرمز 35-D-9، سنة الطبع ١٩٤٣.",
         "S564", "S476", "L02", "G15", "", "سنة طبع الورقة بحسب الفهرس",
         "indirect", "قُرئت بطاقة الحافظ وتعليمة شبكة الورقة. صورة الورقة قيد الوصول."),
        ("S565", "C551", "T490", "modern", "معايرة خرائط إدلب وسراقب التاريخية",
         "١٩٤٣–١٩٤٤م، تاريخا الورقتين في بطاقتي الحفظ", (1943, 1944), "ورقتا إدلب وسراقب في دراسة تل آفس",
         MAPS_FINDING, MONTIS, MONTIS, "study",
         "إ. مونتيس، Analisi di Immagini telerilevate dell’area archeologica di Tell Afis، بيزا ٢٠٠٧، ص٣٨–٤٠، القسم 3.2.3.",
         "S565", "S476 S564", "L02", "G15", "", "تاريخا الورقتين بحسب بطاقتي الحفظ",
         "indirect", "قُرئ وصف الشبكة وأرقام الورقتين في الدراسة وقوبلت بالبطاقتين."),
        ("S566", "C552", "T491", "modern", "التعليم التراثي في جبل الزاوية",
         "٢٤ كانون الأول ٢٠٢٦م، تاريخ الجولة في الخبر", (2026, 2026), "جولة طلاب السياحة والفندقة إلى سرجيلا والبارة",
         VISIT_FINDING, SANA, SANA, "reference",
         "الوكالة العربية السورية للأنباء، إدلب، ٢٤ كانون الأول ٢٠٢٦؛ تصريح محمد جنيدي وشهادة طالب مشارك.",
         "S566", "S556 S548", "L09 L32", "G15", "", "تاريخ الجولة في الخبر",
         "verified", "قُرئ الخبر وشهادتا المسار والمشاركة. العدد من تصريح ممثل مركز تدريب."),
    ])
    next(row for row in data["sources"] if row["id"] == "S564").update(
        accessCode="partial", kind="بطاقة الحافظ"
    )
    add_photographic_evidence(data)
    add_comparisons(data)
    add_article_entries(data, [
        ("ancient", HOUSE_FINDING + " " + LAMB_FINDING + " " + CHURCH_FINDING,
         "S558 S559 S560", "witnesses.html#W101", "المنزلان ١ و١٨أ وعتبة الكنيسة في دير سنبل"),
        ("medieval", HARAWI_FINDING + " " + YAQUT_FINDING, "S561 S562",
         "witnesses.html#W27", "بئر كفر نجد وعينها عند الهروي وياقوت"),
        ("ottoman", REGISTER_FINDING, "S563", "witnesses.html#W102", "القيود المتشابهة وإحالات دفتر ١٠٤٠"),
        ("modern", SARAQEB_FINDING + " " + MAPS_FINDING, "S564 S565",
         "witnesses.html#W103", "الخرائط الفرنسية بين إدلب وسراقب"),
        ("contemporary", VISIT_FINDING, "S566", "timeline.html#T491", "جولة سرجيلا والبارة في كانون الأول ٢٠٢٦"),
    ])
    sort_timeline(data)
    apply_gap_reviews(data, Path("photographs-and-historical-locators-reviews.json"))


def add_photographic_evidence(data):
    rights = "فرانك كيدنر، دمبارتون أوكس، أمناء جامعة هارفارد؛ ترخيص CC BY-SA 4.0 بحسب بطاقة الصورة."
    for key, category, title, detail, refs, locator, url, limit in [
        ("D127", "historical-photo", "الواجهة الجنوبية للمنزل ١ في دير سنبل",
         HOUSE_FINDING, "S558 S228", "PHBZ024 2016 7108؛ الواجهة الشرقية في 7126.", HOUSE_ONE,
         "تعيين البناء في تقرير ٢٠١٧ يحتاج إلى شاهد إضافي."),
        ("D128", "historical-photo", "نحت الحمل في واجهة المنزل ١٨أ",
         LAMB_FINDING, "S559", "PHBZ024 2016 7076؛ الواجهة الجنوبية للمبنى الشمالي.", HOUSE_LAMB,
         "تعيين النحت واتجاه الجدار من بطاقة الصورة. الحالة الراهنة قيد البحث."),
        ("D129", "historical-photo", "عتبة باب كنيسة دير سنبل الأوسط",
         CHURCH_FINDING, "S560 S226", "PHBZ024 2016 7105؛ الواجهة الغربية.", CHURCH,
         "يُستخدم وصف الباب لتعيين اللقطة. يحتاج وضع العتبة الحالي إلى معاينة."),
    ]:
        data["evidence"].append(dict(
            id=key, category=category, title=title, detail=detail, refs=refs, locator=locator,
            url=url, period="عمارة أواخر العصور القديمة، تصوير فرانك كيدنر",
            state="linked-scan", limit=limit, rights=rights,
        ))


def add_comparisons(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    water = comparisons["W27"]
    water.setdefault("direct", {}).update(S561=HARAWI, S562=YAQUT)
    water["finding"] += " " + HARAWI_FINDING + " " + YAQUT_FINDING
    water["sides"].extend([
        ("S561", "الإشارات، ص١٧", "وصف زيارة",
         "يسمّي موضع الماء بئرًا وينقل رواية محلية.", "تعيين البئر غرب القرية من نص ابن العديم."),
        ("S562", "معجم البلدان، ج٤ ص٤٧١", "وصف جغرافي وضبط الاسم",
         "يذكر عينًا جارية في جبل السماق، ويفصل كفرنغد الحمصية في مدخل مستقل.",
         "اتحاد العين والبئر يحتاج إلى قرينة على موضعهما."),
    ])
    comparisons["W36"]["links"].append(("witnesses.html#W101", "صور فرانك كيدنر وتعيين واجهات دير سنبل"))
    data["comparisons"].extend([
        dict(id="W101", title="المنزلان والكنيسة في صور دير سنبل الأرشيفية",
             question="أي جزء من الموقع تعيّنه كل لقطة، وأين يبدأ توثيق الضرر الميداني؟",
             finding=HOUSE_FINDING + " " + LAMB_FINDING + " " + CHURCH_FINDING,
             direct={"S558": HOUSE_ONE, "S559": HOUSE_LAMB, "S560": CHURCH,
                     "S228": SUNBUL_REPORT + "#page=3"},
             links=[("evidence.html#D127", "المنزل ١"), ("evidence.html#D128", "المنزل ١٨أ"),
                    ("evidence.html#D129", "عتبة الكنيسة"), (HOUSE_EAST, "الواجهة الشرقية للمنزل ١"),
                    (HOUSES_STUDY, "الشكل ١ في دراسة ٢٠٢١"), ("witnesses.html#W36", "تقرير الأضرار")],
             sides=[
                 ("S558", "7108 جنوبًا و7126 شرقًا؛ دراسة ٢٠٢١، الشكل ١", "صورتا واجهتين",
                  "تثبت البطاقتان اتجاه الواجهتين ورقم المبنى.", "تعيين بناء تقرير ٢٠١٧ يحتاج إلى مطابقة ميدانية."),
                 ("S559", "7076", "صورة تفصيل نحت",
                  "يقع الحمل في جدار المبنى الشمالي من المنزل ١٨أ.", "الحالة الحالية للقطعة قيد البحث."),
                 ("S560", "7105", "صورة عتبة",
                  "تظهر زخارف فوق الباب الأوسط الغربي للكنيسة.", "الحالة الحالية للعتبة قيد البحث."),
                 ("S228", "ص٢–٤", "صور مسح للأضرار",
                  "يُظهر التقرير البناء الذي عاينه الفريق قبل هدمه وبعده.", "تسمية المبنى برقم كيدنر تحتاج شاهدًا إضافيًا."),
             ]),
        dict(id="W102", title="تمييز قيود كفرلاتا وتل مروان في فهارس التحرير",
             question="كيف يُستخدم رقم الصفحة والناحية في تمييز القيود ذات الأسماء المتشابهة؟",
             finding=REGISTER_FINDING, direct={"S563": KAFR_LATA_INDEX},
             links=[("archive-access.html#A46", "إحالات طلب صفحات الدفترين"), ("td397.html", "قيود تحرير ٣٩٧")],
             sides=[
                 ("S563", "الفهرس، ص٨٣٩ و١٣٤٤", "فهارس إحالات",
                  "يميّز كفرلاتا مطَخ عن قيدي جبل بني عليم ويضع تل مروان في ناحيتين بحسب الدفتر.",
                  "تُراجع الصفحات نفسها قبل تقرير النقل الإداري أو مطابقة الموضع."),
                 ("S359", "TD 397 ص٥٧٦", "قيد قرية",
                  "ترد كفرلاتا قريةً في جبل بني عليم.", "هذا القيد يخص الناحية المذكورة في رأسه."),
                 ("S360", "TD 397 ص٥٧٨", "قيد مزرعة",
                  "ترد كفرلاتا مزرعةً في جبل بني عليم.", "تحتاج مقابلة قيد مطَخ إلى ص١٣٥."),
             ]),
        dict(id="W103", title="ورقتا إدلب وسراقب في فهرس الخرائط ودراسة تل آفس",
             question="ما الورقتان اللتان يلزم الرجوع إليهما، وبأي شبكة تُقرأ إحداثياتهما؟",
             finding=SARAQEB_FINDING + " " + MAPS_FINDING,
             direct={"S476": IDLIB_MAP, "S564": SARAQEB, "S565": MONTIS},
             links=[("archive-access.html#A34", "طريق الوصول إلى الورقتين")],
             sides=[
                 ("S476", "N.I. 37 XIX.4c؛ 35-D-8", "بطاقة ورقة إدلب",
                  "تعيّن البطاقة طبعة ١٩٤٤ ورقم المقتنى.", "صورة الورقة قيد الوصول."),
                 ("S564", "N.I. 37 XIX.4d؛ 35-D-9", "بطاقة ورقة سراقب",
                  "تعيّن البطاقة طبعة ١٩٤٣ وتعليمة شبكة لامبرت.", "صورة الورقة قيد الوصول."),
                 ("S565", "ص٣٨–٤٠، القسم 3.2.3", "دراسة معايرة",
                  "تشرح الدراسة طريقة إعادة الإسقاط وضبط المطابقة في نطاق تل آفس.",
                  "تُختبر دقة المطابقة محليًا عند الحصول على الورقتين."),
             ]),
    ])
