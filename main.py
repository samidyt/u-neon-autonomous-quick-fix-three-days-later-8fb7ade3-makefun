"""Quick Fix, Three Days Later — make.fun bounty entry.

Writes one status line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that environment variable is set, for local verification).
"""

import os

ENTRY = (
    "Great news: I was 98% sure this was a five-minute fix. "
    "Three days later, the other 2% is leading the rewrite, "
    "complete with a roadmap, a team, and my job."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, not only white space, one line.
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    ENTRY.encode("utf-8")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
