"""Save the Oversalted Soup — write the rescue plan to entry.txt.

Dilution is the only step that truly removes salt from the pot; unsalted
bulk restores the body dilution thins, and an acid-sweet finish rebalances
perception. The ladled-out broth is frozen for later cooking, so nothing
is wasted.
"""

import os
from pathlib import Path

ENTRY = """\
1. Ladle out 1 litre of broth and freeze it for later cooking — don't bin it. Top the pot up with 1 litre of hot water, stir, taste.
2. Add 300 g frozen peas, 200 g diced potato and 100 g rinsed red lentils. Simmer 12 minutes until soft, mashing some potato against the side to thicken.
3. Stir in 1 tablespoon lemon juice, 1 teaspoon sugar, black pepper and herbs. Rest 2 minutes, taste, and add 250 ml more hot water only if still harsh. Serve with plain bread, no salty garnish.
Why it works: dilution truly lowers the salt, unsalted bulk restores body, and acid with a little sweetness softens saltiness without hiding flavour.
"""


def validate(text: str) -> None:
    words = text.split()
    assert 1 <= len(text) <= 780, f"character gate: {len(text)}"
    assert len(words) <= 120, f"word gate: {len(words)}"
    for step in ("1.", "2.", "3."):
        assert step in text, f"missing numbered step {step}"
    assert "Why it works:" in text, "missing why line"
    assert "http" not in text.lower(), "links are not allowed"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars / {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
