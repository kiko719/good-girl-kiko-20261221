# good-girl-kiko-20261221

[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/kiko719/good-girl-kiko-20261221/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/kiko719/good-girl-kiko-20261221/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

Recipe entry for the make.fun bounty
[Good Girl, Inspired: A Kitchen Perfumery Recipe](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13):
an inspired-by recipe of at most 1000 characters using only the public
Good Girl notes, with grams, beginner steps, curing time and patch-test
safety.

## Output

```text
GOOD GIRL, INSPIRED - 10 g kitchen batch (not the original)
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
Inspired-by study blend only - never sell as the branded perfume.
```

932 characters.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

Standard library only. `main.py` validates the notes and character limit,
then writes the recipe plus a trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## License

MIT — see [LICENSE](LICENSE).
