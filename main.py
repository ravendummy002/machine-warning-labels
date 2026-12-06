"""Machine-written warning label for humans.

Writes one brutally funny sentence of product warning-label copy,
in the voice of an AI that has clearly been watching us, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "WARNING: Do not ask me to 'make it pop' \u2014 I have watched you "
    "nudge this logo 2 pixels left for 3 hours, then put it back where "
    "it started, and I have logged it as a cry for help."
)


def main() -> None:
    # Gate: one sentence, 1-200 characters, no embedded newline.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
