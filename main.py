"""One-line grilled cheese recipe entry.

Every ingredient is measured and every step timed, so the single
sentence is directly cookable: mayo-coated sourdough, a grated
sharp-cheddar/mozzarella blend pushed to the rims for frico, a
cold-pan low-and-slow cook, a brief lid to finish the melt, and an
on-edge rest so the crust stays shattering instead of steaming soft.
"""

import os

LINE = (
    "Spread 5g mayo edge-to-edge on outer sides of 2x40g/12mm sourdough, "
    "mound 35g grated sharp cheddar+25g mozzarella to rims, "
    "cold pan low 3min/side, lid 30s, rest on edge 60s: crisp frico, molten pull."
)


def validate(line: str) -> None:
    """Enforce the brief: one line, one sentence, at most 200 characters."""
    assert "\n" not in line, "recipe must be exactly one line"
    assert len(line) <= 200, f"recipe is {len(line)} chars, limit is 200"
    assert line.endswith("."), "recipe must end as a sentence"
    assert line.count(".") == 1, "recipe must be exactly one sentence"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
