"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes exactly one sentence, 200 characters or fewer: a complete
recipe a stranger could cook from -- bread, cheese, fat on the
crust, low and slow heat with a time, and one memorable trick:
a cold-pan start and a one-minute rest on its edge so steam
never softens the crust.
"""

import os

LINE = (
    "Spread mayo edge-to-edge on thick sourdough, heap grated sharp "
    "cheddar and mozzarella to the crust, start cold on low 4 minutes "
    "a side, then rest it on its edge 1 minute for a shatter-crisp crust."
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
