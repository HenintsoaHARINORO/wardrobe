# Architecture

This project follows a hexagonal (ports and adapters) layout.

## Layers

### Domain — `src/wardrobe/domain/`
Pure Python, no IO dependencies.
- `models.py` — item/outfit display helpers (`describe`, `label`, `is_dress`, `make_name`, `outfit_key`).
- `colours.py` — colour vocabulary and families.
- `rules.py` — hard rules and rule scoring (`item_reason`, `combo_reason`, `rule_score`).
- `selection.py` — accessory selection and diverse outfit picking.

### Application — `src/wardrobe/application/`
Use cases and ports; depends only on domain and abstract protocols.
- `ports.py` — protocols for wardrobe repository, weather provider, LLM client, caches and run log.
- `recommend.py` — `RecommendationService`: candidate pool, aesthetic scoring, explanations, logging.
- `validation.py` — direct-LLM prompt and outfit validation.

### Adapters — `src/wardrobe/adapters/`
Concrete IO implementations injected into the application.
- `config.py` — user profile and event settings.
- `paths.py` — centralized local data paths (`data/`).
- `wardrobe_repository.py` — JSON wardrobe loader.
- `weather.py` — Open-Meteo forecast provider.
- `mlx.py` — local MLX chat-completions client.
- `storage.py` — JSON/JSONL caches and run log.
- `catalog_tagger.py`, `preprocessor.py`, `single_tagger.py`, `finalizer.py` — image/catalog workflows.

### CLI — `src/wardrobe/cli/`
Composition roots that wire adapters into the application and present results.
Root-level scripts (`recommend.py`, `tag_catalog.py`, `preprocess_clothes.py`, etc.) are thin wrappers.

## Data boundary

All generated/local data (raw photos, cutouts, `final/`, `wardrobe.json`, caches, logs) is under
`data/` and ignored by git. Only code and documentation are tracked.
