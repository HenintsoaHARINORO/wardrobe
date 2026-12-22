"""User-editable profile and event configuration."""

# ---------- YOUR PROFILE (edit this) ----------
PROFILE = {
    "gender": "woman",
    "height_cm": 150,
    "body_shape": "rectangle (H)",
    "skin_tone": "brown",
    "measurements_note": "50 cm: <say what this measures, e.g. waist 50 cm>",
    "likes": [],
    "dislikes": [],
}

# ---------- EVENT (edit this) ----------
EVENT = {
    "type": "wedding (guest)",
    "occasion": "wedding",
    "dress_code": "semi-formal",        # casual wedding | semi-formal | formal | black tie
    # Optional override; if omitted the dress code sets it (2/3/4/5).
    # "min_formality": 3,
    "indoor_outdoor": "outdoor ceremony, indoor reception",
    "city": "Port Louis",               # used to fetch the weather, edit this
    "date": "2026-12-26",               # YYYY-MM-DD, forecast only works ~16 days ahead
    "start_hour": 17,                   # 24h clock
    "duration_hours": 5,
    # Configurable wedding colour restrictions: mode "soft" penalty, "hard" reject, [] disables.
    "avoid_colors": ["white", "ivory"],
    "avoid_colors_mode": "soft",
    "avoid_colors_categories": ["top", "bottom", "dress"],
    "prefer_categories": ["dress", "skirt"],
}
