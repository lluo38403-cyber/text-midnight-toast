"""Midnight honey-butter toast: a 2 a.m. decision, not a mistake.

Salt turns the honey into caramel; cinnamon turns the hour into a choice."""

from pathlib import Path

ENTRY = "Midnight Honey-Butter Toast: 1 thick slice of bread, butter, honey, cinnamon and a pinch of flaky salt. Toast the bread until deeply golden. Butter it while hot so it melts into the crumb. Drizzle honey in slow zigzags, dust with cinnamon, finish with salt. Eat standing in the kitchen in the dark: the salt makes the honey taste like caramel, and the cinnamon makes 2 a.m. feel like a decision, not a mistake."

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print("wrote", len(ENTRY), "characters")


if __name__ == "__main__":
    main()
