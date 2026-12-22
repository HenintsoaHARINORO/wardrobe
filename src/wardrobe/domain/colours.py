"""Colour vocabulary and family helpers."""

NEUTRALS = {"white", "black", "grey", "charcoal", "beige", "navy", "tan", "brown",
            "khaki", "cream", "light blue", "dark blue", "denim", "gold"}


def family(color):
    c = color.lower()
    return "brown" if c in ("brown", "tan", "cognac", "camel") else c
