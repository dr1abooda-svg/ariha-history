"""Licensed media and external oral-history references for the public exhibit."""
from pathlib import Path


ARCHIVE_PHOTOS = [
    dict(id="M01", title="محيط الرويحة من الجو", date="1940", timeLabel="١٩٤٠",
         creator="جيش المشرق، مجموعة المعهد الفرنسي للشرق الأدنى",
         locator="IFPO 25335، HAL 03197870",
         link="https://hal.science/hal-03197870",
         asset="memory-media/ruweiha-1940.jpg", dimensions=(2994, 2005),
         alt="صورة جوية مائلة بالأبيض والأسود تظهر الأبنية الحجرية والحقول في محيط الرويحة",
         location="موضع التصوير في الرويحة بحسب بطاقة الصورة.",
         license="Licence Ouverte 2.0",
         licenseLink="https://www.data.gouv.fr/pages/legal/licences/etalab-2-0",
         permission="public", place="L14", refs="S49", event="T41", gap="G15"),
    dict(id="M02", title="البازيليكا الثانية في الرويحة من الجنوب", date="2009-10", timeLabel="تشرين الأول ٢٠٠٩",
         creator="Bertramz",
         locator="Ruweiha,Basilika2-S.jpg، ويكيميديا كومنز",
         link="https://commons.wikimedia.org/wiki/File:Ruweiha,Basilika2-S.jpg",
         asset="memory-media/ruweiha-2009.jpg", dimensions=(1920, 1285),
         alt="صورة أرضية ملونة تظهر أقواس البازيليكا الحجرية وبقايا جدرانها من الجنوب",
         location="موضع التصوير في الرويحة بحسب بطاقة الصورة.",
         license="CC BY-SA 3.0",
         licenseLink="https://creativecommons.org/licenses/by-sa/3.0/",
         permission="public", place="L14", refs="S50", event="T42", gap="G15"),
]

CITY_PHOTO = dict(
    id="M04", title="أريحا من جبل الأربعين", date="2023-04-22", timeLabel="٢٢ نيسان ٢٠٢٣",
    creator="مغوار", locator="جبل الأربعين (إدلب).jpg، ويكيميديا كومنز",
    link="https://commons.wikimedia.org/wiki/File:%D8%AC%D8%A8%D9%84_%D8%A7%D9%84%D8%A3%D8%B1%D8%A8%D8%B9%D9%8A%D9%86_(%D8%A5%D8%AF%D9%84%D8%A8).jpg",
    asset="memory-media/ariha-2023.jpg", dimensions=(3694, 2459),
    alt="صورة ملونة من المرتفع تظهر أبنية أريحا أسفل السفح وبساتين وحقولًا في الخلفية",
    location="تُظهر الصورة جزءًا من أريحا، وقد التُقطت من قمة جبل الأربعين بحسب المصوّر.",
    license="CC BY-SA 4.0", licenseLink="https://creativecommons.org/licenses/by-sa/4.0/",
    permission="public", place="L01", refs="S57", event="T46", gap="",
)

CITY_PHOTO_REFERENCE = dict(
    id="M05", title="أطفال في أحد أحياء أريحا", date="1984-10-06", timeLabel="٦ تشرين الأول ١٩٨٤",
    provider="أرشيف أحمد البكار، منشور لدى موقع التاريخ السوري المعاصر",
    url="https://syrmh.com/2024/11/02/%D8%A3%D8%B7%D9%81%D8%A7%D9%84-%D9%81%D9%8A-%D8%A3%D8%AD%D8%AF-%D8%A3%D8%AD%D9%8A%D8%A7%D8%A1-%D9%85%D8%AF%D9%8A%D9%86%D8%A9-%D8%A3%D8%B1%D9%8A%D8%AD%D8%A7-%D9%81%D9%8A-%D8%A5%D8%AF%D9%84%D8%A8-%D8%B9/",
    permission="link", place="L01", refs="S58", event="T47",
)

AERIAL_PHOTO = dict(
    id="M06", title="صورة جوية لعين لاروز", date="1935-06-14", timeLabel="١٤ حزيران ١٩٣٥",
    creator="جيش المشرق، مجموعة المعهد الفرنسي للشرق الأدنى",
    locator="IFPO 22596، HAL 02485597", link="https://hal.science/hal-02485597",
    asset="memory-media/ain-larouz-1935.jpg", dimensions=(1953, 1482),
    alt="صورة جوية عمودية بالأبيض والأسود تظهر رقعة صخرية وأبنية متفرقة في عين لاروز",
    location="تُعرّف بطاقة الحافظ موضع اللقطة بعين لاروز في منطقة أريحا، ويظهر تاريخ الالتقاط على إطارها.",
    license="Licence Ouverte 1.0", licenseLink="https://en.wikisource.org/wiki/fr:Licence_Ouverte,_version_1.0",
    permission="public", place="L25", refs="S90", event="T69", gap="G15",
)

KAFR_LATA_PHOTO = dict(
    id="M07", title="مئذنة كفرلاتا ومقبرتها", date="1940", timeLabel="١٩٤٠",
    creator="المعهد الفرنسي للشرق الأدنى", locator="IFPO 27324، HAL 03203894",
    link="https://commons.wikimedia.org/wiki/File:Syrie,_Jebel_Zawiye,_minaret_et_cimeti%C3%A8re_de_Kafr_Lata_(M%C3%A9diHAL_3203894).jpg",
    asset="memory-media/kafr-lata-1940.jpg", dimensions=(2098, 3122),
    alt="صورة بالأبيض والأسود لمئذنة مربعة وقبة وشواهد قبور أمام جدار حجري في كفرلاتا",
    location="تحدد بطاقة الحافظ القرية وسنة التصوير. لا تتضمن البطاقة تاريخ بناء المئذنة.",
    license="Licence Ouverte 2.0", licenseLink="https://www.etalab.gouv.fr/licence-ouverte-open-licence",
    permission="public", place="L03", refs="S133", event="T91", gap="G10 G15",
)

RUWEIHA_VIEW = dict(
    id="M08", title="جدران الحقول والمباني في محيط الرويحة", date="1940", timeLabel="١٩٤٠",
    creator="جيش المشرق، مجموعة المعهد الفرنسي للشرق الأدنى وبدعم من التحالف الدولي لحماية التراث",
    locator="IFPO 25337، HAL 03197912", link="https://hal.science/hal-03197912",
    asset="memory-media/ruweiha-25337.jpg", dimensions=(3072, 2048),
    alt="صورة جوية مائلة تظهر جدران حقول وبقايا مبنى حجري في محيط الرويحة",
    license="Licence Ouverte 1.0", licenseLink="https://en.wikisource.org/wiki/fr:Licence_Ouverte,_version_1.0",
    permission="public", place="L14", refs="S238", event="T181", gap="G15",
)

DALLOZE_VIEW = dict(
    id="M09", title="خرائب دللوزة في صورة جوية عمودية", date="1930", timeLabel="١٩٣٠",
    creator="جيش المشرق، مجموعة المعهد الفرنسي للشرق الأدنى والتحالف الدولي لحماية التراث",
    locator="IFPO 22672، HAL 02521171، رقم الإطار ٦٩٢/١٤", link="https://hal.science/hal-02521171",
    asset="memory-media/dalloze-22672.jpg", dimensions=(2098, 1574),
    alt="صورة جوية عمودية بالأبيض والأسود لخرائب دللوزة والحقول المحيطة بها",
    location="يوضع موضع الالتقاط على وجه التقريب في بطاقة الحافظ.",
    license="Licence Ouverte 1.0", licenseLink="https://en.wikisource.org/wiki/fr:Licence_Ouverte,_version_1.0",
    permission="public", place="L39", refs="S242", event="T187", gap="G15",
)

TESTIMONY = dict(
    id="M03", title="بداية الحراك في أريحا وتشكيل هيئة المدرسين الأحرار",
    eventPeriod="بدايات الحراك منذ ٢٠١١", recorded="٣ آب ٢٠٢١",
    provider="مؤسسة الذاكرة السورية والمركز العربي للأبحاث ودراسة السياسات",
    url="https://syrianmemory.org/testimonials/written/6592c90e1f70df0001f86b7d",
    terms="https://syrianmemory.org/term-of-use",
    permission="link", refs="S51", place="L01",
)


def public_photos(photos):
    return [item for item in photos if item["permission"] == "public"]


def validate_media(photos, root=Path(".")):
    active = {item["asset"] for item in public_photos(photos)}
    actual = {path.relative_to(root).as_posix()
              for path in (root / "memory-media").rglob("*") if path.is_file()}
    if active != actual:
        raise ValueError("Public media files must match the list of authorized exhibits")
    for name in active:
        with (root / name).open("rb") as file:
            if file.read(2) != b"\xff\xd8":
                raise ValueError(f"Not a JPEG: {name}")


def add_photos(data, photos, release_date):
    public_items = []
    for item in photos:
        key, year = item["refs"], int(item["date"][:4])
        data["sources"].append(dict(
            id=key, title=f'{item["title"]}، {item["creator"]}', type="collection",
            kind="صورة تاريخية مرخّصة", detail=f'{item["locator"]}، {item["timeLabel"]}',
            access="صورة مرخّصة للنشر", available=f'نسخة معاينة. الترخيص {item["license"]}.',
            accessCode="read", url=item["link"], statusDate=release_date,
            checkScope="الصورة وبطاقة الحافظ", workKey=key, sharedAccess=None,
            relatedClaims=[], relatedGaps=[], relatedPlaces=[item["place"]],
            relatedEvents=[item["event"]],
        ))
        data["timeline"].append(dict(
            id=item["event"], era="modern", period=item["timeLabel"], title=item["title"],
            description=f'{item["creator"]}. {item["location"]}',
            level="verified", refs=key, claims="", gaps=item["gap"], places=item["place"],
            archive="", topic="التراث المصوّر", dateKind="تاريخ الالتقاط",
            gregorianRange=(year, year),
        ))
        public_items.append(dict(id=item["id"], title=item["title"], period=item["timeLabel"],
                                 refs=key, place=item["place"], level="verified"))
    return public_items


def add_memory(data, release_date):
    public_items = add_photos(data, public_photos(ARCHIVE_PHOTOS), release_date)
    key = TESTIMONY["refs"]
    data["sources"].append(dict(
        id=key, title="الذاكرة السورية، شهادة عن بداية الحراك في أريحا",
        type="reference", kind="مرجع إلى شهادة شفوية منشورة",
        detail="المقابلة في ٣ آب ٢٠٢١. يتيح الحافظ تسجيلها ونصها.",
        access="رابط لدى الحافظ", available="تُقرأ الشهادة وتُشاهد لدى الجهة الناشرة.",
        accessCode="read", url=TESTIMONY["url"], statusDate=release_date,
        checkScope="بيانات المقابلة وصفحة الشهادة", workKey=key, sharedAccess=None,
        relatedClaims=[], relatedGaps=[], relatedPlaces=["L01"], relatedEvents=[],
    ))
    public_items.append(dict(id=TESTIMONY["id"], title=TESTIMONY["title"],
                            period=TESTIMONY["eventPeriod"], refs=key,
                            place=TESTIMONY["place"], level="indirect"))
    data["memory"] = public_items
    sort_timeline(data)


def sort_timeline(data):
    modern = [item for item in data["timeline"] if item["era"] == "modern"]
    # The imprecise early-20th-century heading stays at the start of the era.
    modern = sorted(modern, key=lambda item: (item["gregorianRange"] or (0, 0))[0])
    data["timeline"] = [item for item in data["timeline"] if item["era"] != "modern"] + modern


def add_city_memory(data, release_date):
    validate_media([*ARCHIVE_PHOTOS, CITY_PHOTO, AERIAL_PHOTO, KAFR_LATA_PHOTO, RUWEIHA_VIEW, DALLOZE_VIEW])
    data["memory"].extend(add_photos(data, public_photos([CITY_PHOTO]), release_date))
    item = CITY_PHOTO_REFERENCE
    key = item["refs"]
    data["sources"].append(dict(
        id=key, title=item["title"], type="reference", kind="إحالة إلى صورة تاريخية",
        detail=f'{item["provider"]}. تاريخ الصورة بحسب البطاقة {item["timeLabel"]}.',
        access="رابط لدى الناشر", available="تُشاهد لدى الناشر. ترخيص إعادة النشر غير موضّح.",
        accessCode="read", url=item["url"], statusDate=release_date,
        checkScope="الصورة وبطاقة النشر", workKey=key, sharedAccess=None,
        relatedClaims=[], relatedGaps=[], relatedPlaces=[item["place"]], relatedEvents=[item["event"]],
    ))
    data["timeline"].append(dict(
        id=item["event"], era="modern", period=item["timeLabel"], title=item["title"],
        description="تؤرخ بطاقة الناشر الصورة وتنسبها إلى أرشيف أحمد البكار. اسم الحي غير مبيّن.",
        level="indirect", refs=key, claims="", gaps="", places=item["place"], archive="",
        topic="التراث المصوّر", dateKind="تاريخ الصورة بحسب الناشر", gregorianRange=(1984, 1984),
    ))
    data["memory"].append(dict(id=item["id"], title=item["title"], period=item["timeLabel"],
                               refs=key, place=item["place"], level="indirect"))
    sort_timeline(data)
    article = next(item for item in data["articles"] if item["id"] == "contemporary")
    article["related"].append(("memory.html#ariha-city", "أريحا في الصور"))


def render_memory(heading, section, link, ext, escape):
    body = heading("ذاكرة أريحا المصوّرة والشفوية", "صور مؤرخة من المدينة ومحيطها وإحالات إلى شهادات عن تاريخها المعاصر.")
    body += '<nav class="article-contents" aria-label="مواد الذاكرة">' + (
        link("#ariha-city", "أريحا في الصور") + link("#ruweiha", "الرويحة في الصور")
        + link("#aerial-photos", "عين لاروز من الجو")
        + link("#dalloze", "دللوزة من الجو")
        + link("#kafr-lata-photo", "مئذنة كفرلاتا ومقبرتها")
        + link("#oral-history", "شهادة عن أريحا")
    ) + "</nav>"

    def photo_figure(item):
        width, height = item["dimensions"]
        return (
            f'<figure class="memory-photo" id="{item["id"]}">'
            f'<img src="{escape(item["asset"])}" alt="{escape(item["alt"])}" width="{width}" height="{height}" loading="lazy">'
            f'<figcaption><h3>{escape(item["title"])}</h3>'
            f'<p><time datetime="{item["date"]}">{escape(item["timeLabel"])}</time>، {escape(item["creator"])}.</p>'
            f'<p>{escape(item["locator"])}. عُرضت الصورة كما نُشرت.</p><div class="refs">'
            f'{ext(item["link"],"سجل الصورة الأصلي")} {ext(item["licenseLink"],item["license"])}'
            f' {link("timeline.html#"+item["event"],"تاريخ الالتقاط","ref")}</div></figcaption></figure>'
        )

    item = CITY_PHOTO_REFERENCE
    reference = (
        f'<article class="card" id="{item["id"]}"><h3>{escape(item["title"])}</h3>'
        f'<p><time datetime="{item["date"]}">{escape(item["timeLabel"])}</time>، بحسب بطاقة الناشر.</p>'
        f'<p>{escape(item["provider"])}. اسم الحي وترخيص إعادة النشر غير مبيّنين في البطاقة.</p>'
        f'<div class="refs">{ext(item["url"],"شاهد الصورة لدى الناشر")} '
        f'{link("timeline.html#"+item["event"],"تاريخ الصورة","ref")}</div></article>'
    )
    body += section(
        "أريحا في الصور",
        photo_figure(CITY_PHOTO) + reference
        + '<div class="refs">' + link("map.html#L01", "موضع المدينة في الخريطة", "ref") + '</div>',
        "ariha-city",
    )
    body += section(
        "عين لاروز من الجو", photo_figure(AERIAL_PHOTO)
        + '<div class="refs">' + link("map.html#L25", "بطاقة موضع التصوير", "ref") + '</div>',
        "aerial-photos",
    )
    body += section(
        "كفرلاتا", photo_figure(KAFR_LATA_PHOTO)
        + '<div class="refs">' + link("map.html#L03", "بطاقة كفرلاتا", "ref") + '</div>',
        "kafr-lata-photo",
    )
    body += section(
        "دللوزة من الجو", photo_figure(DALLOZE_VIEW)
        + '<div class="refs">' + link("map.html#L39", "بطاقة دللوزة", "ref") + '</div>',
        "dalloze",
    )
    body += section(
        "الرويحة من الجو وعلى الأرض",
        '<div class="witness-pair">' + "".join(map(photo_figure, public_photos(ARCHIVE_PHOTOS))) + '</div>'
        '<p class="witness-finding">تُظهر صورة ١٩٤٠ توزيع المباني والحقول، وتبيّن صورة ٢٠٠٩ تفاصيل أقواس البازيليكا. '
        'اختلاف زاوية الرؤية يمنع تأريخ تغيّر مبنى بعينه اعتمادًا على الصورتين وحدهما.</p>'
        + photo_figure(RUWEIHA_VIEW)
        + '<div class="refs">' + link("map.html#L14", "موضع الرويحة في خريطة الأرشيف", "ref")
        + " " + ext("https://whc.unesco.org/en/list/1348/maps/", "خرائط اليونسكو للموقع ١٣٤٨")
        + " " + link("evidence.html#D04", "أطلس ولاية حلب ١٩١٣", "ref") + "</div>",
        "ruweiha",
    )
    item = TESTIMONY
    oral = (
        f'<article class="card" id="{item["id"]}"><h3>{escape(item["title"])}</h3>'
        f'<dl><dt>الفترة التي ترويها الشهادة</dt><dd>{escape(item["eventPeriod"])}</dd>'
        f'<dt>تاريخ المقابلة</dt><dd>{escape(item["recorded"])}</dd>'
        f'<dt>الحافظ</dt><dd>{escape(item["provider"])}</dd></dl>'
        '<p>رواية شاهد عن المدينة. يتيح الحافظ النص والتسجيل. تظل مطابقة رواية الشاهد بالوثائق جزءًا من التحقيق التاريخي.</p>'
        f'<div class="refs">{ext(item["url"],"اقرأ الشهادة لدى الحافظ")} {ext(item["terms"],"شروط الاستخدام")} '
        f'{link("history.html#contemporary","تاريخ المدينة المعاصر","ref")}</div></article>'
    )
    return body+section("شهادة عن أريحا منذ ٢٠١١",oral,"oral-history")
