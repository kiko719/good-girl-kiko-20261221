#!/usr/bin/env python3
"""Good Girl inspired-by kitchen perfumery entry (stdlib only)."""
import os
from pathlib import Path

TEXT = """GOOD GIRL, INSPIRED - 10 g kitchen batch (not the original)
Notes only: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla.
Weigh into a clean glass vial: almond oil 0.6 g, coffee absolute 0.4 g,
tuberose absolute 1.2 g, jasmine sambac absolute 1.0 g, tonka bean
absolute 0.8 g, cacao absolute 0.5 g, vanilla absolute 1.5 g, then
perfumer's alcohol 4.0 g (10.0 g total). This concentrate is strong:
dilute 1 part in 4 parts alcohol before wearing.
Beginner steps: warm vial in palm, swirl 30 seconds (never shake hard),
add alcohol last, cap tight, label date and grams.
Maceration/curing: rest dark and cool 14 days, swirl gently daily; use
after day 14, best at day 21 as coffee-almond softens into the florals.
Safety: patch-test one drop on inner elbow, wait 24 hours; stop if
itching or redness. Keep off broken skin, away from eyes and flame.
Inspired-by study blend only - never sell as the branded perfume."""

REQUIRED_NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
)

# Grams per ingredient in the 10 g kitchen batch; alcohol included last.
INGREDIENT_GRAMS = {
    "almond oil": 0.6,
    "coffee absolute": 0.4,
    "tuberose absolute": 1.2,
    "jasmine sambac absolute": 1.0,
    "tonka bean\nabsolute": 0.8,
    "cacao absolute": 0.5,
    "vanilla absolute": 1.5,
    "perfumer's alcohol": 4.0,
}


def validate(text):
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing required notes: {missing}")
    if "patch-test" not in lowered:
        raise ValueError("patch-test safety step is required")
    if "14 days" not in lowered:
        raise ValueError("14 days maceration/curing time is required")
    if len(text) > 1000:
        raise ValueError(f"entry exceeds 1000 chars: {len(text)}")
    total_grams = round(sum(INGREDIENT_GRAMS.values()), 10)
    if total_grams != 10.0:
        raise ValueError(f"ingredient grams must total 10.0 g, got {total_grams}")
    for ingredient, grams in INGREDIENT_GRAMS.items():
        expected = f"{ingredient} {grams:.1f} g"
        if expected not in lowered:
            raise ValueError(f"missing ingredient amount: {expected!r}")
    if "10.0 g total" not in lowered:
        raise ValueError("stated 10.0 g total is required")
    return text


def main():
    text = validate(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
