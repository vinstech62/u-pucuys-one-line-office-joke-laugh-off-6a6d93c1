#!/usr/bin/env python3
"""Write one original one-line office joke to /output/entry.txt.

make.fun bounty u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.
Deterministic: the same fixed joke on every run. No input, no network,
no randomness, no clock -- the output bytes never change.
"""

import os

DEFAULT_OUTPUT_DIR = "/output"

JOKE = (
    "I asked IT for a second monitor and they gave me a mirror, "
    "so now I can watch myself slowly lose the will to work."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    # The grader creates /output itself (mode 0755, owned by the grader).
    # Never chmod the output directory: as uid 65534 we do not own it and
    # chmod fails with EPERM. Only create it when it is missing.
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
