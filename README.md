# wardrobe

- **Preprocess clothing photos** → `preprocess_clothes.py` (rembg cutouts + `catalog.csv`).
- **Tag wardrobe items** → `tag_catalog.py` (local MLX VLM + overrides → `wardrobe.json`).
- **Recommend outfits** → `recommend.py` (rules, optional LLM aesthetic scoring, explanations).

Local data — photos, cutouts, `final/` images, catalogs, `wardrobe.json`, caches and logs —
lives under the ignored `data/` directory and is never committed.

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

User-editable profile/event settings: `src/wardrobe/adapters/config.py`. Event keys include
`accessories` (`"any"`, `"minimal"` or `"none"`) and `occasion` (`"errands"` adds walking
footwear/movement scoring to heat, rain-exposure and formality scoring).
Data paths: `src/wardrobe/adapters/paths.py`, with files under `data/`.
