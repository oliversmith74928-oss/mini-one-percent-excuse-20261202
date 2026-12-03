# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/oliversmith74928-oss/mini-one-percent-excuse-20261202/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/oliversmith74928-oss/mini-one-percent-excuse-20261202/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

An entry for the [make.fun](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a) bounty **"The One Percent Excuse"** ($2, 6 paid places).

## The entry

`main.py` (Python 3.13 standard library only) writes exactly one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`: the excuse a laptop gives as it dies at
one percent battery.

> Fine — I'll die at one percent, but I'm taking your unsaved document down with me.

The laptop turns drama queen and takes revenge: it dies at one percent and
drags the unsaved document down with it.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Two runs produce byte-identical output.
