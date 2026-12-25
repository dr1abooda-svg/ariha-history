"""Licensed media and external oral-history references for the public exhibit."""
from pathlib import Path


ARCHIVE_PHOTOS = [
    dict(id="M01", title="محيط الرويحة من الجو", date="1940", timeLabel="١٩٤٠",
         creator="جيش المشرق، مجموعة المعهد الفرنسي للشرق الأدنى",
         locator="IFPO 25335، HAL 03197870",
         link="https://hal.science/hal-03197870",
         asset="memory-media/ruweiha-1940.jpg", dimensions=(2994, 2005),
         alt="صورة جوية مائلة بالأبيض والأسود تظهر الأبنية الحجرية والحقول في محيط الرويحة",
         license="Licence Ouverte 2.0",
         licenseLink="https://www.data.gouv.fr/pages/legal/licences/etalab-2-0",
         permission="public", place="L14", refs="S49", event="T41"),
    dict(id="M02", title="البازيليكا الثانية في الرويحة من الجنوب", date="2009-10", timeLabel="تشرين الأول ٢٠٠٩",
         creator="Bertramz",
         locator="Ruweiha,Basilika2-S.jpg، ويكيميديا كومنز",
         link="https://commons.wikimedia.org/wiki/File:Ruweiha,Basilika2-S.jpg",
         asset="memory-media/ruweiha-2009.jpg", dimensions=(1920, 1285),
         alt="صورة أرضية ملونة تظهر أقواس البازيليكا الحجرية وبقايا جدرانها من الجنوب",
         license="CC BY-SA 3.0",
         licenseLink="https://creativecommons.org/licenses/by-sa/3.0/",
         permission="public", place="L14", refs="S50", event="T42"),
]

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


def add_memory(data, release_date):
    photos = public_photos(ARCHIVE_PHOTOS)
    validate_media(ARCHIVE_PHOTOS)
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
            description=f'{item["creator"]}. موضع التصوير في الرويحة بحسب بطاقة الصورة.',
            level="verified", refs=key, claims="", gaps="G15", places=item["place"],
            archive="", topic="التراث المصوّر", dateKind="تاريخ الالتقاط",
            gregorianRange=(year, year),
        ))
        public_items.append(dict(id=item["id"], title=item["title"], period=item["timeLabel"],
                                 refs=key, place=item["place"], level="verified"))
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
    modern = [item for item in data["timeline"] if item["era"] == "modern"]
    # The imprecise early-20th-century heading stays at the start of the era.
    modern = sorted(modern, key=lambda item: (item["gregorianRange"] or (0, 0))[0])
    data["timeline"] = [item for item in data["timeline"] if item["era"] != "modern"] + modern


def render_memory(heading, section, link, ext, escape):
    body = heading("ذاكرة أريحا المصوّرة والشفوية", "صور مؤرخة من محيط المدينة وإحالات إلى شهادات عن تاريخها المعاصر.")
    body += '<nav class="article-contents" aria-label="مواد الذاكرة">' + (
        link("#ruweiha", "الرويحة عبر صورتين") + link("#oral-history", "شهادة عن أريحا")
    ) + "</nav>"
    photos = []
    for item in public_photos(ARCHIVE_PHOTOS):
        width, height = item["dimensions"]
        photos.append(
            f'<figure class="memory-photo" id="{item["id"]}">'
            f'<img src="{escape(item["asset"])}" alt="{escape(item["alt"])}" width="{width}" height="{height}" loading="lazy">'
            f'<figcaption><h3>{escape(item["title"])}</h3>'
            f'<p><time datetime="{item["date"]}">{escape(item["timeLabel"])}</time>، {escape(item["creator"])}.</p>'
            f'<p>{escape(item["locator"])}. عُرضت الصورة كما نُشرت.</p><div class="refs">'
            f'{ext(item["link"],"سجل الصورة الأصلي")} {ext(item["licenseLink"],item["license"])}'
            f' {link("timeline.html#"+item["event"],"تاريخ الالتقاط","ref")}</div></figcaption></figure>'
        )
    body += section(
        "الرويحة من الجو وعلى الأرض",
        '<div class="witness-pair">' + "".join(photos) + '</div>'
        '<p class="witness-finding">تُظهر صورة ١٩٤٠ توزيع المباني والحقول، وتبيّن صورة ٢٠٠٩ تفاصيل أقواس البازيليكا. '
        'اختلاف زاوية الرؤية يمنع تأريخ تغيّر مبنى بعينه اعتمادًا على الصورتين وحدهما.</p>'
        '<div class="refs">' + link("map.html#L14", "موضع الرويحة في خريطة الأرشيف", "ref")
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
