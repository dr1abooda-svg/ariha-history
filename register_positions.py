"""Reading positions in the published facsimile of the 1536 Ariha register."""

from facsimile_research import TD397_IMAGE


# Row centres on renders of each undivided PDF page.
# Irregular side entries and the figures below each neighbourhood are outside this index.
FOLIOS = [
    (535, 151, "اليسار", "محلة عليم", "L17", 2346,
     [535, 610, 677, 744, 812, 880, 947, 1015, 1081, 1150, 1218, 1287,
      1355, 1422, 1490, 1558, 1629, 1697, 1768, 1831, 1897, 1970, 2031]),
    (536, 150, "اليمين", "المحلة الثانية", "L18", 2351,
     [416, 480, 543, 609, 675, 743, 812, 879, 948, 1015, 1080, 1148, 1213,
      1284, 1354, 1419, 1488, 1557, 1621, 1688, 1755, 1822, 1890, 1958, 2017]),
    (537, 150, "اليسار", "تتمة المحلة الثانية", "L18", 2351,
     [350, 421, 495, 559, 625, 693, 756]),
    (575, 132, "اليسار", "قيد معربليت", "L04", 2959,
     [505, 586, 673, 758, 843, 928, 1014, 1103, 1191, 1273]),
    (576, 131, "اليمين", "قيد كفرلاتا", "L03", 2957,
     [1280, 1361, 1443, 1530, 1614, 1698, 1788]),
]

SAMPLE_NOTE = "اقتُصر على رسم الاسم في الصورة."


def add_register_positions(data):
    data["registerRows"] = [
        dict(id=f"A{page}-L{row:02}", page=page, pdfPage=pdf_page, side=side, quarter=quarter, place=place,
             row=row, height=round(center * 100 / image_height, 1),
             url=f"{TD397_IMAGE}#page={pdf_page}")
        for page, pdf_page, side, quarter, place, image_height, centers in FOLIOS
        for row, center in enumerate(centers, 1)
    ]
    data["registerSamples"] = [
        dict(id="AR01", row="A535-L01", column="الموضع الأول من اليمين", reading="عليم",
             candidate="N001", note="تتفق القراءة الأولية للاسم مع بند عليم في القائمة."),
        dict(id="AR02", row="A535-L01", column="الموضع التاسع من اليمين", reading="إبراهيم",
             candidate="", note="صُحّح رقم الموضع بعد إعادة عد مجموعات الكتابة في السطر من الصورة."),
        dict(id="AR03", row="A536-L01", column="الموضع الثاني من اليمين", reading="أبو بكر",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR04", row="A537-L02", column="الموضع الرابع من اليمين", reading="عبد…",
             candidate="", note="تُراجع قراءة «قاسم» السابقة. يظهر في الصورة اسم مركّب يبدأ بعبد، وتبقى تتمته مفتوحة."),
        dict(id="AR05", row="A535-L01", column="الموضع الثالث من اليمين", reading="قاسم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR06", row="A535-L01", column="الموضع الخامس من اليمين", reading="أبو بكر",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR07", row="A535-L02", column="الموضع الأول من اليمين", reading="أبو بكر",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR08", row="A536-L03", column="الموضع الأول من اليمين", reading="إبراهيم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR09", row="A537-L01", column="أقصى اليسار", reading="إبراهيم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR10", row="A537-L03", column="الموضع التاسع من اليمين", reading="عبد الرحيم",
             candidate="", note="قراءة أولية لاسم في تتمة المحلة الثانية. رسم الأب يحتاج إلى مقابلة مستقلة."),
        dict(id="AR11", row="A535-L03", column="الموضع الرابع من اليمين", reading="أبو بكر",
             candidate="", note="الرسم أسفل الاسم أقرب إلى علامة الإحالة «او» في نظائر الدفتر. اسم الأب ومرجع العلامة يحتاجان إلى تدقيق."),
        dict(id="AR12", row="A535-L03", column="الموضع الخامس من اليمين", reading="أبو بكر",
             candidate="", note="قيد مجاور يكرر رسم الاسم الأول. يحتاج اسم الأب إلى مقابلة مستقلة."),
        dict(id="AR13", row="A535-L03", column="الموضع السادس من اليمين", reading="علي",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR14", row="A535-L01", column="الموضع السابع من اليمين", reading="عثمان",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR15", row="A537-L01", column="الموضع الخامس من اليمين", reading="أبو بكر",
             candidate="", note="أسفل الاسم رسم يرجّح «محمد». يحتاج رسم الأب إلى مقابلة مستقلة."),
        dict(id="AR16", row="A537-L02", column="الموضع الثالث من اليمين", reading="عبد القادر",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR17", row="A537-L04", column="الموضع الثامن من اليمين", reading="أبو بكر",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR18", row="A535-L01", column="الموضع الرابع من اليمين", reading="مصطفى",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR19", row="A535-L02", column="الموضع الثالث من اليمين", reading="يوسف",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR20", row="A535-L02", column="الموضع الرابع من اليمين", reading="قاسم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR21", row="A536-L01", column="الموضع الأول من اليمين", reading="محمد",
             candidate="", note="قراءة مرجّحة لرسم مختصر. تبقى صلته بالاسم في رأس المحلة مفتوحة."),
        dict(id="AR22", row="A537-L01", column="الموضع الثاني من اليمين", reading="صالح",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR23", row="A537-L01", column="الموضع الثالث من اليمين", reading="قاسم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR24", row="A537-L02", column="الموضع الثاني من اليمين", reading="عبد الكريم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR25", row="A535-L02", column="الموضع السادس من اليمين", reading="إبراهيم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR26", row="A537-L03", column="الموضع السادس من اليمين", reading="يوسف",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR27", row="A537-L04", column="الموضع السابع من اليمين", reading="علي",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR28", row="A575-L01", column="الموضع الرابع من اليمين", reading="يوسف",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR29", row="A575-L03", column="الموضع السادس من اليمين", reading="علي",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR30", row="A575-L04", column="الموضع السادس من اليمين", reading="إبراهيم",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR31", row="A576-L01", column="الموضع الخامس من اليمين", reading="محمد",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR32", row="A576-L01", column="الموضع السابع من اليمين", reading="داود",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR33", row="A576-L03", column="الموضع الرابع من اليمين", reading="خالد",
             candidate="", note=SAMPLE_NOTE),
        dict(id="AR34", row="A576-L03", column="الموضع السادس من اليمين", reading="يوسف",
             candidate="", note=SAMPLE_NOTE),
    ]
    data["claims"].append([
        "C91", "الأسماء والدفاتر", "٩٤٣هـ / ١٥٣٦م",
        "دليل الأسطر الاسمية في صور تحرير أريحا",
        "عُيّنت ٢٣ مجموعة أفقية في ص٥٣٥، و٢٥ في ص٥٣٦، و٧ في ص٥٣٧. يحدد الدليل نصف الصورة وموضع السطر، مع ٢٧ قراءة أولية. في السطر الثالث من ص٥٣٥ ظهر رسم أقرب إلى علامة الإحالة «او» أسفل قيد أبي بكر الرابع من اليمين. يتطلب تعيين مرجع العلامة وتدقيق الأسماء والآباء مقابلة مستقلة.",
        "verified", "S03 S01",
    ])


def render_register_positions(ctx):
    data = ctx["d"]
    section, notice, table = ctx["section"], ctx["notice"], ctx["table"]
    escape, link, ext, refs = ctx["e"], ctx["link"], ctx["ext"], ctx["refs"]
    rows = data["registerRows"]
    row_index = {row["id"]: row for row in rows}
    sample_rows = []
    for sample in data["registerSamples"]:
        row = row_index[sample["row"]]
        label = f'{row["page"]}، السطر {row["row"]}'
        note = escape(sample["note"])
        if sample["candidate"]:
            note += " " + link("names.html#" + sample["candidate"], "بند القائمة", "ref")
        father = " · ".join(filter(None, (sample.get("fatherReading"), sample.get("fatherKind"))))
        sample_rows.append([
            f'<strong id="{escape(sample["id"])}">{escape(sample["reading"])}</strong>',
            link("#" + row["id"], label), escape(sample["column"]), escape(father or "—"), note,
        ])
    content = notice(
        "طريقة الاستشهاد بالسطر",
        "يبدأ ترقيم الأسطر من أول سطر في القيد المعنون في الصفحة. يُعَدّ موضع الكتابة داخل السطر من اليمين، "
        "ويُقاس ارتفاعه من أعلى صفحة الملف المصوّرة كاملة. يبقى باب الآباء والصفات والقراءة المستقلة مفتوحًا. "
        + refs("S03 S01"),
    )
    content += table(["قراءة أولية للاسم", "صفحة وسطر", "موضع الكتابة", "رسم الأب أو الإحالة", "المقابلة"],
                     sample_rows, "قراءات أولية من الصور")
    content += (
        '<div class="action-row">' + link("td397-rows.csv", "تنزيل دليل الأسطر CSV", "button")
        + " " + link("td397-readings.csv", "تنزيل القراءات الأولية CSV", "button") + "</div>"
    )

    for page, pdf, side, quarter, _, _, centers in FOLIOS:
        page_rows = [
            [f'<strong id="{escape(row["id"])}">{escape(row["row"])}</strong>',
             escape(f'{row["height"]:.1f}٪')]
            for row in rows if row["page"] == page
        ]
        content += (
            f'<details><summary>{escape(quarter)} · ص{page} · {len(centers)} سطرًا</summary>'
            + '<p>' + ext(f"{TD397_IMAGE}#page={pdf}", f"فتح صورة ص{page} لدى الحافظ") + '</p>'
            + table(["السطر من بدء القيد", "الارتفاع التقريبي"], page_rows,
                    f"ص{page}، النصف {side} من صفحة الملف {pdf}")
            + "</details>"
        )
    return section("دليل مواضع أسطر الأسماء", content, "register-rows")
