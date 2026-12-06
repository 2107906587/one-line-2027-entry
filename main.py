"""One Line, 2027 — a single-sentence forecast for the year ahead.

This module holds one prediction about where the world is heading by
2027, and nothing else. The idea behind the line is deliberately
optimistic and a little cheeky: it treats three very different
forces — cryptocurrency, an ancient store of value, and artificial
intelligence — as one shared story about the near future.

The first force is Bitcoin. The line imagines it finally breaking
through a round-number milestone that has long felt just out of
reach, the kind of headline that would make even people who never
think about crypto stop scrolling for a second.

The second force is gold, the oldest safe haven there is. While
Bitcoin makes the loudest noise, gold simply keeps climbing in the
background, doing what it has always done: holding its value while
everything around it gets more uncertain.

The third force is AI agents. Instead of the usual fear that machines
will replace everyone, the line pictures a quieter, kinder division
of labour: the agents take over the dull, repetitive chores, and
people are left with the work that actually needs curiosity, taste,
judgement and a sense of humour — the interesting jobs.

Putting those three images side by side is what makes the entry work
as a single line. It is a forecast, a little bit of bravado, and a
small argument that the future will be more interesting than the
present — all packed into one sentence.

The script itself is intentionally tiny. It stores the line in one
constant, writes that constant to a file where the judging harness
expects to find it, and then prints the line to the console so a
human running it can see exactly what was produced. There is no
input, no network access, no configuration and no hidden behaviour.
"""

# The standard library path helper: it gives us a clean, cross-platform
# way to build the output path and to create any missing folders.
from pathlib import Path

# The entry itself, exactly as it should appear in the output file.
# Keep this string untouched — the line is the whole submission.
ENTRY = "By 2027, Bitcoin breaks $150,000, gold keeps climbing, and AI agents quietly take the boring jobs — humans keep the interesting ones."

# The judging harness reads the submission from this fixed location,
# so the destination is a constant rather than a command-line option.
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the entry line to disk and echo it to the terminal."""
    if not ENTRY or len(ENTRY) > 200:
        raise SystemExit("ENTRY must be 1-200 characters.")
    # Create the output folder if it is not already there, so the
    # write below never fails on a missing directory.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Write the entry using UTF-8, which keeps the em dash in the
    # middle of the sentence intact on every platform.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Print the same line for the person running the script, as a
    # quick visual confirmation that the file holds what we expect.
    print(ENTRY)


# Standard Python entry point: only run the work above when this file
# is executed directly, not when it is imported by something else.
if __name__ == "__main__":
    main()
