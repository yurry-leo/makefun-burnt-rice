#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three steps to /output/entry.txt, one step per line,
for rescuing the edible top layer of rice burnt at the bottom.
"""

import os
import sys

# The rescue works because burnt flavor lives in the crust and in
# smoke, not in the top grains: never stir (that mixes the crust
# in), let a bread slice absorb the smoke, then use a teaspoon of
# acid to mask whatever bitterness is left.
STEPS = [
    "1. Off the heat and don't stir: spoon the unburnt top rice into a clean bowl, leaving the black crust behind.",
    "2. Lay a slice of white bread on top, cover for 10 minutes to absorb the smoke, then throw the bread away.",
    "3. Fold in 1 tsp lemon juice or vinegar, taste, and fluff with a fork before serving.",
]


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    assert len(STEPS) == 3, f"entry must have exactly 3 steps, has {len(STEPS)}"
    assert all(step.strip() for step in STEPS), "steps must not be empty"
    assert all("\n" not in step for step in STEPS), "each step is one line"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(STEPS) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
