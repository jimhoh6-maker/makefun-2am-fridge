"""Fridge audit — write the one-line entry to ``entry.txt``.

A 100-character limit leaves no room for a second sentence, let alone a
second line. This program therefore validates :data:`LINE` up front —
single line, non-empty, within budget — and refuses to write anything if
the check fails, returning exit code ``1`` with the reason on stderr.

When the entry passes, it is written to ``/output/entry.txt`` for the
bounty runner; if that directory cannot be used, ``./output/entry.txt``
under the current working directory is used instead.
"""

import sys
from pathlib import Path

LINE = "Not eating — just auditing the fridge to make sure the leftovers are still breathing."
MAX_CHARS = 100
ENTRY_FILENAME = "entry.txt"


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit.

    The message includes the measured length so an over-budget edit can be
    trimmed by exactly the right number of characters.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    # newline="\n" keeps the file identical on every platform.
    entry_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
