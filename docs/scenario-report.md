# Recommendation scenario report

Generated from the local wardrobe (69 items: 7 accessory, 18 bottom, 5 dress, 8 outerwear, 4 shoes, 27 top).
Rules mode only — deterministic, no LLM server required. Weather is set manually per scenario.

Each scenario uses the user's profile (height 150 cm, rectangle shape) and the event settings above.
Scores are rule points (not a calibrated measure of usefulness); every outfit lists its score contributions (formality, heat/cold comfort, movement, footwear, rain exposure, etc.).
The candidate shortlist is a diversity-aware selection within 0.8 rule points of the best candidate, capped at 24; later scenarios softly penalise items already shown earlier so the report covers more of the wardrobe (not every valid outfit).
Validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references. Item numbers are shown in brackets with every outfit; thumbnail images point to local `data/final/` (local data, ignored by git).

## Summary

| # | Scenario | Weather | Valid | Shortlist | Top picks (rule score + contributions) | Dress/Skirt pick? | Limited validation |
|---:|---|---|---:|---:|---|---|---|
| 1 | Groceries · errands · hot & humid (short outdoor walk) | feels 35°C, rain 27%, range 31–32°C | 744 | 24 | <strong>Cream tunic t-shirt + maroon skirt</strong> [10,44,30] (rule 2.80)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.27, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_010.jpg" width="56" alt="item 10"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"><br><br><strong>White blouse + light blue jeans</strong> [48,38,31] (rule 2.50)<br><small>formality -0.30, colour harmony +1.00, height line +0.60, heat comfort +0.50, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_038.jpg" width="56" alt="item 38"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>White t-shirt + pink skirt</strong> [9,45,29] (rule 2.15)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.27, movement +0.35</small><br><img src="../data/final/item_009.jpg" width="56" alt="item 9"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> | yes | limited checks passed |
| 2 | Groceries · errands · rainy commute | feels 26°C, rain 70%, range 24–28°C | 194 | 24 | <strong>Cream blouse + light blue jeans</strong> [13,38,31] (rule 2.37)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_038.jpg" width="56" alt="item 38"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>Cream blouse + black jeans</strong> [16,35,31] (rule 2.17)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_035.jpg" width="56" alt="item 35"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"><br><br><strong>White blouse + denim skirt</strong> [15,63,31] (rule 2.17)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_063.jpg" width="56" alt="item 63"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> | yes | limited checks passed |
| 3 | Office · smart casual · mild & dry | feels 24°C, rain 0%, range 21–26°C | 670 | 24 | <strong>Red waistcoat + white trousers</strong> [12,4,29,70,68,57] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_012.jpg" width="56" alt="item 12"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + black trousers</strong> [20,5,31,69,67,68] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Cream button-up shirt + black paperbag trousers</strong> [18,8,29,57,69,66] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_018.jpg" width="56" alt="item 18"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> | no | limited checks passed |
| 4 | Office · smart casual · rainy commute | feels 22°C, rain 65%, range 20–24°C | 296 | 24 | <strong>Beige button-up shirt + black paperbag trousers</strong> [22,8,31,66,68,57] (rule 1.23)<br><small>formality -0.37, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_022.jpg" width="56" alt="item 22"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Light Blue button-up shirt + navy dress trousers</strong> [20,24,31,57,69,70] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>White blouse + white trousers</strong> [48,4,31,57,69,67] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> | no | limited checks passed |
| 5 | Brunch · casual · hot midday | feels 31°C, rain 10%, range 27–33°C | 744 | 24 | <strong>White t-shirt + pink skirt</strong> [27,45,29,67,68,57] (rule 1.92)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.15</small><br><img src="../data/final/item_027.jpg" width="56" alt="item 27"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>White camisole + maroon skirt</strong> [65,44,30,33,69,66] (rule 2.22)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.15</small><br><img src="../data/final/item_065.jpg" width="56" alt="item 65"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"><br><br><strong>Green jumpsuit</strong> [41,28,33,69,70] (rule 1.65)<br><small>formality -0.20, colour harmony +0.60, height line +0.40, heat comfort +1.00, rain exposure -0.15</small><br><img src="../data/final/item_041.jpg" width="56" alt="item 41"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> | yes | limited checks passed |
| 6 | Dinner date · smart casual · evening | feels 26°C, rain 10%, range 23–28°C | 670 | 24 | <strong>Pink slip dress</strong> [43,29,69,70,68] (rule 1.90)<br><small>formality -0.30, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Navy button-up shirt + red skirt</strong> [21,11,29,66,68,57] (rule 1.77)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.10</small><br><img src="../data/final/item_021.jpg" width="56" alt="item 21"> <img src="../data/final/item_011.jpg" width="56" alt="item 11"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Brown button-up shirt + maroon skirt</strong> [19,44,29,69,67,68] (rule 2.02)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> | yes | limited checks passed |
| 7 | Beach picnic · casual · hot & sunny | feels 34°C, rain 10%, range 29–35°C | 744 | 24 | <strong>White camisole + denim skirt</strong> [59,63,28,33] (rule 2.37)<br><small>formality -0.20, colour harmony +1.00, heat comfort +0.50, rain exposure -0.03, beach footwear +0.70, beach length +0.20, beach sleeveless +0.20</small><br><img src="../data/final/item_059.jpg" width="56" alt="item 59"> <img src="../data/final/item_063.jpg" width="56" alt="item 63"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"><br><br><strong>Red wrap dress</strong> [47,28,33] (rule 2.27)<br><small>formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.03, beach footwear +0.70, beach length +0.10, beach sleeveless +0.20</small><br><img src="../data/final/item_047.jpg" width="56" alt="item 47"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"><br><br><strong>Red romper</strong> [39,28,33] (rule 2.17)<br><small>formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.03, beach footwear +0.70, beach length +0.20</small><br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> | yes | limited checks passed |
| 8 | Beach outing · casual · hot with rain | feels 39°C, rain 63%, range 32–34°C | 744 | 24 | <strong>Red wrap dress</strong> [47,28,33] (rule 2.11)<br><small>formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.19, beach footwear +0.70, beach length +0.10, beach sleeveless +0.20</small><br><img src="../data/final/item_047.jpg" width="56" alt="item 47"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"><br><br><strong>Cream camisole + denim skirt</strong> [60,63,28,33] (rule 2.21)<br><small>formality -0.20, colour harmony +1.00, heat comfort +0.50, rain exposure -0.19, beach footwear +0.70, beach length +0.20, beach sleeveless +0.20</small><br><img src="../data/final/item_060.jpg" width="56" alt="item 60"> <img src="../data/final/item_063.jpg" width="56" alt="item 63"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"><br><br><strong>Red romper</strong> [39,28,33] (rule 2.01)<br><small>formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.19, beach footwear +0.70, beach length +0.20</small><br><img src="../data/final/item_039.jpg" width="56" alt="item 39"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> | yes | limited checks passed |
| 9 | Beach dinner · smart casual · evening breeze | feels 26°C, rain 15%, range 23–28°C | 670 | 24 | <strong>Black camisole + red skirt</strong> [64,11,29] (rule 1.88)<br><small>formality -0.13, colour harmony +1.00, heat comfort +0.25, rain exposure -0.04, beach footwear +0.40, beach length +0.20, beach sleeveless +0.20</small><br><img src="../data/final/item_064.jpg" width="56" alt="item 64"> <img src="../data/final/item_011.jpg" width="56" alt="item 11"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"><br><br><strong>Green jumpsuit</strong> [41,29] (rule 1.76)<br><small>formality -0.30, colour harmony +1.00, heat comfort +0.50, rain exposure -0.04, beach footwear +0.40, beach sleeveless +0.20</small><br><img src="../data/final/item_041.jpg" width="56" alt="item 41"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"><br><br><strong>Light Blue halter top + brown trousers</strong> [62,7,31] (rule 1.50)<br><small>formality -0.20, colour harmony +1.00, heat comfort +0.50, beach footwear +0.20, beach length -0.20, beach sleeveless +0.20</small><br><img src="../data/final/item_062.jpg" width="56" alt="item 62"> <img src="../data/final/item_007.jpg" width="56" alt="item 7"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> | yes | limited checks passed |
| 10 | Park picnic · casual · rainy outdoors | feels 27°C, rain 70%, range 24–29°C | 194 | 24 | <strong>Beige button-up shirt + light blue jeans</strong> [22,38,31,66,68,57] (rule 1.67)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10</small><br><img src="../data/final/item_022.jpg" width="56" alt="item 22"> <img src="../data/final/item_038.jpg" width="56" alt="item 38"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream button-up shirt + black jeans</strong> [18,35,31,33,69,70] (rule 1.47)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10</small><br><img src="../data/final/item_018.jpg" width="56" alt="item 18"> <img src="../data/final/item_035.jpg" width="56" alt="item 35"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_033.jpg" width="56" alt="item 33"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>Cream long-sleeve top + pink skirt</strong> [25,45,31,67,68,57] (rule 1.27)<br><small>formality -0.03, colour harmony +0.60, height line +0.60, heat comfort +0.10</small><br><img src="../data/final/item_025.jpg" width="56" alt="item 25"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 11 | Office · smart casual · cold morning commute | feels 12°C, rain 20%, range 9–14°C | 5120 | 24 | <strong>Red button-up shirt + navy dress trousers</strong> [17,24,29,55,67,68,57] (rule 2.11)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.40</small><br><img src="../data/final/item_017.jpg" width="56" alt="item 17"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_055.jpg" width="56" alt="item 55"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Pink button-up shirt + brown trousers</strong> [40,2,29,58,70,68,57] (rule 1.83)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.86, rain exposure -0.40</small><br><img src="../data/final/item_040.jpg" width="56" alt="item 40"> <img src="../data/final/item_002.jpg" width="56" alt="item 2"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_058.jpg" width="56" alt="item 58"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Cream blouse + black trousers</strong> [16,5,31,51,57,69,66] (rule 2.17)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.94</small><br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_051.jpg" width="56" alt="item 51"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> | no | limited checks passed |
| 12 | Errands · casual · cold & dry | feels 8°C, rain 10%, range 6–10°C | 4152 | 24 | <strong>Cream blouse + light blue jeans</strong> [13,38,31,58] (rule 3.41)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +1.14, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_038.jpg" width="56" alt="item 38"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_058.jpg" width="56" alt="item 58"><br><br><strong>Cream long-sleeve top + pink wide-leg jeans</strong> [34,32,29,56] (rule 2.66)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.94, rain exposure -0.15, movement +0.50</small><br><img src="../data/final/item_034.jpg" width="56" alt="item 34"> <img src="../data/final/item_032.jpg" width="56" alt="item 32"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_056.jpg" width="56" alt="item 56"><br><br><strong>White blouse + pink skirt</strong> [15,45,30,50] (rule 2.86)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.74, rain exposure -0.15, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_045.jpg" width="56" alt="item 45"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"> <img src="../data/final/item_050.jpg" width="56" alt="item 50"> | yes | limited checks passed |
| 13 | Errands · casual · cold & rainy | feels 11°C, rain 70%, range 8–13°C | 1416 | 24 | <strong>White blouse + black jeans</strong> [15,35,31,52] (rule 3.01)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.94, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_015.jpg" width="56" alt="item 15"> <img src="../data/final/item_035.jpg" width="56" alt="item 35"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_052.jpg" width="56" alt="item 52"><br><br><strong>Beige button-up shirt + light blue jeans</strong> [26,38,31,51] (rule 3.06)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, movement +0.20, walking footwear +0.35</small><br><img src="../data/final/item_026.jpg" width="56" alt="item 26"> <img src="../data/final/item_038.jpg" width="56" alt="item 38"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_051.jpg" width="56" alt="item 51"><br><br><strong>Cream blouse + pink wide-leg jeans</strong> [16,32,31,53] (rule 2.76)<br><small>formality -0.03, colour harmony +0.60, height line +0.40, cold comfort +0.94, movement +0.50, walking footwear +0.35</small><br><img src="../data/final/item_016.jpg" width="56" alt="item 16"> <img src="../data/final/item_032.jpg" width="56" alt="item 32"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_053.jpg" width="56" alt="item 53"> | no | limited checks passed |
| 14 | Job interview · formal · indoor | feels 25°C, rain 0%, range 22–27°C | 24 | 24 | <strong>Light Blue button-up shirt + white trousers</strong> [20,4,29,70] (rule 0.90)<br><small>formality -0.70, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>Pink slip dress</strong> [43,29,69] (rule 0.70)<br><small>formality -0.70, colour harmony +1.00, height line +0.40</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"><br><br><strong>White blouse + navy dress trousers</strong> [48,24,29,70] (rule 0.90)<br><small>formality -0.70, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> | yes | limited checks passed |
| 15 | Gala dinner · formal · evening | feels 24°C, rain 5%, range 21–26°C | 24 | 24 | <strong>Pink slip dress</strong> [43,29,69] (rule 0.70)<br><small>formality -0.70, colour harmony +1.00, height line +0.40</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"><br><br><strong>Light Blue button-up shirt + black paperbag trousers</strong> [20,8,29,70] (rule 0.90)<br><small>formality -0.70, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>Dark Green wrap-style dress</strong> [46,29,57] (rule 0.30)<br><small>formality -0.70, colour harmony +1.00</small><br><img src="../data/final/item_046.jpg" width="56" alt="item 46"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> | yes | limited checks passed |
| 16 | Errands · casual · weather unknown | unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed | 744 | 24 | <strong>White blouse + denim skirt</strong> [48,63,28] (rule 1.72)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_063.jpg" width="56" alt="item 63"> <img src="../data/final/item_028.jpg" width="56" alt="item 28"><br><br><strong>Cream knit top + red skirt</strong> [49,11,30] (rule 2.07)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35, walking footwear +0.35</small><br><img src="../data/final/item_049.jpg" width="56" alt="item 49"> <img src="../data/final/item_011.jpg" width="56" alt="item 11"> <img src="../data/final/item_030.jpg" width="56" alt="item 30"><br><br><strong>Brown button-up shirt + black jeans</strong> [19,35,31] (rule 1.92)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, movement +0.20, walking footwear +0.35</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_035.jpg" width="56" alt="item 35"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> | yes | limited checks passed |
| 17 | Church mass · semi-formal · Sunday morning | feels 31°C, rain 25%, range 27–32°C | 670 | 24 | <strong>Cream camisole + maroon skirt</strong> [60,44,29,66] (rule 1.78)<br><small>formality -0.37, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.25</small><br><img src="../data/final/item_060.jpg" width="56" alt="item 60"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"><br><br><strong>White blouse + beige trousers</strong> [48,36,29,67] (rule 1.92)<br><small>formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, rain exposure -0.25</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_036.jpg" width="56" alt="item 36"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"><br><br><strong>White camisole + brown trousers</strong> [59,7,31,66] (rule 1.50)<br><small>formality -0.70, colour harmony +1.00, height line +0.20, heat comfort +1.00</small><br><img src="../data/final/item_059.jpg" width="56" alt="item 59"> <img src="../data/final/item_007.jpg" width="56" alt="item 7"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> | yes | limited checks passed |
| 18 | Night out · smart casual · evening | feels 26°C, rain 15%, range 23–28°C | 670 | 24 | <strong>Navy button-up shirt + white trousers</strong> [21,4,31,69,67,68] (rule 1.33)<br><small>formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.10</small><br><img src="../data/final/item_021.jpg" width="56" alt="item 21"> <img src="../data/final/item_004.jpg" width="56" alt="item 4"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Green button-up shirt + black trousers</strong> [23,5,29,70,68,57] (rule 1.52)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.15</small><br><img src="../data/final/item_023.jpg" width="56" alt="item 23"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Beige button-up shirt + brown trousers</strong> [26,7,31,69,66,68] (rule 1.18)<br><small>formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35</small><br><img src="../data/final/item_026.jpg" width="56" alt="item 26"> <img src="../data/final/item_007.jpg" width="56" alt="item 7"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> | no | limited checks passed |
| 19 | Birthday party · smart casual · indoor evening | feels 27°C, rain 10%, range 24–29°C | 670 | 24 | <strong>Light Blue button-up shirt + brown trousers</strong> [20,2,31,67,68,57] (rule 1.47)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_002.jpg" width="56" alt="item 2"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Pink slip dress</strong> [43,29,69,70,68] (rule 1.60)<br><small>formality -0.30, colour harmony +1.00, height line +0.40, heat comfort +0.50</small><br><img src="../data/final/item_043.jpg" width="56" alt="item 43"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"><br><br><strong>Red wrap dress</strong> [47,29,69,66,68] (rule 1.30)<br><small>formality -0.20, colour harmony +1.00, heat comfort +0.50</small><br><img src="../data/final/item_047.jpg" width="56" alt="item 47"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> | yes | limited checks passed |
| 20 | Travel day · smart casual · long day | feels 29°C, rain 40%, range 25–31°C | 670 | 24 | <strong>White blouse + brown trousers</strong> [48,2,31,70] (rule 1.87)<br><small>formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.50</small><br><img src="../data/final/item_048.jpg" width="56" alt="item 48"> <img src="../data/final/item_002.jpg" width="56" alt="item 2"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_070.jpg" width="56" alt="item 70"><br><br><strong>Black camisole + maroon skirt</strong> [64,44,29,67] (rule 1.63)<br><small>formality -0.37, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.40</small><br><img src="../data/final/item_064.jpg" width="56" alt="item 64"> <img src="../data/final/item_044.jpg" width="56" alt="item 44"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"><br><br><strong>Cream blouse + brown trousers</strong> [13,7,29,66] (rule 1.47)<br><small>formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +0.70, rain exposure -0.40</small><br><img src="../data/final/item_013.jpg" width="56" alt="item 13"> <img src="../data/final/item_007.jpg" width="56" alt="item 7"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> | yes | limited checks passed |
| 21 | Dinner date · smart casual · rainy evening | feels 24°C, rain 60%, range 21–26°C | 670 | 24 | <strong>Light Blue button-up shirt + black paperbag trousers</strong> [20,8,31,57,69,67] (rule 1.57)<br><small>formality -0.03, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_020.jpg" width="56" alt="item 20"> <img src="../data/final/item_008.jpg" width="56" alt="item 8"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"><br><br><strong>Red waistcoat + navy dress trousers</strong> [12,24,29,67,68,57] (rule 0.97)<br><small>formality -0.03, colour harmony +1.00, height line +0.60, rain exposure -0.60</small><br><img src="../data/final/item_012.jpg" width="56" alt="item 12"> <img src="../data/final/item_024.jpg" width="56" alt="item 24"> <img src="../data/final/item_029.jpg" width="56" alt="item 29"> <img src="../data/final/item_067.jpg" width="56" alt="item 67"> <img src="../data/final/item_068.jpg" width="56" alt="item 68"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"><br><br><strong>Brown button-up shirt + black trousers</strong> [19,5,31,57,69,66] (rule 1.23)<br><small>formality -0.37, colour harmony +1.00, height line +0.60</small><br><img src="../data/final/item_019.jpg" width="56" alt="item 19"> <img src="../data/final/item_005.jpg" width="56" alt="item 5"> <img src="../data/final/item_031.jpg" width="56" alt="item 31"> <img src="../data/final/item_057.jpg" width="56" alt="item 57"> <img src="../data/final/item_069.jpg" width="56" alt="item 69"> <img src="../data/final/item_066.jpg" width="56" alt="item 66"> | no | 1 limited-check issue(s) |

## Key findings

- **21 scenarios tested:** 21 scenarios returned recommendations (63 outfit options total); 0 returned no outfit; 1 post-recommendation validation issue(s). Validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references.
- **No-outfit scenarios:** none.
- **Dress/skirt appears in top picks:** Groceries · errands · hot & humid (short outdoor walk); Groceries · errands · rainy commute; Brunch · casual · hot midday; Dinner date · smart casual · evening; Beach picnic · casual · hot & sunny; Beach outing · casual · hot with rain; Beach dinner · smart casual · evening breeze; Park picnic · casual · rainy outdoors; Errands · casual · cold & dry; Job interview · formal · indoor; Gala dinner · formal · evening; Errands · casual · weather unknown; Church mass · semi-formal · Sunday morning; Birthday party · smart casual · indoor evening; Travel day · smart casual · long day
- **Weather effect:** scenario 3 (Office · smart casual · mild & dry) vs scenario 4 (Office · smart casual · rainy commute) compare the same smart-casual office day with dry indoor weather versus a rainy commute. First picks: Red waistcoat + white trousers vs Beige button-up shirt + black paperbag trousers; valid candidates change from 670 to 296 and the rainy commute's effective rain risk filters non-water-resistant shoes.
- **Occasion effect:** dress or skirt appears in picks for 15 of 21 recommendation scenarios; scenario 14 (Job interview · formal · indoor) has 24 valid formal candidate(s) in this wardrobe and returned 3.
- **Errand context:** scenario 1 (Groceries · errands · hot & humid (short outdoor walk)) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include heat comfort, rain exposure, movement, walking footwear.
- **Errand context:** scenario 2 (Groceries · errands · rainy commute) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include heat comfort, movement, walking footwear.
- **Errand context:** scenario 12 (Errands · casual · cold & dry) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include cold comfort, movement, walking footwear, rain exposure.
- **Errand context:** scenario 13 (Errands · casual · cold & rainy) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include cold comfort, movement, walking footwear.
- **Errand context:** scenario 16 (Errands · casual · weather unknown) uses occasion `errands`; returned 3 pick(s), accessories returned: 0, scored contributions include movement, walking footwear.
- **Cold-weather scoring:** scenario 12 (Errands · casual · cold & dry) includes an outer layer in 3 of 3 pick(s) and scores cold comfort; reasoning notes mentioning breathable: 0.
- **Unknown weather:** scenario 16 (Errands · casual · weather unknown) is labelled `unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed` so its ranking is not presented as weather-informed.
- **Church mass:** scenario 17 (Church mass · semi-formal · Sunday morning) uses a semi-formal `worship` context with a short outdoor walk; returned 3 pick(s) with 3 accessory item(s) total.
- **Variety:** 62 distinct item(s) appear in chosen outfits; most reused item id 29 appears 26 time(s).


## 1. Groceries · errands · hot & humid (short outdoor walk)

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 08:00 · 2h · indoor market, short outdoor walk
- **Weather:** feels 35°C, rain 27%, range 31–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 744 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 1.1 Cream tunic t-shirt + maroon skirt — rule score 2.80

- `[10]` **top** — cream tunic t-shirt <img src="../data/final/item_010.jpg" width="80" alt="item 10">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[30]` **shoes** — white and navy sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.27, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. 27% rain with short outdoor walk exposure gives 14% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. 27% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.27, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[10, 44, 30]`

### 1.2 White blouse + light blue jeans — rule score 2.50

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[38]` **bottom** — light blue jeans <img src="../data/final/item_038.jpg" width="80" alt="item 38">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.30, colour harmony +1.00, height line +0.60, heat comfort +0.50, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.30, colour harmony +1.00, height line +0.60, heat comfort +0.50, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[48, 38, 31]`

### 1.3 White t-shirt + pink skirt — rule score 2.15

- `[09]` **top** — white t-shirt <img src="../data/final/item_009.jpg" width="80" alt="item 9">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.27, movement +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 35C feels-like. 27% rain with short outdoor walk exposure gives 14% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. 27% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.27, movement +0.35.
- **Outfit item IDs:** `[9, 45, 29]`

## 2. Groceries · errands · rainy commute

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 17:00 · 2h · outdoor walk to market
- **Weather:** feels 26°C, rain 70%, range 24–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 194 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 2.1 Cream blouse + light blue jeans — rule score 2.37

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[38]` **bottom** — light blue jeans <img src="../data/final/item_038.jpg" width="80" alt="item 38">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 26C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10, movement +0.35, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[13, 38, 31]`

### 2.2 Cream blouse + black jeans — rule score 2.17

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[35]` **bottom** — black jeans <img src="../data/final/item_035.jpg" width="80" alt="item 35">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 26C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10, movement +0.35, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[16, 35, 31]`

### 2.3 White blouse + denim skirt — rule score 2.17

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[63]` **bottom** — denim skirt <img src="../data/final/item_063.jpg" width="80" alt="item 63">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Breathable core layers suit 26C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10, movement +0.35, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[15, 63, 31]`

## 3. Office · smart casual · mild & dry

- **Event:** office day · occasion `work` · dress code `smart casual` · start 09:00 · 8h · indoor office
- **Weather:** feels 24°C, rain 0%, range 21–26°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 3.1 Red waistcoat + white trousers — rule score 1.57

- `[12]` **top** — red waistcoat <img src="../data/final/item_012.jpg" width="80" alt="item 12">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[12, 4, 29, 70, 68, 57]`

### 3.2 Light Blue button-up shirt + black trousers — rule score 1.57

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 5, 31, 69, 67, 68]`

### 3.3 Cream button-up shirt + black paperbag trousers — rule score 1.57

- `[18]` **top** — cream button-up shirt <img src="../data/final/item_018.jpg" width="80" alt="item 18">
- `[08]` **bottom** — black paperbag trousers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[18, 8, 29, 57, 69, 66]`

## 4. Office · smart casual · rainy commute

- **Event:** office day · occasion `work` · dress code `smart casual` · start 09:00 · 8h · indoor office, outdoor commute
- **Weather:** feels 22°C, rain 65%, range 20–24°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 296 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 4.1 Beige button-up shirt + black paperbag trousers — rule score 1.23

- `[22]` **top** — beige button-up shirt <img src="../data/final/item_022.jpg" width="80" alt="item 22">
- `[08]` **bottom** — black paperbag trousers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. 65% rain chance with outdoor exposure (effective risk 65%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60.
- **Missing:** umbrella
- **Outfit item IDs:** `[22, 8, 31, 66, 68, 57]`

### 4.2 Light Blue button-up shirt + navy dress trousers — rule score 1.57

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. 65% rain chance with outdoor exposure (effective risk 65%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Missing:** umbrella
- **Outfit item IDs:** `[20, 24, 31, 57, 69, 70]`

### 4.3 White blouse + white trousers — rule score 1.57

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for office day. Mild conditions at 22C feels-like. 65% rain chance with outdoor exposure (effective risk 65%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Missing:** umbrella
- **Outfit item IDs:** `[48, 4, 31, 57, 69, 67]`

## 5. Brunch · casual · hot midday

- **Event:** brunch · occasion `casual` · dress code `casual` · start 11:00 · 2h · outdoor cafe
- **Weather:** feels 31°C, rain 10%, range 27–33°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 744 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 5.1 White t-shirt + pink skirt — rule score 1.92

- `[27]` **top** — white t-shirt <img src="../data/final/item_027.jpg" width="80" alt="item 27">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 31C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.50, rain exposure -0.15.
- **Outfit item IDs:** `[27, 45, 29, 67, 68, 57]`

### 5.2 White camisole + maroon skirt — rule score 2.22

- `[65]` **top** — white camisole <img src="../data/final/item_065.jpg" width="80" alt="item 65">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[30]` **shoes** — white and navy sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 31C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.15.
- **Outfit item IDs:** `[65, 44, 30, 33, 69, 66]`

### 5.3 Green jumpsuit — rule score 1.65

- `[41]` **dress** — green jumpsuit <img src="../data/final/item_041.jpg" width="80" alt="item 41">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.20, colour harmony +0.60, height line +0.40, heat comfort +1.00, rain exposure -0.15
- **Why:** Casual for brunch. Breathable core layers suit 31C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Flat sandals: synthetic, not water-resistant shoes. Ankle-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.20, colour harmony +0.60, height line +0.40, heat comfort +1.00, rain exposure -0.15.
- **Outfit item IDs:** `[41, 28, 33, 69, 70]`

## 6. Dinner date · smart casual · evening

- **Event:** dinner date · occasion `date` · dress code `smart casual` · start 20:00 · 3h · indoor restaurant
- **Weather:** feels 26°C, rain 10%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 6.1 Pink slip dress — rule score 1.90

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.30, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.30, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.50.
- **Outfit item IDs:** `[43, 29, 69, 70, 68]`

### 6.2 Navy button-up shirt + red skirt — rule score 1.77

- `[21]` **top** — navy button-up shirt <img src="../data/final/item_021.jpg" width="80" alt="item 21">
- `[11]` **bottom** — red skirt <img src="../data/final/item_011.jpg" width="80" alt="item 11">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.10
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.10.
- **Outfit item IDs:** `[21, 11, 29, 66, 68, 57]`

### 6.3 Brown button-up shirt + maroon skirt — rule score 2.02

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35
- **Why:** Smart casual for dinner date. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, preferred categories +0.30, heat comfort +0.35.
- **Outfit item IDs:** `[19, 44, 29, 69, 67, 68]`

## 7. Beach picnic · casual · hot & sunny

- **Event:** beach picnic · occasion `leisure` · dress code `casual` · start 14:00 · 4h · outdoor beach
- **Weather:** feels 34°C, rain 10%, range 29–35°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 744 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 7.1 White camisole + denim skirt — rule score 2.37

- `[59]` **top** — white camisole <img src="../data/final/item_059.jpg" width="80" alt="item 59">
- `[63]` **bottom** — denim skirt <img src="../data/final/item_063.jpg" width="80" alt="item 63">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.20, colour harmony +1.00, heat comfort +0.50, rain exposure -0.03, beach footwear +0.70, beach length +0.20, beach sleeveless +0.20
- **Why:** Casual for beach picnic. Breathable core layers suit 34C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Flat sandals: synthetic, not water-resistant shoes. Open shoes are easier on sand. Score contributions: formality -0.20, colour harmony +1.00, heat comfort +0.50, rain exposure -0.03, beach footwear +0.70, beach length +0.20, beach sleeveless +0.20.
- **Outfit item IDs:** `[59, 63, 28, 33]`

### 7.2 Red wrap dress — rule score 2.27

- `[47]` **dress** — red wrap dress <img src="../data/final/item_047.jpg" width="80" alt="item 47">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.03, beach footwear +0.70, beach length +0.10, beach sleeveless +0.20
- **Why:** Casual for beach picnic. Breathable core layers suit 34C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Flat sandals: synthetic, not water-resistant shoes. Open shoes are easier on sand. Score contributions: formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.03, beach footwear +0.70, beach length +0.10, beach sleeveless +0.20.
- **Outfit item IDs:** `[47, 28, 33]`

### 7.3 Red romper — rule score 2.17

- `[39]` **dress** — red romper <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.03, beach footwear +0.70, beach length +0.20
- **Why:** Casual for beach picnic. Breathable core layers suit 34C feels-like. 10% rain with outdoor exposure gives 10% effective risk, penalizing non-water-resistant shoes. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Flat sandals: synthetic, not water-resistant shoes. Open shoes are easier on sand. Score contributions: formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.03, beach footwear +0.70, beach length +0.20.
- **Outfit item IDs:** `[39, 28, 33]`

## 8. Beach outing · casual · hot with rain

- **Event:** beach outing · occasion `leisure` · dress code `casual` · start 10:00 · 4h · outdoor beach
- **Weather:** feels 39°C, rain 63%, range 32–34°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 744 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 8.1 Red wrap dress — rule score 2.11

- `[47]` **dress** — red wrap dress <img src="../data/final/item_047.jpg" width="80" alt="item 47">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.19, beach footwear +0.70, beach length +0.10, beach sleeveless +0.20
- **Why:** Casual for beach outing. Breathable core layers suit 39C feels-like. 63% rain with outdoor exposure gives 63% effective risk, penalizing non-water-resistant shoes. 63% rain chance with outdoor exposure (effective risk 63%): bring an umbrella. Flat sandals: synthetic, not water-resistant shoes. Open shoes are easier on sand. Score contributions: formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.19, beach footwear +0.70, beach length +0.10, beach sleeveless +0.20.
- **Missing:** umbrella
- **Outfit item IDs:** `[47, 28, 33]`

### 8.2 Cream camisole + denim skirt — rule score 2.21

- `[60]` **top** — cream camisole <img src="../data/final/item_060.jpg" width="80" alt="item 60">
- `[63]` **bottom** — denim skirt <img src="../data/final/item_063.jpg" width="80" alt="item 63">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.20, colour harmony +1.00, heat comfort +0.50, rain exposure -0.19, beach footwear +0.70, beach length +0.20, beach sleeveless +0.20
- **Why:** Casual for beach outing. Breathable core layers suit 39C feels-like. 63% rain with outdoor exposure gives 63% effective risk, penalizing non-water-resistant shoes. 63% rain chance with outdoor exposure (effective risk 63%): bring an umbrella. Flat sandals: synthetic, not water-resistant shoes. Open shoes are easier on sand. Score contributions: formality -0.20, colour harmony +1.00, heat comfort +0.50, rain exposure -0.19, beach footwear +0.70, beach length +0.20, beach sleeveless +0.20.
- **Missing:** umbrella
- **Outfit item IDs:** `[60, 63, 28, 33]`

### 8.3 Red romper — rule score 2.01

- `[39]` **dress** — red romper <img src="../data/final/item_039.jpg" width="80" alt="item 39">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- **Score contributions:** formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.19, beach footwear +0.70, beach length +0.20
- **Why:** Casual for beach outing. Breathable core layers suit 39C feels-like. 63% rain with outdoor exposure gives 63% effective risk, penalizing non-water-resistant shoes. 63% rain chance with outdoor exposure (effective risk 63%): bring an umbrella. Flat sandals: synthetic, not water-resistant shoes. Open shoes are easier on sand. Score contributions: formality -0.30, colour harmony +0.60, heat comfort +1.00, rain exposure -0.19, beach footwear +0.70, beach length +0.20.
- **Missing:** umbrella
- **Outfit item IDs:** `[39, 28, 33]`

## 9. Beach dinner · smart casual · evening breeze

- **Event:** beach dinner · occasion `leisure` · dress code `smart casual` · start 19:00 · 3h · outdoor beach
- **Weather:** feels 26°C, rain 15%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 9.1 Black camisole + red skirt — rule score 1.88

- `[64]` **top** — black camisole <img src="../data/final/item_064.jpg" width="80" alt="item 64">
- `[11]` **bottom** — red skirt <img src="../data/final/item_011.jpg" width="80" alt="item 11">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- **Score contributions:** formality -0.13, colour harmony +1.00, heat comfort +0.25, rain exposure -0.04, beach footwear +0.40, beach length +0.20, beach sleeveless +0.20
- **Why:** Smart casual for beach dinner. Breathable core layers suit 26C feels-like. 15% rain with outdoor exposure gives 15% effective risk, penalizing non-water-resistant shoes. 15% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Open shoes are easier on sand. Score contributions: formality -0.13, colour harmony +1.00, heat comfort +0.25, rain exposure -0.04, beach footwear +0.40, beach length +0.20, beach sleeveless +0.20.
- **Outfit item IDs:** `[64, 11, 29]`

### 9.2 Green jumpsuit — rule score 1.76

- `[41]` **dress** — green jumpsuit <img src="../data/final/item_041.jpg" width="80" alt="item 41">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- **Score contributions:** formality -0.30, colour harmony +1.00, heat comfort +0.50, rain exposure -0.04, beach footwear +0.40, beach sleeveless +0.20
- **Why:** Smart casual for beach dinner. Breathable core layers suit 26C feels-like. 15% rain with outdoor exposure gives 15% effective risk, penalizing non-water-resistant shoes. 15% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. Open shoes are easier on sand. Score contributions: formality -0.30, colour harmony +1.00, heat comfort +0.50, rain exposure -0.04, beach footwear +0.40, beach sleeveless +0.20.
- **Outfit item IDs:** `[41, 29]`

### 9.3 Light Blue halter top + brown trousers — rule score 1.50

- `[62]` **top** — light blue halter top <img src="../data/final/item_062.jpg" width="80" alt="item 62">
- `[07]` **bottom** — brown trousers <img src="../data/final/item_007.jpg" width="80" alt="item 7">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.20, colour harmony +1.00, heat comfort +0.50, beach footwear +0.20, beach length -0.20, beach sleeveless +0.20
- **Why:** Smart casual for beach dinner. Breathable core layers suit 26C feels-like. Score contributions: formality -0.20, colour harmony +1.00, heat comfort +0.50, beach footwear +0.20, beach length -0.20, beach sleeveless +0.20.
- **Outfit item IDs:** `[62, 7, 31]`

## 10. Park picnic · casual · rainy outdoors

- **Event:** park picnic · occasion `leisure` · dress code `casual` · start 12:00 · 3h · outdoor park
- **Weather:** feels 27°C, rain 70%, range 24–29°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 194 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 10.1 Beige button-up shirt + light blue jeans — rule score 1.67

- `[22]` **top** — beige button-up shirt <img src="../data/final/item_022.jpg" width="80" alt="item 22">
- `[38]` **bottom** — light blue jeans <img src="../data/final/item_038.jpg" width="80" alt="item 38">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10
- **Why:** Casual for park picnic. Breathable core layers suit 27C feels-like. 70% rain chance with outdoor exposure (effective risk 70%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10.
- **Missing:** umbrella
- **Outfit item IDs:** `[22, 38, 31, 66, 68, 57]`

### 10.2 Cream button-up shirt + black jeans — rule score 1.47

- `[18]` **top** — cream button-up shirt <img src="../data/final/item_018.jpg" width="80" alt="item 18">
- `[35]` **bottom** — black jeans <img src="../data/final/item_035.jpg" width="80" alt="item 35">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[33]` **accessory** — pink baseball cap <img src="../data/final/item_033.jpg" width="80" alt="item 33">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10
- **Why:** Casual for park picnic. Breathable core layers suit 27C feels-like. 70% rain chance with outdoor exposure (effective risk 70%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10.
- **Missing:** umbrella
- **Outfit item IDs:** `[18, 35, 31, 33, 69, 70]`

### 10.3 Cream long-sleeve top + pink skirt — rule score 1.27

- `[25]` **top** — cream long-sleeve top <img src="../data/final/item_025.jpg" width="80" alt="item 25">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +0.60, height line +0.60, heat comfort +0.10
- **Why:** Casual for park picnic. Breathable core layers suit 27C feels-like. 70% rain chance with outdoor exposure (effective risk 70%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +0.60, height line +0.60, heat comfort +0.10.
- **Missing:** umbrella
- **Outfit item IDs:** `[25, 45, 31, 67, 68, 57]`

## 11. Office · smart casual · cold morning commute

- **Event:** office day · occasion `work` · dress code `smart casual` · start 07:00 · 9h · indoor office, outdoor commute
- **Weather:** feels 12°C, rain 20%, range 9–14°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 5120 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 11.1 Red button-up shirt + navy dress trousers — rule score 2.11

- `[17]` **top** — red button-up shirt <img src="../data/final/item_017.jpg" width="80" alt="item 17">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[55]` **outerwear** — beige blazer <img src="../data/final/item_055.jpg" width="80" alt="item 55">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.40
- **Why:** Smart casual for office day. The outer layer adds warmth at 12C feels-like. 20% rain with outdoor exposure gives 20% effective risk, penalizing non-water-resistant shoes. Keep the outer layer on outdoors. 20% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, rain exposure -0.40.
- **Outfit item IDs:** `[17, 24, 29, 55, 67, 68, 57]`

### 11.2 Pink button-up shirt + brown trousers — rule score 1.83

- `[40]` **top** — pink button-up shirt <img src="../data/final/item_040.jpg" width="80" alt="item 40">
- `[02]` **bottom** — brown trousers <img src="../data/final/item_002.jpg" width="80" alt="item 2">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[58]` **outerwear** — grey cardigan <img src="../data/final/item_058.jpg" width="80" alt="item 58">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.86, rain exposure -0.40
- **Why:** Smart casual for office day. The outer layer adds warmth at 12C feels-like. 20% rain with outdoor exposure gives 20% effective risk, penalizing non-water-resistant shoes. Keep the outer layer on outdoors. 20% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.86, rain exposure -0.40.
- **Outfit item IDs:** `[40, 2, 29, 58, 70, 68, 57]`

### 11.3 Cream blouse + black trousers — rule score 2.17

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[51]` **outerwear** — grey blazer <img src="../data/final/item_051.jpg" width="80" alt="item 51">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.94
- **Why:** Smart casual for office day. The outer layer adds warmth at 12C feels-like. Keep the outer layer on outdoors. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, cold comfort +0.94.
- **Outfit item IDs:** `[16, 5, 31, 51, 57, 69, 66]`

## 12. Errands · casual · cold & dry

- **Event:** morning errands · occasion `errands` · dress code `casual` · start 07:00 · 2h · outdoor walk
- **Weather:** feels 8°C, rain 10%, range 6–10°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 4152 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 12.1 Cream blouse + light blue jeans — rule score 3.41

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[38]` **bottom** — light blue jeans <img src="../data/final/item_038.jpg" width="80" alt="item 38">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[58]` **outerwear** — grey cardigan <img src="../data/final/item_058.jpg" width="80" alt="item 58">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +1.14, movement +0.35, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 8C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +1.14, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[13, 38, 31, 58]`

### 12.2 Cream long-sleeve top + pink wide-leg jeans — rule score 2.66

- `[34]` **top** — cream long-sleeve top <img src="../data/final/item_034.jpg" width="80" alt="item 34">
- `[32]` **bottom** — pink wide-leg jeans <img src="../data/final/item_032.jpg" width="80" alt="item 32">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[56]` **outerwear** — cream blazer <img src="../data/final/item_056.jpg" width="80" alt="item 56">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.94, rain exposure -0.15, movement +0.50
- **Why:** Casual for morning errands. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.94, rain exposure -0.15, movement +0.50.
- **Outfit item IDs:** `[34, 32, 29, 56]`

### 12.3 White blouse + pink skirt — rule score 2.86

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[45]` **bottom** — pink skirt <img src="../data/final/item_045.jpg" width="80" alt="item 45">
- `[30]` **shoes** — white and navy sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- `[50]` **outerwear** — grey blazer <img src="../data/final/item_050.jpg" width="80" alt="item 50">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.74, rain exposure -0.15, movement +0.35, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 8C feels-like. 10% rain with outdoor exposure gives 8% effective risk, penalizing non-water-resistant shoes. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 10% rain chance with outdoor exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.74, rain exposure -0.15, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[15, 45, 30, 50]`

## 13. Errands · casual · cold & rainy

- **Event:** morning errands · occasion `errands` · dress code `casual` · start 07:00 · 2h · outdoor walk
- **Weather:** feels 11°C, rain 70%, range 8–13°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 1416 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 13.1 White blouse + black jeans — rule score 3.01

- `[15]` **top** — white blouse <img src="../data/final/item_015.jpg" width="80" alt="item 15">
- `[35]` **bottom** — black jeans <img src="../data/final/item_035.jpg" width="80" alt="item 35">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[52]` **outerwear** — brown blazer <img src="../data/final/item_052.jpg" width="80" alt="item 52">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.94, movement +0.35, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 11C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, cold comfort +0.94, movement +0.35, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[15, 35, 31, 52]`

### 13.2 Beige button-up shirt + light blue jeans — rule score 3.06

- `[26]` **top** — beige button-up shirt <img src="../data/final/item_026.jpg" width="80" alt="item 26">
- `[38]` **bottom** — light blue jeans <img src="../data/final/item_038.jpg" width="80" alt="item 38">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[51]` **outerwear** — grey blazer <img src="../data/final/item_051.jpg" width="80" alt="item 51">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, movement +0.20, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 11C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, cold comfort +0.94, movement +0.20, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[26, 38, 31, 51]`

### 13.3 Cream blouse + pink wide-leg jeans — rule score 2.76

- `[16]` **top** — cream blouse <img src="../data/final/item_016.jpg" width="80" alt="item 16">
- `[32]` **bottom** — pink wide-leg jeans <img src="../data/final/item_032.jpg" width="80" alt="item 32">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[53]` **outerwear** — pink blazer <img src="../data/final/item_053.jpg" width="80" alt="item 53">
- **Score contributions:** formality -0.03, colour harmony +0.60, height line +0.40, cold comfort +0.94, movement +0.50, walking footwear +0.35
- **Why:** Casual for morning errands. The outer layer adds warmth at 11C feels-like. Errands score movement ease from garment fit and walking footwear from closure and heel height. Keep the outer layer on outdoors. 70% rain chance with outdoor exposure (effective risk 52%): bring an umbrella. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +0.60, height line +0.40, cold comfort +0.94, movement +0.50, walking footwear +0.35.
- **Missing:** umbrella
- **Outfit item IDs:** `[16, 32, 31, 53]`

## 14. Job interview · formal · indoor

- **Event:** job interview · occasion `work` · dress code `formal` · start 10:00 · 2h · indoor office
- **Weather:** feels 25°C, rain 0%, range 22–27°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 24 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 14.1 Light Blue button-up shirt + white trousers — rule score 0.90

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60
- **Why:** Formal for job interview. Mild conditions at 25C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 4, 29, 70]`

### 14.2 Pink slip dress — rule score 0.70

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.40
- **Why:** Formal for job interview. Mild conditions at 25C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.70, colour harmony +1.00, height line +0.40.
- **Outfit item IDs:** `[43, 29, 69]`

### 14.3 White blouse + navy dress trousers — rule score 0.90

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60
- **Why:** Formal for job interview. Mild conditions at 25C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[48, 24, 29, 70]`

## 15. Gala dinner · formal · evening

- **Event:** gala dinner · occasion `celebration` · dress code `formal` · start 19:00 · 4h · indoor venue, short outdoor walk
- **Weather:** feels 24°C, rain 5%, range 21–26°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 24 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 15.1 Pink slip dress — rule score 0.70

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.40
- **Why:** Formal for gala dinner. Mild conditions at 24C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.70, colour harmony +1.00, height line +0.40.
- **Outfit item IDs:** `[43, 29, 69]`

### 15.2 Light Blue button-up shirt + black paperbag trousers — rule score 0.90

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[08]` **bottom** — black paperbag trousers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.60
- **Why:** Formal for gala dinner. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 8, 29, 70]`

### 15.3 Dark Green wrap-style dress — rule score 0.30

- `[46]` **dress** — dark green wrap-style dress <img src="../data/final/item_046.jpg" width="80" alt="item 46">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.70, colour harmony +1.00
- **Why:** Formal for gala dinner. Mild conditions at 24C feels-like. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.70, colour harmony +1.00.
- **Outfit item IDs:** `[46, 29, 57]`

## 16. Errands · casual · weather unknown

- **Event:** grocery shopping · occasion `errands` · dress code `casual` · start 09:00 · 2h · indoor market, short outdoor walk
- **Weather:** unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `none`
- **Candidate shortlist:** 24 of 744 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 16.1 White blouse + denim skirt — rule score 1.72

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[63]` **bottom** — denim skirt <img src="../data/final/item_063.jpg" width="80" alt="item 63">
- `[28]` **shoes** — pink flat sandals <img src="../data/final/item_028.jpg" width="80" alt="item 28">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35
- **Why:** Casual for grocery shopping. Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. Flat sandals: synthetic, not water-resistant shoes. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35.
- **Outfit item IDs:** `[48, 63, 28]`

### 16.2 Cream knit top + red skirt — rule score 2.07

- `[49]` **top** — cream knit top <img src="../data/final/item_049.jpg" width="80" alt="item 49">
- `[11]` **bottom** — red skirt <img src="../data/final/item_011.jpg" width="80" alt="item 11">
- `[30]` **shoes** — white and navy sneakers <img src="../data/final/item_030.jpg" width="80" alt="item 30">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35, walking footwear +0.35
- **Why:** Casual for grocery shopping. Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, movement +0.35, walking footwear +0.35.
- **Outfit item IDs:** `[49, 11, 30]`

### 16.3 Brown button-up shirt + black jeans — rule score 1.92

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[35]` **bottom** — black jeans <img src="../data/final/item_035.jpg" width="80" alt="item 35">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, movement +0.20, walking footwear +0.35
- **Why:** Casual for grocery shopping. Weather was not provided, so ranking uses assumed mild/dry defaults (25C feels-like, 0% rain) and is not weather-informed. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, movement +0.20, walking footwear +0.35.
- **Outfit item IDs:** `[19, 35, 31]`

## 17. Church mass · semi-formal · Sunday morning

- **Event:** church mass · occasion `worship` · dress code `semi-formal` · start 09:00 · 2h · indoor church, short outdoor walk
- **Weather:** feels 31°C, rain 25%, range 27–32°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 17.1 Cream camisole + maroon skirt — rule score 1.78

- `[60]` **top** — cream camisole <img src="../data/final/item_060.jpg" width="80" alt="item 60">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.25
- **Why:** Semi-formal for church mass. Breathable core layers suit 31C feels-like. 25% rain with short outdoor walk exposure gives 12% effective risk, penalizing non-water-resistant shoes. 25% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.37, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.25.
- **Outfit item IDs:** `[60, 44, 29, 66]`

### 17.2 White blouse + beige trousers — rule score 1.92

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[36]` **bottom** — beige trousers <img src="../data/final/item_036.jpg" width="80" alt="item 36">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, rain exposure -0.25
- **Why:** Semi-formal for church mass. Breathable core layers suit 31C feels-like. 25% rain with short outdoor walk exposure gives 12% effective risk, penalizing non-water-resistant shoes. 25% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +1.00, rain exposure -0.25.
- **Outfit item IDs:** `[48, 36, 29, 67]`

### 17.3 White camisole + brown trousers — rule score 1.50

- `[59]` **top** — white camisole <img src="../data/final/item_059.jpg" width="80" alt="item 59">
- `[07]` **bottom** — brown trousers <img src="../data/final/item_007.jpg" width="80" alt="item 7">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.70, colour harmony +1.00, height line +0.20, heat comfort +1.00
- **Why:** Semi-formal for church mass. Breathable core layers suit 31C feels-like. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.70, colour harmony +1.00, height line +0.20, heat comfort +1.00.
- **Outfit item IDs:** `[59, 7, 31, 66]`

## 18. Night out · smart casual · evening

- **Event:** night out · occasion `night out` · dress code `smart casual` · start 21:00 · 4h · indoor bar, short outdoor walk
- **Weather:** feels 26°C, rain 15%, range 23–28°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 18.1 Navy button-up shirt + white trousers — rule score 1.33

- `[21]` **top** — navy button-up shirt <img src="../data/final/item_021.jpg" width="80" alt="item 21">
- `[04]` **bottom** — white trousers <img src="../data/final/item_004.jpg" width="80" alt="item 4">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.10
- **Why:** Smart casual for night out. Breathable core layers suit 26C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60, heat comfort +0.10.
- **Outfit item IDs:** `[21, 4, 31, 69, 67, 68]`

### 18.2 Green button-up shirt + black trousers — rule score 1.52

- `[23]` **top** — green button-up shirt <img src="../data/final/item_023.jpg" width="80" alt="item 23">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.15
- **Why:** Smart casual for night out. Breathable core layers suit 26C feels-like. 15% rain with short outdoor walk exposure gives 8% effective risk, penalizing non-water-resistant shoes. 15% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, heat comfort +0.10, rain exposure -0.15.
- **Outfit item IDs:** `[23, 5, 29, 70, 68, 57]`

### 18.3 Beige button-up shirt + brown trousers — rule score 1.18

- `[26]` **top** — beige button-up shirt <img src="../data/final/item_026.jpg" width="80" alt="item 26">
- `[07]` **bottom** — brown trousers <img src="../data/final/item_007.jpg" width="80" alt="item 7">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35
- **Why:** Smart casual for night out. Breathable core layers suit 26C feels-like. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.37, colour harmony +1.00, height line +0.20, heat comfort +0.35.
- **Outfit item IDs:** `[26, 7, 31, 69, 66, 68]`

## 19. Birthday party · smart casual · indoor evening

- **Event:** birthday party · occasion `celebration` · dress code `smart casual` · start 18:00 · 4h · indoor venue
- **Weather:** feels 27°C, rain 10%, range 24–29°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `any`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 19.1 Light Blue button-up shirt + brown trousers — rule score 1.47

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[02]` **bottom** — brown trousers <img src="../data/final/item_002.jpg" width="80" alt="item 2">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10
- **Why:** Smart casual for birthday party. Breathable core layers suit 27C feels-like. High-rise bottom lengthens the legs (height 150 cm). Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.10.
- **Outfit item IDs:** `[20, 2, 31, 67, 68, 57]`

### 19.2 Pink slip dress — rule score 1.60

- `[43]` **dress** — pink slip dress <img src="../data/final/item_043.jpg" width="80" alt="item 43">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.30, colour harmony +1.00, height line +0.40, heat comfort +0.50
- **Why:** Smart casual for birthday party. Breathable core layers suit 27C feels-like. Midi-length dress keeps the leg line long (height 150 cm). Score contributions: formality -0.30, colour harmony +1.00, height line +0.40, heat comfort +0.50.
- **Outfit item IDs:** `[43, 29, 69, 70, 68]`

### 19.3 Red wrap dress — rule score 1.30

- `[47]` **dress** — red wrap dress <img src="../data/final/item_047.jpg" width="80" alt="item 47">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- **Score contributions:** formality -0.20, colour harmony +1.00, heat comfort +0.50
- **Why:** Smart casual for birthday party. Breathable core layers suit 27C feels-like. Score contributions: formality -0.20, colour harmony +1.00, heat comfort +0.50.
- **Outfit item IDs:** `[47, 29, 69, 66, 68]`

## 20. Travel day · smart casual · long day

- **Event:** travel day · occasion `travel` · dress code `smart casual` · start 06:00 · 12h · indoor airport, short outdoor transfer
- **Weather:** feels 29°C, rain 40%, range 25–31°C
- **Colour restrictions:** avoid `none` (soft); prefer `none` · accessories `minimal`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** limited checks passed (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 20.1 White blouse + brown trousers — rule score 1.87

- `[48]` **top** — white blouse <img src="../data/final/item_048.jpg" width="80" alt="item 48">
- `[02]` **bottom** — brown trousers <img src="../data/final/item_002.jpg" width="80" alt="item 2">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[70]` **accessory** — gold necklace <img src="../data/final/item_070.jpg" width="80" alt="item 70">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.50
- **Why:** Smart casual for travel day. Breathable core layers suit 29C feels-like. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.03, colour harmony +1.00, height line +0.40, heat comfort +0.50.
- **Outfit item IDs:** `[48, 2, 31, 70]`

### 20.2 Black camisole + maroon skirt — rule score 1.63

- `[64]` **top** — black camisole <img src="../data/final/item_064.jpg" width="80" alt="item 64">
- `[44]` **bottom** — maroon skirt <img src="../data/final/item_044.jpg" width="80" alt="item 44">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.40
- **Why:** Smart casual for travel day. Breathable core layers suit 29C feels-like. 40% rain with short outdoor walk exposure gives 20% effective risk, penalizing non-water-resistant shoes. 40% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Score contributions: formality -0.37, colour harmony +1.00, height line +0.40, heat comfort +1.00, rain exposure -0.40.
- **Outfit item IDs:** `[64, 44, 29, 67]`

### 20.3 Cream blouse + brown trousers — rule score 1.47

- `[13]` **top** — cream blouse <img src="../data/final/item_013.jpg" width="80" alt="item 13">
- `[07]` **bottom** — brown trousers <img src="../data/final/item_007.jpg" width="80" alt="item 7">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +0.70, rain exposure -0.40
- **Why:** Smart casual for travel day. Breathable core layers suit 29C feels-like. 40% rain with short outdoor walk exposure gives 20% effective risk, penalizing non-water-resistant shoes. Roll the sleeves up outdoors. 40% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. Ankle-length bottom keeps the leg line unbroken. Score contributions: formality -0.03, colour harmony +1.00, height line +0.20, heat comfort +0.70, rain exposure -0.40.
- **Outfit item IDs:** `[13, 7, 29, 66]`

## 21. Dinner date · smart casual · rainy evening

- **Event:** dinner date · occasion `date` · dress code `smart casual` · start 20:00 · 3h · indoor restaurant, short outdoor walk
- **Weather:** feels 24°C, rain 60%, range 21–26°C
- **Colour restrictions:** avoid `none` (soft); prefer `dress, skirt` · accessories `any`
- **Candidate shortlist:** 24 of 670 valid candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at 24; not every valid outfit)
- **Limited validation:** 1 outfit(s) with limited-check problems (validation scope: outfit structure, dress-code formality, rain-safe shoes, reasoning item references)

### 21.1 Light Blue button-up shirt + black paperbag trousers — rule score 1.57

- `[20]` **top** — light blue button-up shirt <img src="../data/final/item_020.jpg" width="80" alt="item 20">
- `[08]` **bottom** — black paperbag trousers <img src="../data/final/item_008.jpg" width="80" alt="item 8">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for dinner date. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[20, 8, 31, 57, 69, 67]`

### 21.2 Red waistcoat + navy dress trousers — rule score 0.97

- `[12]` **top** — red waistcoat <img src="../data/final/item_012.jpg" width="80" alt="item 12">
- `[24]` **bottom** — navy dress trousers <img src="../data/final/item_024.jpg" width="80" alt="item 24">
- `[29]` **shoes** — black slingback flats <img src="../data/final/item_029.jpg" width="80" alt="item 29">
- `[67]` **accessory** — gold necklace <img src="../data/final/item_067.jpg" width="80" alt="item 67">
- `[68]` **accessory** — gold bracelet <img src="../data/final/item_068.jpg" width="80" alt="item 68">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- **Score contributions:** formality -0.03, colour harmony +1.00, height line +0.60, rain exposure -0.60
- **Why:** Smart casual for dinner date. Mild conditions at 24C feels-like. 60% rain with short outdoor walk exposure gives 30% effective risk, penalizing non-water-resistant shoes. 60% rain chance with short outdoor walk exposure: non-water-resistant shoes are penalized, not rejected. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.03, colour harmony +1.00, height line +0.60, rain exposure -0.60.
- **Flags:** validation: non-water-resistant shoes with high rain chance
- **Outfit item IDs:** `[12, 24, 29, 67, 68, 57]`

### 21.3 Brown button-up shirt + black trousers — rule score 1.23

- `[19]` **top** — brown button-up shirt <img src="../data/final/item_019.jpg" width="80" alt="item 19">
- `[05]` **bottom** — black trousers <img src="../data/final/item_005.jpg" width="80" alt="item 5">
- `[31]` **shoes** — beige and maroon mary jane flats <img src="../data/final/item_031.jpg" width="80" alt="item 31">
- `[57]` **accessory** — black belt <img src="../data/final/item_057.jpg" width="80" alt="item 57">
- `[69]` **accessory** — gold hoop earrings <img src="../data/final/item_069.jpg" width="80" alt="item 69">
- `[66]` **accessory** — pink necklace <img src="../data/final/item_066.jpg" width="80" alt="item 66">
- **Score contributions:** formality -0.37, colour harmony +1.00, height line +0.60
- **Why:** Smart casual for dinner date. Mild conditions at 24C feels-like. High-rise bottom lengthens the legs (height 150 cm). Ankle-length bottom keeps the leg line unbroken. Belt defines the waist, which suits a rectangle shape. Score contributions: formality -0.37, colour harmony +1.00, height line +0.60.
- **Outfit item IDs:** `[19, 5, 31, 57, 69, 66]`

## Item numbering

The numbers used in this report match `data/final/item_XXX.jpg` and the `id` field in `data/wardrobe.json`. ID `14` was the removed duplicate blouse, so numbering jumps from 13 to 15.

| ID | Image | Category | Item | Fabric | Formality | Details |
|---:|---|---|---|---|---:|---|
| 1 | `item_001.jpg` | bottom | beige trousers | polyester | 4 | length: full, rise: mid |
| 2 | `item_002.jpg` | bottom | brown trousers | polyester | 4 | length: full, rise: high |
| 3 | `item_003.jpg` | bottom | maroon dress trousers | polyester | 4 | length: full, rise: mid |
| 4 | `item_004.jpg` | bottom | white trousers | polyester | 4 | length: ankle, rise: high |
| 5 | `item_005.jpg` | bottom | black trousers | polyester | 4 | length: ankle, rise: high |
| 6 | `item_006.jpg` | bottom | beige flared trousers | polyester | 4 | length: full, rise: mid |
| 7 | `item_007.jpg` | bottom | brown trousers | linen | 4 | length: ankle, rise: mid |
| 8 | `item_008.jpg` | bottom | black paperbag trousers | polyester | 4 | length: ankle, rise: high |
| 9 | `item_009.jpg` | top | white t-shirt | cotton | 1 | length: hip, sleeve length: short, neckline: crew |
| 10 | `item_010.jpg` | top | cream tunic t-shirt | cotton | 2 | length: tunic, sleeve length: short, neckline: crew |
| 11 | `item_011.jpg` | bottom | red skirt | polyester | 4 | length: short, rise: high |
| 12 | `item_012.jpg` | top | red waistcoat | polyester | 3 | length: hip, sleeve length: sleeveless, neckline: v-neck |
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
| 30 | `item_030.jpg` | shoes | white and navy sneakers | synthetic | 2 | heel height: flat, not water-resistant |
| 31 | `item_031.jpg` | shoes | beige and maroon mary jane flats | leather | 3 | heel height: flat, water-resistant |
| 32 | `item_032.jpg` | bottom | pink wide-leg jeans | denim | 2 | length: full, rise: high |
| 33 | `item_033.jpg` | accessory | pink baseball cap | cotton | 1 | — |
| 34 | `item_034.jpg` | top | cream long-sleeve top | cotton | 2 | length: hip, sleeve length: long, neckline: crew |
| 35 | `item_035.jpg` | bottom | black jeans | denim | 2 | length: full, rise: high |
| 36 | `item_036.jpg` | bottom | beige trousers | linen | 3 | length: ankle, rise: mid |
| 37 | `item_037.jpg` | bottom | magenta and black skinny trousers | cotton blend | 2 | length: full, rise: mid |
| 38 | `item_038.jpg` | bottom | light blue jeans | denim | 2 | length: ankle, rise: high |
| 39 | `item_039.jpg` | dress | red romper | viscose | 3 | length: short, sleeve length: short, neckline: v-neck |
| 40 | `item_040.jpg` | top | pink button-up shirt | cotton | 3 | length: hip, sleeve length: long, neckline: collar |
| 41 | `item_041.jpg` | dress | green jumpsuit | viscose | 3 | length: ankle, sleeve length: sleeveless, neckline: collar |
| 42 | `item_042.jpg` | top | cream t-shirt | cotton | 1 | length: hip, sleeve length: short, neckline: crew |
| 43 | `item_043.jpg` | dress | pink slip dress | silk | 4 | length: midi, sleeve length: sleeveless, neckline: v-neck |
| 44 | `item_044.jpg` | bottom | maroon skirt | cotton | 4 | length: short, rise: high |
| 45 | `item_045.jpg` | bottom | pink skirt | polyester | 3 | length: midi, rise: high |
| 46 | `item_046.jpg` | dress | dark green wrap-style dress | polyester | 4 | length: short, sleeve length: long, neckline: v-neck |
| 47 | `item_047.jpg` | dress | red wrap dress | viscose | 3 | length: knee, sleeve length: sleeveless, neckline: v-neck |
| 48 | `item_048.jpg` | top | white blouse | viscose | 4 | length: hip, sleeve length: short, neckline: v-neck |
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
