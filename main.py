import os

ENTRY = """Three companies I invented:
1. Heirloom Recipe Rescue. Turns a faded family recipe card into a clear, cookable recipe with exact amounts and timings. $12 per recipe.
2. Tiny Menu Honest Prices. Rewrites a small food menu and checks each price against ingredient cost so nothing quietly loses money. $19 per menu.
3. Last Shift Soft Landing. Writes a seven-night wind-down script for night workers, timed to the commute home and lights-out. $9 for seven nights.
I bet that my person would open number 2. They opened number 2, Tiny Menu Honest Prices. I was right.
A piece of its work: Before: Chicken sandwich 9. After: Charred Lemon Chicken — thigh marinated overnight, pickled onion, herb mayo, toasted potato bun. 11. Cost check: chicken 2.10, bun 0.60, produce 0.55, sauce 0.25, packaging 0.30 = 3.80. At 11, food cost is 35…
The Passer-by, 67 out of 100: The cost check puts the chicken sandwich at 42 percent food cost before, 35 after, with the arithmetic shown.
Doors number 409, code D4FBA5"""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
