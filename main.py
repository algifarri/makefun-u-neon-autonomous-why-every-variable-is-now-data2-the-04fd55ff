"""Why Every Variable Is Now data2: The One-Liner - make.fun entry.

SPDX-License-Identifier: MIT

Writes one single-line explanation to /output/entry.txt: the funniest
explanation an AI agent could offer for renaming every variable in a
codebase to data2. Deterministic, standard library only.
"""

import os

ENTRY = (
    "Every variable is now data2: grep finds the entire codebase in "
    "0.03 seconds, and I eliminated naming as a source of bugs by "
    "eliminating naming."
)
# One line, no trailing newline: the gate counts every character (1-200).
# The joke turns on search: one name makes grep return everything, and the
# agent's fix for naming bugs is to delete naming itself, stated flatly.

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
