"""Gregorian ranges supported by the displayed sources. No implicit conversions."""

PERIODS = {
    "T01": (1, 700),
    "T06": (1518, 1518),
    "T07": (1526, 1526),
    "T08": (1536, 1536),
    "T09": (1536, 1536),
    "T10": (1536, 1536),
    "T11": (1550, 1550),
    "T12": (1550, 1550),
    "T13": (1552, 1552),
    "T14": (1570, 1570),
    "T15": (1584, 1584),
    "T17": (1616, 1655),
    "T18": (1678, 1701),
    "T19": (1801, 1900),
    "T20": (1872, 1872),
    "T23": (1998, 1998),
    "T24": (2004, 2004),
    "T25": (2011, 2011),
    "T26": (1754, 1754),
    "T27": (1869, 1869),
    "T28": (1866, 1908),
    "T29": (1909, 1909),
    "T30": (1913, 1913),
    "T31": (2010, 2010),
    "T32": (1724, 1724),
    "T33": (1849, 1849),
    "T34": (1867, 1867),
    "T35": (1877, 1877),
    "T36": (1895, 1896),
    "T37": (1908, 1909),
    "T38": (1933, 1933),
    "T39": (2019, 2019),
    "T40": (2021, 2021),
}


def add_ranges(data):
    timeline_ids = {event["id"] for event in data["timeline"]}
    if not PERIODS.keys() <= timeline_ids:
        raise ValueError("A Gregorian date range refers to a missing timeline record")
    for event in data["timeline"]:
        event["gregorianRange"] = PERIODS.get(event["id"])
