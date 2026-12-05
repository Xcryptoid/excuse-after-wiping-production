"""Write the Wiping Production excuse entry to /output/entry.txt.

Stdlib only. The entry is one line (at most 140 characters) giving the
excuse a developer blurts out the instant the production database is
gone, and the program refuses to write anything that breaks the
competition gate: UTF-8 text of 1 to 140 characters, not only
whitespace, a single line.
"""

import os
import sys

ENTRY = (
    "I only dropped the staging tables \u2014 I swear production "
    "was just standing too close."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 140:
        print(f"entry is {len(ENTRY)} characters, gate needs 1-140",
              file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        print("entry must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    # The em dash is the joke's hinge: everything before it is the alibi,
    # everything after it is the surprise. Stripping or splitting it
    # would leave a plain statement with no turn for the judge to laugh at.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
