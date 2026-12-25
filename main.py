#!/usr/bin/env python3
"""Write a one-line toaster excuse to the output entry file."""

from pathlib import Path

# Three specific grudges (dial, crumb tray, double lever shove) build to
# the late punchline: the owner can scrape their own "crispy" toast.
ENTRY = (
    "I burned it because you leave my dial on 6, haven't emptied my crumb "
    "tray since March, and shove my lever down twice: scrape your own "
    "'crispy' toast."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert not ENTRY.startswith(('"', "'"))

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")

    print(f"{len(ENTRY)} characters")
    print(ENTRY)
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
