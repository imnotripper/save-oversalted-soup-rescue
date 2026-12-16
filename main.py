"""Save the Oversalted Soup: writes the rescue plan to /output/entry.txt."""

import os

ENTRY = (
    "1. Ladle out 1 litre of broth (keep it); top up with 1 litre hot "
    "unsalted water. Taste: repeat once with 500 ml if still harsh.\n"
    "2. Stir in 200 g frozen peas or diced potato and 100 g red lentils; "
    "simmer 12 minutes until soft.\n"
    "3. Add 1 tsp lemon juice or vinegar and 1/2 tsp sugar; simmer "
    "2 minutes, taste, adjust the acid.\n"
    "4. Serve with plain bread or rice, no salty garnish.\n"
    "Why: only dilution truly cuts salt; unsalted bulk spreads it "
    "thinner, and acid with sweetness rebalances perception."
)


def main() -> None:
    words = len(ENTRY.split())
    assert words <= 120, words
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    for step in ("1.", "2.", "3.", "4.", "Why:"):
        assert step in ENTRY, step
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
