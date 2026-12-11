# Restart Required to Update — The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/chuen4802-rgb/oneliner-restart-required-update/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/chuen4802-rgb/oneliner-restart-required-update/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the make.fun competition **Restart Required to Update: The Honest One-Line Popup**
(`u-bryanphan-restart-required-to-update-the-honest-one-38780de7`).

## What it does

`main.py` (Python 3.13, standard library only) writes exactly one brutally
honest "Restart Required to Install Updates" popup line to
`/output/entry.txt`, then reads the file back and verifies it matches, so
the submitted text is exactly the text that was intended.

## The line

> Restart required to install updates. Your 40 unsaved tabs are about to become 0 unsaved tabs — and your 'I'll save it later' plan is about to be exposed as the lie it always was.

- Characters: 178 (limit 1–199)
- Lines: 1
- Why this one: two punches in one popup. First the arithmetic joke — 40
  unsaved tabs are about to become 0 unsaved tabs, and the "fix" is the
  loss itself. Then the sting — the "I'll save it later" plan was always
  a lie, and the restart is the moment it gets found out. It stays in the
  popup's own voice, names the brief's exact scenario (40 unsaved tabs),
  and the honesty hurts because everyone has lived it.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the line is 1–199 characters, a single line with no
leading or trailing whitespace, writes it with one trailing newline,
reads it back, and prints the line with its character count, byte count
and sha256.

## License

MIT — see [LICENSE](LICENSE).
