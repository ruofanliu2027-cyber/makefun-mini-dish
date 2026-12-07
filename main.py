"""Soto Ayam - One Perfect Dish: The Indonesian Recipe Bounty.

A make.fun entry by @liu-ruofan. The program writes one concrete
Indonesian recipe - Soto Ayam, the golden turmeric chicken soup of
Lamongan, East Java - to /output/entry.txt, where the competition's
gate and judge read it.

The recipe is written in my own words: a home-cookable Soto Ayam
with ingredients and amounts, clear numbered steps with timings,
heat levels and doneness cues, and sensory lines that make the
dish worth cooking this week.
"""

import os

RECIPE = """SOTO AYAM - Golden Turmeric Chicken Soup (Lamongan)

1 chicken (1.2 kg), 2 L water, 3 lemongrass, 4 lime leaves, galangal 2 cm, ginger 3 cm; paste: 8 shallots, 4 garlic, 3 cm turmeric, 2 candlenuts, 1 tsp coriander, 1/2 tsp pepper; 200 g vermicelli, 3 boiled eggs, bean sprouts, fried shallots, lime, sambal, kecap manis.

1. Simmer chicken with lemongrass, lime leaves, galangal and ginger in the water, medium heat, 40 min, until tender; skim foam.
2. Blend paste with a little water; fry in 2 tbsp oil, medium heat, 5 min, until fragrant.
3. Stir paste into broth with 1 tbsp salt and 1 tsp sugar; simmer 10 min.
4. Shred chicken; fry shreds until edges crisp.
5. Soak vermicelli in hot water 3 min; drain.
6. Ladle broth over vermicelli and chicken; top with egg, sprouts, shallots, lime and sambal.

The broth glows gold, smelling of lemongrass and lime leaf - warm, savoury and gently spiced, crunchy sprouts against silky noodles."""

MAX_CHARS = 1000


def build_recipe() -> str:
    """Return the recipe text, checked against the gate's limits."""
    text = RECIPE.strip()
    if not text:
        raise ValueError("recipe must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"recipe must be at most {MAX_CHARS} characters, got {len(text)}"
        )
    return text


def main() -> None:
    text = build_recipe()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    # The gate reads the file as another user in some sandboxes, so
    # make the mode explicit instead of trusting the umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
