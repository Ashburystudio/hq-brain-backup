# Power-map JSON schema (`06-powermap.json`)

```json
{
  "title": "Porsche vs Volkswagen",
  "canvas": {"w": 1920, "h": 1080},
  "palette": {
    "background": "#F4EFE6", "ink": "#1E1E24", "accent": "#E4572E",
    "ownership": "#1E1E24", "board": "#3A6EA5", "money": "#2E8B57", "control": "#8E44AD",
    "muted": "#B8B2A7"
  },
  "font": "bible/fonts/Inter-SemiBold.ttf",
  "nodes": [
    {"id": "P01", "label": "Porsche SE", "type": "company", "x": 0.30, "y": 0.45},
    {"id": "P02", "label": "Volkswagen", "type": "company", "x": 0.70, "y": 0.45},
    {"id": "P03", "label": "Porsche & Piëch families", "type": "family", "x": 0.30, "y": 0.15},
    {"id": "P04", "label": "Short sellers", "type": "fund", "x": 0.70, "y": 0.82},
    {"id": "P05", "label": "Lower Saxony", "type": "regulator", "x": 0.88, "y": 0.18, "icon": "bible/characters/state-icon.png"}
  ],
  "states": [
    {"id": "state-01", "block": "B03", "caption": "Early 2008",
     "show": ["P01", "P02", "P03"],
     "edges": [
       {"from": "P03", "to": "P01", "type": "control", "label": "family control", "fact": "F010"},
       {"from": "P01", "to": "P02", "type": "ownership", "label": "31%", "fact": "F012"}
     ],
     "highlight": ["P01"]}
  ]
}
```

- **Coordinates** are fractions of the canvas (0–1), centre of the node. Keep nodes ≥ 0.12 apart and inside 0.06–0.94 horizontally, 0.10–0.86 vertically (the caption and legend live outside that).
- **Node types and shapes:** company = rounded rectangle · family = double circle · person = circle (use the character's head icon if `icon` is given) · fund = hexagon · regulator = square · bank = diamond.
- **Edge types and styles:** ownership = solid arrow · board = dashed · money = dotted with arrow · control = thick double line.
- **Each state is complete** (it lists every node and edge visible), not a diff. The renderer works out what changed from the previous state and draws new or changed edges and highlighted nodes in the accent colour; edges that disappeared are not drawn.
- **`fact`** on every edge is required in practice: the renderer warns if missing, and QA fails a map line with no fact.
- Labels: ≤ 24 characters per node, ≤ 16 per edge. Numbers use the "say it as" form from the fact sheet.
