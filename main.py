#!/usr/bin/env python3
"""Write the one-line game pitch to entry.txt in the output directory."""

import os
import sys

LINE = (
    "DEADWEIGHT: every kilo you shed lands on someone else — "
    "float over the chasm while your partner sinks into the mud."
)


def resolve_output_dir():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        return out_dir
    return os.getcwd()


def main():
    out_dir = resolve_output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(out_path, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip()
    assert 1 <= len(written) <= 140
    assert "\n" not in written
    return 0


if __name__ == "__main__":
    sys.exit(main())
