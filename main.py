"""Midnight pantry rescue recipe card.

Gate: /output/entry.txt, UTF-8, 1-1000 characters; the brief asks
for a 600-950 character multi-line card with ingredients, exact
ratios, a step-by-step method and one pro tip.
Judge order: practical pantry dish, specific quantities and tip,
clarity for a bleary cook, flavour, economy.
"""

import os
from pathlib import Path

CARD_LINES = [
    "Midnight Peanut-Chilli Noodles (1 hungry cook, 10 minutes)",
    "Ingredients: 90g spaghetti or instant noodles; 32g peanut butter; "
    "15ml soy sauce; 10ml rice or black vinegar; 5g sugar; 2g chilli "
    "flakes; 1 garlic clove, grated; 60g frozen peas; 1 egg (optional).",
    "1. Boil noodles in salted water, adding peas for the last 2 minutes. "
    "Save 60ml cooking water, then drain.",
    "2. Whisk peanut butter, soy, vinegar, sugar, chilli and garlic with "
    "30ml hot noodle water until glossy; loosen 5ml at a time if it seizes.",
    "3. Off the heat, toss noodles and peas through the sauce for 30 "
    "seconds until every strand shines. Top with a fried egg if using.",
    "Pro tip: leave the sauce slightly too loose in the bowl - the noodles "
    "drink it as they sit, so eat now, not after scrolling.",
]

CARD = "\n".join(CARD_LINES)


def verify(card):
    assert 600 <= len(card) <= 950, len(card)
    for needed in ("90g", "32g", "15ml", "Pro tip:", "1.", "2.", "3."):
        assert needed in card, needed
    # Scannable at midnight: six lines, heat and timing stated.
    assert len(CARD_LINES) == 6 and "30 seconds" in card


def main():
    verify(CARD)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(CARD + "\n", encoding="utf-8")
    print(CARD)


if __name__ == "__main__":
    main()
