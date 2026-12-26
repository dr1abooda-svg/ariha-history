"""Cross-reference census and directory names with OCHA's 2018 community codes."""

import csv
import json
from pathlib import Path

from ariha_admin_boundaries import SUBDISTRICTS
from ariha_census_comparison import SECTION as CENSUS_SECTION, TABLES, comparable_name, comparison_rows


SECTION = "community-codes"
CSV_FILE = "ariha-community-code-comparison.csv"
SOURCE_ID = "S540"
SOURCE_URL = "https://data.humdata.org/dataset/syrian-arab-republic-populated-places"
SOURCE_XLSX = (
    "https://data.humdata.org/dataset/0d8e197b-e8bc-4cd5-aa3d-741cec540698/"
    "resource/a4495e12-eb71-42ba-9cef-7a3aef2db792/download/syr_populatedplaces_tabulardata.xlsx"
)
DIRECTORY_ONLY = {
    "AC1952-09-1": "SY070502",  # عيناتا
    "AC1952-23-1": "SY070500",  # رويحة
    "AC1952-30-1": "SY070500",  # معر طبعي
    "AC1952-32-0": "SY070500",  # كفر نجد
    "AC1952-42-1": "SY070502",  # قرصايا
    "AC1952-47-1": "SY070500",  # كدورة
    "AC1952-50-1": "SY070500",  # المقبلة
}
HEADERS = (
    "الاسم في السجل الأقدم", "ناحية التعداد أو تبعية الدليل",
    "الاسم في سجل أوتشا", "ناحية أوتشا", "رمز التجمع", "نتيجة المقابلة",
)
STATUS = {
    "same": "مطابق في الناحية نفسها",
    "variant": "صيغة محتملة في الناحية نفسها",
    "directory": "اسم مطابق أو فرق مسافة",
    "missing": "بلا مقابل معيّن",
}


def community_records():
    data = json.loads(Path("ariha-community-code-records.json").read_bytes())
    by_name = {(district, comparable_name(name)): (name, code, object_id)
               for name, code, district, object_id in data}
    if len(by_name) != len(data):
        raise ValueError("Ambiguous names in the community code witnesses")

    historical_rows = list(comparison_rows())
    by_census = {}
    for row in historical_rows:
        if row["modern"] and row["source"]:
            by_census.setdefault((row["source"], row["modern"]), []).append((row["id"], row["old"]))
    districts = {code: name for code, name, _ in SUBDISTRICTS}
    for (source, district, labels), (code, _, _) in zip(TABLES, SUBDISTRICTS, strict=True):
        for ordinal, label in enumerate(labels.split("|"), 1):
            comparison_name = "بدرية" if label == "البدرية" else label
            record = by_name.get((code, comparable_name(comparison_name)))
            name, pcode, object_id = record or ("", "", "")
            status = "missing"
            if record:
                status = "variant" if label == "البدرية" else "same"
            yield dict(
                id=f"OC2004-{code}-{ordinal:02d}", year=2004, old=label,
                oldDistrict=district, oldSource=source, oldURL="",
                crosswalk=by_census.get((source, label), ()), name=name,
                district=district if record else "", districtCode=code if record else "",
                pcode=pcode, objectId=object_id, status=status,
            )
    for row in historical_rows:
        code = DIRECTORY_ONLY.get(row["id"])
        if not code:
            continue
        name, pcode, object_id = by_name[(code, comparable_name(row["old"]))]
        yield dict(
            id="OC2018-" + pcode, year=1952, old=row["old"],
            oldDistrict=row["parent"] or "ناحية أريحا", oldSource="S508", oldURL=row["oldURL"],
            crosswalk=((row["id"], row["old"]),), name=name, district=districts[code], districtCode=code,
            pcode=pcode, objectId=object_id, status="directory",
        )


def record_cells(row):
    return row["old"], row["oldDistrict"], row["name"], row["district"], row["pcode"], STATUS[row["status"]]


def render_community_codes(e, ext, link, refs, section, table, sources):
    records = list(community_records())

    def rendered_rows(year):
        rows = []
        for row in records:
            if row["year"] != year:
                continue
            name, old_district, ocha_name, district, pcode, status = record_cells(row)
            old_ref = row["oldURL"] or sources[row["oldSource"]]["url"]
            evidence = ext(old_ref, "الدليل" if year == 1952 else "جدول التعداد")
            for anchor, older_name in row["crosswalk"]:
                evidence += " · " + link("#" + anchor, "١٩٥٢ · " + older_name)
            rows.append([
                f'<span id="{row["id"]}">{e(name)}</span>', e(old_district),
                e(ocha_name or "—"), e(district or "—"), f'<bdi dir="ltr">{e(pcode or "—")}</bdi>',
                e(status), evidence,
            ])
        return rows

    body = (
        '<p>قوبلت أسماء ٧٨ تجمعًا في تعداد ٢٠٠٤ بأسماء سجل أوتشا في الناحية نفسها. '
        'وسُجلت سبعة أسماء من دليل ١٩٥٢ ظهرت في سجل أوتشا بعد أن بقيت بلا مقابل معيّن في جداول التعداد المفحوصة. '
        'يدل الرمز على سجل التجمع في النسخة المرجعية لعام ٢٠١٨. وتبقى مطابقة الموضع التاريخي وحدوده مسألة مستقلة.</p>'
        '<div class="action-row">'
        + link(CSV_FILE, "تنزيل مقابلة رموز التجمعات CSV", "button")
        + ext(SOURCE_URL, "صفحة مجموعة أوتشا")
        + link("#" + CENSUS_SECTION, "مقابلة ١٩٥٢ و٢٠٠٤", "button")
        + '</div>'
        + table((*HEADERS, "الشاهد"), rendered_rows(2004), "تعداد ٢٠٠٤ وسجل التجمعات المرجعي ٢٠١٨")
        + table((*HEADERS, "الشاهد"), rendered_rows(1952), "أسماء إضافية من دليل ١٩٥٢ في سجل أوتشا")
        + refs(SOURCE_ID + " S508 S54 S55 S56 S516")
    )
    return section("رموز التجمعات في سجل أوتشا ٢٠١٨", body, SECTION)


def export_community_codes(sources):
    with open(CSV_FILE, "w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["معرّف المقابلة", "سنة السجل الأقدم", *HEADERS, "رمز الناحية",
                         "OBJECTID", "رابط السجل الأقدم", "ملف أوتشا"])
        for row in community_records():
            writer.writerow([
                row["id"], row["year"], *record_cells(row), row["districtCode"],
                row["objectId"], row["oldURL"] or sources[row["oldSource"]]["url"], SOURCE_XLSX,
            ])
