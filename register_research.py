"""Register positions and collated references for Ariha and its surroundings."""

from pathlib import Path

from editorial_reviews import apply_gap_reviews
from inscription_research import ISAM, SAL_BASE
from local_memory import sort_timeline
from register_positions import add_register_positions


WADDINGTON = "https://omekas.mom.fr/s/digimom/item/225"
WADDINGTON_PDF = (
    "https://www.mom.fr/digimomimage/bibnum/Textes%20classiques/"
    "DIGIMOM_049682_Inscriptions_grecques_et_latines_de_la_Syrie/PDF/"
    "DIGIMOM_049682_Inscriptions_grecques_et_latines_de_la_Syrie.pdf"
)
BUSURFUTH = "https://usul.ai/ar/t/zubdat-halab/229"
SAL1286 = f"{SAL_BASE}128600000003"
SAL1287 = f"{SAL_BASE}128700000004"
SAL1288 = f"{SAL_BASE}128800000005"
PORTER = "https://archive.org/details/ahandbookfortra13firgoog"
PORTER_PDF = "https://archive.org/download/ahandbookfortra13firgoog/ahandbookfortra13firgoog.pdf"
DECISIONS = "https://mc.dlib.nyu.edu/files/books/aub_aco003977/aub_aco003977_lo.pdf"
ROAD_REPORT = "https://sana.sy/video/2673926/"


def add_register_research(data, publication_date):
    add_register_positions(data)
    for key, title, url, direct, detail, scope, claims, gaps, places, events in [
        ("S92", "وادينغتون، نقشان تحت اسم كتل لاتا في طبعة ١٨٧٠",
         WADDINGTON, WADDINGTON_PDF + "#page=352",
         "Inscriptions grecques et latines de la Syrie، قسم XIII، ص٦٠٩، الملف ص٣٥٢، رقما ٢٦٦٧ و٢٦٦٨.",
         "قوبل رسم النقشين في صفحة النشر المبكر. اعتمد برنتس على النشر السابق في عرضه لنقش النبع رقم ٢٧٣.",
         "C79", "G10 G15", "L03", "T61"),
        ("S93", "ابن العديم، زبدة الحلب، بسرفوث وكفرلاثا في خبر واحد",
         BUSURFUTH, None,
         "الجزء الأول، ص٢٤٨ بحسب ترقيم نص أصول، سياق أواخر ٤٩٦هـ وأخبار مطلع ٤٩٧هـ.",
         "يسمي النص حصن بسرفوث وكفرلاثا وبني عليم. فيه قرينة على تمييز اسمي الموضعين في خبر واحد.",
         "C92", "G09 G15", "L03 L15 L20", "T71"),
        ("S94", "سالنامة ولاية حلب ١٢٨٦هـ، مدير ناحية أريحا",
         ISAM, SAL1286 + "#page=49",
         "العدد ٣، ص٤٩ المطبوعة والملف ص٤٩. آخر سطر من صفحة قضاء إدلب.",
         "يورد السطر أمين آغا مديرًا لناحية أريحا التابعة للقضاء المذكور.",
         "C93", "G04 G06 G15", "L01 L02", "T72"),
        ("S95", "سالنامة ولاية حلب ١٢٨٧هـ، ذكر مدير ناحية أريحا",
         ISAM, SAL1287 + "#page=38",
         "العدد ٤، ص٣٩ المطبوعة والملف ص٣٨. السطر الأخير في صفحة قضاء إدلب.",
         "تُقرأ صيغة تبعية ناحية أريحا ومنصب المدير. كتابة الاسم في آخر السطر باهتة.",
         "C93", "G06 G15", "L01 L02", "T72"),
        ("S96", "سالنامة ولاية حلب ١٢٨٨هـ، ذكر مدير ناحية أريحا",
         ISAM, SAL1288 + "#page=38",
         "العدد ٥، ص٣٨ المطبوعة والملف ص٣٨. نهاية صفحة قضاء إدلب.",
         "يظهر منصب مدير الناحية. الرسم الأولي للاسم حمد آغا ويحتاج إلى مقابلة ثانية.",
         "C93", "G06 G15", "L01 L02", "T72"),
        ("S97", "جوزياس ليزلي بورتر، دليل موراي، طريق حلب–حماة",
         PORTER, PORTER_PDF + "#page=319",
         "لندن، طبعة ١٨٦٨ المنقحة، الجزء الثاني، الطريق ٤٦ ص٥٨٢، الملف ص٣١٩.",
         "قوبل رقم ٣٬٠٠٠ لريحا في الصورة المطبوعة. ويصف الدليل مدافن كفرلاتا ونبعًا ذا قبو على أربعة أعمدة.",
         "C25 C74 C94", "G10 G11 G15", "L01 L03", "T73"),
        ("S98", "مقررات الحكومة السورية، حصة بلدية أريحا في نفقات المصلحة الفنية",
         DECISIONS, DECISIONS + "#page=36",
         "الجزء الثامن لعام ١٩٣٤، ص٣٦. القرار ٢٠٢٧ في ١٩ كانون الثاني ١٩٣٤. يحيل الجامع إلى النشرة الرسمية ص٢٠.",
         "تذكر المجموعة أريحا ضمن البلديات التي حُدّدت حصة كل منها بـ١٧ ليرة سورية.",
         "C95", "G06 G15", "L01", "T74"),
        ("S99", "سانا، إعلان انتهاء أعمال الصيانة على أوتوستراد اللاذقية–أريحا",
         ROAD_REPORT, None,
         "٢٤ كانون الأول ٢٠٢٦، تاريخ نشر الخبر المصوّر.",
         "يورد عنوان الخبر إعلان انتهاء أعمال الصيانة وتوقع وضع الطريق في الخدمة خلال أسبوع.",
         "C96", "G15", "L01", "T75"),
    ]:
        source = dict(
            id=key, title=title, type="reference", kind="شاهد موثّق", detail=detail, url=url,
            access="المصدر لدى الحافظ أو الناشر", available="الموضع المبيّن في البطاقة متاح.",
            accessCode="read", statusDate=publication_date, checkScope=scope, workKey=key,
            sharedAccess=None, relatedClaims=claims.split(), relatedGaps=gaps.split(),
            relatedPlaces=places.split(), relatedEvents=events.split(),
        )
        if direct:
            source["direct"] = direct
        data["sources"].append(source)

    data["claims"].extend([
        ["C92", "الجغرافيا والحصون", "سياق ٤٩٦–٤٩٧هـ",
         "بسرفوث وكفرلاثا وبنو عليم في خبر ابن العديم",
         "يسمي ابن العديم حصن بسرفوث ثم كفرلاثا في رواية انتقال الفرنج بينهما، ويذكر بني عليم في الخبر نفسه. يثبت النص ورود اسمَي الموضعين في رواية واحدة. تعيين موقع الحصن وعلاقته بقيد مزرعة Besirfut في ١٥٣٦ ما زالا محل بحث.",
         "verified", "S93 S27"],
        ["C93", "الإدارة", "١٢٨٦–١٢٨٨هـ",
         "ثلاث سالنامات تؤكد استمرار ذكر مدير ناحية أريحا",
         "في عدد ١٢٨٦هـ ص٤٩ أمين آغا مديرًا للناحية التابعة لإدلب. وتذكر صفحات إدلب في ١٢٨٧ و١٢٨٨هـ المنصب نفسه، مع إرجاء تحقيق رسم الاسمين في ذيل الصفحتين.",
         "verified", "S94 S95 S96"],
        ["C94", "السكان والمسالك", "١٨٦٨م، سنة طبع دليل موراي",
         "تقدير دليل موراي لسكان ريحا بنحو ٣٬٠٠٠",
         "تسجل ص٥٨٢ التقدير في الطريق ٤٦ وتضع ريحا عند السفح الشمالي لجبل الأربعين. وتصف كفرلاتا ومدافنها ونبعًا عليه قبو بأربعة أعمدة. سنة إجراء التقدير ومصدر عد السكان غير مذكورين في الفقرة.",
         "verified", "S97 S71 S61"],
        ["C95", "الإدارة والبلديات", "١٩ كانون الثاني ١٩٣٤",
         "بلدية أريحا في جدول نفقات المصلحة الفنية",
         "يسجّل ملخص القرار ٢٠٢٧ في مقررات الحكومة السورية ص٣٦ حصة ١٧ ليرة سورية لكل بلدية ضمن مجموعة تشمل أريحا. يحدد الجدول حصة من نفقات المصلحة الفنية. يحيل الجامع إلى ص٢٠ من النشرة الرسمية.",
         "verified", "S98"],
        ["C96", "الطرق والخدمات", "٢٤ كانون الأول ٢٠٢٦",
         "إعلان انتهاء الصيانة على أوتوستراد اللاذقية–أريحا",
         "نشرت سانا خبر انتهاء أعمال الصيانة على محور اللاذقية–أريحا، مع تقدير وضع الطريق في الخدمة خلال أسبوع. تاريخ الإعلان هو التاريخ الموثق في هذه البطاقة.",
         "verified", "S99"],
    ])
    update_existing_records(data)
    add_register_yearbooks(data)
    add_register_events_and_articles(data)
    add_travel_comparison(data)
    apply_gap_reviews(data, Path("register-reviews.json"))
    update_register_gaps(data)


def update_existing_records(data):
    claims = {item[0]: item for item in data["claims"]}
    claims["C25"][4] = (
        "يسجل بيدكر ٣٬٠٠٠ نسمة في ص٥٦٣ من طبعة ١٨٧٦، ويتكرر الرقم في طبعة ١٩٠٦. "
        "يقابله تقدير طومسون لنحو ٣٬٠٠٠ مسلم في وصف زيارته سنة ١٨٤٦، ورقم سكان ريحا في دليل موراي المطبوع سنة ١٨٦٨. "
        "مصدر رقم بيدكر وتاريخ رصده غير مصرح بهما."
    )
    claims["C25"][6] += " S97"
    claims["C74"][4] += " يضيف موراي سنة ١٨٦٨ وصف قبو على أربعة أعمدة وآثار حروف يونانية عند النبع."
    claims["C74"][6] += " S97"
    claims["C79"][4] += " وقوبل رسم النقش رقم ٢٦٦٧ في ص٦٠٩ من طبعة وادينغتون المبكرة."
    claims["C79"][6] += " S92"
    sources = {item["id"]: item for item in data["sources"]}
    sources["S03"]["checkScope"] += " قوبلت مناطق الأسطر الاسمية في الصور ص٥٣٥–٥٣٧."
    sources["S03"]["relatedClaims"].append("C91")
    event = next(item for item in data["timeline"] if item["id"] == "T61")
    event["refs"] += " S92"
    place = next(item for item in data["places"] if item["id"] == "L20")
    place.update(
        period="أخبار ٤٩٦–٤٩٧هـ؛ قيد مزرعة ١٥٣٦م",
        description="ذكر ابن العديم حصن بسرفوث في سياق كفرلاثا وبني عليم. يرد رسم Besirfut في اسم مزرعة تحرير ١٥٣٦. مطابقة المزرعة بموقع الحصن تحتاج شاهدًا جغرافيًا.",
        refs=place["refs"] + " S93", claims=place["claims"] + " C92", gaps="G09 G15",
    )


def add_register_yearbooks(data):
    for key, period, printed, pdf, source, url, detail, limit in [
        ("R15", "١٢٨٦هـ / ١٨٦٩–١٨٧٠م", "٤٩", "٤٩", "S94", SAL1286 + "#page=49",
         "يورد السطر الأخير من صفحة قضاء إدلب أمين آغا مديرًا لناحية أريحا التابعة له.",
         "يُثبت القيد الوظيفة وسنة النشرة. اسم الأب وتاريخ التعيين غير مذكورين."),
        ("R16", "١٢٨٧هـ / ١٨٧٠–١٨٧١م", "٣٩", "٣٨", "S95", SAL1287 + "#page=38",
         "يظهر في ذيل صفحة قضاء إدلب ذكر مدير ناحية أريحا التابعة له.",
         "رسم الاسم في نهاية السطر باهت ويحتاج إلى قراءة ثانية."),
        ("R17", "١٢٨٨هـ / ١٨٧١–١٨٧٢م", "٣٨", "٣٨", "S96", SAL1288 + "#page=38",
         "يظهر منصب مدير ناحية أريحا في أسفل صفحة قضاء إدلب. يقرأ رسم الاسم أوليًا حمد آغا.",
         "تحتاج قراءة الاسم إلى مقابلة ثانية قبل فهرسته ضمن أسماء الأشخاص."),
    ]:
        data["lateRecords"].append(dict(
            id=key, kind="salname", period=period, title=f"سالنامة {period.split(' / ')[0]}، مدير ناحية أريحا",
            locator=f"ص{printed} المطبوعة؛ الملف ص{pdf}", refs=source, state="facsimile", url=url,
            detail=detail, limit=limit,
        ))
    data["latePeople"].append(dict(
        id="P27", name="أمين آغا", latin="Emin Ağa", period="١٢٨٦هـ / ١٨٦٩–١٨٧٠م",
        record="R15", role="مدير ناحية أريحا", scope="ناحية أريحا التابعة لقضاء إدلب",
        note="قيد وظيفي. اسم الأب غير مذكور.", refs="S94", locator="ص٤٩ المطبوعة؛ الملف ص٤٩",
        state="facsimile", kind="salname",
    ))


def add_register_events_and_articles(data):
    for before, key, era, period, years, title, description, refs, claims, places, topic, date_kind, gaps in [
        ("T66", "T71", "medieval", "سياق ٤٩٦–٤٩٧هـ / ١١٠٢–١١٠٤م", (1102, 1104),
         "بسرفوث وكفرلاثا وبنو عليم في خبر واحد",
         "يذكر ابن العديم انتقال الفرنج من حصن بسرفوث إلى كفرلاثا، ثم عودتهم إلى الحصن في الخبر الذي يسمي بني عليم.",
         "S93", "C92", "L03 L15 L20", "الجغرافيا والحصون", "فترة سياق الرواية", "G09 G15"),
        ("T20", "T72", "late", "١٢٨٦–١٢٨٨هـ / ١٨٦٩–١٨٧٢م", (1869, 1872),
         "استمرار ذكر مدير ناحية أريحا تحت قضاء إدلب",
         "تسمي سالنامة ١٢٨٦هـ أمين آغا، ويظهر منصب المدير في صفحتَي إدلب في العددين التاليين.",
         "S94 S95 S96", "C93", "L01 L02", "الإدارة والأسماء", "سنوات النشرات", "G04 G06 G15"),
        ("T27", "T73", "late", "١٨٦٨م", (1868, 1868),
         "تقدير سكان ريحا في دليل موراي",
         "يذكر دليل بورتر نحو ٣٬٠٠٠ نسمة ويصف بساتين ريحا ومدافن كفرلاتا ومنشأة نبعها.",
         "S97", "C94", "L01 L03 L12", "الرحلات والسكان", "سنة طبع الدليل", "G10 G11 G15"),
        ("T41", "T74", "modern", "١٩ كانون الثاني ١٩٣٤", (1934, 1934),
         "بلدية أريحا في توزيع نفقات المصلحة الفنية",
         "تحدّد مجموعة مقررات الحكومة السورية حصة ١٧ ليرة ضمن مجموعة البلديات التي تضم أريحا.",
         "S98", "C95", "L01", "الإدارة والبلديات", "تاريخ القرار بحسب المجموعة", "G06 G15"),
        ("T44", "T75", "modern", "٢٤ كانون الأول ٢٠٢٦", (2026, 2026),
         "إعلان انتهاء صيانة أوتوستراد اللاذقية–أريحا",
         "تذكر سانا أن الطريق يُتوقّع وضعه في الخدمة خلال أسبوع من الإعلان.",
         "S99", "C96", "L01", "الطرق والخدمات", "تاريخ نشر الإعلان", "G15"),
    ]:
        index = next(i for i, item in enumerate(data["timeline"]) if item["id"] == before)
        data["timeline"].insert(index, dict(
            id=key, era=era, period=period, gregorianRange=years, title=title, description=description,
            refs=refs, claims=claims, places=places, topic=topic, dateKind=date_kind, gaps=gaps,
            level="inferred" if key == "T71" else "verified", archive="",
        ))
    sort_timeline(data)
    # The timeline stores annual ranges. Order the two dated road updates at the end of 2026.
    for event_id in ("T70", "T75"):
        event = next(item for item in data["timeline"] if item["id"] == event_id)
        data["timeline"].remove(event)
        data["timeline"].append(event)

    articles = {item["id"]: item for item in data["articles"]}
    for key, copy, refs, link, label in [
        ("ancient", "نشر وادينغتون رسم نقشي كتل لاتا رقمَي ٢٦٦٧ و٢٦٦٨ سنة ١٨٧٠. يستند نشر برنتس لرقم ٢٧٣ إلى هذا الشاهد السابق في تأريخ منشأة النبع بأيلول ٤٤٩م.",
         "S92 S84", "sources.html#S92", "صفحة وادينغتون المصوّرة"),
        ("medieval", "يجمع خبر ابن العديم بين حصن بسرفوث وكفرلاثا وبني عليم. يضيف ترتيب الاسمين في الرواية قرينة على تمايز الموضعين عند المؤلف، ويحتاج تعيين الحصن اليوم إلى مقابلة جغرافية.",
         "S93", "map.html#L20", "حصن بسرفوث في المصادر"),
        ("ottoman", "عُيّنت أسطر الأسماء في صور صفحات أريحا ٥٣٥–٥٣٧ من تحرير ١٥٣٦. وتظهر وظيفة مدير الناحية تحت قضاء إدلب في سالنامات ١٢٨٦–١٢٨٨هـ.",
         "S03 S94 S95 S96", "td397.html#register-rows", "أسطر الأسماء في صور ١٥٣٦"),
        ("modern", "سبق دليل موراي المنشور سنة ١٨٦٨ بيدكر في ذكر نحو ٣٬٠٠٠ نسمة لريحا. وفي ١٩٣٤ تظهر أريحا باسمها البلدي في جدول نفقات المصلحة الفنية.",
         "S97 S98", "timeline.html#T74", "بلدية أريحا في قرار ١٩٣٤"),
        ("contemporary", "أعلنت سانا في ٢٤ كانون الأول ٢٠٢٦ انتهاء صيانة أوتوستراد اللاذقية–أريحا وتوقّع إعادة وضعه في الخدمة خلال أسبوع. يخص الإعلان المحور الساحلي، فيما تناول خبر تشرين الأول أعمال طريق إدلب–أريحا عبر المسطومة.",
         "S99 S91", "timeline.html#T75", "إعلان صيانة محور اللاذقية"),
    ]:
        article = articles[key]
        article["text"].append((copy, refs))
        article["refs"] = " ".join(dict.fromkeys((article["refs"] + " " + refs).split()))
        article["related"].append((link, label))


def add_travel_comparison(data):
    earlier = next(item for item in data["comparisons"] if item["id"] == "W06")
    earlier["finding"] += " ويضيف دليل موراي شاهدًا وسيطًا سنة ١٨٦٨ يذكر الرقم نفسه لسكان البلدة."
    earlier["links"].append(("witnesses.html#W09", "مقابلة موراي وبيدكر"))
    data["comparisons"].append(dict(
        id="W09", title="سكان ريحا في دليلَي موراي وبيدكر",
        question="هل ظهر تقدير ٣٬٠٠٠ نسمة في دليل سياحي قبل طبعة بيدكر سنة ١٨٧٦؟",
        finding="ورد نحو ٣٬٠٠٠ نسمة في دليل موراي سنة ١٨٦٨، وتكرر العدد في بيدكر سنة ١٨٧٦. يصف الدليلان السفح الشمالي لجبل الأربعين والزيتون، ويقدِّم طومسون شهادة أسبق خاصة بالسكان المسلمين. يظل تاريخ الحصر وسند النقل بين الدليلين مفتوحين.",
        links=[("timeline.html#T73", "شاهد موراي"), ("witnesses.html#W06", "الشاهد الأقدم عند طومسون"),
               ("research.html#G11", "متابعة إسناد الرقم")],
        sides=[
            ("S97", "الطريق ٤٦، ص٥٨٢ المطبوعة (الملف ص٣١٩)", "الجزء الثاني من الطبعة المنقحة، ١٨٦٨",
             "نحو ٣٬٠٠٠ نسمة لريحا، مع وصف السفح وبساتين الزيتون وذكر مدافن كفرلاتا.",
             "يحدد الغلاف سنة الطبع. لا تاريخ لعملية العد أو سند تقدير الرقم في هذه الفقرة."),
            ("S61", "الطريق ٣٦، ص٥٦٣ المطبوعة", "دليل بيدكر الإنجليزي، ١٨٧٦",
             "٣٬٠٠٠ نسمة، مع وصف السفح الشمالي لجبل الأربعين وبساتين الزيتون.",
             "قد يتصل تشابه الأوصاف بمصدر سابق. تبقى الإحالة الصريحة إلى موراي أو طومسون مطلوبة."),
        ],
    ))


def update_register_gaps(data):
    gaps = {item["id"]: item for item in data["gaps"]}
    gaps["G02"].update(
        known="صُوّرت صفحات أريحا ٥٣٥–٥٣٧. عُيّن ٥٥ سطرًا تقريبيًا ووُصفت أربعة مواضع لقراءات أولية من الصورة.",
        missing="مقابلة مستقلة لأسماء الأشخاص وآبائهم والصفات، وربط القائمة بكل سطر على حدة.",
    )
    gaps["G06"]["known"] += " وتظهر وظيفة المدير في الأعداد ١٢٨٦–١٢٨٨هـ، ومن شواهد ١٩٣٤ قيد بلدية أريحا في توزيع نفقات فنية."
    gaps["G11"].update(
        known="قدّر طومسون نحو ٣٬٠٠٠ مسلم في ريحا سنة ١٨٤٦. وظهر نحو ٣٬٠٠٠ نسمة في موراي ١٨٦٨ ثم ٣٬٠٠٠ نسمة في بيدكر ١٨٧٦ و١٩٠٦.",
        missing="تاريخ رصد رقمَي الدليلين وطريقته، وسند نقل بيدكر إن وُجد.",
        reason="تتفق القيمة بين النصوص، وتختلف الصياغة ونطاق السكان. تحمل الأدلة تاريخ الطبع.",
    )
    for key, added in [
        ("G02", "C91"), ("G06", "C93 C95"), ("G09", "C92"),
        ("G10", "C74 C79 C94"), ("G11", "C94"), ("G15", "C92 C93 C94 C95 C96"),
    ]:
        gaps[key]["claims"] = " ".join(dict.fromkeys((gaps[key]["claims"] + " " + added).split()))
