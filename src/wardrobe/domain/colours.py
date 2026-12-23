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


NEUTRAL_WORDS = {"white", "black", "grey", "gray", "charcoal", "beige", "navy",
                 "tan", "brown", "khaki", "cream", "light", "dark", "blue", "gold"}


def is_neutral(color):
    """True when a colour phrase is entirely neutral (single or combined)."""
    c = str(color or "").lower().strip()
    if c in NEUTRALS:
        return True
    parts = [p for p in re.split(r"\band\b|[^a-z]+", c) if p]
    return len(parts) > 1 and all(p in NEUTRAL_WORDS for p in parts)


def family(color):
    c = str(color).lower()
    return "brown" if c in ("brown", "tan", "cognac", "camel") else c


# Colour policy: a white/ivory avoidance also covers cream and off-white,
# because those read as the same white family for dress-code restrictions.
WHITE_FAMILY = frozenset({"white", "ivory", "cream", "offwhite"})


def _colour_terms(color):
    raw = str(color or "").lower().replace("-", " ").strip()
    if not raw:
        return set()
    terms = set(tokens(raw))
    terms.add(raw.replace(" ", ""))
    return terms


def _with_families(terms):
    expanded = set(terms)
    if terms & WHITE_FAMILY:
        expanded |= WHITE_FAMILY
    return expanded


def color_matches(item_color, avoid_color):
    """True if the item colour falls in the avoided colour family.

    White and ivory avoidances include cream/off-white; other colours match on
    exact token overlap ('beige and maroon' matches 'maroon').
    """
    item = _colour_terms(item_color)
    avoid = _colour_terms(avoid_color)
    if not item or not avoid:
        return False
    return bool(_with_families(item) & _with_families(avoid))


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
