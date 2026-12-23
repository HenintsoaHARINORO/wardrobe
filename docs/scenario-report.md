# Recommendation scenario report

Generated from the local wardrobe (69 items: 7 accessory, 19 bottom, 4 dress, 8 outerwear, 4 shoes, 27 top).
Rules mode only — deterministic, no LLM server required. Weather is set manually per scenario.

Each scenario uses the user's profile (height 150 cm, rectangle shape) and the event settings above.
Scores are rule points (not a calibrated measure of usefulness); every outfit lists its score contributions (formality, heat/cold comfort, movement, footwear, rain exposure, etc.).
The candidate shortlist is a diversity-aware selection within 0.8 rule points of the best candidate, capped at 24; later scenarios softly penalise items already shown earlier so the report covers more of the wardrobe (not every valid outfit).
Validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references. Item numbers are shown in brackets with every outfit; thumbnail images point to local `data/final/` (local data, ignored by git).

## Summary

| # | Scenario | Weather | Valid | Shortlist | Top picks (rule score + contributions) | Dress/Skirt pick? | Limited validation |
|---:|---|---|---:|---:|---|---|---|
| 1 | Groceries · errands · hot & humid (short outdoor walk) | feels 35°C, rain 27%, range 31–32°C | 1990 | 24 | <strong>Cream tunic t-shirt + white trousers</strong> [10,4,31] (rule 3.42)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_010.jpg" width="56" alt="item 10"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>White blouse + maroon skirt</strong> [48,44,30] (rule 2.80)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.27, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"><br><br><strong>Light Blue halter top + black joggers</strong> [62,8,29] (rule 2.80)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.27, movement +0.50</small><br><img src="../data/final/item_062.jpg" width="56" alt="item 62"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> | yes | limited checks passed |
| 2 | Groceries · errands · rainy commute | feels 26°C, rain 70%, range 24–28°C | 513 | 24 | <strong>White camisole + white trousers</strong> [59,4,31] (rule 2.92)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_059.jpg" width="56" alt="item 59"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>Cream blouse + black joggers</strong> [13,8,31] (rule 2.77)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.35, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>White t-shirt + navy dress trousers</strong> [9,24,31] (rule 2.52)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.25, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_009.jpg" width="56" alt="item 9"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> | no | limited checks passed |
| 3 | Office · smart casual · mild & dry | feels 24°C, rain 0%, range 21–26°C | 560 | 24 | <strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,57,69,70] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>White blouse + black trousers</strong> [15,5,29,66,68,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Navy button-up shirt + pink skirt</strong> [21,45,29,57,69,67] (rule 1.23)<br><small>formality -0.37, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_021.jpg" width="56" alt="item 21"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> | yes | limited checks passed |
| 4 | Office · smart casual · rainy commute | feels 22°C, rain 65%, range 20–24°C | 196 | 24 | <strong>Light Blue button-up shirt + black trousers</strong> [20,5,31,69,67,68] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Cream button-up shirt + navy dress trousers</strong> [18,24,31,66,68,57] (rule 1.23)<br><small>formality -0.37, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_018.jpg" width="56" alt="item 18"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Beige button-up shirt + white trousers</strong> [22,4,31,70,68,57] (rule 0.90)<br><small>formality -0.70, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_022.jpg" width="56" alt="item 22"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 5 | Brunch · casual · hot midday | feels 31°C, rain 10%, range 27–33°C | 1990 | 24 | <strong>Pink slip dress</strong> [43,30,66,68,33] (rule 2.05)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.15</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"><br><br><strong>Light Blue halter top + navy dress trousers</strong> [62,24,28,33,69,70] (rule 1.92)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.15</small><br><img src="../data/final/item_062.jpg" width="56" alt="item 62"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>White t-shirt + beige trousers</strong> [9,36,29,33,69,67] (rule 2.02)<br><small>formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, rain exposure -0.15</small><br><img src="../data/final/item_009.jpg" width="56" alt="item 9"> <img src="../data/final/item_036.jpg" width="56" alt="item 36"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> | yes | limited checks passed |
| 6 | Dinner date · smart casual · evening | feels 26°C, rain 10%, range 23–28°C | 560 | 24 | <strong>Pink slip dress</strong> [43,29,69,70,68] (rule 2.00)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Cream button-up shirt + maroon skirt</strong> [18,44,29,57,69,66] (rule 1.68)<br><small>formality -0.37, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35</small><br><img src="../data/final/item_018.jpg" width="56" alt="item 18"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"><br><br><strong>Red romper</strong> [39,29,69,67,68] (rule 1.60)<br><small>formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +0.50</small><br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> | yes | limited checks passed |
| 7 | Beach picnic · casual · hot & sunny | feels 34°C, rain 10%, range 29–35°C | 1990 | 24 | <strong>Green jumpsuit</strong> [41,30,33] (rule 2.00)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.20</small><br><img src="../data/final/item_041.jpg" width="56" alt="item 41"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"><br><br><strong>Light Blue button-up shirt + black joggers</strong> [20,8,28,67] (rule 2.07)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.70, rain exposure -0.20</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"><br><br><strong>White camisole + red shorts</strong> [65,12,29,66] (rule 2.17)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.20</small><br><img src="../data/final/item_065.jpg" width="56" alt="item 65"> <img src="../data/final/item_012.jpg" width="56" alt="item 12"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> | yes | limited checks passed |
| 8 | Errands · casual · cold & dry | feels 8°C, rain 10%, range 6–10°C | 10592 | 24 | <strong>Cream blouse + light blue jeans</strong> [16,35,31,55] (rule 3.36)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_035.jpg" width="56" alt="item 35"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_055.jpg" width="56" alt="item 55"><br><br><strong>Cream knit top + grey jeans</strong> [49,38,29,50] (rule 2.86)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.15, movement +0.50</small><br><img src="../data/final/item_049.jpg" width="56" alt="item 49"> <img src="../data/final/item_038.jpg" width="56" alt="item 38"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"><br><br><strong>Brown button-up shirt + pink skirt</strong> [19,45,30,58] (rule 2.91)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.15, movement +0.20, walking footwear +0.35</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_058.jpg" width="56" alt="item 58"> | yes | limited checks passed |
| 9 | Job interview · formal · indoor | feels 25°C, rain 0%, range 22–27°C | 2 | 2 | <strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,29,70] (rule 0.90)<br><small>formality -0.70, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>Light Blue button-up shirt + black trousers</strong> [20,5,29,68] (rule 0.90)<br><small>formality -0.70, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> | no | limited checks passed |
| 10 | Errands · casual · weather unknown | unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed | 1990 | 24 | <strong>Cream blouse + light blue jeans</strong> [16,35,31] (rule 2.42)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_035.jpg" width="56" alt="item 35"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>Black camisole + black trousers</strong> [64,5,28] (rule 1.67)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, movement +0.10</small><br><img src="../data/final/item_064.jpg" width="56" alt="item 64"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"><br><br><strong>White blouse + red skirt</strong> [48,11,30] (rule 2.07)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_011.jpg" width="56" alt="item 11"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> | yes | limited checks passed |
| 11 | Church mass · semi-formal · Sunday morning | feels 31°C, rain 25%, range 27–32°C | 560 | 24 | <strong>Green jumpsuit</strong> [41,29,68] (rule 1.95)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.25</small><br><img src="../data/final/item_041.jpg" width="56" alt="item 41"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Navy button-up shirt + brown trousers</strong> [21,3,29,67] (rule 1.28)<br><small>formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.70, rain exposure -0.25</small><br><img src="../data/final/item_021.jpg" width="56" alt="item 21"> <img src="../data/final/item_003.jpg" width="56" alt="item 3"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"><br><br><strong>White blouse + brown trousers</strong> [48,2,31,70] (rule 1.50)<br><small>formality -0.70, colour harmony +1.00, height line +0.20, heat comfort +1.00</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_002.jpg" width="56" alt="item 2"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> | yes | limited checks passed |
| 12 | Night out · smart casual · evening | feels 26°C, rain 15%, range 23–28°C | 560 | 24 | <strong>Beige button-up shirt + white trousers</strong> [26,4,31,66,68,57] (rule 1.25)<br><small>formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.35</small><br><img src="../data/final/item_026.jpg" width="56" alt="item 26"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Green button-up shirt + beige trousers</strong> [46,6,29,70,68,57] (rule 1.03)<br><small>formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35, rain exposure -0.15</small><br><img src="../data/final/item_046.jpg" width="56" alt="item 46"> <img src="../data/final/item_006.jpg" width="56" alt="item 6"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red button-up shirt + beige trousers</strong> [17,1,29,57,69,67] (rule 1.03)<br><small>formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35, rain exposure -0.15</small><br><img src="../data/final/item_017.jpg" width="56" alt="item 17"> <img src="../data/final/item_001.jpg" width="56" alt="item 1"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> | no | limited checks passed |

## Key findings

- **12 scenarios tested:** 12 scenarios returned recommendations (35 outfit options total); 0 returned no outfit; 0 post-recommendation validation issue(s). Validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references.
- **No-outfit scenarios:** none.
- **Dress/skirt appears in top picks:** Groceries · errands · hot & humid (short outdoor walk); Office · smart casual · mild & dry; Brunch · casual · hot midday; Dinner date · smart casual · evening; Beach picnic · casual · hot & sunny; Errands · casual · cold & dry; Errands · casual · weather unknown; Church mass · semi-formal · Sunday morning
- **Weather effect:** scenario 3 (Office · smart casual · mild & dry) vs scenario 4 (Office · smart casual · rainy commute) compare the same smart-casual office day with dry indoor weather versus a rainy commute. First picks: Light Blue button-up shirt + navy dress trousers vs Light Blue button-up shirt + black trousers; valid candidates change from 560 to 196 and the rainy commute's effective rain risk filters non-water-resistant shoes.
- **Occasion effect:** dress or skirt appears in picks for 8 of 12 recommendation scenarios; scenario 9 (Job interview · formal · indoor) has 2 valid formal candidate(s) in this wardrobe and returned 2.
- **Errand context:** scenario 1 (Groceries · errands · hot & humid (short outdoor walk)) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include heat comfort, movement, walking footwear, rain exposure.
- **Errand context:** scenario 2 (Groceries · errands · rainy commute) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include heat comfort, movement, walking footwear.
- **Errand context:** scenario 8 (Errands · casual · cold & dry) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include cold comfort, movement, walking footwear, rain exposure.
- **Errand context:** scenario 10 (Errands · casual · weather unknown) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include movement, walking footwear.
- **Cold-weather scoring:** scenario 8 (Errands · casual · cold & dry) includes an outer layer in 3 of 3 pick(s) and scores cold comfort; reasoning notes mentioning breathable: 0.
- **Unknown weather:** scenario 10 (Errands · casual · weather unknown) is labelled `unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed` so its ranking is not presented as weather-informed.
- **Church mass:** scenario 11 (Church mass · semi-formal · Sunday morning) uses a semi-formal `worship` context with a short outdoor walk; returned 3 pick(s) with 3 accessory item(s) total.
- **Variety:** 51 distinct item(s) appear in chosen outfits; most reused item id 29 appears 15 time(s).


## 1. Groceries · errands · hot & humid (short outdoor walk)

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 08:00 · 2h · indoor market, short outdoor walk
- **Weather:** feels 35°C, rain 27%, range 31–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 1990 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 1.1 Cream tunic t-shirt + white trousers — rule score 3.42

- `[10]` **top** — cream tunic t-shirt <img src="../data/final/item_010.jpg" width="80" alt="item 10">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35.
- **Outfit item IDs:** `[10, 4, 31]`

### 1.2 White blouse + maroon skirt — rule score 2.80

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.27, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. 27% rain with short outdoor walk exposure gives 14% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. 27% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.27, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[48, 44, 30]`

### 1.3 Light Blue halter top + black joggers — rule score 2.80

- `[62]` **top** — light blue halter top <img src="../data/final/item_062.jpg" width="80" alt="item 62">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.27, movement +0.50
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. 27% rain with short outdoor walk exposure gives 14% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. 27% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.27, movement +0.50.
- **Outfit item IDs:** `[62, 8, 29]`

## 2. Groceries · errands · rainy commute

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 17:00 · 2h · outdoor walk to market
- **Weather:** feels 26°C, rain 70%, range 24–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 513 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 2.1 White camisole + white trousers — rule score 2.92

- `[59]` **top** — white camisole <img src="../data/final/item_059.jpg" width="80" alt="item 59">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 26C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, movement +0.50, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[59, 4, 31]`

### 2.2 Cream blouse + black joggers — rule score 2.77

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.35, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 26C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.35, movement +0.50, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[13, 8, 31]`

### 2.3 White t-shirt + navy dress trousers — rule score 2.52

- `[09]` **top** — white t-shirt <img src="../data/final/item_009.jpg" width="80" alt="item 9">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.25, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 26C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.25, movement +0.35, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[9, 24, 31]`

## 3. Office · smart casual · mild & dry

- **Event:** office day · occasion `work` · dress code `smart casual` · start 09:00 · 8h · indoor office
- **Weather:** feels 24°C, rain 0%, range 21–26°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 560 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 3.1 Light Blue button-up shirt + navy dress trousers — rule score 1.57

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 24, 31, 57, 69, 70]`

### 3.2 White blouse + black trousers — rule score 1.57

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[15, 5, 29, 66, 68, 57]`

### 3.3 Navy button-up shirt + pink skirt — rule score 1.23

- `[21]` **top** — navy button-up shirt <img src="../data/final/item_021.jpg" width="80" alt="item 21">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[21, 45, 29, 57, 69, 67]`

## 4. Office · smart casual · rainy commute

- **Event:** office day · occasion `work` · dress code `smart casual` · start 09:00 · 8h · indoor office, outdoor commute
- **Weather:** feels 22°C, rain 65%, range 20–24°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 196 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 4.1 Light Blue button-up shirt + black trousers — rule score 1.57

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. 65% rain chance with outdoor exposure (effective risk 65%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Missing:** umbrella
- **Outfit item IDs:** `[20, 5, 31, 69, 67, 68]`

### 4.2 Cream button-up shirt + navy dress trousers — rule score 1.23

- `[18]` **top** — cream button-up shirt <img src="../data/final/item_018.jpg" width="80" alt="item 18">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. 65% rain chance with outdoor exposure (effective risk 65%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60.
- **Missing:** umbrella
- **Outfit item IDs:** `[18, 24, 31, 66, 68, 57]`

### 4.3 Beige button-up shirt + white trousers — rule score 0.90

- `[22]` **top** — beige button-up shirt <img src="../data/final/item_022.jpg" width="80" alt="item 22">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. 65% rain chance with outdoor exposure (effective risk 65%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60.
- **Missing:** umbrella
- **Outfit item IDs:** `[22, 4, 31, 70, 68, 57]`

## 5. Brunch · casual · hot midday

- **Event:** brunch · occasion `casual` · dress code `casual` · start 11:00 · 2h · outdoor cafe
- **Weather:** feels 31°C, rain 10%, range 27–33°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 1990 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 5.1 Pink slip dress — rule score 2.05

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 31C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.15.
- **Outfit item IDs:** `[43, 30, 66, 68, 33]`

### 5.2 Light Blue halter top + navy dress trousers — rule score 1.92

- `[62]` **top** — light blue halter top <img src="../data/final/item_062.jpg" width="80" alt="item 62">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 31C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.15.
- **Outfit item IDs:** `[62, 24, 28, 33, 69, 70]`

### 5.3 White t-shirt + beige trousers — rule score 2.02

- `[09]` **top** — white t-shirt <img src="../data/final/item_009.jpg" width="80" alt="item 9">
- `[36]` **bottom** — beige trousers <img src="../data/final/item_036.jpg" width="80" alt="item 36">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 31C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, rain exposure -0.15.
- **Outfit item IDs:** `[9, 36, 29, 33, 69, 67]`

## 6. Dinner date · smart casual · evening

- **Event:** dinner date · occasion `date` · dress code `smart casual` · start 20:00 · 3h · indoor restaurant
- **Weather:** feels 26°C, rain 10%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 560 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 6.1 Pink slip dress — rule score 2.00

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50.
- **Outfit item IDs:** `[43, 29, 69, 70, 68]`

### 6.2 Cream button-up shirt + maroon skirt — rule score 1.68

- `[18]` **top** — cream button-up shirt <img src="../data/final/item_018.jpg" width="80" alt="item 18">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35.
- **Outfit item IDs:** `[18, 44, 29, 57, 69, 66]`

### 6.3 Red romper — rule score 1.60

- `[39]` **dress** — red romper <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +0.50
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. Score contributions: formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +0.50.
- **Outfit item IDs:** `[39, 29, 69, 67, 68]`

## 7. Beach picnic · casual · hot & sunny

- **Event:** beach picnic · occasion `leisure` · dress code `casual` · start 14:00 · 4h · outdoor beach
- **Weather:** feels 34°C, rain 10%, range 29–35°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 1990 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 7.1 Green jumpsuit — rule score 2.00

- `[41]` **dress** — green jumpsuit <img src="../data/final/item_041.jpg" width="80" alt="item 41">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.20
- **Why:** Casual for beach picnic. Breathable core layers suit 34C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.20.
- **Outfit item IDs:** `[41, 30, 33]`

### 7.2 Light Blue button-up shirt + black joggers — rule score 2.07

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.70, rain exposure -0.20
- **Why:** Casual for beach picnic. Breathable core layers suit 34C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. Roll the sleeves up outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.70, rain exposure -0.20.
- **Outfit item IDs:** `[20, 8, 28, 67]`

### 7.3 White camisole + red shorts — rule score 2.17

- `[65]` **top** — white camisole <img src="../data/final/item_065.jpg" width="80" alt="item 65">
- `[12]` **bottom** — red shorts <img src="../data/final/item_012.jpg" width="80" alt="item 12">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.20
- **Why:** Casual for beach picnic. Breathable core layers suit 34C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.20.
- **Outfit item IDs:** `[65, 12, 29, 66]`

## 8. Errands · casual · cold & dry

- **Event:** morning errands · occasion `errands` · dress code `casual` · start 07:00 · 2h · outdoor walk
- **Weather:** feels 8°C, rain 10%, range 6–10°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 10592 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 8.1 Cream blouse + light blue jeans — rule score 3.36

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[35]` **bottom** — light blue jeans <img src="../data/final/item_035.jpg" width="80" alt="item 35">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[55]` **outerwear** — beige blazer <img src="../data/final/item_055.jpg" width="80" alt="item 55">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, movement +0.50, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 8C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, movement +0.50, walking footwear +0.35.
- **Outfit item IDs:** `[16, 35, 31, 55]`

### 8.2 Cream knit top + grey jeans — rule score 2.86

- `[49]` **top** — cream knit top <img src="../data/final/item_049.jpg" width="80" alt="item 49">
- `[38]` **bottom** — grey jeans <img src="../data/final/item_038.jpg" width="80" alt="item 38">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.15, movement +0.50
- **Why:** Casual for morning errands. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.15, movement +0.50.
- **Outfit item IDs:** `[49, 38, 29, 50]`

### 8.3 Brown button-up shirt + pink skirt — rule score 2.91

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[58]` **outerwear** — grey cardigan <img src="../data/final/item_058.jpg" width="80" alt="item 58">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.15, movement +0.20, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.15, movement +0.20, walking footwear +0.35.
- **Outfit item IDs:** `[19, 45, 30, 58]`

## 9. Job interview · formal · indoor

- **Event:** job interview · occasion `work` · dress code `formal` · start 10:00 · 2h · indoor office
- **Weather:** feels 25°C, rain 0%, range 22–27°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 2 of 2 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 9.1 Light Blue button-up shirt + navy dress trousers — rule score 0.90

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60
- **Why:** Formal for job interview. Mild conditions at 25C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 24, 29, 70]`

### 9.2 Light Blue button-up shirt + black trousers — rule score 0.90

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60
- **Why:** Formal for job interview. Mild conditions at 25C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 5, 29, 68]`

## 10. Errands · casual · weather unknown

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 09:00 · 2h · indoor market, short outdoor walk
- **Weather:** unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 1990 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 10.1 Cream blouse + light blue jeans — rule score 2.42

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[35]` **bottom** — light blue jeans <img src="../data/final/item_035.jpg" width="80" alt="item 35">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, movement +0.50, walking footwear +0.35.
- **Outfit item IDs:** `[16, 35, 31]`

### 10.2 Black camisole + black trousers — rule score 1.67

- `[64]` **top** — black camisole <img src="../data/final/item_064.jpg" width="80" alt="item 64">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, movement +0.10
- **Why:** Casual for grocery shopping. Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, movement +0.10.
- **Outfit item IDs:** `[64, 5, 28]`

### 10.3 White blouse + red skirt — rule score 2.07

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[11]` **bottom** — red skirt <img src="../data/final/item_011.jpg" width="80" alt="item 11">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[48, 11, 30]`

## 11. Church mass · semi-formal · Sunday morning

- **Event:** church mass · occasion `worship` · dress code `semi-formal` · start 09:00 · 2h · indoor church, short outdoor walk
- **Weather:** feels 31°C, rain 25%, range 27–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 560 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 11.1 Green jumpsuit — rule score 1.95

- `[41]` **dress** — green jumpsuit <img src="../data/final/item_041.jpg" width="80" alt="item 41">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.25
- **Why:** Semi-formal for church mass. Breathable core layers suit 31C feels-like. 25% rain with short outdoor walk exposure gives 12% effective risk, penalizing non-water-resistant shoes. 25% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.25.
- **Outfit item IDs:** `[41, 29, 68]`

### 11.2 Navy button-up shirt + brown trousers — rule score 1.28

- `[21]` **top** — navy button-up shirt <img src="../data/final/item_021.jpg" width="80" alt="item 21">
- `[03]` **bottom** — brown trousers <img src="../data/final/item_003.jpg" width="80" alt="item 3">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.70, rain exposure -0.25
- **Why:** Semi-formal for church mass. Breathable core layers suit 31C feels-like. 25% rain with short outdoor walk exposure gives 12% effective risk, penalizing non-water-resistant shoes. Roll the sleeves up outdoors. 25% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.70, rain exposure -0.25.
- **Outfit item IDs:** `[21, 3, 29, 67]`

### 11.3 White blouse + brown trousers — rule score 1.50

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[02]` **bottom** — brown trousers <img src="../data/final/item_002.jpg" width="80" alt="item 2">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.20, heat comfort +1.00
- **Why:** Semi-formal for church mass. Breathable core layers suit 31C feels-like. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.20, heat comfort +1.00.
- **Outfit item IDs:** `[48, 2, 31, 70]`

## 12. Night out · smart casual · evening

- **Event:** night out · occasion `night out` · dress code `smart casual` · start 21:00 · 4h · indoor bar, short outdoor walk
- **Weather:** feels 26°C, rain 15%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 560 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 12.1 Beige button-up shirt + white trousers — rule score 1.25

- `[26]` **top** — beige button-up shirt <img src="../data/final/item_026.jpg" width="80" alt="item 26">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.35
- **Why:** Smart casual for night out. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.35.
- **Outfit item IDs:** `[26, 4, 31, 66, 68, 57]`

### 12.2 Green button-up shirt + beige trousers — rule score 1.03

- `[46]` **top** — green button-up shirt <img src="../data/final/item_046.jpg" width="80" alt="item 46">
- `[06]` **bottom** — beige trousers <img src="../data/final/item_006.jpg" width="80" alt="item 6">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35, rain exposure -0.15
- **Why:** Smart casual for night out. Breathable core layers suit 26C feels-like. 15% rain with short outdoor walk exposure gives 8% effective risk, penalizing non-water-resistant shoes. 15% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35, rain exposure -0.15.
- **Outfit item IDs:** `[46, 6, 29, 70, 68, 57]`

### 12.3 Red button-up shirt + beige trousers — rule score 1.03

- `[17]` **top** — red button-up shirt <img src="../data/final/item_017.jpg" width="80" alt="item 17">
- `[01]` **bottom** — beige trousers <img src="../data/final/item_001.jpg" width="80" alt="item 1">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35, rain exposure -0.15
- **Why:** Smart casual for night out. Breathable core layers suit 26C feels-like. 15% rain with short outdoor walk exposure gives 8% effective risk, penalizing non-water-resistant shoes. 15% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35, rain exposure -0.15.
- **Outfit item IDs:** `[17, 1, 29, 57, 69, 67]`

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
| 39 | `item_039.jpg` | dress | red romper | viscose | 3 | length: short, sleeve length: short, neckline: v-neck |
| 40 | `item_040.jpg` | top | pink button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 41 | `item_041.jpg` | dress | green jumpsuit | viscose | 3 | length: ankle, sleeve length: sleeveless, neckline: collar |
| 42 | `item_042.jpg` | top | cream t-shirt | cotton | 1 | length: hip, sleeve length: short, neckline: crew |
| 43 | `item_043.jpg` | dress | pink slip dress | silk | 3 | length: midi, sleeve length: sleeveless, neckline: v-neck |
| 44 | `item_044.jpg` | bottom | maroon skirt | cotton | 3 | length: short, rise: high |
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
