"""Primary evidence for the 1906 guide and the 2004 census of Ariha."""
from pathlib import Path

from editorial_reviews import apply_gap_reviews


_CENSUS_PATH = "http://www.cbssyr.org/new%20web%20site/General_census/census_2004/NH/"


def _tab(timestamp, number):
    return f"https://web.archive.org/web/{timestamp}id_/{_CENSUS_PATH}TAB07-{number}-2004.htm"


def add_population_evidence(data, release_date):
    guide = next(source for source in data["sources"] if source["id"] == "S24")
    guide.update(
        detail=("Palestine and Syria، لايبزيغ، كارل بيدكر، الطبعة الإنجليزية الرابعة، ١٩٠٦، "
                "ص٣٧٢، الطريق ٤٥. يذكر Rîhâ بعد كفرلاتا عند سفح جبل الأربعين."),
        url="https://archive.org/details/palestinesyriawi00karl",
        direct=("https://upload.wikimedia.org/wikipedia/commons/4/41/"
                "Palestine_and_Syria_with_the_chief_routes_through_Mesopotamia_and_Babylonia"
                "%3B_handbook_for_travellers%3B_%28IA_palestinesyriawi00karl%29.pdf#page=566"),
        access="طبعة مصوّرة متاحة",
        available="قُرئت الصفحة التي تذكر البلدة وتقدير سكانها.",
        accessCode="read", statusDate=release_date,
        checkScope="الصفحة ٣٧٢ المصوّرة وبيانات الطبعة. لم يتحدد تاريخ الرصد الميداني.",
        relatedClaims=["C60"], relatedGaps=["G11"], relatedPlaces=["L01", "L03"],
        relatedEvents=["T45"],
    )
    for source_id, title, rows, timestamp, number in [
        ("S54", "ناحية مركز أريحا", "صف أريحا وصف مجموع الناحية", "20130206104040", 24),
        ("S55", "ناحية إحسم", "صف مجموع الناحية", "20130206104045", 25),
        ("S56", "ناحية محمبل ومجموع منطقة أريحا", "صف مجموع ناحية محمبل وصف مجموع المنطقة", "20130206104050", 26),
    ]:
        data["sources"].append(dict(
            id=source_id, title=f"المكتب المركزي للإحصاء، تعداد ٢٠٠٤: {title}",
            type="reference", kind="جدول من التعداد الرسمي في نسخة مؤرشفة",
            detail=f"نتائج تعداد السكان والمساكن في محافظة إدلب. TAB07-{number}-2004.htm. {rows}.",
            access="نسخة مؤرشفة من موقع المكتب المركزي للإحصاء",
            available="فُحص عنوان الوحدة الإدارية وصفها في عمود مجموع السكان.",
            accessCode="read", url=_tab(timestamp, number), statusDate=release_date,
            checkScope="الصفوف المعنية من جدول التعداد على مستوى المدينة والقرية.",
            workKey=source_id, sharedAccess=None, relatedClaims=["C27"], relatedGaps=["G12"],
            relatedPlaces=["L01"] if source_id == "S54" else [], relatedEvents=["T24"],
        ))

    census = next(claim for claim in data["claims"] if claim[0] == "C27")
    census[3:] = [
        "39,501 للمدينة، 83,487 لناحية مركز أريحا، 175,994 للمنطقة",
        ("تطابقت الأرقام مع صفوف طبعات الجداول الرسمية المؤرشفة. تجمع المنطقة مركز أريحا "
         "(83,487) وإحسم (65,409) ومحمبل (27,098). هذه وحدات تعداد سنة ٢٠٠٤."),
        "verified", "S54 S55 S56",
    ]
    data["claims"].append([
        "C60", "السكان", "1906م، سنة نشر الدليل",
        "يقدّر دليل بيدكر سكان ريحا بنحو 3,000 نسمة",
        ("تحدد ص٣٧٢ البلدة السورية على الطريق من كفرلاتا عند سفح جبل الأربعين. "
         "الطبعة مؤرخة بسنة ١٩٠٦، وتبقى سنة التقدير وطريقة جمعه غير محددتين."),
        "verified", "S24",
    ])
    census_event = next(item for item in data["timeline"] if item["id"] == "T24")
    census_event.update(
        title="تعداد السكان والمساكن في أريحا",
        description="أحصى التعداد 39,501 في المدينة و83,487 في ناحية مركز أريحا و175,994 في منطقة أريحا.",
        level="verified", refs="S54 S55 S56",
    )
    guide_event = dict(
        id="T45", era="modern", period="1906م", title="ريحا في دليل بيدكر للرحلات",
        description=("تقدير بنحو 3,000 نسمة في بلدة ريحا عند سفح جبل الأربعين. "
                     "السنة المثبتة هي سنة النشر."),
        level="verified", refs="S24", claims="C60", gaps="G11", places="L01 L03",
        archive="", topic="السكان", dateKind="سنة نشر الدليل", gregorianRange=(1906, 1906),
    )
    first_later_modern = next(i for i, item in enumerate(data["timeline"])
                              if item["era"] == "modern" and
                              (item["gregorianRange"] or (0, 0))[0] > 1906)
    data["timeline"].insert(first_later_modern, guide_event)

    for entry in data["historicalCoverage"]:
        if entry[3] == "G12":
            entry[2] = "جداول رسمية للمدينة والناحية والمنطقة"
    for gap in data["gaps"]:
        if gap["id"] == "G11":
            gap.update(
                known=("وُجد تقدير ٣٬٠٠٠ نسمة للبلدة السورية في ص٣٧٢ من الطبعة الإنجليزية الرابعة. "
                       "يوضح وصف الطريق موقعها بين كفرلاتا وسرمين وإدلب."),
                missing="تاريخ الرصد الميداني أو مصدر التقدير الأول.",
                reason="الدليل مؤرخ بسنة ١٩٠٦. الفقرة لا تؤرخ للعدّ أو تبيّن منهجه.",
                close="تعيين النسخة التي ورد فيها التقدير أول مرة أو العثور على شاهد يحدد سنة الرصد.",
            )
        elif gap["id"] == "G12":
            gap.update(
                known=("تظهر مدينة أريحا في TAB07-24 بمجموع ٣٩٬٥٠١، وناحية مركز أريحا بمجموع ٨٣٬٤٨٧. "
                       "يظهر مجموع المنطقة ١٧٥٬٩٩٤ في TAB07-26."),
                missing="عُثر على جداول النواحي الثلاث وفُحصت صفوفها.",
                reason="الرابط المتداول سابقًا يقود إلى جدول ناحية دركوش. عُثر على ملفات منطقة أريحا في الفهرس نفسه.",
                close=("تطابق اسم المدينة والناحية والمنطقة مع صفوف التعداد. يساوي مجموع "
                       "مركز أريحا وإحسم ومحمبل الرقم الرسمي للمنطقة."),
            )
    apply_gap_reviews(data, Path("population-reviews.json"))

    article = next(item for item in data["articles"] if item["id"] == "modern")
    article["text"][1] = (
        "يربط مدخل الموسوعة العربية أريحا بسفح جبل الأربعين ويصف موقعها على طرق المنطقة. "
        "وقدّر دليل بيدكر المنشور في ١٩٠٦ سكان البلدة بنحو ٣٬٠٠٠، دون تحديد سنة الرصد.",
        "S21 S24",
    )
    article["text"].append((
        "أحصى التعداد الرسمي عام ٢٠٠٤ ٣٩٬٥٠١ في مدينة أريحا و٨٣٬٤٨٧ في ناحية مركز أريحا "
        "و١٧٥٬٩٩٤ في منطقة أريحا. تختلف هذه الوحدات عن بعضها، ويختلف التعداد عن تقدير دليل الرحلات.",
        "S54 S55 S56",
    ))
    article["refs"] = "S44 S21 S24 S54 S55 S56"
    article["related"] = [
        ("timeline.html#T45", "ريحا في دليل بيدكر"),
        ("research.html#G12", "التحقق من تعداد ٢٠٠٤"),
        ("claims.html#C27", "أرقام المدينة والناحية والمنطقة"),
    ]
