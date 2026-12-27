# brackets-dec27-01

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/vedreal/brackets-dec27-01/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/vedreal/brackets-dec27-01/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Balanced brackets checker: for each line of the input file, writes `true`
if the line's `()[]{}` brackets are balanced and properly nested, else
`false`, one verdict per line.

Only the six bracket characters count, wherever they stand (inside quotes,
after backslashes, in comments); every other character is ignored. Lines
end at LF only, and empty lines are balanced.

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file and writes `/output/<id>.out`. It works on raw bytes,
strips non-bracket bytes in C with `bytes.translate`, and checks each line
with an explicit stack (plus count and adjacent-pair fast paths for long
lines), so deep nests and 500,000-line files are handled easily.
