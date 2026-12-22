# Recommendation scenario report

Generated from the local wardrobe (69 items: 7 accessory, 20 bottom, 2 dress, 8 outerwear, 4 shoes, 28 top).
Rules mode only — deterministic, no LLM server required. Weather is set manually per scenario.

Each scenario uses the user's profile (height 150 cm, rectangle shape) and the event settings above.
Scores are rule scores; validation runs `check_outfit()` after recommendations.
Item numbers are shown in brackets with every outfit; thumbnail images point to local `data/final/` (local data, ignored by git).

## Summary

| # | Scenario | Weather | Pool | Top picks | Dress/Skirt pick? | Validation |
|---:|---|---|---:|---|---|---|
| 1 | Wedding · semi-formal · hot & rainy (current default) | feels 34°C, rain 74%, range 27–30°C | 8 | <strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (2.07)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [13,24,31,69,57] (1.73)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [16,24,31,69,57] (1.73)<br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 2 | Wedding · semi-formal · hot & dry | feels 35°C, rain 0%, range 29–36°C | 8 | <strong>Pink slip dress</strong> [43,29,69,57] (2.50)<br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + beige skirt</strong> [20,44,29,69,57] (2.37)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red wrap top + navy dress trousers</strong> [39,24,29,69,57] (2.37)<br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | OK |
| 3 | Wedding · semi-formal · mild & dry | feels 24°C, rain 0%, range 21–26°C | 8 | <strong>Cream blouse + navy dress trousers</strong> [13,24,29,69,57] (1.87)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (1.87)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [16,24,29,69,57] (1.87)<br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 4 | Wedding · semi-formal · cool & rainy | feels 16°C, rain 70%, range 14–18°C | 8 | <strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (1.87)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [13,24,31,69,57] (1.53)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [16,24,31,69,57] (1.53)<br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 5 | Wedding · semi-formal · cold & dry | feels 8°C, rain 10%, range 6–10°C | 8 | <strong>Cream blouse + navy dress trousers</strong> [13,24,29,69,57] (1.87)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (1.87)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [16,24,29,69,57] (1.87)<br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 6 | Wedding · casual · afternoon | feels 32°C, rain 20%, range 28–33°C | 8 | <strong>Red wrap top + beige skirt</strong> [39,44,30,69] (3.17)<br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"><br><br><strong>Pink slip dress</strong> [43,30,69] (3.00)<br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"><br><br><strong>Cream tunic t-shirt + navy dress trousers</strong> [10,24,30,69] (2.87)<br><img src="../data/final/item_010.jpg" width="56" alt="item 10"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> | yes | OK |
| 7 | Wedding · formal · evening | feels 26°C, rain 10%, range 23–27°C | 2 | <strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,29,69,57] (1.20)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + black trousers</strong> [20,5,29,69,57] (0.90)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 8 | Wedding · black tie · evening | feels 25°C, rain 0%, range 22–27°C | 0 | — | — | — |
| 9 | Wedding · semi-formal · white/ivory hard restriction | feels 30°C, rain 0%, range 26–32°C | 8 | <strong>Pink slip dress</strong> [43,29,69,57] (2.50)<br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + beige skirt</strong> [20,44,29,69,57] (2.37)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red wrap top + navy dress trousers</strong> [39,24,29,69,57] (2.37)<br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | OK |
| 10 | Wedding · semi-formal · no colour restrictions or preferences | feels 34°C, rain 74%, range 27–30°C | 8 | <strong>Light Blue button-up shirt + white trousers</strong> [20,4,31,69,57] (1.93)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + black trousers</strong> [48,5,31,69,57] (1.73)<br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (1.77)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 11 | Office · smart casual · morning | feels 22°C, rain 20%, range 19–24°C | 8 | <strong>Cream blouse + black trousers</strong> [13,5,29,69,57] (1.57)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + navy dress trousers</strong> [15,24,29,69,57] (1.57)<br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + black trousers</strong> [16,5,29,69,57] (1.57)<br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 12 | Dinner date · smart casual · evening | feels 26°C, rain 10%, range 23–28°C | 8 | <strong>Cream blouse + navy dress trousers</strong> [13,24,29,69,57] (1.87)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (1.87)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + navy dress trousers</strong> [15,24,29,69,57] (1.87)<br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 13 | Brunch · casual · midday | feels 30°C, rain 10%, range 27–32°C | 8 | <strong>Red wrap top + white trousers</strong> [39,4,30,69] (3.07)<br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"><br><br><strong>White blouse + beige skirt</strong> [48,44,30,69] (2.87)<br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"><br><br><strong>Cream blouse + white trousers</strong> [13,4,30,69] (2.77)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> | yes | OK |
| 14 | Wedding · semi-formal · weather unknown | unknown | 8 | <strong>Cream blouse + navy dress trousers</strong> [13,24,29,69,57] (1.87)<br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,69,57] (1.87)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + navy dress trousers</strong> [16,24,29,69,57] (1.87)<br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | OK |
| 15 | Wedding · semi-formal · late evening dry | feels 33°C, rain 0%, range 29–34°C | 8 | <strong>Pink slip dress</strong> [43,29,69,57] (2.50)<br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + beige skirt</strong> [20,44,29,69,57] (2.37)<br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red wrap top + navy dress trousers</strong> [39,24,29,69,57] (2.37)<br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | OK |
| 16 | Wedding · formal · hot & rainy | feels 34°C, rain 70%, range 28–34°C | 0 | — | — | — |

## Key findings

- **16 scenarios tested:** 14 returned outfits, 2 returned no outfit, 41 outfits total, 0 post-recommendation validation issue(s).
- **No-outfit scenarios:** Wedding · black tie · evening — All shoes fail the dress-code or rain rules. You own dresses but no shoes suitable for this weather and dress code.; Wedding · formal · hot & rainy — All shoes fail the dress-code or rain rules. You own dresses but no shoes suitable for this weather and dress code.
- **Dress/skirt appears in top picks:** Wedding · semi-formal · hot & dry; Wedding · casual · afternoon; Wedding · semi-formal · white/ivory hard restriction; Brunch · casual · midday; Wedding · semi-formal · late evening dry
- **Weather effect:** hot rain filters every non-water-resistant shoe, leaving only the beige/maroon Mary Janes and pushing dresses below the top pool in the default wedding; hot dry conditions allow the pink slip dress to rank #1.
- **Occasion effect:** casual weddings surface skirts and dresses, formal weddings only have two valid combinations, and black tie returns an explicit shoe gap.
- **Time effect:** late-evening and default-time scenarios produced identical picks because the wardrobe has no sunglasses (the only accessory with a time rule).


## 1. Wedding · semi-formal · hot & rainy (current default)

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 74%, range 27–30°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 1.1 Light Blue button-up shirt + navy dress trousers — rules 2.07

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 24, 31]`

### 1.2 Cream blouse + navy dress trousers — rules 1.73

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[13, 24, 31]`

### 1.3 Cream blouse + navy dress trousers — rules 1.73

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[16, 24, 31]`

## 2. Wedding · semi-formal · hot & dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 35°C, rain 0%, range 29–36°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 2.1 Pink slip dress — rules 2.50

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Silk slip dress stays breathable at 35C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[43, 29]`

### 2.2 Light Blue button-up shirt + beige skirt — rules 2.37

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — beige skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and bottom stay breathable at 35C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 44, 29]`

### 2.3 Red wrap top + navy dress trousers — rules 2.37

- `[39]` **top** — red wrap top <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 35C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[39, 24, 29]`

## 3. Wedding · semi-formal · mild & dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 24°C, rain 0%, range 21–26°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 3.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 3.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 3.3 Cream blouse + navy dress trousers — rules 1.87

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 24, 29]`

## 4. Wedding · semi-formal · cool & rainy

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 16°C, rain 70%, range 14–18°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 4.1 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 16C feels-like. 70% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 24, 31]`

### 4.2 Cream blouse + navy dress trousers — rules 1.53

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 16C feels-like. 70% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[13, 24, 31]`

### 4.3 Cream blouse + navy dress trousers — rules 1.53

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 16C feels-like. 70% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[16, 24, 31]`

## 5. Wedding · semi-formal · cold & dry

- **Event:** wedding (guest) · winter · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 8°C, rain 10%, range 6–10°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 5.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest) · winter. Cotton top and polyester bottom stay breathable at 8C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 5.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest) · winter. Cotton top and polyester bottom stay breathable at 8C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 5.3 Cream blouse + navy dress trousers — rules 1.87

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest) · winter. Cotton top and polyester bottom stay breathable at 8C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 24, 29]`

## 6. Wedding · casual · afternoon

- **Event:** wedding (guest) · casual · occasion `wedding` · dress code `casual wedding` · start 15:00 · 4h · outdoor ceremony, indoor reception
- **Weather:** feels 32°C, rain 20%, range 28–33°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 6.1 Red wrap top + beige skirt — rules 3.17

- `[39]` **top** — red wrap top <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[44]` **bottom** — beige skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Why:** Casual wedding for a wedding (guest) · casual. Viscose top and cotton bottom stay breathable at 32C feels-like. High-rise bottom lengthens the legs (height 150 cm).
- **Item IDs:** `[39, 44, 30]`

### 6.2 Pink slip dress — rules 3.00

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Why:** Casual wedding for a wedding (guest) · casual. Silk slip dress stays breathable at 32C feels-like. Midi-length dress keeps the leg line long (height 150 cm).
- **Item IDs:** `[43, 30]`

### 6.3 Cream tunic t-shirt + navy dress trousers — rules 2.87

- `[10]` **top** — cream tunic t-shirt <img src="../data/final/item_010.jpg" width="80" alt="item 10">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Why:** Casual wedding for a wedding (guest) · casual. Cotton top and polyester bottom stay breathable at 32C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken.
- **Item IDs:** `[10, 24, 30]`

## 7. Wedding · formal · evening

- **Event:** wedding (guest) · formal · occasion `wedding` · dress code `formal` · start 18:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 26°C, rain 10%, range 23–27°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 2
- **Validation:** all chosen outfits passed

### 7.1 Light Blue button-up shirt + navy dress trousers — rules 1.20

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Formal for a wedding (guest) · formal. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 29]`

### 7.2 Light Blue button-up shirt + black trousers — rules 0.90

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Formal for a wedding (guest) · formal. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 5, 29]`

## 8. Wedding · black tie · evening

- **Event:** wedding (guest) · black tie · occasion `wedding` · dress code `black tie` · start 19:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 25°C, rain 0%, range 22–27°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 0
- **Result:** no outfit returned

> All shoes fail the dress-code or rain rules. You own dresses but no shoes suitable for this weather and dress code.

## 9. Wedding · semi-formal · white/ivory hard restriction

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 30°C, rain 0%, range 26–32°C
- **Colour restrictions:** avoid `white, ivory` (hard); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 9.1 Pink slip dress — rules 2.50

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Silk slip dress stays breathable at 30C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[43, 29]`

### 9.2 Light Blue button-up shirt + beige skirt — rules 2.37

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — beige skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and bottom stay breathable at 30C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 44, 29]`

### 9.3 Red wrap top + navy dress trousers — rules 2.37

- `[39]` **top** — red wrap top <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 30C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[39, 24, 29]`

## 10. Wedding · semi-formal · no colour restrictions or preferences

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 74%, range 27–30°C
- **Colour restrictions:** avoid `none` (soft); prefer `none`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 10.1 Light Blue button-up shirt + white trousers — rules 1.93

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and linen bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 4, 31]`

### 10.2 White blouse + black trousers — rules 1.73

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 34C feels-like. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[48, 5, 31]`

### 10.3 Light Blue button-up shirt + navy dress trousers — rules 1.77

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 24, 31]`

## 11. Office · smart casual · morning

- **Event:** office day · occasion `work` · dress code `smart casual` · start 09:00 · 8h · indoor office
- **Weather:** feels 22°C, rain 20%, range 19–24°C
- **Colour restrictions:** avoid `none` (soft); prefer `none`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 11.1 Cream blouse + black trousers — rules 1.57

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Smart casual for a office day. Cotton top and polyester bottom stay breathable at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 5, 29]`

### 11.2 White blouse + navy dress trousers — rules 1.57

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Smart casual for a office day. Cotton top and polyester bottom stay breathable at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[15, 24, 29]`

### 11.3 Cream blouse + black trousers — rules 1.57

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Smart casual for a office day. Cotton top and polyester bottom stay breathable at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 5, 29]`

## 12. Dinner date · smart casual · evening

- **Event:** dinner date · occasion `date` · dress code `smart casual` · start 20:00 · 3h · indoor restaurant
- **Weather:** feels 26°C, rain 10%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 12.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Smart casual for a dinner date. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 12.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Smart casual for a dinner date. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 12.3 White blouse + navy dress trousers — rules 1.87

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Smart casual for a dinner date. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[15, 24, 29]`

## 13. Brunch · casual · midday

- **Event:** brunch · occasion `casual` · dress code `casual` · start 12:00 · 2h · outdoor cafe
- **Weather:** feels 30°C, rain 10%, range 27–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 13.1 Red wrap top + white trousers — rules 3.07

- `[39]` **top** — red wrap top <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Why:** Casual for a brunch. Viscose top and linen bottom stay breathable at 30C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken.
- **Item IDs:** `[39, 4, 30]`

### 13.2 White blouse + beige skirt — rules 2.87

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[44]` **bottom** — beige skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Why:** Casual for a brunch. Viscose top and cotton bottom stay breathable at 30C feels-like. High-rise bottom lengthens the legs (height 150 cm).
- **Item IDs:** `[48, 44, 30]`

### 13.3 Cream blouse + white trousers — rules 2.77

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Why:** Casual for a brunch. Cotton top and linen bottom stay breathable at 30C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken.
- **Item IDs:** `[13, 4, 30]`

## 14. Wedding · semi-formal · weather unknown

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** unknown
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 14.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 14.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 14.3 Cream blouse + navy dress trousers — rules 1.87

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 24, 29]`

## 15. Wedding · semi-formal · late evening dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 21:00 · 3h · outdoor ceremony, indoor reception
- **Weather:** feels 33°C, rain 0%, range 29–34°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 15.1 Pink slip dress — rules 2.50

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Silk slip dress stays breathable at 33C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[43, 29]`

### 15.2 Light Blue button-up shirt + beige skirt — rules 2.37

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — beige skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Cotton top and bottom stay breathable at 33C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 44, 29]`

### 15.3 Red wrap top + navy dress trousers — rules 2.37

- `[39]` **top** — red wrap top <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 33C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[39, 24, 29]`

## 16. Wedding · formal · hot & rainy

- **Event:** wedding (guest) · formal · occasion `wedding` · dress code `formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 70%, range 28–34°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 0
- **Result:** no outfit returned

> All shoes fail the dress-code or rain rules. You own dresses but no shoes suitable for this weather and dress code.

## Item numbering

The numbers used in this report match `data/final/item_XXX.jpg` and the `id` field in `data/wardrobe.json`. ID `14` was the removed duplicate blouse, so numbering jumps from 13 to 15.

| ID | Image | Category | Item | Fabric | Formality | Details |
|---:|---|---|---|---|---:|---|
| 1 | `item_001.jpg` | bottom | beige trousers | cotton | 3 | length: ankle, rise: mid |
| 2 | `item_002.jpg` | bottom | brown trousers | cotton | 3 | length: ankle, rise: mid |
| 3 | `item_003.jpg` | bottom | brown trousers | cotton | 3 | length: ankle, rise: mid |
| 4 | `item_004.jpg` | bottom | white trousers | linen | 3 | length: ankle, rise: high |
| 5 | `item_005.jpg` | bottom | black trousers | polyester | 4 | length: ankle, rise: high |
| 6 | `item_006.jpg` | bottom | beige trousers | linen | 3 | length: ankle, rise: mid |
| 7 | `item_007.jpg` | bottom | brown trousers | linen | 3 | length: ankle, rise: mid |
| 8 | `item_008.jpg` | bottom | black joggers | cotton | 2 | length: ankle, rise: high |
| 9 | `item_009.jpg` | top | white t-shirt | cotton | 1 | length: hip, sleeve length: short, neckline: crew |
| 10 | `item_010.jpg` | top | cream tunic t-shirt | cotton | 2 | length: tunic, sleeve length: short, neckline: crew |
| 11 | `item_011.jpg` | bottom | red skirt | polyester | 3 | length: short, rise: high |
| 12 | `item_012.jpg` | bottom | red shorts | cotton | 2 | length: short, rise: high |
| 13 | `item_013.jpg` | top | cream blouse | cotton | 3 | length: hip, sleeve length: long, neckline: other |
| 15 | `item_015.jpg` | top | white blouse | cotton | 3 | length: hip, sleeve length: long, neckline: crew |
| 16 | `item_016.jpg` | top | cream blouse | cotton | 3 | length: hip, sleeve length: long, neckline: crew |
| 17 | `item_017.jpg` | top | red button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 18 | `item_018.jpg` | top | cream button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 19 | `item_019.jpg` | top | brown button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 20 | `item_020.jpg` | top | light blue button-up shirt | cotton | 4 | length: hip, sleeve length: long, neckline: collar |
| 21 | `item_021.jpg` | top | navy button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 22 | `item_022.jpg` | top | beige button-up shirt | linen | 3 | length: hip, sleeve length: long, neckline: collar |
| 23 | `item_023.jpg` | top | green button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 24 | `item_024.jpg` | bottom | navy dress trousers | polyester | 4 | length: ankle, rise: high |
| 25 | `item_025.jpg` | top | cream long-sleeve top | cotton | 2 | length: hip, sleeve length: long, neckline: scoop |
| 26 | `item_026.jpg` | top | beige button-up shirt | linen | 3 | length: hip, sleeve length: long, neckline: collar |
| 27 | `item_027.jpg` | top | white t-shirt | cotton | 1 | length: hip, sleeve length: short, neckline: crew |
| 28 | `item_028.jpg` | shoes | pink flat sandals | synthetic | 2 | heel height: flat, not water-resistant |
| 29 | `item_029.jpg` | shoes | black slingback flats | leather | 4 | heel height: low, not water-resistant |
| 30 | `item_030.jpg` | shoes | white sneakers | canvas | 2 | heel height: flat, not water-resistant |
| 31 | `item_031.jpg` | shoes | beige and maroon mary jane flats | leather | 3 | heel height: flat, water-resistant |
| 32 | `item_032.jpg` | bottom | pink wide-leg jeans | denim | 2 | length: full, rise: high |
| 33 | `item_033.jpg` | accessory | pink baseball cap | cotton | 1 | — |
| 34 | `item_034.jpg` | top | cream long-sleeve top | cotton | 2 | length: hip, sleeve length: long, neckline: crew |
| 35 | `item_035.jpg` | bottom | light blue jeans | denim | 2 | length: ankle, rise: high |
| 36 | `item_036.jpg` | bottom | beige trousers | linen | 3 | length: ankle, rise: mid |
| 37 | `item_037.jpg` | bottom | pink pajama pants | cotton | 1 | length: ankle, rise: mid |
| 38 | `item_038.jpg` | bottom | grey jeans | denim | 2 | length: ankle, rise: high |
| 39 | `item_039.jpg` | top | red wrap top | viscose | 3 | length: hip, sleeve length: short, neckline: v-neck |
| 40 | `item_040.jpg` | top | pink button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 41 | `item_041.jpg` | bottom | green cropped trousers | viscose | 2 | length: ankle, rise: high |
| 42 | `item_042.jpg` | top | cream t-shirt | cotton | 1 | length: hip, sleeve length: short, neckline: crew |
| 43 | `item_043.jpg` | dress | pink slip dress | silk | 3 | length: midi, sleeve length: sleeveless, neckline: v-neck |
| 44 | `item_044.jpg` | bottom | beige skirt | cotton | 3 | length: short, rise: high |
| 45 | `item_045.jpg` | bottom | pink skirt | polyester | 3 | length: midi, rise: high |
| 46 | `item_046.jpg` | top | green button-up shirt | viscose | 3 | length: hip, sleeve length: long, neckline: collar |
| 47 | `item_047.jpg` | dress | red wrap dress | viscose | 3 | length: knee, sleeve length: sleeveless, neckline: v-neck |
| 48 | `item_048.jpg` | top | white blouse | viscose | 3 | length: hip, sleeve length: short, neckline: v-neck |
| 49 | `item_049.jpg` | top | cream knit top | cotton | 2 | length: hip, sleeve length: long, neckline: crew |
| 50 | `item_050.jpg` | outerwear | grey blazer | polyester | 4 | length: hip |
| 51 | `item_051.jpg` | outerwear | grey blazer | polyester | 4 | length: hip |
| 52 | `item_052.jpg` | outerwear | brown blazer | polyester | 4 | length: hip |
| 53 | `item_053.jpg` | outerwear | pink blazer | polyester | 4 | length: hip |
| 54 | `item_054.jpg` | outerwear | charcoal blazer | polyester | 4 | length: hip |
| 55 | `item_055.jpg` | outerwear | beige blazer | polyester | 4 | length: hip |
| 56 | `item_056.jpg` | outerwear | cream blazer | polyester | 4 | length: hip |
| 57 | `item_057.jpg` | accessory | black belt | leather | 3 | — |
| 58 | `item_058.jpg` | outerwear | grey cardigan | cotton | 3 | length: hip |
| 59 | `item_059.jpg` | top | white camisole | cotton | 2 | length: hip, sleeve length: sleeveless, neckline: scoop |
| 60 | `item_060.jpg` | top | cream camisole | silk | 2 | length: hip, sleeve length: sleeveless, neckline: v-neck |
| 61 | `item_061.jpg` | top | pink tank top | cotton | 1 | length: hip, sleeve length: sleeveless, neckline: scoop |
| 62 | `item_062.jpg` | top | light blue halter top | viscose | 2 | length: hip, sleeve length: sleeveless, neckline: halter |
| 63 | `item_063.jpg` | bottom | denim skirt | denim | 2 | length: short, rise: high |
| 64 | `item_064.jpg` | top | black camisole | viscose | 2 | length: hip, sleeve length: sleeveless, neckline: scoop |
| 65 | `item_065.jpg` | top | white camisole | cotton | 2 | length: hip, sleeve length: sleeveless, neckline: scoop |
| 66 | `item_066.jpg` | accessory | pink necklace | synthetic | 2 | — |
| 67 | `item_067.jpg` | accessory | gold necklace | metal | 3 | — |
| 68 | `item_068.jpg` | accessory | gold bracelet | metal | 3 | — |
| 69 | `item_069.jpg` | accessory | gold hoop earrings | metal | 3 | — |
| 70 | `item_070.jpg` | accessory | gold necklace | metal | 3 | — |
