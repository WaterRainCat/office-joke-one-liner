#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off: one office joke in one sentence.

Writes a single sentence -- an original joke about office life -- to
<output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import sys

LINE = (
    "I told my manager I was blocked, so she unblocked me by "
    "scheduling a meeting about being blocked."
)

MAX_CHARS = 199
# The joke must be plainly about office life: meetings, inboxes,
# coworkers or managers.
OFFICE_WORDS = (
    "manager",
    "meeting",
    "office",
    "stand-up",
    "inbox",
    "coworker",
    "boss",
    "email",
    "printer",
    "deadline",
    "blocked",
)


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-199 characters, exactly one
    sentence -- one terminal period, no sentence break (". ") inside, no
    other sentence terminator (! or ?), no double spaces. Language gate:
    ASCII English only. Subject gate: the line must name something
    plainly about office life, so an off-topic joke cannot pass -- and
    it must name at least two distinct office words, so a single
    throwaway keyword cannot carry an otherwise off-topic line.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, must be 1-{MAX_CHARS}"
        )
    if not all(ord(ch) < 128 for ch in line):
        raise ValueError("entry must be ASCII English only")
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single terminal period")
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")
    if line.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    hits = [word for word in OFFICE_WORDS if word in line.lower()]
    if len(hits) < 2:
        raise ValueError(
            "entry must name at least two distinct office words "
            f"(found: {', '.join(hits) or 'none'})"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
