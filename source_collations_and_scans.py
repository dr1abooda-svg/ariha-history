"""Publish new source locators and revise earlier readings in place."""

from pathlib import Path

from comparative_plates_and_registers import OLIVE, TD397, TD397_SCAN
from editorial_reviews import apply_gap_reviews
from local_memory import sort_timeline
from maps_and_administration_sources import TCHALENKO, TCHALENKO_SCAN

IGLS = "https://www.persee.fr/doc/bah_0768-2506_1939_cat_32_21"
IGLS_RIHA = (
    "https://www.persee.fr/doc/page/bah_0768-2506_1939_cat_32_21_1556/"
    "bah_0768-2506_1939_cat_32_21_T1_0374_0000"
)
HARRAN = (
    "https://yordam.harran.edu.tr/yordam/?alan=kunyeYayinYeri_txt&dil=0"
    "&fq%5B%5D=kunyeYayinTarihi_str%3A%222012%22"
    "&fq%5B%5D=kunyeYazar_str%3A%22Da%C4%9Ftekin%2C+Tuba%22"
    "&p=1&q=%C5%9Eanl%C4%B1urfa"
)
HARRAN_CODE = "TEZ 956.101531 DAĞh"
HARRAN_FINDING = (
    f"يفهرس قسم الرسائل في مكتبة جامعة حرّان المركزية نسخة ورقية من تفريغ طوبا داغتكين بالرمز {HARRAN_CODE}. "
    "تُسجّل النسخة على الرف وغير قابلة للإعارة. يبقى رقم حفظ أصل دفتر الأوامر قيد البحث."
)
AIR_OBLIQUE = "https://hal.science/hal-02509967v1"
AIR_VERTICAL = "https://hal.science/hal-02521097v1"
WATER_REPORT = "https://www.hilfswerk.at/fileadmin/storage/international/Dokumente/Downloads/AnnualReport_2020_digital.pdf"

BENNAK = (
    "يقرأ التحقيق الرسمي ٩٢٠ لرسم ٨٠ بنّاكًا، فيكون جمع بنوده ٤٢٬٧٢٢. "
    "ترجّح صورة السطر قراءة ٩٦٠. توافق هذه القراءة رسم ١٢ آقجة للفرد في مقدمة التحقيق، "
    "ويكون جمع الديموس ورسوم الجفت والبنّاك والمجرّد ٤٠٬٠٠٠ + ١٬٥٢٠ + ٩٦٠ + ٢٨٢ = ٤٢٬٧٦٢، "
    "وهو المجموع المكتوب. يرد البادهوا ٨٨٠ بعد المجموع."
)
TOMBS = (
    "تصف مجموعة النقوش اليونانية IGLS II مدفنين متجاورين في السفح الملاصق لجنوب ريحا، "
    "بواجهتين نحو الشمال. المدفن ٦٨٨ غرب المدفن ٦٨٧، وله كتابة فوق الباب وأخرى على قائمته اليمنى. "
    "تعزو المجموعة نقل بوكوك الآخر في ص٦٥ إلى المدفن ٦٨٨، وتحيل إلى CIG 4455 وبرنتس ٢٨٣. "
    "ويقابل المدفن ٦٨٧ نقل بوكوك الأول وCIG 9150 وبرنتس ٢٨٢."
)
STELE = (
    "تنشر جانين سورديل-تومين شاهد قبر من الحجر الكلسي وجده المسح في المقبرة غرب مسجد خرابات عنكور في البارة. "
    "تقرأ سنة الوفاة ٥٢٤هـ (١١٣٠م في التحقيق)، وتنسب الشاهد إلى ابن الحسن مع التحفظ في قراءة الاسم الشخصي. "
    "يضيف موضع العثور شاهدًا مؤرخًا لاستعمال المقبرة في العصر الوسيط."
)
PHOTOS = (
    "يفهرس المعهد الفرنسي للشرق الأدنى لقطة مائلة لعين لاروز في منطقة أريحا، "
    "برقم IFPO 22614 من ١٤ حزيران ١٩٣٥، وهو يوم اللقطة العمودية IFPO 22596. "
    "تظهر لقطة أخرى مؤرخة في ٢٦ آذار ١٩٣٨ بالرقم IFPO 22663 في بطاقة تحمل اسم عين لاروز. "
    "تحتاج نسبة هذه اللقطة وتعيين الأبنية في الصور إلى مقابلة الشواهد."
)
WATER = (
    "يسمّي تقرير هيلفسفيرك الدولي لعام ٢٠٢٠ معترم وأورم الجوز وبسنقول ومخيمَي الفلاح والضيعة "
    "ضمن مواقع مشروع مياه الشرب في إدلب. ويورد ٢٩٬٥٢٠ مترًا مكعبًا من مياه الشرب للمشروع بمجمله. "
    "يبقى توزيع الكمية بين المواقع غير محدد في التقرير."
)


def add_source_collations_and_scans(data, date):
    source_rows = [
        ("S295", "صورة قيد نصيبين في تحرير حلب ٣٩٧", TD397_SCAN.split("#")[0], TD397_SCAN,
         "edition", "الأصل ص٥٤٥، الجزء المصوّر ص١٤٦، سطر رسوم البنّاك",
         "قوبلت صورة سطر الرسم بمجموع الصفحة والنقل الرسمي.", "S03", "C289", "G08 G15", "L16", "T229"),
        ("S296", "جالابير وموترد، مدفنا ريحا ٦٨٧ و٦٨٨ في IGLS II", IGLS, IGLS_RIHA,
         "reference", "المجلد الثاني، ١٩٣٩م، ص٣٧٤ ورأسا المدخلين ٦٨٧ و٦٨٨",
         "قُرئ وصف الموضع وإحالات النشر وأرقام النقوش في صورة الصفحة.", "S113", "C102 C294",
         "G10 G15", "L01", "T234"),
        ("S297", "سورديل-تومين، شاهد قبر في مقبرة البارة", TCHALENKO, TCHALENKO_SCAN + "#page=134",
         "study", "تشالنكو، ج٣، ص١١٠–١١١، الملف ص١٣٤–١٣٥، الشاهد رقم ٢",
         "قوبل وصف موضع العثور مع نص الشاهد وتعليق المحقّقة.", "S279", "C295", "G10 G15", "L09", "T235"),
        ("S298", "مكتبة جامعة حرّان، فهرس نسخة رسالة داغتكين", HARRAN, HARRAN,
         "catalog", HARRAN_CODE + "، النسخة الورقية k.1، فهرس المكتبة المركزية",
         "قُرئ رمز الرف وحالة الإعارة في فهرس المكتبة.", "S38", "", "G06 G17", "L01", ""),
        ("S299", "المعهد الفرنسي، لقطة مائلة لعين لاروز سنة ١٩٣٥", AIR_OBLIQUE, AIR_OBLIQUE,
         "reference", "IFPO 22614، بطاقة HAL hal-02509967، ١٤ حزيران ١٩٣٥",
         "قُرئ اسم الموضع وتاريخ الإنتاج ونوع اللقطة في بيانات HAL.", "S299", "C296", "G15", "L25", "T236"),
        ("S300", "المعهد الفرنسي، لقطة عمودية لعين لاروز سنة ١٩٣٨", AIR_VERTICAL, AIR_VERTICAL,
         "reference", "IFPO 22663، بطاقة HAL hal-02521097، ٢٦ آذار ١٩٣٨",
         "قُرئ اسم الموضع وتاريخ الإنتاج ونوع اللقطة في بيانات HAL.", "S300", "C296", "G15", "L25", "T236"),
        ("S301", "هيلفسفيرك الدولي، مواقع مشروع مياه الشرب في إدلب سنة ٢٠٢٠",
         WATER_REPORT, WATER_REPORT + "#page=4", "reference", "التقرير السنوي ٢٠٢٠، صفحة الملف ٤، قسم سوريا",
         "قُرئت قائمة مواقع المشروع ووحدة كمية مياه الشرب.", "S301", "C297", "G15", "L27 L34", "T237"),
    ]
    for source, title, url, direct, kind, locator, scope, work, claims, gaps, places, events in source_rows:
        data["sources"].append(dict(
            id=source, title=title, url=url, direct=direct, type=kind, kind="شاهد موثّق",
            detail=locator, access="رابط الحافظ أو الناشر", available=scope,
            accessCode="partial" if source in ("S298", "S299", "S300") else "read",
            statusDate=date, checkScope=scope, workKey=work, sharedAccess=None,
            relatedClaims=claims.split(), relatedGaps=gaps.split(), relatedPlaces=places.split(),
            relatedEvents=events.split(),
        ))

    places = {row["id"]: row for row in data["places"]}
    gaps = {row["id"]: row for row in data["gaps"]}
    for (claim, event, era, topic, period, years, title, finding, refs, place_ids, gap_ids, date_kind) in [
        ("C294", "T234", "ancient", "الآثار والنقوش", "العصر البيزنطي بحسب مجموعة النقوش", None,
         "تعيين المدفن الثاني في نقل بوكوك عن ريحا", TOMBS, "S296 S105 S106 S84", "L01", "G10 G15",
         "تأريخ أثري عام"),
        ("C295", "T235", "medieval", "الآثار والنقوش", "٥٢٤هـ / ١١٣٠م بحسب التحقيق", (1130, 1130),
         "شاهد قبر من مقبرة خرابات عنكور في البارة", STELE, "S297 S280", "L09", "G10 G15",
         "سنة الوفاة في تحقيق النقش"),
        ("C296", "T236", "modern", "التراث المصوّر", "٢٦ آذار ١٩٣٨م", (1938, 1938),
         "عين لاروز في لقطات المعهد الفرنسي بين ١٩٣٥ و١٩٣٨", PHOTOS, "S299 S300 S90", "L25", "G15",
         "تاريخ اللقطة الأحدث"),
        ("C297", "T237", "modern", "المياه والخدمات", "٢٠٢٠م، سنة التقرير", (2020, 2020),
         "مشروع مياه معترم وأورم الجوز وبسنقول في تقرير ٢٠٢٠", WATER, "S301", "L27 L34", "G15",
         "سنة التقرير"),
    ]:
        data["claims"].append((claim, topic, period, title, finding, "verified", refs))
        data["timeline"].append(dict(
            id=event, era=era, period=period, title=title, description=finding, refs=refs, claims=claim,
            places=place_ids, gaps=gap_ids, archive="", level="verified", topic=topic, dateKind=date_kind,
            gregorianRange=years,
        ))
        for key in place_ids.split():
            places[key]["refs"] = " ".join(dict.fromkeys(places[key]["refs"].split() + refs.split()))
            places[key]["claims"] += " " + claim
        for key in gap_ids.split():
            gaps[key]["claims"] += " " + claim
    sort_timeline(data)
    update_comparisons(data)
    add_evidence_and_articles(data)
    apply_gap_reviews(data, Path("source-collations-and-scans-reviews.json"))


def update_comparisons(data):
    olive_reading = OLIVE + " " + BENNAK
    for index, row in enumerate(data["claims"]):
        if row[0] == "C289":
            data["claims"][index] = (*row[:4], olive_reading, row[5], row[6] + " S295")
        elif row[0] == "C102":
            data["claims"][index] = (*row[:4], TOMBS, row[5], row[6] + " S296")

    fiscal = next(row for row in data["timeline"] if row["id"] == "T229")
    fiscal.update(description=olive_reading, refs=fiscal["refs"] + " S295")
    scan = next(row for row in data["evidence"] if row["id"] == "D61")
    scan.update(detail=olive_reading, refs=scan["refs"] + " S295")
    comparison = next(row for row in data["comparisons"] if row["id"] == "W10")
    comparison["title"] = "مدفنا جنوب ريحا من بوكوك إلى مجموعة IGLS"
    comparison["finding"] = TOMBS + " ويظل تأريخ ٦٨٧ بآب ٤٢٢م قراءة ترجيحية عند برنتس."
    comparison["sides"][0] = (
        *comparison["sides"][0][:4], "تعيّن المجموعة اللاحقة نقل النقشين في المدخلين ٦٨٧ و٦٨٨.",
    )
    comparison["sides"].append((
        "S296", "IGLS II، ص٣٧٤، ٦٨٧ و٦٨٨", "وصف المدفنين وإحالات الطبعات",
        "تضع المجموعة المدفن الثاني غرب الأول، وتصل إحالة بوكوك فيه بـ CIG 4455 وبرنتس ٢٨٣.",
        "الصفحة تبيّن الموقع النسبي، ويحتاج موضع المدفن اليوم إلى معاينة.",
    ))
    comparison["links"].append(("evidence.html#D64", "صورة صفحة النقشين"))
    data["comparisons"].append(dict(
        id="W52", title="رسم البنّاك في حساب نصيبين بين الصورة والنقل",
        question="كيف يتوافق رسم البنّاك مع مجموع قيد نصيبين في تحرير ٣٩٧؟",
        finding=BENNAK,
        direct={"S290": TD397 + "#page=344", "S295": TD397_SCAN, "S01": TD397 + "#page=56"},
        links=[("evidence.html#D61", "صورة الصفحة"), ("research.html#G08", "بحث حاصل الزيت في ريحا")],
        sides=[
            ("S290", "ص٣٣٦، الملف ص٣٤٤", "النقل الرسمي", "٨٠ بنّاكًا ورسم ٩٢٠؛ المجموع ٤٢٬٧٦٢.",
             "جمع البنود وفق هذه القراءة يعطي ٤٢٬٧٢٢."),
            ("S295", "الأصل ص٥٤٥، المصوّر ص١٤٦", "صورة الأصل", "ترجّح الصورة رسم ٩٦٠، ويوافق الجمع المجموع المكتوب.",
             "الترجيح يخص رسم البنّاك في نصيبين؛ وحدة رقم الزيت في أريحا قيد البحث."),
            ("S01", "مقدمة التحقيق، الملف ص٥٦", "شرح الرسوم", "رسم البنّاك ١٢ آقجة.",
             "يتطابق حاصل ضرب العدد في معدل الرسم مع قراءة ٩٦٠."),
        ],
    ))


def add_evidence_and_articles(data):
    for key, category, title, period, detail, refs, locator, url, state, limit in [
        ("D64", "printed-book", "صفحة مدفني ريحا في طبعة النقوش اليونانية", "١٩٣٩م، سنة النشر",
         TOMBS, "S296 S105 S84", "IGLS II ص٣٧٤، المدخلان ٦٨٧ و٦٨٨", IGLS_RIHA, "linked-scan",
         "موضع المدفنين وصفي بحسب المسح."),
        ("D65", "printed-book", "وصف شاهد قبر البارة وتحقيق نصه", "٥٢٤هـ بحسب التحقيق",
         STELE, "S297", "ج٣ ص١١٠–١١١، الملف ص١٣٤–١٣٥", TCHALENKO_SCAN + "#page=134", "linked-scan",
         "الاسم الشخصي له قراءات محتملة عند المحقّقة."),
        ("D66", "aerial-photo", "بطاقة اللقطة المائلة لعين لاروز", "١٤ حزيران ١٩٣٥م",
         "تصف بطاقة الحافظ لقطة مائلة لعين لاروز تحمل رقم IFPO 22614.", "S299 S90",
         "IFPO 22614، HAL hal-02509967", AIR_OBLIQUE, "catalog-only",
         "اتجاه اللقطة وتعيين المعالم بحاجة إلى مطابقة."),
        ("D67", "aerial-photo", "بطاقة اللقطة العمودية لعين لاروز", "٢٦ آذار ١٩٣٨م",
         "تصف بطاقة الحافظ لقطة عمودية لعين لاروز تحمل رقم IFPO 22663.", "S300",
         "IFPO 22663، HAL hal-02521097", AIR_VERTICAL, "catalog-only",
         "تعيين المعالم ومقارنتها بلقطات ١٩٣٥ يحتاج إلى فحص الصور."),
    ]:
        data["evidence"].append(dict(id=key, category=category, title=title, period=period, detail=detail,
                                     refs=refs, locator=locator, url=url, state=state, limit=limit,
                                     rights="رابط إلى النسخة المنشورة أو بطاقة الحافظ."))

    articles = {row["id"]: row for row in data["articles"]}
    ottoman = articles["ottoman"]
    ottoman["text"] = [
        (OLIVE + " " + BENNAK, refs + " S295")
        if paragraph == OLIVE else (paragraph, refs)
        for paragraph, refs in ottoman["text"]
    ]
    ottoman["refs"] += " S295"
    for key, detail, refs, target, label in [
        ("ancient", TOMBS, "S296 S105 S106 S84", "evidence.html#D64", "مدفنا ريحا في طبعة النقوش"),
        ("medieval", STELE, "S297 S280", "evidence.html#D65", "شاهد قبر البارة"),
        ("ottoman", HARRAN_FINDING, "S298", "archive-access.html#A12", "نسخة تفريغ الحكم ١٩١"),
        ("modern", PHOTOS, "S299 S300 S90", "evidence.html#D67", "لقطتا ١٩٣٥ وبطاقة صورة ١٩٣٨"),
        ("contemporary", WATER, "S301", "timeline.html#T237", "مواقع مشروع المياه سنة ٢٠٢٠"),
    ]:
        article = articles[key]
        article["text"].append((detail, refs))
        article["refs"] = " ".join(dict.fromkeys(article["refs"].split() + refs.split()))
        article["related"].append((target, label))
    ottoman["related"].append(("witnesses.html#W52", "مقابلة أرقام نصيبين"))
