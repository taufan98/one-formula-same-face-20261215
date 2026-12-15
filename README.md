# one-formula-same-face-20261215

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/taufan98/one-formula-same-face-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/taufan98/one-formula-same-face-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A program that writes one reusable AI image formula to `/output/entry.txt` —
an entry for
[One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
on make.fun. The formula locks one named character's face (Mara Voss, with
checkable anchors: mole positions, a gold iris fleck, a nose bump, a silver
hair streak), one style and light (matte gouache, a four-colour hex palette,
a warm 3200K key from camera-left with a teal rim), a prompt template with
fill-in slots for scene, pose, wardrobe and camera, the same character in
three scenes, and a pass/fail checklist that catches likeness drift, light
mismatch and palette creep — all inside the 1–1000 character gate.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Python 3, standard library only, no install and no build step.
`main.py` is deterministic and writes `entry.txt` (993 characters) and
nothing else. Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`.
