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
         padding: 12px 20px; display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
h1 { font-size: 18px; margin: 0 12px 0 0; }
#search { font-size: 15px; padding: 8px 10px; border: 1px solid #d6d3d1; border-radius: 8px;
          width: min(360px, 90vw); }
.count, .progress { color: #78716c; font-size: 13px; }
button { font-size: 13px; padding: 7px 10px; border: 1px solid #d6d3d1; border-radius: 8px;
         background: #fafaf9; cursor: pointer; }
button:hover { background: #f5f5f4; }
main { max-width: 980px; margin: 0 auto; padding: 18px; }
.card { background: #fff; border: 1px solid #e7e5e4; border-left: 5px solid #d6d3d1;
        border-radius: 14px; margin: 0 0 16px; padding: 16px; display: grid;
        grid-template-columns: 260px 1fr; gap: 18px; }
.card.correct { border-color: #16a34a; border-left-color: #16a34a; background: #f0fdf4; }
.card.needs-fix { border-color: #dc2626; border-left-color: #dc2626; background: #fef2f2; }
.card[hidden] { display: none; }
.thumb { width: 260px; height: 260px; object-fit: contain; background: #fff;
         border: 1px solid #f0efee; border-radius: 10px; }
.card-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px;
             margin-bottom: 6px; }
.title { font-size: 19px; margin: 0; }
.id { display: inline-block; background: #1c1917; color: #fff; border-radius: 6px;
      padding: 2px 8px; font-size: 13px; margin-right: 8px; vertical-align: 2px; }
.tick { display: inline-flex; align-items: center; gap: 7px; font-size: 14px; font-weight: 600;
        cursor: pointer; padding: 6px 10px; border: 1px solid #d6d3d1; border-radius: 8px;
        background: #fff; white-space: nowrap; user-select: none; }
.tick input { width: 18px; height: 18px; accent-color: #16a34a; cursor: pointer; }
.card.correct .tick { border-color: #16a34a; color: #166534; }
.status { font-size: 13px; color: #78716c; margin: 0 0 10px; }
.card.correct .status { color: #166534; font-weight: 600; }
.card.needs-fix .status { color: #b91c1c; font-weight: 600; }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
td { padding: 4px 8px 4px 0; vertical-align: top; border-bottom: 1px solid #f5f5f4; }
td.k { width: 125px; color: #78716c; }
.empty { color: #a8a29e; }
.note-label { display: block; margin-top: 10px; font-size: 13px; color: #57534e; font-weight: 600; }
.note { display: block; width: 100%; margin-top: 5px; padding: 8px; font: inherit;
        border: 1px solid #d6d3d1; border-radius: 8px; resize: vertical; min-height: 48px; }
@media (max-width: 680px) {
  .card { grid-template-columns: 1fr; }
  .thumb { width: 100%; height: 300px; }
}
"""

SCRIPT = """
const STORAGE_KEY = 'wardrobe-tag-review-v2';
const cards = Array.from(document.querySelectorAll('.card'));
const search = document.getElementById('search');
const count = document.querySelector('.count');
const progress = document.getElementById('progress');
const exportBox = document.getElementById('export-box');

function loadState() {
  try { return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}'); }
  catch (e) { return {}; }
}
function saveState(state) {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {}
}
let state = loadState();

function cardState(card) {
  const id = card.dataset.id;
  const correct = card.querySelector('.correct').checked;
  const note = card.querySelector('.note').value.trim();
  return { id: Number(id), correct, note };
}

function updateCard(card, persist) {
  const s = cardState(card);
  card.classList.toggle('correct', s.correct);
  card.classList.toggle('needs-fix', !s.correct && s.note.length > 0);
  const status = card.querySelector('.status');
  if (s.correct) {
    status.textContent = '✓ True — tags confirmed';
  } else if (s.note) {
    status.textContent = '✗ Not true — correction noted';
  } else {
    status.textContent = 'Not ticked yet';
  }
  if (persist) {
    if (s.correct || s.note) state[String(s.id)] = { correct: s.correct, note: s.note };
    else delete state[String(s.id)];
    saveState(state);
  }
  updateProgress();
}

function updateProgress() {
  const all = cards.map(cardState);
  const correct = all.filter(x => x.correct).length;
  const noted = all.filter(x => !x.correct && x.note).length;
  const unticked = all.length - correct - noted;
  progress.textContent = `✓ ${correct} correct · ✗ ${noted} with notes · ${unticked} unticked`;
}

function applySearch() {
  const q = search.value.trim().toLowerCase();
  let shown = 0;
  for (const card of cards) {
    const show = !q || card.dataset.search.includes(q);
    card.hidden = !show;
    if (show) shown++;
  }
  count.textContent = shown + ' of ' + cards.length + ' items';
}

for (const card of cards) {
  const id = card.dataset.id;
  const saved = state[id];
  const cb = card.querySelector('.correct');
  const note = card.querySelector('.note');
  if (saved) {
    cb.checked = !!saved.correct;
    note.value = saved.note || '';
  }
  cb.addEventListener('change', () => updateCard(card, true));
  note.addEventListener('input', () => updateCard(card, true));
  updateCard(card, false);
}

search.addEventListener('input', applySearch);
applySearch();

function reviewPayload() {
  return {
    reviewedAt: new Date().toISOString(),
    items: cards.map(card => {
      const s = cardState(card);
      const title = card.querySelector('.title').textContent.trim();
      return { ...s, title };
    }).filter(x => x.correct || x.note),
  };
}

document.getElementById('copy').addEventListener('click', async () => {
  const text = JSON.stringify(reviewPayload(), null, 2);
  exportBox.value = text;
  try {
    await navigator.clipboard.writeText(text);
    document.getElementById('copy').textContent = 'Copied!';
  } catch (e) {
    exportBox.focus(); exportBox.select();
    document.getElementById('copy').textContent = 'Select + copy below';
  }
  setTimeout(() => { document.getElementById('copy').textContent = 'Copy review JSON'; }, 1600);
});

document.getElementById('download').addEventListener('click', () => {
  const blob = new Blob([JSON.stringify(reviewPayload(), null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'tag-review.json';
  a.click();
  URL.revokeObjectURL(a.href);
});

document.getElementById('reset').addEventListener('click', () => {
  if (!confirm('Clear all ticks and notes?')) return;
  state = {};
  saveState(state);
  for (const card of cards) {
    card.querySelector('.correct').checked = false;
    card.querySelector('.note').value = '';
    updateCard(card, false);
  }
  exportBox.value = '';
});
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
<article class="card" id="item-{item_id}" data-id="{item_id}" data-search="{html.escape(haystack)}">
  <a href="{image_prefix}/item_{item_id:03d}.jpg" target="_blank" rel="noopener">
    <img class="thumb" src="{image_prefix}/item_{item_id:03d}.jpg" alt="item {item_id}">
  </a>
  <div>
    <div class="card-head">
      <h2 class="title"><span class="id">#{item_id}</span>{html.escape(title)}</h2>
      <label class="tick">
        <input type="checkbox" class="correct" data-id="{item_id}">
        <span>Correct? ✓</span>
      </label>
    </div>
    <div class="status">Not ticked yet</div>
    <table>{''.join(rows)}</table>
    <label class="note-label">Correction / note
      <textarea class="note" rows="2" placeholder="If not true, write the correct tags here (type, color, category, fabric, formality...)"></textarea>
    </label>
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
  <span class="progress" id="progress"></span>
  <button id="copy" type="button">Copy review JSON</button>
  <button id="download" type="button">Download JSON</button>
  <button id="reset" type="button">Reset ticks</button>
</header>
<main>
  <textarea id="export-box" style="width:100%;min-height:56px;margin:0 0 14px;display:block;font:12px monospace" placeholder="Copied/exported review JSON appears here if clipboard is blocked"></textarea>
  {''.join(cards)}
</main>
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
