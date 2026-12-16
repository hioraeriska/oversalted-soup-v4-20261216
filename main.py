import os

ENTRY = "1. Minute 0: pour 1 litre from the 3-litre pot into a jug; chill it as tomorrow's salted stock, so nothing is wasted.\n2. Add 700 ml hot water, 300 g frozen peas and 150 g rinsed white beans. Simmer 7 minutes; no chopping, no peeling.\n3. Crush about a third of the pot with a masher, stir it back, then add 15 ml lemon juice and 5 g sugar.\n4. Minute 15: taste. Still sharp? Swap another 500 ml the same way and simmer 3 minutes more.\nWhy it works: removing a third of the liquid removes a third of the salt, and unsalted staples rebuild the body.\n"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
