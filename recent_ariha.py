"""Recent reports about public services in Ariha, with geographic scope stated."""


def add_recent_updates(data, release_date):
    records = [
        ("S52", "إعادة فتح مدارس بعد ترميمها في إدلب",
         "https://sana.sy/governorates/edlib/2411585/", "24 شباط 2026م", "T43",
         "إعلان إعادة فتح مدارس في منطقة أريحا",
         "تذكر سانا أربع مدارس تحت بند أريحا ضمن تقرير ترميم المدارس في المحافظة. لا يسمي التقرير المدارس الأربع أو يحدد مواقعها داخل المدينة.",
         "", "التعليم"),
        ("S53", "جولة تفتيش في مجمع أريحا القضائي",
         "https://sana.sy/governorates/edlib/2551490/", "12 آب 2026م", "T44",
         "متابعة العمل في مجمع أريحا القضائي",
         "وثّقت سانا جولة تفتيش في المجمع القضائي داخل مدينة أريحا. يصف الخبر متابعة استقبال المراجعين ومعالجة نقص التجهيزات.",
         "L01", "الإدارة"),
    ]
    for source_id, title, url, period, event_id, event_title, text, places, topic in records:
        data["sources"].append(dict(
            id=source_id, title=f"سانا، {title}", type="reference",
            kind="خبر رسمي معاصر للواقعة", detail=f"تاريخ النشر {period}.",
            access="نص الخبر لدى الناشر", available="الخبر متاح للقراءة.",
            accessCode="read", url=url, statusDate=release_date,
            checkScope="نص الخبر وعنوانه وتاريخ نشره", workKey=source_id, sharedAccess=None,
            relatedClaims=[], relatedGaps=[], relatedPlaces=places.split(),
            relatedEvents=[event_id],
        ))
        data["timeline"].append(dict(
            id=event_id, era="modern", period=period, title=event_title,
            description=text, level="verified", refs=source_id, claims="", gaps="",
            places=places, archive="", topic=topic, dateKind="تاريخ الخبر",
            gregorianRange=(2026, 2026),
        ))
    article = next(item for item in data["articles"] if item["id"] == "contemporary")
    article["text"].append((
        "ذكر خبر ترميم المدارس في شباط ٢٠٢٦ أربع مدارس تحت بند أريحا دون تسمية مواضعها. "
        "وفي آب من العام نفسه، وثق خبر منفصل جولة تفتيش في مجمع أريحا القضائي داخل المدينة. "
        "يختلف نطاق الخبرين بين منطقة الخدمات التعليمية ومرفق معروف داخل المدينة.",
        "S52 S53",
    ))
    article["refs"] += " S52 S53"
    article["related"].append(("timeline.html#T44", "خدمات المدينة في عام ٢٠٢٦"))
