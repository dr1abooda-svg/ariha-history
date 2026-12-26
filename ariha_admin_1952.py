"""Numbered entries for the Ariha subdistrict in the 1952 Syrian directory."""

import csv


DIRECTORY_PDF = "https://mc.dlib.nyu.edu/files/books/aub_aco004070/aub_aco004070_lo.pdf"
DIRECTORY_CSV = "ariha-administrative-directory-1952.csv"
DIRECTORY_SECTION = "ariha-1952"
DIRECTORY_SOURCE = "S508"

# Entry order follows the printed serial numbers. The lower hierarchy uses the
# directory's own “يتبعها” column. Notes flag readings that merit another review.
READINGS = (
    ("أريحا", "حيلا", "مركز الناحية"),
    ("أبدينا", "", "قراءة الحرف قبل الألف بحاجة إلى مقابلة"),
    ("ابقللي", "", ""),
    ("أبلين", "", ""),
    ("أبنة", "", "قراءة الاسم بحاجة إلى مقابلة"),
    ("أحسم", "دللوزة", ""),
    ("أرنبا", "اللج القبلي؛ اللج الشمالي؛ البدرية", "قراءة اسم التابع الأخير بحاجة إلى مقابلة"),
    ("أنب", "", ""),
    ("أورم الجوز", "عيناتا؛ الكفير؛ حلول", ""),
    ("باب الله", "", ""),
    ("البارة", "", ""),
    ("برجهاب", "تل داوود؛ الظاهرية؛ عرى القبلي؛ عرى الشمالي", ""),
    ("بزابور", "", ""),
    ("بسامس", "بيدر شمو؛ نخشورة", "قراءة التابع الثاني بحاجة إلى مقابلة"),
    ("بسنقول", "سنقرة", ""),
    ("بقسمة", "عرشاني فوقاني؛ عرشاني تحتاني؛ القي؛ سيجر؛ فيلون الروح؛ أرحان؛ تقولا؛ الكريز؛ تب عيسى",
     "قراءة اسم القيد وبعض التوابع بحاجة إلى مقابلة"),
    ("بلشون", "", ""),
    ("بليون", "", ""),
    ("بنين", "", ""),
    ("جدرايا", "صراريف؛ تل الصحن", "قراءة التابع الأول بحاجة إلى مقابلة"),
    ("جوزف", "كركي", ""),
    ("الرامي", "سي", "قراءة اسم التابع بحاجة إلى مقابلة"),
    ("سرجة", "رويحة؛ زرعان", ""),
    ("عين شيب", "الملاح", ""),
    ("عين لاروز", "", ""),
    ("فيلون", "", ""),
    ("كفر حايا", "", ""),
    ("كفر زبيا", "", ""),
    ("كفر شلاية", "", ""),
    ("كفرلاته", "معر طبعي", ""),
    ("كفرميد", "بقليد؛ أبو زبير", "قراءة اسم القيد والتابع الأول بحاجة إلى مقابلة"),
    ("كفر نجد", "", ""),
    ("كنصفرة", "", ""),
    ("كنيسة", "", ""),
    ("كورين", "", ""),
    ("محبل", "", "قراءة الاسم بحاجة إلى مقابلة"),
    ("مرتين", "", ""),
    ("مرعيان", "", ""),
    ("المسطومة", "", ""),
    ("مصيبين", "", ""),
    ("معترم", "معيان؛ معلتاية", "توافق معيان رسم Maayane في دليل ١٩٤٥؛ يرد معبان في نقل قائمة الغزي"),
    ("معراتة", "قرصايا", ""),
    ("معر بليت", "", ""),
    ("معرزاف", "", ""),
    ("معالي", "", ""),
    ("مغارة", "", ""),
    ("منطف", "كدورة", ""),
    ("الموزرة", "حيات؛ شاغوريت", "قراءة التابع الأول بحاجة إلى مقابلة"),
    ("نحلة", "قرط؛ عليا؛ بالس", ""),
    ("نحليا", "المقبلة", ""),
)

HEADERS = ("الرقم في الدليل", "اسم الموضع", "يتبعه في الدليل", "صفحة الطبعة", "ملاحظة القراءة")


def directory_rows():
    for ordinal, (name, dependencies, note) in enumerate(READINGS, 1):
        printed_page = 155 if ordinal <= 16 else 156 if ordinal <= 46 else 157
        yield dict(
            id=f"AD1952-{ordinal:02d}", ordinal=ordinal, name=name,
            dependencies=dependencies, printedPage=printed_page, note=note,
            url=f"{DIRECTORY_PDF}#page={printed_page + 6}",
        )


def render_directory(e, ext, link, refs, section, table):
    rows = [
        [
            f'<span id="{row["id"]}">{row["ordinal"]}</span>',
            e(row["name"]), e(row["dependencies"] or "—"),
            ext(row["url"], row["printedPage"]), e(row["note"]),
        ]
        for row in directory_rows()
    ]
    desc = (
        "خمسون قيدًا مرقّمًا في ناحية أريحا التابعة لقضاء إدلب بمحافظة حلب. "
        "يعرض الجدول التبعية الإدارية كما سجلتها النشرة، وتحتاج حدود الناحية إلى خريطة مستقلة."
    )
    return section(
        "بلدات وقرى ناحية أريحا سنة ١٩٥٢",
        f'<div class="action-row">{ext(DIRECTORY_PDF + "#page=5", "غلاف النشرة")}'
        f'{link(DIRECTORY_CSV, "تنزيل القيود CSV", "button")}</div>'
        + table(HEADERS, rows, "التقسيمات الإدارية في الجمهورية السورية، ص١٥٥–١٥٧")
        + refs(DIRECTORY_SOURCE),
        DIRECTORY_SECTION, desc,
    )


def export_directory():
    with open(DIRECTORY_CSV, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["معرّف الأرشيف", *HEADERS, "صورة الصفحة", "المصدر"])
        for row in directory_rows():
            writer.writerow([
                row["id"], row["ordinal"], row["name"], row["dependencies"], row["printedPage"],
                row["note"], row["url"], DIRECTORY_SOURCE,
            ])
