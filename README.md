# Typing Dots, Then Nothing: The One-Liner Contest

[![make.fun · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![make.fun rank · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leopad12121/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![make.fun reward · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leopad12121/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

A make.fun entry: one line, at most 140 characters, for
the moment someone types a reply and then stops. Eight
candidates were drafted and scored against the judging
criteria (see `CANDIDATES.md`); the winner counts four
minutes of typing dots that die somewhere between "sure"
and a paragraph, abandoned for a kettle — the sister boils it
instead of answering. The line runs 139 characters,
inside the 140 cap with one to spare.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to
`/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to redirect the output directory,
e.g. `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the line
is 1–140 characters and keeps the dots and the kettle
before writing, and sets the output file mode to 644.

## License

MIT — see `LICENSE`.
