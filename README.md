# Your Summer Sorted

Brand asset mockup suite for a hypothetical summer drop-ship retailer selling swimwear, sunscreen, beach + lake gear, towels, and beachware. Generated 2026-05-23 as an exploration of two image-generation pipelines (Grok and Google Gemini "Nano Banana") and four aesthetic directions.

## What's in here

```
your-summer-sorted/
├── assets/                  9 PNGs — morning exploration via Grok (3 directions)
├── assets-lake/            10 PNGs — afternoon production suite via Nano Banana (chosen direction)
├── BRAND-SPEC.md            spec for the 3-direction Grok exploration
├── README-lake.md           handoff doc for production drop-in
├── compare.html             3-direction comparison gallery (open in browser)
├── gallery-lake.html        production suite gallery (open in browser)
├── generate.py              Grok exploration script
└── generate-lake.py         Nano Banana production script
```

Open `compare.html` to see the four-way exploration. Open `gallery-lake.html` to see the production suite with handoff notes.

## Chosen direction — Lake-and-pine Americana

Cabin-and-dock energy, golden hour, Pendleton-meets-Bass-Pro. Not preppy, not coastal-Hamptons.

| Role | Hex | Use |
|---|---|---|
| Primary — forest green | `#2F5740` | type, lines, logo |
| Secondary — lake blue  | `#4A7AAB` | water, blocks, links |
| Accent — sun gold      | `#E5A845` | highlights, CTA, sale tags |
| Background — birch     | `#EFEAD9` | page bg, card bg |

## Production suite (10 assets)

1. `assets-lake/01-logo-lockup-v1.png` — primary stacked lockup
2. `assets-lake/02-logo-lockup-v2.png` — horizontal lockup
3. `assets-lake/03-logo-mark.png` — favicon / avatar / app icon
4. `assets-lake/04-hero-cabin-dock.png` — primary homepage hero
5. `assets-lake/05-hero-flatlay.png` — secondary product flat-lay hero
6. `assets-lake/06-pattern-tile.png` — repeatable background pattern
7. `assets-lake/07-category-icons.png` — 6 category badges
8. `assets-lake/08-og-social-card.png` — Open Graph / Twitter card
9. `assets-lake/09-header-banner.png` — wide banner strip
10. `assets-lake/10-stamp-mark.png` — single-color packaging seal

Three assets have minor handoff fixes (caption render, aspect ratio) — see `README-lake.md` for details.

## How to regenerate

```powershell
# requires GEMINI_API_KEY env var (paid Gemini tier, ~$0.04/image)
# requires sibling sandbox at Desktop/nano-banana-playground/
python generate-lake.py
```

Total spend across the morning Grok pass + afternoon Nano Banana pass: roughly $0.80.

## License

Brand exploration / portfolio piece. Not affiliated with any actual retailer. Assets are released under CC BY 4.0 — attribute if reusing.
