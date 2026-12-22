# Hotel review pages: how they're built (handoff)

This is how the Paris and Versailles hotel reviews were built in December 2026. Use the same steps for new hotel pages, such as the Cotswolds.

## The scripts

| File | What it does |
|---|---|
| `build_paris_hotel.py` | `build(c)` writes `hotels/<slug>.html` from a content dict `c`, using `hotels/hotel-plaza-athenee-paris.html` as the skeleton. `add_photos(slug, name, photos, grid)` adds the swipe carousel plus a 4-photo grid. Optional keys: `city` (h1 suffix), `locality` (schema address), `region` (map config `tools/maps/regions/out-<region>.json`), `visit` (byline, e.g. `Stayed December 2026`). |
| `content/content_gc.py` | The best example. It rebuilds `hotels/airelles-versailles-le-grand-controle.html` exactly: `python3 tools/hotel_page/content/content_gc.py`. A non-Paris hotel needs its own compare block, so it swaps in `content/gc_compare_block.html` after the build. |
| `content/content_georgev.py`, `content_fouquets.py`, `content_lareserve.py`, `content_bristol_bulgari.py` | Earlier Paris examples. **These pages were edited after they were built** (byline "Stayed", descriptions, captions, Jean-Philippe's George V corrections), so re-running these scripts would undo those edits. Edit the live HTML directly instead, or update the script first. |
| `request_to_book.py [slug ...]` | Adds the closed "Request to book" form (dates, room, adults, children; "always complimentary, within 24 hours, sometimes faster") under the enquiry form on every hotel page, or only the slugs given. Re-runnable: it replaces the block between `<!--rtb:start-->` and `<!--rtb:end-->`. Room suggestions come from `ROOMS`, then the hotels.json suite ladder, then the page's own "best suite" FAQ answers; age notes come only from `AGE`. **Re-run it after any Astro rebuild or new hotel page.** |
| `build_gv_penthouse.py` | One-off builder for the George V Penthouse feature page. |
| `film_grade2.py` | Film-look regrade for exteriors: adaptive warmth based on R−B, a gamma lift toward mid-grey, an S-curve with lifted blacks and fine grain. Keith liked this look ("make it look like the Versailles photos"). |
| `shot_page.js <page> <out.png>` | Full-page Playwright screenshot with all lazy images loaded. Serves the repo as `http://swk.local/`. |
| `shot_el.js <page> <css-selector> <out.png> [width]` | Screenshot of one element. Use 390 for phone width. |

## The other site tools these rely on

- **Maps:** each region has a config in `tools/maps/regions/out-<region>.json` (hotels with lat/lng and a label, plus water, parks, roads, landmarks and areas). A water entry can take `"label": false`. A hotel page gets its map from `build()` through `c['region']`. A head-to-head gets its map from `python3 tools/maps/insert.py $PWD/tools/maps/regions/out-<region>.json`.
- **Head-to-heads:**
  1. Add the entry to `phase1/src/data/versus.json`.
  2. Add the pair to `tools/maps/vs-pages.json`.
  3. Add a stub at `phase1/src/pages/<slug>.astro`.
  4. Run `VS_TPL=hotel-de-crillon-vs-cheval-blanc-paris python3 tools/render_versus.py <slug>`.
  5. Run `tools/maps/insert.py` for the map.

  If Keith hasn't visited one of the hotels, add `<meta name="swkv-note" content="...">` after `</title>`. That replaces the "I've been to both" line, and you have to re-add it after every re-render.
- **Editorials** ("Is it worth it?" pages, best-of lists): add a `PAGE` dict in `tools/editorials/<name>.py`, then run `python3 tools/build_editorials.py`. Afterwards run `git checkout best-beachfront-hotels-greece.html`, because that file churns on every build.
- **Paris guide:**
  1. `python3 tools/paris_guide.py`
  2. `python3 tools/faqtidy.py`
  3. `python3 tools/build_editorials.py`
  4. `python3 tools/paris_compare_links.py` refreshes the "Compare" rows on the Paris hotel pages.
- **Registering a new page:** add it to `sitemap.xml`, and add cards to `hotel-guides.html`, `featured-destinations.html` and `destination-guides.html`. For the destination guides card, also update `phase1/src/pages/destination-guides.astro`.

## Publishing

1. Work on the session branch. Merge main first: `git fetch origin main && git merge FETCH_HEAD`.
2. Push the branch.
3. **Only after Keith says yes:** `git push origin HEAD:main`.
4. GitHub Pages deploys from main. Poll `gh api "repos/suiteswithkeith/suiteswithkeith/actions/runs?per_page=3"` until the run for your commit shows `completed success`.

## Keith's standing rules

- Use only Keith's own photos. People in photos are fine. Don't crop the photos he asks to keep whole.
- Give prices only as "from about $X", using a sample night through his Fora rates. Never show exact rates.
- Gmail: create drafts only, never send.
- Never publish:
  - staff names (they're fine in private emails to hotels)
  - other guests or clients
  - gossip, or competitor critiques from staff
  - commissions or advisor business
  - Keith's address or travel logistics
  - room numbers
  - anything Keith marks private
- When something is uncertain (included tours, restaurant names), hedge it on the page ("I confirm it when I book"). If Keith hasn't visited a hotel, say so clearly.
- Before publishing, check every new page in a screenshot at desktop and phone width.

## Video clips ("in motion" rows)
Keith's own short phone clips go in a row of silent looping videos via `tools/hotel_page/motion.py` (see its docstring for the ffmpeg encode). Call `motion.insert(page, clips, title, deck, after_id=... or before_id=...)`; re-running replaces the row.

## Layout v2 (December 2026): boxed details, perks box, Amex/Chase FAQ
`python3 tools/hotel_page/layout_v2.py` (safe to re-run) puts every hotel page with "The right hotel" band on one layout, styled by `/hotel-layout.css`:
- **Details + Fine Print** side by side in gold-bordered boxes (`.hr-dfp`), with the pull quote under Fine Print. Pages with an "in motion" row keep it near the top; the order is otherwise the same.
- **"The right hotel" band** (`.swk-band.v2`): pitch on the left, "Your perks at X" check-mark box on the right (stacks on phones).
- Perks that Amex Fine Hotels + Resorts / Chase The Edit don't give (guaranteed upgrades or arrival times, VIP greeters, transfers, free nights, Keith-only extras) are bolded and tagged "Not with Amex or Chase", here and in the comparison-page boxes.
- **FAQ**: "Why book X through Suites With Keith instead of Amex or Chase?" goes first in "Before you ask" and in the FAQ schema.
- Per-hotel perk changes (Dorchester Collection 8am/8pm, Canaves €50 spa credit, George V) live in `PERK_OVERRIDES` at the top of the script.
- New hotel pages: build as before, then run the script.

## Header v2 + "Ready to book?" (December 22, 2026)
`python3 tools/hotel_page/header_v2.py` (safe to re-run) puts every hotel page on the current header ("Keith's review" label, city on its own line, verdict under the headline, slideshow arrows in the caption row) and makes the booking form the page's main form instead of "When are you thinking?". Run it LAST, after `build_cn_front.py --live`, `layout_v2.py` and `request_to_book.py`. Comparison pages are not touched.

`python3 tools/hotel_page/dark_booking.py` (safe to re-run) then puts that form on the black panel (`/rb-dark.css`). Run it after `header_v2.py`. The client portal card was taken off hotel pages in Dec 2026; the portal link stays in the footer.
