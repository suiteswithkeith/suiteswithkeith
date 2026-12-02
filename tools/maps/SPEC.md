# Map region config spec

We draw small hand-sketched illustrated maps (cream paper, watercolor water, sketchy roads, tiny landmark icons, two numbered hotel pins) for hotel comparison pages on suiteswithkeith.com. A renderer projects real lat/lng onto the drawing, so everything must be real coordinates (WGS84, decimal degrees, at least 4 decimals). The drawing is stylized, but positions must be right: a hotel pin on the wrong side of a river or road is a serious error.

Write ONE JSON file per region you are given, in this shape:

```json
{
  "region": "rome",
  "title_hint": "Rome's historic center",
  "mode": "walk",            // "walk" in cities, "drive" for valleys/islands, "boat" only where hotels are linked by water taxi (Venice Giudecca)
  "hotels": { "<slug>": {"lat": 41.9, "lng": 12.47, "label": "Hotel de Russie", "source": "url or 'knowledge'"} },
  "water": [
     {"name": "Tiber", "kind": "river", "width_m": 100, "line": [[lat,lng], ...]},
     {"name": "Lake Como", "kind": "lake", "polygon": [[lat,lng], ...]},
     {"name": "Aegean Sea", "kind": "sea_label", "lat": 0, "lng": 0}
  ],
  "parks":  [ {"name": "Villa Borghese", "polygon": [[lat,lng], ...]} ],
  "roads":  [ {"name": "Via del Corso", "line": [[lat,lng], ...], "label": true, "major": true} ],
  "landmarks": [ {"name": "Pantheon", "lat": 0, "lng": 0, "icon": "dome", "importance": 1} ],
  "areas": [ {"name": "Monti", "lat": 0, "lng": 0} ]
}
```

Rules
- `hotels`: every hotel slug in your input file. If `known_coords` is given, keep it unless clearly wrong (then say why in a top-level `"notes"` field). Otherwise find the hotel's real coordinates (Wikipedia / official address + your knowledge). Use the hotel building itself, not the town center.
- `water`: rivers as center lines with 8 to 25 points that follow the real course (use bridge positions as anchor points); canals/narrow channels as rivers with smaller width_m. For lakes and sea coasts in Lake Como, Santorini, Mykonos, Amalfi, Crete, Athens Riviera, Kea, Paros: DO NOT trace coastlines; the renderer has Natural Earth coastlines. Just add `sea_label` points for naming water (e.g. "Caldera", "Aegean Sea", "Lake Como"). Venice is the exception: trace the Grand Canal and the Giudecca Canal as rivers, and give simple polygons for Giudecca island and San Giorgio Maggiore (the renderer draws everything else as lagoon/land from the canals).
- `parks`: only notable ones visible at the scale of the hotels (4 to 10 points each).
- `roads`: the few main streets/roads that orient a visitor (cities: 5 to 12; valleys/islands: the main roads only). 3 to 12 points each, following the real path.
- `landmarks`: 10 to 25 per region, the things a guest would actually walk or drive to (monuments, piazzas, churches, beaches, vineyards/wineries, towns, viewpoints, harbors). `icon` must be one of: church, dome, column, arch, tower, museum, fountain, steps, bridge, wheel, palace, theater, market, vineyard, beach, harbor, windmill, mountain, castle, ruin, garden, monument, village, viewpoint, shop, lighthouse. `importance` 1 = always show, 2 = show if room, 3 = minor.
- `areas`: neighborhood or village names to print in spaced capitals (4 to 10).
- Coordinates must be real. Prefer your knowledge plus targeted web searches; keep web searches to about 25 total (they are rate limited and shared). Do not invent anything you are unsure of; leave it out instead.
- Valid JSON only (no comments) in the output file.
