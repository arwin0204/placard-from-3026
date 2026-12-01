# Placard from 3026

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/arwin0204/placard-from-3026/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/arwin0204/placard-from-3026/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

Entry for the make.fun bounty **"Placard from 3026: Explain a 2026
Household Object to Future Archaeologists"**
(`u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae`).

## What it does

`main.py` writes a single deadpan museum wall card — one sentence,
191 characters — to `/output/entry.txt`. The card explains a 2026
television remote control to archaeologists of the year 3026, in the
flat, official voice of a real gallery label:

> Remote Control, 2026: a plastic wand of forty-seven buttons, of which
> its owners used three, pressed nightly to summon moving pictures from
> a black rectangle they refused to approach on foot.

## Run

```sh
python3 main.py
```

The program is deterministic (no randomness, no network, no input
files) and asserts the entry is 1–280 characters and exactly one
sentence before writing it. For local testing the output directory
can be overridden with `ENTRY_OUTPUT_DIR` (default `/output`).

## License

MIT — see `LICENSE`.
