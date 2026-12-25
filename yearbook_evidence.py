"""Collation of the published Aleppo yearbooks with their digitized printed pages."""


ISAM = "https://isamveri.org/salname/sayilar.php?sidno=D02458"
SAL1313 = "https://isamveri.org/pdfsal/indir.php?kodno=D02458131300000023"
SAL1314 = "https://isamveri.org/pdfsal/indir.php?kodno=D02458131400000024"
SAL1315 = "https://isamveri.org/pdfsal/indir.php?kodno=D02458131500000025"
SAL1326 = "https://isamveri.org/pdfsal/indir.php?kodno=D02458132600000035"


def apply_yearbook_evidence(data):
    records = {item["id"]: item for item in data["lateRecords"]}
    records["R07"].update(
        locator="الأصل ص٢١٤–٢١٥؛ الملف ص١٩٨–١٩٩", refs="S62 S41", state="facsimile",
        detail=("تذكر ص٢١٤ مدير ناحية أريحا وأربعة أعضاء و٥١ قرية للناحية. وفي ص٢١٥ "
                "يظهر الأريحاوي محمد نوري أفندي مفتي زاده في جدول أصحاب الرتب في قضاء إدلب."),
        limit="وظائف وأسماء في نشرة رسمية. نسبة «اريحالى» لا تثبت صلة النسب بآل المفتي.",
        url=f"{SAL1313}#page=198",
    )
    records["R08"].update(
        locator="الأصل ص٢١٦؛ الملف ص٢٠٠", refs="S62 S41", state="facsimile",
        detail=("يورد وصف قصبة أريحا ٦٥٣ خانة و٤٬٥٣٢ نسمة، ويصف السكان بالمسلمين. "
                "أما جدول ص٢١٧ فيخص قضاء إدلب كله."),
        limit="السنة سنة السالنامة. الخانة ليست فردًا، والوصف لا يسمي السكان أو يؤرخ عملية حصرهم.",
        url=f"{SAL1313}#page=200",
    )
    records["R09"].update(
        title="سالنامة ١٣١٥هـ: قصبة أريحا وناحيتها",
        locator="الأصل ص٢٢٥–٢٢٧؛ الملف ص٢٣٣–٢٣٥", refs="S63 S42", state="facsimile",
        detail=("يظهر مصطفى عاصم أفندي مديرًا للناحية في ص٢٢٥. يورد جدول ص٢٢٦ ٩٠ قرية للناحية "
                "ويكرر اسم محمد نوري أفندي مفتي زاده. يصف نص ص٢٢٧ القصبة بـ٦٥٠ خانة "
                "و٤٬٦٧٠ نسمة."),
        limit="تختلف الخانة والنسمة والقرية في الوحدة والنطاق. سبب اختلاف أعداد القرى بين النشرات غير محدد.",
        url=f"{SAL1315}#page=234",
    )
    data["lateStates"]["facsimile"] = "صورة النشرة المطبوعة مقابلة"

    people = {item["id"]: item for item in data["latePeople"]}
    for person_id in ("P16", "P17", "P18", "P19", "P20", "P21"):
        item = people[person_id]
        item.update(refs="S62 S41", locator="الأصل ص٢١٤؛ الملف ص١٩٨", state="facsimile",
                    note="من جدول الناحية في الصورة المطبوعة. الوظيفة لا تثبت محل الولادة أو النسب.")
    people["P17"].update(
        name="الحاج محمد آغا", latin="Hacı Mehmed Ağa",
        note="تقرأ صورة ص٢١٤ «حاجى محمد آغا». ورد «محمود» في قراءة الأرشيف السابقة.",
    )
    people["P21"].update(
        name="محمد نوري أفندي (مفتي زاده)", latin="Erihalı Müftizade Mehmed Nuri Efendi",
        locator="١٣١٣هـ ص٢١٥؛ ١٣١٥هـ ص٢٢٦", refs="S62 S63",
        role="من أصحاب الرتب غير الموظفين في جدول قضاء إدلب",
        scope="يرد منسوبًا إلى أريحا بصيغة «اريحالى»",
        note="في الصورتين «محمد» حيث ورد «محمود» في القراءة السابقة. لا يثبت اللقب صلة نسب بآل المفتي.",
    )
    data["latePeople"].append(dict(
        id="P22", name="مصطفى عاصم أفندي", latin="Mustafa Âsım Efendi", period="1897–1898",
        record="R09", role="مدير الناحية", scope="إدارة ناحية أريحا",
        note="يظهر اسمه تحت عنوان ناحية أريحا في سالنامة ١٣١٥هـ. لا يحدد القيد تاريخ تسلّم الوظيفة.",
        refs="S63", locator="الأصل ص٢٢٥؛ الملف ص٢٣٣", state="facsimile", kind="salname",
    ))

    data["lateStats"][1]["note"] = "وصف القصبة ص٢١٦. يذكر النص أن سكانها مسلمون. لا تاريخ للرصد."
    data["lateStats"][2].update(value="51 قرية", note="صف ناحية أريحا تحت عمود القرى ص٢١٤.")
    data["lateStats"][3:3] = [
        dict(period="١٣١٥هـ / ١٨٩٧–١٨٩٨", scope="بلدة أريحا", value="650 خانة؛ 4,670 نسمة",
             record="R09", note="وصف القصبة ص٢٢٧. لا تاريخ للرصد."),
        dict(period="١٣١٥هـ / ١٨٩٧–١٨٩٨", scope="ناحية أريحا", value="90 قرية",
             record="R09", note="جدول القرى والنواحي ص٢٢٦. سبب تغير العدد غير محدد."),
    ]
    archive = next(item for item in data["archives"] if item["id"] == "sal1313")
    archive.update(page="الأصل ٢١٤–٢١٦", refs="S62 S41", originalReviewed=True,
                   description="صورة طبعة ١٣١٣هـ. إدارة الناحية، أسماء أصحاب الرتب ووصف القصبة.")
    data["archives"].append(dict(
        id="sal1315", year="1897–1898م", hijri="1315هـ", number="Halep Vilayeti Salnamesi 1315",
        page="الأصل ٢٢٥–٢٢٧", description="صورة طبعة ١٣١٥هـ. إدارة الناحية ووصف القصبة وعدد القرى.",
        level="verified", refs="S63", gap="G16", originalReviewed=True,
    ))

    claim = {item[0]: item for item in data["claims"]}
    claim["C55"][4:] = [
        "أحمد فهمي أفندي، الحاج محمد آغا، الحاج إسماعيل آغا، الحاج ديبو آغا وعبد الخالق آغا. صورة ص٢١٤.",
        "verified", "S62 S41",
    ]
    claim["C56"][3:] = [
        "محمد نوري أفندي مفتي زاده، منسوبًا إلى أريحا",
        ("يرد «محمد» و«اريحالى» في صورة ص٢١٥ من ١٣١٣هـ وصورة ص٢٢٦ من ١٣١٥هـ. "
         "كانت القراءة السابقة «محمود». لا يثبت القيد تولّيه الإفتاء أو صلة نسب بأسرة معاصرة."),
        "verified", "S62 S63 S41",
    ]
    claim["C57"][4:] = [
        "وصف القصبة في صورة ص٢١٦ من سالنامة ١٣١٣هـ. يعرض جدول ص٢١٧ قضاء إدلب كله.",
        "verified", "S62 S41",
    ]
    relation = next(item for item in data["relationships"] if item["id"] == "K06")
    relation.update(
        title="آل المفتي وذكر محمد نوري أفندي",
        description="يظهر محمد نوري أفندي بلقب مفتي زاده وبنسبة إلى أريحا في سالنامتَي ١٣١٣ و١٣١٥هـ.",
        refs="S20 S62 S63",
    )
