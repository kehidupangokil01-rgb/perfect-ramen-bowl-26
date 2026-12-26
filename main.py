#!/usr/bin/env python3
"""Perfect ramen bowl in one cookable line.

Assumptions mapped: ramen needs a restaurant, broth is the hard part,
toppings are decoration, butter does not belong. Banned obvious
punchlines: 'secret ingredient is love', instant-noodle upgrade,
spicy challenge. The kept trick is butter melting into the miso
broth until it behaves like a second sauce, following the recipe
winners: full length near the cap, precise amounts, a visible
physical finish instead of an adjective list.
"""

import os
from pathlib import Path

LINE = (
    "Simmer 750ml stock 10 minutes, whisk in 2 tbsp miso, 1 tbsp "
    "soy, 1 tsp sesame oil, cook 90g noodles 2 minutes, top with "
    "a 6.5-minute egg, scallions, and butter melting in like a "
    "second sauce."
)
CAP = 200
PUNCHLINE = "second sauce."


def checked_line() -> str:
    """Validate the cap, the recipe parts and the final trick."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert len(LINE) >= 184, "recipe winners fill at least 92% of cap"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding around the recipe"
    for part in ("stock", "miso", "noodles", "egg", "scallions"):
        assert part in LINE, f"recipe must name {part}"
    assert LINE.endswith(PUNCHLINE), "the trick must land last"
    for amount in ("750ml", "2 tbsp miso", "90g noodles", "6.5-minute egg"):
        assert amount in LINE, f"precise amount needed: {amount}"
    assert "  " not in LINE, "single spacing keeps the recipe clean"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
