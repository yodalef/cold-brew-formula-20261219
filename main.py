"""Emit a single cold brew concentrate recipe for the make.fun entry."""

import os
from pathlib import Path

# A strong jar concentrate: weighed inputs, a long counter steep, and a
# gentle paper strain so the bitter fines stay behind in the grounds.
RECIPE = (
    "Mix 100g breadcrumb-coarse coffee in 800g cold water, cover, steep "
    "16 hours at room temperature, strain through paper, never squeeze "
    "grounds (that pulls bitterness), dilute 1:2."
)
CHARACTER_CAP = 180
# The 1:8 brew ratio keeps the concentrate sturdy once it is cut 1:2.


def main() -> None:
    if not 1 <= len(RECIPE) <= CHARACTER_CAP:
        raise ValueError(
            f"recipe is {len(RECIPE)} characters; cap is {CHARACTER_CAP}"
        )
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(len(RECIPE))


if __name__ == "__main__":
    main()
