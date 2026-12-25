"""Collation of the historical maps already catalogued in the archive."""


DRUMMOND_MAP = "https://english.travelogues.gr/archive/fullsize/354a3129a5cdf5e701b8920783171987.jpg"
RUMSEY_IIIF = "https://www.davidrumsey.com/luna/servlet/iiif/"
HISTORICAL_SHEETS = [
    ("S32", "D01", "T26", DRUMMOND_MAP,
     "دروموند، ١٧٥٤، اللوحة ٢، الرقم المطبوع أعلى اللوحة ٢٠٥. فهرس الحافظ ٤٩١٨٨.",
     "قوبل القطاع العلوي من اللوحة. عند ريحا تلتقي المسالك نحو إدلب والبارة، ويظهر اسم إدلب بصيغة Eglib. سهم الشمال في أسفل اللوحة.",
     "يقيس الرسم مسالك السفر بأسماء زمنه. يتطلب تعيين الأسماء الصغيرة قرائن أخرى."),
    ("S29", "D02", "T27", RUMSEY_IIIF + "RUMSEY~8~1~363388~90130936/10400,12000,6500,4900/2450,/0/default.jpg",
     "خريطة ولاية حلب، ١٨٦٩ بحسب فهرس الحافظ. الجزء الجنوبي الغربي من اللوحة 16106.000.",
     "تظهر أريحا بين إدلب وسرمين وجسر الشغور. تتصل بها في الرسم خطوط باتجاه إدلب وسرمين وجسر الشغور.",
     "ترسم الخريطة اتصال الطرق والبلدات بحسب مقياسها. حدود ناحية أريحا تحتاج وثيقة أخرى."),
    ("S30", "D03", "T29", RUMSEY_IIIF + "RUMSEY~8~1~311607~90081055/1650,4770,980,1350/full/0/default.jpg",
     "ولاية حلب، ١٩٠٩ بحسب فهرس الحافظ، مقياس ١:١٬٥٠٠٬٠٠٠، اللوحة 13019.030.",
     "يظهر الرسم ريحا جنوب إدلب وغرب سرمين، ويضع اسم جبل الأربعين إلى الجنوب.",
     "تعيّن الصورة رسم الاسم وموضعه النسبي في هذا المقياس."),
    ("S31", "D04", "T30", RUMSEY_IIIF + "RUMSEY~8~1~367097~90134368/2080,9000,1350,1800/1150,/0/default.jpg",
     "أطلس وزارة الداخلية، ١٩١٣ بحسب فهرس الحافظ، لوحة حلب 16226.035.",
     "يظهر اسم أريحا عند دائرة على الطريق المرسوم بين إدلب ومعرة النعمان. يرد جسر الشغور غرب هذا المسار.",
     "توضح اللوحة شبكة الطرق. لا تعرض حدود الناحية أو محلات المدينة."),
]


def add_cartography_research(data, publication_date):
    sources = {item["id"]: item for item in data["sources"]}
    evidence = {item["id"]: item for item in data["evidence"]}
    events = {item["id"]: item for item in data["timeline"]}
    sources["S32"]["url"] = "https://eng.travelogues.gr/item.php?view=49188"

    for source_id, record_id, event_id, image, locator, reading, limit in HISTORICAL_SHEETS:
        sources[source_id].update(
            detail=locator, direct=image, available="قُرئ موضع أريحا في الصورة المرتبطة.",
            accessCode="read", statusDate=publication_date, checkScope=reading,
            relatedPlaces=["L01", "L02"], relatedEvents=[event_id], relatedClaims=["C50", "C108"],
        )
        evidence[record_id].update(locator=locator, detail=reading, limit=limit, url=image)
        events[event_id].update(description=reading, places="L01 L02", claims="C50 C108", level="verified")

    old_claim = next(item for item in data["claims"] if item[0] == "C50")
    old_claim[3:5] = [
        "قراءة موضع أريحا على أربع خرائط تاريخية",
        "قُرئ موضع أريحا في خريطة رحلة دروموند ١٧٥٤ وخرائط ولاية حلب المؤرخة في الفهارس إلى ١٨٦٩ و١٩٠٩ و١٩١٣. تتيح روابط الصور فحص الاسم وجواره على كل لوحة.",
    ]
    data["claims"].append([
        "C108", "الخرائط والمسالك", "١٧٥٤–١٩٤٣م",
        "مقابلة موضع أريحا وطرقها في خمس خرائط مؤرخة",
        "تلتقي المسالك عند ريحا على لوحة دروموند. وتظهر أريحا على خريطة ١٨٦٩ قرب إدلب وسرمين وجسر الشغور، وفي ١٩٠٩ قرب جبل الأربعين، وفي ١٩١٣ على طريق إدلب–معرة النعمان. وتفصّل لوحة ١٩٤٣ أسماء القرى المجاورة. تختلف أغراض الخرائط ومقاييس رسمها.",
        "verified", "S32 S29 S30 S31 S109",
    ])
    for place in (item for item in data["places"] if item["id"] in ("L01", "L02")):
        place["refs"] += " S32 S29 S30 S31"
        place["claims"] += " C50 C108"
    sources["S109"]["relatedClaims"].append("C108")

    sides = [
        (key, locator, "صورة تاريخية مقروءة", reading, limit)
        for key, _, _, _, locator, reading, limit in HISTORICAL_SHEETS
    ]
    sides.append(("S109", "لوحة اللاذقية–حماة، نيسان ١٩٤٣",
                  "خريطة طبوغرافية، مقياس ١:٢٠٠٬٠٠٠",
                  "تقع ERIHA على الطريق المرسوم جنوب إدلب، وتظهر بجوارها ست قرى عيّنتها بطاقة الخريطة.",
                  "يثبت الرسم الأسماء في سنة طبع اللوحة."))
    data["comparisons"].append(dict(
        id="W11", title="أريحا على خمس خرائط من ١٧٥٤ إلى ١٩٤٣",
        question="كيف تظهر أريحا في خرائط المسالك والولاية والطرق والطبوغرافيا؟",
        finding="تُظهر الخرائط أريحا ضمن اتصالها بإدلب ومواضع الجبل. يوضح كل شاهد ما أمكن قراءته في مقياسه وتاريخ نشره.",
        links=[("evidence.html#D01", "لوحة دروموند"), ("evidence.html#D13", "لوحة ١٩٤٣"),
               ("map.html#L01", "موضع أريحا في الأطلس"), ("research.html#G15", "تحقيق المواضع والحدود")],
        sides=sides,
    ))
