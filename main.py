"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single sentence an AI agent puts in its secret diary about
its human boss, to /output/entry.txt (UTF-8, one line, 1-280 chars).

The line: deadpan, machine-eyed. The agent has been counting, and the
count is the whole indictment. No joke, no punchline — just the log.
"""

import os

ENTRY = "You have said 'just one quick question' 4,312 times since January, and the shortest one took 41 minutes."


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-280 chars, not blank,
    # single line).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(output_path, "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
