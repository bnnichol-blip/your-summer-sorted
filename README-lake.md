# Your Summer Sorted — Brand Asset Suite (Lake-and-pine direction)

**Drop-in package for a second Claude Code window.** Date generated: 2026-05-23. Source model: Google `gemini-2.5-flash-image` (Nano Banana) via `Desktop/nano-banana-playground/`. Total spend: ~$0.40 for 10 images.

This folder ships the production suite for the "Lake-and-pine Americana" direction chosen after a 3-direction Grok exploration (retro / coastal-minimal / Y2K) earlier the same morning — those exploration artifacts are in `assets/` and `compare.html` and can be ignored for production use.

## Brand basics

| Field | Value |
|---|---|
| Brand name | Your Summer Sorted |
| Tagline | Everything you need for summer, sorted. |
| Catalog | swimwear, sunscreen, beach equipment, lake equipment, special towels, beachware |
| Voice register | playful, slightly British, "we've got you covered" |
| Aesthetic | Lake-and-pine Americana. Cabin-and-dock energy, golden hour, Pendleton-meets-Bass-Pro. Not preppy, not coastal-Hamptons. |
| Est. line | EST. 2026 |
| Monogram | YSS |

## Palette — use these hex codes everywhere

```css
:root {
  --forest:  #2F5740;  /* primary           — type, lines, logo */
  --lake:    #4A7AAB;  /* secondary         — water, blocks, links */
  --sun:     #E5A845;  /* accent            — highlights, CTA, sale tags */
  --birch:   #EFEAD9;  /* background        — page bg, card bg */
  --ink:     #1a2a22;  /* body copy ink     — slightly warmer than pure black */
}
```

Contrast notes: forest on birch passes WCAG AA for body copy. Sun on birch fails contrast for type — only use sun for decorative accents, never for text or icons that need to be legible. Lake on birch passes for headings but not body copy.

## Type direction

- **Display / wordmark:** flowing American-summer script (the wordmark in the lockup is already baked in — use as image, don't try to recreate in webfont).
- **Headings on the site:** a confident serif. Reasonable starting points: *Cooper BT*, *Recoleta*, *Tisa*, or *Source Serif Pro* in 700.
- **Support / body:** clean humanist sans. *Inter*, *Söhne*, or *DM Sans* are safe choices.
- **Captions / small caps:** wide letter-spacing forest-green caps, used for "LAKES · COAST · SUN" and category labels.

## File inventory

All assets live in `./assets-lake/`. Open `gallery-lake.html` in a browser to see them with notes.

| File | Use | Notes |
|---|---|---|
| `01-logo-lockup-v1.png` | Primary stacked lockup. Footer, about hero, packaging | Spelled correctly. Birch background — knock out if needed. |
| `02-logo-lockup-v2.png` | Horizontal lockup. Nav bar, email signature | Spelled correctly. "EST. 2026 · GET SORTED FOR SUMMER" support line. |
| `03-logo-mark.png` | Favicon, avatar, app icon, loading state | YSS monogram inside outer ring. Crop tight + export 16/32/180/512. |
| `04-hero-cabin-dock.png` | Homepage hero | Dock + canoe + adirondack + golden hour. Room for headline overlay top half. |
| `05-hero-flatlay.png` | Shop landing / collection header | Towel + sunscreen + sunglasses + paperback + mug + pine sprig. |
| `06-pattern-tile.png` | Repeatable bg pattern | `background-repeat: repeat`. Test seam — may need 1-tile outpaint. |
| `07-category-icons.png` | Nav / category cards | ⚠ Cut each badge out, **label all six in CSS** — model dropped BEACH + ACCESSORIES captions. |
| `08-og-social-card.png` | OG / Twitter card | ⚠ Returned ~1:1, **re-render at 1200×630** by extending canvas or compositing in design tool. |
| `09-header-banner.png` | Banner strip for category / blog / email | ⚠ Returned ~1:1, **crop middle band** to 3:1 or extend left/right. |
| `10-stamp-mark.png` | Packaging, hangtags, totes, cart trust seal | Single-color forest. Inverts cleanly to white-on-forest. |

## Handoff flags for the next window

Three of the ten generations need light follow-up before they're production-ready:

1. **`07-category-icons.png`** — the model rendered BEACH and ACCESSORIES icons but dropped their text captions. Cleanest fix is to cut each circular badge out as an individual asset and label them in HTML/CSS at usage time (which is the better long-term move anyway because it lets the labels be translated, restyled, or A/B tested). Don't re-render the whole sheet — the icons themselves are usable.

2. **`08-og-social-card.png`** — Open Graph needs 1200×630. The model returned a roughly square composition. Two options: (a) open in any editor and extend the canvas left + right with `#EFEAD9` birch background until 1200×630 is hit, or (b) re-render with explicit aspect-ratio language in the prompt. Option (a) is faster and the composition is good.

3. **`09-header-banner.png`** — same shape issue, came back closer to 1:1 than 3:1. The lake panorama is beautiful, just crop to the middle band or extend the canvas with more sky / more pines on the sides.

The model also reliably honors style, palette, and typography direction, but is hit-or-miss on strict aspect ratios — banked at `memory/concepts/tool-gotchas/grok-image-spatial-priors-override-prompt-rules.md` and confirmed again here.

## Project location

Canonical home: `C:\Users\bnnic\OneDrive\Desktop\your-summer-sorted\` (sibling of The Orchestrator, not nested inside it). Originally generated in `Desktop\The Orchestrator\daily\2026-05-23 Work\your-summer-sorted\` then promoted to its own Desktop project folder the same session.

## To re-run or extend

```powershell
# Requires GEMINI_API_KEY env var or .env in the playground folder.
cd "C:\Users\bnnic\OneDrive\Desktop\your-summer-sorted"
python generate-lake.py
```

The script imports the sandbox at `Desktop/nano-banana-playground/` and writes into `./assets-lake/`. Edit the `SPECS` list to add new assets or tweak prompts. Each generation is ~$0.04.

## What's intentionally NOT in this package

- **Live HTML pages.** Drop in to the storefront separately.
- **SVG vector versions of the logo.** The PNGs are good enough for raster web use; if you need vector for print or large-scale signage, trace `03-logo-mark.png` and `10-stamp-mark.png` in Illustrator or Vectorizer.AI.
- **Product photography.** Drop-ship product photos come from the supplier feed.
- **Brand voice copy.** Tagline + category labels are seeded above; everything else stays open until the site IA is locked.
