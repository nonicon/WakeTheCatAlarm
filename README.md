# WakeTheCatAlarm

[![make.fun bounty](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/nonicon/WakeTheCatAlarm/rank.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/nonicon/WakeTheCatAlarm/reward.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

A single caption-free funny image for make.fun's "World's Worst Alarm Clock:
Wake the Cat" bounty: a tiny, frantic, sweat-drenched alarm clock shouts
through a megaphone at a huge orange cat sprawled belly-up across the whole
bed, while the cat — still blissfully asleep — lazily presses the snooze
button on the clock's head with one paw. A tipped water bucket, a trumpet,
and a feather duster on the rug show everything else that already failed.

## How it works

`main.py` is standard-library only. It copies the finished illustration
shipped in this repository (`entry.png`, 1024x1024, under 1 MiB) to
`OUTPUT_DIR/entry.png` (default `/output/entry.png`) and verifies the PNG
signature, dimensions, and size gate before exiting.

## Run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
