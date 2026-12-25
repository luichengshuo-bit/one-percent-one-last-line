"""Write the one-line 1% battery entry to /output/entry.txt with a local fallback."""
from pathlib import Path

ENTRY_TEXT = "1% left, 47 tabs open, and not one is 'How to forgive a charger.'"


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
