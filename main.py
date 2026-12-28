"""One-line grilled cheese recipe entry."""

import os

LINE = (
    "Spread 10g mayo edge-to-edge on 2x40g 12mm sourdough slices, "
    "fill with 35g grated cheddar+25g mozzarella to edges, "
    "cold-pan low 3min/side, lid 30s, rest on edge 60s for crisp frico."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
