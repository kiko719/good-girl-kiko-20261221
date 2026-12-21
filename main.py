#!/usr/bin/env python3
"""Good Girl inspired-by kitchen perfumery recipe, at most 1000 characters."""

import os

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
MAX_CHARS = 1000


def validate(text):
    assert text == text.strip()
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in text, note
    assert "patch-test" in text and "14 days" in text
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    return len(text)


def main():
    validate(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
