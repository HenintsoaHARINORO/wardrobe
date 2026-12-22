"""Pure wardrobe model helpers."""


def kind(item):
    t = item["type"].lower()
    for k in ("belt", "bag", "earring", "sunglass", "scarf"):
        if k in t:
            return k
    return "other"


def describe(it):
    keys = ("type", "color", "pattern", "fabric", "fit", "length", "rise",
            "sleeve_length", "heel_height")
    return {k: it[k] for k in keys if k in it}


def label(it):
    return it["type"] if it["color"].lower() in it["type"].lower() else f"{it['color']} {it['type']}"


def is_dress(core):
    return len(core) == 2 and core[0]["category"] == "dress"


def make_name(c):
    core = c["core"]
    if is_dress(core):
        d = core[0]
        return f"{d['color'].title()} {d['type']}"
    t, b, _ = core
    return f"{t['color'].title()} {t['type']} + {b['color']} {b['type']}"


def outfit_key(c):
    return tuple(i["id"] for i in c["core"])


def hero_garment(core):
    """The outfit's main garment: a dress for dress outfits, otherwise the top."""
    if is_dress(core):
        return core[0]
    for it in core:
        if it.get("category") == "top":
            return it
    return core[0]
