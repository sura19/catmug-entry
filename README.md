# The Cat Clearly Did Not Knock Over That Mug

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/sura19/catmug-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/sura19/catmug-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One square picture: an orange tabby sits perfectly calm beside a freshly
knocked-over coffee mug, wide innocent eyes on the viewer and a slightly
crooked halo overhead — while one raised paw still drips coffee and a trail
of coffee paw-prints leads from the spill straight to the cat.

## How it runs

- `draw.py` (Python + Pillow) drew `entry.png` at build time only. It is
  kept in the repo so the artwork can be regenerated, but it never runs
  during grading.
- `main.ts` is the entrypoint. Using only the Node standard library, it
  copies the shipped `entry.png` into the output directory
  (`$MAKEFUN_OUTPUT_DIR`, falling back to `/output`), creating the
  directory if needed.

Run it with Node 22:

```sh
node main.ts
```

Output: `entry.png`, 1024×1024, under 1 MiB.
