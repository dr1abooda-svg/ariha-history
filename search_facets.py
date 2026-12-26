"""Search facets use the dated, located evidence already recorded in the archive."""


def search_metadata(data, records):
    events = data["timeline"]
    register_rows = {row["id"]: row for row in data["registerRows"]}
    register_samples = {sample["id"]: register_rows[sample["row"]] for sample in data["registerSamples"]}
    objects = {
        "places": {item["id"]: item for item in data["places"]},
        "timeline": {item["id"]: item for item in events},
        "archives": {item["id"]: item for item in data["archives"]},
        "claims": {item[0]: item for item in data["claims"]},
        "relationships": {item["id"]: item for item in data["relationships"]},
        "memory": {item["id"]: item for item in data.get("memory", [])},
        "latepeople": {item["id"]: item for item in data["latePeople"]},
        "laterecords": {item["id"]: item for item in data["lateRecords"]},
    }
    article_eras = {
        "ancient": ["ancient"], "medieval": ["medieval"], "ottoman": ["early", "late"],
        "modern": ["modern"], "contemporary": ["modern"],
    }
    for hit in records:
        category, ident = hit["kind"], hit["id"]
        eras, places, level = [], [], ""
        associated = []
        item = objects.get(category, {}).get(ident)
        if category == "relationships":
            eras, places, level = [item["era"]], item["places"], item["level"]
        elif category == "memory":
            eras, places, level = ["modern"], [item["place"]], item["level"]
        elif category == "articles":
            eras = article_eras[ident]
            places = ["L01"]
        elif category == "timeline":
            associated = [item]
            level = item["level"]
        elif category == "places":
            associated = [event for event in events if ident in event["places"].split()]
            places = [ident]
            level = item["state"]
        elif category == "archives":
            associated = [event for event in events if event["archive"] == ident]
            level = item["level"]
        elif category == "claims":
            associated = [event for event in events if ident in event["claims"].split()]
            level = item[5]
        elif category in ("sources", "gaps"):
            field = "refs" if category == "sources" else "gaps"
            associated = [event for event in events if ident in event[field].split()]
        elif category in ("latepeople", "laterecords"):
            eras = ["late"]
            level = {"original": "verified", "published": "verified", "text": "indirect",
                     "secondary": "indirect", "catalog": "missing"}.get(item["state"], "")
        elif ident in register_samples:
            place = register_samples[ident]["place"]
            # The town-level filter includes both historical quarters.
            places = ["L01", place] if place in ("L17", "L18") else [place]
            eras, level = ["early"], "pending"
        elif category == "names":
            eras, places = ["early"], ["L01"]
            level = "verified" if hit.get("reviewed") else "pending"
        elif category == "settlements":
            eras = hit.get("eras", ["early"])
        if associated:
            eras = list(dict.fromkeys(event["era"] for event in associated))
            if category != "places":
                places = list(dict.fromkeys(
                    loc for event in associated for loc in event["places"].split()
                ))
        hit.update(eras=eras, places=places, level=level)
