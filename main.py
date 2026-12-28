"""A miniature sandwich program: build one sentence, guard it, save it."""

from pathlib import Path
from sys import stdout as terminal


PIECES_IN_ORDER = (
    "Spread mayo edge-to-edge on thick sourdough, ",
    "heap grated sharp cheddar and mozzarella to the crust, ",
    "start cold on low 4 minutes a side, ",
    "then rest it on its edge 1 minute for a shatter-crisp crust.",
)

SHARED_DIRECTORY = Path("/output")
LOCAL_FALLBACK = Path("entry.txt")
MAXIMUM_CHARACTERS = 200


def recipe_sentence() -> str:
    """Join the ordered pieces without trimming their intentional spacing."""
    return "".join(PIECES_IN_ORDER)


def check_sentence_limits(text: str) -> None:
    """Stop early if the text is oversized, multiline, or not one sentence."""
    if len(text) > MAXIMUM_CHARACTERS:
        raise ValueError(f"sentence length {len(text)} exceeds the ceiling")
    if text != text.strip():
        raise ValueError("sentence must not carry padding at either end")
    terminal_marks = sum(text.count(symbol) for symbol in ".!?")
    if terminal_marks != 1 or text[-1] != ".":
        raise ValueError("expected a single sentence ending in a full stop")
    if any(break_char in text for break_char in "\r\n"):
        raise ValueError("sentence must not contain a line break")


def pick_output_path() -> Path:
    """Use /output when writable; otherwise fall back to a local entry file."""
    try:
        SHARED_DIRECTORY.mkdir(parents=True, exist_ok=True)
        marker = SHARED_DIRECTORY / ".write-probe-grilled-cheese"
        marker.write_text("ready", encoding="utf-8")
        marker.unlink()
    except OSError:
        return LOCAL_FALLBACK
    return SHARED_DIRECTORY / "entry.txt"


def run_entry() -> int:
    """Validate the sentence, write its only line, and print that line too."""
    sentence = recipe_sentence()
    check_sentence_limits(sentence)
    pick_output_path().write_text(f"{sentence}\n", encoding="utf-8")
    terminal.write(f"{sentence}\n")
    return 0


raise SystemExit(run_entry()) if __name__ == "__main__" else None
