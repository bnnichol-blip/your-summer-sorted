"""Your Summer Sorted -- LAKE-AND-PINE AMERICANA production suite via Nano Banana.

Follow-on to the earlier 3-direction Grok exploration (retro / minimal / Y2K) in this
same folder. Ben picked a fourth direction (Lake-and-pine Americana) so this script
ships the production asset suite for that direction only.

Output: ./assets-lake/  (separate from the Grok exploration ./assets/).

Cost: 10 generations x ~$0.04 = ~$0.40 / run on paid Gemini tier.

Banked gotcha (memory/concepts/tool-gotchas/grok-image-spatial-priors-override-prompt-rules.md):
image models honor style/medium/texture rules but often ignore strict spatial-containment
rules. Text rendering is hit-or-miss across image models -- we generate two wordmark
variants so the next Claude window can pick the better lockup.
"""

from __future__ import annotations

import sys
from pathlib import Path

SANDBOX = Path(r"C:\Users\bnnic\OneDrive\Desktop\nano-banana-playground")
sys.path.insert(0, str(SANDBOX))

from nano_banana import generate_image  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets-lake"
OUT.mkdir(parents=True, exist_ok=True)


STYLE = """
BRAND: "Your Summer Sorted" -- a summer drop-ship retailer.
Catalog: swimwear, sunscreen, beach equipment, lake equipment, special towels, beachware.

AESTHETIC: Lake-and-pine Americana. Northern dock-and-cabin energy. Think Pendleton meets
Bass Pro meets a hand-painted boathouse sign at golden hour. Confident, outdoorsy, warm.
Not preppy, not coastal-Hamptons. Lakes and pines.

PALETTE -- use these EXACT hex codes and these only:
  forest green  #2F5740   (primary)
  lake blue     #4A7AAB   (secondary)
  sun gold      #E5A845   (accent / highlight)
  birch white   #EFEAD9   (background / negative space)

TYPOGRAPHY DIRECTION (when text appears in the image):
  wordmark:  flowing American summer script, like a vintage hand-painted lake-resort sign.
             Confident weight, slight brush texture.
  support:   clean small-caps serif, all uppercase, wide letter spacing, in forest green.

LINEWORK: hand-illustrated with slightly imperfect linework. Riso-print grain or
screenprint texture welcome. No photoreal renderings. No 3D. No glossy vector logos.
Print-poster sensibility throughout.
"""


def p(spec: str) -> str:
    return STYLE + "\nTASK:\n" + spec.strip()


SPECS = [
    (
        "01-logo-lockup-v1",
        """
Compose a primary brand logo lockup on a birch-white #EFEAD9 background.

Center the composition. Stack vertically:
  1. A circular badge mark, ~40% of the canvas height. Inside the circle: a half-sun
     rising over three horizontal water lines, with a single pine tree silhouette
     overlapping the right edge of the circle. Forest-green outline ring, sun-gold sun,
     lake-blue water lines, forest-green pine.
  2. Directly below the mark: the wordmark spells exactly "Your Summer Sorted" in a
     flowing hand-painted American-summer script, single line, confident brush weight,
     forest-green ink with a faint sun-gold drop-shadow offset.
  3. Beneath the script, in small forest-green serif caps with wide letter-spacing:
     "LAKES  -  COAST  -  SUN"

Hand-illustrated linework. Slight screenprint texture. No photograph. Flat layered colors.
Spell the wordmark CORRECTLY: "Your Summer Sorted". Do not abbreviate. Do not invent letters.
""",
    ),
    (
        "02-logo-lockup-v2",
        """
Compose a primary brand logo lockup on a birch-white #EFEAD9 background.

Horizontal layout:
  - Left third: a circular badge mark (sun rising over lake water with pine silhouette).
    Forest-green outline, sun-gold sun, lake-blue water.
  - Right two-thirds: the wordmark "Your Summer Sorted" in flowing hand-painted American
    summer script, stacked on two lines if needed, forest-green ink with sun-gold offset
    shadow. Beneath the script in small forest-green serif caps:
    "EST. 2026  -  GET SORTED FOR SUMMER"

Hand-illustrated, slight screenprint grain. Spell the wordmark EXACTLY: "Your Summer Sorted".
""",
    ),
    (
        "03-logo-mark",
        """
Generate the brand MARK only -- no wordmark, no text. Square composition, centered.

A circular badge: a half-sun rising over three horizontal lake-water lines, with a single
tall pine tree silhouette overlapping the right edge of the circle. Bordered by two
concentric thin forest-green outline rings (think national-park badge style).

Inside the outer ring at the bottom, very small forest-green serif caps reading "YSS".

Sun-gold sun on the horizon line. Lake-blue water lines. Forest-green pine + ring + caps.
Birch-white #EFEAD9 background. Hand-illustrated, slight screenprint texture. Crisp
circular silhouette so this works as a favicon and avatar at small sizes.
""",
    ),
    (
        "04-hero-cabin-dock",
        """
Hero key visual for a website homepage. Wide horizontal aspect, roughly 16:9.

Hand-illustrated scene: a wooden cabin dock extending into a calm lake. On the dock,
a wooden adirondack chair with a striped beach towel draped over the back, a canvas
tote of beach gear (sunscreen tube visible, a curl of swimwear, a paperback). A pine
forest edges the right side. The sun is setting -- gold light reflects off the water
in long ripples. A single canoe is tied to the dock end.

Color: forest-green pines, lake-blue water with sun-gold reflections, birch-white
clouds and sky highlights. Retro travel-poster aesthetic. No people in frame. No
visible text or logo. Screenprint texture, flat layered colors.
""",
    ),
    (
        "05-hero-flatlay",
        """
Secondary key visual: top-down flat-lay still life on a birch-white #EFEAD9 background.

Arranged across the frame, hand-illustrated in slight screenprint texture, flat colors:
  - a folded striped beach towel (lake-blue + sun-gold horizontal stripes)
  - a tube of sunscreen with a forest-green cap, no readable label text
  - a pair of vintage round sunglasses with gold rims
  - a small pine sprig laid diagonally
  - a slice of lemon
  - a paperback book closed face-down
  - a corner of a canvas tote bag
  - a small enamel mug, forest green with white interior

Composition balanced but casual. Forest-green outlined linework. No text in the image,
no logo. Wide horizontal aspect.
""",
    ),
    (
        "06-pattern-tile",
        """
A seamless repeatable pattern tile on a birch-white #EFEAD9 background.

Small icons distributed across the tile in even spacing: a pine tree silhouette, a
half-sun, three short horizontal wave lines, a canoe paddle, and a small five-point
star. All icons drawn in forest green and sun gold, alternating. Slight screenprint
texture.

Loose grid layout so the tile reads as a confident pattern at any zoom. No text.
Edges should mesh cleanly so the tile repeats both horizontally and vertically.
""",
    ),
    (
        "07-category-icons",
        """
A single composition showing six category icons arranged in a 3-by-2 grid on a
birch-white #EFEAD9 background. Each icon sits in its own circular forest-green
outlined badge, identical badge size, evenly spaced.

The six icons, left-to-right, top-to-bottom:
  1. SWIMWEAR    -- a folded swimsuit silhouette
  2. SUNSCREEN   -- a tube with a forest-green cap and a small sun shining over it
  3. BEACH       -- a beach umbrella tilted on sand
  4. LAKE        -- a canoe paddle crossed with a fishing rod
  5. TOWELS      -- a folded striped towel
  6. ACCESSORIES -- round sunglasses

Sun-gold accents inside each badge. Hand-illustrated, slight screenprint texture, flat
colors. Small forest-green serif caption beneath each badge in all-caps spelled exactly:
SWIMWEAR, SUNSCREEN, BEACH, LAKE, TOWELS, ACCESSORIES.
""",
    ),
    (
        "08-og-social-card",
        """
A social-share / Open Graph card. Roughly 1200x630 (wide) aspect ratio.

Birch-white #EFEAD9 background with a subtle screenprint texture. On the LEFT third
the circular brand badge mark (sun rising over lake water with a pine tree). On the
RIGHT two-thirds:
  - Top line in a hand-painted American summer script, forest green: "Your Summer Sorted"
  - Beneath it, in clean forest-green serif caps:
    "SWIMWEAR  -  SUN  -  LAKES  -  TOWELS"
  - Below that, in smaller forest-green serif: "Everything you need for summer, sorted."

A thin sun-gold underline runs beneath the tagline. A tiny pine sprig in the bottom-right
corner. Spell the wordmark EXACTLY: "Your Summer Sorted".
""",
    ),
    (
        "09-header-banner",
        """
A horizontal hero banner strip, very wide aspect (roughly 3:1).

Background: a hand-illustrated panoramic lake scene at golden hour. Pine forest silhouette
along the bottom edge, sun setting on the right half over lake water that occupies the
middle third, birch-white sky above. Forest greens, lake blues, sun-gold reflections.

Empty negative space in the upper-left third where website overlay text would live.
NO TEXT in the image itself -- leave that region clean. Slight screenprint texture.
Travel-poster sensibility.
""",
    ),
    (
        "10-stamp-mark",
        """
A single-color stamp version of the brand mark, designed for packaging, hangtags, and
tote bags. Square composition, centered, birch-white #EFEAD9 background.

Composition: the circular badge (sun rising over lake water with pine on the right edge)
inside two concentric thin rings. Forest-green ink ONLY -- no sun-gold, no lake-blue.
This is the one-color version. The inner badge content uses fine forest-green linework
and tight cross-hatching to suggest the sun and water.

Curving along the inside of the outer ring at the top, in small forest-green serif caps
reading "YOUR SUMMER SORTED". Along the inside at the bottom, reading "EST. 2026".
Spell those exactly.
""",
    ),
]


def main() -> None:
    n = len(SPECS)
    print(f"Your Summer Sorted (Lake-and-pine) -- {n} generations, ~${n * 0.04:.2f}\n")
    saved: list[Path] = []
    for i, (slug, spec) in enumerate(SPECS, 1):
        print(f"[{i}/{n}] {slug}")
        try:
            paths = generate_image(p(spec), output_dir=OUT, filename_prefix=slug)
            saved.extend(paths)
        except Exception as e:
            print(f"  FAILED: {e}")
            print("  continuing to next spec")
        print()
    print(f"Done. {len(saved)} image(s) saved into {OUT}")


if __name__ == "__main__":
    main()
