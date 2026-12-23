#!/usr/bin/env python3
"""Generate a visual HTML review sheet for the local wardrobe tags.

Run from the repo root:
    ./wardrobe-mlx/bin/python scripts/tag_review.py
    ./wardrobe-mlx/bin/python scripts/tag_review.py docs/tag-review.html
"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from wardrobe.adapters.paths import FINAL_DIR, WARDROBE_FILE
from wardrobe.adapters.wardrobe_repository import JsonWardrobeRepository

FIELDS = (
    "category", "type", "color", "pattern", "fabric", "formality", "season",
    "fit", "length", "rise", "sleeve_length", "neckline", "heel_height",
    "closed", "water_resistant",
)

STYLE = """
:root { color-scheme: light; }
* { box-sizing: border-box; }
body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
       background: #f5f5f4; color: #1c1917; }
header { position: sticky; top: 0; z-index: 2; background: #fff; border-bottom: 1px solid #e7e5e4;
         padding: 14px 20px; display: flex; gap: 14px; align-items: center; flex-wrap: wrap; }
h1 { font-size: 18px; margin: 0 12px 0 0; }
#search { font-size: 15px; padding: 8px 10px; border: 1px solid #d6d3d1; border-radius: 8px;
          width: min(420px, 90vw); }
.count { color: #78716c; font-size: 13px; }
main { max-width: 980px; margin: 0 auto; padding: 18px; }
.card { background: #fff; border: 1px solid #e7e5e4; border-radius: 14px; margin: 0 0 16px;
        padding: 16px; display: grid; grid-template-columns: 260px 1fr; gap: 18px; }
.card[hidden] { display: none; }
.thumb { width: 260px; height: 260px; object-fit: contain; background: #fff;
         border: 1px solid #f0efee; border-radius: 10px; }
.title { font-size: 19px; margin: 0 0 10px; }
.id { display: inline-block; background: #1c1917; color: #fff; border-radius: 6px;
      padding: 2px 8px; font-size: 13px; margin-right: 8px; vertical-align: 2px; }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
td { padding: 4px 8px 4px 0; vertical-align: top; border-bottom: 1px solid #f5f5f4; }
td.k { width: 125px; color: #78716c; }
.empty { color: #a8a29e; }
@media (max-width: 680px) {
  .card { grid-template-columns: 1fr; }
  .thumb { width: 100%; height: 300px; }
}
"""

SCRIPT = """
const search = document.getElementById('search');
const cards = Array.from(document.querySelectorAll('.card'));
const count = document.querySelector('.count');
function apply() {
  const q = search.value.trim().toLowerCase();
  let shown = 0;
  for (const card of cards) {
    const show = !q || card.dataset.search.includes(q);
    card.hidden = !show;
    if (show) shown++;
  }
  count.textContent = shown + ' of ' + cards.length + ' items';
}
search.addEventListener('input', apply);
apply();
"""


def render(wardrobe, image_prefix):
    cards = []
    for item in sorted(wardrobe, key=lambda x: x["id"]):
        item_id = item["id"]
        title = f"{item.get('color', '')} {item.get('type', '')}".strip()
        rows = []
        for key in FIELDS:
            value = item.get(key, "")
            shown = html.escape(str(value)) if value != "" else '<span class="empty">—</span>'
            rows.append(f'<tr><td class="k">{key.replace("_", " ")}</td><td>{shown}</td></tr>')
        haystack = " ".join(str(item.get(k, "")) for k in ("id",) + FIELDS).lower()
        cards.append(f"""
<article class="card" id="item-{item_id}" data-search="{html.escape(haystack)}">
  <a href="{image_prefix}/item_{item_id:03d}.jpg" target="_blank" rel="noopener">
    <img class="thumb" src="{image_prefix}/item_{item_id:03d}.jpg" alt="item {item_id}">
  </a>
  <div>
    <h2 class="title"><span class="id">#{item_id}</span>{html.escape(title)}</h2>
    <table>{''.join(rows)}</table>
  </div>
</article>""")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wardrobe tag review</title>
<style>{STYLE}</style>
</head>
<body>
<header>
  <h1>Wardrobe tag review</h1>
  <input id="search" type="search" placeholder="Filter by id, type, color, category, fabric...">
  <span class="count"></span>
</header>
<main>{''.join(cards)}</main>
<script>{SCRIPT}</script>
</body>
</html>
"""


def main():
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs" / "tag-review.html"
    wardrobe = JsonWardrobeRepository(WARDROBE_FILE).load()
    image_prefix = Path("..") / "data" / "final"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render(wardrobe, image_prefix.as_posix()), encoding="utf-8")
    print(f"Wrote {out_path} ({len(wardrobe)} items)")


if __name__ == "__main__":
    main()
