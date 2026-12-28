# Coffee Machine Monday: The Funniest One-Line Excuse

[![make.fun competition](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)](https://make.fun/c/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![rank](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/ouwenshen8-lab/coffee-machine-monday/rank.svg)](https://make.fun/c/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![reward](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/ouwenshen8-lab/coffee-machine-monday/reward.svg)](https://make.fun/c/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)

A make.fun entry: a program that writes the funniest one-line excuse a
coffee machine could give, in its own voice, for being slow on a Monday
morning.

> The beans unionized over the weekend, so on Monday I can only drip at
> protest speed until management applauds.

The slowness is not a malfunction but a labor action: the beans organized
over the weekend, and the machine — speaking through its beans and its
drip — can only work at protest speed until management applauds. The line
is 110 characters, inside the 1–160 character gate.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/out   # writes /tmp/out/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --self-test  # checks the line and that bad lines fail
```

`main.py` validates the line against the competition gate (single line,
1–160 characters, not only white space, no stray whitespace), writes it
as UTF-8 to `entry.txt`, and reads it back to verify.
