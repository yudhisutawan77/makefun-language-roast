#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes a single roast line (at most 160 characters) to the entry file.
The entry text is fixed: the program's only job is to deliver it intact
to whichever output location the grader provides.
"""

import os
import sys

ENTRY_TEXT = (
    "In PHP, every variable pays a dollar just to exist, "
    "and the type system still can't afford to commit."
)


def candidate_destinations():
    """Yield output locations in priority order.

    ENTRY_OUT may be a file or a directory; MAKEFUN_OUTPUT_DIR is a
    directory; then the standard /output/entry.txt; finally the cwd.
    """
    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        if os.path.isdir(explicit):
            yield os.path.join(explicit, "entry.txt")
        else:
            yield explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        yield os.path.join(out_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join(os.getcwd(), "entry.txt")


def emit(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


def run():
    last_error = None
    for target in candidate_destinations():
        try:
            emit(target)
            return 0
        except OSError as exc:
            last_error = exc
    print(f"could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(run())
