# wardrobe

- **Preprocess clothing photos** → `preprocess_clothes.py` (rembg cutouts + `catalog.csv`).
- **Tag wardrobe items** → `tag_catalog.py` (local MLX VLM + overrides → `wardrobe.json`).
- **Recommend outfits** → `recommend.py` (rules, optional LLM aesthetic scoring, explanations).

Local data — photos, cutouts, `final/` images, catalogs, `wardrobe.json`, caches and logs —
lives under the ignored `data/` directory and is never committed.

## Item numbering

The numbers used in recommendations and reports match `data/final/item_XXX.jpg` and the `id` field in `data/wardrobe.json`.
ID `14` was the removed duplicate blouse, so numbering jumps from 13 to 15.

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

## Architecture (hexagonal)

```
src/wardrobe/
├── domain/          # pure objects/rules: no file, network or model IO
│   ├── models.py
│   ├── colours.py
│   ├── rules.py
│   └── selection.py
├── application/     # use cases + ports
│   ├── ports.py
│   ├── recommend.py
│   └── validation.py
├── adapters/        # IO implementations
│   ├── config.py
│   ├── paths.py
│   ├── wardrobe_repository.py
│   ├── weather.py
│   ├── mlx.py
│   ├── storage.py
│   ├── catalog_tagger.py
│   ├── preprocessor.py
│   ├── single_tagger.py
│   └── finalizer.py
└── cli/             # command entry points / composition roots
```

The dependency rule points inward: `cli → application → domain`; adapters are wired in at the
CLI boundary. Root-level scripts are thin wrappers kept for backwards-compatible commands.

## Commands

```bash
# rules-only recommendations
./wardrobe-mlx/bin/python recommend.py --feels 30 --rain 0

# tag/retag images (requires ./wardrobe-mlx/serve.sh running)
./wardrobe-mlx/bin/python tag_catalog.py

# preprocess raw photos
./wardrobe-mlx/bin/python preprocess_clothes.py data/clothes/batch data/cleaned_batch

# run unit tests
./wardrobe-mlx/bin/python -m unittest discover -s tests

# generate the multi-scenario report (writes docs/scenario-report.md)
./wardrobe-mlx/bin/python scripts/scenario_report.py
```

User-editable profile/event settings: `src/wardrobe/adapters/config.py`.
Data paths: `src/wardrobe/adapters/paths.py`, with files under `data/`.
