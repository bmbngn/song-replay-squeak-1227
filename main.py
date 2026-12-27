"""Entry: the song kept on repeat in headphones the longest.

One line naming a real song plus the concrete replay detail: the small
slide-guitar squeak just before the vocal enters, rewound across three
Novembers of night-bus rides. Written to /output/entry.txt for the judge.
"""

from pathlib import Path

# The judged line. Limit for this contest: 200 characters, one line.
ENTRY = (
    "'Fade Into You' by Mazzy Star — three Novembers of night buses, "
    "rewinding for the little slide-guitar squeak right before "
    "Hope Sandoval starts singing."
)
MAX_CHARS = 200


def write_entry(text: str) -> Path:
    """Write the line to /output/entry.txt, falling back to ./output."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
        return fallback


def validate(text: str) -> None:
    """Gate mirror: non-empty, single line, within the character cap.

    The gate counts Unicode code points, so len() on the str is the
    right measure; a trailing newline would count too, so the file
    is written with no line end after the text.
    """
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    # The brief demands a named song, not vague praise: keep the title.
    if "Fade Into You" not in text:
        raise ValueError("entry must name the song")


def main() -> None:
    validate(ENTRY)
    written = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {written}")
    print(ENTRY)


if __name__ == "__main__":
    main()
