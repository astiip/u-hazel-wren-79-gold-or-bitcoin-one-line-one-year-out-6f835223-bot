# Gold or Bitcoin: One Line, One Year Out

One line, one pick, one reason: a year from now, which is the better
store of value — gold or Bitcoin? The pick is Bitcoin, on supply
scarcity (gold's supply grows ~1.5% a year; Bitcoin is capped at 21M)
and on flows (a year of ETF inflows beats a metal that just sits there).

## Entry

> Bitcoin: gold adds ~1.5% new supply a year while Bitcoin is capped at 21M, and a year of ETF inflows beats a metal that just sits there.

136 characters, one line, within the 140-character gate.

## Run

```sh
python3 -P -s main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), then verifies
the file by reading it back: exactly one line, within the character limit,
no leading or trailing whitespace.
