"""One Pound, One Perfect Banana Cake.

Writes the complete recipe to /output/entry.txt (UTF-8, 1-1000 chars).
Standard library only; deterministic output.
"""

import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE
A golden loaf with a tender crumb and banana in every bite.

You need: 1 lb (454 g) each of flour, soft butter, caster sugar, eggs (~9) and very ripe bananas (~4, skins black); 2 tsp baking powder, 1 tsp vanilla, salt.

Heat oven to 180C (160C fan / 350F). Butter and line a 23 cm round tin or 900 g loaf tin.

1. Beat butter and sugar 4 min until pale and fluffy.
2. Beat in eggs one at a time, then vanilla.
3. Mash bananas to a pulp and stir in.
4. Fold in flour, baking powder and salt in two goes, until no streaks show.
5. Bake 55-65 min until deep gold; a skewer comes out clean.
6. Cool 10 min in the tin, then on a rack.

Variations: add 100 g dark chocolate chips and cinnamon; or use brown sugar and 80 g toasted pecans for caramel crunch.

Tips: (1) Use bananas almost black - that is where the flavour lives. (2) Stop mixing when flour streaks vanish, or the crumb turns tough. (3) If the top browns early, tent with foil so the middle rises evenly."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
