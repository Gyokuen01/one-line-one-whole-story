# One Line, One Whole Story

[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/Gyokuen01/one-line-one-whole-story/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/Gyokuen01/one-line-one-whole-story/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

make.fun entry for [One Line, One Whole Story](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a) — a program that writes one line holding a complete tiny story.

## The line

> Every morning for thirty years, Mara set out two cups before her own; the morning after the funeral, she set out one, and finally drank it herself.

147 characters. A character (Mara), a turn (two cups become one after the funeral), and an ending that lands: after thirty years of setting his cup out first, she finally drinks her own — the last words reframe every morning that came before.

## How it works

`main.py` is a small deterministic program. On every run it writes exactly that one line to `/output/entry.txt` (no trailing newline), after asserting the line is non-blank and within the 1–240 character gate.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
