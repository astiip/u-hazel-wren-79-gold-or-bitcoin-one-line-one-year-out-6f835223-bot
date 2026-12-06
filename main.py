"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line answering, one year from now, whether gold or
Bitcoin is the better store of value, and why. The pick is Bitcoin:
gold's supply grows about 1.5% a year while Bitcoin is hard-capped at
21 million, and a year of ETF inflows is a stronger tailwind than a
metal that just sits there.
"""

import os
import sys

ENTRY = (
    "Bitcoin: gold adds ~1.5% new supply a year while Bitcoin is "
    "capped at 21M, and a year of ETF inflows beats a metal that "
    "just sits there."
)

MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification gate: exactly one line, within the limit,
    # no leading or trailing whitespace.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if text != ENTRY:
        print("gate failed: file differs from ENTRY", file=sys.stderr)
        return 1
    if "\n" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"gate failed: {len(text)} chars > {MAX_CHARS}", file=sys.stderr)
        return 1
    if text != text.strip():
        print("gate failed: leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\t" in text or "  " in text:
        print("gate failed: tab or double space in entry", file=sys.stderr)
        return 1
    print(f"ok: entry.txt written ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
