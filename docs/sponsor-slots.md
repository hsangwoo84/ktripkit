# Sponsor slots (local advertising)

K-TripKit keeps a place for clearly-labelled local partners without changing the
factual route content. **Nothing renders while every entry has `enabled: false`.**
There is no placeholder, empty box or hidden markup on the live pages.

## Where the schema lives

- `src/data.py` → `SPONSORS` (Python source of truth).
- Built site → `/data/courses.json` contains the courses plus only the **enabled**
  sponsors, so disabled drafts never ship to the browser.

Each entry:

```json
{
  "id": "example-seoul-food",
  "enabled": false,
  "badge": "Partner Pick",
  "region": "seoul",          // seoul | busan | jeju | gyeongju
  "theme": "food",            // kpop | food | palace | shopping
  "placement": "mid",         // mid (after 2nd stop) | end (after route)
  "url": "https://example.com/partner",
  "title":   {"en": "...", "ja": "...", "zh-tw": "...", "zh-cn": "..."},
  "benefit": {"en": "...", "ja": "...", "zh-tw": "...", "zh-cn": "..."}
}
```

## How to add a local advertiser

1. Confirm the partner, the offer, the landing URL, and the exact wording in all
   four languages (or at least the languages you will display).
2. Add an entry to `SPONSORS` with `enabled: false` and review it on a preview build.
3. Set `enabled: true` only when the copy is final and the link is live.
4. Run `python3 tools/build.py` and `python3 tests/verify_site.py`.
5. Check the rendered card: badge, "Sponsored" label, `rel="sponsored noopener"`,
   `target="_blank"`. It must sit after the second stop (`mid`) or after the route (`end`).

## Policy rules built into the renderer

- The card is always visually distinct and carries a **Sponsored** label.
- Links use `rel="sponsored noopener"` (Google's paid-link guidance) and open in a new tab.
- The card never changes the route order, station names, travel times or prices.
- No sponsor is placed inside a tool result or a calculator output.
- No sponsor is shown when the match is empty — the layout collapses cleanly.
- Keep one sponsor per course maximum; two looks like a directory and hurts trust.

## Future slots

The same pattern can be added to venues (`region` + `venue id`) and guides
(`guide slug`) by extending `SPONSORS` with a `slot` field and adding a matching
`sponsors_for_*` helper. Do not render an empty container in anticipation.
