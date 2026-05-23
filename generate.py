"""Generate 9 brand-direction mockups for 'Your Summer Sorted' in parallel."""
from __future__ import annotations
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, r"C:\Users\bnnic\OneDrive\Desktop\grok-playground")
from grok_imager import generate_image, QUALITY_MODEL

OUT = Path(__file__).resolve().parent / "assets"
OUT.mkdir(exist_ok=True)


JOBS = {
    # ---------- A. SUN-BLEACHED RETRO SURF ----------
    "A1_retro_logo": (
        "Vintage 1970s California surf-shop wordmark logo for a summer brand called "
        "'YOUR SUMMER SORTED'. Chunky condensed serif letterforms with rounded terminals, "
        "screen-printed feel, sun-faded coral and burnt-ochre ink on warm cream paper, "
        "sun-rays radiating from behind the type, slight ink texture and paper grain, "
        "centered composition on cream background, no extra text, no shading gradients, "
        "flat retro print aesthetic."
    ),
    "A2_retro_hero": (
        "Golden-hour 1970s California surf photography hero image, warm faded film grain, "
        "a vintage surfboard standing upright in warm sand, gentle wave breaking in the "
        "distance, sun flare, color palette: faded coral, burnt ochre, deep cobalt ocean, "
        "warm cream sand, cinematic wide composition with lots of sky on top for headline "
        "text overlay later, no logo, no text, no people faces close-up, dreamy nostalgic "
        "summer mood."
    ),
    "A3_retro_flatlay": (
        "Top-down flat-lay product photography on warm sand. Items: a vintage 1970s style "
        "swimsuit folded neatly, a raffia woven sun hat, retro amber-tinted aviator "
        "sunglasses, a terracotta beach towel with a sunburst stripe pattern, a small "
        "tube of sunscreen with a coral label. Warm film-grain photo aesthetic, palette "
        "coral + ochre + cobalt + cream, golden hour light, slight shadows, no text, no "
        "logo, editorial composition with breathing room."
    ),

    # ---------- B. COASTAL EDITORIAL MINIMAL ----------
    "B1_minimal_logo": (
        "Elegant editorial wordmark logo for a summer brand called 'YOUR SUMMER SORTED'. "
        "Thin uppercase modern serif typography with wide letter-spacing, deep navy ink "
        "on bone-white background, single thin horizontal navy line accent beneath the "
        "wordmark, lots of negative space, magazine cover composition, refined high-end "
        "minimalist aesthetic, no shading, no gradients, no other text, no decorative "
        "elements."
    ),
    "B2_minimal_hero": (
        "High-end editorial photography hero image: a single beige linen beach umbrella "
        "casting a long soft shadow across pristine bone-white sand, deep navy ocean "
        "horizon in the upper third, minimalist composition with vast negative space on "
        "the left for text overlay, palette strictly deep navy + sand beige + bone white, "
        "soft diffused natural light, Aesop / The Row / Goop visual language, no logo, "
        "no text, no people, no clutter, fine-art still-life mood."
    ),
    "B3_minimal_flatlay": (
        "Editorial top-down flat-lay studio photography on a bone-white linen surface. "
        "Items arranged with breathing room: a single beige linen-wrapped sunscreen "
        "bottle, a navy-and-white thin-stripe folded beach towel, a small terracotta "
        "ceramic sun-shaped tray, a sprig of dried grass. Strict palette: deep navy + "
        "sand + bone + a touch of terracotta. Soft diffused light, minimal shadows, "
        "Aesop-catalog precision, no text, no logo, no clutter, lots of negative space."
    ),

    # ---------- C. Y2K POOL-POP DOPAMINE ----------
    "C1_y2k_logo": (
        "Chunky early-2000s Y2K bubble-display wordmark logo for a summer brand called "
        "'YOUR SUMMER SORTED'. Glossy 3D inflatable letterforms, vibrant lime-green "
        "fill with hot-pink outline and cyan offset drop shadow, sparkle highlights and "
        "small water droplets around the letters, dopamine pop aesthetic, centered on a "
        "soft turquoise pool-water background, no extra text, maximalist saturated "
        "Y2K vibe."
    ),
    "C2_y2k_hero": (
        "Hyper-saturated Miami pool-party hero photograph: a neon hot-pink inflatable "
        "flamingo float drifting on bright turquoise pool water, lime slices floating "
        "nearby, sun-glittered ripples, palette lime green + hot pink + cyan + turquoise "
        "+ a splash of yellow, vibrant Y2K dopamine summer aesthetic, wide cinematic "
        "composition with breathing room on top for headline overlay later, no logo, "
        "no text, no people, joyful playful mood."
    ),
    "C3_y2k_flatlay": (
        "Top-down poolside flat-lay product photography on bright turquoise mosaic tiles. "
        "Items: a hot-pink swimsuit, cyan oversized sunglasses, a glossy hot-pink "
        "sunscreen bottle, a lime-green-and-white checkered beach towel, a slice of lime, "
        "a yellow rubber duck. Strict palette: lime + hot pink + cyan + turquoise + "
        "yellow accents. Glossy saturated dopamine aesthetic, hard sunlight, crisp "
        "shadows, no text, no logo, playful summer pop."
    ),
}


def go(name: str, prompt: str) -> tuple[str, Path | None, str | None]:
    try:
        paths = generate_image(
            prompt,
            model=QUALITY_MODEL,
            n=1,
            output_dir=OUT,
            filename_prefix=name,
        )
        return name, paths[0] if paths else None, None
    except Exception as e:
        return name, None, str(e)


if __name__ == "__main__":
    print(f"Firing {len(JOBS)} parallel image jobs at Grok quality model...")
    print(f"Output: {OUT}")
    print()

    with ThreadPoolExecutor(max_workers=9) as pool:
        futures = {pool.submit(go, n, p): n for n, p in JOBS.items()}
        for fut in as_completed(futures):
            name, path, err = fut.result()
            if err:
                print(f"  FAIL {name}: {err[:200]}")
            else:
                print(f"  OK   {name}: {path.name}")

    print()
    print("Done.")
