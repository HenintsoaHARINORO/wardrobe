# Recommendation scenario report

Generated from the local wardrobe (69 items: 7 accessory, 20 bottom, 3 dress, 8 outerwear, 4 shoes, 27 top).
Rules mode only — deterministic, no LLM server required. Weather is set manually per scenario.

Each scenario uses the user's profile (height 150 cm, rectangle shape) and the event settings above.
Scores are rule points (not a calibrated measure of usefulness); every outfit lists its score contributions (formality, heat/cold comfort, movement, footwear, rain exposure, etc.).
The candidate shortlist is a capped set of valid candidates within 0.8 rule points of the best one, not every valid outfit (max 24).
Validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references. Item numbers are shown in brackets with every outfit; thumbnail images point to local `data/final/` (local data, ignored by git).

## Summary

| # | Scenario | Weather | Valid | Shortlist | Top picks (rule score + contributions) | Dress/Skirt pick? | Limited validation |
|---:|---|---|---:|---:|---|---|---|
| 1 | Wedding · semi-formal · hot & rainy (current default) | feels 34°C, rain 74%, range 27–30°C | 196 | 24 | <strong>Light Blue button-up shirt + black joggers</strong> [20,8,31,69,57] (rule 1.60)<br><small>formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.70</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Brown button-up shirt + black trousers</strong> [19,5,31,69,57] (rule 1.43)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.20</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Navy button-up shirt + navy dress trousers</strong> [21,24,31,69,57] (rule 1.43)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.20</small><br><img src="../data/final/item_021.jpg" width="56" alt="item 21"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 2 | Wedding · semi-formal · hot & dry | feels 35°C, rain 0%, range 29–36°C | 573 | 24 | <strong>Pink slip dress</strong> [43,29,69,57] (rule 2.50)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + maroon skirt</strong> [20,44,29,69,57] (rule 2.37)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red romper</strong> [39,29,69,57] (rule 2.10)<br><small>formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00</small><br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 3 | Wedding · semi-formal · mild & dry | feels 24°C, rain 0%, range 21–26°C | 573 | 24 | <strong>Light Blue button-up shirt + pink skirt</strong> [20,45,29,69,57] (rule 1.87)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red button-up shirt + black trousers</strong> [17,5,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_017.jpg" width="56" alt="item 17"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Brown button-up shirt + navy dress trousers</strong> [19,24,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 4 | Wedding · semi-formal · cool & rainy | feels 16°C, rain 70%, range 14–18°C | 190 | 17 | <strong>Brown button-up shirt + black trousers</strong> [19,5,31,50,69,57] (rule 2.19)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.96</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Navy button-up shirt + navy dress trousers</strong> [21,24,31,50,69,57] (rule 2.19)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.96</small><br><img src="../data/final/item_021.jpg" width="56" alt="item 21"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + black joggers</strong> [20,8,31,50,69,57] (rule 1.86)<br><small>formality -0.70, colour harmony +1.00, height line +0.60, cold comfort +0.96</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 5 | Wedding · semi-formal · cold & dry | feels 8°C, rain 10%, range 6–10°C | 525 | 24 | <strong>Light Blue button-up shirt + pink skirt</strong> [20,45,29,50,69,57] (rule 2.63)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30, cold comfort +0.96, rain exposure -0.20</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red button-up shirt + black trousers</strong> [17,5,29,50,69,57] (rule 2.33)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.96, rain exposure -0.20</small><br><img src="../data/final/item_017.jpg" width="56" alt="item 17"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Brown button-up shirt + navy dress trousers</strong> [19,24,29,50,69,57] (rule 2.33)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.96, rain exposure -0.20</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 6 | Wedding · casual · afternoon | feels 32°C, rain 20%, range 28–33°C | 2086 | 24 | <strong>Brown button-up shirt + black joggers</strong> [19,8,31,69,57] (rule 2.27)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.70</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue halter top + green cropped trousers</strong> [62,41,29,69,57] (rule 2.17)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.40</small><br><img src="../data/final/item_062.jpg" width="56" alt="item 62"> <img src="../data/final/item_041.jpg" width="56" alt="item 41"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Pink slip dress</strong> [43,30,69] (rule 2.10)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00, rain exposure -0.40</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> | yes | limited checks passed |
| 7 | Wedding · formal · evening | feels 26°C, rain 10%, range 23–27°C | 2 | 2 | <strong>Light Blue button-up shirt + black trousers</strong> [20,5,29,69,57] (rule 0.80)<br><small>formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.20</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,29,69,57] (rule 0.80)<br><small>formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.20</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 8 | Wedding · black tie · evening | feels 25°C, rain 0%, range 22–27°C | 0 | 0 | — | — | — |
| 9 | Wedding · semi-formal · white/ivory hard restriction | feels 30°C, rain 0%, range 26–32°C | 300 | 24 | <strong>Pink slip dress</strong> [43,29,69,57] (rule 2.50)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + maroon skirt</strong> [20,44,29,69,57] (rule 2.37)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red romper</strong> [39,29,69,57] (rule 2.10)<br><small>formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00</small><br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 10 | Wedding · semi-formal · no colour restrictions or preferences | feels 34°C, rain 74%, range 27–30°C | 196 | 24 | <strong>Light Blue button-up shirt + black trousers</strong> [20,5,31,69,57] (rule 1.77)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.20</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + navy dress trousers</strong> [48,24,31,69,57] (rule 1.73)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.50</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + white trousers</strong> [13,4,31,69,57] (rule 1.60)<br><small>formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.70</small><br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 11 | Office · smart casual · morning | feels 22°C, rain 20%, range 19–24°C | 573 | 24 | <strong>Cream blouse + black trousers</strong> [13,5,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + navy dress trousers</strong> [15,24,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + white trousers</strong> [20,4,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 12 | Dinner date · smart casual · evening | feels 26°C, rain 10%, range 23–28°C | 573 | 24 | <strong>Light Blue button-up shirt + maroon skirt</strong> [20,44,29,69,57] (rule 2.02)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Pink slip dress</strong> [43,29,69,57] (rule 2.00)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + black trousers</strong> [48,5,29,69,57] (rule 1.82)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.25</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 13 | Brunch · casual · midday | feels 30°C, rain 10%, range 27–32°C | 2086 | 24 | <strong>Cream tunic t-shirt + white trousers</strong> [10,4,31,69,57] (rule 2.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00</small><br><img src="../data/final/item_010.jpg" width="56" alt="item 10"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White blouse + black joggers</strong> [48,8,31,69,57] (rule 2.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White camisole + green cropped trousers</strong> [59,41,29,69,57] (rule 2.42)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.15</small><br><img src="../data/final/item_059.jpg" width="56" alt="item 59"> <img src="../data/final/item_041.jpg" width="56" alt="item 41"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | no | limited checks passed |
| 14 | Wedding · semi-formal · weather unknown | unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed | 573 | 24 | <strong>Light Blue button-up shirt + pink skirt</strong> [20,45,29,69,57] (rule 1.87)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red button-up shirt + black trousers</strong> [17,5,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_017.jpg" width="56" alt="item 17"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Brown button-up shirt + navy dress trousers</strong> [19,24,29,69,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 15 | Wedding · semi-formal · late evening dry | feels 33°C, rain 0%, range 29–34°C | 573 | 24 | <strong>Pink slip dress</strong> [43,29,69,57] (rule 2.50)<br><small>formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + maroon skirt</strong> [20,44,29,69,57] (rule 2.37)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Red romper</strong> [39,29,69,57] (rule 2.10)<br><small>formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00</small><br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 16 | Wedding · formal · hot & rainy | feels 34°C, rain 70%, range 28–34°C | 0 | 0 | — | — | — |
| 17 | Groceries · errands · hot & humid (short outdoor walk) | feels 35°C, rain 27%, range 31–32°C | 2086 | 24 | <strong>White blouse + black joggers</strong> [48,8,31] (rule 3.42)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>White camisole + white trousers</strong> [59,4,31] (rule 3.42)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_059.jpg" width="56" alt="item 59"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>Cream tunic t-shirt + beige trousers</strong> [10,1,31] (rule 3.02)<br><small>formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_010.jpg" width="56" alt="item 10"> <img src="../data/final/item_001.jpg" width="56" alt="item 1"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> | no | limited checks passed |

## Key findings

- **17 scenarios tested:** 15 scenarios returned recommendations (44 outfit options total); 2 returned no outfit; 0 post-recommendation validation issue(s). Validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references.
- **No-outfit scenarios:** Wedding · black tie · evening — All weather-eligible shoes are too casual for black tie (need formality 5): flat sandals (formality 2), slingback flats (formality 4), sneakers (formality 2), mary jane flats (formality 3). All dresses passing weather are too casual for black tie (need formality 4+): romper (formality 3), slip dress (formality 3), wrap dress (formality 3).; Wedding · formal · hot & rainy — All weather-eligible shoes are too casual for formal (need formality 4): mary jane flats (formality 3).
- **Dress/skirt appears in top picks:** Wedding · semi-formal · hot & dry; Wedding · semi-formal · mild & dry; Wedding · semi-formal · cold & dry; Wedding · casual · afternoon; Wedding · semi-formal · white/ivory hard restriction; Dinner date · smart casual · evening; Wedding · semi-formal · weather unknown; Wedding · semi-formal · late evening dry
- **Weather effect:** scenario 1 (Wedding · semi-formal · hot & rainy (current default)) returned first pick Light Blue button-up shirt + black joggers; scenario 2 (Wedding · semi-formal · hot & dry) returned first pick Pink slip dress. Rain exposure is graded by probability × time outdoors, so dry and rainy conditions can change both shortlist and order.
- **Occasion effect:** dress or skirt appears in picks for 8 of 15 recommendation scenarios; scenario 7 (Wedding · formal · evening) has 2 valid dry-formal combination(s) in this wardrobe and returned 2; scenario 16 (Wedding · formal · hot & rainy) has 0 valid combination(s) and returned 0.
- **Time effect (weather-controlled comparison):** scenario 15 (Wedding · semi-formal · late evening dry) vs scenario 2 (Wedding · semi-formal · hot & dry) (both hot and dry) returned matching picks; vs scenario 1 (Wedding · semi-formal · hot & rainy (current default)) (hot and rainy) picks differ. This isolates rain rather than time of day. The wardrobe has no sunglasses, the only accessory with a time rule.
- **Errand context:** scenario 17 (Groceries · errands · hot & humid (short outdoor walk)) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include heat comfort, movement, walking footwear.
- **Cold-weather scoring:** scenario 5 (Wedding · semi-formal · cold & dry) includes an outer layer in 3 of 3 pick(s) and scores cold comfort; reasoning notes mentioning breathable: 0.


## 1. Wedding · semi-formal · hot & rainy (current default)

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 74%, range 27–30°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 196 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 1.1 Light Blue button-up shirt + black joggers — rule score 1.60

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.70
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 34C feels-like. Roll the sleeves up outdoors. 74% rain chance with outdoor exposure (effective risk 74%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.70.
- **Missing:** umbrella
- **Outfit item IDs:** `[20, 8, 31, 69, 57]`

### 1.2 Brown button-up shirt + black trousers — rule score 1.43

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.20
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 34C feels-like. Roll the sleeves up outdoors. 74% rain chance with outdoor exposure (effective risk 74%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.20.
- **Missing:** umbrella
- **Outfit item IDs:** `[19, 5, 31, 69, 57]`

### 1.3 Navy button-up shirt + navy dress trousers — rule score 1.43

- `[21]` **top** — navy button-up shirt <img src="../data/final/item_021.jpg" width="80" alt="item 21">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.20
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 34C feels-like. Roll the sleeves up outdoors. 74% rain chance with outdoor exposure (effective risk 74%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.20.
- **Missing:** umbrella
- **Outfit item IDs:** `[21, 24, 31, 69, 57]`

## 2. Wedding · semi-formal · hot & dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 35°C, rain 0%, range 29–36°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 573 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 2.1 Pink slip dress — rule score 2.50

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 35C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00.
- **Outfit item IDs:** `[43, 29, 69, 57]`

### 2.2 Light Blue button-up shirt + maroon skirt — rule score 2.37

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 35C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70.
- **Outfit item IDs:** `[20, 44, 29, 69, 57]`

### 2.3 Red romper — rule score 2.10

- `[39]` **dress** — red romper <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 35C feels-like. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00.
- **Outfit item IDs:** `[39, 29, 69, 57]`

## 3. Wedding · semi-formal · mild & dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 24°C, rain 0%, range 21–26°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 573 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 3.1 Light Blue button-up shirt + pink skirt — rule score 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30
- **Why:** Semi-formal for wedding (guest). Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30.
- **Outfit item IDs:** `[20, 45, 29, 69, 57]`

### 3.2 Red button-up shirt + black trousers — rule score 1.57

- `[17]` **top** — red button-up shirt <img src="../data/final/item_017.jpg" width="80" alt="item 17">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Semi-formal for wedding (guest). Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[17, 5, 29, 69, 57]`

### 3.3 Brown button-up shirt + navy dress trousers — rule score 1.57

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Semi-formal for wedding (guest). Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[19, 24, 29, 69, 57]`

## 4. Wedding · semi-formal · cool & rainy

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 16°C, rain 70%, range 14–18°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 17 of 190 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 4.1 Brown button-up shirt + black trousers — rule score 2.19

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.96
- **Why:** Semi-formal for wedding (guest). The outer layer adds warmth at 16C feels-like. Keep the outer layer on outdoors. 70% rain chance with outdoor exposure (effective risk 70%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.96.
- **Missing:** umbrella
- **Outfit item IDs:** `[19, 5, 31, 50, 69, 57]`

### 4.2 Navy button-up shirt + navy dress trousers — rule score 2.19

- `[21]` **top** — navy button-up shirt <img src="../data/final/item_021.jpg" width="80" alt="item 21">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.96
- **Why:** Semi-formal for wedding (guest). The outer layer adds warmth at 16C feels-like. Keep the outer layer on outdoors. 70% rain chance with outdoor exposure (effective risk 70%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.96.
- **Missing:** umbrella
- **Outfit item IDs:** `[21, 24, 31, 50, 69, 57]`

### 4.3 Light Blue button-up shirt + black joggers — rule score 1.86

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60, cold comfort +0.96
- **Why:** Semi-formal for wedding (guest). The outer layer adds warmth at 16C feels-like. Keep the outer layer on outdoors. 70% rain chance with outdoor exposure (effective risk 70%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60, cold comfort +0.96.
- **Missing:** umbrella
- **Outfit item IDs:** `[20, 8, 31, 50, 69, 57]`

## 5. Wedding · semi-formal · cold & dry

- **Event:** wedding (guest) · winter · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 8°C, rain 10%, range 6–10°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 525 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 5.1 Light Blue button-up shirt + pink skirt — rule score 2.63

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30, cold comfort +0.96, rain exposure -0.20
- **Why:** Semi-formal for wedding (guest) · winter. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30, cold comfort +0.96, rain exposure -0.20.
- **Outfit item IDs:** `[20, 45, 29, 50, 69, 57]`

### 5.2 Red button-up shirt + black trousers — rule score 2.33

- `[17]` **top** — red button-up shirt <img src="../data/final/item_017.jpg" width="80" alt="item 17">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.96, rain exposure -0.20
- **Why:** Semi-formal for wedding (guest) · winter. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.96, rain exposure -0.20.
- **Outfit item IDs:** `[17, 5, 29, 50, 69, 57]`

### 5.3 Brown button-up shirt + navy dress trousers — rule score 2.33

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.96, rain exposure -0.20
- **Why:** Semi-formal for wedding (guest) · winter. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.96, rain exposure -0.20.
- **Outfit item IDs:** `[19, 24, 29, 50, 69, 57]`

## 6. Wedding · casual · afternoon

- **Event:** wedding (guest) · casual · occasion `wedding` · dress code `casual wedding` · start 15:00 · 4h · outdoor ceremony, indoor reception
- **Weather:** feels 32°C, rain 20%, range 28–33°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 2086 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 6.1 Brown button-up shirt + black joggers — rule score 2.27

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.70
- **Why:** Casual wedding for wedding (guest) · casual. Breathable core layers suit 32C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.70.
- **Outfit item IDs:** `[19, 8, 31, 69, 57]`

### 6.2 Light Blue halter top + green cropped trousers — rule score 2.17

- `[62]` **top** — light blue halter top <img src="../data/final/item_062.jpg" width="80" alt="item 62">
- `[41]` **bottom** — green cropped trousers <img src="../data/final/item_041.jpg" width="80" alt="item 41">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.40
- **Why:** Casual wedding for wedding (guest) · casual. Breathable core layers suit 32C feels-like. 20% rain with outdoor exposure gives 20% effective risk, penalizing non-water-resistant shoes. 20% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.40.
- **Outfit item IDs:** `[62, 41, 29, 69, 57]`

### 6.3 Pink slip dress — rule score 2.10

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[30]` **shoes** — white sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00, rain exposure -0.40
- **Why:** Casual wedding for wedding (guest) · casual. Breathable core layers suit 32C feels-like. 20% rain with outdoor exposure gives 20% effective risk, penalizing non-water-resistant shoes. 20% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00, rain exposure -0.40.
- **Outfit item IDs:** `[43, 30, 69]`

## 7. Wedding · formal · evening

- **Event:** wedding (guest) · formal · occasion `wedding` · dress code `formal` · start 18:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 26°C, rain 10%, range 23–27°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 2 of 2 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 7.1 Light Blue button-up shirt + black trousers — rule score 0.80

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.20
- **Why:** Formal for wedding (guest) · formal. Breathable core layers suit 26C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.20.
- **Outfit item IDs:** `[20, 5, 29, 69, 57]`

### 7.2 Light Blue button-up shirt + navy dress trousers — rule score 0.80

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.20
- **Why:** Formal for wedding (guest) · formal. Breathable core layers suit 26C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.20.
- **Outfit item IDs:** `[20, 24, 29, 69, 57]`

## 8. Wedding · black tie · evening

- **Event:** wedding (guest) · black tie · occasion `wedding` · dress code `black tie` · start 19:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 25°C, rain 0%, range 22–27°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 0 of 0 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Result:** no outfit returned

> All weather-eligible shoes are too casual for black tie (need formality 5): flat sandals (formality 2), slingback flats (formality 4), sneakers (formality 2), mary jane flats (formality 3). All dresses passing weather are too casual for black tie (need formality 4+): romper (formality 3), slip dress (formality 3), wrap dress (formality 3).

## 9. Wedding · semi-formal · white/ivory hard restriction

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 30°C, rain 0%, range 26–32°C
- **Colour restrictions:** avoid `white, ivory` (hard); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 300 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 9.1 Pink slip dress — rule score 2.50

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 30C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00.
- **Outfit item IDs:** `[43, 29, 69, 57]`

### 9.2 Light Blue button-up shirt + maroon skirt — rule score 2.37

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 30C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70.
- **Outfit item IDs:** `[20, 44, 29, 69, 57]`

### 9.3 Red romper — rule score 2.10

- `[39]` **dress** — red romper <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 30C feels-like. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00.
- **Outfit item IDs:** `[39, 29, 69, 57]`

## 10. Wedding · semi-formal · no colour restrictions or preferences

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 74%, range 27–30°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 196 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 10.1 Light Blue button-up shirt + black trousers — rule score 1.77

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.20
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 34C feels-like. Roll the sleeves up outdoors. 74% rain chance with outdoor exposure (effective risk 74%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.20.
- **Missing:** umbrella
- **Outfit item IDs:** `[20, 5, 31, 69, 57]`

### 10.2 White blouse + navy dress trousers — rule score 1.73

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.50
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 34C feels-like. 74% rain chance with outdoor exposure (effective risk 74%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.50.
- **Missing:** umbrella
- **Outfit item IDs:** `[48, 24, 31, 69, 57]`

### 10.3 Cream blouse + white trousers — rule score 1.60

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.70
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 34C feels-like. Roll the sleeves up outdoors. 74% rain chance with outdoor exposure (effective risk 74%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60, heat comfort +0.70.
- **Missing:** umbrella
- **Outfit item IDs:** `[13, 4, 31, 69, 57]`

## 11. Office · smart casual · morning

- **Event:** office day · occasion `work` · dress code `smart casual` · start 09:00 · 8h · indoor office
- **Weather:** feels 22°C, rain 20%, range 19–24°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 573 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 11.1 Cream blouse + black trousers — rule score 1.57

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[13, 5, 29, 69, 57]`

### 11.2 White blouse + navy dress trousers — rule score 1.57

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[15, 24, 29, 69, 57]`

### 11.3 Light Blue button-up shirt + white trousers — rule score 1.57

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 4, 29, 69, 57]`

## 12. Dinner date · smart casual · evening

- **Event:** dinner date · occasion `date` · dress code `smart casual` · start 20:00 · 3h · indoor restaurant
- **Weather:** feels 26°C, rain 10%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 573 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 12.1 Light Blue button-up shirt + maroon skirt — rule score 2.02

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35.
- **Outfit item IDs:** `[20, 44, 29, 69, 57]`

### 12.2 Pink slip dress — rule score 2.00

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50.
- **Outfit item IDs:** `[43, 29, 69, 57]`

### 12.3 White blouse + black trousers — rule score 1.82

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.25
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.25.
- **Outfit item IDs:** `[48, 5, 29, 69, 57]`

## 13. Brunch · casual · midday

- **Event:** brunch · occasion `casual` · dress code `casual` · start 12:00 · 2h · outdoor cafe
- **Weather:** feels 30°C, rain 10%, range 27–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 2086 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 13.1 Cream tunic t-shirt + white trousers — rule score 2.57

- `[10]` **top** — cream tunic t-shirt <img src="../data/final/item_010.jpg" width="80" alt="item 10">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00
- **Why:** Casual for brunch. Breathable core layers suit 30C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00.
- **Outfit item IDs:** `[10, 4, 31, 69, 57]`

### 13.2 White blouse + black joggers — rule score 2.57

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00
- **Why:** Casual for brunch. Breathable core layers suit 30C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00.
- **Outfit item IDs:** `[48, 8, 31, 69, 57]`

### 13.3 White camisole + green cropped trousers — rule score 2.42

- `[59]` **top** — white camisole <img src="../data/final/item_059.jpg" width="80" alt="item 59">
- `[41]` **bottom** — green cropped trousers <img src="../data/final/item_041.jpg" width="80" alt="item 41">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 30C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, rain exposure -0.15.
- **Outfit item IDs:** `[59, 41, 29, 69, 57]`

## 14. Wedding · semi-formal · weather unknown

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 573 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 14.1 Light Blue button-up shirt + pink skirt — rule score 1.87

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30
- **Why:** Semi-formal for wedding (guest). Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, preferred categories +0.30.
- **Outfit item IDs:** `[20, 45, 29, 69, 57]`

### 14.2 Red button-up shirt + black trousers — rule score 1.57

- `[17]` **top** — red button-up shirt <img src="../data/final/item_017.jpg" width="80" alt="item 17">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Semi-formal for wedding (guest). Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[17, 5, 29, 69, 57]`

### 14.3 Brown button-up shirt + navy dress trousers — rule score 1.57

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Semi-formal for wedding (guest). Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[19, 24, 29, 69, 57]`

## 15. Wedding · semi-formal · late evening dry

- **Event:** wedding (guest) · occasion `wedding` · dress code `semi-formal` · start 21:00 · 3h · outdoor ceremony, indoor reception
- **Weather:** feels 33°C, rain 0%, range 29–34°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 573 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 15.1 Pink slip dress — rule score 2.50

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 33C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +1.00.
- **Outfit item IDs:** `[43, 29, 69, 57]`

### 15.2 Light Blue button-up shirt + maroon skirt — rule score 2.37

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 33C feels-like. Roll the sleeves up outdoors. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.70.
- **Outfit item IDs:** `[20, 44, 29, 69, 57]`

### 15.3 Red romper — rule score 2.10

- `[39]` **dress** — red romper <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00
- **Why:** Semi-formal for wedding (guest). Breathable core layers suit 33C feels-like. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.20, colour harmony +1.00, preferred categories +0.30, heat comfort +1.00.
- **Outfit item IDs:** `[39, 29, 69, 57]`

## 16. Wedding · formal · hot & rainy

- **Event:** wedding (guest) · formal · occasion `wedding` · dress code `formal` · start 17:00 · 5h · outdoor ceremony, indoor reception
- **Weather:** feels 34°C, rain 70%, range 28–34°C
- **Colour restrictions:** avoid `white, ivory` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 0 of 0 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Result:** no outfit returned

> All weather-eligible shoes are too casual for formal (need formality 4): mary jane flats (formality 3).

## 17. Groceries · errands · hot & humid (short outdoor walk)

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 08:00 · 2h · indoor market, short outdoor walk
- **Weather:** feels 35°C, rain 27%, range 31–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 2086 valid candidate(s) (shortlist = within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 17.1 White blouse + black joggers — rule score 3.42

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[08]` **bottom** — black joggers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35.
- **Outfit item IDs:** `[48, 8, 31]`

### 17.2 White camisole + white trousers — rule score 3.42

- `[59]` **top** — white camisole <img src="../data/final/item_059.jpg" width="80" alt="item 59">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +1.00, movement +0.50, walking footwear +0.35.
- **Outfit item IDs:** `[59, 4, 31]`

### 17.3 Cream tunic t-shirt + beige trousers — rule score 3.02

- `[10]` **top** — cream tunic t-shirt <img src="../data/final/item_010.jpg" width="80" alt="item 10">
- `[01]` **bottom** — beige trousers <img src="../data/final/item_001.jpg" width="80" alt="item 1">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, movement +0.50, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, movement +0.50, walking footwear +0.35.
- **Outfit item IDs:** `[10, 1, 31]`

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
| 41 | `item_041.jpg` | bottom | green cropped trousers | viscose | 2 | length: ankle, rise: high |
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
