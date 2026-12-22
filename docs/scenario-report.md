# Recommendation scenario report

Generated from the local wardrobe (69 items: 7 accessory, 20 bottom, 2 dress, 8 outerwear, 4 shoes, 28 top).
Rules mode only — deterministic, no LLM server required. Weather is set manually per scenario.

Each scenario uses the user's profile (height 150 cm, rectangle shape) and the event settings above.
Scores are rule scores; validation runs `check_outfit()` after recommendations.

## Summary

| # | Scenario | Weather | Pool | Top picks | Dress/Skirt pick? | Validation |
|---:|---|---|---:|---|---|---|
| 1 | Wedding · semi-formal · hot & rainy (current default) | feels 34°C, rain 74%, range 27–30°C | 8 | Light Blue button-up shirt + navy dress trousers (2.07); Cream blouse + navy dress trousers (1.73); Cream blouse + navy dress trousers (1.73) | no | OK |
| 2 | Wedding · semi-formal · hot & dry | feels 35°C, rain 0%, range 29–36°C | 8 | Pink slip dress (2.50); Light Blue button-up shirt + beige skirt (2.37); Red wrap top + navy dress trousers (2.37) | yes | OK |
| 3 | Wedding · semi-formal · mild & dry | feels 24°C, rain 0%, range 21–26°C | 8 | Cream blouse + navy dress trousers (1.87); Light Blue button-up shirt + navy dress trousers (1.87); Cream blouse + navy dress trousers (1.87) | no | OK |
| 4 | Wedding · semi-formal · cool & rainy | feels 16°C, rain 70%, range 14–18°C | 8 | Light Blue button-up shirt + navy dress trousers (1.87); Cream blouse + navy dress trousers (1.53); Cream blouse + navy dress trousers (1.53) | no | OK |
| 5 | Wedding · semi-formal · cold & dry | feels 8°C, rain 10%, range 6–10°C | 8 | Cream blouse + navy dress trousers (1.87); Light Blue button-up shirt + navy dress trousers (1.87); Cream blouse + navy dress trousers (1.87) | no | OK |
| 6 | Wedding · casual · afternoon | feels 32°C, rain 20%, range 28–33°C | 8 | Red wrap top + beige skirt (3.17); Pink slip dress (3.00); Cream tunic t-shirt + navy dress trousers (2.87) | yes | OK |
| 7 | Wedding · formal · evening | feels 26°C, rain 10%, range 23–27°C | 2 | Light Blue button-up shirt + navy dress trousers (1.20); Light Blue button-up shirt + black trousers (0.90) | no | OK |
| 8 | Wedding · black tie · evening | feels 25°C, rain 0%, range 22–27°C | 0 | — | — | — |
| 9 | Wedding · semi-formal · white/ivory hard restriction | feels 30°C, rain 0%, range 26–32°C | 8 | Pink slip dress (2.50); Light Blue button-up shirt + beige skirt (2.37); Red wrap top + navy dress trousers (2.37) | yes | OK |
| 10 | Wedding · semi-formal · no colour restrictions or preferences | feels 34°C, rain 74%, range 27–30°C | 8 | Light Blue button-up shirt + white trousers (1.93); White blouse + black trousers (1.73); Light Blue button-up shirt + navy dress trousers (1.77) | no | OK |
| 11 | Office · smart casual · morning | feels 22°C, rain 20%, range 19–24°C | 8 | Cream blouse + black trousers (1.57); White blouse + navy dress trousers (1.57); Cream blouse + black trousers (1.57) | no | OK |
| 12 | Dinner date · smart casual · evening | feels 26°C, rain 10%, range 23–28°C | 8 | Cream blouse + navy dress trousers (1.87); Light Blue button-up shirt + navy dress trousers (1.87); White blouse + navy dress trousers (1.87) | no | OK |
| 13 | Brunch · casual · midday | feels 30°C, rain 10%, range 27–32°C | 8 | Red wrap top + white trousers (3.07); White blouse + beige skirt (2.87); Cream blouse + white trousers (2.77) | yes | OK |
| 14 | Wedding · semi-formal · weather unknown | unknown | 8 | Cream blouse + navy dress trousers (1.87); Light Blue button-up shirt + navy dress trousers (1.87); Cream blouse + navy dress trousers (1.87) | no | OK |
| 15 | Wedding · semi-formal · late evening dry | feels 33°C, rain 0%, range 29–34°C | 8 | Pink slip dress (2.50); Light Blue button-up shirt + beige skirt (2.37); Red wrap top + navy dress trousers (2.37) | yes | OK |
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

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 24, 31]`

### 1.2 Cream blouse + navy dress trousers — rules 1.73

- `[13]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[13, 24, 31]`

### 1.3 Cream blouse + navy dress trousers — rules 1.73

- `[16]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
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

- `[43]` **dress** — pink slip dress
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Silk slip dress stays breathable at 35C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[43, 29]`

### 2.2 Light Blue button-up shirt + beige skirt — rules 2.37

- `[20]` **top** — light blue button-up shirt
- `[44]` **bottom** — beige skirt
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and bottom stay breathable at 35C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 44, 29]`

### 2.3 Red wrap top + navy dress trousers — rules 2.37

- `[39]` **top** — red wrap top
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 35C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[39, 24, 29]`

## 3. Wedding · semi-formal · mild & dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 24°C, rain 0%, range 21–26°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 3.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 3.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 3.3 Cream blouse + navy dress trousers — rules 1.87

- `[16]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 24, 29]`

## 4. Wedding · semi-formal · cool & rainy

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 16°C, rain 70%, range 14–18°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 4.1 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 16C feels-like. 70% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 24, 31]`

### 4.2 Cream blouse + navy dress trousers — rules 1.53

- `[13]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and polyester bottom stay breathable at 16C feels-like. 70% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[13, 24, 31]`

### 4.3 Cream blouse + navy dress trousers — rules 1.53

- `[16]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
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

- `[13]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest) · winter. Cotton top and polyester bottom stay breathable at 8C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 5.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest) · winter. Cotton top and polyester bottom stay breathable at 8C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 5.3 Cream blouse + navy dress trousers — rules 1.87

- `[16]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest) · winter. Cotton top and polyester bottom stay breathable at 8C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 24, 29]`

## 6. Wedding · casual · afternoon

- **Event:** wedding (guest) · casual · occasion `wedding` · dress code `casual wedding` · start 15:00 · 4h · outdoor ceremony, indoor reception
- **Weather:** feels 32°C, rain 20%, range 28–33°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 6.1 Red wrap top + beige skirt — rules 3.17

- `[39]` **top** — red wrap top
- `[44]` **bottom** — beige skirt
- `[30]` **shoes** — white sneakers
- `[69]` **accessory** — gold hoop earrings
- **Why:** Casual wedding for a wedding (guest) · casual. Viscose top and cotton bottom stay breathable at 32C feels-like. High-rise bottom lengthens the legs (height 150 cm).
- **Item IDs:** `[39, 44, 30]`

### 6.2 Pink slip dress — rules 3.00

- `[43]` **dress** — pink slip dress
- `[30]` **shoes** — white sneakers
- `[69]` **accessory** — gold hoop earrings
- **Why:** Casual wedding for a wedding (guest) · casual. Silk slip dress stays breathable at 32C feels-like. Midi-length dress keeps the leg line long (height 150 cm).
- **Item IDs:** `[43, 30]`

### 6.3 Cream tunic t-shirt + navy dress trousers — rules 2.87

- `[10]` **top** — cream tunic t-shirt
- `[24]` **bottom** — navy dress trousers
- `[30]` **shoes** — white sneakers
- `[69]` **accessory** — gold hoop earrings
- **Why:** Casual wedding for a wedding (guest) · casual. Cotton top and polyester bottom stay breathable at 32C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken.
- **Item IDs:** `[10, 24, 30]`

## 7. Wedding · formal · evening

- **Event:** wedding (guest) · formal · occasion `wedding` · dress code `formal` · start 18:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 26°C, rain 10%, range 23–27°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 2
- **Validation:** all chosen outfits passed

### 7.1 Light Blue button-up shirt + navy dress trousers — rules 1.20

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Formal for a wedding (guest) · formal. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 29]`

### 7.2 Light Blue button-up shirt + black trousers — rules 0.90

- `[20]` **top** — light blue button-up shirt
- `[05]` **bottom** — black trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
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

- `[43]` **dress** — pink slip dress
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Silk slip dress stays breathable at 30C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[43, 29]`

### 9.2 Light Blue button-up shirt + beige skirt — rules 2.37

- `[20]` **top** — light blue button-up shirt
- `[44]` **bottom** — beige skirt
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and bottom stay breathable at 30C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 44, 29]`

### 9.3 Red wrap top + navy dress trousers — rules 2.37

- `[39]` **top** — red wrap top
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 30C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[39, 24, 29]`

## 10. Wedding · semi-formal · no colour restrictions or preferences

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 74%, range 27–30°C
- **Colour restrictions:** avoid `none` (soft); prefer `none`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 10.1 Light Blue button-up shirt + white trousers — rules 1.93

- `[20]` **top** — light blue button-up shirt
- `[04]` **bottom** — white trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and linen bottom stay breathable at 34C feels-like. Roll the sleeves up outdoors. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[20, 4, 31]`

### 10.2 White blouse + black trousers — rules 1.73

- `[48]` **top** — white blouse
- `[05]` **bottom** — black trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 34C feels-like. 74% rain chance: bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Missing:** umbrella
- **Item IDs:** `[48, 5, 31]`

### 10.3 Light Blue button-up shirt + navy dress trousers — rules 1.77

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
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

- `[13]` **top** — cream blouse
- `[05]` **bottom** — black trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Smart casual for a office day. Cotton top and polyester bottom stay breathable at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 5, 29]`

### 11.2 White blouse + navy dress trousers — rules 1.57

- `[15]` **top** — white blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Smart casual for a office day. Cotton top and polyester bottom stay breathable at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[15, 24, 29]`

### 11.3 Cream blouse + black trousers — rules 1.57

- `[16]` **top** — cream blouse
- `[05]` **bottom** — black trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Smart casual for a office day. Cotton top and polyester bottom stay breathable at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 5, 29]`

## 12. Dinner date · smart casual · evening

- **Event:** dinner date · occasion `date` · dress code `smart casual` · start 20:00 · 3h · indoor restaurant
- **Weather:** feels 26°C, rain 10%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 12.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Smart casual for a dinner date. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 12.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Smart casual for a dinner date. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 12.3 White blouse + navy dress trousers — rules 1.87

- `[15]` **top** — white blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Smart casual for a dinner date. Cotton top and polyester bottom stay breathable at 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[15, 24, 29]`

## 13. Brunch · casual · midday

- **Event:** brunch · occasion `casual` · dress code `casual` · start 12:00 · 2h · outdoor cafe
- **Weather:** feels 30°C, rain 10%, range 27–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 13.1 Red wrap top + white trousers — rules 3.07

- `[39]` **top** — red wrap top
- `[04]` **bottom** — white trousers
- `[30]` **shoes** — white sneakers
- `[69]` **accessory** — gold hoop earrings
- **Why:** Casual for a brunch. Viscose top and linen bottom stay breathable at 30C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken.
- **Item IDs:** `[39, 4, 30]`

### 13.2 White blouse + beige skirt — rules 2.87

- `[48]` **top** — white blouse
- `[44]` **bottom** — beige skirt
- `[30]` **shoes** — white sneakers
- `[69]` **accessory** — gold hoop earrings
- **Why:** Casual for a brunch. Viscose top and cotton bottom stay breathable at 30C feels-like. High-rise bottom lengthens the legs (height 150 cm).
- **Item IDs:** `[48, 44, 30]`

### 13.3 Cream blouse + white trousers — rules 2.77

- `[13]` **top** — cream blouse
- `[04]` **bottom** — white trousers
- `[30]` **shoes** — white sneakers
- `[69]` **accessory** — gold hoop earrings
- **Why:** Casual for a brunch. Cotton top and linen bottom stay breathable at 30C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken.
- **Item IDs:** `[13, 4, 30]`

## 14. Wedding · semi-formal · weather unknown

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** unknown
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 14.1 Cream blouse + navy dress trousers — rules 1.87

- `[13]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[13, 24, 29]`

### 14.2 Light Blue button-up shirt + navy dress trousers — rules 1.87

- `[20]` **top** — light blue button-up shirt
- `[24]` **bottom** — navy dress trousers
- `[31]` **shoes** — beige and maroon mary jane flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 24, 31]`

### 14.3 Cream blouse + navy dress trousers — rules 1.87

- `[16]` **top** — cream blouse
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[16, 24, 29]`

## 15. Wedding · semi-formal · late evening dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 21:00 · 3h · outdoor ceremony, indoor reception
- **Weather:** feels 33°C, rain 0%, range 29–34°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 8
- **Validation:** all chosen outfits passed

### 15.1 Pink slip dress — rules 2.50

- `[43]` **dress** — pink slip dress
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Silk slip dress stays breathable at 33C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[43, 29]`

### 15.2 Light Blue button-up shirt + beige skirt — rules 2.37

- `[20]` **top** — light blue button-up shirt
- `[44]` **bottom** — beige skirt
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Cotton top and bottom stay breathable at 33C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[20, 44, 29]`

### 15.3 Red wrap top + navy dress trousers — rules 2.37

- `[39]` **top** — red wrap top
- `[24]` **bottom** — navy dress trousers
- `[29]` **shoes** — black slingback flats
- `[69]` **accessory** — gold hoop earrings
- `[57]` **accessory** — black belt
- **Why:** Semi-formal for a wedding (guest). Viscose top and polyester bottom stay breathable at 33C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape.
- **Item IDs:** `[39, 24, 29]`

## 16. Wedding · formal · hot & rainy

- **Event:** wedding (guest) · formal · occasion `wedding` · dress code `formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 70%, range 28–34°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt`
- **Candidate pool:** 0
- **Result:** no outfit returned

> All shoes fail the dress-code or rain rules. You own dresses but no shoes suitable for this weather and dress code.
