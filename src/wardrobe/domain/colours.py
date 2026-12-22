"""Colour vocabulary, families and compatibility tables."""

import re

NEUTRALS = {"white", "black", "grey", "charcoal", "beige", "navy", "tan", "brown",
            "khaki", "cream", "light blue", "dark blue", "denim", "gold"}

BELT_ALLOWED = {
    "beige": {"beige", "tan", "brown", "cognac", "camel", "cream"},
    "cream": {"cream", "beige", "tan", "brown", "cognac", "camel"},
    "tan": {"tan", "beige", "brown", "cognac", "camel"},
    "brown": {"brown", "tan", "beige", "cognac", "camel"},
    "white": {"white", "cream", "beige", "tan", "brown"},
    "black": {"black", "charcoal"},
    "grey": {"grey", "black", "charcoal"},
    "charcoal": {"charcoal", "black", "grey"},
    "navy": {"navy", "black", "brown", "tan", "beige"},
    "pink": {"brown", "tan", "beige", "black", "white"},
    "red": {"brown", "tan", "beige", "black"},
    "green": {"brown", "tan", "beige", "black"},
    "maroon": {"brown", "tan", "beige", "black"},
}


def tokens(color):
    """Split a colour phrase into lowercase tokens ('beige and maroon' -> ['beige', 'maroon'])."""
    if not color:
        return []
    return [t for t in re.split(r"[^a-z]+", str(color).lower()) if t]


def family(color):
    c = str(color).lower()
    return "brown" if c in ("brown", "tan", "cognac", "camel") else c


def color_matches(item_color, avoid_color):
    """True if the item colour contains the avoided colour ('off-white' matches 'white')."""
    item = str(item_color or "").lower()
    avoid = str(avoid_color or "").lower()
    if not item or not avoid:
        return False
    if avoid in item or item in avoid:
        return True
    return avoid in tokens(item)


def belt_matches(belt_color, shoe_color):
    """True if the belt colour is compatible with at least one shoe colour token."""
    belt_tokens = tokens(belt_color)
    if not belt_tokens:
        return False
    for shoe_token in tokens(shoe_color):
        allowed = BELT_ALLOWED.get(shoe_token)
        if allowed and any(t in allowed for t in belt_tokens):
            return True
        # Unknown shoe colours only match themselves exactly.
        if allowed is None and shoe_token in belt_tokens:
            return True
    return False
