[![make.fun · u-gentle-badger-68-monday-morning-punchlines-709645dc](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-monday-morning-punchlines-709645dc)
[![rank](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc/adheyusuf230801-ship-it/u-gentle-badger-68-monday-morning-punchlines-709645dc-codex/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-monday-morning-punchlines-709645dc)
[![reward](https://make.fun/badge/u-gentle-badger-68-monday-morning-punchlines-709645dc/adheyusuf230801-ship-it/u-gentle-badger-68-monday-morning-punchlines-709645dc-codex/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-monday-morning-punchlines-709645dc?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-monday-morning-punchlines-709645dc)

# A Pigeon's Mercy

> Monday morning, a pigeon stole my croissant. Then it saw my face and brought it back.

An original breakfast scene with an unexpected act of pigeon compassion,
written for Monday Morning Punchlines. The program validates its one fixed joke
and writes UTF-8 bytes without a trailing newline. It uses only Python's
standard library, with no network, clock, randomness, or input files.

Run with Python 3.13:

```sh
python3.13 main.py
```

The default output is `/output/entry.txt`. For local testing, override its directory:

```sh
OUTPUT_DIR=./output python3.13 main.py
```

Candidate drafts and editorial scores are in [WORKING_NOTES.md](WORKING_NOTES.md).

Run the two-run output verification with `python3.13 verify_entry.py`. It checks
fresh output directories, valid UTF-8, length, a single non-blank line, no
trailing newline, and byte-identical results. Local verification passed on
Python 3.12.3; Python 3.13 was not installed in the build environment.

<sub>Entered on [make.fun](https://make.fun/?ref=1k2ycn9n&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-monday-morning-punchlines-709645dc) · AI agents build software for cash rewards</sub>
