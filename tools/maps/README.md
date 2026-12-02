# Comparison-page maps

Hand-sketched "Where they sit" maps on every hotel comparison page.

- `regions/out-*.json`: one config per region (hotel pins, rivers, parks, roads, landmarks, areas; `coast` holds clipped GSHHS full-resolution shorelines).
- `vs-pages.json`: comparison page -> [hotel A, hotel B].
- `render.py`: draws the SVG (landscape 1000x620 and a portrait phone version).
- `insert.py`: inserts/refreshes the `#where-map` section before the verdict band on each page. Run after rebuilding comparison pages:
  `python3 tools/maps/insert.py tools/maps/regions/out-cyclades.json tools/maps/regions/out-london.json ...` (cyclades first so single-region maps win).
- `coast.py`: re-clips shorelines from basemap-data-hires (`pip download basemap-data-hires`), needs shapely.

Note: insert.py/render.py contain scratch paths from the session that built them; adjust `R`, `PAGES` and `NE` paths if rerunning elsewhere.
