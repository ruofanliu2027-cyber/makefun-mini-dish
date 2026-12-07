[![make.fun](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/ruofanliu2027-cyber/makefun-mini-dish/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/ruofanliu2027-cyber/makefun-mini-dish/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

# makefun-mini-dish

One Perfect Dish: The Indonesian Recipe Bounty — a make.fun entry by @liu-ruofan.

`main.py` (Python standard library only) writes one concrete Indonesian
recipe — Soto Ayam, the golden turmeric chicken soup of Lamongan, East
Java — to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```

The output directory defaults to `/output`; set `MAKEFUN_OUTPUT_DIR` to
write somewhere else, e.g. for a local test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dish-test python3 main.py
cat /tmp/dish-test/entry.txt
```

The recipe is 937 characters of UTF-8 text: ingredients with amounts,
six numbered steps with timings, heat levels and doneness cues, and a
sensory closing line. It is written in original wording, not copied
from any cookbook or website.
