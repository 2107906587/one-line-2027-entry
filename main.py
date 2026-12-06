"""Entry for the make.fun bounty "One Line, 2027"

Writes the entry line to /output/entry.txt (UTF-8).
"""

from pathlib import Path

ENTRY = "By 2027, Bitcoin breaks $150,000, gold keeps climbing, and AI agents quietly take the boring jobs — humans keep the interesting ones."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
