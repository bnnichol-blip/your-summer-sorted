# Your Summer Sorted — Brand Spec & Handoff

> Generated 2026-05-23 in the grok-playground sandbox. Three distinct direction explorations for a summer drop-ship brand selling swimwear, sunscreen, beach equipment, lake equipment, towels, and beachwear.
>
> **Handoff target:** another Claude Code window that will drop these into a live e-commerce site. Read this doc first, then look at `compare.html` to see the three directions rendered side-by-side, then pick a direction with Ben before building.

---

## How to use this package

1. **Look at `compare.html` in a browser.** It shows all three directions with full assets, palettes, and type recommendations.
2. **Ask Ben which direction (A, B, or C) is the chosen one.** Don't build for all three.
3. **Use the chosen direction's assets from `assets/` directly** for site integration.
4. **Rebuild the wordmark lockup cleanly in HTML/CSS** using the recommended typeface — DO NOT use the raster logo PNG as the final logo. See the Grok caveat below.
5. **The hero, flatlay, palette, and type recommendations are production-ready.**

---

## CRITICAL CAVEAT — Grok image gen limitations

Grok `grok-imagine-image-quality` was used to generate these mockups. Per [[grok-image-spatial-priors-override-prompt-rules]] (banked 2026-05-22, n=4 confirmed):

- Style, palette, mood, texture, and photography aesthetic → **reliable** ✅
- Wordmark spelling on logo mockups → **lucky** this time, but not reliable. All three rendered "YOUR SUMMER SORTED" correctly on the first attempt this run, but cross-check before shipping.
- Spatial composition rules → **unreliable** — Grok will follow its category prior over explicit positioning instructions.

**Therefore:** treat the `*_logo.jpeg` files as *style direction references*, not the final logo file. Recreate the final wordmark in SVG or as live HTML/CSS text using the recommended typefaces. Use the hero + flatlay images directly — they don't have the spelling failure mode.

---

## Direction A — Sun-Bleached Retro Surf

**Vibe:** 70s California, warm faded film, screen-printed feel. Polarizing in a good way. Strong personality.

**Audience fit:** people who summer at the lake, drive station wagons in their mind, want their swim trunks to feel pre-broken-in.

### Palette
| Role | Hex | Notes |
|---|---|---|
| Primary (sunburst red) | `#D9533A` | Logo + CTAs |
| Secondary (ochre) | `#C98A2B` | Accents + sunray graphics |
| Deep (cobalt) | `#1F3A5F` | Body type, footer, contrast |
| Paper (cream) | `#F3EAD8` | Page background |

### Typography
- **Display:** Cooper Std Black Italic, Recoleta Bold, or Beastly — chunky serifs with personality
- **Body:** ABC Diatype, Söhne, or Inter Tight — neutral grotesque for readability
- **Treatment:** Add subtle print-grain texture overlay on display type (CSS `mix-blend-mode: multiply` + noise SVG)

### Assets
| File | Purpose |
|---|---|
| `assets/A1_retro_logo.jpeg` | Direction reference for wordmark style. Rebuild as SVG/CSS for production. |
| `assets/A2_retro_hero.jpeg` | Homepage hero — golden hour surfboard, copy on left, CTA bottom-left |
| `assets/A3_retro_flatlay.jpeg` | Category tile / product-collection thumbnail / about-page block |

### Site language
- Headlines: warm, conversational, summer-romantic. "Summer, sorted." / "Pack light. Live loose." / "The lake is waiting."
- Section dividers: thin sunburst rays as SVG flourish
- Button style: pill-shaped, cream fill with red text, slight shadow

---

## Direction B — Coastal Editorial Minimal

**Vibe:** Aesop / The Row / Goop. Quiet, considered, premium.

**Audience fit:** linen-buyers, marble-tray people, natural-wine drinkers. Higher margin, lower volume. Brand reads boutique not bazaar.

### Palette
| Role | Hex | Notes |
|---|---|---|
| Primary (deep navy) | `#1C2E4A` | Type + buttons + footer |
| Sand | `#D8C9A8` | Section backgrounds |
| Bone (paper) | `#F1ECE2` | Page background |
| Terracotta accent | `#A45B3A` | Sale tags + hover states only |

### Typography
- **Display:** Canela, GT Sectra, Recoleta Light, or Editorial New — high-contrast serifs with stretch
- **Body:** Söhne, Founders Grotesk, or system serif — clean, lots of letter-spacing
- **Treatment:** wide tracking on uppercase headlines (e.g. `letter-spacing: 0.08em`), generous line-height

### Assets
| File | Purpose |
|---|---|
| `assets/B1_minimal_logo.jpeg` | Wordmark reference — clean, do recreate as SVG with thin horizontal accent line |
| `assets/B2_minimal_hero.jpeg` | Homepage hero — single umbrella, vast negative space on left for headline + CTA |
| `assets/B3_minimal_flatlay.jpeg` | Editorial product still-life — use for collection pages, about page, lookbook |

### Site language
- Headlines: short, declarative. "Summer." / "Considered essentials." / "For the long days."
- No exclamation marks. Ever.
- Section dividers: thin horizontal rule, 1px navy
- Button style: outlined rectangle, navy 1px border, generous padding, no rounded corners

---

## Direction C — Y2K Pool-Pop Dopamine

**Vibe:** Miami, hyper-saturated, glossy, joyful, scroll-stopping.

**Audience fit:** gen Z + younger millennials, TikTok-native shoppers, gift-buyers. Highest impulse-buy potential. Strongest paid-ad performance bet.

### Palette
| Role | Hex | Notes |
|---|---|---|
| Primary (acid lime) | `#B4E83B` | Background blocks + logo |
| Pop (hot pink) | `#FF3DA2` | Buttons + sale tags + accents |
| Cool (cyan) | `#3AD8E8` | Section backgrounds + secondary buttons |
| Highlight (yellow) | `#FFF04D` | Sparkles + badges + free-shipping bar |

### Typography
- **Display:** Migra, Migra Italic, Pangram Sans Rounded, or Druk Wide — chunky, bubbly, confident
- **Body:** ABC Diatype Rounded, Inter Rounded, or Manrope — friendly, readable, soft corners
- **Treatment:** subtle drop shadows on display type to nod at the inflatable feel; rounded corners on EVERYTHING (`border-radius: 18px+`)

### Assets
| File | Purpose |
|---|---|
| `assets/C1_y2k_logo.jpeg` | Direction reference. Final logo: rebuild as SVG with text-shadow + gradient for inflatable feel |
| `assets/C2_y2k_hero.jpeg` | Homepage hero — pink flamingo float, copy top-left or top-right, big chunky CTA |
| `assets/C3_y2k_flatlay.jpeg` | Category tile / product banner / Instagram-ad ready |

### Site language
- Headlines: playful, energetic. "Splash. Sorted." / "Sunscreen, snacks, send it." / "Pool-day starter pack."
- Emojis acceptable in product names and labels (sparingly)
- Section dividers: wavy SVG dividers, scalloped edges
- Button style: rounded pill, hot pink fill, white text, subtle drop shadow on hover

---

## Recommendation (Claude's read, not Ben's pick)

The three directions are intentionally distinct and the choice depends on **drop-ship business model + audience**:

- **If volume + paid-ad performance is the play** → **C (Y2K Pop)**. Highest scroll-stop. Easiest creative to iterate for TikTok/Reels. Lowest barrier to impulse purchase.
- **If margin + brand-builder is the play** → **B (Editorial Minimal)**. Reads boutique. Justifies premium pricing on what is otherwise commodity inventory.
- **If personality + organic word-of-mouth is the play** → **A (Retro Surf)**. Most memorable. Hardest to commoditize. Strongest "this brand has a soul" read.

Drop-ship economics typically favor C for raw conversion velocity. A or B win if Ben wants to build something that compounds beyond one summer.

---

## File inventory

```
your-summer-sorted/
├── BRAND-SPEC.md          ← this file (read first)
├── compare.html           ← visual compare page (open in browser)
├── generate.py            ← the Grok generation script (re-runnable)
└── assets/
    ├── A1_retro_logo.jpeg     ← Direction A — logo direction reference
    ├── A2_retro_hero.jpeg     ← Direction A — homepage hero (production)
    ├── A3_retro_flatlay.jpeg  ← Direction A — category/lifestyle (production)
    ├── B1_minimal_logo.jpeg   ← Direction B — logo direction reference
    ├── B2_minimal_hero.jpeg   ← Direction B — homepage hero (production)
    ├── B3_minimal_flatlay.jpeg← Direction B — category/lifestyle (production)
    ├── C1_y2k_logo.jpeg       ← Direction C — logo direction reference
    ├── C2_y2k_hero.jpeg       ← Direction C — homepage hero (production)
    └── C3_y2k_flatlay.jpeg    ← Direction C — category/lifestyle (production)
```

---

## Next steps for the receiving Claude window

1. Ask Ben which direction won.
2. Optionally regenerate 2–3 more variants of the chosen direction's logo, plus generate any missing category tiles (one per product category: swimwear / sunscreen / beach / lake / towels). Just edit `generate.py` and re-run — each image is $0.05.
3. Build the wordmark cleanly in SVG (don't use the raster JPEG as final logo asset).
4. Drop the hero + flatlay assets directly into the live site.
5. Apply the palette + typography from the chosen direction's section above.
6. Use the site-language guidance to draft homepage copy, button labels, section headers.

---

**Status:** Sandbox exploration. Not production-blocked. No live URLs yet. Cost: 9 images × $0.05 = $0.45 total.
