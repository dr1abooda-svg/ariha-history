"""Render the current OCHA comparison layer from the checked-in GIS extract."""

import json
from pathlib import Path


BOUNDARIES_FILE = "ariha-subdistrict-boundaries.geojson"
BOUNDARIES_SECTION = "admin-boundaries"
BOUNDARIES_SOURCE = "https://data.humdata.org/dataset/cod-ab-syr"
BOUNDARIES_RESOURCE = (
    "https://data.humdata.org/dataset/356a63e9-90aa-4b9c-a938-58ef24469c00/"
    "resource/e08ec190-4608-4e17-ad42-c46438579220/download/syr_admin_boundaries.geojson.zip"
)
BOUNDARIES_LICENSE = "https://creativecommons.org/licenses/by/3.0/igo/"
BOUNDARIES_SOURCE_ID = "S534"

# Order matches the four census tables in the archive comparison.
SUBDISTRICTS = (
    ("SY070500", "مركز أريحا", "#45887a"),
    ("SY070501", "إحسم", "#b38b49"),
    ("SY070502", "محمبل", "#8876ad"),
    ("SY070000", "مركز إدلب", "#5682b5"),
)


def read_features():
    return json.loads(Path(BOUNDARIES_FILE).read_bytes())["features"]


def render_boundary_layer(e):
    features = {item["properties"]["adm3_srcid"]: item for item in read_features()}
    layer = [
        {"color": color, "polygons": features[code]["geometry"]["coordinates"]}
        for code, _, color in SUBDISTRICTS
    ]
    legend = "".join(
        f'<span><i class="map-boundary-swatch" style="background-color:{color}"></i>{e(name)}</span>'
        for _, name, color in SUBDISTRICTS
    )
    return (
        '<p class="map-boundary-control"><label for="mapShowBoundaries">'
        '<input id="mapShowBoundaries" type="checkbox" aria-controls="mapBoundaries"> '
        'حدود النواحي المرجعية</label></p>'
        f'<div id="mapBoundaryLegend" class="legend" hidden>{legend}</div>'
        f'<script id="mapBoundaryData" type="application/json">{json.dumps(layer, separators=(",", ":"))}</script>'
    )


def render_boundary_section(e, ext, link, refs, section, table):
    names = {code: name for code, name, _ in SUBDISTRICTS}
    rows = []
    for feature in read_features():
        prop = feature["properties"]
        code = prop["adm3_srcid"]
        rows.append([
            e(names[code]), e(prop["adm2_name1"]),
            f'<bdi dir="ltr">{e(code)}</bdi>',
            f'<bdi dir="ltr">{e(prop["adm3_pcode"])}</bdi>',
        ])
    body = (
        '<p>ترسم الطبقة أربع نواحٍ من مجموعة الحدود الإدارية المشتركة لأوتشا. '
        'يحتفظ الملف بإحداثيات الأشكال الأصلية كما نُشرت. وتحتاج حدود الناحية في ١٩٥٢ '
        'وسنوات تغيّر تبعية القرى إلى خرائط وقرارات مؤرخة.</p>'
        '<div class="action-row">'
        + link(BOUNDARIES_FILE, "تنزيل حدود النواحي GeoJSON", "button")
        + ext(BOUNDARIES_SOURCE, "بيانات أوتشا وسجل الإتاحة")
        + ext(BOUNDARIES_LICENSE, "ترخيص CC BY 3.0 IGO")
        + '</div>'
        + table(("الناحية", "المنطقة", "رمز المصدر", "المعرّف في الملف"), rows, "أوتشا، المستوى الإداري الثالث")
        + refs(BOUNDARIES_SOURCE_ID)
    )
    return section("حدود النواحي المرجعية من أوتشا", body, BOUNDARIES_SECTION)
