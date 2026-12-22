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
    "dress_code": "smart casual",
    "min_formality": 3,                 # average formality of core pieces (top+bottom or dress, plus shoes) must reach this
    "indoor_outdoor": "outdoor ceremony, indoor reception",
    "city": "Port Louis",               # used to fetch the weather, edit this
    "date": "2026-12-26",               # YYYY-MM-DD, forecast only works ~16 days ahead
    "start_hour": 17,                   # 24h clock
    "duration_hours": 5,
}
