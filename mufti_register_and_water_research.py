"""Mufti registers and water records across the archive's periods."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from map_and_inscription_research import HAMA_MAP

YILDIZ = "https://www.academia.edu/63826337/%C5%9EEYH%C3%9CL%C4%B0SLAMLIK_BELGELER%C4%B0NDE_HZ_PEYGAMBER_%C4%B0N_%C4%B0LM%C3%8E_M%C4%B0RASI_1879_1924_YILLARI_SEYY%C4%B0D_ULEMA_B%C4%B0YOGRAF%C4%B0LER%C4%B0"
YILDIZ_CATALOG = "https://tezara.org/theses/465693"
ISAM_MUFTIS = "https://www.isam.org.tr/uploads/659556bdd2ff6.pdf"
ISAM_ACCESS = "https://bulten.isam.org.tr/kisisel-arsivler-neden-onemli/"
PROMOTION = "https://syrmh.com/2022/07/13/%D9%85%D9%86-%D8%A7%D9%84%D8%A3%D8%B1%D8%B4%D9%8A%D9%81-%D8%A7%D9%84%D8%B9%D8%AB%D9%85%D8%A7%D9%86%D9%8A-1895-%D8%AA%D8%B1%D9%81%D9%8A%D8%B9-%D8%B9%D8%A8%D8%AF-%D8%A7%D9%84%D8%B1%D8%AD%D9%85%D9%86/"
PROMOTION_IMAGE = "https://syrmh.com/wp-content/uploads/2022/07/%D8%AA%D8%B1%D9%81%D9%8A%D8%B9-%D8%B9%D8%A8%D8%AF-%D8%A7%D9%84%D8%B1%D8%AD%D9%85%D9%86-%D8%A7%D9%84%D9%83%D9%88%D8%A7%D9%83%D8%A8%D9%8A-%D8%B3%D9%88%D8%B1%D9%8A%D8%A9-1895.png"
BIB_ALEX = "https://dar.bibalex.org/ar/BookDetail/BookDetail.aspx?keyword=DAF-Job%3A94127&queryParam=id"
NUR_1306 = "https://viewer2.bibalex.org/BookViewer/?locale=ar&EnableLogin=True&book_id=DAF-Job:94127&keyword="
ATATURK_NUR = (
    "https://ataturkkitapligi.ibb.gov.tr/Content/publications/89/"
    "istanbul_belediye_kutuphanesi_alfabetik_katalogu_i_osman_ergin_kitaplari_arapca_ve_farsca_basma_eserler.pdf#page=267"
)
MUSEUM = "https://www.cervantesvirtual.com/bib/portal/simulacraromae/venecia/concordia/07_museo38-49.pdf#page=3"
HARAWI = "https://ablibrary.net/book_content/b/9772/17?lang=en"
QAZWINI = "https://qurangallery.com/maktabah/book/9631/p/125#:~:text=كفرنجد"
FOCUS_WATER = "https://focusaleppo.com/2019/12/06/%D8%AA%D9%82%D9%84%D9%8A%D8%B5-%D8%A7%D9%84%D8%AF%D8%B9%D9%85-%D8%A7%D9%84%D8%B2%D8%B1%D8%A7%D8%B9%D9%8A-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D9%85%D8%A7%D9%84-%D8%A7%D9%84%D8%B3%D9%88%D8%B1%D9%8A-%D9%88/"
TANKER = "https://syrianmemory.org/archive/documents/64a33739ed3a5f0001f0960b"

APPOINTMENTS = [
    ("P38", "السيد محمد أفندي أديب زاده", "Edibzâde Seyyid Mehmed Efendi", "٢١ شعبان ١٢٣٨هـ", "وفاة"),
    ("P39", "السيد مصطفى أفندي أديب زاده", "Edibzâde Seyyid Mustafa Efendi", "جمادى الآخرة ١٢٥٧هـ", "السبب غير مبيّن في الجدول"),
    ("P40", "السيد الشيخ أحمد ديب أفندي", "Seyyid Şeyh Ahmed Dîb Efendi", "٢١ شوال ١٢٦٠هـ", "وفاة، وذكره الجدول عمّ مصطفى"),
    ("P41", "هلال أفندي جوهري زاده", "Cevherizâde Hilal Efendi", "٩ ربيع الأول ١٢٧٥هـ", "استقالة"),
    ("P42", "أحمد أفندي", "Ahmed Efendi", "٢ رجب ١٢٨٠هـ", "السبب غير مبيّن في الجدول"),
]
ARIHA_MUFTIS = (
    "تنقل إسرا يلدز جدولًا بخمسة تعيينات للإفتاء في أريحا من ١٢٣٨ إلى ١٢٨٠هـ. "
    "يبدأ بمحمد أديب زاده، ثم مصطفى أديب زاده، فالشيخ أحمد ديب الذي يصفه الجدول بعمّ مصطفى، ثم هلال جوهري زاده وأحمد أفندي. "
    "تحيل الباحثة إلى الدفتر ٣٥، ورقة ٥٦أ، والدفتر ٣٦، ص١٤٣. ويتطلب التحقق من صلة أحمد ديب بالمكتبة التي ترد باسم شيخ ديب وثيقة وقف أو تملك."
)
NURI_CAREER = (
    "تعتمد ترجمة إسرا يلدز على ملف أحوال محمد نوري رقم ١٢٨/٩، رقم القيد الأصلي ١٦١٨. "
    "تذكر مولده بأريحا سنة ١٨٥١م وتلقيه العلم فيها ثم في حلب. وتسمّي والده المفتي مصطفى وأخاه أحمد، مفتي إدلب الذي أخذ عنه. "
    "ذكر محمد نوري في ورقة أحواله أن أجداده اشتغلوا بالإفتاء في سورية منذ نحو ١٦٠٥م. "
    "ويميز جدول يلدز تعيينه في إفتاء قضاء إدلب في ١٦ ربيع الأول ١٣٢٤هـ من شواهد إفتاء أريحا."
)
NURI_PROMOTION = (
    "تظهر في صورة تذكرة المشيخة تسمية مفتي زاده محمد نوري أفندي وترفيعه من رتبة إزمير المجرّدة إلى رتبة أدرنة. "
    "وتقدّمه التذكرة بين علماء قصبة إدلب. يؤرخ الناشر التذكرة في ٢٨ شعبان ١٣١٢هـ، "
    "ويذكر موافقة السلطان المثبتة في الهامش في أول رمضان ١٣١٢هـ. ويظهر رقم الحفظ Y.MTV.115/86 في إحالات يلدز إلى وثائق رتبته."
)
NURI_EDITION = (
    "تثبت بطاقة مكتبة الإسكندرية أن مطبعة محمد أفندي مصطفى نشرت نور الإنصاف سنة ١٣٠٦هـ، وتضعها في سنة ١٨٨٩م. "
    "ويعيّن فهرس مكتبة بلدية إسطنبول نسختين من الطبعة نفسها. يذكر التحقيق الحديث تقريظ محمد نوري بصفته مفتي أريحا "
    "ويذكر والده الحاج مصطفى. تأريخ التقريظ بنهاية سنة نشر الطبعة يتوقف على العثور عليه في صفحتها المصوّرة."
)
SAMSOS = (
    "يضع دليل المتحف الوطني الكونكورديزي في بورتوغروارو الشاهد الجنائزي في القسم الثالث من الجناح الأيمن، "
    "ضمن نقوش الجالية السورية، في البند الخامس. وتنسب ترجمته أوريليوس ساموس وفيرمينوس إلى قرية Magarataricha "
    "من أعمال أفاميا، وتورد شرط الأسرة عند فتح القبر. يخص ذلك منشأ الشخصين في النقش. يبقى تعيين القرية القديمة بحاجة إلى إسناد جغرافي."
)
MEDIEVAL_WATER = (
    "يذكر الهروي بئرًا في كفر نجد بكتاب الإشارات إلى معرفة الزيارات. ويسمي القزويني موردًا في القرية عين ماء حارّ، "
    "ويضعها في جبل السماق. ويسميه ابن العديم بئرًا غربي القرية. تسمح المقابلة بتتبع اختلاف وصف المورد "
    "وجهته في الكتب، ويحتاج تعيين عدد الموارد ومواقعها إلى خريطة مفصلة أو معاينة موثقة."
)
KAFR_MAP = (
    "تظهر كفر نجد بصيغة Kafer Nadjd على لوحة اللاذقية–حماة المطبوعة في نيسان ١٩٤٣، شمال غربي أريحا، "
    "إلى جوار خط الشبكة ٤٣ وجنوب المسطومة. وتظهر في خريطة أوتشا المرجعية باسم Kafr Najd في النطاق نفسه. "
    "يثبت الرسم موضع القرية في الخريطتين، وتبقى نقطة البئر التي وصفها ابن العديم غير معيّنة."
)
WATER_PUMP = (
    "في ٦ كانون الأول ٢٠١٩، نقل تقرير صحفي عن مدير المجلس المحلي في أريحا قيس منون "
    "أن مشروع مياه المدينة حصل على تجهيزات لبئر وعلى دعم بالوقود للضخ من محطة سيجر غرب إدلب. "
)
WATER_SERVICE = (
    WATER_PUMP +
    "وأصدر مجلس مدينة أريحا في أيار ٢٠٢٢ الإعلان رقم ٩٧ عن مزاد لبيع صهريج مياه بحسب فهرس الذاكرة السورية. "
    "توضح الوثيقتان نشاطين مؤرخين في خدمة المياه، وتحتاج نتيجة المزاد ومدد تشغيل الضخ إلى سجلات التنفيذ."
)

SOURCES = [
    ("S189", "إسرا يلدز، جدول مفتِي أريحا وملف أحوال محمد نوري", YILDIZ_CATALOG, YILDIZ, "study", "read",
     "جامعة إسطنبول، ٢٠١٧، رسالة 465693، ص١٧٥–١٧٩، الهوامش ٢٤٧ و٢٥١ و٢٥٥–٢٥٦. ملف أحوال ١٢٨/٩، قيد ١٦١٨.",
     "قُرئت الترجمة والجدولان من النص المنشور. يحدد النص صفحات أريحا وإدلب في دفترَي المفتين على حدة.",
     "C185 C186 C188", "G04 G05 G06", "L01 L02", "T144 T145 T147"),
    ("S190", "فارس الأتاسي، صورة تذكرة ترفيع محمد نوري أفندي سنة ١٨٩٥", PROMOTION, PROMOTION_IMAGE, "reference", "read",
     "الأرشيف العثماني COA، Y.MTV.115/86، تذكرة ٢٨ شعبان ١٣١٢هـ وردّ أول رمضان بحسب الناشر.",
     "قوبلت الصورة المنشورة في موضع الاسم وذكر إزمير وأدرنة وعبارة قصبة إدلب. تاريخ الموافقة من تقديم الناشر.",
     "C187 C188", "G04 G05 G06", "L01 L02", "T146"),
    ("S191", "إسام، فهرس دفاتر المشيخة ودفترَا المفتين ٣٥ و٣٦", ISAM_MUFTIS, ISAM_MUFTIS, "catalog", "read",
     "Şeyhülislâmlık (Bâb-ı Meşihat) Arşivi Defter Kataloğu، ص٣٣ المطبوعة، الجدول Müftü Defterleri.",
     "يقيد الرقمين العامين ٠٣٥ و٠٣٦ والرقمين الخاصين ١ و٢، ويعطي المديين الهجريين ١٢٢٥–١٢٧٥ و١٢٧٩–١٣٣٠.",
     "C185 C188", "G05 G06", "L01 L02", "T144 T147"),
    ("S192", "مكتبة الإسكندرية، فهرس طبعة نور الإنصاف سنة ١٣٠٦هـ", BIB_ALEX, NUR_1306, "catalog", "partial",
     "الأرشيف الرقمي، DAF-Job:94127، مطبعة محمد أفندي مصطفى، ١٣٠٦هـ / ١٨٨٩م في الفهرس، رقم الطلب 297.14.",
     "قُرئت بطاقة الطبعة. تعذرت قراءة صفحاتها عبر العارض في هذه المراجعة.",
     "C120 C189", "G04 G05", "L01", ""),
    ("S193", "دليل المتحف الكونكورديزي، ترجمة شاهد ساموس وفيرمينوس", MUSEUM, MUSEUM, "reference", "read",
     "Navata destra، القسم الثالث، La comunità siriaca، البند ٥، ص٣ من ملف دليل العرض.",
     "قُرئت الترجمة التي تسمي صاحبي الشاهد وقرية منشئهما. يعيّن الوصف موضع الشاهد في ترتيب العرض.",
     "C181 C190", "G15", "L01 L14", "T121"),
    ("S194", "الهروي، بئر كفر نجد في الإشارات إلى معرفة الزيارات", HARAWI, HARAWI, "reference", "read",
     "الإشارات إلى معرفة الزيارات، تحقيق علي عمر، ص١٧، مادة كفر نجد.",
     "قُرئت تسمية القرية وموردها بئرًا في وصف زيارة المكان.",
     "C191", "G10 G15", "L33", "T143"),
    ("S195", "القزويني، مورد ماء كفر نجد في آثار البلاد", QAZWINI, QAZWINI, "reference", "read",
     "آثار البلاد وأخبار العباد، ص٢٤٩، مادة كفرنجد.",
     "يصف المورد بأنه عين ماء حارّ ويضع القرية في جبل السماق. تُقرأ العبارة وصفًا تاريخيًا.",
     "C191", "G10 G15", "L33", "T143"),
    ("S196", "فوكس حلب، تصريح مدير مجلس أريحا عن مشروع المياه سنة ٢٠١٩", FOCUS_WATER, FOCUS_WATER, "reference", "read",
     "٦ كانون الأول ٢٠١٩، فقرة «دعم متفرق»، تصريح قيس منون.",
     "قُرئ ذكر تجهيز بئر لمياه المدينة ودعم الضخ من محطة سيجر بالوقود.",
     "C193", "G10 G15", "L01", "T148"),
    ("S197", "الذاكرة السورية، إعلان مجلس أريحا رقم ٩٧ عن مزاد صهريج مياه", TANKER, TANKER, "catalog", "partial",
     "٢٢ أيار ٢٠٢٢، SMI/A200/589788، الإعلان رقم ٩٧.",
     "قُرئ عنوان وثيقة المزاد وتاريخ إصدارها والجهة المحددة في الفهرس.",
     "C193", "G10 G15", "L01", "T149"),
]


def add_mufti_register_and_water_research(data, date):
    for key, title, url, direct, kind, access, locator, scope, claims, gaps, places, events in SOURCES:
        data["sources"].append(dict(
            id=key, title=title, url=url, direct=direct, detail=locator, type=kind,
            kind="شاهد موثّق", access="صورة أو نص أو فهرس منشور", available=scope, accessCode=access,
            statusDate=date, checkScope=scope, workKey="S130" if key == "S192" else key,
            sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        ))
    add_mufti_records(data)
    add_evidence_and_comparison(data)
    update_history(data)
    apply_gap_reviews(data, Path("mufti-register-and-water-reviews.json"))
    gaps = {record["id"]: record for record in data["gaps"]}
    for key, refs in [("G04", "C185 C186"), ("G05", "C185 C186 C187 C188 C189"),
                      ("G06", "C185 C186 C188"), ("G10", "C191 C192 C193"), ("G15", "C190 C191 C192 C193")]:
        gaps[key]["claims"] += " " + refs
    gaps["G05"]["known"] += " يورد جدول المشيخة المنشور خمس توليات في أريحا، ويحدد ملف أحوال محمد نوري صلته بأبيه مصطفى وأخيه أحمد."


def add_mufti_records(data):
    data["lateKinds"]["appointment"] = "تراجم وظيفية وتعيينات"
    data["lateStates"]["archive-scan"] = "صورة الوثيقة مقابلة"
    entries = [
        ("R28", "١٢٣٨–١٢٨٠هـ", "تعيينات الإفتاء في أريحا في جدول المشيخة", "المشيخة، ٣٥ ورقة ٥٦أ و٣٦ ص١٤٣؛ يلدز ص١٧٨–١٧٩",
         "S189 S191", "text", ARIHA_MUFTIS, "قُرئ جدول الرسالة. يلزم طلب صور الدفترين لضبط الرسم والحقول الخالية.", YILDIZ),
        ("R29", "١٨٥١م، الميلاد في ملف الأحوال", "ملف أحوال محمد نوري أفندي",
         "ملفات الأحوال، ١٢٨/٩، القيد الأصلي ١٦١٨؛ يلدز ص١٧٥–١٧٨",
         "S189 S130", "text", NURI_CAREER, "تحتاج إحالته إلى سلسلة إفتاء الأسرة منذ نحو ١٦٠٥م إلى قيود مستقلة للأجيال.", YILDIZ),
        ("R30", "٢٨ شعبان وأول رمضان ١٣١٢هـ / شباط ١٨٩٥م", "تذكرة ترفيع محمد نوري إلى رتبة أدرنة",
         "COA Y.MTV.115/86، متن صورة التذكرة", "S190 S189", "archive-scan", NURI_PROMOTION,
         "قوبل متن الصورة المنشورة. توقيت الموافقة بحسب هامش يذكره الناشر. الرتبة العلمية موضع القيد.", PROMOTION_IMAGE),
        ("R31", "١٦ ربيع الأول ١٣٢٤هـ / ١٩٠٦م", "تعيين محمد نوري في إفتاء قضاء إدلب",
         "المشيخة، ٣٥ ورقة ٤٨ب و٣٦ ص١١٥؛ يلدز ص١٧٨، الصف السابع",
         "S189 S191", "text", "يضع جدول مفتِي إدلب تولية محمد نوري مفتي زاده في ١٦ ربيع الأول ١٣٢٤هـ ويذكر العزل سببًا لانتهاء الولاية.",
         "يخص الجدول قضاء إدلب. ترد إشارة إلى منشور التعيين في التفريغ، وتلزم صورته لتوثيق نصه وتاريخه المستقل.", YILDIZ),
    ]
    records = {}
    for key, period, title, locator, refs, state, detail, limit, url in entries:
        records[key] = dict(id=key, kind="appointment", period=period, title=title, locator=locator, refs=refs,
                            state=state, detail=detail, limit=limit, url=url)
    data["lateRecords"].extend(records.values())
    data["muftiAppointments"] = [
        dict(person=key, name=name, spelling=spelling, date=date, note=note)
        for key, name, spelling, date, note in APPOINTMENTS
    ]
    for key, name, spelling, period, note in APPOINTMENTS:
        data["latePeople"].append(dict(id=key, name=name, latin=spelling, record="R28", period=period,
                                       role="مفتٍ في جدول أريحا", scope="تاريخ تعيين بحسب نقل جدول المشيخة.",
                                       note=note, refs="S189 S191", locator=records["R28"]["locator"],
                                       state="text", kind="appointment"))
    for key, name, spelling, record, role, scope, note in [
        ("P43", "محمد نوري أفندي مفتي زاده", "Seyyid Mehmed Nuri Efendi", "R29", "صاحب ملف أحوال لدى المشيخة",
         "تذكر الدراسة مولده وتعلمه في أريحا ورحلته إلى حلب.", "تُقابل هويته مع اسمه ولقبه في السالنامات وصورة تذكرة الترفيع."),
        ("P44", "مصطفى أفندي", "Müftü Mustafa Efendi", "R29", "مفتٍ ووالد محمد نوري",
         "يظهر الأب في ملف أحوال نوري والتقريظ المنقول.", "تحتاج مطابقته مع مصطفى أديب زاده في جدول أريحا إلى صورة الدفتر."),
        ("P45", "أحمد أفندي", "Ahmed Efendi", "R29", "أخو محمد نوري ومفتي إدلب",
         "تذكر الدراسة أن محمد نوري أخذ عنه وبدأ العمل في تحرير مسودات الفتاوى عنده.",
         "يصف الغزي أحمد بن مصطفى بإفتاء أريحا وإدلب. تحتاج مطابقته مع قيد أحمد في ١٢٨٠هـ إلى الأصل."),
    ]:
        entry = records[record]
        data["latePeople"].append(dict(id=key, name=name, latin=spelling, record=record, period=entry["period"],
                                       role=role, scope=scope, note=note, refs=entry["refs"], locator=entry["locator"],
                                       state=entry["state"], kind=entry["kind"]))
    data["archives"].extend([
        dict(id="mesihat-mufti-35-36", year="١٨١٠–١٩١٢م تقريبًا", hijri="١٢٢٥–١٣٣٠هـ", number="MŞH I 035 / 036",
             page="أريحا ٣٥ ورقة ٥٦أ و٣٦ ص١٤٣؛ إدلب ٣٥ ورقة ٤٨ب و٣٦ ص١١٥",
             description="دفترَا تعيين المفتين. عُيّنت صفحات أريحا وإدلب بالإحالة الأكاديمية ووثقت أرقام الدفترين في فهرس إسام.",
             level="indirect", refs="S189 S191", gap="G05", originalReviewed=False),
        dict(id="mesihat-nuri-1618", year="القرن التاسع عشر وأوائل القرن العشرين", hijri="أواخر القرن الثالث عشر وأوائل الرابع عشر",
             number="Meşihat SAİD 128/9 · Sicil 1618", page="الملف ١٢٨/٩، الورقة ٢ ضمن الإحالات",
             description="ملف أحوال محمد نوري. نقلت الدراسة عن ترجمته المقدمة إلى المشيخة.",
             level="indirect", refs="S189", gap="G04", originalReviewed=False),
        dict(id="ymtv115-86", year="١٨٩٥م", hijri="١٣١٢هـ", number="Y.MTV.115/86", page="متن تذكرة المشيخة في الصورة المنشورة",
             description="ترفيع محمد نوري أفندي مفتي زاده إلى رتبة أدرنة. قوبل الاسم والرتبة بالصورة المتاحة.",
             level="verified", refs="S190 S189", gap="G06", originalReviewed=True),
    ])
    data["relationships"].append(dict(
        id="K08", era="late", places=["L01", "L02"], level="indirect",
        title="مصطفى أفندي وابناه أحمد ومحمد نوري",
        kind="أبوة وأخوّة في ملف أحوال",
        description="تسمي ترجمة ملف الأحوال مصطفى أفندي والد محمد نوري، وتذكر أن نوري تعلم على أخيه أحمد مفتي إدلب. "
                    "يذكر الغزي مفتي أريحا وإدلب أحمد بن مصطفى عند حديثه عن آل المفتي.",
        caveat="صلة محمد نوري بمصطفى وأحمد من ترجمة ملف الأحوال. تثبيت المطابقة بقيود التعيين الأقدم يحتاج إلى صورها.",
        refs="S189 S130 S20", links=[("late-ottoman.html#P44", "مصطفى"), ("late-ottoman.html#P45", "أحمد"),
                                    ("late-ottoman.html#P43", "محمد نوري"), ("archive-access.html#A21", "ملف الأحوال")],
    ))


def add_evidence_and_comparison(data):
    comparisons = {item["id"]: item for item in data["comparisons"]}
    comparisons["W23"]["sides"].append(("S193", "دليل المتحف، الجناح الأيمن، القسم الثالث، البند ٥",
                                      "ترجمة دليل العرض",
                                      "تنسب الترجمة صاحبي الشاهد إلى Magarataricha من أعمال أفاميا.",
                                      "دليل العرض يعيّن الشاهد، وتعيين القرية يحتاج إلى شاهد جغرافي."))
    comparisons["W27"]["finding"] = MEDIEVAL_WATER + " " + KAFR_MAP
    comparisons["W27"]["sides"].extend([
        ("S194", "الإشارات، ص١٧", "كتاب زيارات", "يسمي المورد بئرًا في كفر نجد.", "اتجاه البئر لا يرد في الموضع المقروء."),
        ("S195", "آثار البلاد، ص٢٤٩", "جغرافيا وصفية", "يسمي المورد عين ماء حارّ في كفر نجد بجبل السماق.",
         "تحتاج مطابقة العين بالبئر إلى شاهد ميداني."),
        ("S109", "لوحة اللاذقية–حماة، قرب خط الشبكة ٤٣ شمال غربي أريحا", "خريطة طبوغرافية من ١٩٤٣",
         "تثبت اللوحة كتابة Kafer Nadjd والموضع النسبي للقرية.", "تحديد البئر يحتاج إلى وثيقة أدق أو معاينة."),
    ])
    data["comparisons"].extend([
        dict(id="W29", title="مفتو أريحا وإدلب في دفترَي المشيخة",
             question="ما التعيينات المثبتة بالإحالة، وكيف تُميّز ولاية أريحا من ولاية إدلب؟",
             finding=ARIHA_MUFTIS + " " + NURI_CAREER,
             links=[("family-mufti.html#mufti-appointments", "جدول التعيينات الخمسة"),
                    ("late-ottoman.html#R31", "تولية إفتاء إدلب"), ("archive-access.html#A20", "طلب صور الدفترين"),
                    ("relationships.html#K08", "مصطفى وأحمد ومحمد نوري")],
             sides=[("S189", "ص١٧٨–١٧٩، الهامشان ٢٥٥ و٢٥٦", "جدولا تعيين منشوران",
                     "تختص صفحات مختلفة في كل دفتر بتعيينات أريحا وإدلب.",
                     "تحتاج أسماء المفتين وأسباب الشغور إلى مراجعة الصفحات الأصلية."),
                    ("S191", "فهرس المشيخة، ص٣٣، الأرقام ٠٣٥ و٠٣٦", "فهرس الحافظ",
                     "يثبت رقمي دفترَي المفتين وتتابعهما الزمني.", "يعين الفهرس نطاق الدفترين. مواضع المدن من دراسة يلدز."),
                    ("S20", "نهر الذهب، ج١ ص٤١٠، آل المفتي", "تاريخ محلي",
                     "يذكر أحمد بن مصطفى في إفتاء أريحا وإدلب، وتعاقب الأسرة على الإفتاء.",
                     "يتطلب وصل رواية الأسرة بكل اسم من الجدول مقابلة الأصول والعلاقات." )]),
        dict(id="W30", title="صفة محمد نوري ورتبته وتوليه إفتاء إدلب",
             question="أي مصدر يذكر كل صفة أو تاريخ؟", finding=NURI_PROMOTION + " " + NURI_EDITION,
             links=[("late-ottoman.html#R29", "ملف الأحوال"), ("late-ottoman.html#R30", "صورة التذكرة"),
                    ("late-ottoman.html#R31", "تولية إدلب"), ("archive-access.html#A22", "الطبعة الحجرية")],
             sides=[("S130", "نور الإنصاف، ص٩ من التحقيق، الملف ص١٣", "تقريظ منقول من طبعة قديمة",
                     "يسمي محمد نوري مفتي أريحا ويذكر والده الحاج مصطفى.", "تأريخ التقريظ يحتاج إلى مقابلة صفحة الطبعة."),
                    ("S192", "مكتبة الإسكندرية، DAF-Job:94127", "بطاقة الطبعة",
                     "تسجل بطاقة المكتبة تاريخ الطبعة ١٣٠٦هـ.", "تحتاج صفحة التقريظ إلى المقابلة قبل إسناد تاريخ الطبعة إليه."),
                    ("S190", "Y.MTV.115/86، متن التذكرة", "صورة تذكرة",
                     "تظهر صيغ مفتي زاده واسم محمد نوري ورتبتا إزمير وأدرنة.", "تاريخ الموافقة السلطانية من تقديم الناشر."),
                    ("S189", "ص١٧٥–١٧٩، ملف الأحوال وجدول إدلب", "ترجمة وجدول تعيين",
                     "يذكر مولده بأريحا واسم والده وأخيه وتعيينه في قضاء إدلب سنة ١٣٢٤هـ.",
                     "يحتاج ضبط ما يخص إفتاء أريحا إلى صفحات دفتر ٣٥ و٣٦ المخصصة لأريحا.")]),
    ])
    data["evidenceCategories"]["archival-copy"] = "صورة وثيقة أرشيفية"
    data["evidence"].append(dict(
        id="D25", category="archival-copy", period="١٣١٢هـ / ١٨٩٥م", title="صورة تذكرة المشيخة بترفيع محمد نوري",
        detail=NURI_PROMOTION, refs="S190 S189", locator="COA Y.MTV.115/86، صورة متن التذكرة المنشورة",
        url=PROMOTION_IMAGE, state="linked-scan", limit="قُرئ الاسم والرتبتان في الصورة المنشورة. الهامش يلزم طلب صورته كاملة.",
        rights="رابط إلى الصورة عند ناشرها، التاريخ السوري المعاصر.",
    ))


def update_history(data):
    for key, period, era, years, date_kind, title, detail, refs, claim, level, places, gaps, topic, archive, before in [
        ("T143", "أواخر القرن السادس والقرن السابع الهجري", "medieval", None, "زمن المؤلفين", "مورد كفر نجد عند الهروي والقزويني",
         MEDIEVAL_WATER, "S194 S195 S185", "C191", "verified", "L33", "G10 G15", "المياه والجغرافيا", "", "T99"),
        ("T144", "١٢٣٨–١٢٨٠هـ / ١٨٢٣–١٨٦٣م تقريبًا", "late", (1823, 1863), "تواريخ التعيين في الجدول المنشور",
         "خمسة تعيينات للإفتاء في أريحا", ARIHA_MUFTIS, "S189 S191", "C185", "indirect", "L01", "G04 G05 G06",
         "الإفتاء والتعيين", "mesihat-mufti-35-36", "T19"),
        ("T145", "١٨٥١م، الميلاد بحسب ملف الأحوال", "late", (1851, 1851), "تاريخ الميلاد المنقول",
         "محمد نوري أفندي في ملف المشيخة", NURI_CAREER, "S189 S130", "C186", "indirect", "L01 L02", "G04 G05 G06",
         "التراجم والإفتاء", "mesihat-nuri-1618", "T28"),
        ("T146", "شباط ١٨٩٥م / شعبان ورمضان ١٣١٢هـ", "late", (1895, 1895), "تاريخ التذكرة والرد بحسب الناشر",
         "ترفيع محمد نوري أفندي إلى رتبة أدرنة", NURI_PROMOTION, "S190 S189", "C187", "verified", "L01 L02", "G05 G06",
         "الرتب العلمية", "ymtv115-86", "T36"),
        ("T147", "١٦ ربيع الأول ١٣٢٤هـ / ١٩٠٦م", "late", (1906, 1906), "التاريخ في صف جدول مفتِي إدلب",
         "تعيين محمد نوري أفندي في إفتاء قضاء إدلب", "يذكر جدول إفتاء قضاء إدلب تعيين محمد نوري مفتي زاده في هذا التاريخ. "
         "ويشير نقل ملف أحواله إلى منشور التعيين بعد انتهاء نيابته القضائية في القضاء. بقيت صورة المنشور مطلوبة.",
         "S189 S191", "C188", "indirect", "L02", "G05 G06", "الإفتاء والتعيين", "mesihat-mufti-35-36", "T37"),
        ("T148", "٦ كانون الأول ٢٠١٩م", "modern", (2019, 2019), "تاريخ نشر التصريح",
         "تصريح عن مشروع ضخ مياه أريحا من محطة سيجر", WATER_PUMP.strip(), "S196", "C193", "indirect",
         "L01", "G10 G15", "خدمات المياه", "", ""),
        ("T149", "٢٢ أيار ٢٠٢٢م", "modern", (2022, 2022), "تاريخ الصدور بحسب الفهرس",
         "إعلان مجلس أريحا عن مزاد صهريج مياه", "يفهرس أرشيف الذاكرة السورية إعلان المجلس رقم ٩٧ عن مزاد لبيع صهريج مياه. "
         "تحتاج نتيجة المزاد إلى سجل تنفيذه.", "S197", "C193", "indirect", "L01", "G10 G15", "خدمات المياه", "", ""),
    ]:
        event = dict(id=key, era=era, period=period, gregorianRange=years, title=title, description=detail,
                     refs=refs, claims=claim, places=places, gaps=gaps, topic=topic, dateKind=date_kind, level=level, archive=archive)
        index = next((i for i, candidate in enumerate(data["timeline"]) if candidate["id"] == before), len(data["timeline"]))
        data["timeline"].insert(index, event)
        if key not in ("T148", "T149"):
            data["claims"].append((claim, topic, period, title, detail, level, refs))
    data["claims"].extend([
        ("C189", "فهرس الطبعات", "١٣٠٦هـ / ١٨٨٩م في الفهرس", "تعيين طبعة نور الإنصاف",
         NURI_EDITION, "indirect", "S192 S130"),
        ("C190", "النقوش", "أواخر العصور القديمة ضمن تصنيف الدليل", "شاهد Magarataricha في دليل المتحف",
         SAMSOS, "verified", "S193 S184"),
        ("C192", "الخرائط", "نيسان ١٩٤٣م", "موضع كفر نجد في لوحة اللاذقية–حماة",
         KAFR_MAP, "verified", "S109 S131"),
        ("C193", "خدمات المياه", "٢٠١٩ و٢٠٢٢م", "مشروع ضخ مياه أريحا وإعلان مزاد الصهريج",
         WATER_SERVICE, "indirect", "S196 S197"),
    ])
    data["claims"].sort(key=lambda claim: claim[0])
    events = {event["id"]: event for event in data["timeline"]}
    events["T121"]["claims"] += " C190"
    events["T121"]["refs"] += " S193"
    events["T80"]["description"] += " " + KAFR_MAP
    events["T80"]["claims"] += " C192"
    events["T80"]["places"] += " L33"
    events["T80"]["refs"] += " S131"
    sort_timeline(data)
    places = {place["id"]: place for place in data["places"]}
    places["L33"]["description"] += " " + KAFR_MAP
    places["L33"]["refs"] += " S194 S195 S109"
    places["L33"]["claims"] += " C191 C192"
    places["L33"]["coordState"] = "تعيين القرية في خريطتَي ١٩٤٣ وأوتشا، وموضع البئر غير معيّن"
    places["L01"]["refs"] += " S189 S190 S196 S197"
    places["L01"]["claims"] += " C185 C186 C187 C193"
    sources = {source["id"]: source for source in data["sources"]}
    sources["S109"]["relatedPlaces"].append("L33")
    sources["S109"]["relatedClaims"].append("C192")
    sources["S109"]["checkScope"] += " وقُرئ اسم Kafer Nadjd شمال غربي أريحا."
    sources["S131"]["relatedClaims"].append("C192")
    evidence = next(item for item in data["evidence"] if item["id"] == "D13")
    evidence["detail"] += " " + KAFR_MAP
    evidence["refs"] += " S131"
    evidence["url"] = HAMA_MAP
    articles = {article["id"]: article for article in data["articles"]}
    for key, paragraphs, href, label in [
        ("ancient", [(SAMSOS, "S193")], "witnesses.html#W23", "شاهد كونكورديا في دليل المتحف"),
        ("medieval", [(MEDIEVAL_WATER, "S194 S195")], "timeline.html#T143", "مورد كفر نجد عند الهروي والقزويني"),
        ("ottoman", [(ARIHA_MUFTIS, "S189 S191"), (NURI_PROMOTION, "S190")], "family-mufti.html#mufti-appointments", "تعيينات الإفتاء في أريحا"),
        ("modern", [(KAFR_MAP, "S109 S131")], "evidence.html#D13", "موضع كفر نجد في لوحة ١٩٤٣"),
        ("contemporary", [(WATER_SERVICE, "S196 S197")], "timeline.html#T148", "وثائق مشروع مياه أريحا"),
    ]:
        article = articles[key]
        article["text"].extend(paragraphs)
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + [ref for _, refs in paragraphs for ref in refs.split()]))
        article["related"].append((href, label))
