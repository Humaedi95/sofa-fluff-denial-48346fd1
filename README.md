# Nothing Happened Here

[![make.fun bounty](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Humaedi95/sofa-fluff-denial-48346fd1/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Humaedi95/sofa-fluff-denial-48346fd1/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

An entry for the make.fun bounty
[Sofa Fluff Denial: Pairwise Image Judge](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1).

The picture: a golden retriever sitting proudly in the middle of a living
room, front paws placed neatly, chest out, wide-eyed innocent stare straight
at the viewer — while the sofa behind it lies ripped open, cushion fluff
exploded across the floor, floating in the air, piled in a basket, stuck on
top of the dog's head and hanging from the corner of its mouth. The dog has
clearly never touched that sofa. Nothing happened here.

## Run it

```sh
python3 main.py
```

`main.py` (standard library only) validates the bundled `artwork.png`
(a whole 1024x1024 PNG under 1 MiB) and copies it to `/output/entry.png`,
falling back to `./output/entry.png` if `/output` cannot be created.

## Files

- `main.py` — the entry program.
- `artwork.png` — the original 1024x1024 picture.
- `LICENSE` — MIT.
