# The Funniest One-Line Excuse for Hitting Snooze

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/rorkyendo/funniest-snooze-excuse/rank.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582/rorkyendo/funniest-snooze-excuse/reward.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582)

One line, the funniest excuse for hitting snooze one more time, entered
in the make.fun bounty
[The Funniest One-Line Excuse for Hitting Snooze](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-2a6ba582).

> I hit snooze because nine extra minutes won't fix my life, but it's
> the only raise I'm getting today.

101 characters, one line — inside the bounty's 120-character gate. The
excuse is honest about what snooze actually is: nine minutes fixes
nothing, and the speaker knows it. The turn is treating those nine
minutes as a pay rise — the one small, self-awarded bonus in a day
that is not about to offer a real one — which is why it sounds like a
tired person at 6:59 a.m. rather than a greeting card.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local test
cat out/entry.txt
```

No dependencies, no network. Python 3.13, standard library only.
`main.py` checks the line against the one-line / 120-character gate
before writing and refuses anything the scorer would.

## Layout

```
main.py                 entrypoint: writes the line to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```

## License

MIT — see `LICENSE`.
