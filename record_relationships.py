"""Relationships supported by a named record or explicitly left under review."""


def add_relationships(data):
    relations = []
    mentions = {item["id"]: item for item in data["latePeople"]}
    for number, item in enumerate(data["lateRelations"], start=1):
        parent = mentions[item["parent"]]
        child = mentions[item["child"]]
        relations.append(dict(
            id=f"K{number:02}", era="late", places=[], level="indirect",
            title=f"{parent['name']} و{child['name']}",
            kind="أبوّة في تفريغ حكم",
            description="ترد صلة الأب والابن في التفريغ المنشور للحكم ١٩١. تبقى قراءة الأصل غير مقابلة.",
            caveat="تخص الصلة الشخصين في القيد. لا تمتد إلى أسرة معاصرة أو إلى حاملَي الاسم في وثيقة أخرى.",
            refs="S38",
            links=[
                (f"late-ottoman.html#{parent['id']}", parent["name"]),
                (f"late-ottoman.html#{child['id']}", child["name"]),
                ("late-ottoman.html#R01", "الحكم ١٩١"),
                ("research.html#G17", "سؤال متابعة الأجيال"),
            ],
        ))
    relations.extend([
        dict(id="K05", era="early", places=["L01", "L17"], level="indirect",
             title="عبد الرحيم وعليم بن صباح في محلة أريحا",
             searchNames="عبد الرحيم عليم بن صباح",
             kind="صفة ومكان في إحالة إلى دفتر",
             description="تحيل طبعة دفتر ٣٩٧ إلى الصفحة ٨٨٨ من الدفتر ١٠٤٠ وفيها ذكر الشخصين بصفتهما رئيسَي المحلة.",
             caveat="الإحالة لا تذكر اسم والد عبد الرحيم. تبقى القرابة بين الشخصين قيد التحقيق.",
             refs="S01 S02",
             links=[("td1040.html", "دفتر ١٠٤٠"), ("map.html#L17", "محلة عليم"),
                    ("claims.html#C01", "بيان الاستناد"), ("research.html#G01", "سؤال القرابة")]),
        dict(id="K06", era="late", places=[], level="pending",
             title="آل المفتي وذكر محمود نوري أفندي",
             kind="صلة أسرية تحتاج إلى تحقيق",
             description="يروي الغزي تاريخ آل المفتي. يرد «مفتي زاده» بجانب اسم محمود نوري أفندي في تفريغ سالنامة ١٣١٣هـ.",
             caveat="تشابه اللقب وحده لا يثبت انتماء الشخص إلى هذه الأسرة. يلزم نص معاصر يحدد الهوية والنسب.",
             refs="S20 S41",
             links=[("family-mufti.html", "ملف آل المفتي"), ("late-ottoman.html#R07", "قيد السالنامة"),
                    ("research.html#G05", "سؤال الهوية والنسب")]),
    ])
    data["relationships"] = relations


def render_relationships(data, heading, section, card, refs, badge, link, escape):
    body = heading("العلاقات بين السجلات", "تتبّع ما يربط كل اسم أو أسرة أو مكان بالشاهد الذي يذكره.")
    cards = []
    for relation in data["relationships"]:
        links = " ".join(link(url, label, "ref") for url, label in relation["links"])
        evidence = refs(relation["refs"])
        cards.append(card(
            escape(relation["title"]),
            badge(relation["level"])+f'<p>{escape(relation["description"])}</p>'
            f'<p class="muted">{escape(relation["caveat"])}</p>{evidence}<div class="refs">{links}</div>',
            relation["id"], eyebrow=relation["kind"],
        ))
    return body+section("العلاقات الموثقة والأسئلة المفتوحة", "".join(cards))
