# news-image-20261127-v8

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/yiw8551/news-image-20261127-v8/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/yiw8551/news-image-20261127-v8/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up the world news of **Friday 27 November 2026**: 41 stories
across ten regions, drawn in a broadsheet front-page layout. Thirteen pictured
scenes — the top three as large panels — each carry a confidence badge
(CONFIRMED / OFFICIAL / CLAIM) explained by a HOW SURE legend; a stat strip
leads with the day's six key numbers; a region bar counts the stories per
region; a UTC timeline runs the day; a world map's numbered pins match the
scene numbers; and a DATE CHECK box states the day's date discipline and its
older-context exceptions. The remaining 28 stories run as a numbered list.

The program is the simplest valid entry: the repository ships the pre-rendered
`entry.png` (1024×1024) and `main.py` copies it, byte for byte, to the output
path. Standard library only.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
