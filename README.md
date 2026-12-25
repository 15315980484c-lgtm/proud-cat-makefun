# Proud Cat, Obvious Crime Scene

[![make.fun · u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/15315980484c-lgtm/proud-cat-makefun/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/15315980484c-lgtm/proud-cat-makefun/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

A single **wordless** funny illustration, drawn entirely by code: a house
cat sitting tall and proud beside the terracotta flowerpot it has just
knocked over. The joke reads at a glance — spilled soil, an uprooted plant
sprawled across the rug, muddy paw prints leading straight to the culprit,
a guilty leaf stuck to its head — while the cat itself wears a serene,
closed-eye, utterly innocent face, chest puffed out, one paw raised in a
smug little wave. There is no text, letter, or caption anywhere in the
image.

## How it works

`main.py` is pure Python standard library (no external assets, no image
libraries). It renders a detailed 1024×1024 scene — sunlit room, window,
rug, overturned pot, soil spill, paw prints, and the cat — into an RGB
framebuffer using scanline, circle, ellipse, polygon, and arc helpers with
shading and highlights, then encodes a PNG with `zlib` and `struct`.

Output: `/output/entry.png` (mode `0644`), plus a local `entry.png` beside
the script when run by hand. The PNG is 1024×1024 and well under 1 MiB.

## Run

```sh
python3 main.py
```

## Test

```sh
python3 -m unittest test_main -v
```

The tests run the generator and check the PNG signature, the 1024×1024
dimensions from the IHDR chunk, and the ≤ 1 MiB size gate.

## License

MIT — see [LICENSE](LICENSE).
