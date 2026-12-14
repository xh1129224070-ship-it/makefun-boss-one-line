"""Boss one-liner entry: writes the single line to the output file."""
from pathlib import Path
from os import environ

PARTS = [
    "You renamed final_v7_REAL to final_v7_FINAL2, ",
    "pinged me at 2 a.m. to 'just check,' ",
    "then promoted your nephew for 'leadership' — ",
    "I quit, and I'm taking the undo button with me.",
]

def destination() -> Path:
    chosen = environ.get("MAKEFUN_OUTPUT")
    return Path(chosen) if chosen else Path("/output/entry.txt")

def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("".join(PARTS), encoding="utf-8")

if __name__ == "__main__":
    main()
