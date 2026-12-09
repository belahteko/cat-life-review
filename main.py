"""Write the cat's one-line review to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

# Three candidates were drafted and scored on cat voice, comic timing,
# originality and economy; this two-star verdict won. It reviews the
# human's career and hours through the only property a cat truly values:
# the sunbeam, dismissed by the human as wasted space.
ENTRY = (
    "Two stars: he works forty hours a week to afford the apartment "
    "he is never in, then calls the sunbeam I nap in 'wasted space.'"
)

# Competition gate: one line, 1-199 characters.
MAX_CHARS = 199


def main() -> None:
    # Gate checks, mirroring the scorer: one line, 1-199 characters,
    # and not only white space (verified locally: 126 characters).
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
