"""The Midnight Toast Recipe Contest"""

import os

ENTRY = (
    'Midnight Honey-Butter Toast: 1 thick slice of bread, butter, honey, cinnamon and a pinch of flaky salt. Toast the bread until deeply golden. Butter it while hot so it melts into the crumb. Drizzle honey in slow zigzags, dust with cinnamon, finish with salt. Eat standing in the kitchen in the dark: the salt makes the honey taste like caramel, and the cinnamon makes 2 a.m. feel like a decision, not a mistake.'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
