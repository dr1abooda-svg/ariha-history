"""Apply public editorial decisions after the legacy data has been assembled."""
import json
from datetime import date
from pathlib import Path


def apply_gap_reviews(data, path=Path("gap-reviews.json")):
    gaps = {entry["id"]: entry for entry in data["gaps"]}
    source_ids = {entry["id"] for entry in data["sources"]}
    history = json.loads(path.read_text(encoding="utf-8"))
    seen = set()
    for record in history:
        gap_id = record["id"]
        reviewed = date.fromisoformat(record["date"])
        key = (gap_id, reviewed)
        gap = gaps[gap_id]
        if key in seen or (gap.get("reviewLog") and reviewed < date.fromisoformat(gap["lastUpdate"])):
            raise ValueError(f"Duplicate or out-of-order review: {gap_id} {reviewed}")
        seen.add(key)
        evidence = record["sources"].split()
        if not evidence or not set(evidence) <= source_ids:
            raise ValueError(f"Invalid review source: {gap_id}")
        if any(not record[key].strip() for key in ("finding", "owner", "followUp")):
            raise ValueError(f"Incomplete review: {gap_id}")
        status = record.get("status", gap["status"])
        if status not in data["gapStatuses"]:
            raise ValueError(f"Unknown review status: {gap_id}")
        closure = record.get("closureEvidence")
        if status == "resolved" and not closure:
            raise ValueError(f"Closed question needs evidence: {gap_id}")
        gap.update(status=status, lastUpdate=reviewed.isoformat(), owner=record["owner"],
                   followUp=record["followUp"], closureEvidence=closure)
        gap.setdefault("reviewLog", []).append({
            "date": reviewed.isoformat(),
            "finding": record["finding"],
            "sources": record["sources"],
        })
        if "next" in record:
            gap["next"] = record["next"]
        gap["refs"] = " ".join(dict.fromkeys([*gap["refs"].split(), *evidence]))


def apply_name_reviews(data, path=Path("name-reviews.json")):
    names = {entry["key"]: entry for entry in data["candidates"]}
    source_ids = {entry["id"] for entry in data["sources"]}
    for record in json.loads(path.read_text(encoding="utf-8")):
        entry = names[record["id"]]
        reviewed = date.fromisoformat(record["date"])
        previous = entry.get("originalReview")
        if previous and reviewed <= date.fromisoformat(previous["date"]):
            raise ValueError(f"Out-of-order name review: {record['id']}")
        readings = record["readings"]
        if (record["source"] not in source_ids or len(readings) != 2
                or len({reading["reader"] for reading in readings}) != 2
                or any(not all(reading.get(key, "").strip() for key in ("reader", "text"))
                       for reading in readings)
                or not all(record.get(key, "").strip()
                           for key in ("page", "line", "name", "approval", "permission"))):
            raise ValueError(f"Incomplete review from the original: {record['id']}")
        entry.update(name=record["name"], nameState="مقابل بالأصل", page=record["page"],
                     pageState="موضع مطابق في الأصل", line=record["line"],
                     originalReviewed=True, originalReview={
                         "date": record["date"], "source": record["source"],
                         "approval": record["approval"], "permission": record["permission"],
                     })
