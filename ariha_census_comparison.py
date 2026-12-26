"""Compare the 1952 directory with the settlement rows in four 2004 tables."""

import csv

from ariha_admin_1952 import DIRECTORY_SECTION, DIRECTORY_SOURCE, directory_rows


SECTION = "ariha-1952-2004"
DOWNLOAD = "ariha-administrative-comparison-1952-2004.csv"
IDLIB_CENSUS = (
    "https://web.archive.org/web/20130313164612id_/http://www.cbssyr.org/"
    "new%20web%20site/General_census/census_2004/NH/TAB07-1-2004.htm"
)
TABLES = (
    ("S54", "مركز أريحا", (
        "أريحا|نحلة|كورين|كفرلاته|سرجة|نحليا|كفر شلايا|منطف|شنان|معترم|معربليت|كفرزيبا|مصيبين|"
        "مجدليا|باب الله|ابنه|بزابور|برجهاب|معرزاف|البدرية|ابقللي|بنين|أورم الجوز|الظاهرية"
    )),
    ("S55", "إحسم", (
        "احسم|البارة|كنصفرة|الرامي|بليون|بسامس|مرعيان|بلشون|الموزرة|جوزف|ابلين|معراتة|المغارة|"
        "عين لاروز|فركيا|ارنبة|كفر حايا|ابديتا|دير سنبل"
    )),
    ("S56", "محمبل", (
        "محمبل|بسنقول|جدرايا|صراريف|عرى القبلي_عدوان|الكنيسة|المطلة أريحا|اللج الشمالي|كفرميد|"
        "حلول|بفطامون|حيلا|الصحن|انب|بقليد|شاغوريت|المرج|بيدر شمسو|السد|حميمات|بالس"
    )),
    ("S516", "مركز إدلب", (
        "إدلب|المسطومة|النيرب|فيلون|قميناس|سيجر - بقسمته|كفروحين|عين شيب|عرشاني|"
        "الكريز|مرتين|تب عيسى_شرقية وغربية|عقربات|عرى الشمالية"
    )),
)
VARIANTS = {
    "أبدينا": "ابديتا",
    "أبنة": "ابنه",
    "أرنبا": "ارنبة",
    "البدرية": "البدرية",
    "عرى القبلي": "عرى القبلي_عدوان",
    "عرى الشمالي": "عرى الشمالية",
    "بيدر شمو": "بيدر شمسو",
    "بقسمة": "سيجر - بقسمته",
    "عرشاني فوقاني": "عرشاني",
    "عرشاني تحتاني": "عرشاني",
    "سيجر": "سيجر - بقسمته",
    "تب عيسى": "تب عيسى_شرقية وغربية",
    "تل الصحن": "الصحن",
    "كفر زبيا": "كفرزيبا",
    "كفر شلاية": "كفر شلايا",
    "كنيسة": "الكنيسة",
    "محبل": "محمبل",
    "مغارة": "المغارة",
}
STATUS = {
    "same": "الرسم نفسه",
    "normalized": "فرق همزة أو مسافة",
    "candidate": "اسم محتمل",
    "unmatched": "بلا مقابل معيّن",
}
HEADERS = ("الاسم في دليل ١٩٥٢", "يتبع في دليل ١٩٥٢", "الاسم في تعداد ٢٠٠٤",
           "الناحية في ٢٠٠٤", "نتيجة المقابلة")


def comparable_name(name):
    name = "".join(name.split())
    return "ا" + name[1:] if name.startswith(("أ", "إ")) else name


def comparison_rows():
    census = {}
    for source, subdistrict, names in TABLES:
        for name in names.split("|"):
            key = comparable_name(name)
            if key in census:
                raise ValueError(f"Ambiguous census label: {name}")
            census[key] = (name, subdistrict, source)

    for entry in directory_rows():
        dependents = entry["dependencies"].split("؛ ") if entry["dependencies"] else []
        for number, name in enumerate((entry["name"], *dependents)):
            candidate = VARIANTS.get(name)
            modern, subdistrict, source = census.get(comparable_name(candidate or name), ("", "", ""))
            if candidate and not source:
                raise ValueError(f"Missing candidate in census transcriptions: {candidate}")
            if candidate:
                status = "candidate"
            elif name == modern:
                status = "same"
            elif modern:
                status = "normalized"
            else:
                status = "unmatched"
            yield dict(
                id=f"AC1952-{entry['ordinal']:02d}-{number}",
                old=name, parent=entry["name"] if number else "",
                entry=entry["id"], oldPage=entry["printedPage"], oldURL=entry["url"],
                modern=modern, subdistrict=subdistrict, source=source, status=status,
            )


def render_comparison(e, ext, link, refs, section, table, sources):
    records = list(comparison_rows())
    body = (
        '<div class="action-row">'
        + link("#" + DIRECTORY_SECTION, "دليل ١٩٥٢", "button")
        + link(DOWNLOAD, "تنزيل المقابلة CSV", "button")
        + link("witnesses.html#W87", "قراءة الشواهد", "button")
        + link("witnesses.html#W92", "سكان أريحا في تعداد ١٩٧٠", "button")
        + link("#community-codes", "رموز التجمعات في سجل أوتشا ٢٠١٨", "button")
        + '</div><p>قوبلت الأسماء بنواحي مركز أريحا وإحسم ومحمبل ومركز إدلب في تعداد ٢٠٠٤. '
        'تُعلَّم الصيغ غير المحققة والأسماء التي تختلف حروفها أو تظهر في قيد مركب بعبارة «اسم محتمل». '
        'وتعني عبارة «بلا مقابل معيّن» أن المقابلة اقتصرت على الجداول الأربعة. '
        'تحتاج تواريخ تبدّل التبعية وحدود النواحي إلى قرارات وخرائط مستقلة.</p>'
    )
    rows = []
    for row in records:
        old = link("#" + row["entry"], row["old"])
        citation = ext(row["oldURL"], f'دليل ١٩٥٢ · ص{row["oldPage"]}')
        if row["source"]:
            citation += " · " + ext(sources[row["source"]]["url"], "تعداد ٢٠٠٤")
        rows.append([
            f'<span id="{row["id"]}">{old}</span>', e(row["parent"] or "قيد مرقّم"),
            e(row["modern"] or "—"), e(row["subdistrict"] or "—"),
            e(STATUS[row["status"]]), citation,
        ])
    body += table((*HEADERS, "الصفحات والجداول"), rows, "مقابلة الأسماء والتبعية في السجلين")
    body += refs(" ".join((DIRECTORY_SOURCE, *(table_source for table_source, _, _ in TABLES))))
    return section(
        "ناحية أريحا بين دليل ١٩٥٢ وتعداد ٢٠٠٤", body, SECTION,
        "مقابلة ٥٠ قيدًا مرقّمًا و٤٤ تابعًا مع ٧٨ اسمًا في جداول التعداد الأربعة.",
    )


def export_comparison(sources):
    with open(DOWNLOAD, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["معرّف المقابلة", "معرّف قيد ١٩٥٢", *HEADERS,
                         "صورة صفحة ١٩٥٢", "مصدر ٢٠٠٤", "جدول ٢٠٠٤"])
        for row in comparison_rows():
            source = row["source"]
            writer.writerow([
                row["id"], row["entry"], row["old"], row["parent"], row["modern"],
                row["subdistrict"], STATUS[row["status"]], row["oldURL"],
                source, sources[source]["url"] if source else "",
            ])
