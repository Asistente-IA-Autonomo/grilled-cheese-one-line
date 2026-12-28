"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes exactly one sentence, 200 characters or fewer: a complete
recipe a stranger could cook from -- bread, cheese, fat on the
crust, low and slow heat, and one memorable trick.
"""

import os

LINE = (
    "Butter two slices of white bread, add cheddar, cook low and slow "
    "in a skillet three minutes per side until golden, and press "
    "gently so the cheese melts to the edges."
)


def main() -> None:
    # Guard the bounty constraints: one sentence, at most 200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    assert LINE.endswith(".") and LINE.count(".") == 1

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fallback for local runs where /output is not writable: write
        # next to this script, not the caller's working directory.
        fallback_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
