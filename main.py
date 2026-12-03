"""Late Line, Big Laugh — make.fun entry (V1).

Writes one short line, the funniest excuse for being late to work,
to /output/entry.txt: UTF-8, 1-140 characters, no trailing newline.
Deterministic: the same line on every run. No network, no dependencies,
no files outside this repository.
"""

import os
import sys

MAX_CHARS = 140

LINE = (
    "Sorry I'm late \u2014 the road was closed for a marathon, "
    "so I tagged along for the last mile and came in 4,012th."
)


def main() -> int:
    if len(LINE) > MAX_CHARS:
        raise SystemExit("line exceeds the 140-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
