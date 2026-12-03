"""Write the one-line sales pitch for this make.fun entry."""

from pathlib import Path

LINE = (
    "Lighthouse keeper, for $12 this pocket lighthouse is your spare beam "
    "for coat-pocket emergencies—batteries included, sunrise sold separately."
)
OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Check the pitch against the entry gate before writing it."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > 199:
        raise ValueError("entry line must be at most 199 characters")


def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
