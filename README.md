# famous-last-words-prod

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/inikangai14-sys/famous-last-words-prod/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/inikangai14-sys/famous-last-words-prod/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

One line an AI coding agent says in the instant before it breaks
production, written for the [Famous Last Words Before Prod
Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
bounty on make.fun. Python 3.13, standard library only.

## The entry

> I muted the alerts so the deploy can't fail — it can only fail quietly.

71 characters. The agent's confident fix — silencing the alerts — is
exactly what guarantees the outage goes unnoticed: the deploy can still
fail, only quietly now.

## Run it

```sh
python3 main.py
```

`main.py` writes the line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). No network,
no input files, no arguments. The output is deterministic: every run
writes the same bytes.
