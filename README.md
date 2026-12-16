# One Formula, Same Face

[![make.fun contest](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/yeshen18260843523-arch/makefun-one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/yeshen18260843523-arch/makefun-one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Character drift ruins a good image series faster than a bad scene does. This entry packages a lock block, a style block, and fill-in slots so the same person can walk through three scenes unchanged; the script emits the formula as plain text.

Run `python3 main.py`; it writes the entry text to `/output/entry.txt` (falling back to `./entry.txt`).

## Reuse notes

Swap only the scene slot between generations. If likeness drifts, move the lock block earlier and shorten the scene description.
