# name-the-final-boss

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/museweilejing923/name-the-final-boss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/museweilejing923/name-the-final-boss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

The entry:

> Mother Static

13 characters, two words, limit 60.

Two words carry the whole final encounter. "Mother" gives the boss scale and origin — the thing everything else in the game came from — while "Static" turns that origin hostile: dead air, broken signal, a presence you hear before you see it. Said aloud it lands hard and stays memorable days later, and it hints at menace without explaining itself. It also avoids the familiar fantasy and sci-fi name parts judges have read a hundred times; no dark lords, no void kings, just a mother made of noise waiting at the end of the game.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the boss name as one constant and validates it before anything is written: the shape checks confirm the name is one to three words, within the 60-character cap, free of full stops and control characters, and encodable as UTF-8, while the name checks confirm it keeps "Mother Static" and lands on "Static". The first failure prints its reason to stderr and stops with exit code 1, so a rejected name never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no edge whitespace, at most 60 characters, one to three words, no double space, no full stop, no control characters, encodable as UTF-8
- `validate_name` — keeps "Mother Static" and ends on "Static"
