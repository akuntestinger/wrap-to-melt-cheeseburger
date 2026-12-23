"""Emit a one-line cheeseburger recipe for the make.fun bounty.

The recipe is deliberately ordinary: a thin patty, a plain bun, and the
usual toppings. Its only flourish is the finish, where the assembled
burger rests wrapped for a minute so residual heat softens the cheese
and lets the bun turn tender, much like a counter-wrapped burger.
"""

import os


# Kept in pieces so each source line stays readable; joined in order
# they reproduce the 150-character entry exactly, punctuation included.
RECIPE_PARTS = [
    "Toast soft plain bun; sear thin 45g beef patty ",
    "with salt & pepper, top American cheese, 2 pickles, ",
    "diced onion, ketchup & mustard; wrap 1 min to melt.",
]


def main():
    # The harness may point us elsewhere; /output is the convention.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)

    entry_path = os.path.join(destination, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write("".join(RECIPE_PARTS) + "\n")

    # Make the entry readable; the output folder itself is left alone.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
